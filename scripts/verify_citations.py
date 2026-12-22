#!/usr/bin/env python3
"""Re-fetch every (url, verbatim quote) pair in a citations JSON (flat {id,tier,url,quote} list, or the one-JSON-reply
batch format from /offload-bulk: {results: [{id, <tier>: {url, quote}, secondary: [{url, quote}]}]}) and check the quote is on the page.

Usage:  python3 scripts/verify_citations.py [REFERENCE/*citations*.json]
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
  * a third of the windows was once enough, and a splice passed: a sentence about one company, its name swapped for a
    pronoun, matched most of its windows and shipped as verified;
  * a bare substring test let a segment's first or last word match part of a longer one: "must not exceed 3" verified
    against "33 percent", "0% of assets" against "30% of assets";
  * normalising keeps only a-z and 0-9, so a segment in another script (Arabic) normalised to nothing and was skipped,
    and the rest of the quote verified alone. Such a segment cannot be checked here: the quote is NOT-FOUND until it
    is checked by hand or quoted in a script this check reads.
UNREACHABLE if the fetch fails, the site serves a bot challenge, or the page is a JS shell with no
rendered text — none of which says anything about the quote. PDFs are read with `pdftotext` (poppler) when installed. Prints one line per citation and a summary line.
Only immutable documents are meaningful here (fatwas, filings). Vendor quote pages change daily and cannot be
re-verified after the fact, so run-report market data is deliberately out of scope.
"""
import glob, html, json, os, re, subprocess, sys, unicodedata, urllib.parse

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


def page_text(url):
    ua = agent_for(url)
    if ua is None:
        return None                                   # SEC without a declared agent: unreachable, never a miss
    # --fail: an HTTP error (403, 404, 429) is not the page. Without it the error page was read as the document.
    r = subprocess.run(['curl', '-sL', '--fail', '--max-time', '25', '-A', ua, url], capture_output=True)
    if r.stdout[:5] == b'%PDF-':                     # PDFs: extract text with pdftotext when available
        p = subprocess.run(['pdftotext', '-q', '-', '-'], input=r.stdout, capture_output=True)
        return re.sub(r'\s+', ' ', p.stdout.decode('utf-8', 'ignore')).lower() if p.returncode == 0 and p.stdout else None
    body = r.stdout.decode('utf-8', errors='ignore')
    if r.returncode != 0 or len(body) < 500:
        return None
    if WALL.search(body):
        return None                                   # bot wall: the page was not served, so nothing can be concluded
    t = visible(body)
    return t if len(t) >= 800 else None               # a JS shell with no rendered text is unreachable, not a miss

# A tag is `<` then a letter, `/`, `!` or `?`. A raw `<` before a space or digit ("< 30 %") is text: the old `<[^>]+>` ate every
# word up to the next `>`. Mutant (selftest only): VC_MUTANT=old-tag restores the old pattern.
TAG = r'<[^>]+>' if os.environ.get('VC_MUTANT') == 'old-tag' else r'<(?=[A-Za-z/!?])[^>]*>'


def visible(body):
    """A page's visible text, lower-cased. Tags are stripped BEFORE entities are decoded: decoded first, an escaped '<'
    in the text ("Impure Revenue &lt;5%") opened a fake tag that ate every word up to the next '>', and a quote from a
    table cell came back PARTIAL. (Eating text can also join words that were never adjacent.)"""
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', body, flags=re.S)
    t = html.unescape(re.sub(TAG, ' ', t))
    return re.sub(r'\s+', ' ', t).lower()


def verdict(quote, text):
    nz = lambda s: ' '.join(re.findall(r"[a-z0-9]+", ''.join(
        c for c in unicodedata.normalize('NFKD', s.lower()) if not unicodedata.combining(c))))   # ā = a, ﬁ = fi
    on = lambda s, t: f' {s} ' in t                       # whole words: "exceed 3" is not in "exceed 33"
    norm = f' {nz(text)} '
    raw = re.split(r'\[\s*(?:\.\.\.|…)\s*\]|\.\.\.|…|\.\s\.\s\.', quote)
    segs = [nz(s) for s in raw if nz(s)]
    words = nz(quote).split()
    wins = [' '.join(words[i:i + 6]) for i in range(0, max(1, len(words) - 5), 3)] if words else []
    hits = sum(1 for w in wins if on(w, norm))
    if any(not nz(s) and re.search(r'[^\W_]', s) for s in raw):   # letters or digits, none a-z/0-9: unreadable here
        return 'NOT-FOUND', hits, len(wins)
    pos = 0
    for s in segs:                                        # every segment, exactly, and in the page's order: two real
        i = norm.find(f' {s} ', pos)                      # sentences swapped round an ellipsis are not a quotation
        if i < 0: break
        pos = i + 1 + len(s)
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
    ('الربا حرام ... in principle the rule is as stated', 'NOT-FOUND'),   # a segment this check cannot read
    ('الربا حرام', 'NOT-FOUND'),
    ('the ḥanafī ruling on ﬁnance leases', 'VERIFIED'),      # NFKD: a decomposed accent and a ligature on one side only
    ('based on its most recent filing . . . in principle the rule is as stated', 'VERIFIED'),  # a spaced ellipsis
    ('in principle the rule is as stated … based on its most recent filing', 'PARTIAL'),     # real segments, out of order
]
PAGE = ('based on its most recent filing, acme corp’s interest-bearing liabilities remain well below 30% of its market '
        'capitalization. 1 in principle the rule is as stated. debt must not exceed 33 percent of assets, and 30% of '
        'assets is the cash limit. the Ḥanafī ruling on finance leases.')


