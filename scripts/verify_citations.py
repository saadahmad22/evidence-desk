#!/usr/bin/env python3
"""Re-fetch every (url, verbatim quote) pair in a citations JSON (flat {id,tier,url,quote} list, or the one-JSON-reply
batch format from /offload-bulk: {results: [{id, <tier>: {url, quote}, secondary: [{url, quote}]}]}) and check the quote is on the page.

Usage:  python3 scripts/verify_citations.py CITATIONS.json ...   — e.g. REFERENCE/*citations*.json (no argument: this usage, exit 2)
        python3 scripts/verify_citations.py --pages RUN/pages/index.json CITATIONS.json   — offline, against the bodies a run
          saved ({url: file}); the Messages-API runner's post-pass audit
        python3 scripts/verify_citations.py --selftest   — the match rule and the exit codes on fixed cases, no network
Exit:   0 every citation VERIFIED · 1 any NOT-FOUND or PARTIAL, or no citations read · 3 any UNREACHABLE (and no bad
        quote): listed for a human, never counted as passed. "Passes" means exit 0 (DESIGN.md §2.4).
Match rule (segment order and entity decoding added 2026-10: a quote whose two real sentences were swapped round an ellipsis
verified, and an escaped '<' in a table cell ate the row): a citation is VERIFIED only if every segment of the quote — split on an ellipsis, '...' or '[...]' —
appears verbatim (case, punctuation and whitespace normalised) in the page's visible text, on whole words. Otherwise
the quote is split into overlapping 6-word windows (step 3), matched on whole words too: PARTIAL if at least one
appears, NOT-FOUND if none. Each rule is here because its absence passed a bad quote:
  * a match may not start right after "non-", "not-", "no-", "un-" or "anti-" ("Non-interest-bearing" does not hold "Interest-bearing");
    a number in parentheses is a loss, except one digit or a year; a minus may follow ">" or a quotation mark; a quote's currency sign
    may not differ from the page's on the same word; an ellipsis may not leave out a not/no/never of a quoted part's own sentence;
    "2,015.5" is one number; and text no reader sees (SCRIPT, STYLE in any case, display:none, ix:header) is not the page;
  * a third of the windows was once enough, and a splice passed: a sentence about one company, its name swapped for a
    pronoun, matched most of its windows and shipped as verified;
  * a bare substring test let a segment's first or last word match part of a longer one: "must not exceed 3" verified
    against "33 percent", "0% of assets" against "30% of assets";
  * normalising once kept only a-z and 0-9, so an Arabic quote was graded on its page number and digits alone and verified
    whatever its words said (found 2026-12-25). Letters and digits of every script count now; vowel marks, the Arabic
    lengthening stroke do not, and an invisible direction mark counts as a space.
    In an Arabic quote the spaces between words are not compared (a PDF's text puts them inside words). A segment with no letter or digit at all is skipped.
UNREACHABLE if the fetch fails, the site serves a bot challenge, or the page is a JS shell with no
rendered text — none of which says anything about the quote. An SEC refusal (403, 429) ends the asking: the filings after it
are UNREACHABLE without a request, and a line `SEC REFUSED (<code>): <url>` says so. PDFs are read with `pdftotext` (poppler, SETUP.md): without it
every PDF is UNREACHABLE (exit 3) and one line says so. Prints one line per citation and a summary line.
Only immutable documents are meaningful here (fatwas, filings). Vendor quote pages change daily and cannot be
re-verified after the fact, so run-report market data is deliberately out of scope.
"""
import functools, html, json, os, re, subprocess, sys, time, unicodedata, urllib.parse
_wb, sys.dont_write_bytecode = sys.dont_write_bytecode, True       # no scripts/__pycache__: the leak sweep cannot read a .pyc and would refuse the next commit
sys.path.insert(0, os.path.dirname(os.path.abspath(globals().get('__file__', 'scripts/verify_citations.py')))); import quote_scripts as qs; del sys.path[0]
sys.dont_write_bytecode = _wb

# SEC refuses a browser-style agent with a 403 "Undeclared Automated Tool" page of about 4.8 KB. Read as the document, every
# quote from a filing graded NOT-FOUND — invented, by the look of it — when nothing had been read (found 2026-10-14: 55 of 55
# quotes from four filings NOT-FOUND with Mozilla/5.0, 55 of 55 VERIFIED with a declared agent). SEC asks for a name and a
# contact address in the User-Agent; SEC_USER_AGENT sets it.
SEC_UA = os.environ.get('SEC_USER_AGENT', '').strip() or None   # no shipped default: a fork sets SEC_USER_AGENT to its own name and contact address
WALL = re.compile(r'Just a moment\.\.\.|challenge-platform|sgcaptcha|Robot Challenge|cf-browser-verification|'
                  r'Undeclared Automated Tool|Request Rate Threshold Exceeded')


def agent_for(url):
    """The User-Agent to fetch url with, or None when the host needs a declared agent and none is set."""
    host = urllib.parse.urlparse(url).netloc.lower()
    if host == 'sec.gov' or host.endswith('.sec.gov'):
        return SEC_UA
    return 'Mozilla/5.0'


NO_POPPLER = 'pdftotext cannot be run: PDF citations are UNREACHABLE, not passed. Install poppler (SETUP.md).'
SAID = set()


def pdf_text(data):
    """A PDF's text by pdftotext, whitespace folded, lower-cased; None when it cannot be read (unreachable, never a miss)."""
    try:
        p = subprocess.run(['pdftotext', '-q', '-', '-'], input=data, capture_output=True)
    except (() if os.environ.get('VC_MUTANT') == 'no-poppler-crash' else OSError):
        if NO_POPPLER not in SAID:                  # once a run, on stderr: why the PDFs below are UNREACHABLE
            SAID.add(NO_POPPLER)
            print(NO_POPPLER, file=sys.stderr)
        return None
    return re.sub(r'\s+', ' ', p.stdout.decode('utf-8', 'ignore')).lower() if p.returncode == 0 and p.stdout else None


