#!/usr/bin/env python3
"""SEC XBRL facts for a filer, cached response by response: companyfacts, the submissions list, and the XBRL instance of
any periodic filing newer than companyfacts' newest (the filings input, kind `filings`; module `input.sec-companyfacts`).
Deterministic: no model reads a number. Standard library and this folder only.

What it does, per CIK:
  * companyfacts (data.sec.gov/api/xbrl/companyfacts) as served, and the submissions list (data.sec.gov/submissions).
  * companyfacts can lag EDGAR by a quarter: a 10-Q or 10-K on the submissions list that companyfacts holds no fact from,
    filed on or after its newest, is read from its own XBRL instance (the filing's index.json names it: the extracted
    *_htm.xml of an inline filing) and its non-dimensional facts are merged in, flagged COMPANYFACTS_LAGGED. One that
    cannot be read flags STALE_COMPANYFACTS and marks the filer unscorable: a reader must not score last quarter as this
    one.
  * the cover count (dei:EntityCommonStockSharesOutstanding): a filer with several share classes tags it per class, which
    companyfacts omits; when companyfacts' newest cover predates the latest periodic period, the latest filing's instance
    is read and its class rows kept (summed by the reader), flagged COVER_SHARES_SUMMED_BY_CLASS.
  * a capital-expenditure line tagged with the filer's own element (companyfacts carries only standard taxonomies):
    capex_ext() reads the latest 10-K and the 10-Q after it, and returns the one company-specific tag whose name reads as
    a purchase of property and equipment (CAPEX_EXT_RX, not CAPEX_EXT_NOT) with a fiscal-year value in that 10-K. Two or
    more candidates are ambiguous: none is used.

The cache. Every response body is kept exactly as received, gzipped, at <cache>/<kind>/<key><ext>.gz, and a saved
response is re-read, never fetched again; <cache>/fetch_log.json records each fetch's URL, bytes, sha256 and time (never
the User-Agent). Offline (--offline, or Cache(offline=True)) reads the cache only: a miss is the typed code
OFFLINE_NOT_CACHED, never a fetch. Data lives under data/<module-id>/ of the fork (--root), never beside this script.

Identity. SEC's fair-access policy asks every automated request to name a contact. This reads SEC_USER_AGENT through
sec_balance_sheet_screen.user_agent() and refuses to fetch without it: there is no default User-Agent of any kind. A
request goes only to sec.gov or a host under it (by host name, never a substring of the URL); any other host is refused.
Pacing is sec_balance_sheet_screen.get()'s, under SEC's 10-per-second ceiling.

Usage:
  export SEC_USER_AGENT='<your name or organisation> <your contact email>'     # you type this one, before you start an agent
  python3 scripts/sec_companyfacts.py fetch --cik N [--root DIR] [--cache DIR] [--offline]
        companyfacts, submissions and the newer filings' instances for one filer; prints what was merged and flagged
  python3 scripts/sec_companyfacts.py --selftest      fixed instances and stubbed fetches, no network
"""
import calendar, datetime as dt, gzip, hashlib, json, os, re, sys, urllib.parse
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.append(HERE)                                # appended, never prepended: nothing here may shadow the stdlib
import sec_balance_sheet_screen as sbs               # noqa: E402  user_agent() (refuses without one) and get() (paced)

MODULE = 'input.sec-companyfacts'
ANNUAL_FORMS = {'10-K', '10-K/A', '20-F', '20-F/A', '40-F', '40-F/A'}
QUARTERLY_FORMS = {'10-Q', '10-Q/A'}
ALL_FORMS = ANNUAL_FORMS | QUARTERLY_FORMS
PERIODIC = {'10-K', '10-Q', '20-F', '40-F'}
X_I = '{http://www.xbrl.org/2003/instance}'
X_DI = '{http://xbrl.org/2006/xbrldi}'
# a company-specific capex element: the name must read as a purchase of PP&E, and not as an accrual or a sale
CAPEX_EXT_RX = re.compile(r'^(?:Payments?(?:To|For)?(?:Acquire|Purchases?)?(?:Of)?|Purchases?(?:Of)?|Additions?(?:To|Of)?|'
                          r'CapitalExpenditures?(?:For|On)?)(?:Property|Properties)(?:Plant)?(?:And)?Equipment'
                          r'(?:AndSoftware|AndIntangibleAssets?|AndOther)?(?:Net|Gross)?'
                          r'(?:IncludingDiscontinuedOperations|ContinuingOperations)?$|^CapitalExpenditures?$')
