#!/usr/bin/env python3
"""Writes this module's recorded offline cache: nine invented filers (EX-VR1..EX-VR9, invented CIKs 9990001..9990009,
invented numbers), each a companyfacts response, a submissions list and, where a filing is newer than companyfacts, its
XBRL instance; and each one's daily closes and declared splits, the input of input.prices-monthly. Deterministic: run it
again and the files are byte-identical (the selftest checks that). Every company, number and filing here is made up.

What each one exercises:
  EX-VR1  clean, with a 2-for-1 split on 2024-06-17 (EPS and share counts filed before it sit on the old basis)
  EX-VR2  revenue under one tag for 2020-21 and another from 2022 (a tag switch), 2023 restated in the next 10-K, a loss
          in 2020, and convertible notes tagged only as an instrument at the latest date (the instrument cross-check)
  EX-VR3  companyfacts lags EDGAR: its Q3 10-Q is on the submissions list only, read from the filing's instance; and
          capex is tagged only with the filer's own element, read from the 10-K's instance
  EX-VR4  operating loss and negative EPS (scored the worst multiple)
  EX-VR5  a balance sheet older than 270 days (insufficient data)
  EX-VR6  no CIK (not an SEC filer: insufficient data)
  EX-VR7  no pretax tag (v3 on the filed EPS) and TTM FCF of the other sign to the fiscal year's
  EX-VR8  buybacks (diluted shares falling)
  EX-VR9  a high multiple, a fast grower

    python3 modules/criteria/valuation-rank/fixtures/make_fixtures.py [--check]
"""
import calendar, datetime as dt, json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE, PRICES = os.path.join(HERE, 'cache'), os.path.join(HERE, 'prices')
AS_OF = '2026-11-20'
R = 'RevenueFromContractWithCustomerExcludingAssessedTax'
P = 'IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest'


def accn(cik, yy, n):
    return f'{cik:010d}-{yy:02d}-{n:06d}'


def fact(start, end, val, a, filed, form='10-K', fp='FY'):
    f = {'end': end, 'val': val, 'accn': a, 'fy': int(filed[:4]), 'fp': fp, 'form': form, 'filed': filed}
    if start:
        f['start'] = start
    return f


SPECS = {   # sym: (cik, revenue 2020 $M, growth, op margins 2020..2025, diluted shares M, extra)
    'EX-VR1': (9990001, 400.0, 0.12, [0.14, 0.15, 0.16, 0.16, 0.17, 0.18], 50.0, {'split': ('2024-06-17', 2.0)}),
    'EX-VR2': (9990002, 900.0, 0.06, [-0.02, 0.05, 0.08, 0.09, 0.10, 0.11], 120.0, {'switch': True, 'restate': True,
                                                                                    'converts': True}),
    'EX-VR3': (9990003, 250.0, 0.09, [0.20, 0.21, 0.21, 0.22, 0.22, 0.23], 30.0, {'lagged': True, 'ext_capex': True}),
    'EX-VR4': (9990004, 150.0, 0.03, [0.04, 0.02, 0.00, -0.03, -0.05, -0.08], 40.0, {}),
    'EX-VR5': (9990005, 600.0, 0.05, [0.12, 0.12, 0.13, 0.13, 0.14, 0.14], 80.0, {'stale': True}),
    'EX-VR7': (9990007, 320.0, 0.07, [0.10, 0.11, 0.11, 0.12, 0.12, 0.13], 25.0, {'no_pretax': True, 'fcf_flip': True}),
    'EX-VR8': (9990008, 1200.0, 0.04, [0.18, 0.18, 0.19, 0.19, 0.20, 0.20], 200.0, {'buyback': True}),
    'EX-VR9': (9990009, 100.0, 0.30, [0.08, 0.10, 0.12, 0.15, 0.17, 0.19], 60.0, {}),
}
PRICE = {'EX-VR1': (18.0, 0.15), 'EX-VR2': (11.0, 0.05), 'EX-VR3': (40.0, 0.08), 'EX-VR4': (6.0, -0.10), 'EX-VR5': (30.0, 0.02),
         'EX-VR6': (12.0, 0.04), 'EX-VR7': (35.0, 0.06), 'EX-VR8': (25.0, 0.07), 'EX-VR9': (14.0, 0.35)}


