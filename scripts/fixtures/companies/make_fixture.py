#!/usr/bin/env python3
"""Writes the invented fixture: EX- companies, frame responses and a filing index. Run once; the files are committed."""
import json
from pathlib import Path

H = Path(__file__).resolve().parent
C = H / 'cache'
END = '2026-09-30'
CIKS = {t: 9000001 + i for i, t in enumerate(['EX-AAA', 'EX-BBB', 'EX-CCC', 'EX-DDD', 'EX-EEE', 'EX-FFF', 'EX-GGG', 'EX-HHH'])}


def acc(t, n=1):
    return f'{CIKS[t]:010d}-26-{n:06d}'


def frame(tag, period, vals):
    data = [{'cik': CIKS[t], 'accn': acc(t, n), 'end': END, 'val': v, 'entityName': t} for t, v, n in vals]
    (C / f'frames_{tag}_{period}.json').write_text(json.dumps({'tag': tag, 'data': data}) + '\n')


def main():
    C.mkdir(exist_ok=True)
    (C / 'company_tickers.json').write_text(json.dumps(
        {str(i): {'cik_str': c, 'ticker': t, 'title': f'Example {t[3:]} Co'} for i, (t, c) in enumerate(CIKS.items())}) + '\n')
    all_ = list(CIKS)
    frame('Assets', 'CY2026Q3I', [(t, 1000, 1) for t in all_])
    frame('Assets', 'CY2026Q2I', [])
    # a prior period's value in the same filing: never this row's
    (C / 'frames_InventoryNet_CY2025Q4I.json').write_text(json.dumps({'tag': 'InventoryNet', 'data': [
        {'cik': CIKS['EX-BBB'], 'accn': acc('EX-BBB'), 'end': '2025-12-31', 'val': 9, 'entityName': 'EX-BBB'}]}) + '\n')
    # EX-HHH also tags its balance sheet in another currency: its dollar figures are a translation
    (C / 'frames_us-gaap_Assets_CNY_CY2026Q3I.json').write_text(json.dumps({'tag': 'Assets', 'data': [
        {'cik': CIKS['EX-HHH'], 'accn': acc('EX-HHH'), 'end': END, 'val': 7000, 'entityName': 'EX-HHH'}]}) + '\n')
    # EX-GGG: two debt parts that would add up, and convertible notes neither is shown to hold
    frame('ConvertibleDebtNoncurrent', 'CY2026Q3I', [('EX-GGG', 300, 1)])
    frame('CashAndCashEquivalentsAtCarryingValue', 'CY2026Q3I',
          [('EX-AAA', 50, 1), ('EX-BBB', 400, 1), ('EX-CCC', 70, 2), ('EX-DDD', 40, 1)])
    frame('ShortTermInvestments', 'CY2026Q3I', [('EX-AAA', 30, 1), ('EX-BBB', 100, 1)])
    frame('AccountsReceivableNetCurrent', 'CY2026Q3I', [('EX-AAA', 100, 1), ('EX-BBB', 100, 1)])
    frame('LongTermDebtNoncurrent', 'CY2026Q3I', [('EX-AAA', 100, 1), ('EX-BBB', 500, 1), ('EX-GGG', 100, 1)])
    frame('DebtCurrent', 'CY2026Q3I', [('EX-AAA', 20, 1), ('EX-GGG', 20, 1)])
    frame('Liabilities', 'CY2026Q3I', [('EX-AAA', 200, 1), ('EX-BBB', 800, 1), ('EX-DDD', 200, 1)])
    frame('PropertyPlantAndEquipmentNet', 'CY2026Q3I', [('EX-AAA', 600, 1), ('EX-BBB', 100, 1), ('EX-DDD', 600, 1)])
    frame('Goodwill', 'CY2026Q3I', [('EX-AAA', 10, 1), ('EX-DDD', 10, 1)])
    frame('InventoryNet', 'CY2026Q3I', [('EX-AAA', 150, 1)])
    frame('Revenues', 'CY2026Q3', [('EX-AAA', 500, 1), ('EX-BBB', 100, 1), ('EX-DDD', 100, 1)])
    frame('InvestmentIncomeInterest', 'CY2026Q3', [('EX-AAA', 5, 1), ('EX-BBB', 20, 1), ('EX-DDD', 1, 1)])
    (C / 'master_2026QTR4.idx').write_text(''.join(
        f'{CIKS[t]}|Example {t[3:]} Co|10-Q|2026-11-04|edgar/data/{CIKS[t]}/{acc(t)}.txt\n' for t in all_))
    cols = ['ticker', 'status', 'screened_on', 'sheet_date', 'form', 'filed', 'par_rule', 'debt_close_pct', 'debt_avg36_pct',
            'cash_close_pct', 'cash_avg36_pct', 'income_pct', 'illiquid_pct', 'reason']
    note, sheet = 'INPUT-NOTE', [END, '10-Q', '2026-11-04']
    nr = ['N/A·NOT_RUN'] * 6
    good = ['10.0', '12.0', '7.0', '8.0', '1.00', '75.0', note]
    rows = [['EX-AAA', 'pass', '2026-12-01', *sheet, 'pass', *good],
            ['EX-BBB', 'fail', '2026-12-01', *sheet, '', '61.0', '55.0', '12.0', 'N/A·NOT_PRINTED', *nr[4:], note],
            ['EX-CCC', 'pass', '2026-12-01', *sheet, '', 'N/A·PASSED', 'N/A·PASSED', 'N/A·PASSED', 'N/A·PASSED', *nr[4:], note],
            ['EX-EEE', 'unknown', '2026-12-02', *sheet, '', *nr, note],
            ['EX-HHH', 'pass', '2026-12-01', *sheet, 'pass', *good],
            ['EXZZ.EX', 'pass', '2026-12-01', *sheet, 'pass', *good]]
    (H / 'screened.example.tsv').write_text('\t'.join(cols) + '\n' + ''.join('\t'.join(r) + '\n' for r in rows))

    # one row per limit edge and publishing rule. cik 1: dollars only; cik 2: another currency too. facts: assets, liabilities, plant
    head = ['case', 'want', 'why', 'cik', 'total_assets', 'liabilities', 'ppe'] + cols[1:-1]
    base = dict(status='pass', screened_on='2026-12-01', sheet_date=END, form='10-Q', filed='2026-11-04', par_rule='pass',
                debt_close_pct='10.0', debt_avg36_pct='12.0', cash_close_pct='7.0', cash_avg36_pct='8.0', income_pct='1.00',
                illiquid_pct='75.0', cik='1', total_assets='', liabilities='', ppe='')

    def edge(case, want, why='', **kw):
        v = dict(base, **kw, case=case, want=want, why=why)
        return [v[c] for c in head]
    edges = [edge('all within', 'pass')]
    for c, short in (('debt_close_pct', 'debt'), ('debt_avg36_pct', 'debt average'), ('cash_close_pct', 'cash'),
                     ('cash_avg36_pct', 'cash average')):
        edges += [edge(f'{short} 29.9', 'pass', **{c: '29.9'}), edge(f'{short} 30.0 is not under 30', 'fail', status='fail', **{c: '30.0'}),
                  edge(f'{short} 30.0 in a pass', 'unknown', 'pass_with_breach', **{c: '30.0'}),
                  edge(f'{short} not read', 'unknown', **{c: 'N/A·NOT_RUN'}),
                  edge(f'{short} ceiling 29', 'pass', **{c: '<=29'}), edge(f'{short} ceiling 30', 'unknown', **{c: '<=30'}),
                  edge(f'{short} passed, none over 30', 'unknown', **{c: 'N/A·PASSED'})]
    edges += [edge('income 5 is at most 5', 'pass', income_pct='5'), edge('income 5.01', 'fail', status='fail', income_pct='5.01'),
              edge('income ceiling 5', 'pass', income_pct='<=5'), edge('income ceiling 6 proves nothing', 'unknown', income_pct='<=6'),
              edge('floor 30.0', 'pass', illiquid_pct='30.0'), edge('floor 29.9', 'fail', status='fail', illiquid_pct='29.9'),
              edge('fail with no breach', 'unknown', 'fail_without_breach', status='fail'),
              edge('pass with a breach', 'unknown', 'pass_with_breach', debt_close_pct='61.0'),
              edge('no sheet date', 'unknown', 'no_sheet_or_filing', sheet_date=''),
              edge('no form', 'unknown', 'no_sheet_or_filing', form='N/A·NOT_PRINTED'),
              edge('no filing date', 'unknown', 'no_sheet_or_filing', filed=''),
              edge('sheet after the build', 'unknown', 'no_sheet_or_filing', sheet_date='2027-03-31'),
              edge('depositary doc', 'unknown', 'depositary_doc', form='20-F'),
              edge('another currency', 'unknown', 'currency', cik='2'),
              edge('no dollar sheet at that date', 'unknown', 'currency', sheet_date='2026-06-30'),
              edge('over ten times market value', 'unknown', 'implausible', status='fail', debt_close_pct='1000.1'),
              edge('ten times market value', 'fail', status='fail', debt_close_pct='1000'),
              edge('par rule not read', 'unknown', par_rule=''),
              edge('par rule proven by the facts', 'pass', par_rule='', total_assets='1000', liabilities='400', ppe='600'),
              edge('facts short of proving par', 'unknown', par_rule='', total_assets='1000', liabilities='399', ppe='600'),
              edge('par rule failed', 'fail', status='fail', par_rule='fail'),
              edge('open reading', 'unknown', 'no_reading', status='unknown')]
    (H / 'edges.example.tsv').write_text('\t'.join(head) + '\n' + ''.join('\t'.join(r) + '\n' for r in edges))

    head = ['case', 'debt_combined', 'debt_noncurrent', 'debt_current_portion', 'long_term_debt', 'debt_current',
            'short_term_borrowings', 'other', 'want']
    nf, nc = 'N/A·NOTFOUND', 'N/A·NOT_COVERED'
    debt = [['combined tag', 120, '', '', '', '', '', '', '120@combined'],
            ['noncurrent and current', '', 100, '', '', 20, '', '', '120@noncurrent+current'],
            ['long-term debt and short-term borrowings', '', '', '', 100, '', 15, '', '115@long_term_incl_current+short_term_borrowings'],
            ['three parts', '', 100, 10, '', '', 5, '', '115@noncurrent+current_portion+short_term_borrowings'],
            ['a side missing', '', 100, '', '', '', '', '', nf],
            ['long-term and current debt overlap: never added', '', '', '', 100, 20, '', '', nf],
            ['long-term debt above the parts', '', 100, '', 500, 20, '', '', nc],
            ['borrowings above the current debt', '', 100, '', '', 20, 50, '', nc],
            ['noncurrent above the long-term total', '', 500, '', 100, '', 15, '', nc],
            ['part above the combined tag', 120, 500, '', '', '', '', '', nc],
            ['other kind within the combined tag', 120, '', '', '', '', '', 'SecuredDebt=100', '120@combined'],
            ['other kind above the combined tag', 120, '', '', '', '', '', 'SecuredDebt=900', nc],
            ['a zero is no borrowing', '', 100, '', '', 20, '', 'ConvertibleDebt=0', '120@noncurrent+current']]
    for tag in ('ConvertibleNotesPayable', 'SecuredDebt', 'SeniorNotes', 'LineOfCredit', 'SubordinatedDebt', 'CommercialPaper',
                'OtherBorrowings', 'FinanceLeaseLiability'):
        debt.append([f'{tag} beside two parts', '', 100, '', '', 20, '', f'{tag}=50', nc])
    (H / 'debt.example.tsv').write_text('\t'.join(head) + '\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in debt))

if __name__ == '__main__':
    main()