CAPEX_EXT_NOT = re.compile(r'Accru|Unpaid|Incurred|NotYetPaid|Noncash|Payable|Liabilit|Financed|Proceeds|Sale|Disposal')


# ============================================================================================================ dates, facts
def D(s):
    return dt.date.fromisoformat(s) if isinstance(s, str) else s


def days(a, b):
    return (D(b) - D(a)).days


def years_back(d, n):
    d = D(d)
    y = d.year - n
    return dt.date(y, d.month, min(d.day, calendar.monthrange(y, d.month)[1]))


def tag_facts(cf, tag, unit, tax='us-gaap'):
    """(facts, unit or 'OTHER_UNIT:...'). 'ext:Name' is a company-specific tag read from a filing's instance."""
    if ':' in tag:
        tax, tag = tag.split(':', 1)
    node = ((cf.get('facts') or {}).get(tax) or {}).get(tag)
    if not node:
        return [], None
    units = node.get('units') or {}
    if unit in units:
        return units[unit], unit
    return [], 'OTHER_UNIT:' + ','.join(sorted(units))


def dur(f):
    return days(f['start'], f['end']) if f.get('start') else None


def is_annual(f):
    """A fiscal year: an annual form, fp FY, 350-380 days (a Q4 or a stub period inside a 10-K is not a year)."""
    return f.get('form') in ANNUAL_FORMS and f.get('fp') == 'FY' and bool(f.get('start')) and 350 <= dur(f) <= 380


def latest_filed(fs):
    return max(fs, key=lambda f: (f.get('filed', ''), f.get('accn', '')))


def taxonomy_state(cf):
    """('US_GAAP' | 'IFRS_TAGS' | 'NO_SEC_XBRL', latest us-gaap FY end, latest ifrs-full FY end)."""
    def latest(tax):
        best = ''
        for node in ((cf.get('facts') or {}).get(tax) or {}).values():
            for rows in (node.get('units') or {}).values():
                for f in rows:
                    if f.get('fp') == 'FY' and f.get('form') in ANNUAL_FORMS and f['end'] > best:
                        best = f['end']
        return best
    us, ifrs = latest('us-gaap'), latest('ifrs-full')
    if not us and not ifrs:
        return 'NO_SEC_XBRL', us, ifrs
    if ifrs > us:
        return 'IFRS_TAGS', us, ifrs
    return 'US_GAAP', us, ifrs


# ============================================================================================================ the cache
def sec_host(url):
    """True only when the URL's host is sec.gov or under it (a substring test would pass any URL that mentions it)."""
    h = (urllib.parse.urlsplit(url).hostname or '').lower()
    return h == 'sec.gov' or h.endswith('.sec.gov')


def safe(key):
    return re.sub(r'[^A-Za-z0-9._-]+', '_', key)


def stamp():
    return dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def default_cache(root, as_of):
    return os.path.join(os.path.abspath(root), 'data', MODULE, str(as_of))


def under_data(path, root, module):
    """None when `path` lies inside <root>/data/<module>/ (symlinks resolved), else the refusal. Runtime data is written
    only there (DESIGN.md §8.2, Paths)."""
    base = os.path.realpath(os.path.join(os.path.abspath(root), 'data', module))
    p = os.path.realpath(os.path.abspath(path))
    if p == base or p.startswith(base + os.sep):
        return None
    return (f'REFUSED: {path} is outside {base}: this writes runtime data only under <root>/data/{module}/ '
            f'(give --root, and an --out or --cache inside it)')