def company(sym):
    cik, rev0, g, margins, sh0, x = SPECS[sym]
    years = list(range(2019, 2025)) if x.get('stale') else list(range(2020, 2026))
    if x.get('stale'):
        margins = [0.11] + margins[:5]
    us, dei, subs = {}, [], []

    def add(tag, f, unit='USD'):
        us.setdefault(tag, {'units': {}})['units'].setdefault(unit, []).append(f)

    split_d, split_k = x.get('split', (None, 1.0))
    for i, y in enumerate(years):
        a, filed = accn(cik, (y + 1) % 100, 3), f'{y + 1}-02-20'
        subs.append(('10-K', a, filed, f'{y}-12-31'))
        s, e = f'{y}-01-01', f'{y}-12-31'
        rev = round(rev0 * 1e6 * (1 + g) ** i, -3)
        if x.get('restate') and y == 2023:
            add(R, fact(s, e, rev, a, filed))                         # as first filed ...
            rev = round(rev * 1.03, -3)                               # ... restated in the next 10-K
            add(R, fact(s, e, rev, accn(cik, 25, 3), '2025-02-20'))
        elif x.get('switch') and y < 2022:
            add('Revenues', fact(s, e, rev, a, filed))
        else:
            add(R, fact(s, e, rev, a, filed))
            if i:                                                     # the prior year repeated as a comparative
                add(R if not (x.get('switch') and y - 1 < 2022) else 'Revenues',
                    fact(f'{y - 1}-01-01', f'{y - 1}-12-31', prev_rev, a, filed))
        prev_rev = rev
        oi = round(rev * margins[i], -3)
        add('OperatingIncomeLoss', fact(s, e, oi, a, filed))
        pretax = oi - round(rev * 0.01, -3)
        tax = round(pretax * 0.22, -3) if pretax > 0 else 0.0
        ni = pretax - tax
        shares = sh0 * 1e6 * ((0.97 ** i) if x.get('buyback') else (1.01 ** i))
        old = split_d and filed < split_d                              # filed before the split: the old share basis
        sh_filed = round(shares / split_k if old else shares)
        add('NetIncomeLoss', fact(s, e, ni, a, filed))
        add('EarningsPerShareDiluted', fact(s, e, round(ni / sh_filed, 2), a, filed), 'USD/shares')
        add('WeightedAverageNumberOfDilutedSharesOutstanding', fact(s, e, sh_filed, a, filed), 'shares')
        if not x.get('no_pretax'):
            add(P, fact(s, e, pretax, a, filed))
        add('IncomeTaxExpenseBenefit', fact(s, e, tax, a, filed))
        ocf = round(ni * 1.25 + rev * 0.02, -3)
        add('NetCashProvidedByUsedInOperatingActivities', fact(s, e, ocf, a, filed))
        capex = round(rev * 0.04, -3)
        if x.get('fcf_flip') and y == years[-1]:
            capex = round(ocf * 1.4, -3)                              # a heavy capex year: FY FCF negative
        if not x.get('ext_capex'):
            add('PaymentsToAcquirePropertyPlantAndEquipment', fact(s, e, capex, a, filed))
        add('InterestExpense', fact(s, e, round(rev * 0.004, -3), a, filed))
        inst = lambda tag, v: add(tag, {'end': e, 'val': v, 'accn': a, 'fy': y + 1, 'fp': 'FY', 'form': '10-K', 'filed': filed})
        inst('StockholdersEquity', round(rev * 0.9, -3))
        inst('CashAndCashEquivalentsAtCarryingValue', round(rev * 0.15, -3))
        inst('LongTermDebt', round(rev * 0.25, -3))
        inst('FinanceLeaseLiability', round(rev * 0.01, -3))
        inst('Liabilities', round(rev * 0.7, -3))
        dei.append({'end': f'{y + 1}-02-10', 'val': sh_filed, 'accn': a, 'fy': y + 1, 'fp': 'FY', 'form': '10-K', 'filed': filed})
    q = None
    if not x.get('stale'):
        # the Q3 10-Q of 2026: YTD to 2026-09-30 and the prior-year YTD, the 3-month share count, instants, the cover
        q = accn(cik, 26, 9)
        qf = '2026-10-30'
        subs.append(('10-Q', q, qf, '2026-09-30'))
        rev25 = prev_rev
        qfacts = []
        ytd, pytd = round(rev25 * (1 + g) * 0.75, -3), round(rev25 * 0.74, -3)
        m_ = margins[-1] + (0.01 if margins[-1] > 0 else -0.01)
        rows = [(R, ytd, pytd, 'USD'), ('OperatingIncomeLoss', round(ytd * m_, -3), round(pytd * margins[-1], -3), 'USD')]
        pt, ppt = round(ytd * m_, -3) - round(ytd * 0.01, -3), round(pytd * margins[-1], -3) - round(pytd * 0.01, -3)
        tx_, ptx = (round(pt * 0.22, -3) if pt > 0 else 0.0), (round(ppt * 0.22, -3) if ppt > 0 else 0.0)
        shq = sh0 * 1e6 * ((0.97 ** 6) if x.get('buyback') else (1.01 ** 6))
        rows += [('NetIncomeLoss', pt - tx_, ppt - ptx, 'USD'),
                 ('EarningsPerShareDiluted', round((pt - tx_) / shq, 2), round((ppt - ptx) / shq, 2), 'USD/shares'),
                 ('IncomeTaxExpenseBenefit', tx_, ptx, 'USD'),
                 ('NetCashProvidedByUsedInOperatingActivities', round((pt - tx_) * 1.2 + ytd * 0.02, -3),
                  round((ppt - ptx) * 1.2 + pytd * 0.02, -3), 'USD'),
                 ('InterestExpense', round(ytd * 0.004, -3), round(pytd * 0.004, -3), 'USD')]
        if not x.get('no_pretax'):
            rows.append((P, pt, ppt, 'USD'))
        if not x.get('ext_capex'):
            cq = round(ytd * 0.04, -3)
            pcq = round(capex * 0.9, -3) if x.get('fcf_flip') else round(pytd * 0.04, -3)   # the heavy spend fell in 2025's first 9 months
            rows.append(('PaymentsToAcquirePropertyPlantAndEquipment', cq, pcq, 'USD'))
        for tag, v, pv, unit in rows:
            qfacts.append((tag, fact('2026-01-01', '2026-09-30', v, q, qf, '10-Q', 'Q3'), unit))
            qfacts.append((tag, fact('2025-01-01', '2025-09-30', pv, q, qf, '10-Q', 'Q3'), unit))
        qfacts.append(('WeightedAverageNumberOfDilutedSharesOutstanding',
                       fact('2026-07-01', '2026-09-30', round(shq), q, qf, '10-Q', 'Q3'), 'shares'))
        for tag, v in (('StockholdersEquity', round(rev25 * 0.95, -3)), ('CashAndCashEquivalentsAtCarryingValue', round(rev25 * 0.12, -3)),
                       ('LongTermDebt', round(rev25 * 0.24, -3)), ('Liabilities', round(rev25 * 0.7, -3))):
            qfacts.append((tag, {'end': '2026-09-30', 'val': v, 'accn': q, 'fy': 2026, 'fp': 'Q3', 'form': '10-Q', 'filed': qf},
                           'USD'))
        if x.get('converts'):
            qfacts.append(('ConvertibleNotesPayable', {'end': '2026-09-30', 'val': round(rev25 * 0.6, -3), 'accn': q, 'fy': 2026,
                                                       'fp': 'Q3', 'form': '10-Q', 'filed': qf}, 'USD'))
        cover = {'end': '2026-10-20', 'val': round(shq), 'accn': q, 'fy': 2026, 'fp': 'Q3', 'form': '10-Q', 'filed': qf}
        if not x.get('lagged'):
            for tag, f, unit in qfacts:
                add(tag, f, unit)
            dei.append(cover)
    cf = {'cik': cik, 'entityName': f'{sym} Example Holdings (invented)',
          'facts': {'dei': {'EntityCommonStockSharesOutstanding': {'units': {'shares': dei}}}, 'us-gaap': us}}
    sub = {'cik': str(cik), 'name': cf['entityName'], 'filings': {'recent': {
        'form': [s[0] for s in reversed(subs)], 'accessionNumber': [s[1] for s in reversed(subs)],
        'filingDate': [s[2] for s in reversed(subs)], 'reportDate': [s[3] for s in reversed(subs)],
        'primaryDocument': [f'{sym.lower()}-{s[3]}.htm' for s in reversed(subs)]}}}
    files = {f'sec_companyfacts/CIK{cik:010d}.json': cf, f'sec_submissions/CIK{cik:010d}.json': sub}
    if x.get('lagged'):
        ext = [(f'2026-01-01', '2026-09-30', round(ytd * 0.05, -3)), ('2025-01-01', '2025-09-30', round(pytd * 0.05, -3))]
        files[f'sec_filing_index/{q}.json'] = index(f'{sym.lower()}-20260930_htm.xml')
        files[f'sec_instance/{q}.xml'] = instance(cik, '10-Q', 'Q3', 2026, qfacts + [('dei:cover', cover, 'shares')], ext)
    if x.get('ext_capex'):
        k = accn(cik, 26, 3)
        kext = [('2025-01-01', '2025-12-31', round(prev_rev * 0.05, -3)), ('2024-01-01', '2024-12-31', round(prev_rev / (1 + g) * 0.05, -3))]
        files[f'sec_filing_index/{k}.json'] = index(f'{sym.lower()}-20251231_htm.xml')
        files[f'sec_instance/{k}.xml'] = instance(cik, '10-K', 'FY', 2025, [], kext)
    return files


