#!/usr/bin/env python3
"""input.filings-history: a company's long-run annual record from SEC XBRL companyfacts, every figure tied to the annual
filing it came from (DESIGN.md §8.1, the filings-history port; kind `filings`). No model. Standard library only.

Usage:
  filings_history.py build --universe U.csv [--tickers T ...] [--root DIR] [--cache DIR]
        one record per ticker (every ticker in U.csv when --tickers is not given), written to
        <root>/data/input.filings-history/<TICKER>.json and <TICKER>.md. Without --cache it fetches
        https://data.sec.gov/api/xbrl/companyfacts/CIK<cik>.json once per ticker, needs SEC_USER_AGENT, and keeps the raw
        file under <root>/data/input.filings-history/raw/, so the same run can be replayed offline with --cache <that folder>.
        With --cache DIR it reads DIR/CIK<cik>.json and makes no network call.
  filings_history.py --selftest      the reading rules on fixed facts and on the recorded cache in fixtures/, no network
  filings_history.py --mutants       each reading rule broken on a copy: its --selftest must fail
Exit: 0 · 1 a ticker could not be read (printed as a typed gap; the others are still written) or a check failed · 2 usage

The universe file is CSV with a header `ticker,cik,name`: the declared list of instruments (DESIGN.md §8.2). A ticker not in it
is a usage error: this module never guesses a CIK.

Each record holds one row per fiscal year that companyfacts carries on an annual filing (10-K, 20-F, 40-F, or an amendment):
revenue and its growth, operating income and margin, net income, operating cash flow, capex, FCF and FCF margin, an ROIC proxy
(operating income x 0.79 over debt + equity - cash), diluted shares, buybacks, dividends, cash spent on acquisitions, total
debt, equity and cash. Each value names the accession of the filing it came from (the LATEST annual filing that reports that
fiscal year, so a restatement wins) and the us-gaap tag used. A value companyfacts does not carry is null in the JSON and blank
in the table (N/A·NOTFOUND: not tagged), never zero; a year with no revenue tag is listed as a gap. Revenue CAGRs over 5 and 10
years are computed from the table.

Flows are read only from facts covering a full year (350-380 days) ending on the fiscal year end; balances from the instant at
the fiscal year end. The fiscal-year label follows the company's own usage (a year ending 2026-01-31 is FY2025 when its filings
call it so), from SEC's `fy` field and the company's usual offset between `fy` and the year the period mostly falls in.

A fetch that fails is N/A·NOTOOL with the URL tried; a CIK with no companyfacts file (HTTP 404) is N/A·NOTFOUND. A record
carries no holding and no criteria status: it is a public company's public filings, read.
SEC_USER_AGENT is the contact User-Agent SEC's fair-access policy asks for; there is no default. Pacing is 5 requests a second.
"""
import argparse, csv, datetime, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request
from pathlib import Path

MODULE, KIND = 'input.filings-history', 'filings'
HERE = Path(__file__).resolve().parent
FIX = HERE.parent / 'fixtures'
UA_ENV = 'SEC_USER_AGENT'
FACTS_URL = 'https://data.sec.gov/api/xbrl/companyfacts/CIK{:010d}.json'
FLOW = {
    'revenue': ['RevenueFromContractWithCustomerExcludingAssessedTax', 'Revenues', 'SalesRevenueNet',
                'RevenueFromContractWithCustomerIncludingAssessedTax', 'SalesRevenueGoodsNet'],
    'operating_income': ['OperatingIncomeLoss'],
    'net_income': ['NetIncomeLoss', 'ProfitLoss'],
    'ocf': ['NetCashProvidedByUsedInOperatingActivities', 'NetCashProvidedByUsedInOperatingActivitiesContinuingOperations'],
    'capex': ['PaymentsToAcquirePropertyPlantAndEquipment', 'PaymentsToAcquireProductiveAssets', 'PaymentsForCapitalImprovements'],
    'diluted_shares': ['WeightedAverageNumberOfDilutedSharesOutstanding'],
    'buybacks': ['PaymentsForRepurchaseOfCommonStock'],
    'dividends': ['PaymentsOfDividendsCommonStock', 'PaymentsOfDividends'],
    'acquisitions': ['PaymentsToAcquireBusinessesNetOfCashAcquired', 'PaymentsToAcquireBusinessesGross'],
}
INSTANT = {
    'debt': [['LongTermDebt'], ['LongTermDebtNoncurrent', 'LongTermDebtCurrent'], ['DebtInstrumentCarryingAmount']],
    'equity': [['StockholdersEquity'], ['StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest']],
    'cash': [['CashAndCashEquivalentsAtCarryingValue'],
             ['CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents']],
}
ANNUAL = {'10-K', '10-K/A', '20-F', '20-F/A', '40-F', '40-F/A'}
# Tags that name the SAME figure, read together: the latest filing reporting the year under any of them wins (pick()).
# Every other key keeps its tag order as a preference, because its fallbacks are different figures: the second OCF tag is
# continuing operations only, ProfitLoss includes the minority interest, and SalesRevenueGoodsNet is goods only.
SYNONYMS = {
    'revenue': [['RevenueFromContractWithCustomerExcludingAssessedTax', 'Revenues', 'SalesRevenueNet',
                 'RevenueFromContractWithCustomerIncludingAssessedTax'], ['SalesRevenueGoodsNet']],
    'capex': [['PaymentsToAcquirePropertyPlantAndEquipment', 'PaymentsToAcquireProductiveAssets', 'PaymentsForCapitalImprovements']],
}