def selftest():
    ok = 0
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
    n = len(SELFTEST) + 1 + len(checks) + e_n
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def read_pairs(files):
    pairs = []
    for f in files:
        doc = json.load(open(f))
        for c in doc.get('citations', []):          # flat format: {id, tier, url, quote}
            pairs.append((c['id'], c['tier'], c['url'], c['quote']))
        for r in doc.get('results', []):             # batch format: any {url, quote} object, keyed by its tier
            for k, b in r.items():
                if k != 'secondary' and isinstance(b, dict) and b.get('url') and b.get('quote'):
                    pairs.append((r['id'], k, b['url'], b['quote']))
            for b in r.get('secondary') or []:
                if b.get('url') and b.get('quote'):
                    pairs.append((r['id'], 'secondary', b['url'], b['quote']))
    return pairs


def run(pairs, fetch=page_text, out=print):
    """Grade every pair and return the exit code (DESIGN.md §2.4): 0 every citation VERIFIED; 1 any NOT-FOUND or PARTIAL
    (a bad quote: CI fails); 3 any UNREACHABLE and no bad quote (listed, never counted as passed: it goes to a human).
    No citations at all is 1: nothing was verified, so nothing passed."""
    cache, tally, unreached = {}, {}, []
    for qid, kind, url, quote in pairs:
        if url not in cache: cache[url] = fetch(url)
        t = cache[url]
        v, h, n = ('UNREACHABLE', 0, 0) if t is None else verdict(quote, t)
        tally[v] = tally.get(v, 0) + 1
        if v == 'UNREACHABLE': unreached.append(f'{qid} {url}')
        out(f"{qid:4} {kind:12} {v:11} {h}/{n:<3} {url}")
    out(' '.join(['SUMMARY', str(len(pairs)), 'citations |', ' | '.join(f'{k} {v}' for k, v in sorted(tally.items())),
                  '| distinct URLs', str(len(cache))]))
    if not pairs:
        out('EXIT 1: no citations read'); return 1
    if tally.get('NOT-FOUND') or tally.get('PARTIAL'):
        out('EXIT 1: a quote is NOT-FOUND or PARTIAL'); return 1
    if unreached:
        out(f'EXIT 3: {len(unreached)} UNREACHABLE, not passed, for a human: ' + '; '.join(unreached)); return 3
    out('EXIT 0: every citation VERIFIED'); return 0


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
        json.dump({'https://a.example/1': 'p1.txt'}, open(os.path.join(td, 'index.json'), 'w'))
        saved = saved_pages(os.path.join(td, 'index.json'))
        for label, pairs, want in [('--pages: a quote in the saved body exits 0', [good], 0),
                                   ('--pages: a reworded quote exits 1', [good, bad], 1),
                                   ('--pages: a url the run never fetched exits 3', [good, gone], 3)]:
            got = run(pairs, saved, quiet)
            ok += got == want
            cases.append(label)
            print(f"  {'ok ' if got == want else 'BAD'} {label} (got {got})")
    return ok, len(cases)


def saved_pages(index):
    """--pages INDEX.json: {url: file} beside the saved bodies of the pages a run fetched (the Messages-API runner keeps
    them by sha256). The quote is graded against the body that run fetched, offline; a url not in the index is UNREACHABLE."""
    base, m = os.path.dirname(os.path.abspath(index)), (json.load(open(index)) if os.path.exists(index) else {})
    def fetch(url):
        f = m.get(url)
        return visible(open(os.path.join(base, f), errors='replace').read()) if f else None
    return fetch


if sys.argv[1:2] == ['--selftest']:
    sys.exit(selftest())

if __name__ == '__main__':
    args = sys.argv[1:]
    fetch = page_text
    if args[:1] == ['--pages'] and len(args) > 1:
        fetch, args = saved_pages(args[1]), args[2:]
    sys.exit(run(read_pairs(args or sorted(glob.glob('REFERENCE/*citations*.json'))), fetch))