def index(name):
    return {'directory': {'name': '/Archives/edgar/data/x', 'item': [
        {'name': name}, {'name': name.replace('_htm.xml', '_cal.xml')}, {'name': 'FilingSummary.xml'}]}}


def instance(cik, form, fp, fy, facts, ext):
    """An XBRL instance: the facts given (non-dimensional contexts), the filer's own capex element, the cover count."""
    ctx, body = {}, []

    def cid(start, end):
        k = (start, end)
        if k not in ctx:
            ctx[k] = f'c{len(ctx)}'
        return ctx[k]
    for tag, f, unit in facts:
        u = {'USD': 'usd', 'USD/shares': 'usdps', 'shares': 'sh'}[unit]
        el = 'dei:EntityCommonStockSharesOutstanding' if tag == 'dei:cover' else f'us-gaap:{tag}'
        body.append(f'<{el} contextRef="{cid(f.get("start"), f["end"])}" unitRef="{u}" decimals="-3">{fmt(f["val"])}</{el}>')
    for start, end, v in ext:
        body.append(f'<exv:PaymentsToAcquirePropertyAndEquipmentNet contextRef="{cid(start, end)}" unitRef="usd" '
                    f'decimals="-3">{fmt(v)}</exv:PaymentsToAcquirePropertyAndEquipmentNet>')
    ents = f'<xbrli:entity><xbrli:identifier scheme="http://www.sec.gov/CIK">{cik:010d}</xbrli:identifier></xbrli:entity>'
    cx = ''.join(f'<xbrli:context id="{i}">{ents}<xbrli:period>' +
                 (f'<xbrli:startDate>{s}</xbrli:startDate><xbrli:endDate>{e}</xbrli:endDate>' if s else f'<xbrli:instant>{e}</xbrli:instant>')
                 + '</xbrli:period></xbrli:context>' for (s, e), i in ctx.items())
    first = next(iter(ctx.values()))
    return ('<?xml version="1.0" encoding="utf-8"?>\n<xbrli:xbrl xmlns:xbrli="http://www.xbrl.org/2003/instance" '
            'xmlns:xbrldi="http://xbrl.org/2006/xbrldi" xmlns:us-gaap="http://fasb.org/us-gaap/2025" '
            'xmlns:dei="http://xbrl.sec.gov/dei/2025" xmlns:iso4217="http://www.xbrl.org/2003/iso4217" '
            'xmlns:exv="http://exv.example/2026">\n' + cx +
            '<xbrli:unit id="usd"><xbrli:measure>iso4217:USD</xbrli:measure></xbrli:unit>'
            '<xbrli:unit id="sh"><xbrli:measure>xbrli:shares</xbrli:measure></xbrli:unit>'
            '<xbrli:unit id="usdps"><xbrli:divide><xbrli:unitNumerator><xbrli:measure>iso4217:USD</xbrli:measure>'
            '</xbrli:unitNumerator><xbrli:unitDenominator><xbrli:measure>xbrli:shares</xbrli:measure></xbrli:unitDenominator>'
            '</xbrli:divide></xbrli:unit>\n'
            f'<dei:DocumentType contextRef="{first}">{form}</dei:DocumentType>'
            f'<dei:DocumentFiscalPeriodFocus contextRef="{first}">{fp}</dei:DocumentFiscalPeriodFocus>'
            f'<dei:DocumentFiscalYearFocus contextRef="{first}">{fy}</dei:DocumentFiscalYearFocus>\n' + '\n'.join(body) +
            '\n</xbrli:xbrl>\n')