class Cache:
    """Responses under <dir>/<kind>/<key><ext>.gz. ua is required for any network fetch (offline needs none); getter is the
    transport (sbs.get by default; the selftest stubs it)."""

    def __init__(self, path, offline=False, ua=None, getter=None):
        self.path, self.offline, self.ua = os.path.abspath(path), offline, ua
        self.getter = getter or sbs.get
        self.log, self.fails = [], []

    def body(self, kind, key, url, ext='.json'):
        """(bytes or None, path relative to the cache or None, error code or None)."""
        p = os.path.join(self.path, kind, safe(key) + ext + '.gz')
        rel = os.path.relpath(p, self.path)
        if os.path.exists(p):
            with gzip.open(p, 'rb') as fh:
                return fh.read(), rel, None
        if self.offline:
            self.fails.append({'kind': kind, 'url': url, 'code': 'OFFLINE_NOT_CACHED'})
            return None, None, 'OFFLINE_NOT_CACHED'
        if not sec_host(url):
            raise ValueError(f'REFUSED: {url} is not a sec.gov host; this module fetches SEC only')
        if not self.ua:
            raise ValueError('REFUSED: a network fetch needs SEC_USER_AGENT (sec_balance_sheet_screen.user_agent())')
        try:
            body = self.getter(url, self.ua).encode('utf-8')
        except Exception as e:                           # noqa: BLE001  one failed fetch is a typed gap, not a crash
            code = getattr(e, 'code', None)
            err = f'HTTP_{code}' if code else 'FETCH_ERROR'
            self.log.append({'url': url, 'error': f'{type(e).__name__}: {e}'[:200], 'at': stamp()})
            self.fails.append({'kind': kind, 'url': url, 'code': err})
            return None, None, err
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with gzip.open(p, 'wb') as fh:
            fh.write(body)
        self.log.append({'url': url, 'path': rel, 'bytes': len(body), 'sha256': hashlib.sha256(body).hexdigest(),
                         'at': stamp()})
        return body, rel, None

    def json(self, kind, key, url):
        b, rel, err = self.body(kind, key, url)
        if b is None:
            return None, rel, err
        try:
            return json.loads(b.decode('utf-8', 'replace')), rel, None
        except ValueError:
            return None, rel, 'NOT_JSON'

    def write_log(self):
        if not self.log:
            return
        lp = os.path.join(self.path, 'fetch_log.json')
        old = json.load(open(lp)) if os.path.exists(lp) else []
        os.makedirs(self.path, exist_ok=True)
        json.dump(old + self.log, open(lp, 'w'), indent=1)


# ============================================================================================================ SEC reads
def companyfacts(cache, cik):
    return cache.json('sec_companyfacts', f'CIK{cik:010d}',
                      f'https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json')


def submissions(cache, cik):
    """(periodic filings newest first, raw path, error), from the submissions list's 'recent' block."""
    d, p, e = cache.json('sec_submissions', f'CIK{cik:010d}', f'https://data.sec.gov/submissions/CIK{cik:010d}.json')
    if d is None:
        return None, p, e
    r = (d.get('filings') or {}).get('recent') or {}
    rows = [{'form': r['form'][i], 'accn': r['accessionNumber'][i], 'filed': r['filingDate'][i],
             'period': r['reportDate'][i], 'doc': r['primaryDocument'][i]} for i in range(len(r.get('form') or []))]
    rows = [x for x in rows if x['form'] in PERIODIC]
    return sorted(rows, key=lambda x: (x['filed'], x['accn']), reverse=True), p, None


def filing_instance(cache, cik, accn):
    """(instance bytes, raw path, error): the filing's index.json names the instance (*_htm.xml for inline XBRL)."""
    base = f'https://www.sec.gov/Archives/edgar/data/{cik}/{accn.replace("-", "")}/'
    idx, ip, ie = cache.json('sec_filing_index', accn, base + 'index.json')
    if idx is None:
        return None, ip, f'INDEX_{ie}'
    names = [it.get('name', '') for it in ((idx.get('directory') or {}).get('item') or [])]
    inst = [n for n in names if n.endswith('_htm.xml')] or \
        [n for n in names if n.endswith('.xml') and not re.search(r'_(cal|def|lab|pre)\.xml$', n) and n != 'FilingSummary.xml']
    if len(inst) != 1:
        return None, ip, f'INSTANCE_{len(inst)}_CANDIDATES'
    return cache.body('sec_instance', accn, base + inst[0], ext='.xml')


def _local(q):
    return (q or '').strip().split(':')[-1]


def _tax(ns):
    if 'fasb.org/us-gaap' in ns:
        return 'us-gaap'
    if 'xbrl.sec.gov/dei' in ns:
        return 'dei'
    if 'fasb.org/srt' in ns:
        return 'srt'
    if re.search(r'xbrl\.org|w3\.org|xbrl\.sec\.gov|fasb\.org|ifrs\.org', ns):
        return None
    return 'ext'                                 # the filer's own taxonomy


