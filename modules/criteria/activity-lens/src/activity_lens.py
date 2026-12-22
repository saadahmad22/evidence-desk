#!/usr/bin/env python3
"""criteria.activity-lens: the activity lookups a screen's activity block (B7) needs, run the same way each time, one JSON.

A lens: it gathers what three public sources say about one instrument and decides nothing. No PASS or FAIL comes out of it;
a criteria set's B7 (and a fork's own B11 list set, if it authors one) reads the record.

What it does, per instrument of the declared universe:
  1. Who Profits: https://www.whoprofits.org/companies/find?Text=<name>. A full-text search: it also returns companies
     whose profiles merely mention the name. Every results page is read (`&page=N`) until the count in the header is reached.
  2. AFSC Investigate: https://investigate.afsc.org/company-search?key=<name>. Each hit carries its headquarters, summary
     and whether it is on AFSC's divestment shortlist.
  3. SEC EDGAR full-text search (efts.sec.gov/LATEST/search-index) over the latest 10-K and every 10-Q or amendment filed
     since it, one query per term of the terms file, each hit with its filing URL, form, filing date and snippets taken
     from the document itself. EDGAR's search does not stem ("weapon" and "weapons" match different filings), so a plural
     is its own term. A probe query ("Securities and Exchange Commission", on every cover page) checks that each filing is
     in the index; a filing that is not was not searched, and the output says so.

The terms. Each term names an activity id of the template's activity vocabulary (`criteria/blocks.json` "activities"), and
the term's `family` in the output is that id. The default terms file is `src/terms.json`; `--terms FILE` replaces it. A
terms file may add families outside the vocabulary only by declaring each under "declared_families" with a `short` label
and a `why`; a term naming an id that is neither in the vocabulary nor declared is refused (exit 2).

The names searched. Both databases match the whole phrase, so one extra word turns a listing into "0 results": a search
for "Example Com" can return 0 where "Example" returns the listing. So each database is searched under every form in
name_forms(): any --name and the universe row's `names`, the brand (the name cut at its first corporate word), the SEC
name less its legal suffixes, ".com" put back, the first word when it is distinctive (not in GENERIC), and the title as SEC
writes it, less EDGAR's state tag (/DE/). Each query is recorded with its count. A database is "no results" only when every
form came back zero; a zero on one form while a shorter form hit is reported as such. A result is a name candidate when
its name holds one of the forms as whole words, or is held by one (a substring is not enough: "Exa" is not in "Hexagram
Air"). A candidate is a page to read, not a finding: a database also lists a parent, a namesake, or a supplier.

The one rule. A lookup that fails is recorded as failed, with its HTTP status (or the network error), `hits: null` and a
typed gap of `_CORE.md` §B3's registry (`gap`: N/A·NOTOOL for an error, N/A·PAYWALL for a 200 page that is not a results
page, a bot wall or a new layout, N/A·NOFILING for a filer with no 10-K), never as "no hits". Zero results is only what the
page itself says ("0" in Who Profits' header, AFSC's "could not find any results", EDGAR's total). Each lookup carries
`url`, `fetched_at`, `http_status`, the page's own words in `quote`, and a `cite` line, so an agent puts its own E-id in
front and cites it. One instrument per run; an agent task holds at most four runs.

Usage:
  activity_lens.py EX-CO1 --universe fixtures/universe.json [--root DIR]
        -> <root>/data/criteria.activity-lens/EX-CO1-<today>.json (-2, -3 ... if that exists)
  activity_lens.py TICKER --universe FILE [--name N ...] [--terms FILE] [--out PATH|-] [--force] [--no-snippets] [--record DIR]
  --universe FILE is required: a declared universe file, {"universe": [{"ticker", "cik", "sec_title", "names"}]}; an
  instrument not in it is refused. --name adds a form (repeatable: a brand, a former name, a parent). --out PATH writes
  there (- is stdout) and refuses to replace a file unless --force. --no-snippets skips the document fetches. --record
  DIR saves every response as DIR/responses.json (a replayable cache). Every write, --out and --record included, must
  resolve under <root>/data/criteria.activity-lens/; anything else is refused (exit 2).
Exit 0 when every lookup succeeded, 1 when any failed (the JSON is still written; `failed` lists them), 2 on bad usage.
User-Agent. SEC asks for one naming the requester with a contact address: SEC_USER_AGENT must be set, with an address, or
the run refuses (no default of any kind). That agent goes to *.sec.gov only; every other host gets the same agent with
its addresses removed, so the contact address is SEC's business only. No output records either. SEC requests are paced at
8 a second (SEC's limit is 10) across every process sharing the pace file; other sites get one request a second.
Test: src/test_activity_lens.py (invented fixtures, no network); src/mutants.py breaks the lens on purpose.
"""
import http.client, argparse, datetime as dt, gzip, html, itertools, json, os, re, sys, tempfile, time
import urllib.error, urllib.parse, urllib.request

MODULE = 'criteria.activity-lens'
HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.normpath(os.path.join(HERE, '..', '..', '..', '..'))   # modules/criteria/activity-lens/src -> root
BLOCKS = os.path.join(TEMPLATE, 'criteria', 'blocks.json')
DEFAULT_TERMS = os.path.join(HERE, 'terms.json')
UA_ENV = 'SEC_USER_AGENT'
RETRY = (429, 500, 502, 503, 504)  # a refusal (403) only deepens with retries
PACE_FILE = os.environ.get('SEC_PACE_FILE') or os.path.join(tempfile.gettempdir(), 'activity-lens-sec-pace')

WP = 'https://www.whoprofits.org/companies/find?'
AFSC = 'https://investigate.afsc.org/company-search?'
AFSC_BASE = 'https://investigate.afsc.org'
EFTS = 'https://efts.sec.gov/LATEST/search-index?'
ARCHIVES = 'https://www.sec.gov/Archives/edgar/data'
PROBE = 'Securities and Exchange Commission'          # on every 10-K and 10-Q cover page
FORMS = ('10-K', '10-K/A', '10-Q', '10-Q/A')


class UsageError(Exception):
    pass