def groups(key):
    """The tag groups pick() reads in order for one FLOW key."""
    return SYNONYMS.get(key) or [[t] for t in FLOW[key]]
_last = [0.0]


def user_agent():
    ua = os.environ.get(UA_ENV, '').strip()
    if not ua or '@' not in ua:
        sys.exit(f"REFUSED: {UA_ENV} is {'not set' if not ua else 'missing a contact address'}.\n"
                 "SEC EDGAR's fair-access policy requires every automated request to say who is asking and how to reach "
                 "them. Set it to your own details:\n"
                 f"  export {UA_ENV}='<your name or organisation> <your contact email>'\n"
                 "There is deliberately no default. Replay a recorded run offline with --cache DIR instead.")
    return ua


def get(url, ua):
    """One GET of exactly `url`, to *.sec.gov only. Returns (raw bytes, parsed JSON)."""
    if not re.match(r'^https://(?:www|data)\.sec\.gov/', url):
        raise ValueError(f'{url}: this module fetches from www.sec.gov and data.sec.gov only')
    wait = 0.2 - (time.time() - _last[0])
    if wait > 0: time.sleep(wait)
    _last[0] = time.time()
    headers = {'User-Agent': ua, 'Accept-Encoding': 'identity'}
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        raw = r.read()
    return raw, json.loads(raw)