def parse_instance(body, accn, form, filed):
    """XBRL instance -> companyfacts-shaped facts for NON-dimensional contexts ({'facts': {tax: {tag: {'units': {unit:
    [fact]}}}}, company-specific tags under 'ext'), fy/fp from the filing's dei. Cover rows: a non-dimensional
    dei:EntityCommonStockSharesOutstanding when tagged, else one row per StatementClassOfStockAxis member (summed by the
    reader, as companyfacts rows of one filing are)."""
    root = ET.fromstring(body)
    ctx = {}
    for c in root.iter(X_I + 'context'):
        per = c.find(X_I + 'period')
        seg = c.find(X_I + 'entity/' + X_I + 'segment')
        scen = c.find(X_I + 'scenario')
        mem = [(m.get('dimension'), (m.text or '').strip()) for el in (seg, scen) if el is not None
               for m in el.iter(X_DI + 'explicitMember')]
        dims = any(len(el) for el in (seg, scen) if el is not None)
        i_ = per.find(X_I + 'instant') if per is not None else None
        if i_ is not None:
            ctx[c.get('id')] = (None, i_.text.strip(), dims, mem)
        elif per is not None and per.find(X_I + 'startDate') is not None:
            ctx[c.get('id')] = (per.find(X_I + 'startDate').text.strip(), per.find(X_I + 'endDate').text.strip(), dims, mem)
    units = {}
    for u in root.iter(X_I + 'unit'):
        ms = u.findall(X_I + 'measure')
        if ms:
            units[u.get('id')] = '*'.join(_local(m.text) for m in ms)
        else:
            nu = u.find(f'{X_I}divide/{X_I}unitNumerator/{X_I}measure')
            de = u.find(f'{X_I}divide/{X_I}unitDenominator/{X_I}measure')
            if nu is not None and de is not None:
                units[u.get('id')] = f'{_local(nu.text)}/{_local(de.text)}'
    dei = {}
    for el in root:
        if isinstance(el.tag, str) and el.tag.startswith('{') and 'xbrl.sec.gov/dei' in el.tag and el.get('contextRef'):
            dei.setdefault(el.tag.split('}')[1], (el.text or '').strip())
    fp = dei.get('DocumentFiscalPeriodFocus') or None
    try:
        fy = int(dei.get('DocumentFiscalYearFocus'))
    except (TypeError, ValueError):
        fy = None
    facts, seen, cover_nd, cover_cls = {}, set(), [], {}
    for el in root:
        if not isinstance(el.tag, str) or not el.tag.startswith('{') or not el.get('contextRef') or not el.get('unitRef'):
            continue
        ns, name = el.tag[1:].split('}')
        tax = _tax(ns)
        c = ctx.get(el.get('contextRef'))
        if tax is None or c is None or el.get('{http://www.w3.org/2001/XMLSchema-instance}nil') == 'true':
            continue
        try:
            val = float((el.text or '').strip())
        except ValueError:
            continue
        val = int(val) if val.is_integer() and abs(val) < 1e15 else val
        f = {'end': c[1], 'val': val, 'accn': accn, 'fy': fy, 'fp': fp, 'form': form, 'filed': filed}
        if c[0]:
            f['start'] = c[0]
        if tax == 'dei' and name == 'EntityCommonStockSharesOutstanding':
            if not c[2]:
                cover_nd.append(f)
            elif len(c[3]) == 1 and _local(c[3][0][0]) == 'StatementClassOfStockAxis':
                cover_cls.setdefault((c[1], c[3][0][1]), f)
            continue
        if c[2]:
            continue                             # dimensional (a segment, a class, a member): companyfacts omits these too
        unit = units.get(el.get('unitRef'), '?')
        key = (tax, name, unit, c[0], c[1])
        if key in seen:
            continue
        seen.add(key)
        facts.setdefault(tax, {}).setdefault(name, {'units': {}})['units'].setdefault(unit, []).append(f)
    cover = cover_nd or list(cover_cls.values())
    if cover:
        facts.setdefault('dei', {}).setdefault('EntityCommonStockSharesOutstanding', {'units': {}})['units'] \
            .setdefault('shares', []).extend(cover)
    return {'facts': facts, 'dei': {k: dei[k] for k in ('DocumentType', 'DocumentPeriodEndDate', 'DocumentFiscalPeriodFocus',
                                                          'DocumentFiscalYearFocus') if k in dei},
            'cover_rows': len(cover), 'cover_by_class': not cover_nd and bool(cover_cls)}


def merge_facts(cf, extra, taxes=None):
    """A copy of cf with extra's facts added (only the touched nodes are copied); taxes limits the taxonomies merged."""
    out = dict(cf)
    out['facts'] = dict(cf.get('facts') or {})
    n = 0
    for tax, tags in extra['facts'].items():
        if taxes and tax not in taxes:
            continue
        tnode = dict(out['facts'].get(tax) or {})
        for tag, node in tags.items():
            old = tnode.get(tag) or {}
            units = {u: list(rows) for u, rows in (old.get('units') or {}).items()}
            for u, rows in node['units'].items():
                units.setdefault(u, []).extend(rows)
                n += len(rows)
            tnode[tag] = dict(old, units=units)
        out['facts'][tax] = tnode
    return out, n