def load_terms(path=DEFAULT_TERMS, blocks=BLOCKS):
    """[(term, family)] from a terms file: every family an activity id of blocks.json's vocabulary, or one the file
    declares under "declared_families" with a short label and a why. Anything else is refused (UsageError)."""
    try:
        vocab = set(json.load(open(blocks, encoding='utf-8'))['activities'])
    except (OSError, ValueError, KeyError) as e:
        raise UsageError(f'the activity vocabulary {blocks} is unreadable ({type(e).__name__})')
    try:
        d = json.load(open(path, encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise UsageError(f'terms file {path}: unreadable ({type(e).__name__})')
    declared = d.get('declared_families') or {}
    for k, v in declared.items():
        if not (isinstance(v, dict) and v.get('short') and v.get('why')):
            raise UsageError(f'terms file {path}: declared family {k!r} needs a short label and a why')
    out, seen = [], set()
    for t in d.get('terms') or []:
        term, fam = (t.get('term') or '').strip(), t.get('activity')
        if not term:
            raise UsageError(f'terms file {path}: a term with no text')
        if fam not in vocab and fam not in declared:
            raise UsageError(f'terms file {path}: {term!r} names {fam!r}, which is neither an activity id of {blocks} '
                             'nor a declared family')
        if term.casefold() in seen:
            raise UsageError(f'terms file {path}: {term!r} twice')
        seen.add(term.casefold())
        out.append((term, fam))
    if not out:
        raise UsageError(f'terms file {path}: no terms')
    return out


def load_universe(path):
    """{TICKER: row} from a declared universe file; each row has a ticker and a CIK."""
    try:
        rows = json.load(open(path, encoding='utf-8'))['universe']
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise UsageError(f'universe file {path}: unreadable ({type(e).__name__})')
    out = {}
    for r in rows:
        if not r.get('ticker') or not isinstance(r.get('cik'), int):
            raise UsageError(f'universe file {path}: a row needs a ticker and an integer cik: {r}')
        out[r['ticker'].upper()] = r
    return out


TERMS = load_terms() if os.path.exists(DEFAULT_TERMS) and os.path.exists(BLOCKS) else []
MAX_PAGES = 10            # Who Profits pages of 20 (200 hits); EDGAR pages of 100
MAX_DOCS = 40             # documents fetched for snippets
SNIPPETS = 3              # per term per document


# ------------------------------------------------------------------------------------------------------------ fetching
def now():
    return dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def sec_pace(gap=0.125):
    """Wait until `gap` seconds after the last SEC request made by any process sharing PACE_FILE."""
    try:
        import fcntl
        with open(PACE_FILE, 'a+') as fh:
            fcntl.flock(fh, fcntl.LOCK_EX)
            fh.seek(0)
            try:
                last = float(fh.read().strip() or 0)
            except ValueError:
                last = 0.0
            wait = last + gap - time.time()
            if wait > 0:
                time.sleep(wait)
            fh.seek(0)
            fh.truncate()
            fh.write(repr(time.time()))
            fh.flush()                                     # the lock drops when the file closes
    except OSError:
        time.sleep(gap)                                    # no pace file: pace this process alone


def sec_agent():
    """SEC_USER_AGENT, which must name the requester and carry a contact address; there is no default."""
    ua = os.environ.get(UA_ENV, '').strip()
    if not ua:
        raise UsageError(f'{UA_ENV} is not set: SEC asks every script to declare who it is, with a contact address '
                         '(e.g. "Example Research admin@example.org"); there is no default')
    if '@' not in ua:
        raise UsageError(f'{UA_ENV} must carry a contact address: SEC refuses an undeclared agent')
    if not plain_agent(ua):
        raise UsageError(f'{UA_ENV} must name the requester as well as the address')
    return ua


def plain_agent(ua):
    """The agent every host but SEC's gets: SEC_USER_AGENT with its addresses removed."""
    return ' '.join(w for w in (ua or '').split() if '@' not in w)


def is_sec(host):
    host = (host or '').lower()
    return host == 'sec.gov' or host.endswith('.sec.gov')        # not "endswith('sec.gov')": that takes notsec.gov


def agent_for(url, sec_ua):
    """The contact agent for SEC, which asks for it; a generic one everywhere else, which has no claim to the address."""
    return sec_ua if is_sec(urllib.parse.urlsplit(url).hostname) else plain_agent(sec_ua)


class Fetcher:
    """GET with retries; returns {'url','fetched_at','http_status','body','error'} and never raises on HTTP.
    replay={url: {'http_status', 'body' | 'error'}} serves saved responses instead (the test); record=DIR saves them.
    opener and sleep stand in for urlopen and time.sleep (the test drives the network code with them)."""

    def __init__(self, ua, replay=None, record=None, opener=None, sleep=None):
        self.ua, self.replay, self.record, self.last = ua, replay, record, {}
        self.opener, self.sleep = opener or urllib.request.urlopen, sleep or time.sleep
        self.saved = {}

    def get(self, url):
        if self.replay is not None:
            if url not in self.replay:
                raise KeyError(f'no saved response for {url}')
            r = self.replay[url]
            return {'url': url, 'fetched_at': r.get('fetched_at', 'replay'), 'http_status': r.get('http_status'),
                    'body': r.get('body'), 'error': r.get('error')}
        host = urllib.parse.urlsplit(url).hostname or ''
        out = None
        for attempt in range(3):
            if attempt:
                self.sleep(2.0 * attempt)                   # back off before a retry, not after the last try
            if is_sec(host):
                sec_pace()
            else:
                wait = self.last.get(host, 0) + 1.0 - time.time()
                if wait > 0:
                    self.sleep(wait)
                self.last[host] = time.time()
            out = {'url': url, 'fetched_at': now(), 'http_status': None, 'body': None, 'error': None}
            req = urllib.request.Request(url, headers={'User-Agent': agent_for(url, self.ua), 'Accept-Encoding': 'gzip'})
            try:
                with self.opener(req, timeout=40) as r:
                    b = r.read()
                    if r.headers.get('Content-Encoding') == 'gzip':
                        b = gzip.decompress(b)
                    out['http_status'], out['body'] = r.status, b.decode('utf-8', 'replace')
                    break
            except urllib.error.HTTPError as e:
                out['http_status'], out['error'] = e.code, f'HTTP {e.code} {e.reason}'
                if e.code not in RETRY:
                    break
            except (urllib.error.URLError, TimeoutError, ConnectionError, OSError, http.client.HTTPException, EOFError) as e:
                # a connection dropped mid-body (IncompleteRead), a bad status line, a truncated gzip body: a failed lookup,
                # recorded as one, never a crash that writes no JSON
                out['error'] = f'{type(e).__name__}: {e}'[:200]
        if self.record:
            self.saved[url] = {k: out[k] for k in ('fetched_at', 'http_status', 'body', 'error')}
        return out


# ---------------------------------------------------------------------------------------------------------- helpers
# A tag is `<` then a letter, `/`, `!` or `?`. A raw `<` before a space or digit ("< 30 %") is text: the old `<[^>]+>` ate every
# word up to the next `>`. Mutant: mutants.py restores the old pattern.
TAG = r'<(?=[A-Za-z/!?])[^>]*>'


def text(s):
    """Visible text of an HTML fragment: inline tags vanish (a word split by a <span> stays one word), others are a space."""
    s = re.sub(r'(?is)<(script|style|head)\b.*?</\1>', ' ', s or '')
    s = re.sub(r'(?i)</?(?:span|a|b|i|u|em|strong|font|sup|sub|ix:[a-z]+)\b[^>]*>', '', s)
    s = re.sub(TAG, ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s).replace('\xa0', ' ')).strip()


def grp(m, i=1):
    return m.group(i) if m else ''


LEGAL = {'inc', 'incorporated', 'corp', 'corporation', 'co', 'company', 'ltd', 'limited', 'plc', 'llc', 'lp', 'nv', 'sa',
         'ag', 'se', 'the'}
# words a brand stops at ("Zorvex Systems" -> "Zorvex", "EXAMPLARIA COM" -> "Examplaria"); a first word is kept even when
# it is one ("International Examplar")
CORPORATE = (LEGAL - {'the'}) | {'com', 'group', 'holdings', 'holding', 'technologies', 'technology', 'systems', 'industries',
                     'industrials', 'international', 'software', 'networks', 'platforms', 'solutions', 'enterprises',
                     'services', 'manufacturing', 'pharmaceutical', 'pharmaceuticals', 'laboratories', 'biotechnology',
                     'therapeutics', 'sciences', 'worldwide'}
# first words too common to search alone: each would bring in every namesake ("Northern", "Rocket", "Global")
GENERIC = {'american', 'national', 'federal', 'united', 'general', 'first', 'global', 'digital', 'advanced', 'applied',
           'energy', 'health', 'healthcare', 'medical', 'option', 'rocket', 'standard', 'universal', 'western', 'eastern',
           'northern', 'southern', 'pacific', 'atlantic', 'central', 'south', 'north', 'east', 'west', 'great', 'royal',
           'capital', 'security', 'mutual', 'citizens', 'community', 'home', 'premier', 'superior', 'summit', 'pinnacle',
           'alpha', 'omega', 'delta', 'apex', 'core', 'prime', 'smart', 'quantum', 'micro', 'power', 'water', 'solar',
           'green', 'blue', 'black', 'white', 'golden', 'silver', 'diamond', 'star', 'ocean', 'texas', 'california',
           'florida', 'carolina', 'taiwan', 'china', 'japan', 'india', 'mesa', 'merit', 'unity', 'joint', 'twist', 'check',
           'park', 'city', 'bank', 'trust', 'steel', 'metal', 'auto', 'motor', 'data', 'info', 'tech', 'pharma', 'life',
           'care', 'total', 'integrated', 'innovative', 'precision', 'dynamic', 'modern', 'heritage', 'liberty', 'freedom',
           'patriot', 'eagle', 'phoenix', 'franklin', 'washington', 'lincoln', 'jefferson', 'graham', 'hawkins', 'douglas',
           'brady', 'pennant', 'helios', 'acme', 'proto', 'palo', 'crown', 'atlas', 'titan', 'vision', 'signal', 'service',
           'products', 'resources'}


def tokens(s):
    """Lower-case words: "O'Examplar's" -> ['oexamplars'], "Examplaria.com Inc" -> ['examplaria', 'com', 'inc']."""
    return [w for w in re.split(r'[^a-z0-9]+', re.sub(r"['’]", '', (s or '').lower())) if w]


def holds(big, small):
    n = len(small)
    return n > 0 and any(big[i:i + n] == small for i in range(len(big) - n + 1))


def name_contains(hit, forms):
    """The forms the hit's name holds as whole words, or that hold the whole of it, legal words aside. Whole words: a
    substring test would make "Hexagram Air" a match for "Exa", and "Ovi Cranes" one for "Crane"."""
    h = [w for w in tokens(hit) if w not in LEGAL]
    out = []
    for f in forms:
        t = [w for w in tokens(f) if w not in LEGAL]
        if h and t and (holds(h, t) or holds(t, h)):
            out.append(f)
    return out


SUFFIX = re.compile(r'[\s,]+(?:inc|incorporated|corp|corporation|co|company|ltd|limited|plc|llc|l\.?p|n\.?v|s\.?a|ag|se'
                    r'|holdings?)\.?$', re.I)
STATE_TAG = re.compile(r'\s*(?:/[A-Za-z]{2,3})?/?\s*$')          # EDGAR's "/DE/", "/NV", or a bare trailing "/"


def word_case(w, first):
    """An all-capitals SEC title in the case people write it: EXA, QZV (a short first word) and initials stay capitals."""
    n = len(re.sub(r'[^A-Za-z]', '', w))
    if w.lower() in ('of', 'and', 'the', 'for'):
        return w.lower()
    if n <= 1 or (first and n <= 3):
        return w
    return '-'.join(p.capitalize() for p in w.split('-'))


def search_name(sec_name):
    """'NORTHERN EXAMPLAR CORP /DE/' -> 'Northern Examplar'; 'Examplaria.com Holdings, Inc.' -> 'Examplaria.com'."""
    s = STATE_TAG.sub('', (sec_name or '').strip()).strip(' ,.')
    prev = None
    while prev != s:
        prev, s = s, SUFFIX.sub('', s).strip(' ,')
    if s.isupper():
        s = ' '.join(word_case(w, i == 0) for i, w in enumerate(s.split()))
    return s


def name_forms(sec_name, extra=()):
    """Every form of the name to search, in order, each once: [{'name', 'from': [how it was made]}]."""
    forms = [(n, '--name') for n in extra or ()]
    if sec_name:
        legal = search_name(sec_name)
        words = legal.split()
        if words and words[0].lower() == 'the':
            words = words[1:]
        brand = []
        for w in words:
            if brand and w.lower().strip('.,') in CORPORATE:
                break
            brand.append(w)
        forms.append((' '.join(brand), 'brand'))
        forms.append((legal, 'SEC name less legal suffixes'))
        dotcom = re.sub(r'(?i)(\w)\s+com\b', r'\1.com', legal)
        if dotcom != legal:
            forms.append((dotcom, '.com put back'))
        first = re.sub(r'[^A-Za-z0-9]', '', words[0]) if words else ''
        if len(words) > 1 and len(first) >= 4 and first.lower() not in GENERIC | CORPORATE:
            forms.append((words[0], 'first word'))
        forms.append((STATE_TAG.sub('', sec_name.strip()), 'SEC title as written'))
    out = {}
    for n, how in forms:
        n = ' '.join((n or '').split())
        if n:
            out.setdefault(n.casefold(), {'name': n, 'from': []})['from'].append(how)
    return list(out.values())


def cite(label, r, quote):
    q = quote or r.get('error') or ''
    return f'module={MODULE} label="{label}" url={r["url"]} http={r["http_status"]} quote="{q}"'


def lookup(what, r):
    return {'what': what, 'url': r['url'], 'fetched_at': r['fetched_at'], 'http_status': r['http_status'],
            'status': None, 'error': r['error'], 'gap': None, 'result_count': None, 'hits': None, 'quote': None}


def fail(rec, why, gap='N/A·NOTOOL'):
    """A lookup that did not happen: failed, with a typed gap of _CORE.md §B3 (NOTOOL an error, PAYWALL a bot wall)."""
    rec.update(status='failed', error=why, gap=gap, result_count=None, hits=None)
    return rec


# ------------------------------------------------------------------------------------------------------- Who Profits
def whoprofits(f, name, forms=None):
    forms = forms or [name]
    url = WP + urllib.parse.urlencode({'Text': name})
    rec, hits, pages, n = None, [], 0, None
    for page in range(1, MAX_PAGES + 1):
        r = f.get(url if page == 1 else f'{url}&page={page}')
        if rec is None:
            rec = lookup(f"Who Profits company search for '{name}'", r)
        if r['http_status'] != 200:
            why = f"page {page}: {r['error'] or 'HTTP ' + str(r['http_status'])}"
            if page == 1:
                return fail(rec, why)
            rec.update(status='partial', error=why, result_count=n, hits=hits, pages_read=page - 1)   # what was read
            return rec
        body = r['body'] or ''
        m_n = re.search(r'search-results-number">\s*([\d,]+)\s*<', body)
        m_t = re.search(r'search-results-title">([^<]*)<', body)
        if not (m_n and m_t):
            return fail(rec, f'page {page}: HTTP 200 but not a results page (no "Search Results" header: a bot wall or '
                             'a new layout)', 'N/A·PAYWALL')
        n = int(m_n.group(1).replace(',', ''))
        if page == 1:
            rec['quote'] = f'{n} {text(m_t.group(1))}'
        rows = body[m_t.end():].split('<tr>')[1:]
        got = 0
        for row in rows:
            m = re.search(r'href="(https://www\.whoprofits\.org/companies/company/\d+[^"]*)"[^>]*>(.*?)</a>', row, re.S)
            if not m:
                continue
            cells = re.findall(r'<td[^>]*>(.*?)</td>', row, re.S) + ['', '', '', '']
            links = lambda c: [text(a) for a in re.findall(r'<a[^>]*>(.*?)</a>', c, re.S)]
            nm = text(m.group(2).split('<br')[0])                # the Hebrew name follows the <br>
            held = name_contains(nm, forms)
            hits.append({'name': nm, 'url': m.group(1), 'name_match': bool(held), 'name_contains': held,
                         'traded': links(cells[2]),
                         'headquarters': links(cells[3]),
                         'categories': [text(a) for a in re.findall(r"Category=\d+[^>]*>(.*?)</a>", row, re.S)]})
            got += 1
        pages = page
        if len(hits) >= n or not got:
            break
    rec.update(result_count=n, hits=hits, pages_read=pages)
    if len(hits) != n:
        rec.update(status='partial', error=f'the header says {n} results; {len(hits)} were read in {pages} page(s)')
    else:
        rec['status'] = 'ok'
    return rec


# ------------------------------------------------------------------------------------------------------------- AFSC
def afsc(f, name, forms=None):
    forms = forms or [name]
    r = f.get(AFSC + urllib.parse.urlencode({'key': name}))
    rec = lookup(f"AFSC Investigate company search for '{name}'", r)
    if r['http_status'] != 200:
        return fail(rec, r['error'] or f"HTTP {r['http_status']}")
    body = r['body'] or ''
    view = body.find('view-afsc-company-search')
    if view < 0:
        return fail(rec, 'HTTP 200 but not a company-search results page (a bot wall or a new layout)', 'N/A·PAYWALL')
    body = body[view:]
    none = re.search(r'class="no-result-text">(.*?)<br', body, re.S)
    m_n = re.search(r'Displaying (\d+) match(?:es)? found\.?', body)
    if none and not m_n:
        rec.update(status='ok', result_count=0, hits=[], quote=text(none.group(1)))
        return rec
    if not m_n:
        return fail(rec, 'HTTP 200 but neither "Displaying N matches found" nor "could not find any results" is on it')
    n = int(m_n.group(1))
    short = set(re.findall(r'href="(/company/[^"]+)"', grp(re.search(r'divestment-listing">(.*?)</ul>', body, re.S))))
    hits = []
    for row in body.split('<div class="views-row">')[1:]:
        m = re.search(r'views-field-title">.*?href="(/company/[^"]+)"[^>]*>(.*?)</a>', row, re.S)
        if not m:
            continue
        field = lambda k: grp(re.search(rf'views-field-field-company-{k}">.*?field-content">(.*?)</span>\s*</div>', row,
                                        re.S))
        nm = text(m.group(2))
        held = name_contains(nm, forms)
        hits.append({'name': nm, 'url': AFSC_BASE + m.group(1), 'name_match': bool(held), 'name_contains': held,
                     'headquarters': text(field('headquarters')), 'issues': [text(x) for x in re.findall(
                         r'<li[^>]*>(.*?)</li>', field('issues'), re.S)], 'summary': text(field('summary')),
                     'bds_divestment_shortlist': m.group(1) in short})
    rec.update(result_count=n, hits=hits, quote=text(m_n.group(0)))
    if len(hits) != n:
        rec.update(status='partial', error=f'the page says {n} matches; {len(hits)} rows were read')
    else:
        rec['status'] = 'ok'
    return rec


# ---------------------------------------------------------------------------------------------------- EDGAR full text
def scope(sub):
    """The latest 10-K and every 10-K/10-Q (or amendment) filed on or after it, newest first; None without a 10-K."""
    rc = sub['filings']['recent']
    rows = [{'form': rc['form'][i], 'filing_date': rc['filingDate'][i], 'accession': rc['accessionNumber'][i],
             'report_date': rc['reportDate'][i], 'primary_document': rc['primaryDocument'][i]}
            for i in range(len(rc['form'])) if rc['form'][i] in FORMS]
    rows.sort(key=lambda x: (x['filing_date'], x['accession']), reverse=True)
    k = next((x for x in rows if x['form'] == '10-K'), None)
    return None if k is None else [x for x in rows if x['filing_date'] >= k['filing_date']]


def efts_url(q, cik, start, end, frm=0):
    p = {'q': f'"{q}"', 'ciks': f'{cik:010d}', 'forms': '10-K,10-Q', 'dateRange': 'custom', 'startdt': start, 'enddt': end}
    if frm:
        p['from'] = frm
    return EFTS + urllib.parse.urlencode(p, quote_via=urllib.parse.quote, safe=',')


def efts(f, q, cik, start, end):
    """One phrase over the scope, every page. -> (record, raw hits) ; the record is failed on any error."""
    raw, total, rec = [], None, None
    for page in range(MAX_PAGES):
        r = f.get(efts_url(q, cik, start, end, page * 100))
        if rec is None:
            rec = lookup(f'EDGAR full-text search for "{q}"', r)
        if r['http_status'] != 200:
            return fail(rec, f"page {page + 1}: {r['error'] or 'HTTP ' + str(r['http_status'])}"), None
        try:
            d = json.loads(r['body'])
            hits, total = d['hits']['hits'], d['hits']['total']
        except (ValueError, KeyError, TypeError) as e:
            return fail(rec, f'HTTP 200 but not EDGAR search JSON ({type(e).__name__})'), None
        raw += hits
        if page == 0:
            rec['quote'] = json.dumps({'total': total})
        if not hits or len(raw) >= total['value']:
            break
    rec['result_count'] = total['value']
    if len(raw) < total['value'] or total.get('relation') != 'eq':
        rec.update(status='partial', error=f"EDGAR reports {total['value']} ({total.get('relation')}); {len(raw)} were read")
    else:
        rec['status'] = 'ok'
    return rec, raw


def term_re(term, loose=False):
    words = (r'[^A-Za-z0-9]+' if loose else r'\s+').join(re.escape(w) for w in term.split())
    return re.compile(rf'(?<![A-Za-z0-9]){words}(?![A-Za-z0-9])', re.I)


def snippets(doc_text, term, width=150):
    """(occurrences, snippets, how). EDGAR's index drops punctuation, so a phrase it matched may only be there across a
    comma ("earnings before interest, income taxes"); that is reported as such, never as the phrase."""
    how, ms = 'exact', list(term_re(term).finditer(doc_text))
    if not ms and ' ' in term:
        how, ms = 'across punctuation', list(term_re(term, loose=True).finditer(doc_text))
    out = []
    for m in ms:
        a, b = max(0, m.start() - width), min(len(doc_text), m.end() + width)
        snip = ('…' if a else '') + doc_text[a:b] + ('…' if b < len(doc_text) else '')
        if snip not in out:                                # a paragraph a filing repeats is shown once
            out.append(snip)
        if len(out) == SNIPPETS:
            break
    return len(ms), out, how


def edgar(f, cik, today, want_snippets=True, label='activity', terms=None):
    terms = TERMS if terms is None else terms
    sub_url = f'https://data.sec.gov/submissions/CIK{cik:010d}.json'
    sec = {'source': 'SEC EDGAR full-text search (efts.sec.gov), over the filer\'s filings listed by ' + sub_url,
           'status': None, 'error': None, 'gap': None, 'scope': None, 'coverage': None, 'terms': [], 'documents_fetched': 0}
    r = f.get(sub_url)
    if r['http_status'] != 200:
        sec.update(status='failed', error=f"submissions: {r['error'] or 'HTTP ' + str(r['http_status'])}", gap='N/A·NOTOOL')
        return sec, None
    try:
        sub = json.loads(r['body'])
        filings = scope(sub)
    except (ValueError, KeyError, TypeError) as e:
        sec.update(status='failed', error=f'submissions: HTTP 200 but unreadable ({type(e).__name__})', gap='N/A·NOTOOL')
        return sec, None
    if not filings:
        sec.update(status='failed', error='no 10-K among the filer\'s recent EDGAR filings (a 20-F or 40-F filer is outside '
                                          'this search; read its annual report by hand)', gap='N/A·NOFILING')
        return sec, sub.get('name')
    start, end = filings[-1]['filing_date'], today
    base = lambda acc: f'{ARCHIVES}/{cik}/{acc.replace("-", "")}'
    for x in filings:
        x['document_url'] = f"{base(x['accession'])}/{x['primary_document']}"
        x['index_url'] = f"{base(x['accession'])}/{x['accession']}-index.htm"
    sec['scope'] = {'forms': '10-K,10-Q (amendments included)', 'startdt': start, 'enddt': end, 'filings': filings}
    in_scope = {x['accession'] for x in filings}

    # coverage: a filing the index does not hold yet was not searched, whatever the terms return
    prec, praw = efts(f, PROBE, cik, start, end)
    seen = {h['_source'].get('adsh') for h in praw or []}
    if prec['status'] == 'failed':
        sec['coverage'] = {'probe': prec, 'indexed': None, 'not_indexed': None}
    else:
        sec['coverage'] = {'probe': {k: prec[k] for k in ('what', 'url', 'fetched_at', 'http_status', 'status', 'quote')},
                           'indexed': [x['accession'] for x in filings if x['accession'] in seen],
                           'not_indexed': [x['accession'] for x in filings if x['accession'] not in seen]}

    docs = {}                                              # document_url -> [hit records needing snippets]
    for term, family in terms:
        rec, raw = efts(f, term, cik, start, end)
        rec.update(term=term, family=family, query=f'"{term}"')
        if raw is not None:
            hits = []
            for h in raw:
                s = h.get('_source', {})
                acc, _, doc = h.get('_id', '').partition(':')
                acc = s.get('adsh') or acc
                hit = {'accession': acc, 'form': s.get('form'), 'file_type': s.get('file_type'),
                       'description': s.get('file_description'), 'filing_date': s.get('file_date'),
                       'period_ending': s.get('period_ending'), 'document': doc,
                       'document_url': f'{base(acc)}/{doc}', 'filing_index_url': f'{base(acc)}/{acc}-index.htm',
                       'in_scope': acc in in_scope, 'occurrences': None, 'match': None, 'snippets': None,
                       'snippet_note': None}
                hits.append(hit)
                docs.setdefault(hit['document_url'], []).append((term, hit))
            hits.sort(key=lambda x: (x['filing_date'] or '', x['document']), reverse=True)
            rec['hits'] = hits
        rec['cite'] = cite(f'{label} efts {term}', rec, rec['quote'])
        sec['terms'].append(rec)

    snippet_fails = []
    for i, (url, pairs) in enumerate(sorted(docs.items(), key=lambda kv: (-len(kv[1]), kv[0]))):   # most terms first
        if not want_snippets:
            note = 'snippets not fetched (--no-snippets)'
        elif i >= MAX_DOCS:
            note = f'snippets not fetched: over the {MAX_DOCS}-document cap; open the document'
        else:
            d = f.get(url)
            sec['documents_fetched'] += 1
            if d['http_status'] != 200:
                note = f"document fetch failed: {d['error'] or 'HTTP ' + str(d['http_status'])}"
                snippet_fails.append(f"edgar_fts snippets: {url}: {d['error'] or 'HTTP ' + str(d['http_status'])}")
            else:
                t = text(d['body'])
                for term, hit in pairs:
                    hit['occurrences'], hit['snippets'], how = snippets(t, term)
                    hit['match'] = how if hit['occurrences'] else 'not in the visible text'
                    if not hit['occurrences']:
                        hit['snippet_note'] = ('EDGAR matched this document, but the term is not in its visible text '
                                               '(hidden XBRL, or split by markup): open the document')
                    elif how != 'exact':
                        hit['snippet_note'] = (f'the phrase is not in the text as written; it is there {how} (EDGAR '
                                               'ignores punctuation), so read the snippets before counting it')
                continue
        for _, hit in pairs:
            hit['snippet_note'] = note

    failed = [t for t in sec['terms'] if t['status'] != 'ok']
    sec['snippet_failures'] = snippet_fails
    if prec['status'] == 'failed':
        sec.update(status='partial', error='the index-coverage probe failed: which filings were searched is unknown')
    elif sec['coverage']['not_indexed'] or failed:
        sec['status'] = 'partial'
    else:
        sec['status'] = 'ok'
    return sec, sub.get('name')


# ------------------------------------------------------------------------------------------------------------ the run
def settle(src):
    """A database's status and outcome over every name form searched, its name candidates, and each zero a shorter form
    contradicts. "no results on any form" needs every form searched and zero; a form that failed leaves it unsettled."""
    xs = src['searches']
    st = [x['status'] for x in xs]
    src['status'] = ('failed' if not st or all(x == 'failed' for x in st) else
                     'ok' if all(x == 'ok' for x in st) else 'partial')
    got = [x for x in xs if x['status'] != 'failed' and x['result_count']]
    src['outcome'] = ('results' if got else 'no results on any form' if st and all(x == 'ok' for x in st) else
                      'not settled')
    cands = {}
    for x in xs:
        for h in (x['hits'] or []) if x['status'] != 'failed' else []:
            if h['name_match']:
                c = cands.setdefault(h['url'], {**{k: v for k, v in h.items() if k != 'name_match'}, 'returned_by': []})
                c['returned_by'].append(x['name'])
    src['candidates'] = list(cands.values())
    words = lambda n: set(tokens(n)) - LEGAL
    src['zero_while_a_shorter_name_hit'] = [
        {'zero': z['name'], 'url': z['url'], 'shorter': [{'name': g['name'], 'result_count': g['result_count']}
                                                         for g in got if words(g['name']) <= words(z['name'])]}
        for z in xs if z['status'] == 'ok' and z['result_count'] == 0]
    src['zero_while_a_shorter_name_hit'] = [z for z in src['zero_while_a_shorter_name_hit'] if z['shorter']]
    return src


def summarise_db(key, label, src, failed):
    xs = src['searches']
    if not xs:
        failed.append(f"{key}: {src['error']}")
        return f"{label}: FAILED, {src['error']}: not searched, NOT 'no hits'"
    parts = []
    for x in xs:
        if x['status'] == 'failed':
            parts.append(f"'{x['name']}' FAILED, {x['error']} (http {x['http_status']}): not searched, NOT 'no hits'")
            failed.append(f"{key} '{x['url']}': {x['error']} (http {x['http_status']})")
            continue
        parts.append(f"'{x['name']}' {x['result_count']} result(s) {x['url']} (page: \"{x['quote']}\")")
        if x['status'] == 'partial':
            parts[-1] += f' PARTIAL: {x["error"]}'
            failed.append(f"{key} '{x['url']}': partial, {x['error']}")
    txt = f'{label}: {len(xs)} name form(s) searched: ' + '; '.join(parts) + '. '
    if src['outcome'] == 'no results on any form':
        return txt + f'No results on any of the {len(xs)} form(s).'
    if src['outcome'] == 'not settled':
        return txt + "NOT 'no hits': a form failed and the others returned none."
    c = src['candidates']
    if c:
        txt += f'{len(c)} name candidate(s), each a page to read, not a finding: ' + '; '.join(
            f"{h['name']} {h['url']} (its name and {', '.join(repr(n) for n in h['name_contains'])} share whole words"
            + ('; on the BDS divestment shortlist' if h.get('bds_divestment_shortlist') else '') + ')' for h in c) + '. '
    else:
        txt += ("No result's name shares whole words with a searched form; the results may still concern the company (a "
                'parent, a subsidiary, a profile that mentions it): read them. ')
    for z in src['zero_while_a_shorter_name_hit']:
        txt += (f"'{z['zero']}' returned 0 while " + ', '.join(f"'{g['name']}' returned {g['result_count']}"
                                                             for g in z['shorter'])
                + ': the site matches the whole phrase, so that zero clears nothing. ')
    return txt.strip()


def summarise(out):
    s, failed = {}, []
    for key, label in (('whoprofits', 'Who Profits'), ('afsc', 'AFSC Investigate')):
        s[key] = summarise_db(key, label, out[key], failed)
    e = out['edgar_fts']
    if e['scope'] is None:
        s['edgar_fts'] = f"EDGAR full-text search: FAILED, {e['error']}: not searched, NOT 'no hits'"
        failed.append(f"edgar_fts: {e['error']}")
    else:
        fl = e['scope']['filings']
        cov = e['coverage']
        txt = (f"EDGAR full-text search: {len(e['terms'])} terms over {len(fl)} filing(s) "
               f"({'; '.join(x['form'] + ' ' + x['filing_date'] + ' ' + x['accession'] for x in fl)}), "
               f"{e['scope']['startdt']} to {e['scope']['enddt']}. ")
        if cov['not_indexed'] is None:
            txt += 'Index coverage UNKNOWN (the probe failed). '
            failed.append(f"edgar_fts coverage probe: {cov['probe']['error']} (http {cov['probe']['http_status']})")
        elif cov['not_indexed']:
            txt += f"NOT IN THE INDEX, so NOT SEARCHED: {', '.join(cov['not_indexed'])}. "
            failed.extend(f'edgar_fts: filing {a} is not in the full-text index yet: its text was not searched'
                          for a in cov['not_indexed'])
        else:
            txt += 'Every filing is in the index. '
        hit = [t for t in e['terms'] if t['status'] != 'failed' and t['hits']]
        zero = [t['term'] for t in e['terms'] if t['status'] == 'ok' and not t['hits']]
        bad = [t for t in e['terms'] if t['status'] != 'ok']
        if hit:
            txt += 'Hits: ' + '; '.join(
                f"{t['term']} ({len(t['hits'])} document(s): " + ', '.join(
                    f"{h['form']} {h['filing_date']} {h['file_type']}" for h in t['hits'][:6]) +
                (' …' if len(t['hits']) > 6 else '') + ')' for t in hit) + '. '
        txt += f"No hits: {', '.join(zero) if zero else 'none'}. "
        if bad:
            txt += 'FAILED or PARTIAL (not "no hits"): ' + '; '.join(f"{t['term']}: {t['error']}" for t in bad) + '.'
            failed.extend(f"edgar_fts '{t['term']}': {t['error']} (http {t['http_status']})" for t in bad)
        if e.get('snippet_failures'):
            txt += f" {len(e['snippet_failures'])} hit document(s) would not load, so their hits have no snippets."
            failed.extend(e['snippet_failures'])
        s['edgar_fts'] = txt.strip()
    return s, failed


def typed_gaps(out):
    """Every lookup left short (partial) carries N/A·NOTOOL for what it could not read; a source whose searches did not all
    succeed carries the gap of its first one that failed, else NOTOOL. ok -> None."""
    for key in ('whoprofits', 'afsc'):
        for x in out[key]['searches']:
            if x['status'] == 'partial' and not x.get('gap'):
                x['gap'] = 'N/A·NOTOOL'
        bad = [x for x in out[key]['searches'] if x['status'] != 'ok']
        out[key]['gap'] = None if out[key]['searches'] and not bad else (bad[0]['gap'] if bad else 'N/A·NOTOOL')
    e = out['edgar_fts']
    for t in e['terms']:
        if t['status'] == 'partial' and not t.get('gap'):
            t['gap'] = 'N/A·NOTOOL'
    if e['status'] != 'ok' and not e.get('gap'):
        e['gap'] = 'N/A·NOTOOL'


def run(f, ticker, cik, names=None, today=None, want_snippets=True, sec_title=None, terms=None, cik_source='universe'):
    """One instrument of the declared universe: its CIK and SEC title come from the universe row, never from a lookup."""
    today = today or dt.date.today().isoformat()
    out = {'module': MODULE, 'schema': 2, 'ticker': ticker.upper(), 'run_at': now(),
           'company': {'cik': cik, 'cik_source': cik_source, 'sec_name': sec_title, 'search_names': None,
                       'name_forms': None},
           'complete': None, 'failed': None, 'summary': None,
           'whoprofits': {'source': 'Who Profits company database (https://www.whoprofits.org), full-text company search',
                          'status': None, 'searches': []},
           'afsc': {'source': 'AFSC Investigate (https://investigate.afsc.org) company search', 'status': None,
                    'searches': []},
           'edgar_fts': None}
    pre = []
    out['edgar_fts'], sec_name = edgar(f, cik, today, want_snippets, ticker.upper(), terms)
    out['company']['sec_name'] = out['company']['sec_name'] or sec_name
    forms = name_forms(out['company']['sec_name'], names)
    out['company'].update(search_names=[x['name'] for x in forms], name_forms=forms)
    every = out['company']['search_names']
    for x in forms:
        for key, fn in (('whoprofits', whoprofits), ('afsc', afsc)):
            rec = fn(f, x['name'], every)
            rec.update(name=x['name'], name_from=x['from'])
            rec['cite'] = cite(f"{ticker.upper()} {key} {x['name']}", rec, rec['quote'])
            out[key]['searches'].append(rec)
    for key in ('whoprofits', 'afsc'):
        settle(out[key])
        if not out[key]['searches']:
            out[key]['error'] = 'no name to search: ' + ('; '.join(pre) or 'no SEC name and no --name')
    out['summary'], failed = summarise(out)
    out['failed'] = pre + [x for x in failed if x not in pre]
    out['complete'] = not out['failed']
    typed_gaps(out)
    return out


def write_new(doc, path, force=False):
    """Write doc at path, or at the first free <stem>-2, -3 ... beside it: a record is never replaced unless forced. Mode
    'x' makes the check and the create one step, so two runs of one ticker at once cannot take the same name. -> path"""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    if force:
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(doc)
        return path
    stem, ext = os.path.splitext(path)
    for i in itertools.count(1):
        p = path if i == 1 else f'{stem}-{i}{ext}'
        try:
            with open(p, 'x', encoding='utf-8') as fh:
                fh.write(doc)
            return p
        except FileExistsError:
            continue


def default_out(ticker, today, root='.'):
    """<root>/data/criteria.activity-lens/<TICKER>-<date>.json: runtime data lives only under data/<module-id>/."""
    return os.path.join(root, 'data', MODULE, f'{ticker}-{today}.json')


def data_dir(root):
    """<root>/data/criteria.activity-lens, resolved: the only folder the lens writes into."""
    return os.path.realpath(os.path.join(root, 'data', MODULE))


def under_data(path, root):
    """True when path resolves (symlinks and '..' followed) inside data_dir(root)."""
    d, p = data_dir(root), os.path.realpath(path)
    return p == d or p.startswith(d + os.sep)


def safe_ticker(t):
    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9.\-]{0,19}', t or ''):
        raise UsageError(f'ticker {t!r}: letters, digits, dot or dash (it names a file under data/)')
    return t.upper()