def fmt(v):
    return str(int(v)) if float(v).is_integer() else repr(v)


def trading_days():
    """Three weekdays a month, 2020-06 to the as-of date: the first, the one nearest the 15th, and the last."""
    out = []
    y, m = 2020, 6
    end = dt.date.fromisoformat(AS_OF)
    while (y, m) <= (end.year, end.month):
        wk = [dt.date(y, m, d) for d in range(1, calendar.monthrange(y, m)[1] + 1) if dt.date(y, m, d).weekday() < 5
              and dt.date(y, m, d) <= end]
        mid = min(wk, key=lambda d: abs(d.day - 15))
        out += sorted({wk[0], mid, wk[-1]})
        y, m = (y + 1, 1) if m == 12 else (y, m + 1)
    return out


def prices(sym):
    base, g = PRICE[sym]
    split = SPECS.get(sym, (0, 0, 0, 0, 0, {}))[5].get('split')
    rows = ['date,close']
    t0 = dt.date(2020, 6, 1)
    for i, d in enumerate(trading_days()):
        yrs = (d - t0).days / 365.25
        p = base * (1 + g) ** yrs * (1 + 0.04 * math.sin(i / 5.0))
        if split and d.isoformat() < split[0]:
            p *= split[1]                                              # printed before the split, on the old basis
        rows.append(f'{d},{p:.2f}')
    spl = ['date,ratio'] + ([f'{split[0]},{split[1]:g}'] if split else [])
    return '\n'.join(rows) + '\n', '\n'.join(spl) + '\n'


