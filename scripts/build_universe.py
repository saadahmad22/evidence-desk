#!/usr/bin/env python3
"""Build the declared universe file (DESIGN.md §8.2: "SEC company_tickers.json plus an exchange listing"): every
exchange-listed operating company that is an SEC registrant, with its CIK, from two public files cited with URL and date.
Standard library only, no model.

Usage:
  build_universe.py --tickers FILE --tickers-as-of YYYY-MM-DD | --fetch-tickers
                    --listing FILE --listing-url URL --listing-as-of YYYY-MM-DD [--listing-exchange NAME]  (repeatable, in order)
                    [--listing-derived-from FILE|none ...] [--cut listing_cut.json]
                    --out universe.json
  build_universe.py select --universe universe.json --field industry|sector|sic --in VALUE [--in VALUE ...]
  build_universe.py pick   --universe universe.json --field industry|sector|sic --in VALUE [--in VALUE ...] --n N
  build_universe.py --selftest
Exit: 0 · 1 refused (printed) · 2 usage error

--fetch-tickers fetches SEC's company_tickers.json once, and needs SEC_USER_AGENT (your name and a contact address,
as SEC's fair-access policy asks); it refuses without it, and there is no default. An exchange listing is always a file
you downloaded, named with the URL and date you took it from: the pipe-delimited listing format (Symbol, Test Issue, ETF
columns; its "File Creation Time" footer is skipped) or a screener CSV (Symbol, Name, Market Cap, Country, Sector,
Industry). Rows that are an ETF or a test issue are dropped; a listed symbol with no SEC registrant is dropped and
counted; class suffixes are joined across the two spellings (EX-MMM.B and EX-MMM-B). Later listings fill the fields an
earlier one lacks (market cap, sector, industry, country), never membership's exchange.

A listing you made from other files is cited as derived: give --listing-derived-from once per listing, in order (the file at
the URL, or `none` when the URL names many files; `-` for a listing that is the file itself). Its `sha256` is then that file's,
and `derived_sha256` the listing's. A URL ending in .json or / cannot be the listing itself and is refused without it.
--cut records how many of the registrants a listing covers (edgar_listing.py write puts it out).

Output (Universe/1): {"schema": "Universe/1", "sources": [{name, url, as_of, sha256}], "dropped": {...},
"companies": [{ticker, name, cik, exchange, market_cap?, sector?, industry?, country?, sic?, filer_category?, annual_report?}]},
sorted by ticker. It holds
no holding, no watchlist and no criteria status: it is the same file for every fork that builds it from the same sources.

`select` is a domain's selection from the universe: every company whose FIELD is one of the values. Only a public
classification may select (industry, sector, sic); a ticker, CIK or name list would be a hand-picked list, and is refused.
scripts/export_schema.py calls select() to recompute a domain-level map's company list.

`pick` says which companies of a domain are read next (CONTENT.md): the selection's large accelerated filers that file a
10-K, put in a random order nobody chooses, and the first N of it. The order is the sha256 of the SEC ticker file's own
sha256 (the universe's first source) with the company's CIK, so anyone holding the universe file gets the same order, and
a person's holdings, watchlist or taste cannot enter it. scripts/content_check.py refuses facts on a company out of order.
"""
import argparse, csv, datetime as dt, hashlib, io, json, os, re, sys, tempfile, urllib.request

UA_ENV = 'SEC_USER_AGENT'
TICKERS_URL = 'https://www.sec.gov/files/company_tickers.json'
SELECT_FIELDS = ('industry', 'sector', 'sic')
LARGE, ANNUAL = 'Large accelerated filer', '10-K'
HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures', 'build_universe')


def user_agent():
    ua = os.environ.get(UA_ENV, '').strip()
    if not ua or '@' not in ua:
        raise SystemExit(f"REFUSED: {UA_ENV} is {'not set' if not ua else 'missing a contact address'}. SEC asks every "
                         f"automated request to say who is asking and how to reach them:\n  export {UA_ENV}='<your name "
                         "or organisation> <your contact email>'\nThere is deliberately no default.")
    return ua


def fetch_tickers():
    req = urllib.request.Request(TICKERS_URL, headers={'User-Agent': user_agent()})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def norm(t):
    return re.sub(r'[./ ]', '-', t.strip().upper())


def money(v):
    s = re.sub(r'[^\d.]', '', str(v or ''))
    try:
        return int(float(s)) if s else None
    except ValueError:
        return None