SEC_WAIT = 0.125                                      # seconds between two requests to the SEC: 8 a second at most, its ceiling is 10
SEC = {'last': 0.0, 'refused': None}                  # when it was last asked; (code, url) once it refused: it is not asked again


def page_text(url):
    ua = agent_for(url)
    if ua is None:
        return None                                   # SEC without a declared agent: unreachable, never a miss
    sec = ua == SEC_UA
    if sec:
        if SEC['refused'] and os.environ.get('VC_MUTANT') != 'asks-on':
            return None                               # a request after a refusal only deepens it
        wait = SEC_WAIT - (time.monotonic() - SEC['last'])
        if wait > 0 and os.environ.get('VC_MUTANT') != 'no-pace':
            time.sleep(wait)
        SEC['last'] = time.monotonic()
    # --fail: an HTTP error (403, 404, 429) is not the page. Without it the error page was read as the document.
    r = subprocess.run(['curl', '-sL', '--fail', '--max-time', '25', '-w', '%{stderr}%{http_code}', '-A', ua, url], capture_output=True)
    code = r.stderr.decode('ascii', 'ignore').strip()[-3:]
    if sec and code in ('403', '429'):
        SEC['refused'] = (code, url)
        return None
    if r.stdout[:5] == b'%PDF-':                     # PDFs: extract text with pdftotext when available
        return pdf_text(r.stdout)
    body = r.stdout.decode('utf-8', errors='ignore')
    if r.returncode != 0 or len(body) < 500:
        return None
    t = readable(body)
    # Cloudflare adds its challenge-platform script to pages it serves in full too: that marker alone is a wall only on a page
    # with little text. The other markers are walls whatever the length.
    if any(m != 'challenge-platform' or len(t) < 3000 for m in WALL.findall(body)):
        return None                                   # bot wall: the page was not served, so nothing can be concluded
    return t if len(t) >= 800 else None               # a JS shell with no rendered text is unreachable, not a miss

# A tag is `<` then a letter, `/`, `!` or `?`. A raw `<` before a space or digit ("< 30 %") is text: the old `<[^>]+>` ate every
# word up to the next `>`. Mutant (selftest only): VC_MUTANT=old-tag restores the old pattern.
TAG = r'<[^>]+>' if os.environ.get('VC_MUTANT') == 'old-tag' else r'<(?=[A-Za-z/!?])[^>]*>'


# An element styled display:none, and an inline-XBRL header: in the file, never on the page a reader sees.
HIDDEN = re.compile(r"""<([a-z][\w:.-]*)\b[^<>]*?\sstyle\s*=\s*(?:"[^"<>]*?(?<![\w-])display\s*:\s*none[^"<>]*"|'[^'<>]*?(?<![\w-])display\s*:\s*none[^'<>]*')[^<>]*(?<!/)>""", re.I)


def unhidden(body):
    """body without its hidden elements. One that is never closed stays: where it ends is not known."""
    body = re.sub(r'<ix:header\b.*?</ix:header\s*>', ' ', body, flags=re.S | re.I)
    out, at = [], 0
    for m in HIDDEN.finditer(body):
        if m.start() < at:
            continue
        depth = 1
        for t in re.compile(rf'<(/?){re.escape(m[1])}(?=[\s/>])[^<>]*?(/?)>', re.I).finditer(body, m.end()):
            depth += -1 if t[1] else 0 if t[2] else 1
            if not depth:
                out.append(body[at:m.start()])
                at = t.end()
                break
    return ' '.join(out + [body[at:]])


def visible(body):
    """A page's visible text, lower-cased. Tags are stripped BEFORE entities are decoded: decoded first, an escaped '<'
    in the text ("Impure Revenue &lt;5%") opened a fake tag that ate every word up to the next '>', and a quote from a
    table cell came back PARTIAL. (Eating text can also join words that were never adjacent.)"""
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', body, flags=re.S if MUT == 'upper-script' else re.S | re.I)
    if MUT != 'hidden-text':
        t = unhidden(t)
    t = html.unescape(re.sub(TAG, ' ', t))
    return re.sub(r'\s+', ' ', t).lower()


def readable(body):
    """The text a quote is looked for in. An XBRL instance is quoted by its elements, tags and all (`element` in
    sec_balance_sheet_screen.py), so its tags stay; `visible` ate them, and one such quote threw a whole report away (2026-12-27)."""
    if re.match(r'\s*(<\?xml[^>]*>\s*)?<(\w+:)?xbrl\b', body) and MUT != 'xbrl-stripped':
        return re.sub(r'\s+', ' ', html.unescape(body)).lower()
    return visible(body)


MINUS, POINT = '\ue201', '\ue202'                        # inside a word of nz(): the sign and the decimal mark of a number
NEGATED, OPENS = '\ue203', '\ue204'                      # in front of a word of nz(): it follows "non-"; a sentence begins with it
MONEY = '$€£¥₩₹'
SIGNS = str.maketrans({c: f' {chr(0xe210 + i)} ' for i, c in enumerate(MONEY)})   # in front of a word: the currency sign before it
MARKS = NEGATED + OPENS + ''.join(chr(0xe210 + i) for i in range(len(MONEY)))
WORD = re.compile(rf'[{MARKS}]|{MINUS}?[^\W_]+(?:{POINT}[^\W_]+)*')
MUT = os.environ.get('VC_MUTANT')                          # selftest only: one rule taken out at a time
# a number alone in parentheses is a loss; one digit (a footnote) and a year are not
LOSS = re.compile(rf'\(\s*([{MONEY}]?)\s*(?!\d(?![\d.,]))(?!(?:19|20)\d\d(?![\d.,]))((?:\d{{1,3}}(?:,\d{{3}})+|\d+)(?:\.\d+)?)\s*%?\s*(?:\)|$)')   # or a quote that stops before the ")"
STOP = re.compile(r'[.!?]["\'”’)\]]*(?=\s)')
SHORT = re.compile(r'(?:\b(?:[a-z]|inc|corp|co|ltd|no|vs|st|mr|mrs|ms|dr|approx))$')       # a full stop after these ends no sentence
NOT = re.compile(r'(?<!\S)(?:not|never|cannot|nor|neither|no(?! \d)|\S*n t)(?!\S)')