def days(a, b):
    return (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days


def fiscal_years(cf):
    """{fy_end: fy_label} from the annual filings: each filing's own period end (the latest end it reports), labelled by the
    company's usual offset between SEC's `fy` field and the year the period mostly falls in.

    A filing's `fy` field can be one year off its own period (a 10-K for the year ending 2022-12-31 carrying fy=2021), so
    the ends come from the filings, not from the fy field: taking the latest end per fy would drop a year and shift every
    CAGR by one."""
    own = {}                                           # accession -> [own period end, fy, filed]
    for tag in ('Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'NetIncomeLoss', 'OperatingIncomeLoss',
                'StockholdersEquity', 'NetCashProvidedByUsedInOperatingActivities'):
        for unit in (cf.get('facts', {}).get('us-gaap', {}).get(tag, {}).get('units', {}) or {}).values():
            for f in unit:
                if f.get('form') in ANNUAL and f.get('fp') == 'FY' and f.get('fy') and f.get('end'):
                    cur = own.setdefault(f.get('accn') or f['end'], [f['end'], f['fy'], f.get('filed', '')])
                    if f['end'] > cur[0]:
                        cur[0] = f['end']
    first = {}                                         # end -> (filed, fy) of the earliest filing whose own period it is
    for end, fy, filed in own.values():
        if end not in first or filed < first[end][0]:
            first[end] = (filed, fy)
    # A first annual filing after a listing carries earlier full years as comparatives that are no filing's own period.
    # Full-year flows that end before the earliest own period are kept as years; later ones are not added, so a mis-dated
    # context inside the span cannot invent a year.
    if first:
        earliest = min(first)
        for tag in ('Revenues', 'RevenueFromContractWithCustomerExcludingAssessedTax', 'NetIncomeLoss',
                    'NetCashProvidedByUsedInOperatingActivities'):
            for unit in (cf.get('facts', {}).get('us-gaap', {}).get(tag, {}).get('units', {}) or {}).values():
                for f in unit:
                    e = f.get('end')
                    if f.get('form') in ANNUAL and f.get('fy') and e and e < earliest and e not in first and \
                            f.get('start') and 350 <= days(f['start'], e) <= 380:
                        first[e] = (f.get('filed', ''), None)
    labelled = {end: v for end, v in first.items() if v[1] is not None}
    # The year a fiscal year mostly falls in: a 52/53-week year ending 2016-01-02 is 2015's. Some early filings carry an fy
    # one year off the company's later ones, so every end is labelled by that year plus the company's usual offset, which
    # keeps the names it uses now (a year ending 2026-01-31 = FY2025).
    eff = lambda end: (datetime.date.fromisoformat(end) - datetime.timedelta(days=7)).year
    offsets = [fy - eff(end) for end, (_, fy) in labelled.items()]
    usual = max(set(offsets), key=lambda o: (offsets.count(o), o)) if offsets else 0
    return {end: eff(end) + usual for end in first}


def pick(cf, tags, fy_end, flow=True, conflicts=None):
    """(value, tag, accession, filed) for this fiscal year from the LATEST annual filing that reports it under ANY of the tags
    (restatements win); the tag order breaks a tie only inside that one filing.

    A filing can tag an earlier year's value on the current year's context under one tag and the right value under another,
    and the next year's filing then reports the right one. So: the latest filing across tags first; and inside one filing, a
    value that the same filing also reports for ANOTHER fiscal year under any of these tags gives way to one that it does not,
    when the tags disagree."""
    cands = []                                     # (filed, accession, tag order, tag, fact)
    for i, tag in enumerate(tags):
        units = cf.get('facts', {}).get('us-gaap', {}).get(tag, {}).get('units', {}) or {}
        rows = units.get('USD') or units.get('shares') or next(iter(units.values()), [])
        for f in rows:
            if f.get('form') not in ANNUAL or f.get('end') != fy_end: continue
            if flow and not (f.get('start') and 350 <= days(f['start'], f['end']) <= 380): continue
            if not flow and f.get('start'): continue
            cands.append((f.get('filed', ''), f.get('accn'), i, tag, f))
    if not cands:
        return None, None, None, None
    latest = max(c[0] for c in cands)
    accn = max(c[1] or '' for c in cands if c[0] == latest)
    mine = sorted((c for c in cands if c[0] == latest and (c[1] or '') == accn), key=lambda c: c[2])
    if len({c[4]['val'] for c in mine}) > 1:
        def elsewhere(v):                          # the same filing reports v for another full year under one of these tags
            for tag in tags:
                units = cf.get('facts', {}).get('us-gaap', {}).get(tag, {}).get('units', {}) or {}
                for f in units.get('USD') or units.get('shares') or next(iter(units.values()), []):
                    if f.get('accn') == accn and f.get('end') != fy_end and f.get('val') == v and \
                            (not flow or (f.get('start') and 350 <= days(f['start'], f['end']) <= 380)):
                        return True
            return False
        mine = [c for c in mine if not elsewhere(c[4]['val'])] or mine
        # When one filing's synonyms still disagree after the rule above, no rule picks the reported total (one tag may be
        # a segment only, another may add a one-off item). So the tag order stands and the disagreement is recorded, for
        # the reader to resolve from the filing's own income statement (N/A·CONFLICT until then).
        if conflicts is not None and len({c[4]['val'] for c in mine}) > 1:
            conflicts.append({c[3]: c[4]['val'] for c in mine})
    _, _, _, tag, best = mine[0]
    return best['val'], tag, best.get('accn'), best.get('filed')


def build(ticker, cik, cf):
    ends = fiscal_years(cf)
    rows = []
    for end in sorted(ends):
        r = {'fy': ends[end], 'fy_end': end, 'src': {}}
        for k, tags in FLOW.items():
            v = tag = accn = filed = None
            for g in groups(k):
                cf_ = []
                v, tag, accn, filed = pick(cf, g, end, True, cf_)
                if v is not None: break
            r[k] = v
            if v is not None: r['src'][k] = {'tag': tag, 'accession': accn, 'filed': filed}
            if v is not None and cf_: r['src'][k]['conflict'] = cf_[0]
        for k, alts in INSTANT.items():
            r[k] = None
            for tags in alts:
                vals = [pick(cf, [t], end, False) for t in tags]
                if all(v[0] is not None for v in vals):
                    r[k] = sum(v[0] for v in vals)
                    r['src'][k] = {'tag': '+'.join(tags), 'accession': vals[0][2], 'filed': vals[0][3]}
                    break
        rows.append(r)
    rows = [r for r in rows if any(r[k] is not None for k in ('revenue', 'net_income', 'operating_income'))]
    for i, r in enumerate(rows):
        prev = rows[i - 1] if i else None
        r['revenue_growth'] = (r['revenue'] / prev['revenue'] - 1) if prev and r['revenue'] and prev.get('revenue') else None
        r['op_margin'] = r['operating_income'] / r['revenue'] if r['revenue'] and r['operating_income'] is not None else None
        # no capex tag is a blank FCF, never OCF
        r['fcf'] = r['ocf'] - r['capex'] if r['ocf'] is not None and r['capex'] is not None else None
        r['fcf_margin'] = r['fcf'] / r['revenue'] if r['fcf'] is not None and r['revenue'] else None
        ic = (r['debt'] or 0) + (r['equity'] or 0) - (r['cash'] or 0) if r['equity'] is not None else None
        r['roic_proxy'] = r['operating_income'] * 0.79 / ic if r['operating_income'] is not None and ic and ic > 0 else None
    def cagr(n):
        withrev = [r for r in rows if r['revenue']]
        if len(withrev) < n + 1: return None
        a, b = withrev[-(n + 1)]['revenue'], withrev[-1]['revenue']
        return (b / a) ** (1 / n) - 1 if a and a > 0 and b > 0 else None
    gaps = [r['fy'] for r in rows if r['revenue'] is None]
    url = FACTS_URL.format(int(cik))
    filed = [s['filed'] for r in rows for s in r['src'].values() if s.get('filed')]
    return {'module': MODULE, 'kind': KIND, 'access': 'public', 'url': url, 'as_of': max(filed) if filed else None,
            'ticker': ticker, 'cik': cik, 'entity': cf.get('entityName'), 'years': len(rows), 'rows': rows,
            'revenue_cagr_5y': cagr(5), 'revenue_cagr_10y': cagr(10), 'revenue_gap_years': gaps,
            'revenue_tag_conflicts': {r['fy']: r['src']['revenue']['conflict'] for r in rows if 'conflict' in r['src'].get('revenue', {})},
            'source': url}


def money(v):
    if v is None: return ''
    return f'{v / 1e6:,.1f}'


def pct(v):
    return '' if v is None else f'{v * 100:.1f}%'


def to_md(h):
    L = [f"# {h['ticker']} — annual record from SEC companyfacts ({h['entity']}, CIK {h['cik']})", '',
         f"From {h['source']} by `{MODULE}`, latest filing read {h['as_of']}. $ millions; shares in millions. Each value is from "
         f"the latest annual filing reporting that year (restatements win); `{h['ticker']}.json` beside this file names the "
         'accession and tag of every cell. Blank = not tagged (N/A·NOTFOUND), never zero.', '',
         f"Years: {h['years']}. Revenue CAGR 5y: {pct(h['revenue_cagr_5y']) or 'n/a'}; 10y: {pct(h['revenue_cagr_10y']) or 'n/a'}."
         + (f" Years with no revenue tag: {', '.join(map(str, h['revenue_gap_years']))}." if h['revenue_gap_years'] else '')
         + (f" **Revenue tags disagree inside one filing for FY {', '.join(map(str, h.get('revenue_tag_conflicts') or {}))}: read the"
            f" income statement before using those rows or any CAGR across them** ({h.get('revenue_tag_conflicts')})."
            if h.get('revenue_tag_conflicts') else ''), '',
         '| FY | FY end | Revenue | Growth | Op income | Op margin | Net income | OCF | Capex | FCF | FCF margin | ROIC proxy | '
         'Diluted sh | Buybacks | Dividends | Acquisitions | Debt | Equity | Cash |',
         '|' + '---|' * 19]
    for r in h['rows']:
        sh = '' if r['diluted_shares'] is None else f"{r['diluted_shares'] / 1e6:,.1f}"
        L.append(f"| {r['fy']} | {r['fy_end']} | {money(r['revenue'])} | {pct(r['revenue_growth'])} | {money(r['operating_income'])} | "
                 f"{pct(r['op_margin'])} | {money(r['net_income'])} | {money(r['ocf'])} | {money(r['capex'])} | {money(r['fcf'])} | "
                 f"{pct(r['fcf_margin'])} | {pct(r['roic_proxy'])} | {sh} | {money(r['buybacks'])} | {money(r['dividends'])} | "
                 f"{money(r['acquisitions'])} | {money(r['debt'])} | {money(r['equity'])} | {money(r['cash'])} |")
    return '\n'.join(L) + '\n'


def read_universe(path):
    """{TICKER: (cik, name)} from a declared universe file (CSV: ticker,cik,name)."""
    with open(path, newline='', encoding='utf-8') as fh:
        rd = csv.DictReader(fh)
        if not rd.fieldnames or not {'ticker', 'cik'} <= set(rd.fieldnames):
            raise ValueError(f'{path}: a universe file needs a header with ticker and cik')
        out = {}
        for r in rd:
            t = (r.get('ticker') or '').strip().upper()
            if not re.fullmatch(r'[A-Z0-9][A-Z0-9.\-]{0,15}', t):
                raise ValueError(f'{path}: ticker {t!r}: letters, digits, dot or dash (it names a file under data/)')
            out[t] = (int(r['cik']), (r.get('name') or '').strip())
        return out


def run(argv, fetch=None):
    """The build command. `fetch(url) -> (raw, parsed)` is injected by the self-test; otherwise SEC is fetched."""
    ap = argparse.ArgumentParser(prog='filings_history.py build')
    ap.add_argument('--universe', required=True); ap.add_argument('--tickers', nargs='*')
    ap.add_argument('--root', default='.'); ap.add_argument('--cache')
    a = ap.parse_args(argv)
    try:
        uni = read_universe(a.universe)
    except (OSError, ValueError, KeyError) as e:
        print(f'usage: {e}', file=sys.stderr); return 2
    want = [t.upper() for t in a.tickers] if a.tickers else sorted(uni)
    outside = [t for t in want if t not in uni]
    if outside:
        print(f'usage: not in the declared universe {a.universe}: {", ".join(outside)}', file=sys.stderr); return 2
    if a.cache:
        def fetch(url):
            p = Path(a.cache) / url.rsplit('/', 1)[1]
            if not p.exists():
                raise FileNotFoundError(f'{p}: not in the cache')
            raw = p.read_bytes()
            return raw, json.loads(raw)
    elif fetch is None:
        ua = user_agent()
        fetch = lambda url: get(url, ua)
    out = Path(a.root) / 'data' / MODULE
    out.mkdir(parents=True, exist_ok=True)
    bad = 0
    for t in want:
        cik = uni[t][0]
        url = FACTS_URL.format(cik)
        try:
            raw, cf = fetch(url)
        except urllib.error.HTTPError as e:
            code = 'N/A·NOTFOUND (no companyfacts file for this CIK)' if e.code == 404 else f'N/A·NOTOOL (HTTP {e.code})'
            print(f'{t}: {code}: {url}', file=sys.stderr); bad += 1; continue
        except FileNotFoundError as e:
            print(f'{t}: N/A·NOTFOUND ({e}): {url}', file=sys.stderr); bad += 1; continue
        except Exception as e:
            print(f'{t}: N/A·NOTOOL (fetch failed: {e}): {url}', file=sys.stderr); bad += 1; continue
        if not a.cache:
            (out / 'raw').mkdir(exist_ok=True)
            (out / 'raw' / url.rsplit('/', 1)[1]).write_bytes(raw)
        h = build(t, cik, cf)
        (out / f'{t}.json').write_text(json.dumps(h, indent=1))
        (out / f'{t}.md').write_text(to_md(h))
        print(f"{t}: {h['years']} years ({h['rows'][0]['fy'] if h['rows'] else '-'}..{h['rows'][-1]['fy'] if h['rows'] else '-'})")
    return 1 if bad else 0


def selftest():
    """Fixed companyfacts, invented for EX- names; then the recorded cache in fixtures/. No network."""
    ok = bad = 0

    def expect(label, got, want):
        nonlocal ok, bad
        good = got == want
        ok, bad = ok + good, bad + (not good)
        print(f'  {"ok " if good else "BAD"} {label}' + ('' if good else f': want {want!r}, got {got!r}'))

    def fact(start, end, val, accn, filed, fy, form='10-K'):
        return {'start': start, 'end': end, 'val': val, 'accn': accn, 'filed': filed, 'fy': fy, 'fp': 'FY', 'form': form}
    k24, k25 = ('A-24', '2025-03-03'), ('A-25', '2026-03-02')
    ex = [fact('2024-01-01', '2024-12-31', 13_825_000, *k24, 2024)]            # FY2022's value on a 2024 context
    rv = [fact('2023-01-01', '2023-12-31', 0, *k24, 2024), fact('2024-01-01', '2024-12-31', 4_400_000, *k24, 2024)]
    inc24 = [fact('2022-01-01', '2022-12-31', 13_825_000, *k24, 2024), fact('2023-01-01', '2023-12-31', 0, *k24, 2024),
             fact('2024-01-01', '2024-12-31', 4_418_000, *k24, 2024)]
    inc25 = [fact('2024-01-01', '2024-12-31', 4_418_000, *k25, 2025), fact('2025-01-01', '2025-12-31', 70_918_000, *k25, 2025)]

    def cf(inc):
        g = {'RevenueFromContractWithCustomerExcludingAssessedTax': {'units': {'USD': ex}},
             'Revenues': {'units': {'USD': rv}},
             'RevenueFromContractWithCustomerIncludingAssessedTax': {'units': {'USD': inc}}}
        return {'facts': {'us-gaap': g}}
    tags = groups('revenue')[0]
    expect('a mis-dated value under the first tag: the latest filing across tags wins (4.418M), not the first tag (13.825M)',
           pick(cf(inc24 + inc25), tags, '2024-12-31')[:3],
           (4_418_000, 'RevenueFromContractWithCustomerIncludingAssessedTax', 'A-25'))
    expect('before the next filing: a value the same filing also gives another year gives way when the tags disagree',
           pick(cf(inc24), tags, '2024-12-31')[0] != 13_825_000, True)
    expect('...and an agreeing value inside one filing is kept (0 under two tags)', pick(cf(inc24), tags, '2023-12-31')[0], 0)
    rest = {'facts': {'us-gaap': {'Revenues': {'units': {'USD': [
        fact('2020-01-01', '2020-12-31', 100, 'B-20', '2021-02-01', 2020),
        fact('2020-01-01', '2020-12-31', 90, 'B-22', '2022-02-01', 2022)]}}}}}
    seg = {'facts': {'us-gaap': {
        'RevenueFromContractWithCustomerExcludingAssessedTax': {'units': {'USD': [fact('2020-01-01', '2020-12-31', 1_334_667_000, 'H-23', '2023-02-27', 2022)]}},
        'Revenues': {'units': {'USD': [fact('2020-01-01', '2020-12-31', 2_079_583_000, 'H-23', '2023-02-27', 2022)]}}}}}
    cx = []
    expect('two revenue synonyms in one filing that disagree: the tag order stands and the conflict is recorded',
           (pick(seg, tags, '2020-12-31', True, cx)[0], cx), (1_334_667_000, [{'RevenueFromContractWithCustomerExcludingAssessedTax': 1_334_667_000, 'Revenues': 2_079_583_000}]))
    expect('a restatement in a later filing wins', pick(rest, tags, '2020-12-31')[:3], (90, 'Revenues', 'B-22'))

    expect('every FLOW tag is in exactly one group of its key', all(sorted(sum(groups(k), [])) == sorted(FLOW[k]) for k in FLOW), True)
    cont = {'facts': {'us-gaap': {
        'NetCashProvidedByUsedInOperatingActivities': {'units': {'USD': [fact('2018-12-30', '2019-12-28', 166_522_000, 'S-20', '2020-01-29', 2019)]}},
        'NetCashProvidedByUsedInOperatingActivitiesContinuingOperations': {'units': {'USD': [
            fact('2018-12-30', '2019-12-28', 22_177_000, 'S-22', '2022-02-02', 2021)]}},
        'Revenues': {'units': {'USD': [fact('2018-12-30', '2019-12-28', 800_000_000, 'S-20', '2020-01-29', 2019)]}}}}}
    expect('OCF is the total (166.5M), not a later filing\'s continuing-operations figure (22.2M)',
           build('EX-CO9', 1, cont)['rows'][0]['ocf'], 166_522_000)
    def one_year(capex):
        g = {'Revenues': {'units': {'USD': [fact('2015-01-01', '2015-12-31', 1000, 'C-15', '2016-03-01', 2015, '20-F')]}},
             'NetCashProvidedByUsedInOperatingActivities': {'units': {'USD': [
                 fact('2015-01-01', '2015-12-31', 300, 'C-15', '2016-03-01', 2015, '20-F')]}}}
        if capex is not None:
            g['PaymentsToAcquirePropertyPlantAndEquipment'] = {'units': {'USD': [
                fact('2015-01-01', '2015-12-31', capex, 'C-15', '2016-03-01', 2015, '20-F')]}}
        r = build('EX-CO9', 1, {'facts': {'us-gaap': g}})['rows'][0]
        return r['fcf'], r['fcf_margin']
    expect('no capex tag is a blank FCF, never OCF', one_year(None), (None, None))
    expect('with capex, FCF is OCF less capex', one_year(120), (180, 0.18))

    lab = [fact('2020-01-01', '2020-12-31', 13_978, 'L-21', '2022-02-25', 2021), fact('2021-01-01', '2021-12-31', 16_120, 'L-21', '2022-02-25', 2021),
           fact('2021-01-01', '2021-12-31', 16_120, 'L-22', '2023-02-28', 2021), fact('2022-01-01', '2022-12-31', 14_877, 'L-22', '2023-02-28', 2021),
           fact('2022-01-01', '2022-12-31', 14_877, 'L-23', '2024-02-27', 2023), fact('2023-01-01', '2023-12-31', 12_162, 'L-23', '2024-02-27', 2023)]
    expect('a filing tagged with the prior fy loses no year and keeps each label',
           fiscal_years({'facts': {'us-gaap': {'Revenues': {'units': {'USD': lab}}}}}),
           {'2020-12-31': 2020, '2021-12-31': 2021, '2022-12-31': 2022, '2023-12-31': 2023})
    jan = [fact('2024-02-01', '2025-01-31', 5, 'J-24', '2025-03-20', 2024), fact('2025-02-01', '2026-01-31', 6, 'J-25', '2026-03-19', 2025)]
    expect('a January year end keeps the company\'s own label (a year ending 2026-01-31 is FY2025)',
           fiscal_years({'facts': {'us-gaap': {'Revenues': {'units': {'USD': jan}}}}}), {'2025-01-31': 2024, '2026-01-31': 2025})
    mar = [fact('2012-04-01', '2013-03-31', 1, 'V-13', '2013-05-01', 2012), fact('2013-04-01', '2014-03-31', 2, 'V-14', '2014-05-01', 2014),
           fact('2014-04-01', '2015-03-31', 3, 'V-15', '2015-05-01', 2015), fact('2015-04-01', '2016-03-31', 4, 'V-16', '2016-05-01', 2016)]
    expect('an early filing one fy off the later ones is relabelled (no missing label)',
           fiscal_years({'facts': {'us-gaap': {'Revenues': {'units': {'USD': mar}}}}}),
           {'2013-03-31': 2013, '2014-03-31': 2014, '2015-03-31': 2015, '2016-03-31': 2016})
    ipo = [fact('2019-08-01', '2020-07-31', 1, 'C-22', '2022-06-30', 2022), fact('2020-08-01', '2021-07-31', 2, 'C-22', '2022-06-30', 2022),
           fact('2021-08-01', '2022-07-30', 3, 'C-22', '2022-06-30', 2022), fact('2022-07-31', '2023-07-29', 4, 'C-23', '2023-06-28', 2023)]
    expect('comparatives in a first annual filing after a listing are kept as years',
           fiscal_years({'facts': {'us-gaap': {'Revenues': {'units': {'USD': ipo}}}}}),
           {'2020-07-31': 2020, '2021-07-31': 2021, '2022-07-30': 2022, '2023-07-29': 2023})
    wk = [fact('2015-01-04', '2016-01-02', 1, 'W-15', '2016-02-20', 2015), fact('2016-01-03', '2016-12-31', 2, 'W-16', '2017-02-20', 2016)]
    expect('a 52/53-week year ending 2016-01-02 is FY2015, the next one FY2016',
           fiscal_years({'facts': {'us-gaap': {'Revenues': {'units': {'USD': wk}}}}}), {'2016-01-02': 2015, '2016-12-31': 2016})

    # The recorded cache: three invented companies, the build command end to end, offline.
    uni = FIX / 'universe.csv'
    with tempfile.TemporaryDirectory() as d:
        rc = run(['--universe', str(uni), '--root', d, '--cache', str(FIX / 'cache')])
        out = Path(d) / 'data' / MODULE
        expect('build on the recorded cache: exit 0, a .json and a .md per universe name, under data/input.filings-history/',
               (rc, sorted(p.name for p in out.iterdir())),
               (0, ['EX-CO1.json', 'EX-CO1.md', 'EX-CO2.json', 'EX-CO2.md', 'EX-CO3.json', 'EX-CO3.md']))
        h1 = json.loads((out / 'EX-CO1.json').read_text()) if rc == 0 else {}
        r1 = {r['fy']: r for r in h1.get('rows', [])}
        expect('EX-CO1: thirteen years, FY2013 (the first filing\'s comparative) to FY2025', (h1.get('years'), min(r1 or [0]), max(r1 or [0])), (13, 2013, 2025))
        expect('EX-CO1 FY2023: the restatement in the FY2024 filing wins (512.0M, accession EX1-25)',
               (r1.get(2023, {}).get('revenue'), r1.get(2023, {}).get('src', {}).get('revenue', {}).get('accession')),
               (512_000_000, 'EX1-25'))
        expect('EX-CO1 FY2025: a quarter ending on the year end is never the year (640.0M, not 170.0M)',
               r1.get(2025, {}).get('revenue'), 640_000_000)
        expect('EX-CO1 FY2019: no capex tag, so FCF is blank', (r1.get(2019, {}).get('capex'), r1.get(2019, {}).get('fcf')), (None, None))
        expect('EX-CO1: the 10-year revenue CAGR is computed from the table',
               round(h1.get('revenue_cagr_10y') or 0, 6), round((640 / 300) ** 0.1 - 1, 6))
        expect('EX-CO1: the record names its module, kind, source URL and latest filing date',
               (h1.get('module'), h1.get('kind'), h1.get('url'), h1.get('as_of')),
               (MODULE, KIND, FACTS_URL.format(99990001), '2026-02-20'))
        h2 = json.loads((out / 'EX-CO2.json').read_text()) if rc == 0 else {}
        expect('EX-CO2: a January year end and two comparatives before the first filing: FY2020..FY2025',
               [(r['fy'], r['fy_end']) for r in h2.get('rows', [])],
               [(2020, '2021-01-31'), (2021, '2022-01-31'), (2022, '2023-01-31'), (2023, '2024-01-31'), (2024, '2025-01-31'),
                (2025, '2026-01-31')])
        h3 = json.loads((out / 'EX-CO3.json').read_text()) if rc == 0 else {}
        expect('EX-CO3: a revenue-tag disagreement inside one filing is recorded for FY2024', list(h3.get('revenue_tag_conflicts', {})), ['2024'])
        md = (out / 'EX-CO3.md').read_text() if rc == 0 else ''
        expect('EX-CO3.md flags the disagreement in its header', 'Revenue tags disagree inside one filing for FY 2024' in md, True)
        held = [k for k in json.dumps([h1, h2, h3]).lower().split('"') if k in ('holding', 'held', 'quantity', 'weight', 'criteria', 'status')]
        expect('no record carries a holding or a criteria-status field', held, [])
        expect('a ticker outside the declared universe is a usage error (2)',
               run(['--universe', str(uni), '--tickers', 'EX-CO7', '--root', d, '--cache', str(FIX / 'cache')]), 2)
        rc = run(['--universe', str(uni), '--tickers', 'EX-CO1', '--root', d, '--cache', str(Path(d) / 'empty')])
        expect('a ticker missing from the cache is a typed gap, exit 1', rc, 1)
        env = {k: v for k, v in os.environ.items() if k != UA_ENV}
        p = subprocess.run([sys.executable, '-B', __file__, 'build', '--universe', str(uni), '--root', d],
                           capture_output=True, text=True, env=env)
        expect('a network run without SEC_USER_AGENT is refused before any request', (p.returncode, 'REFUSED' in p.stderr), (1, True))
        def fake(url):
            raw = (FIX / 'cache' / url.rsplit('/', 1)[1]).read_bytes()
            return raw, json.loads(raw)
        rc = run(['--universe', str(uni), '--tickers', 'EX-CO2', '--root', str(Path(d) / 'net')], fetch=fake)
        expect('a fetched run keeps the raw file under data/input.filings-history/raw/ for an offline replay',
               (rc, (Path(d) / 'net' / 'data' / MODULE / 'raw' / 'CIK0099990002.json').exists()), (0, True))
    expect('only *.sec.gov is ever fetched', _refuses_other_host(), True)
    print(f'selftest: {ok}/{ok + bad}')
    return 0 if bad == 0 else 1


def _refuses_other_host():
    try:
        get('https://example.org/x.json', 'test test@example.org')
    except ValueError:
        return True
    return False


# Each mutant is one patch to this file. --mutants applies each to a copy and runs --selftest: it must fail.
MUTANTS = {
    'wrong-row (the earliest filing wins: a restatement lost)':
        ("    latest = max(c[0] for c in cands)\n", "    latest = min(c[0] for c in cands)\n"),
    'invented-number (no capex tag read as zero capex: FCF = OCF)':
        ("r['ocf'] - r['capex'] if r['ocf'] is not None and r['capex'] is not None else None",
         "r['ocf'] - (r['capex'] or 0) if r['ocf'] is not None else None"),
    'the first tag that has a value wins, from its own latest filing':
        ("    latest = max(c[0] for c in cands)\n",
         "    latest = max(c[0] for c in cands if c[2] == min(x[2] for x in cands))\n"),
    'inside one filing, a value it also gives another year is not set aside':
        ("        mine = [c for c in mine if not elsewhere(c[4]['val'])] or mine\n", "        pass\n"),
    'every key\'s tags read as synonyms (OCF = a later continuing-operations figure)':
        ("    return SYNONYMS.get(key) or [[t] for t in FLOW[key]]\n", "    return SYNONYMS.get(key) or [FLOW[key]]\n"),
    'the latest end per fy is the fiscal year (a year lost, the next mislabelled)':
        ("                    if f['end'] > cur[0]:\n", "                    if f['end'] > cur[0] and False:\n"),
    'each filing\'s own fy is kept as the label':
        ("    return {end: eff(end) + usual for end in first}\n", "    return {end: (eff(end) + usual if fy is None else fy) for end, (_, fy) in first.items()}\n"),
    'the calendar year of the end date is the label (a 52/53-week year ending 2016-01-02 read as FY2016)':
        ("datetime.timedelta(days=7)).year", "datetime.timedelta(days=0)).year"),
    'comparative-only years before the first filing are dropped':
        ("                        first[e] = (f.get('filed', ''), None)\n", "                        pass\n"),
    'a disagreement between revenue synonyms in one filing goes unrecorded':
        ("            conflicts.append({c[3]: c[4]['val'] for c in mine})\n", "            pass\n"),
    'a quarter accepted as the year':
        ("            if flow and not (f.get('start') and 350 <= days(f['start'], f['end']) <= 380): continue\n",
         "            if flow and not f.get('start'): continue\n"),
    'a default User-Agent':
        ("    ua = os.environ.get(UA_ENV, '').strip()\n", "    ua = os.environ.get(UA_ENV, '').strip() or 'research x@example.org'\n"),
}


def run_mutants():
    src = Path(__file__).read_text()
    code, sep, rest = src.partition('\n# Each mutant is one patch')      # patch the code only, never this table's own strings
    caught = 0
    for name, (old, new) in MUTANTS.items():
        if code.count(old) != 1:
            print(f'  BAD mutant {name}: its patch site is not in the file exactly once (void)'); continue
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / 'm'; (d / 'src').mkdir(parents=True)
            shutil.copytree(FIX, d / 'fixtures')
            (d / 'src' / 'filings_history.py').write_text(code.replace(old, new) + sep + rest)
            env = {k: v for k, v in os.environ.items() if k != UA_ENV}
            rc = subprocess.run([sys.executable, '-B', str(d / 'src' / 'filings_history.py'), '--selftest'],
                                capture_output=True, text=True, env=env, timeout=120)
            fails = [l.strip() for l in rc.stdout.splitlines() if l.strip().startswith('BAD')]
        hit = rc.returncode != 0 and bool(fails) and 'Traceback' not in rc.stderr
        caught += hit
        print(f"  {'ok ' if hit else 'BAD'} mutant {name} caught" + (f': {fails[0][4:90]}' if fails else
                                                                    f' — NOT caught (rc {rc.returncode})'))
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return run_mutants()
    if argv[:1] == ['build']:
        return run(argv[1:])
    print(__doc__.split('\n\n')[1], file=sys.stderr)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