def read_listing(text):
    """Rows of a listing file as dicts with lower-case keys; the pipe format's footer is skipped."""
    lines = [l for l in text.splitlines() if l.strip() and not l.startswith('File Creation Time')]
    if not lines:
        return []
    delim = '|' if lines[0].count('|') > lines[0].count(',') else ','
    rows = list(csv.DictReader(io.StringIO('\n'.join(lines)), delimiter=delim))
    return [{(k or '').strip().lower(): (v or '').strip() for k, v in r.items()} for r in rows]


def build(tickers_bytes, tickers_as_of, listings, derived=(), cut=None):
    """listings: [(bytes, url, as_of, exchange or None)]; derived: per listing, the source file's bytes, b'' when the URL
    names many files, or None when the listing is the file itself. Returns the Universe/1 object, or raises ValueError."""
    sec = {}
    for row in json.loads(tickers_bytes).values():
        sec.setdefault(norm(row['ticker']), {'ticker': row['ticker'], 'name': row['title'], 'cik': int(row['cik_str'])})
    sources = [{'name': 'SEC company tickers', 'url': TICKERS_URL, 'as_of': tickers_as_of,
                'sha256': hashlib.sha256(tickers_bytes).hexdigest()}]
    out, dropped = {}, {'etf': 0, 'test_issue': 0, 'no_sec_registrant': 0}
    for i, (b, url, as_of, exch) in enumerate(listings):
        if not re.match(r'^https?://', url or '') or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', as_of or ''):
            raise ValueError(f'listing {i + 1}: cite it with --listing-url (http/https) and --listing-as-of YYYY-MM-DD')
        src = derived[i] if i < len(derived) else None
        if src is None and re.search(r'(\.json|/)$', url):
            raise ValueError(f'listing {i + 1}: {url} cannot be the listing itself: give --listing-derived-from')
        entry = {'name': f'exchange listing {i + 1}', 'url': url, 'as_of': as_of}
        if src is None:
            entry['sha256'] = hashlib.sha256(b).hexdigest()
        else:
            entry['name'] += ': a CSV derived from ' + ('this file' if src else 'the files here')
            if src:
                entry['sha256'] = hashlib.sha256(src).hexdigest()
            entry['derived_sha256'] = hashlib.sha256(b).hexdigest()
        sources.append(entry)
        for r in read_listing(b.decode('utf-8', 'replace')):
            sym = r.get('symbol') or r.get('act symbol') or r.get('ticker') or ''
            if not sym:
                continue
            if r.get('etf', 'N').upper() == 'Y':
                dropped['etf'] += 1
                continue
            if r.get('test issue', 'N').upper() == 'Y':
                dropped['test_issue'] += 1
                continue
            k = norm(sym)
            if k not in sec:
                dropped['no_sec_registrant'] += 1
                continue
            c = out.get(k)
            if c is None:
                c = out[k] = dict(sec[k], exchange=exch or r.get('exchange') or f'listing {i + 1}')
            for f, v in (('market_cap', money(r.get('market cap'))), ('sector', r.get('sector')),
                         ('industry', r.get('industry')), ('country', r.get('country')), ('sic', r.get('sic')),
                         ('filer_category', r.get('filer category')), ('annual_report', r.get('annual form'))):
                if v not in (None, '') and c.get(f) in (None, ''):
                    c[f] = v
    u = {'schema': 'Universe/1', 'sources': sources, 'dropped': dropped, 'companies': [out[k] for k in sorted(out)]}
    if cut is not None:
        if cut.get('url') not in [s['url'] for s in sources] or not 0 < cut.get('read', 0) <= cut.get('listed', 0):
            raise ValueError('--cut: it names one of the listing URLs, and 0 < read <= listed')
        u['cut'] = {k: cut[k] for k in ('url', 'read', 'listed')}
    return u


def select(universe, field, values):
    if field not in SELECT_FIELDS:
        raise ValueError(f'a selection reads a public classification ({", ".join(SELECT_FIELDS)}), not {field!r}: '
                         'a list of tickers, CIKs or names is a hand-picked list')
    vs = {str(v) for v in values}
    return sorted(c['ticker'] for c in universe['companies'] if str(c.get(field, '')) in vs)


def pick(universe, field, values):
    """the domain's large 10-K filers in their random order (the first N are read first)"""
    chosen = set(select(universe, field, values))
    seed = universe['sources'][0]['sha256']
    pool = [c for c in universe['companies'] if c['ticker'] in chosen and c.get('filer_category') == LARGE
            and c.get('annual_report') == ANNUAL]
    return [c['ticker'] for c in sorted(pool, key=lambda c: hashlib.sha256(f"{seed}:{c['cik']}".encode()).hexdigest())]