@functools.lru_cache(maxsize=16)                           # one page is read once, however many quotes it holds
def nz(s):
    """The words of s, lower-cased, accents and ligatures taken apart (ā = a, ﬁ = fi). A number is ONE word with its sign and its
    decimal mark: read as "0" and "5", "0.5% of revenue" held the quote "5% of revenue", and "2,345,678" held "345,678".
    A year and the footnote number printed after its full stop ("in 2023.1 The") stay two words. A word may carry marks in front
    (MARKS), which `words` takes off again."""
    s = s.lower()
    s = STOP.sub(lambda m: m.group() if SHORT.search(s, max(0, m.start() - 8), m.start()) else m.group() + OPENS, s)
    if MUT != 'hyphen-prefix':                             # "non-interest", any hyphen, or broken over a line
        s = re.sub(r'(?<![^\W_])(non|not|no|un|anti)[-\u00ad\u2010-\u2013\u2212]\s*(?=[^\W\d_])', rf'\1 {NEGATED}', s)
    if MUT != 'paren-loss':
        s = LOSS.sub(rf' \1 {MINUS}\2 ', s)
    if MUT != 'lost-sign':                                 # a minus right before a number and after a space, "(", ">" or a quotation mark
        before = r'\s(' if MUT == 'xbrl-minus' else r'\s(>"\'“”‘’'
        s = re.sub(rf'(?<![^{before}])[-\u2212\u2013]([{MONEY}]?)(?=\d)', rf' \1{MINUS}', s)
    if MUT != 'cut-number':
        if MUT != 'year-comma':                            # before the thousands comma goes: "2,015.5" is no year and footnote
            s = re.sub(rf'(?<![\d,{MONEY}])((?:19|20)\d\d)\.(?=\d{{1,2}}(?!\d))', r'\1 ', s)
        s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', s)
        if MUT == 'year-comma':
            s = re.sub(r'(?<!\d)((?:19|20)\d\d)\.(?=\d{1,2}(?!\d))', r'\1 ', s)
        s = re.sub(r'(?<=\d)[.,](?=\d)', POINT, s)
    s = ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c))
    if MUT != 'currency':                                  # a sign after its number ("5 €") counts for the number too
        s = re.sub(rf'({MINUS}?\d[\d{POINT}]*) ?([{MONEY}])(?!\s*\(?\s*[\d{MINUS}])', r'\2\1\2', s).translate(SIGNS)
    out, held = [], ''
    for w in WORD.findall(s):
        if w in MARKS:
            held += w
        else:
            out.append(held + w)
            held = ''
    return ' '.join(out)


def words(s):
    """[(word, its marks)] of s."""
    return [(w.lstrip(MARKS), w[:len(w) - len(w.lstrip(MARKS))]) for w in nz(s).split()]


@functools.lru_cache(maxsize=16)
def indexed(text):
    """The page's words: as one string, the word that begins at each place in it, and the words with their marks."""
    W, at, n = words(text), {}, 0
    for i, (w, _) in enumerate(W):
        at[n] = i
        n += len(w) + 1
    return ' ' + ' '.join(w for w, _ in W) + ' ', at, W


def found(seg, page):
    """(first word, the word after the last) of every place where seg, a list from `words`, stands on the page: on whole words, not
    right after "non-", and with no other currency sign than the quote's on any word."""
    line, at, W = page
    s = ' ' + ' '.join(w for w, _ in seg) + ' '
    signs = lambda m: set(m) - {NEGATED, OPENS}
    k = line.find(s)
    while k >= 0:
        i = at[k]
        if NEGATED not in W[i][1] and all(not signs(q) or not signs(p) or signs(q) & signs(p)
                                          for (_, q), (_, p) in zip(seg, W[i:i + len(seg)])):
            yield i, i + len(seg)
        k = line.find(s, k + 1)


def drops_not(W, j, i):
    """an ellipsis from before word j to before word i leaves out a "not" of the sentence it cuts: the one that goes on at j, or the
    one that leads to i. A sentence left out whole says nothing here."""
    opens = [k for k in range(j, min(i + 1, len(W))) if OPENS in W[k][1]]
    head, tail = (W[j:opens[0]], W[opens[-1]:i]) if opens else (W[j:i], [])
    return MUT != 'ellipsis-not' and any(NOT.search(' '.join(w for w, _ in part)) for part in (head, tail))


# Arabic: a hamza or a madda makes another word (أن "that", إن "indeed"), and quote_scripts takes it off with the vowel marks. Each
# letter that carries one goes in as a letter of its own, which stays. Only for a quote with Arabic letters.
HAMZA = str.maketrans('\u0622\u0623\u0624\u0625\u0626', '\u0750\u0751\u0752\u0753\u0754')
FORMS = re.compile('[\ufb50-\ufdff\ufe70-\ufefc]+')          # a PDF's presentation forms: the letters they draw


def hamza(s):
    if MUT == 'lost-hamza':
        return s
    s = FORMS.sub(lambda m: unicodedata.normalize('NFKC', m.group()), s).replace('\u0640', '')
    return unicodedata.normalize('NFC', s).translate(HAMZA)