def universe():
    names = []
    for i in range(1, 10):
        s = f'EX-VR{i}'
        names.append({'symbol': s, 'cik': SPECS[s][0] if s in SPECS else None,
                      'criteria': {'ex-set': f'data/criteria/ex-set/{s}.json'},
                      'source': 'invented fixture universe'})
    return {'universe': 'universe/1', 'declared_by': 'this module\'s fixtures (invented names)', 'names': names}


def all_files():
    files = {}
    for sym in SPECS:
        for k, v in company(sym).items():
            files[os.path.join('cache', k)] = v if isinstance(v, str) else json.dumps(v, indent=1, sort_keys=True) + '\n'
    for sym in PRICE:
        d, s = prices(sym)
        files[os.path.join('prices', f'{sym}.daily.csv')] = d
        files[os.path.join('prices', f'{sym}.splits.csv')] = s
    files['universe.json'] = json.dumps(universe(), indent=1) + '\n'
    return files


def main(argv):
    files = all_files()
    if argv[:1] == ['--check']:
        bad = [p for p, body in files.items() if not os.path.isfile(os.path.join(HERE, p))
               or open(os.path.join(HERE, p), encoding='utf-8').read() != body]
        print('fixtures current' if not bad else f'fixtures differ from the generator: {bad[:5]}')
        return 1 if bad else 0
    for p, body in files.items():
        os.makedirs(os.path.dirname(os.path.join(HERE, p)) or HERE, exist_ok=True)
        open(os.path.join(HERE, p), 'w', encoding='utf-8').write(body)
    print(f'wrote {len(files)} files under {HERE}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