def selftest():
    fails, n = 0, 0

    def ok(cond, label):
        nonlocal fails, n
        n += 1
        fails += not cond
        print(f'  {"ok    " if cond else "FAILED"} {label}')
    tk = open(os.path.join(FX, 'company_tickers.json'), 'rb').read()
    pipe = open(os.path.join(FX, 'listing_pipe.txt'), 'rb').read()
    scr = open(os.path.join(FX, 'listing_screener.csv'), 'rb').read()
    u = build(tk, '2026-01-15', [(pipe, 'https://listings.example.org/ex-xch.txt', '2026-01-15', 'EX-XCH'),
                                 (scr, 'https://listings.example.org/ex-screener.csv', '2026-01-15', None)])
    ts = [c['ticker'] for c in u['companies']]
    ok(ts == ['EX-AAA', 'EX-BBB', 'EX-CCC', 'EX-DDD', 'EX-MMM-B'], f'the SEC registrants that are listed, by ticker: {ts}')
    ok('EX-FND' not in ts and u['dropped']['etf'] == 1, 'an ETF row is dropped and counted')
    ok(u['dropped']['test_issue'] == 1, 'a test issue is dropped and counted')
    ok('EX-OTC' not in ts, 'an SEC registrant on no listing is not in the universe')
    ok(u['dropped']['no_sec_registrant'] == 1, 'a listed symbol with no SEC registrant is dropped and counted')
    ok('EX-MMM-B' in ts, 'a class suffix joins across EX-MMM.B and EX-MMM-B')
    aaa = next(c for c in u['companies'] if c['ticker'] == 'EX-AAA')
    ok(aaa['cik'] == 9000001 and aaa['exchange'] == 'EX-XCH' and aaa['market_cap'] == 2500000000
       and aaa['industry'] == 'Office Stationery', 'fields: CIK from SEC, exchange from the listing, cap and industry from the screener')
    ok(len(u['sources']) == 3 and all(s['url'].startswith('https://') and s['as_of'] and len(s['sha256']) == 64
                                      for s in u['sources']), 'every source cited with URL, date and sha256')
    u2 = build(tk, '2026-01-15', [(pipe, 'https://listings.example.org/ex-xch.txt', '2026-01-15', 'EX-XCH'),
                                  (scr, 'https://listings.example.org/ex-screener.csv', '2026-01-15', None)])
    ok(json.dumps(u, sort_keys=True) == json.dumps(u2, sort_keys=True), 'the same sources give the same file')
    ok(not re.search(r'"(held|holding|quantity|criteria|watch\w*)"', json.dumps(u)), 'no holding, watchlist or criteria field')
    try:
        build(tk, '2026-01-15', [(pipe, '', '2026-01-15', None)])
        ok(False, 'a listing without its URL is refused')
    except ValueError:
        ok(True, 'a listing without its URL is refused')
    j = 'https://listings.example.org/all.json'
    one = [(pipe, j, '2026-01-15', 'EX-XCH')]
    try:
        build(tk, '2026-01-15', one)
        ok(False, 'a listing cited as a JSON file it is not is refused')
    except ValueError:
        ok(True, 'a listing cited as a JSON file it is not is refused')
    d = build(tk, '2026-01-15', one, [b'{}'], {'url': j, 'read': 3, 'listed': 9})
    s = d['sources'][1]
    ok(s['sha256'] == hashlib.sha256(b'{}').hexdigest() and s['derived_sha256'] == hashlib.sha256(pipe).hexdigest()
       and 'derived' in s['name'], 'a derived listing carries the source file\'s hash and is labelled derived')
    ok(d['cut'] == {'url': j, 'read': 3, 'listed': 9}, 'the cut is recorded')
    try:
        build(tk, '2026-01-15', one, [b'{}'], {'url': j, 'read': 10, 'listed': 9})
        ok(False, 'a cut that read more than are listed is refused')
    except ValueError:
        ok(True, 'a cut that read more than are listed is refused')
    ok(select(u, 'industry', ['Office Stationery']) == ['EX-AAA', 'EX-BBB', 'EX-DDD'], 'select by industry')
    try:
        select(u, 'ticker', ['EX-AAA'])
        ok(False, 'a selection by ticker list is refused')
    except ValueError:
        ok(True, 'a selection by ticker list is refused')
    pu = {'sources': [{'sha256': 'a' * 64}], 'companies': [
        {'ticker': f'EX-P{i}', 'cik': 9000100 + i, 'sic': '9999', 'filer_category': LARGE, 'annual_report': ANNUAL} for i in range(8)]
        + [{'ticker': 'EX-SMALL', 'cik': 9000201, 'sic': '9999', 'filer_category': 'Non-accelerated filer', 'annual_report': ANNUAL},
           {'ticker': 'EX-20F', 'cik': 9000202, 'sic': '9999', 'filer_category': LARGE, 'annual_report': '20-F'},
           {'ticker': 'EX-OTHER', 'cik': 9000203, 'sic': '1111', 'filer_category': LARGE, 'annual_report': ANNUAL}]}
    o1 = pick(pu, 'sic', ['9999'])
    ok(sorted(o1) == [f'EX-P{i}' for i in range(8)], 'pick: large 10-K filers of the domain only')
    ok(o1 == pick(dict(pu, companies=pu['companies'][::-1]), 'sic', ['9999']) and o1 != sorted(o1),
       f'pick: the order is the hash\'s, not the file\'s or the alphabet\'s: {o1[:3]}')
    ok(o1 != pick(dict(pu, sources=[{'sha256': 'b' * 64}]), 'sic', ['9999']), 'pick: another ticker file gives another order')
    saved = os.environ.pop(UA_ENV, None)
    try:
        user_agent()
        ok(False, 'the SEC fetch without SEC_USER_AGENT is refused')
    except SystemExit:
        ok(True, 'the SEC fetch without SEC_USER_AGENT is refused (no default)')
    finally:
        if saved is not None:
            os.environ[UA_ENV] = saved
    with tempfile.TemporaryDirectory() as td:
        o = os.path.join(td, 'u.json')
        rc = main(['--tickers', os.path.join(FX, 'company_tickers.json'), '--tickers-as-of', '2026-01-15',
                   '--listing', os.path.join(FX, 'listing_pipe.txt'), '--listing-url', 'https://listings.example.org/ex-xch.txt',
                   '--listing-as-of', '2026-01-15', '--listing-exchange', 'EX-XCH', '--out', o], quiet=True)
        ok(rc == 0 and json.load(open(o))['schema'] == 'Universe/1', 'the CLI writes the file')
    print(f'build_universe selftest: {n - fails}/{n}')
    return 1 if fails else 0