def verdict(quote, text):
    if qs.foreign(quote):                                 # Arabic, Japanese, Russian ...: letter by letter, in quote_scripts.py
        if re.search('[\u0600-\u06ff\u0750-\u077f\ufb50-\ufdff\ufe70-\ufefc]', quote):
            quote, text = hamza(quote), hamza(text)
        return qs.verdict(quote, text)
    page = indexed(text)
    raw = re.split(r'\[\s*(?:\.\.\.|…)\s*\]|\.\.\.|…|\.\s\.\s\.', quote)
    segs = [words(s) for s in raw if nz(s)]
    W = words(quote)
    wins = [W[i:i + 6] for i in range(0, max(1, len(W) - 5), 3)] if W else []
    hits = sum(1 for w in wins if next(found(w, page), None))
    ends = None                                            # every segment, exactly, and in the page's order: two real
    for s in segs:                                         # ones once verified swapped round an ellipsis
        ends = [j for i, j in found(s, page) if ends is None or any(e <= i and not drops_not(page[2], e, i) for e in reversed(ends))]
        if not ends:
            break
    else:
        if segs: return 'VERIFIED', hits, len(wins)
    return ('PARTIAL' if hits else 'NOT-FOUND'), hits, len(wins)


SELFTEST = [  # (quote, verdict) against PAGE — each a way a bad quote has passed, or a good one must still pass
    ('based on its most recent filing … in principle the rule is as stated', 'VERIFIED'),   # a marked omission
    ('Their interest-bearing liabilities remain well below 30% of their market capitalization.', 'PARTIAL'),  # splice
    ('based on its most recent filing … the company holds no interest-bearing deposits whatsoever', 'PARTIAL'),
    ('debt must not exceed 3', 'NOT-FOUND'),               # a number cut short at a quote's edge
    ('0% of assets is the cash limit', 'NOT-FOUND'),
    ('debt must not exceed 33 … 0% of assets is the cash limit', 'PARTIAL'),
    ('ex ... he', 'NOT-FOUND'),                            # fragments of words
    ('الربا حرام ... in principle the rule is as stated', 'PARTIAL'),     # an Arabic segment that is not on the page
    ('الربا حرام', 'NOT-FOUND'),
    ('يجب التخلص من الدخل المحرم قبل نهاية السنة', 'VERIFIED'),             # the page has it with vowel, stroke and direction marks
    ('page 47 يجب التخلص من الدخل المحرم … قبل نهاية السنة', 'VERIFIED'),   # a marked omission
    ('page 47 يجوز التخلص من الدخل المحرم قبل نهاية السنة', 'PARTIAL'),     # one word changed: "must" to "may"; the page number still fits
    ('الدخل المحرم أقل من %5', 'VERIFIED'),                              # the page has only a direction mark between 5 and the next word
    ('14على شركات القطاع العام ما يُعد شرعيا', 'VERIFIED'),                  # the page: "14 على", and "يعد" split at its vowel mark
    ('الدخل المحرم أقل من %', 'PARTIAL'),                              # the number left out: the page says 5%
    ('الدين أقل من 3', 'PARTIAL'),                                        # the page says 33: a number is never cut
    ('دين أقل من 33', 'PARTIAL'),                                         # starts in the middle of a word
    ('page 47 ... الاحتفاظ بالدخل المحرم جائز', 'PARTIAL'),               # only the page number is real
    ('the ḥanafī ruling on ﬁnance leases', 'VERIFIED'),      # NFKD: a decomposed accent and a ligature on one side only
    ('based on its most recent filing . . . in principle the rule is as stated', 'VERIFIED'),  # a spaced ellipsis
    ('in principle the rule is as stated … based on its most recent filing', 'PARTIAL'),     # real segments, out of order
]
PAGE = ('based on its most recent filing, acme corp’s interest-bearing liabilities remain well below 30% of its market '
        'capitalization. 1 in principle the rule is as stated. debt must not exceed 33 percent of assets, and 30% of '
        'assets is the cash limit. the Ḥanafī ruling on finance leases. page 47 \u202bيَجِبُ التخلـــص من الدخل المحرم\u202c قبل نهاية السنة. الدخل المحرم أقل من \u202a%5\u202cمن الإيرادات. '
        '14 على شركات القطاع العام ما يُ عد شرعيا. الدين أقل من 33.')


PAGE2 = ('interest income was 0.5% of revenue in the year. total debt was 2,345,678 thousand. the ratio was 1.56 times. the net loss was '
         '-205 million. impure income (4.2%) stays below the limit. a range of 5-10 days. the year ended in 2023.1 the company sold it. '
         '当社の有利子負債は合計 1,234 百万円であり、イスラエル国防省への販売はありま\nせん。 営業損失は △5,678 百万円です。ﾃﾞｰﾀセンター事業の'
         'ＡＩ売上高は１２，３４５百万円、⻑期借入金はゼロ。 이스라엘 국방부에 판매하지 않습니다. Продажи Израилю отсутствуют, выручка 77 млн. ق\u202a-4/428\u202cل\u202a ،2009/2\u202cوتم')
SELFTEST2 = [  # whole numbers and other scripts (2026-12-25), against PAGE2
    ('interest income was 0.5% of revenue', 'VERIFIED'), ('5% of revenue in the year', 'NOT-FOUND'), ('interest income was 0', 'NOT-FOUND'),
    ('total debt was 2,345,678 thousand', 'VERIFIED'), ('345,678 thousand', 'NOT-FOUND'), ('total debt was 2,345', 'NOT-FOUND'),
    ('the ratio was 1.56 times', 'VERIFIED'), ('the ratio was 1', 'NOT-FOUND'), ('the net loss was -205 million', 'VERIFIED'),
    ('the net loss was 205 million', 'NOT-FOUND'), ('impure income (4.2%) stays below the limit', 'VERIFIED'), ('a range of 5-10 days', 'VERIFIED'),
    ('the year ended in 2023', 'VERIFIED'),                                          # the 1 after the full stop is a footnote number
    ('当社の有利子負債は合計1,234百万円であり、イスラエル国防省への販売はありません', 'VERIFIED'),
    ('当社はイスラエル国防省に 1,234 百万円の製品を販売しました', 'PARTIAL'),                 # invented; the number is real
    ('イスラエル国防省への販売はありました', 'PARTIAL'),                                       # the last letters turned the other way
    ('営業損失は△5,678百万円', 'VERIFIED'), ('5,678 百万円です', 'NOT-FOUND'),                # the loss mark left out
    ('データセンター事業のAI売上高は12,345百万円', 'VERIFIED'), ('テータセンター事業のAI売上高は12,345百万円', 'PARTIAL'),
    ('長期借入金はゼロ', 'VERIFIED'), ('이스라엘 국방부에 판매하지 않습니다', 'VERIFIED'), ('이스라엘 국방부에 판매합니다. 9,876', 'PARTIAL'),
    ('4/428\u202cل\u202a ،2009/2', 'VERIFIED'),                                        # the page: a hyphen after a direction mark is no minus
    ('Продажи Израилю отсутствуют', 'VERIFIED'), ('Продажи Израилю 77 млн', 'NOT-FOUND'),
]