def main(argv=None, fetcher=None, today=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('ticker')
    ap.add_argument('--universe', required=True, help='the declared universe file (JSON: {"universe": [{"ticker", "cik", '
                                                      '"sec_title", "names"}]}); an instrument not in it is refused')
    ap.add_argument('--terms', default=DEFAULT_TERMS, help='the terms file (default src/terms.json); every family an '
                                                           'activity id of criteria/blocks.json, or declared in the file')
    ap.add_argument('--blocks', default=BLOCKS, help=argparse.SUPPRESS)
    ap.add_argument('--name', action='append', help='a name to search on Who Profits and AFSC, besides the forms made '
                                                    'from the SEC name (repeatable: a brand, a former name, a parent)')
    ap.add_argument('--root', default='.', help='the fork root; the record goes under <root>/data/criteria.activity-lens/')
    ap.add_argument('--out', help='output path under <root>/data/criteria.activity-lens/, or - for stdout (default '
                                  '<TICKER>-<date>.json there, -2 ... when taken); a path outside it is refused')
    ap.add_argument('--force', action='store_true', help='let --out replace an existing file')
    ap.add_argument('--no-snippets', action='store_true', help='skip fetching the hit documents')
    ap.add_argument('--record', metavar='DIR', help='save every response as DIR/responses.json, a cache a test can '
                                                    'replay; DIR must be under <root>/data/criteria.activity-lens/')
    a = ap.parse_args(argv)
    for flag, path in (('--out', a.out if a.out != '-' else None), ('--record', a.record)):
        if path is not None and not under_data(path, a.root):
            ap.error(f'{flag} {path}: outside {data_dir(a.root)}; runtime data is written only under '
                     f'<root>/data/{MODULE}/ (--root sets the root)')
    if a.out and a.out != '-' and os.path.exists(a.out) and not a.force:
        ap.error(f'{a.out} exists: a record is not replaced (pass --force to replace it, or another --out)')
    try:
        ua = sec_agent()
        ticker = safe_ticker(a.ticker)
        terms = load_terms(a.terms, a.blocks)
        uni = load_universe(a.universe)
        if ticker not in uni:
            raise UsageError(f'{ticker} is not in the universe file {a.universe}: only a declared instrument is searched')
    except UsageError as e:
        ap.error(str(e))
    row = uni[ticker]
    f = fetcher or Fetcher(ua, record=a.record)                    # the test passes a replaying one
    today = today or dt.date.today().isoformat()   # the test pins it: its fixtures are keyed on a fixed date window
    names = list(row.get('names') or []) + list(a.name or [])
    out = run(f, ticker, row['cik'], names or None, today, not a.no_snippets, row.get('sec_title'), terms)
    doc = json.dumps(out, indent=1, ensure_ascii=False) + '\n'
    if a.out == '-':
        sys.stdout.write(doc)
    else:
        # --force replaces only a file --out names: the default dated record is never replaced, it gets -2, -3
        p = write_new(doc, a.out or default_out(out['ticker'], today, a.root), a.force and bool(a.out))
        print(p, file=sys.stderr)
    if a.record:
        os.makedirs(a.record, exist_ok=True)
        with open(os.path.join(a.record, 'responses.json'), 'w', encoding='utf-8') as fh:
            json.dump(f.saved, fh, ensure_ascii=False)
    for k in ('whoprofits', 'afsc', 'edgar_fts'):
        print(f'{out["ticker"]} {out["summary"][k]}'[:600], file=sys.stderr)
    if out['failed']:
        print(f'{out["ticker"]}: INCOMPLETE, {len(out["failed"])} failed lookup(s): ' + ' | '.join(out['failed'])[:800],
              file=sys.stderr)
    return 0 if out['complete'] else 1


if __name__ == '__main__':
    sys.exit(main())