def cf_accessions(cf):
    """{accession: filed} of the periodic filings companyfacts holds facts from."""
    acc = {}
    for tax in (cf.get('facts') or {}).values():
        for node in tax.values():
            for rows in (node.get('units') or {}).values():
                for f in rows:
                    if f.get('form') in PERIODIC and f.get('accn'):
                        acc[f['accn']] = f.get('filed', '')
    return acc


def latest_cover_end(cf):
    rows = [f for f in tag_facts(cf, 'EntityCommonStockSharesOutstanding', 'shares', 'dei')[0] if f.get('form') in ALL_FORMS]
    return max((f['end'] for f in rows), default=None)


def augment(cache, cf, cik):
    """(cf with the newer filings' facts and, where companyfacts has none current, the latest filing's cover rows; info).
    info['unscorable'] is set when EDGAR holds a newer periodic filing that could not be read (STALE_COMPANYFACTS)."""
    info = {'flags': [], 'merged': [], 'unscorable': None, 'submissions_raw': None, 'periodic': []}
    rows, sp, se = submissions(cache, cik)
    info['submissions_raw'] = sp
    if rows is None:
        info['flags'].append(f'SUBMISSIONS_UNAVAILABLE({se}; companyfacts staleness not checked)')
        return cf, info
    info['periodic'] = rows[:8]
    have = cf_accessions(cf)
    last = max(have.values(), default='')
    newer = [x for x in rows if x['accn'] not in have and x['filed'] >= last]
    for x in sorted(newer, key=lambda x: (x['filed'], x['accn'])):
        body, p, e = filing_instance(cache, cik, x['accn'])
        if body is None:
            info['flags'].append(f'STALE_COMPANYFACTS({x["form"]} {x["accn"]} for {x["period"]} filed {x["filed"]}: {e})')
            info['unscorable'] = f'STALE_COMPANYFACTS({x["accn"]})'
            continue
        try:
            inst = parse_instance(body, x['accn'], x['form'], x['filed'])
        except Exception as ex:                                   # noqa: BLE001  an unreadable instance is a stale filer
            info['flags'].append(f'STALE_COMPANYFACTS({x["accn"]}: instance unreadable {type(ex).__name__})')
            info['unscorable'] = f'STALE_COMPANYFACTS({x["accn"]})'
            continue
        cf, n = merge_facts(cf, inst)
        info['merged'].append({'accn': x['accn'], 'form': x['form'], 'period': x['period'], 'filed': x['filed'],
                               'raw': p, 'facts_added': n, 'why': 'not in companyfacts'})
        info['flags'].append(f'COMPANYFACTS_LAGGED({x["form"]} {x["accn"]} for {x["period"]} filed {x["filed"]}: read from '
                             f'its XBRL instance)')
    lc = latest_cover_end(cf)
    top = rows[0] if rows else None
    if top and (lc is None or lc < top['period']) and top['accn'] not in [m['accn'] for m in info['merged']]:
        body, p, e = filing_instance(cache, cik, top['accn'])
        inst = None
        if body is not None:
            try:
                inst = parse_instance(body, top['accn'], top['form'], top['filed'])
            except Exception:                                     # noqa: BLE001  no cover row is the fallback
                inst = None
        if inst and inst['cover_rows']:
            cover = {'dei': {'EntityCommonStockSharesOutstanding': inst['facts']['dei']['EntityCommonStockSharesOutstanding']}}
            cf, n = merge_facts(cf, {'facts': cover})
            info['merged'].append({'accn': top['accn'], 'form': top['form'], 'period': top['period'], 'filed': top['filed'],
                                   'raw': p, 'facts_added': n, 'why': 'cover count' + (' by share class' if
                                                                                       inst['cover_by_class'] else '')})
            if inst['cover_by_class']:
                info['flags'].append(f'COVER_SHARES_SUMMED_BY_CLASS({inst["cover_rows"]} classes, {top["accn"]})')
    return cf, info