# Arabic, on a page with the marks a publisher's page carries: entities, a tag inside a word, direction marks, tatweel, vowel marks
ARABIC = visible('<p>قرر المجلس: لا يجوز التعامل بأسهم الشركات المحرمة.</p><p>عدم تجاوز إج\u200fمالي المبالغ المقت<span>رضة</span> أو الم&#1608;دعة '
                 'بالربا نسبة\u202b 25%\u202c من القيمة الدفتـــرية لمجموع أسهم الشَّركة.</p><p>يجب إن أمكن.</p>')
SELFTEST3 = [
    ('عدم تجاوز إجمالي المبالغ المقترضة أو المودعة بالربا نسبة 25%', 'VERIFIED'), ('القيمة الدفترية لمجموع أسهم الشركة', 'VERIFIED'),
    ('بالربا نسبة ٢٥%', 'VERIFIED'), ('بالربا نسبة 52%', 'PARTIAL'), ('بالربا نسبة ٥٢%', 'PARTIAL'),           # a changed number
    ('المبالغ المقترضه أو المودعة', 'PARTIAL'), ('المبالغ المقترضة أو المدعة', 'PARTIAL'),                      # a changed letter
    ('يجب أن أمكن', 'PARTIAL'), ('يجب ان أمكن', 'PARTIAL'),                                             # a changed or lost hamza
    ('يجوز التعامل بأسهم الشركات المحرمة', 'PARTIAL'), ('تجاوز إجمالي المبالغ المقترضة', 'PARTIAL'),            # a dropped negation
    ('لا يجوز التعامل بأسهم الشركات المحرمة', 'VERIFIED'),
]


# one rule each: a quote that must not pass, then the honest twin that must. Invented text.
TWINS = [
    ('Non-interest-bearing deposits were 500 and anti\u2011dilutive shares, broken non\u2010 recurring income.',
     ['interest-bearing deposits were 500', 'dilutive shares', 'recurring income'],
     ['Non-interest-bearing deposits were 500', 'non interest bearing deposits', 'bearing deposits were 500', 'deposits were 500']),
    ('a well - known lender - interest income was low. a long-term lease', [], ['interest income was low', 'term lease']),
    ('net income (1,205) (35) $ (2,400) for the year (2025) see note (1) here', ['net income 1,205', '(1,205) 35', '2,400 for the year'],
     ['net income (1,205) (35)', 'net income -1,205', '-$2,400 for the year', 'for the year 2025 see note 1 here', 'net income (1,205']),
    ('<v>-205000</v> and "-12 units"', ['205000', '12 units'], ['-205000', '-12 units']),
    ('total debt of €500 million and US$ 70 of cash, 9 £ in fees', ['total debt of $500 million', '€70 of cash', '$9 in fees'],
     ['total debt of €500 million', 'total debt of 500 million', '$70 of cash', '£9 in fees', 'US $70']),
    ('debt was 2,015.5 million. the year ended in 2023.1 the company sold it.', ['debt was 2,015'],
     ['debt was 2,015.5 million', 'the year ended in 2023']),
    ('the fund is not permitted to hold bonds. it isn\'t, in the u.s. market, a lender of cash. We hold shares. Others do not. Fees are low.',
     ['the fund is … permitted to hold bonds', 'it … a lender of cash', 'others do … fees are low'],
     ['the fund is not permitted … bonds', 'we hold shares … fees are low', 'bonds … we hold shares']),
    ('the board does not approve loans. later: the board does approve loans.', [], ['the board does … approve loans']),
]
HIDDEN_PAGE = ('<SCRIPT>var a = "secret one";</SCRIPT><Style>.secret { }</Style><div style="color:red; display: none"><div>secret two</div>'
               ' secret three</div><ix:header><ix:hidden>secret four</ix:hidden></ix:header><img style="display:none"><p style="display:block">shown five</p></div>')


def selftest_twins():
    checks = []
    for page, bad, good in TWINS:
        checks += [(f'refused: {q}', verdict(q, page.lower())[0] != 'VERIFIED') for q in bad]
        checks += [(f'passes: {q}', verdict(q, page.lower())[0] == 'VERIFIED') for q in good]
    seen = visible(HIDDEN_PAGE)
    checks += [('upper-case SCRIPT and STYLE are not text', 'secret one' not in seen and '.secret' not in seen),
               ('display:none and ix:header are not text', not any(f'secret {w}' in seen for w in ('two', 'three', 'four'))),
               ('a shown element after them is still text', 'shown five' in seen)]
    for label, good_ in checks:
        print(f"  {'ok ' if good_ else 'BAD'} {label}")
    return sum(g for _, g in checks), len(checks)


