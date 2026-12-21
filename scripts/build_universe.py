#!/usr/bin/env python3
"""Build the declared universe file (DESIGN.md §8.2: "SEC company_tickers.json plus an exchange listing"): every
exchange-listed operating company that is an SEC registrant, with its CIK, from two public files cited with URL and date.
Standard library only, no model.

Usage:
  build_universe.py --tickers FILE --tickers-as-of YYYY-MM-DD | --fetch-tickers
                    --listing FILE --listing-url URL --listing-as-of YYYY-MM-DD [--listing-exchange NAME]  (repeatable, in order)
                    --out universe.json
  build_universe.py select --universe universe.json --field industry|sector|sic --in VALUE [--in VALUE ...]
  build_universe.py --selftest
Exit: 0 · 1 refused (printed) · 2 usage error

--fetch-tickers fetches SEC's company_tickers.json once, and needs SEC_USER_AGENT (your name and a contact address,
as SEC's fair-access policy asks); it refuses without it, and there is no default. An exchange listing is always a file
you downloaded, named with the URL and date you took it from: the pipe-delimited listing format (Symbol, Test Issue, ETF
columns; its "File Creation Time" footer is skipped) or a screener CSV (Symbol, Name, Market Cap, Country, Sector,
Industry). Rows that are an ETF or a test issue are dropped; a listed symbol with no SEC registrant is dropped and
counted; class suffixes are joined across the two spellings (EX-MMM.B and EX-MMM-B). Later listings fill the fields an
earlier one lacks (market cap, sector, industry, country), never membership's exchange.

Output (Universe/1): {"schema": "Universe/1", "sources": [{name, url, as_of, sha256}], "dropped": {...},
"companies": [{ticker, name, cik, exchange, market_cap?, sector?, industry?, country?, sic?}]}, sorted by ticker. It holds
no holding, no watchlist and no criteria status: it is the same file for every fork that builds it from the same sources.

`select` is a domain's selection from the universe: every company whose FIELD is one of the values. Only a public
classification may select (industry, sector, sic); a ticker, CIK or name list would be a hand-picked list, and is refused.
scripts/export_schema.py calls select() to recompute a domain-level map's company list.
"""
import argparse, csv, datetime as dt, hashlib, io, json, os, re, sys, tempfile, urllib.request

UA_ENV = 'SEC_USER_AGENT'
TICKERS_URL = 'https://www.sec.gov/files/company_tickers.json'
SELECT_FIELDS = ('industry', 'sector', 'sic')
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


def build(tickers_bytes, tickers_as_of, listings):
    """listings: [(bytes, url, as_of, exchange or None)]. Returns the Universe/1 object, or raises ValueError."""
    sec = {}
    for row in json.loads(tickers_bytes).values():
        sec.setdefault(norm(row['ticker']), {'ticker': row['ticker'], 'name': row['title'], 'cik': int(row['cik_str'])})
    sources = [{'name': 'SEC company tickers', 'url': TICKERS_URL, 'as_of': tickers_as_of,
                'sha256': hashlib.sha256(tickers_bytes).hexdigest()}]
    out, dropped = {}, {'etf': 0, 'test_issue': 0, 'no_sec_registrant': 0}
    for i, (b, url, as_of, exch) in enumerate(listings):
        if not re.match(r'^https?://', url or '') or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', as_of or ''):
            raise ValueError(f'listing {i + 1}: cite it with --listing-url (http/https) and --listing-as-of YYYY-MM-DD')
        sources.append({'name': f'exchange listing {i + 1}', 'url': url, 'as_of': as_of,
                        'sha256': hashlib.sha256(b).hexdigest()})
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
                         ('industry', r.get('industry')), ('country', r.get('country')), ('sic', r.get('sic'))):
                if v not in (None, '') and c.get(f) in (None, ''):
                    c[f] = v
    return {'schema': 'Universe/1', 'sources': sources, 'dropped': dropped,
            'companies': [out[k] for k in sorted(out)]}


def select(universe, field, values):
    if field not in SELECT_FIELDS:
        raise ValueError(f'a selection reads a public classification ({", ".join(SELECT_FIELDS)}), not {field!r}: '
                         'a list of tickers, CIKs or names is a hand-picked list')
    vs = {str(v) for v in values}
    return sorted(c['ticker'] for c in universe['companies'] if str(c.get(field, '')) in vs)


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
    ok(select(u, 'industry', ['Office Stationery']) == ['EX-AAA', 'EX-BBB', 'EX-DDD'], 'select by industry')
    try:
        select(u, 'ticker', ['EX-AAA'])
        ok(False, 'a selection by ticker list is refused')
    except ValueError:
        ok(True, 'a selection by ticker list is refused')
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
    if argv[:1] == ['select']:
        ap = argparse.ArgumentParser(prog='build_universe.py select')
        ap.add_argument('--universe', required=True)
        ap.add_argument('--field', required=True)
        ap.add_argument('--in', dest='values', action='append', required=True)
        a = ap.parse_args(argv[1:])
        try:
            print('\n'.join(select(json.load(open(a.universe, encoding='utf-8')), a.field, a.values)))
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
    try:
        u = build(tk, as_of, [(open(f, 'rb').read(), url, d, ex) for f, url, d, ex in
                              zip(a.listing, pad(a.listing_url), pad(a.listing_as_of), pad(a.listing_exchange))])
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