def capex_ext(cache, cf, cik, info):
    """(cf with the company-specific tags of the latest 10-K and the 10-Q after it, the capex tag or None, note). For a
    reader whose listed capex tags miss the latest fiscal year. More than one candidate -> none (ambiguous)."""
    rows = [x for x in (submissions(cache, cik)[0] or [])]
    k = next((x for x in rows if x['form'] in ('10-K', '20-F', '40-F')), None)
    if k is None:
        return cf, None, 'NO_ANNUAL_FILING_IN_SUBMISSIONS'
    q = next((x for x in rows if x['form'] == '10-Q' and x['filed'] > k['filed']), None)
    done = {m['accn'] for m in info['merged'] if m['why'] == 'not in companyfacts'}
    for x in [f for f in (k, q) if f]:
        if x['accn'] in done:
            continue
        body, p, e = filing_instance(cache, cik, x['accn'])
        if body is None:
            return cf, None, f'INSTANCE_UNAVAILABLE({x["accn"]}: {e})'
        inst = parse_instance(body, x['accn'], x['form'], x['filed'])
        cf, n = merge_facts(cf, inst, taxes={'ext'})
        info['merged'].append({'accn': x['accn'], 'form': x['form'], 'period': x['period'], 'filed': x['filed'], 'raw': p,
                               'facts_added': n, 'why': 'company-specific tags (capex)'})
    cands = []
    for name, node in ((cf.get('facts') or {}).get('ext') or {}).items():
        if CAPEX_EXT_RX.search(name) and not CAPEX_EXT_NOT.search(name):
            fy = [f for f in (node.get('units') or {}).get('USD', []) if f.get('accn') == k['accn'] and is_annual(f)]
            if fy:
                cands.append(name)
    if len(cands) != 1:
        return cf, None, f'CAPEX_EXT_{len(cands)}_CANDIDATES' + (f'({",".join(sorted(cands))})' if cands else '')
    return cf, 'ext:' + cands[0], None


# ============================================================================================================ self-test
EX_XML = ('<?xml version="1.0"?><xbrli:xbrl xmlns:xbrli="http://www.xbrl.org/2003/instance" '
          'xmlns:xbrldi="http://xbrl.org/2006/xbrldi" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" '
          'xmlns:us-gaap="http://fasb.org/us-gaap/2025" xmlns:dei="http://xbrl.sec.gov/dei/2025" '
          'xmlns:iso4217="http://www.xbrl.org/2003/iso4217" xmlns:exa="http://exa.example/20260930">'
          '<xbrli:context id="ytd"><xbrli:entity><xbrli:identifier scheme="x">1</xbrli:identifier></xbrli:entity>'
          '<xbrli:period><xbrli:startDate>2026-01-01</xbrli:startDate><xbrli:endDate>2026-09-30</xbrli:endDate></xbrli:period>'
          '</xbrli:context><xbrli:context id="pytd"><xbrli:entity><xbrli:identifier scheme="x">1</xbrli:identifier>'
          '</xbrli:entity><xbrli:period><xbrli:startDate>2025-01-01</xbrli:startDate><xbrli:endDate>2025-09-30'
          '</xbrli:endDate></xbrli:period></xbrli:context>'
          '<xbrli:context id="seg"><xbrli:entity><xbrli:identifier scheme="x">1</xbrli:identifier><xbrli:segment>'
          '<xbrldi:explicitMember dimension="us-gaap:StatementBusinessSegmentsAxis">exa:WidgetsMember</xbrldi:explicitMember>'
          '</xbrli:segment></xbrli:entity><xbrli:period><xbrli:startDate>2026-01-01</xbrli:startDate><xbrli:endDate>'
          '2026-09-30</xbrli:endDate></xbrli:period></xbrli:context>'
          + ''.join(f'<xbrli:context id="c{k}"><xbrli:entity><xbrli:identifier scheme="x">1</xbrli:identifier>'
                    f'<xbrli:segment><xbrldi:explicitMember dimension="us-gaap:StatementClassOfStockAxis">'
                    f'us-gaap:Common{k}Member</xbrldi:explicitMember></xbrli:segment></xbrli:entity><xbrli:period>'
                    f'<xbrli:instant>2026-10-20</xbrli:instant></xbrli:period></xbrli:context>' for k in 'AB') +
          '<xbrli:context id="i"><xbrli:entity><xbrli:identifier scheme="x">1</xbrli:identifier></xbrli:entity>'
          '<xbrli:period><xbrli:instant>2026-09-30</xbrli:instant></xbrli:period></xbrli:context>'
          '<xbrli:unit id="usd"><xbrli:measure>iso4217:USD</xbrli:measure></xbrli:unit>'
          '<xbrli:unit id="sh"><xbrli:measure>xbrli:shares</xbrli:measure></xbrli:unit>'
          '<dei:DocumentType contextRef="ytd">10-Q</dei:DocumentType>'
          '<dei:DocumentFiscalPeriodFocus contextRef="ytd">Q3</dei:DocumentFiscalPeriodFocus>'
          '<dei:DocumentFiscalYearFocus contextRef="ytd">2026</dei:DocumentFiscalYearFocus>'
          '<us-gaap:Revenues contextRef="ytd" unitRef="usd" decimals="-3">125</us-gaap:Revenues>'
          '<us-gaap:Revenues contextRef="pytd" unitRef="usd" decimals="-3">105</us-gaap:Revenues>'
          '<us-gaap:Revenues contextRef="seg" unitRef="usd" decimals="-3">60</us-gaap:Revenues>'
          '<us-gaap:LongTermDebt contextRef="i" unitRef="usd" xsi:nil="true"/>'
          '<exa:PaymentsToAcquirePropertyAndEquipmentNet contextRef="ytd" unitRef="usd" decimals="-3">9'
          '</exa:PaymentsToAcquirePropertyAndEquipmentNet>'
          '<dei:EntityCommonStockSharesOutstanding contextRef="cA" unitRef="sh" decimals="INF">700'
          '</dei:EntityCommonStockSharesOutstanding>'
          '<dei:EntityCommonStockSharesOutstanding contextRef="cB" unitRef="sh" decimals="INF">300'
          '</dei:EntityCommonStockSharesOutstanding></xbrli:xbrl>')


