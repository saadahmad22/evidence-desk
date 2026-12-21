#!/usr/bin/env python3
"""The self-test and the mutants of criteria.valuation-rank (run them through valuation_rank.py --selftest / --mutants).

The self-test: (A) the method's rules on small invented fact sets, one case per rule; (B) the recorded offline cache in
fixtures/ (nine invented EX-VR filers, gzipped into a scratch cache exactly as input.sec-companyfacts stores responses,
and their daily closes run through input.prices-monthly `series`), run end to end with the real CLI, offline, and its
outputs checked; (C) the trace check's two mutants (invented-number, wrong-row) on a real record; (D) the refusals (a
holding field in the universe, an --out that holds files, a fetch without SEC_USER_AGENT); (E) the boundary: no network
module imported here, no path of a private system, the fixtures current with their generator.
The mutants: each rule broken in a copy of valuation_rank.py; the self-test must fail on every one.
"""
import copy, datetime as dt, gzip, json, os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MODDIR = os.path.dirname(HERE)
FIX = os.path.join(MODDIR, 'fixtures')
PUBLIC = os.path.normpath(os.path.join(MODDIR, '..', '..', '..'))
PM = os.path.join(PUBLIC, 'modules', 'input', 'prices-monthly', 'src', 'prices_monthly.py')
AS_OF = '2026-11-20'


def build(td):
    """(cache dir, prices dir) in td from the recorded fixtures."""
    cache, prices = os.path.join(td, 'cache'), os.path.join(td, 'prices')
    for base, _, files in os.walk(os.path.join(FIX, 'cache')):
        for f in files:
            src = os.path.join(base, f)
            dst = os.path.join(cache, os.path.relpath(src, os.path.join(FIX, 'cache'))) + '.gz'
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            with open(src, 'rb') as a, gzip.open(dst, 'wb') as b:
                b.write(a.read())
    os.makedirs(prices, exist_ok=True)
    for f in sorted(os.listdir(os.path.join(FIX, 'prices'))):
        if not f.endswith('.daily.csv'):
            continue
        sym = f[:-len('.daily.csv')]
        spl = os.path.join(FIX, 'prices', f'{sym}.splits.csv')
        out = subprocess.run([sys.executable, '-B', PM, 'series', '--daily', os.path.join(FIX, 'prices', f), '--splits', spl],
                             capture_output=True, text=True, check=True).stdout
        open(os.path.join(prices, f'{sym}.series.jsonl'), 'w').write(out)
        shutil.copy(spl, os.path.join(prices, f'{sym}.splits.csv'))
    return cache, prices


def _f(start, end, val, accn, filed, form='10-K', fp='FY'):
    d = {'end': end, 'val': val, 'accn': accn, 'fy': int(filed[:4]), 'fp': fp, 'form': form, 'filed': filed}
    if start:
        d['start'] = start
    return d


def fixture_cf():
    """A small invented fact set: a duplicate and a restated frame, a tag fallback, negative EPS, a Q4 inside a 10-K."""
    R = 'RevenueFromContractWithCustomerExcludingAssessedTax'
    rev = [_f('2022-01-01', '2022-12-31', 121.0, 'A22', '2023-02-20'),
           _f('2022-01-01', '2022-12-31', 121.0, 'A23', '2024-02-20'),
           _f('2023-01-01', '2023-12-31', 130.0, 'A23', '2024-02-20'),
           _f('2023-01-01', '2023-12-31', 133.1, 'A24', '2025-02-20'),
           _f('2024-01-01', '2024-12-31', 146.41, 'A24', '2025-02-20'),
           _f('2024-10-01', '2024-12-31', 40.0, 'A24', '2025-02-20'),
           _f('2025-01-01', '2025-12-31', 161.051, 'A25', '2026-02-20'),
           _f('2025-01-01', '2025-06-30', 70.0, 'Q225', '2025-08-01', '10-Q', 'Q2'),
           _f('2025-01-01', '2025-06-30', 70.0, 'Q226', '2026-08-01', '10-Q', 'Q2'),
           _f('2026-01-01', '2026-06-30', 80.0, 'Q226', '2026-08-01', '10-Q', 'Q2'),
           _f('2026-04-01', '2026-06-30', 41.0, 'Q226', '2026-08-01', '10-Q', 'Q2')]
    revs = [_f('2020-01-01', '2020-12-31', 100.0, 'A20', '2021-02-20'), _f('2021-01-01', '2021-12-31', 110.0, 'A21', '2022-02-20'),
            _f('2025-01-01', '2025-12-31', 170.0, 'A25', '2026-02-20')]
    eps = [_f('2020-01-01', '2020-12-31', -0.50, 'A20', '2021-02-20'), _f('2021-01-01', '2021-12-31', 0.20, 'A21', '2022-02-20'),
           _f('2022-01-01', '2022-12-31', 0.50, 'A22', '2023-02-20'), _f('2023-01-01', '2023-12-31', 0.80, 'A24', '2025-02-20'),
           _f('2024-01-01', '2024-12-31', 1.00, 'A24', '2025-02-20'), _f('2025-01-01', '2025-12-31', 1.20, 'A25', '2026-02-20'),
           _f('2025-01-01', '2025-06-30', 0.55, 'Q226', '2026-08-01', '10-Q', 'Q2'),
           _f('2026-01-01', '2026-06-30', 0.65, 'Q226', '2026-08-01', '10-Q', 'Q2')]
    oi = [_f(f'{y}-01-01', f'{y}-12-31', v, f'A{y}', f'{y + 1}-02-20') for y, v in
          ((2020, 10.0), (2021, 12.0), (2022, 14.0), (2023, 16.0), (2024, 18.0), (2025, 20.0))]
    inst = lambda end, val, accn, filed: {'end': end, 'val': val, 'accn': accn, 'form': '10-K', 'fp': 'FY', 'filed': filed}
    return {'facts': {'us-gaap': {
        R: {'units': {'USD': rev}}, 'Revenues': {'units': {'USD': revs}},
        'EarningsPerShareDiluted': {'units': {'USD/shares': eps}}, 'OperatingIncomeLoss': {'units': {'USD': oi}},
        'LongTermDebt': {'units': {'USD': [inst('2025-12-31', 50.0, 'A25', '2026-02-20')]}},
        'FinanceLeaseLiability': {'units': {'USD': [inst('2025-12-31', 5.0, 'A25', '2026-02-20')]}},
        'ConvertibleNotesPayable': {'units': {'USD': [inst('2024-12-31', 300.0, 'A24', '2025-02-20')]}},
        'ConvertibleLongTermNotesPayable': {'units': {'USD': [inst('2024-12-31', 280.0, 'A24', '2025-02-20')]}},
        'LongTermDebtNoncurrent': {'units': {'USD': [inst('2023-12-31', 90.0, 'A24', '2025-02-20')]}},
        'DebtCurrent': {'units': {'USD': [inst('2023-12-31', 15.0, 'A24', '2025-02-20')]}},
        'LongTermDebtCurrent': {'units': {'USD': [inst('2023-12-31', 10.0, 'A24', '2025-02-20')]}},
    }, 'ifrs-full': {}}}