def selftest():
    ok, t_n = selftest_twins()
    for q, want in SELFTEST3:
        got = verdict(q, ARABIC)[0]
        ok += got == want or (want == 'PARTIAL' and got == 'NOT-FOUND')
        print(f"  {'ok ' if got == want or (want == 'PARTIAL' and got == 'NOT-FOUND') else 'BAD'} {want:9} got {got:9} {q[:70]}")
    for q, want in SELFTEST2:
        got = verdict(q, PAGE2)[0]
        ok += got == want
        print(f"  {'ok ' if got == want else 'BAD'} {want:9} got {got:9} {q[:70]}")
    for q, want in SELFTEST:
        got = verdict(q, PAGE)[0]
        ok += got == want
        print(f"  {'ok ' if got == want else 'BAD'} {want:9} got {got:9} {q[:70]}")
    t = visible('<table><tr><td>Impure Revenue</td><td>&lt;5%</td><td>&lt;5%</td></tr></table><p>cap impure revenue at 5% '
                '&amp; check ratios &gt; once</p>')
    got = verdict('Impure Revenue <5% <5% … cap impure revenue at 5% & check ratios', t)[0]
    ok += got == 'VERIFIED'
    print(f"  {'ok ' if got == 'VERIFIED' else 'BAD'} VERIFIED  got {got:9} an escaped '<' in a table cell is text, not a tag")
    raw = visible('<td>Debt &lt; 30 %</td><p>ratio < 30 % of assets, and income <5% of revenue</p><b>bold</b> end')
    checks = [
        ('a raw "< 30 %" and "<5%" in the text is kept, not read as a tag', 'ratio < 30 % of assets' in raw and 'income <5% of revenue' in raw and 'bold end' in raw, True),
        ("an XBRL element is found in its instance, and not with another number or another context",
         [verdict(q, readable('<?xml version="1.0"?>\n<xbrl xmlns="x">\n<g:Lease contextRef="c-1"\n unitRef="usd">16872000</g:Lease>'
                              '<g:Lease contextRef="c-2" unitRef="usd">17298000</g:Lease></xbrl>'))[0] == 'VERIFIED'
          for q in ("<g:Lease contextRef='c-1' unitRef='usd'>16872000</g:Lease>", "<g:Lease contextRef='c-1' unitRef='usd'>16872001</g:Lease>",
                    "<g:Lease contextRef='c-3' unitRef='usd'>16872000</g:Lease>")], [True, False, False]),
        ('an SEC refusal page is a wall, not the document',
         bool(WALL.search('<title>SEC.gov | Your Request Originates from an Undeclared Automated Tool</title>')), True),
        ('sec.gov is fetched with a declared agent (or not at all), never a browser string',
         agent_for('https://www.sec.gov/Archives/edgar/data/1/2/R2.htm') in (None, SEC_UA) and
         agent_for('https://www.sec.gov/x') != 'Mozilla/5.0', True),
        ('other hosts keep the browser agent', agent_for('https://www.example.org/ruling/1/'), 'Mozilla/5.0'),
    ]
    for label, got2, want2 in checks:
        ok += got2 == want2
        print(f"  {'ok ' if got2 == want2 else 'BAD'} {label}")
    e_ok, e_n = selftest_exits()
    ok += e_ok
    n_ok, n_n = selftest_no_poppler()
    s_ok, s_n = selftest_sec()
    f_ok, f_n = selftest_files()
    ok += f_ok
    ok += n_ok + s_ok
    n = t_n + len(SELFTEST3) + len(SELFTEST2) + len(SELFTEST) + 1 + len(checks) + e_n + n_n + s_n + f_n
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def read_pairs(files):
    pairs = []
    # an object that names a url or a quote is a citation: one left empty is graded NOT-FOUND, never dropped unsaid
    cited = lambda b: isinstance(b, dict) and ((b.get('url') and b.get('quote')) or (('url' in b or 'quote' in b) and MUT != 'empty-dropped'))
    for f in files:
        with open(f, encoding='utf-8-sig') as fh:     # Notepad and Excel put a byte-order mark first
            doc = json.load(fh)
        if isinstance(doc, list):                    # the flat list on its own
            doc = {'citations': doc}
        for c in doc.get('citations', []):          # flat format: {id, tier, url, quote}; tier is a label and may be left out
            pairs.append((c.get('id') or '?', c.get('tier') or '-', c.get('url') or '', c.get('quote') or ''))
        for r in doc.get('results', []):             # batch format: any {url, quote} object, or a list of them, keyed by its tier
            if MUT != 'flat-row' and cited(r):       # a row flattened to {id, url, quote}
                pairs.append((r.get('id') or '?', '-', r.get('url') or '', r.get('quote') or ''))
            for k, v in r.items():
                for b in v if isinstance(v, list) and (k == 'secondary' or MUT != 'tier-list') else [v]:
                    if cited(b):
                        pairs.append((r.get('id') or '?', k, b.get('url') or '', b.get('quote') or ''))
    return pairs


def run(pairs, fetch=page_text, out=print):
    """Grade every pair and return the exit code (DESIGN.md §2.4): 0 every citation VERIFIED; 1 any NOT-FOUND or PARTIAL
    (a bad quote: the pull request is not merged); 3 any UNREACHABLE and no bad quote (listed, never counted as passed: it goes to a human).
    No citations at all is 1: nothing was verified, so nothing passed."""
    cache, tally, unreached = {}, {}, []
    for qid, kind, url, quote in pairs:
        if not url or not any(ch.isalnum() for ch in str(quote)):
            v, h, n = 'NOT-FOUND', 0, 0                  # no url or no quote: nothing to find, and nothing is fetched
        else:
            if url not in cache: cache[url] = fetch(url)
            t = cache[url]
            v, h, n = ('UNREACHABLE', 0, 0) if t is None else verdict(quote, t)
        tally[v] = tally.get(v, 0) + 1
        if v == 'UNREACHABLE': unreached.append(f'{qid} {url}')
        out(f"{qid:4} {kind:12} {v:11} {h}/{n:<3} {url or '(no url)'}" + ('' if str(quote).strip() else ' (no quote)'))
    out(' '.join(['SUMMARY', str(len(pairs)), 'citations |', ' | '.join(f'{k} {v}' for k, v in sorted(tally.items())),
                  '| distinct URLs', str(len(cache))]))
    if SEC['refused']:
        out(f"SEC REFUSED ({SEC['refused'][0]}): {SEC['refused'][1]}")
    if not pairs:
        out('EXIT 1: no citations read'); return 1
    if tally.get('NOT-FOUND') or tally.get('PARTIAL'):
        out('EXIT 1: a quote is NOT-FOUND or PARTIAL'); return 1
    if unreached:
        out(f'EXIT 3: {len(unreached)} UNREACHABLE, not passed, for a human: ' + '; '.join(unreached)); return 3
    out('EXIT 0: every citation VERIFIED'); return 0