def selftest():
    import tempfile
    cases = []

    def expect(label, got, want):
        ok = got == want
        cases.append(ok)
        print(f"  {'ok ' if ok else 'BAD'} {label}" + ('' if ok else f'   got {got!r}  want {want!r}'))

    pi = parse_instance(EX_XML.encode(), 'Q326', '10-Q', '2026-10-30')
    rq = pi['facts']['us-gaap']['Revenues']['units']['USD']
    expect('instance: non-dimensional facts only (the segment row is dropped), fy/fp/form from the filing, nil skipped',
           (sorted((f['start'], f['end'], f['val']) for f in rq), rq[0]['fp'], rq[0]['form'],
            'LongTermDebt' in pi['facts']['us-gaap']),
           ([('2025-01-01', '2025-09-30', 105), ('2026-01-01', '2026-09-30', 125)], 'Q3', '10-Q', False))
    expect('instance: a company-specific tag lands under ext; cover rows by share class are kept (2 rows)',
           ('PaymentsToAcquirePropertyAndEquipmentNet' in pi['facts']['ext'], pi['cover_rows'], pi['cover_by_class']),
           (True, 2, True))
    cf = {'facts': {'us-gaap': {'Revenues': {'units': {'USD': [
        {'start': '2025-01-01', 'end': '2025-12-31', 'val': 160, 'accn': 'A25', 'form': '10-K', 'fp': 'FY',
         'filed': '2026-02-20'}]}}}}}
    m, n = merge_facts(cf, pi)
    expect('merge: the instance facts are added, the original left alone',
           (n, len(m['facts']['us-gaap']['Revenues']['units']['USD']), len(cf['facts']['us-gaap']['Revenues']['units']['USD'])),
           (5, 3, 1))
    expect('companyfacts accessions', cf_accessions(cf), {'A25': '2026-02-20'})
    expect('host test: sec.gov and its subdomains only, by host name',
           [sec_host(u) for u in ('https://data.sec.gov/x', 'https://www.sec.gov/x', 'https://evil.example/www.sec.gov/x',
                                  'https://sec.gov.evil.example/x')], [True, True, False, False])
    expect('capex names: purchases of PP&E match, accruals and proceeds do not',
           [bool(CAPEX_EXT_RX.search(x) and not CAPEX_EXT_NOT.search(x)) for x in (
               'PaymentsToAcquirePropertyAndEquipmentNet', 'PurchasesOfPropertyPlantAndEquipment', 'CapitalExpenditures',
               'CapitalExpendituresIncurredButNotYetPaid', 'ProceedsFromSaleOfPropertyPlantAndEquipment')],
           [True, True, True, False, False])
    sub = {'filings': {'recent': {'form': ['10-Q', '8-K', '10-K'], 'accessionNumber': ['Q326', 'E1', 'A25'],
                                  'filingDate': ['2026-10-30', '2026-10-01', '2026-02-20'],
                                  'reportDate': ['2026-09-30', '2026-10-01', '2025-12-31'],
                                  'primaryDocument': ['q.htm', 'e.htm', 'k.htm']}}}
    idx = {'directory': {'item': [{'name': 'q_htm.xml'}, {'name': 'q_cal.xml'}, {'name': 'FilingSummary.xml'}]}}
    served = []

    def stub(url, ua):
        served.append((url, ua))
        if 'submissions' in url:
            return json.dumps(sub)
        if url.endswith('index.json'):
            return json.dumps(idx)
        if url.endswith('q_htm.xml'):
            return EX_XML
        raise RuntimeError('404')
    with tempfile.TemporaryDirectory() as td:
        c = Cache(td, ua='EX-tester ex@example.invalid', getter=stub)
        ca, info = augment(c, cf, 1)
        expect('augment: the 10-Q missing from companyfacts is merged, flagged COMPANYFACTS_LAGGED, the cover read once',
               ([x['accn'] for x in info['merged']], any(f.startswith('COMPANYFACTS_LAGGED') for f in info['flags']),
                info['unscorable']), (['Q326'], True, None))
        expect('the only User-Agent sent is the one given, to sec.gov hosts only',
               {(urllib.parse.urlsplit(u).hostname, a) for u, a in served},
               {('data.sec.gov', 'EX-tester ex@example.invalid'), ('www.sec.gov', 'EX-tester ex@example.invalid')})
        n0 = len(served)
        off = Cache(td, offline=True)
        augment(off, cf, 1)
        expect('a saved response is re-read, never fetched again (offline, the same answers)', (len(served), off.fails),
               (n0, []))
        miss = Cache(os.path.join(td, 'empty'), offline=True)
        expect('offline miss: the typed code, no fetch', (companyfacts(miss, 2)[2], len(served)), ('OFFLINE_NOT_CACHED', n0))
        c.write_log()
        log = open(os.path.join(td, 'fetch_log.json')).read()
        expect('the fetch log records URL, bytes and sha256, never the User-Agent',
               ('sha256' in log, 'ex@example.invalid' in log), (True, False))
        noua = Cache(os.path.join(td, 'x'), getter=lambda url, ua: '{}')     # a stub: never the network, even if broken
        try:
            companyfacts(noua, 3)
            refused = False
        except ValueError as e:
            refused = 'SEC_USER_AGENT' in str(e)
        expect('no User-Agent: a network fetch is refused (there is no default)', refused, True)
        try:
            Cache(td, ua='x x@x', getter=lambda url, ua: '{}').body('k', 'k', 'https://example.com/x')
            refused = False
        except ValueError:
            refused = True
        expect('a non-SEC host is refused', refused, True)

        def stub404(url, ua):
            if 'submissions' in url:
                return json.dumps(sub)
            e = RuntimeError('404')
            e.code = 404
            raise e
        ca, info = augment(Cache(os.path.join(td, 'y'), ua='x x@x', getter=stub404), cf, 1)
        expect('augment: an unreadable newer filing -> STALE_COMPANYFACTS, unscorable', info['unscorable'],
               'STALE_COMPANYFACTS(Q326)')
    expect('confinement: a cache inside <root>/data/<module>/ is allowed; outside it, or a sibling prefix, is refused',
           [under_data(x, '/r', MODULE) is None for x in ('/r/data/input.sec-companyfacts/2026-11-20',
                                                          '/r/data/input.sec-companyfacts', '/r/elsewhere',
                                                          '/r/data/input.sec-companyfacts-x/a', '/r/data/../x')],
           [True, True, False, False, False])
    src = open(__file__, encoding='utf-8').read()
    expect('no default User-Agent string in this file (the variable is read, never filled)',
           bool(re.search(r"(?i)os\.environ\.get\(\s*'SEC_USER_AGENT'\s*,\s*'[^']", src)), False)
    n = sum(cases)
    print(f'selftest: {n}/{len(cases)}')
    return 0 if n == len(cases) else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['fetch']:
        a, i = {}, 1
        while i < len(argv):
            if argv[i] == '--offline':
                a['offline'] = True
                i += 1
            else:
                a[argv[i].lstrip('-')] = argv[i + 1] if i + 1 < len(argv) else ''
                i += 2
        if 'cik' not in a or not a['cik'].isdigit():
            print(__doc__)
            return 2
        cache_dir = a.get('cache') or default_cache(a.get('root', '.'), dt.date.today())
        offline = bool(a.get('offline'))
        refusal = None if offline else under_data(cache_dir, a.get('root', '.'), MODULE)   # offline only reads the cache
        if refusal:
            print(refusal, file=sys.stderr)
            return 2
        c = Cache(cache_dir, offline=offline, ua=None if offline else sbs.user_agent())
        cf, rel, err = companyfacts(c, int(a['cik']))
        if cf is None:
            print(f'companyfacts: {err}')
            c.write_log()
            return 1
        cf, info = augment(c, cf, int(a['cik']))
        c.write_log()
        print(json.dumps({'companyfacts': rel, 'taxonomy': taxonomy_state(cf)[0], 'merged': info['merged'],
                          'flags': info['flags'], 'unscorable': info['unscorable']}, indent=1))
        return 1 if info['unscorable'] else 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