def selftest(vr):
    cases = []
    TODAY = dt.date(2026, 10, 22)

    def expect(label, got, want, tol=None):
        ok = (abs(got - want) <= tol) if tol is not None and vr.finite(got) and vr.finite(want) else got == want
        cases.append(ok)
        print(f"  {'ok ' if ok else 'BAD'} {label}" + ('' if ok else f'   got {got!r}  want {want!r}'))

    # ------------------------------------------------------------------------------------------- (A) the rules
    cf = fixture_cf()
    R = 'RevenueFromContractWithCustomerExcludingAssessedTax'
    s, st, _, per = vr.concept_annual(cf, vr.DUR_TAGS['revenue'])
    expect('duplicate frame: 2022 in two 10-Ks with one value -> one fact, the later filing',
           (s['2022-12-31']['val'], s['2022-12-31']['accn']), (121.0, 'A23'))
    expect('restated frame: 2023 filed 130.0 then 133.1 -> the latest-filed 133.1', s['2023-12-31']['val'], 133.1)
    expect('dedupe stats count the duplicates and name the restated period',
           (st[R]['duplicates_dropped'], st[R]['restated_periods']), (2, ['2023-12-31']))
    expect('a Q4 (3-month) fact inside a 10-K is not a fiscal year', s['2024-12-31']['val'], 146.41)
    expect('tag fallback: 2020 and 2021 from Revenues, recorded as such',
           (s['2020-12-31']['tag'], s['2021-12-31']['tag'], s['2025-12-31']['tag']), ('Revenues', 'Revenues', R))
    expect('fiscal-year ends: 6, latest first', vr.fiscal_year_ends([s]),
           ['2025-12-31', '2024-12-31', '2023-12-31', '2022-12-31', '2021-12-31', '2020-12-31'])
    v, b = vr.ttm(cf, vr.DUR_TAGS['revenue'], 'USD', s['2025-12-31'], per)
    expect('TTM = FY 161.051 + YTD 80 - prior YTD 70 = 171.051 (the 3-month 41 ignored)', v, 171.051, 1e-9)
    expect('CAGR: 100 -> 161.051 over 5 years is 10%', vr.cagr(100.0, 161.051, 5)[0], 0.10, 1e-12)
    expect('CAGR: a <= 0 start is null with START_NONPOSITIVE', vr.cagr(-0.5, 1.2, 5), (None, 'START_NONPOSITIVE'))
    expect('CAGR: a <= 0 end is null with END_NONPOSITIVE', vr.cagr(1.0, -0.2, 3), (None, 'END_NONPOSITIVE'))
    fund = vr.fundamentals(cf, [], TODAY)
    expect('fundamentals: 5y revenue CAGR from the fallback-tag base year', fund['derived']['rev_cagr_5y'], 0.10, 1e-12)
    expect('fundamentals: 5y EPS CAGR null (2020 EPS -0.50), with the reason',
           (fund['derived']['eps_cagr_5y'], fund['null_reasons'].get('eps_cagr_5y')), (None, 'START_NONPOSITIVE'))
    expect('fundamentals: TTM EPS = 1.20 + 0.65 - 0.55 = 1.30', fund['ttm']['eps_diluted'], 1.30, 1e-9)
    expect('fundamentals: the larger Revenues value for 2025 is flagged',
           any(f.startswith('REV_TAG_SMALLER_THAN_Revenues') for f in fund['flags']), True)
    expect('fundamentals: a year that falls back to another tag is flagged REVENUE_TAG_SWITCH',
           any(f.startswith('REVENUE_TAG_SWITCH(2020-12-31') for f in fund['flags']), True)
    expect('op margin 2025 = 20 / 161.051', fund['years'][0]['op_margin'], 20 / 161.051, 1e-12)
    src = 'p.series.jsonl:'
    ch = {'rows': [(dt.date(2021, 12, 31), 10.0, src + '2'), (dt.date(2022, 12, 30), 12.0, src + '3'),
                   (dt.date(2023, 12, 29), 16.0, src + '4'), (dt.date(2024, 12, 31), 20.0, src + '5'),
                   (dt.date(2025, 12, 31), 24.0, src + '6'), (dt.date(2026, 10, 21), 26.0, src + '7')], 'splits': [], 'flags': []}
    ch['dates'] = [x[0] for x in ch['rows']]
    m = vr.market(fund, ch)
    expect('P/E at FY ends = the month-end close on/before the year-end / EPS (2021: 10 / 0.20 = 50)',
           [round(h['pe'], 6) for h in m['pe_history']], [20.0, 20.0, 20.0, 24.0, 50.0])
    expect('trailing P/E = 26 / 1.30 = 20', m['pe'], 20.0, 1e-9)
    expect("today's P/E percentile in its own range: 20 among [20, 20, 20, 24, 50] = 30", m['pe_pctile_own'], 30.0, 1e-9)
    ch2 = {'rows': [(dt.date(2025, 8, 29), 21.0, src + '1'), (dt.date(2025, 9, 30), 22.0, src + '2')], 'splits': [], 'flags': []}
    ch2['dates'] = [x[0] for x in ch2['rows']]
    r_, how = vr.fye_close(ch2, '2025-09-27')
    expect('a year-end inside a month (52/53 weeks): the month-end close 3 days after it, said so',
           (r_[1], how), (22.0, '3d after the year-end (the month-end close)'))
    expect('a year-end with no month-end close within 10 days before or 7 after: none',
           vr.fye_close(ch2, '2025-11-15'), (None, None))
    # splits: counts and per-share figures filed before a split are put on today's basis
    sp = [(dt.date(2024, 6, 3), 2.0)]
    cs = json.loads(json.dumps(cf))
    cs['facts']['dei'] = {'EntityCommonStockSharesOutstanding': {'units': {'shares': [
        {'end': '2024-02-01', 'val': 100.0, 'accn': 'A23', 'form': '10-K', 'filed': '2024-02-20'}]}}}
    fs_ = vr.fundamentals(cs, sp, TODAY)
    expect('split: EPS 0.50 filed before a 2:1 split is 0.25 on today\'s basis (P/E 12 / 0.25 = 48)',
           round(vr.market(fs_, ch)['pe_history'][3]['pe'], 6), 48.0)
    expect('split: a cover count dated before the split is doubled (100 -> 200)', fs_['cover_shares']['val'], 200.0)
    fneg = json.loads(json.dumps(cf))
    fneg['facts']['us-gaap']['EarningsPerShareDiluted']['units']['USD/shares'][-1]['val'] = -2.0
    fneg['facts']['us-gaap']['EarningsPerShareDiluted']['units']['USD/shares'][1]['val'] = -0.10
    mn = vr.market(vr.fundamentals(fneg, [], TODAY), ch)
    expect('negative EPS: the P/E at a year-end with EPS <= 0 is null with EPS_NONPOSITIVE',
           [(h['fy_end'], h['reason']) for h in mn['pe_history'] if h['pe'] is None], [('2021-12-31', 'EPS_NONPOSITIVE')])
    expect('negative TTM EPS: trailing P/E and its own-range percentile are null, with reasons',
           (mn['pe'], mn['pe_pctile_own'], mn['null_reasons']['pe']), (None, None, 'EPS_NONPOSITIVE'))
    fmc = json.loads(json.dumps(cf))
    del fmc['facts']['us-gaap']['EarningsPerShareDiluted']
    fmc['facts']['us-gaap']['NetIncomeLoss'] = {'units': {'USD': [_f('2025-01-01', '2025-12-31', 30.0, 'A25', '2026-02-20')]}}
    fmc['facts']['us-gaap']['WeightedAverageNumberOfDilutedSharesOutstanding'] = {'units': {'shares': [
        _f('2025-01-01', '2025-12-31', 12.0, 'A25', '2026-02-20')]}}
    fm = vr.fundamentals(fmc, [], TODAY)
    expect('no EPS tag (a multi-class filer): EPS = net income 30 / diluted shares 12 = 2.5, flagged',
           (fm['years'][0]['eps_diluted'], 'EPS_DERIVED_NI_OVER_DILUTED_SHARES' in fm['flags']), (2.5, True))
    expect('no capex tag: FCF null with CAPEX_UNTAGGED', (fund['ttm']['fcf'], fund['null_reasons']['ttm_fcf']),
           (None, 'CAPEX_UNTAGGED'))
    fk = {'fy_ends': ['2025-12-31'], 'years': [], 'ttm': {'diluted_shares': 100.0},
          'balance_latest': {'date': '2026-06-30', 'debt': 0.0, 'cash': 0.0}}
    stale = vr.market(dict(fk, cover_shares={'val': 60.0, 'end': '2012-05-01'}), ch)
    jump = vr.market(dict(fk, cover_shares={'val': 170.0, 'end': '2026-07-30'}), ch)
    expect('share count: a stale cover count is not used; the latest diluted is, flagged',
           (stale['shares'], [f for f in stale['flags'] if f.startswith('COVER')]), (100.0, ['COVER_SHARES_STALE(2012-05-01)']))
    expect('share count: a current cover count is used even when it differs from diluted, flagged',
           (jump['shares'], jump['flags'][0].startswith('SHARE_COUNT_MISMATCH')), (170.0, True))
    expect('debt: LongTermDebt 50 + finance lease 5', vr.debt_at(cf, '2025-12-31')[0], 55.0)
    expect('debt: noncurrent 90 + DebtCurrent 15 (not + LongTermDebtCurrent as well)', vr.debt_at(cf, '2023-12-31')[0], 105.0)
    expect('debt: convertibles only -> the larger of the alternative tags, 300', vr.debt_at(cf, '2024-12-31')[0], 300.0)
    expect('debt: nothing tagged at a date -> 0 and flagged',
           (vr.debt_at(cf, '2022-12-31')[0], vr.debt_at(cf, '2022-12-31')[2]), (0.0, ['DEBT_NONE_TAGGED_AT_DATE']))
    I = lambda tag, end, val, form='10-Q': {tag: {'units': {'USD': [
        {'end': end, 'val': val, 'accn': 'Q', 'form': form, 'fp': 'Q2', 'filed': '2026-08-01'}]}}}

    def bs(*parts):
        f = {}
        for p in parts:
            for k, v in p.items():
                f.setdefault(k, {'units': {'USD': []}})['units']['USD'] += v['units']['USD']
        return {'facts': {'us-gaap': f}}
    d0 = '2026-06-30'
    v_, det, fl_ = vr.debt_at(bs(I('LongTermDebtCurrent', d0, 4.0e6), I('LongTermDebtAndCapitalLeaseObligations', d0, 300.0e6),
                                 I('LongTermDebtAndCapitalLeaseObligationsCurrent', d0, 4.5e6),
                                 I('LongTermDebtAndCapitalLeaseObligationsIncludingCurrentMaturities', d0, 306.0e6),
                                 I('FinanceLeaseLiability', d0, 2.0e6)), d0)
    expect('debt, shape A: a current portion alone does not pre-empt the lease-inclusive tags (the larger of 300 + 4.5 '
           'and 306; leases inside the tag, not added again)',
           (v_, det['finance_leases'], fl_, det['primary_rule'].startswith('LongTermDebtAndCapitalLease')), (306.0e6, None, [], True))
    expect('debt, shape B: commercial paper inside short-term borrowings counts once (6 + DebtCurrent 300 = 306)',
           vr.debt_at(bs(I('LongTermDebtNoncurrent', d0, 6e6), I('LongTermDebtCurrent', d0, 2e6), I('DebtCurrent', d0, 300e6),
                         I('ShortTermBorrowings', d0, 300e6), I('CommercialPaper', d0, 297e6),
                         I('LongTermDebtAndCapitalLeaseObligations', d0, 6e6)), d0)[0], 306e6)
    expect('debt, shape C: LongTermDebtAndCapitalLeaseObligations used as the total (LongTermDebt + leases) gets no '
           'current portion added: 805, not 825',
           vr.debt_at(bs(I('LongTermDebt', d0, 800e6), I('LongTermDebtNoncurrent', d0, 780e6), I('LongTermDebtCurrent', d0, 20e6),
                         I('LongTermDebtAndCapitalLeaseObligations', d0, 805e6), I('FinanceLeaseLiability', d0, 5e6)), d0)[0],
           805e6, 1e3)
    expect('debt, shape D: the current portion equal to short-term borrowings (one line tagged twice) counts once: 4 + 11',
           vr.debt_at(bs(I('LongTermDebtNoncurrent', d0, 4e6), I('LongTermDebtCurrent', d0, 11e6),
                         I('ShortTermBorrowings', d0, 11e6)), d0)[0], 15.0e6, 1e3)
    v_, det, fl_ = vr.debt_at(bs(I('LongTermDebtCurrent', d0, 20.0e6), I('OtherLongTermDebtNoncurrent', d0, 40.0e6),
                                 I('ConvertibleDebtNoncurrent', d0, 450.0e6), I('FinanceLeaseLiability', d0, 350.0e6)), d0)
    expect('debt, shape E: term loan 40 + current 20 + converts 450 + finance lease 350 = 860, flagged DEBT_TAGS_DISAGREE',
           (round(v_ / 1e6), any(f.startswith('DEBT_TAGS_DISAGREE') for f in fl_)), (860, True))
    v_, det, fl_ = vr.debt_at(bs(I('LongTermDebt', '2024-12-31', 8e6, '10-K'), I('LongTermDebtNoncurrent', '2024-12-31', 7.5e6, '10-K'),
                                 I('LongTermDebtCurrent', '2024-12-31', 7.5e6, '10-K')), '2024-12-31')
    expect('debt, shape F: LongTermDebt 8 < noncurrent 7.5 + current 7.5 -> 15, DEBT_RULES_DISAGREE',
           (v_, any(f.startswith('DEBT_RULES_DISAGREE') for f in fl_)), (15e6, True))
    expect('debt, shape G: LongTermDebt 200 already holds the 4 revolver -> 200, not 204',
           vr.debt_at(bs(I('LongTermDebt', d0, 200e6), I('LongTermDebtNoncurrent', d0, 196e6), I('LongTermDebtCurrent', d0, 0),
                         I('ShortTermBorrowings', d0, 4e6)), d0)[0], 200e6)
    v_, det, fl_ = vr.debt_at(bs(I('FinanceLeaseLiability', '2025-12-31', 1000e6, '10-K'),
                                 I('LongTermDebtNoncurrent', '2026-09-30', 9000e6), I('LongTermDebtCurrent', '2026-09-30', 500e6)),
                              '2026-09-30')
    expect('debt, shape H: a 10-Q date with no finance-lease tag carries the year-end 1,000 forward, flagged',
           (v_, fl_), (10500e6, ['FIN_LEASE_CARRIED_FROM_2025-12-31']))
    cash = bs(I('Cash', d0, 400e6), I('CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents', d0, 420e6))
    expect('cash: plain Cash before the restricted-inclusive total', vr.first_instant(cash, vr.CASH_TAGS, d0)['val'], 400e6)
    ens_fy = _f('2025-04-01', '2026-03-31', 3000.0, 'K26', '2026-05-20')
    ens_q = [_f('2026-04-01', '2026-07-05', 800.0, 'Q27', '2026-08-12', '10-Q', 'Q1'),
             _f('2025-04-01', '2025-06-29', 760.0, 'Q27', '2026-08-12', '10-Q', 'Q1')]
    expect('TTM span: FY 365 + YTD 96 - prior YTD 90 = 371 days, recorded', vr.ttm_from(ens_q, ens_fy, 'R')[1]['span_days'], 371)
    tx = json.loads(json.dumps(cf))
    P = 'IncomeLossFromContinuingOperationsBeforeIncomeTaxesExtraordinaryItemsNoncontrollingInterest'
    tx['facts']['us-gaap'][P] = {'units': {'USD': [_f(f'{y}-01-01', f'{y}-12-31', v, f'A{y}', f'{y + 1}-02-20') for y, v in
                                                   ((2021, 4.0), (2022, 8.0), (2023, 10.0), (2024, 12.0), (2025, 15.0))]}}
    tx['facts']['us-gaap']['NetIncomeLoss'] = {'units': {'USD': [_f('2025-01-01', '2025-12-31', 20.0, 'A25', '2026-02-20')]}}
    tx['facts']['us-gaap']['WeightedAverageNumberOfDilutedSharesOutstanding'] = {'units': {'shares': [
        _f(f'{y}-01-01', f'{y}-12-31', 10.0, f'A{y}', f'{y + 1}-02-20') for y in range(2021, 2026)]}}
    tx['facts']['us-gaap']['IncomeTaxExpenseBenefit'] = {'units': {'USD': [_f('2025-01-01', '2025-12-31', -5.0, 'A25', '2026-02-20')]}}
    fx = vr.fundamentals(tx, [], TODAY)
    expect('tax: a benefit (-5), net income 20 vs pretax 15 -> TAX_BENEFIT_IN_TTM_EPS; EPS at 21% = 15 x 0.79 / 10',
           (any(f.startswith('TAX_BENEFIT_IN_TTM_EPS') for f in fx['flags']), round(fx['ttm']['eps_norm'], 6)), (True, 1.185))
    tdo = json.loads(json.dumps(tx))
    tdo['facts']['us-gaap']['IncomeTaxExpenseBenefit']['units']['USD'][0]['val'] = 3.0
    expect('tax: tax paid but net income 20 > 1.15 x pretax 15 -> NET_INCOME_ABOVE_PRETAX_TTM',
           [f.split('(')[0] for f in vr.fundamentals(tdo, [], TODAY)['flags'] if 'PRETAX' in f or 'TAX_BENEFIT' in f],
           ['NET_INCOME_ABOVE_PRETAX_TTM'])
    mx = vr.market(fx, ch)
    want = vr.own_percentile(26.0 / 1.185, [h['pe_norm'] for h in mx['pe_history']])[0]
    expect('tax: v3 is today\'s 21%-tax P/E among the year-end 21%-tax P/Es (the filed P/E kept for display)',
           (round(mx['pe_norm'], 6), mx['pe_basis'], mx['pe_pctile_own'] == want, round(mx['pe'], 6)),
           (round(26.0 / 1.185, 6), 'pretax x 0.79', True, 20.0))
    nc_ = vr.market(dict(fk, cover_shares=None), ch)
    expect('share count: no cover count anywhere -> diluted weighted, flagged COVER_SHARES_UNTAGGED',
           (nc_['shares'], any(f.startswith('COVER_SHARES_UNTAGGED') for f in nc_['flags'])), (100.0, True))
    expect('percentiles: ties averaged, ends 0 and 100', vr.pct_ranks({'a': 1, 'b': 2, 'c': 2, 'd': 3}),
           {'a': 0.0, 'b': 50.0, 'c': 50.0, 'd': 100.0})
    expect('percentiles: lower-is-better inverts; nulls not ranked', (vr.pct_ranks({'a': 1, 'b': 3}, False),
                                                                     vr.pct_ranks({'a': None, 'b': 2.0})),
           ({'a': 100.0, 'b': 0.0}, {'b': 50.0}))
    expect('own percentile: 35 among 10..50 = 60; < 3 points is null',
           (vr.own_percentile(35, [10, 20, 30, 40, 50])[0], vr.own_percentile(35, [10, None, 30])), (60.0, (None, 'PE_HISTORY_2_OF_5')))
    expect('OLS slope of 0.10, 0.12, 0.14 = 0.02 per year', vr.ols_slope([0.10, 0.12, 0.14]), 0.02, 1e-12)
    recs = {}
    for t, q in (('A', [1, 2, 3, None, None, None]), ('B', [2, 3, 4, 5, 6, 7])):
        recs[t] = {'scorable': True, 'fund': {'derived': dict(zip([k for _, k, _ in vr.QUALITY], q))},
                   'mkt': {'fcf_yield': 0.05, 'ev_ebit': 10.0, 'pe_pctile_own': 40.0, 'ev': 1.0}}
    vr.rank(recs)
    expect('insufficient data: 3 of 6 quality components -> no composite, the reason recorded, not dropped',
           (recs['A']['score']['composite'], recs['A']['score']['insufficient_reasons']), (None, ['QUALITY_COMPONENTS_3_OF_6']))
    expect('composite = 0.5 quality + 0.5 valuation', recs['B']['score']['composite'],
           0.5 * recs['B']['score']['quality'] + 0.5 * recs['B']['score']['valuation'], 1e-12)
    rr = {}
    for t, v3, neg in (('X', None, False), ('Y', 40.0, False), ('Z', 80.0, False), ('W', None, True)):
        rr[t] = {'scorable': True, 'fund': {'derived': dict(zip([k for _, k, _ in vr.QUALITY], [1, 2, 3, 4, 5, 6]))},
                 'mkt': {'fcf_yield': 0.05, 'ev_ebit': 10.0, 'pe_pctile_own': v3, 'ev': 1.0, 'eps_nonpositive_v3': neg,
                         'fcf_yield_fy': {'X': 0.01, 'Y': 0.09, 'Z': 0.05, 'W': 0.02}[t]}}
    vr.rank(rr)
    cx_ = rr['X']['score']['components']['v3_pe_own_pctile']
    expect('rank: a missing v3 scores the neutral 50, marked imputed; valuation (50 + 50 + 50) / 3',
           (cx_['pctile'], cx_['imputed'], rr['X']['score']['valuation']), (50.0, True, 50.0))
    expect('rank: EPS <= 0 scores v3 0 (the worst multiple), not imputed',
           (rr['W']['score']['components']['v3_pe_own_pctile']['pctile'], rr['W']['score']['components']['v3_pe_own_pctile']['imputed']),
           (0.0, False))
    alt = vr.rank(rr, vr.VARIANT_FY_FCF, write=False)
    expect('rank: the FY-FCF sensitivity re-ranks without touching the records',
           (alt['Y'][0] < alt['X'][0], rr['Y']['score']['components']['v1_fcf_yield']['value']), (True, 0.05))
    expect('gap codes on the registry: a multiple on EPS <= 0 is NOCOVER, a fetch miss NOTOOL, an untagged value NOTFOUND',
           [vr.gap_code(x) for x in ('EPS_NONPOSITIVE', 'NO_SEC_XBRL(OFFLINE_NOT_CACHED)', 'CAPEX_UNTAGGED')],
           ['N/A·NOCOVER', 'N/A·NOTOOL', 'N/A·NOTFOUND'])

    # ------------------------------------------------------------------------------------------- (B) the recorded cache
    with tempfile.TemporaryDirectory() as td:
        cache, prices = build(td)
        out = os.path.join(td, 'root', 'data', 'criteria.valuation-rank', AS_OF)
        cmd = [sys.executable, '-B', os.path.join(HERE, 'valuation_rank.py'), 'run', '--universe', os.path.join(FIX, 'universe.json'),
               '--prices', prices, '--cache', cache, '--root', os.path.join(td, 'root'), '--offline', '--as-of', AS_OF]
        env = {k: v for k, v in os.environ.items() if k != 'SEC_USER_AGENT'}
        p = subprocess.run(cmd, capture_output=True, text=True, env=env)
        expect('the fixture universe runs offline with no SEC_USER_AGENT, exit 0, into data/criteria.valuation-rank/<as-of>/',
               (p.returncode, sorted(os.listdir(out)) if os.path.isdir(out) else None), (0, sorted(vr.OUTPUTS)))
        if p.returncode != 0:
            print('      ' + p.stderr.strip()[-600:])
            print(f'selftest: {sum(cases)}/{len(cases)}')
            return 1
        val = json.load(open(os.path.join(out, 'valuation.json')))['names']
        rk = json.load(open(os.path.join(out, 'rank.json')))
        md = open(os.path.join(out, 'RANK.md')).read()
        ins = {x['symbol']: x['reasons'] for x in rk['insufficient_data']}
        expect('insufficient data, listed with reasons: EX-VR5 stale balance sheet, EX-VR6 no CIK',
               (sorted(ins), ins.get('EX-VR5'), ins.get('EX-VR6')),
               (['EX-VR5', 'EX-VR6'], ['STALE_BALANCE_SHEET(2024-12-31)'], ['NO_SEC_XBRL(no CIK in the universe file)']))
        expect('seven names ranked, ranks 1..7', sorted(x['rank'] for x in rk['ranked']), list(range(1, 8)))
        v1 = val['EX-VR1']
        y = v1['fund']['years']
        expect('EX-VR1: 5y revenue CAGR 12% (400M growing 12% a year)', v1['fund']['derived']['rev_cagr_5y'], 0.12, 1e-4)
        expect('EX-VR1: the 2:1 split puts 2021 EPS (filed before it) on today\'s basis, half the filed figure',
               (y[4]['eps_diluted'], y[4]['eps_diluted_src']['val'] / 2.0), (y[4]['eps_diluted_src']['val'] / 2.0,) * 2)
        expect('EX-VR1: 2021 diluted shares filed before the split are doubled; 2025\'s are as filed',
               (y[4]['diluted_shares'] == y[4]['diluted_shares_src']['val'] * 2, y[0]['diluted_shares'] == y[0]['diluted_shares_src']['val']),
               (True, True))
        last = [l for l in open(os.path.join(prices, 'EX-VR1.series.jsonl')) if l.strip()][-1]
        expect('EX-VR1: the price is the series\' last row (its last trading day on or before the as-of date), traced',
               (v1['mkt']['close'], v1['mkt']['close_date'], v1['mkt']['close_src']),
               (json.loads(last)['close_adj'], json.loads(last)['date'], json.loads(last)['src']))
        expect('EX-VR1: TTM revenue = FY2025 + YTD 2026 - YTD 2025, one tag',
               v1['fund']['ttm']['revenue_basis']['basis'], 'FY+YTD-priorYTD')
        v2 = val['EX-VR2']
        f2 = ' '.join(v2['fund']['flags'] + v2['mkt']['flags'])
        expect('EX-VR2: the tag switch, the restatement and the instrument cross-check are flagged',
               ('REVENUE_TAG_SWITCH' in f2, v2['fund']['dedupe_stats']['revenue']
                ['RevenueFromContractWithCustomerExcludingAssessedTax']['restated_periods'], 'DEBT_TAGS_DISAGREE' in f2),
               (True, ['2023-12-31'], True))
        expect('EX-VR2: a 2020 loss makes its 5y EPS CAGR null, NOCOVER on the registry',
               v2['gaps'].get('fund.eps_cagr_5y', '').startswith('N/A·NOCOVER (START_NONPOSITIVE'), True)
        v3 = val['EX-VR3']
        f3 = ' '.join(v3['fund']['flags'])
        expect('EX-VR3: the 10-Q missing from companyfacts is read from its instance (COMPANYFACTS_LAGGED), the TTM moves',
               ('COMPANYFACTS_LAGGED' in f3, v3['fund']['ttm']['revenue_basis']['basis'], v3['fund']['balance_latest']['date']),
               (True, 'FY+YTD-priorYTD', '2026-09-30'))
        expect('EX-VR3: capex from the filer\'s own element (CAPEX_COMPANY_TAG); TTM FCF computed',
               ('CAPEX_COMPANY_TAG(PaymentsToAcquirePropertyAndEquipmentNet' in f3, v3['fund']['ttm']['fcf'] is not None),
               (True, True))
        v4 = rk['ranked'][[x['symbol'] for x in rk['ranked']].index('EX-VR4')]
        expect('EX-VR4: EBIT <= 0 and EPS <= 0 score v2 and v3 0 (the worst multiples), and it ranks last',
               (v4['components']['v2_ev_ebit']['pctile'], v4['components']['v3_pe_own_pctile']['pctile'], v4['rank']),
               (0.0, 0.0, 7))
        f7 = ' '.join(val['EX-VR7']['fund']['flags'] + val['EX-VR7']['mkt']['flags'])
        expect('EX-VR7: no pretax tag (PE_V3_ON_FILED_EPS) and FY FCF of the other sign (FCF_TTM_VS_FY)',
               ('PE_V3_ON_FILED_EPS' in f7, 'FCF_TTM_VS_FY' in f7), (True, True))
        expect('EX-VR8: buybacks give a negative annualised share change', val['EX-VR8']['fund']['derived']['dilution_ann'] < 0, True)
        expect('the criteria refs are carried as given, never read: each record, rank row and RANK.md',
               (val['EX-VR1']['criteria'], rk['ranked'][0]['criteria'] == val[rk['ranked'][0]['symbol']]['criteria'],
                'ex-set: data/criteria/ex-set/EX-VR1.json' in md), ({'ex-set': 'data/criteria/ex-set/EX-VR1.json'}, True, True))
        expect('RANK.md says it is a shortlist, never a decision', 'A shortlist, never a decision.' in md, True)
        blob = json.dumps(val) + json.dumps(rk) + md
        expect('no output carries a holding field or a User-Agent',
               [k for k in ('"held"', '"shares_held"', '"weight"', '"account"', 'User-Agent') if k in blob], [])
        p2 = subprocess.run(cmd, capture_output=True, text=True, env=env)
        expect('an --out that holds files is refused (exit 2) without --update', (p2.returncode, 'REFUSED' in p2.stderr), (2, True))
        p3 = subprocess.run(cmd + ['--update'], capture_output=True, text=True, env=env)
        expect('--update rewrites the same outputs (exit 0)', p3.returncode, 0)
        same = json.load(open(os.path.join(out, 'rank.json')))
        expect('the same cache gives the same rank (deterministic)',
               [(x['symbol'], x['composite']) for x in same['ranked']], [(x['symbol'], x['composite']) for x in rk['ranked']])
        rd = os.path.join(td, 'root', 'data', vr.MODULE)
        def drop(c, *keys):            # remove a flag ('--offline') or an option with its value ('--cache DIR')
            out_, skip = [], False
            for x in c:
                if skip:
                    skip = False
                elif x in keys:
                    skip = x != '--offline'
                else:
                    out_.append(x)
            return out_
        online = drop(cmd, '--offline', '--cache') + ['--out', os.path.join(rd, 'o2')]
        p4 = subprocess.run(online, capture_output=True, text=True, env=env)
        expect('online without SEC_USER_AGENT: refused before any fetch, nothing written',
               (p4.returncode != 0, 'SEC_USER_AGENT' in p4.stderr + p4.stdout, os.path.exists(os.path.join(rd, 'o2'))),
               (True, True, False))
        bad_u = os.path.join(td, 'u_held.json')
        u = json.load(open(os.path.join(FIX, 'universe.json')))
        u['names'][0]['shares'] = 120
        json.dump(u, open(bad_u, 'w'))
        p5 = subprocess.run([c if c != os.path.join(FIX, 'universe.json') else bad_u for c in cmd] + ['--out', os.path.join(rd, 'o3')],
                            capture_output=True, text=True, env=env)
        expect('a universe carrying a holding field is refused (exit 2), nothing written',
               (p5.returncode, 'holding' in p5.stderr, os.path.exists(os.path.join(rd, 'o3'))), (2, True, False))
        # confinement (DESIGN.md §8.2, Paths): outputs only under <root>/data/criteria.valuation-rank/, a written cache only
        # under <root>/data/input.sec-companyfacts/. The cache given is complete, so a broken guard fetches nothing.
        for lab, extra, where in (
                ('an --out outside <root>/data/criteria.valuation-rank/', ['--out', os.path.join(td, 'outside')], os.path.join(td, 'outside')),
                ('an --out in a sibling folder of the module\'s data/ (a prefix, not inside)',
                 ['--out', os.path.join(td, 'root', 'data', vr.MODULE + '-x')], os.path.join(td, 'root', 'data', vr.MODULE + '-x'))):
            pc = subprocess.run(cmd + extra, capture_output=True, text=True, env=env)
            expect(f'confinement: {lab} is refused (exit 2), nothing written',
                   (pc.returncode, 'outside' in pc.stderr, os.path.exists(where)), (2, True, False))
        envua = dict(env, SEC_USER_AGENT='EX-selftest ex@example.invalid')
        pw = subprocess.run(drop(cmd, '--offline') + ['--out', os.path.join(rd, 'o4')], capture_output=True, text=True, env=envua)
        expect('confinement: a cache that would be written (online) outside <root>/data/input.sec-companyfacts/ is refused',
               (pw.returncode, 'outside' in pw.stderr, os.path.exists(os.path.join(rd, 'o4'))), (2, True, False))
        po = subprocess.run(cmd + ['--out', os.path.join(rd, 'o5')], capture_output=True, text=True, env=env)
        expect('a recorded cache read offline may sit outside data/ (it is only read), the --out inside it: exit 0',
               po.returncode, 0)

        # --------------------------------------------------------------------------------------- (C) the trace mutants
        sc = vr.scf.Cache(cache, offline=True)
        n1 = {'symbol': 'EX-VR1', 'cik': 9990001, 'criteria': {}, 'source': None}
        r1, cf1, ch1 = vr.compute_name(n1, sc, prices, dt.date.fromisoformat(AS_OF))
        expect('trace: the honest record is fully traced', vr.trace(r1, cf1, ch1), [])
        inv = copy.deepcopy(r1)
        inv['fund']['years'][1]['revenue'] = 987654321.0
        inv['fund']['years'][1]['revenue_src'] = None
        expect('mutant invented-number (a revenue citing no fact) caught',
               any('invented-number' in b for b in vr.trace(inv, cf1, ch1)), True)
        wr = copy.deepcopy(r1)
        wr['fund']['years'][1]['revenue'] = wr['fund']['years'][2]['revenue']
        wr['fund']['years'][1]['revenue_src'] = wr['fund']['years'][2]['revenue_src']
        expect('mutant wrong-row (2024 revenue read from the 2023 fact) caught',
               any('wrong-row' in b for b in vr.trace(wr, cf1, ch1)), True)
        wp = copy.deepcopy(r1)
        prev = ch1['rows'][-2]
        wp['mkt']['close'], wp['mkt']['close_src'] = prev[1], wp['mkt']['close_src']
        expect('mutant wrong-row (the price of the month before, citing the latest row) caught',
               any('wrong-row' in b for b in vr.trace(wp, cf1, ch1)), True)
        ip = copy.deepcopy(r1)
        ip['mkt']['close_src'] = 'no-such.jsonl:9'
        expect('mutant invented-number (a price citing no series row) caught',
               any('invented-number' in b for b in vr.trace(ip, cf1, ch1)), True)

    # ------------------------------------------------------------------------------------------- (E) the boundary
    me = open(os.path.join(HERE, 'valuation_rank.py'), encoding='utf-8').read()
    expect('the lens imports no network module (its fetches go through input.sec-companyfacts)',
           [m for m in ('urllib', 'http.client', 'socket', 'requests', 'subprocess') if re.search(rf'^import .*\b{m}\b|^from {m}', me, re.M)], [])
    tree = ''.join(open(os.path.join(b, f), encoding='utf-8', errors='replace').read()
                   for b, _, fs in os.walk(MODDIR) for f in fs if f.endswith(('.py', '.md', '.json')))
    private = '|'.join(['TES' + 'TS/', 'LEDG' + r'ER/0\d', '/Us' + 'ers/', '~' + '/'])
    expect('no path of a private system in the module (a run folder, a numbered ledger file, a home folder)',
           re.findall(private, tree), [])
    g = subprocess.run([sys.executable, '-B', os.path.join(FIX, 'make_fixtures.py'), '--check'], capture_output=True, text=True)
    expect('the recorded fixtures are what their generator writes', g.returncode, 0)
    n = sum(cases)
    print(f'selftest: {n}/{len(cases)}')
    return 0 if n == len(cases) else 1