def selftest_files():
    """The files a person writes: a bare list, a byte-order mark, no tier, a quote or url left empty, a mistyped index."""
    import contextlib, io, tempfile
    u, q = 'https://a.example/1', 'in principle the rule is as stated'
    checks = []

    def got(doc, mark='utf-8'):
        with open(os.path.join(td, 'c.json'), 'w', encoding=mark) as fh:
            fh.write(json.dumps(doc))
        try:
            pairs, said = read_pairs([os.path.join(td, 'c.json')]), []
            rc = run(pairs, lambda _: PAGE, said.append)
            return rc, len(pairs), '\n'.join(said)
        except Exception as x:  # noqa: BLE001
            return type(x).__name__, 0, ''
    with tempfile.TemporaryDirectory() as td:
        good = {'id': 'C1', 'tier': 'primary', 'url': u, 'quote': q}
        checks.append(('a bare list is the citations', got([good])[:2] == (0, 1)))
        checks.append(('a byte-order mark is read past', got({'citations': [good]}, 'utf-8-sig')[:2] == (0, 1)))
        checks.append(('a citation with no tier is read', got([{k: v for k, v in good.items() if k != 'tier'}])[:2] == (0, 1)))
        for what, two in (('an empty quote', {'url': u, 'quote': ''}), ('a null quote', {'url': u, 'quote': None}),
                          ('no quote key', {'url': u}), ('an empty url', {'url': '', 'quote': q})):
            for shape, doc in (('batch', {'results': [{'id': 'C1', 'primary': {'url': u, 'quote': q}}, {'id': 'C2', 'primary': two}]}),
                               ('secondary', {'results': [{'id': 'C1', 'primary': {'url': u, 'quote': q}, 'secondary': [two]}]}),
                               ('flat', [good, dict(two, id='C2')])):
                rc, n, said = got(doc)
                checks.append((f'{what} ({shape}) is counted and NOT-FOUND, exit 1', (rc, n) == (1, 2) and 'NOT-FOUND' in said))
        row = {'id': 'C2', 'url': u, 'quote': 'no such words are there'}
        for what, doc in (('a list under a tier', {'results': [{'id': 'C1', 'primary': [{'url': u, 'quote': q}, row]}]}),
                          ('a flattened result row', {'results': [{'id': 'C1', 'primary': {'url': u, 'quote': q}}, row]})):
            rc, n, _ = got(doc)
            checks.append((f'{what} is read, and its invented quote exits 1', (rc, n) == (1, 2)))
            rc, n, _ = got(json.loads(json.dumps(doc).replace(row['quote'], q)))
            checks.append((f'{what} with a true quote exits 0', (rc, n) == (0, 2)))
        err = io.StringIO()
        try:
            with contextlib.redirect_stderr(err):
                saved_pages(os.path.join(td, 'indx.json'))
            rc = 0
        except SystemExit as x:
            rc = x.code
        checks.append(('a --pages index that is not there: exit 2 and one line naming it', rc == 2 and 'indx.json' in err.getvalue()
                       and err.getvalue().count('\n') == 1))
    for label, good_ in checks:
        print(f"  {'ok ' if good_ else 'BAD'} {label}")
    return sum(g for _, g in checks), len(checks)


def selftest_exits():
    """The three exits, on a fixed page and no network."""
    page = {'https://a.example/1': PAGE, 'https://a.example/gone': None}
    fetch = lambda u: page.get(u)
    good = ('E1', 'filing', 'https://a.example/1', 'in principle the rule is as stated')
    bad = ('E2', 'filing', 'https://a.example/1', 'debt must not exceed 3')
    gone = ('E3', 'filing', 'https://a.example/gone', 'in principle the rule is as stated')
    quiet = lambda *_: None
    cases = [('every citation VERIFIED exits 0', [good], 0), ('a NOT-FOUND quote exits 1', [good, bad], 1),
             ('an UNREACHABLE page exits 3', [good, gone], 3), ('NOT-FOUND beside UNREACHABLE exits 1', [bad, gone], 1),
             ('no citations exits 1', [], 1)]
    ok = 0
    for label, pairs, want in cases:
        got = run(pairs, fetch, quiet)
        ok += got == want
        print(f"  {'ok ' if got == want else 'BAD'} {label} (got {got})")
    import tempfile                                   # --pages: the same exits against a run's saved bodies, offline
    with tempfile.TemporaryDirectory() as td:
        open(os.path.join(td, 'p1.txt'), 'w').write(PAGE)
        open(os.path.join(td, 'p2.pdf'), 'wb').write(b'%PDF-1.4\n' + PAGE.encode())   # not a readable PDF; its bytes hold the quote
        json.dump({'https://a.example/1': 'p1.txt', 'https://a.example/2': 'p2.pdf'}, open(os.path.join(td, 'index.json'), 'w'))
        pdf = ('E4', 'filing', 'https://a.example/2', 'in principle the rule is as stated')
        saved = saved_pages(os.path.join(td, 'index.json'))
        for label, pairs, want in [('--pages: a quote in the saved body exits 0', [good], 0),
                                   ('--pages: a reworded quote exits 1', [good, bad], 1),
                                   ('--pages: a url the run never fetched exits 3', [good, gone], 3),
                                   ('--pages: a saved PDF is read as a PDF, never as HTML (unreadable: exits 3)', [good, pdf], 3)]:
            got = run(pairs, saved, quiet)
            ok += got == want
            cases.append(label)
            print(f"  {'ok ' if got == want else 'BAD'} {label} (got {got})")
    return ok, len(cases)


