#!/usr/bin/env python3
"""input.coverage-map: the identifier normalizer. Gives every foreign listing in a theme graph one spelling, the ticker
with its exchange suffix (EX-FOO.DE, EX-0001.T, EX-BAR.PA), so a foreign listing can never clash with a US ticker. It is the
graph check's rule R8 made into a fix (map_graph.py). Standard library only, no model, no network.

  map_ids.py --root DIR [--theme T<n>] [--check]     every DIR/graphs/*.json (or one theme's)
  map_ids.py FILE [FILE ...] [--check]
  map_ids.py --selftest

"TYO:EX-0001" becomes "EX-0001.T"; a bare "EX-FOO" whose exchange is "XETRA" becomes "EX-FOO.DE". A ticker already in R8's form
is left alone; a US listing is never touched. Anything it cannot map is printed as UNRESOLVED and left unchanged, for a
human or an agent, never guessed. --check changes nothing and exits 1 if any ticker would change or is unresolved.
Excluded entries are rewritten too, so a graph's ids stay one spelling.
Exit: 0 · 1 (--check: something to change or unresolved; --selftest: a case failed) · 2 usage error
"""
import glob, json, os, re, shutil, sys, tempfile

SUFFIX = {   # exchange code or name (upper case) -> suffix
    'TYO': 'T', 'TSE': 'T', 'TOKYO': 'T', 'JPX': 'T', 'SHA': 'SS', 'SSE': 'SS', 'SHANGHAI': 'SS', 'SHE': 'SZ', 'SZSE': 'SZ',
    'SHENZHEN': 'SZ', 'HKG': 'HK', 'HKEX': 'HK', 'SEHK': 'HK', 'HONG KONG': 'HK', 'KRX': 'KS', 'KOSPI': 'KS', 'KOREA': 'KS',
    'KOSDAQ': 'KQ', 'TPE': 'TW', 'TWSE': 'TW', 'TAIWAN': 'TW', 'TPEX': 'TWO', 'LON': 'L', 'LSE': 'L', 'LONDON': 'L', 'ETR': 'DE',
    'XETRA': 'DE', 'FRA': 'DE', 'FRANKFURT': 'DE', 'EPA': 'PA', 'EURONEXT PARIS': 'PA', 'PARIS': 'PA', 'EBR': 'BR',
    'EURONEXT BRUSSELS': 'BR', 'BRUSSELS': 'BR', 'AMS': 'AS', 'EURONEXT AMSTERDAM': 'AS', 'AMSTERDAM': 'AS', 'BIT': 'MI',
    'MILAN': 'MI', 'BORSA ITALIANA': 'MI', 'EURONEXT MILAN': 'MI', 'BME': 'MC', 'MADRID': 'MC', 'SWX': 'SW', 'SIX': 'SW',
    'SIX SWISS': 'SW', 'SWISS': 'SW', 'STO': 'ST', 'STOCKHOLM': 'ST', 'NASDAQ STOCKHOLM': 'ST', 'HEL': 'HE', 'HELSINKI': 'HE',
    'NASDAQ HELSINKI': 'HE', 'CPH': 'CO', 'COPENHAGEN': 'CO', 'NASDAQ COPENHAGEN': 'CO', 'OSL': 'OL', 'OSLO': 'OL', 'VIE': 'VI',
    'VIENNA': 'VI', 'ELI': 'LS', 'LISBON': 'LS', 'EURONEXT LISBON': 'LS', 'ISE': 'IR', 'DUBLIN': 'IR', 'EURONEXT DUBLIN': 'IR',
    'WSE': 'WA', 'WARSAW': 'WA', 'TSX': 'TO', 'TORONTO': 'TO', 'TSXV': 'V', 'TSX VENTURE': 'V', 'AUSTRALIA': 'AX',
    'NZX': 'NZ', 'NSE': 'NS', 'BSE': 'BO', 'SGX': 'SI', 'SINGAPORE': 'SI', 'JSE': 'JO', 'TASE': 'TA', 'TEL AVIV': 'TA',
    'BMV': 'MX', 'MEXICO': 'MX', 'B3': 'SA', 'BOVESPA': 'SA', 'IDX': 'JK', 'SET': 'BK', 'BURSA': 'KL', 'TADAWUL': 'SR',
}
R8 = re.compile(r'[A-Z0-9][A-Z0-9&-]*\.[A-Z]{1,4}')


def suffix_for(exchange):
    e = re.sub(r'\s+', ' ', str(exchange or '').upper()).strip()
    if e in SUFFIX:
        return SUFFIX[e]
    for name in sorted(SUFFIX, key=len, reverse=True):               # "Tokyo Stock Exchange (Prime)" -> TOKYO
        if len(name) > 3 and name in e:
            return SUFFIX[name]
    return None