MUTANTS = [   # (label, pattern in valuation_rank.py, replacement): each must make the self-test fail
    ('dedupe keeps the first-filed fact, not the latest', "        out[k] = latest_filed(fs)\n",
     "        out[k] = min(fs, key=lambda f: (f.get('filed', ''), f.get('accn', '')))\n"),
    ('one tag per filer off (each year its own first tag)', "        if lead and e in per[lead]:", "        if False:"),
    ('TTM ignores the prior-year YTD', "    return fy['val'] + cur['val'] - prior['val'], {", "    return fy['val'] + cur['val'], {"),
    ('split basis off (per-share and counts as filed)', "        f = factor_after(splits, D(filed)) if filed else 1.0",
     "        f = 1.0"),
    ('debt: the first rule, not the largest', "    used = max(cands, key=lambda c: c[1]) if cands else primary",
     "    used = primary"),
    ('a missing component dropped instead of the neutral 50',
     "                    s['components'][name]['pctile'], s['components'][name]['imputed'] = NEUTRAL, True",
     "                    s['components'][name]['pctile'], s['components'][name]['imputed'] = 100.0, True"),
    ('EBIT <= 0 not scored the worst', "            pct['v2_ev_ebit'][t] = 0.0", "            pass"),
    ('stale balance sheets ranked', "        if fund.get('balance_age_days') is not None and fund['balance_age_days'] > MAX_BS_AGE:",
     "        if False:"),
    ('v3 on the filed EPS, not the 21%-tax EPS', "    lab = '_norm' if en is not None else ''", "    lab = ''"),
    ('trace off', "    return bad\n\n\n# ====", "    return []\n\n\n# ===="),
    ('a holding field let into the universe', "        extra = sorted(set(n) - UNIVERSE_FIELDS) if isinstance(n, dict) else ['(not an object)']",
     "        extra = []"),
    ('the --out guard off', "    if os.path.isdir(out) and os.listdir(out) and not update:", "    if False:"),
    ('--out confinement off (outputs written anywhere)', "    refusal = scf.under_data(out, root, MODULE) or guard_out(",
     "    refusal = guard_out("),
    ('written-cache confinement off', "    refusal = None if offline else scf.under_data(cache_dir, root, scf.MODULE)",
     "    refusal = None"),
]