def selftest_no_poppler():
    """No pdftotext on PATH: a saved PDF is UNREACHABLE (exit 3) with one clear line, never a traceback or a bad quote; and
    no argument prints the usage (exit 2) instead of fetching."""
    import contextlib, io, tempfile
    with tempfile.TemporaryDirectory() as td:
        open(os.path.join(td, 'p.pdf'), 'wb').write(b'%PDF-1.4\n')
        json.dump({'https://a.example/p': 'p.pdf'}, open(os.path.join(td, 'index.json'), 'w'))
        path, err = os.environ.get('PATH', ''), io.StringIO()
        os.environ['PATH'] = td
        try:
            with contextlib.redirect_stderr(err):
                SAID.clear()
                rc = run([('E5', 'filing', 'https://a.example/p', 'a quote')] * 2, saved_pages(os.path.join(td, 'index.json')), lambda *_: None)
        finally:
            os.environ['PATH'] = path
        r = subprocess.run([sys.executable, '-B', os.path.abspath(__file__)], cwd=td, capture_output=True, text=True, timeout=60)
    checks = [('no pdftotext: exit 3 and one line naming poppler', rc == 3 and err.getvalue().count('Install poppler') == 1),
              ('no argument: the usage, exit 2, nothing fetched', r.returncode == 2 and r.stdout.startswith('Usage:'))]
    for label, good in checks:
        print(f"  {'ok ' if good else 'BAD'} {label}")
    return sum(g for _, g in checks), len(checks)


def selftest_sec():
    """The SEC, by a stand-in for curl and no network: requests are spaced, another host is not, and one refusal ends the asking."""
    global SEC_UA
    real_run, real_ua, at = subprocess.run, SEC_UA, []
    sec, page = 'https://www.sec.gov/Archives/', ('<p>' + PAGE + '</p>').encode() * 3

    def fake(code):
        def curl(a, **k):
            at.append((a[-1], time.monotonic()))
            bad = code != '200' and a[-1].startswith(sec)
            return type('R', (), {'returncode': 22 if bad else 0, 'stdout': b'' if bad else page, 'stderr': (code if bad else '200').encode()})()
        return curl
    checks, quote, said = [], 'in principle the rule is as stated', []
    try:
        SEC_UA = 'selftest'
        subprocess.run = fake('200')
        SEC.update(last=0.0, refused=None)
        rc = run([(f'E{i}', 'filing', f'{sec}{i}', quote) for i in range(3)], out=said.append)
        checks.append(('three filings are asked for at least 0.125 s apart', rc == 0 and len(at) == 3
                       and all(b[1] - a[1] >= SEC_WAIT * 0.99 for a, b in zip(at, at[1:]))))
        for code in ('403', '429'):
            subprocess.run = fake(code)
            SEC.update(last=0.0, refused=None)
            at.clear(); said.clear()
            rc = run([(f'E{i}', 'filing', f'{sec}{i}', quote) for i in range(3)] + [('E9', 'page', 'https://a.example/1', quote)], out=said.append)
            checks.append((f'a {code} from the SEC: one request to it, the other host still read, the refusal named, exit 3',
                           (rc, [u for u, _ in at], f'SEC REFUSED ({code}): {sec}0' in said) == (3, [sec + '0', 'https://a.example/1'], True)))
    finally:
        subprocess.run, SEC_UA = real_run, real_ua
        SEC.update(last=0.0, refused=None)
    for label, good in checks:
        print(f"  {'ok ' if good else 'BAD'} {label}")
    return sum(g for _, g in checks), len(checks)


def saved_pages(index):
    """--pages INDEX.json: {url: file} beside the saved bodies of the pages a run fetched (the Messages-API runner keeps
    them by sha256). The quote is graded against the body that run fetched, offline; a url not in the index is UNREACHABLE."""
    if not os.path.isfile(index):                     # read as empty, every citation was "UNREACHABLE, for a human"
        print(f'no such index file: {index!r} (--pages takes the index.json of a run; a path with a space needs quotes)', file=sys.stderr)
        sys.exit(2)
    base, m = os.path.dirname(os.path.abspath(index)), json.load(open(index, encoding='utf-8-sig'))
    def fetch(url):
        f = m.get(url)
        if not f:
            return None
        data = open(os.path.join(base, f), 'rb').read()
        # A saved PDF is read as page_text reads a fetched one. Read as HTML, its bytes graded every quote NOT-FOUND
        # (2026-12-22: 14 of 23 on bisb-bahrain's saved fatwa books, all VERIFIED live). VC_MUTANT=pdf-as-html restores that.
        if data[:5] == b'%PDF-' and os.environ.get('VC_MUTANT') != 'pdf-as-html':
            return pdf_text(data)
        return readable(data.decode('utf-8', errors='replace'))
    return fetch


if __name__ == '__main__' and sys.argv[1:2] == ['--selftest']:
    sys.exit(selftest())

if __name__ == '__main__':
    args = sys.argv[1:]
    fetch = page_text
    if args[:1] == ['--pages'] and len(args) > 1:
        fetch, args = saved_pages(args[1]), args[2:]
    if not args or args[0] in ('-h', '--help'):
        print(__doc__[__doc__.index('Usage:'):__doc__.index('Match rule')].rstrip())
        sys.exit(0 if args else 2)
    sys.exit(run(read_pairs(args), fetch))