def fixed(ticker, exchange):
    """-> (new ticker, None) or (old ticker, why it cannot be fixed)."""
    t = re.sub(r'\s+', '-', str(ticker or '').strip().upper())         # a share class: "EX-FOO B" -> EX-FOO-B
    if R8.fullmatch(t):
        return t, None
    m = re.fullmatch(r'([A-Z ]+):([A-Z0-9&.-]+)', t)                   # EXCH:CODE
    if m:
        s = suffix_for(m.group(1))
        return (f'{m.group(2)}.{s}', None) if s else (t, f'unknown exchange prefix {m.group(1)}')
    s = suffix_for(exchange)
    if s and re.fullmatch(r'[A-Z0-9][A-Z0-9&-]*', t):
        return f'{t}.{s}', None
    return t, f'no suffix for exchange {exchange!r}'


def normalize(paths, check):
    changed = unresolved = 0
    lines = []
    for path in paths:
        g = json.load(open(path, encoding='utf-8'))
        foreign = {}                                                   # old -> new, for the excluded lists
        for layer in g.get('layers') or []:
            for c in layer.get('companies') or []:
                if c.get('listing', 'US') == 'US':
                    continue
                new, why = fixed(c.get('ticker'), c.get('exchange'))
                if why:
                    unresolved += 1
                    lines.append(f'UNRESOLVED {path} {layer.get("id")}: {c.get("ticker")} ({why})')
                elif new != c.get('ticker'):
                    changed += 1
                    foreign[str(c.get('ticker'))] = new
                    c['ticker'] = new
        for layer in g.get('layers') or []:
            for x in layer.get('excluded') or []:
                if str(x.get('ticker')) in foreign:
                    x['ticker'] = foreign[str(x['ticker'])]
        if foreign and not check:
            with open(path, 'w', encoding='utf-8') as fh:
                json.dump(g, fh, indent=1, ensure_ascii=False)
                fh.write('\n')
        for old, new in sorted(foreign.items()):
            lines.append(f'{"would change" if check else "changed"} {path}: {old} -> {new}')
    lines.append(f'{changed} tickers {"to change" if check else "changed"}, {unresolved} unresolved')
    return lines, (1 if check and (changed or unresolved) else 0)


def selftest():
    fails = n = 0

    def ok(cond, label):
        nonlocal fails, n
        n += 1
        fails += not cond
        print(f'  {"ok    " if cond else "FAILED"} {label}')
    d = tempfile.mkdtemp()
    try:
        g = {'theme': 'T1', 'layers': [{'id': 'T1.x', 'companies': [
            {'ticker': 'TYO:EX-0001', 'listing': 'foreign', 'exchange': 'Tokyo'},
            {'ticker': 'EX-FOO', 'listing': 'foreign', 'exchange': 'XETRA'},
            {'ticker': 'EX-BAR.PA', 'listing': 'foreign', 'exchange': 'Euronext Paris'},
            {'ticker': 'EX-ZZZ', 'listing': 'foreign', 'exchange': 'Atlantis Bourse'},
            {'ticker': 'EX-AAA', 'cik': '9000001'}],
            'excluded': [{'ticker': 'EX-FOO', 'reason': 'x'}]}]}
        gp = os.path.join(d, 'T1.json')
        json.dump(g, open(gp, 'w'))
        out, _ = normalize([gp], False)
        g2 = json.load(open(gp))
        tk = [c['ticker'] for c in g2['layers'][0]['companies']]
        ok('EX-0001.T' in tk, 'EXCH:CODE becomes CODE.suffix')
        ok('EX-FOO.DE' in tk, 'a bare ticker gets its exchange suffix')
        ok('EX-BAR.PA' in tk, "a ticker already in R8's form is left alone")
        ok('EX-AAA' in tk, 'a US ticker is never touched')
        ok('EX-ZZZ' in tk and any(l.startswith('UNRESOLVED') for l in out), 'an unknown exchange is reported, not guessed')
        ok(g2['layers'][0]['excluded'][0]['ticker'] == 'EX-FOO.DE', 'excluded entries follow the rename')
        out, rc = normalize([gp], True)
        ok(rc == 1 and '1 unresolved' in out[-1], '--check exits 1 while anything is unresolved')
        before = open(gp).read()
        normalize([gp], True)
        ok(open(gp).read() == before, '--check changes nothing')
    finally:
        shutil.rmtree(d, ignore_errors=True)
    print(f'map_ids selftest: {n - fails}/{n}')
    return 1 if fails else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    check = '--check' in argv
    root = theme = None
    paths, it = [], iter(argv)
    for a in it:
        if a == '--root':
            root = next(it, None)
        elif a == '--theme':
            theme = next(it, None)
        elif not a.startswith('--'):
            paths.append(a)
    if root:
        paths += sorted(glob.glob(os.path.join(root, 'graphs', f'{theme or "*"}.json')))
    if not paths:
        print(__doc__.split('\n\n')[1])
        return 2
    lines, rc = normalize(paths, check)
    print('\n'.join(lines))
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