def mutants(script):
    src = open(script, encoding='utf-8').read()
    stale = [lab for lab, a, _ in MUTANTS if src.count(a) != 1]
    if stale:
        print(f'mutant patterns not found exactly once: {stale}')
        return 1
    base = subprocess.run([sys.executable, '-B', script, '--selftest'], capture_output=True, text=True)
    if base.returncode != 0:
        print('the unmutated selftest fails: no mutant result means anything until it passes\n' + base.stdout[-600:])
        return 1
    caught = 0
    for lab, a, b in MUTANTS:
        with tempfile.TemporaryDirectory() as td:
            # the copy sits where the real one does relative to scripts/ and fixtures/: a scratch mirror of the module
            mod = os.path.join(td, 'modules', 'criteria', 'valuation-rank')
            shutil.copytree(MODDIR, mod)
            os.symlink(os.path.join(PUBLIC, 'scripts'), os.path.join(td, 'scripts'))
            os.makedirs(os.path.join(td, 'modules', 'input'))
            os.symlink(os.path.join(PUBLIC, 'modules', 'input', 'prices-monthly'), os.path.join(td, 'modules', 'input', 'prices-monthly'))
            p = os.path.join(mod, 'src', 'valuation_rank.py')
            open(p, 'w', encoding='utf-8').write(src.replace(a, b, 1))
            r = subprocess.run([sys.executable, '-B', p, '--selftest'], capture_output=True, text=True)
        out_ = r.stdout + r.stderr
        # caught = a named check failed, and nothing crashed: a traceback is a broken harness, never a caught mutant
        ok = r.returncode != 0 and any(l.strip().startswith('BAD') for l in r.stdout.splitlines()) and 'Traceback' not in out_
        caught += ok
        fails = '; '.join(l.strip()[4:60] for l in r.stdout.splitlines() if l.strip().startswith('BAD'))
        print(f"  {'caught' if ok else 'MISSED'}  {lab}: {(fails or r.stderr.strip()[-100:] or 'no failing case')[:140]}")
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1
