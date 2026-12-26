#!/usr/bin/env python3
"""The registrant listing of one domain, from SEC's own files only: step 1 of a content batch (CONTENT.md). Standard library
only, no model, no network: it reads files you saved from SEC and writes the two listings scripts/build_universe.py takes.

Usage:
  edgar_listing.py plan   --exchange-file FILE --top N            the submissions URLs to fetch, one per line
  edgar_listing.py digest FILE.json ...                           one line of JSON per saved submissions file (append them)
  edgar_listing.py write  --exchange-file FILE --digests FILE.jsonl --sic CODE [--sic CODE ...] --top N --out-dir DIR
  edgar_listing.py --selftest
Exit: 0 · 1 refused (printed) · 2 usage error

The exchange file is https://www.sec.gov/files/company_tickers_exchange.json: every ticker with its registrant and exchange.
`plan` keeps the first N registrants listed on Nasdaq, NYSE or CBOE, in the file's own order (observed: largest first; SEC does
not document it), one row per registrant (its first ticker). A registrant's SIC code, filer category and latest reports come from
https://data.sec.gov/submissions/CIK<10 digits>.json. Fetch those as SEC asks: a User-Agent that says who you are, and slowly.
`write` puts out DIR/listing_exchange.csv (Symbol, Name, Exchange) and DIR/listing_sic.csv (Symbol, SIC, Filer Category, Annual
Form) for the SIC codes named, and DIR/listing_cut.json (how many of the listed registrants were read, for
build_universe.py --cut), and refuses if a registrant of the first N has no digest: a list with a hole is not taken whole.
"""
import argparse, csv, io, json, os, sys, tempfile

EXCHANGES = ('Nasdaq', 'NYSE', 'CBOE')
ANNUAL = ('10-K', '10-KT', '20-F', '40-F')
PERIODIC = ANNUAL + ('10-Q',)
SUBMISSIONS = 'https://data.sec.gov/submissions/CIK{:010d}.json'
EXCHANGE_URL = 'https://www.sec.gov/files/company_tickers_exchange.json'


def first(exchange_file, top):
    """[(cik, name, ticker, exchange)]: the first `top` exchange-listed registrants, one row each"""
    ix = {f: i for i, f in enumerate(exchange_file['fields'])}
    out, seen = [], set()
    for r in exchange_file['data']:
        cik = r[ix['cik']]
        if r[ix['exchange']] in EXCHANGES and cik not in seen:
            seen.add(cik)
            out.append((cik, r[ix['name']], r[ix['ticker']], r[ix['exchange']]))
        if len(out) >= top:
            break
    return out


def digest(j):
    """what this script and content_check.py need of one submissions file: the class, and the newest report of each form"""
    rec, last = j['filings']['recent'], {}
    for i, form in enumerate(rec['form']):
        if form in PERIODIC and form not in last:            # newest first in SEC's file
            last[form] = {'report': rec['reportDate'][i], 'filed': rec['filingDate'][i],
                          'accession': rec['accessionNumber'][i], 'doc': rec['primaryDocument'][i]}
    return {'cik': int(j['cik']), 'name': j['name'], 'sic': j['sic'], 'sic_description': j['sicDescription'],
            'filer_category': (j.get('category') or '').split('<')[0].strip(), 'tickers': j['tickers'], 'last': last}


def annual_report(d):
    have = [(v['filed'], f) for f, v in d['last'].items() if f in ANNUAL]
    return max(have)[1].replace('10-KT', '10-K') if have else ''


def listings(exchange_file, digests, sics, top):
    """(exchange rows, SIC rows) or raises ValueError"""
    rows = first(exchange_file, top)
    by = {d['cik']: d for d in digests}
    hole = [str(c) for c, *_ in rows if c not in by]
    if hole:
        raise ValueError(f'{len(hole)} of the first {top} registrants have no submissions digest (CIK {", ".join(hole[:5])} ...)')
    keep = [r for r in rows if by[r[0]]['sic'] in sics]
    if not keep:
        raise ValueError(f'no registrant of the first {top} carries SIC {", ".join(sics)}')
    return ([[t, n, e] for _, n, t, e in keep],
            [[t, by[c]['sic'], (by[c]['filer_category'] or '').split('<')[0].strip(), annual_report(by[c])] for c, _, t, _ in keep])


def cut(exchange_file, top):
    """how many of the exchange-listed registrants the first `top` are"""
    return {'url': EXCHANGE_URL, 'read': len(first(exchange_file, top)), 'listed': len(first(exchange_file, float('inf')))}


def write_csv(path, head, rows):
    b = io.StringIO()
    w = csv.writer(b, lineterminator='\n')
    w.writerow(head); w.writerows(rows)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(b.getvalue())