def main(argv, quiet=False):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] in (['select'], ['pick']):
        ap = argparse.ArgumentParser(prog=f'build_universe.py {argv[0]}')
        ap.add_argument('--universe', required=True)
        ap.add_argument('--field', required=True)
        ap.add_argument('--in', dest='values', action='append', required=True)
        ap.add_argument('--n', type=int, default=None)
        a = ap.parse_args(argv[1:])
        try:
            print('\n'.join((pick if argv[0] == 'pick' else select)(json.load(open(a.universe, encoding='utf-8')), a.field, a.values)[:a.n]))
        except ValueError as e:
            print(f'REFUSED: {e}'); return 1
        return 0
    ap = argparse.ArgumentParser(prog='build_universe.py')
    ap.add_argument('--tickers')
    ap.add_argument('--tickers-as-of')
    ap.add_argument('--fetch-tickers', action='store_true')
    ap.add_argument('--listing', action='append', default=[])
    ap.add_argument('--listing-url', action='append', default=[])
    ap.add_argument('--listing-as-of', action='append', default=[])
    ap.add_argument('--listing-exchange', action='append', default=[])
    ap.add_argument('--listing-derived-from', action='append', default=[])
    ap.add_argument('--cut')
    ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    if a.fetch_tickers:
        tk, as_of = fetch_tickers(), dt.date.today().isoformat()
    elif a.tickers and a.tickers_as_of:
        tk, as_of = open(a.tickers, 'rb').read(), a.tickers_as_of
    else:
        print('give --tickers FILE --tickers-as-of DATE, or --fetch-tickers'); return 2
    if not a.listing:
        print('give at least one --listing FILE with its --listing-url and --listing-as-of'); return 2
    pad = lambda xs: xs + [None] * (len(a.listing) - len(xs))
    if a.listing_derived_from and len(a.listing_derived_from) != len(a.listing):
        print('give --listing-derived-from once per listing (a file, none, or -)'); return 2
    derived = [None if f == '-' else b'' if f == 'none' else open(f, 'rb').read() for f in a.listing_derived_from]
    cut = json.load(open(a.cut, encoding='utf-8')) if a.cut else None
    try:
        u = build(tk, as_of, [(open(f, 'rb').read(), url, d, ex) for f, url, d, ex in
                              zip(a.listing, pad(a.listing_url), pad(a.listing_as_of), pad(a.listing_exchange))], derived, cut)
    except ValueError as e:
        print(f'REFUSED: {e}'); return 1
    with open(a.out, 'w', encoding='utf-8') as f:
        json.dump(u, f, indent=1, ensure_ascii=False)
        f.write('\n')
    if not quiet:
        print(f"{len(u['companies'])} companies -> {a.out}; dropped {u['dropped']}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