def selftest():
    n = fails = 0

    def ok(cond, label):
        nonlocal n, fails
        n += 1; fails += not cond
        print(f'  {"ok    " if cond else "FAILED"} {label}')
    ex = {'fields': ['cik', 'name', 'ticker', 'exchange'],
          'data': [[9000001, 'Example One', 'EX-A', 'Nasdaq'], [9000001, 'Example One', 'EX-A-P', 'Nasdaq'],
                   [9000002, 'Example Two', 'EX-B', 'OTC'], [9000003, 'Example Three', 'EX-C', 'NYSE'],
                   [9000004, 'Example Four', 'EX-D', 'NYSE'], [9000005, 'Example Five', 'EX-E', 'NYSE']]}

    def sub(cik, sic, forms, cat='Large accelerated filer'):
        k = len(forms)
        return {'cik': f'{cik:010d}', 'name': 'x', 'sic': sic, 'sicDescription': 'd', 'category': cat, 'tickers': ['x'],
                'filings': {'recent': {'form': forms, 'reportDate': [f'2026-0{9 - i}-30' for i in range(k)],
                                       'filingDate': [f'2026-0{9 - i}-30' for i in range(k)], 'accessionNumber': ['a'] * k,
                                       'primaryDocument': ['d.htm'] * k}}}
    r = first(ex, 3)
    ok([x[2] for x in r] == ['EX-A', 'EX-C', 'EX-D'], 'one row per registrant, OTC left out, the file\'s order, the first N')
    ds = [digest(sub(9000001, '9999', ['8-K', '10-Q', '10-K', '10-Q'])), digest(sub(9000003, '9999', ['20-F'])),
          digest(sub(9000004, '1111', ['10-K'], 'Accelerated filer<br>x'))]
    ok(ds[0]['last']['10-Q']['report'] == '2026-08-30' and set(ds[0]['last']) == {'10-Q', '10-K'}, 'digest: the newest of each periodic form')
    a, b = listings(ex, ds, ['9999'], 3)
    ok([x[0] for x in a] == ['EX-A', 'EX-C'] and [x[3] for x in b] == ['10-K', '20-F'], 'the listing holds the SIC\'s registrants and their annual form')
    ok(ds[2]['filer_category'] == 'Accelerated filer', 'the filer category is read without SEC\'s markup')
    try:
        listings(ex, ds[:2], ['9999'], 3); ok(False, 'a registrant with no digest is refused')
    except ValueError:
        ok(True, 'a registrant with no digest is refused')
    try:
        listings(ex, ds, ['7777'], 3); ok(False, 'an empty domain is refused')
    except ValueError:
        ok(True, 'an empty domain is refused')
    with tempfile.TemporaryDirectory() as td:
        ef, dg = os.path.join(td, 'e.json'), os.path.join(td, 'd.jsonl')
        json.dump(ex, open(ef, 'w')); open(dg, 'w').write('\n'.join(json.dumps(d) for d in ds))
        rc = main(['write', '--exchange-file', ef, '--digests', dg, '--sic', '9999', '--top', '3', '--out-dir', td])
        ok(rc == 0 and open(os.path.join(td, 'listing_sic.csv')).readline().strip() == 'Symbol,SIC,Filer Category,Annual Form', 'the CLI writes both files')
        c = json.load(open(os.path.join(td, 'listing_cut.json'))) if os.path.exists(os.path.join(td, 'listing_cut.json')) else {}
        ok((c.get('read'), c.get('listed')) == (3, 4), 'the cut says 3 of the 4 listed registrants were read')
    print(f'edgar_listing selftest: {n - fails}/{n}')
    return 1 if fails else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['digest'] and argv[1:]:
        for f in argv[1:]:
            print(json.dumps(digest(json.load(open(f, encoding='utf-8')))))
        return 0
    if argv[:1] not in (['plan'], ['write']):
        print(__doc__.split('\n\n')[1]); return 2
    ap = argparse.ArgumentParser(prog='edgar_listing.py')
    ap.add_argument('--exchange-file', required=True)
    ap.add_argument('--top', type=int, required=True)
    ap.add_argument('--digests'); ap.add_argument('--sic', action='append', default=[]); ap.add_argument('--out-dir')
    a = ap.parse_args(argv[1:])
    ex = json.load(open(a.exchange_file, encoding='utf-8'))
    if argv[0] == 'plan':
        print('\n'.join(SUBMISSIONS.format(r[0]) for r in first(ex, a.top))); return 0
    if not (a.digests and a.sic and a.out_dir):
        print('write needs --digests, --sic and --out-dir'); return 2
    try:
        e, s = listings(ex, [json.loads(l) for l in open(a.digests, encoding='utf-8') if l.strip()], a.sic, a.top)
    except ValueError as x:
        print(f'REFUSED: {x}'); return 1
    write_csv(os.path.join(a.out_dir, 'listing_exchange.csv'), ['Symbol', 'Name', 'Exchange'], e)
    write_csv(os.path.join(a.out_dir, 'listing_sic.csv'), ['Symbol', 'SIC', 'Filer Category', 'Annual Form'], s)
    c = cut(ex, a.top)
    with open(os.path.join(a.out_dir, 'listing_cut.json'), 'w', encoding='utf-8') as f:
        json.dump(c, f)
    print(f'{len(e)} registrants of SIC {", ".join(a.sic)} among the first {c["read"]} of {c["listed"]} listed')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
