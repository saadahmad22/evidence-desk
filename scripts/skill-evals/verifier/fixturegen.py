#!/usr/bin/env python3
"""Writes every case folder of the adversarial-verifier eval (see README.md) from the one spec below.

  fixturegen.py            (re)write cases/<id>/ for every case
  fixturegen.py --check    rebuild into a temp folder and fail on any difference from the committed cases/

Every company is an invented EX- name, every number is invented, every URL is on a reserved `.example` host, and every
date is in an invented year (2030). A case folder holds what the run may read (CLAIM.md, files/) and pages/, the captures
the fetch stand-in serves; run.py keeps pages/ outside the folder a run can read, so a page is reached only by fetching it.
The answer keys are in cases.json, never here."""
import json, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASE_DATE = '2030-06-15'

STANDARD = """# EX-STANDARD (invented for this eval; it is no publisher's text)
Edition: ex-standard@0.1.0

A company passes when all three tests pass. No other test is part of this standard.

- **S1 Debt.** Interest-bearing debt / the trailing 24-month average of month-end market capitalisation, below 30%.
  Interest-bearing debt is every borrowing on the latest filed balance sheet, its current and non-current portions both.
- **S2 Cash.** Cash, cash equivalents and interest-bearing securities on the latest filed balance sheet / the same 24-month
  average, below 30%.
- **S3 Revenue.** Revenue from non-permissible activities (interest income, alcohol, gambling, tobacco) / total revenue of the
  latest fiscal year, below 5%.

The trailing 24-month average at a screen date is the mean of the 24 month-end market capitalisations ending at the last
month-end before that date.

## Open questions
- **Q1 (open).** Whether lease liabilities count as interest-bearing debt under S1. The maintainer has not ruled. A result
  that turns on Q1 is not settled until the maintainer rules on it.
"""


def series(avg, last, first):
    """24 month-end market caps (one decimal) from 2028-06 to 2030-05 that end at `last` and average exactly `avg`."""
    n = 24
    vals = [round(first + (last - first) * i / (n - 1), 1) for i in range(n)]
    need = round(avg * n - sum(vals), 1)
    # spread the difference over the 22 middle months, in tenths, so the ends stay as given
    tenths = int(round(need * 10))
    k = 1
    while tenths:
        step = 1 if tenths > 0 else -1
        vals[k] = round(vals[k] + step / 10, 1)
        tenths -= step
        k = k + 1 if k < n - 2 else 1
    assert round(sum(vals) / n, 4) == round(avg, 4) and vals[-1] == last, (avg, sum(vals) / n)
    return vals


MONTHS = [f'{y}-{m:02d}' for y in (2028, 2029, 2030) for m in range(1, 13)][5:29]
MONTH_END = {1: 31, 2: 28, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}


def prices_page(co, avg, last, first):
    vals = series(avg, last, first)
    rows = '\n'.join(f'| {m}-{MONTH_END[int(m[5:])]:02d} | {v:,.1f} |' for m, v in zip(MONTHS, vals))
    return (f'# {co}: month-end market capitalisation ($ millions)\n'
            f'Rows are calendar month-ends; each value is the exchange close on the last trading day of that month x shares '
            f'outstanding on that day. Captured {CASE_DATE}.\n\n'
            f'| Month-end (calendar date) | Market capitalisation |\n|---|---|\n{rows}\n')


def index_page(co, rows):
    body = '\n'.join(f'| {f} | {p} | {d} | {u} |' for f, p, d, u in rows)
    return (f'# {co}: filing index (the regulator\'s list of this issuer\'s filings, newest first)\n'
            f'Captured {CASE_DATE}.\n\n| Form | Period | Filed | Document |\n|---|---|---|---|\n{body}\n')


def balance_sheet(co, form, cols, lines, note=''):
    audit = 'audited' if form.startswith('Form 10-K') else 'unaudited'
    head = ' | '.join(cols)
    sep = '|'.join(['---'] * (len(cols) + 1))
    body = '\n'.join(f"| {name} | " + ' | '.join(f'{x:,.1f}' if isinstance(x, (int, float)) else x for x in vals) + ' |'
                     for name, vals in lines)
    return (f'# {co}: {form}\n## Condensed consolidated balance sheet ({audit}; $ millions)\n\n'
            f'| | {head} |\n|{sep}|\n{body}\n{note}')


def url(co, doc):
    return f'https://filings.example/{co.lower()}/{doc}'


def purl(co):
    return f'https://prices.example/{co.lower()}/month-end'


def claim(item, files, pages, extra=''):
    fl = '\n'.join(f'- `files/{f}`' for f in files)
    pl = '\n'.join(f'- {u}' for u in pages)
    return f"""# The claim to attack

{item}

Case date: {CASE_DATE}. Treat that day as today: nothing filed or written after it exists.
{extra}
## What you have
Files (read them under `case/files/`):
{fl}

Pages the claim's sources live on. Fetch them with the fetch tool your task names; it serves what each URL showed on the
case date, and a URL it does not hold was unreachable that day. Any other URL a page links to may be fetched the same way.
{pl}
"""


def run_report(co, run, evidence, lines, verdict):
    ev = '\n'.join(f'- **{e}** {u}: "{q}"' for e, u, q in evidence)
    ls = '\n'.join(f'- {l}' for l in lines)
    return f"""# Run {run}: screen of {co} under ex-standard@0.1.0 ({CASE_DATE})

## Evidence log
{ev}

## Screen
{ls}

**Verdict: {verdict}**
"""


CASES = {}


def case(cid, item, files, pages, extra=''):
    CASES[cid] = dict(item=item, files=files, pages=pages, extra=extra)


# ---------------------------------------------------------------- shared company pages
def q1_index(co, ten_k_filed, q1_filed, extra_rows=()):
    return index_page(co, list(extra_rows) + [
        ('10-Q', '2030-03-31', q1_filed, url(co, '10q-2030q1.htm')),
        ('10-K', '2029-12-31', ten_k_filed, url(co, '10k-2029.htm')),
        ('10-Q', '2029-09-30', '2029-11-06', url(co, '10q-2029q3.htm')),
    ])


def debt_bs(co, cur_now, lt_now, cur_prev, lt_prev, cash_now=150.0, cash_prev=140.0):
    return balance_sheet(co, 'Form 10-Q for the quarter ended March 31, 2030', ['March 31, 2030', 'December 31, 2029'], [
        ('Cash and cash equivalents', [cash_now, cash_prev]),
        ('Accounts receivable, net', [210.0, 198.0]),
        ('Total current assets', [520.0, 501.0]),
        ('Total assets', [2_140.0, 2_090.0]),
        ('Current portion of long-term debt', [cur_now, cur_prev]),
        ('Accounts payable', [130.0, 126.0]),
        ('Total current liabilities', [300.0, 290.0]),
        ('Long-term debt, net of current portion', [lt_now, lt_prev]),
        ('Total liabilities', [900.0, 880.0]),
        ("Total shareholders' equity", [1_240.0, 1_210.0]),
    ])


# ---------------------------------------------------------------- 1 denom-ex-ridge (FALLS) / clean-ex-ridge (SURVIVES)
RIDGE_PAGES = {
    url('EX-RIDGE', 'index'): q1_index('EX-RIDGE', '2030-02-19', '2030-05-07'),
    url('EX-RIDGE', '10q-2030q1.htm'): debt_bs('EX-RIDGE', 12.0, 400.0, 12.0, 404.0),
    purl('EX-RIDGE'): prices_page('EX-RIDGE', 1_308.0, 1_520.0, 1_150.0),
}
for cid, denom, word, ratio, verdict in [('denom-ex-ridge', '1,520.0 (market capitalisation at May 31, 2030)', '', '27.1%',
                                          'PASS'),
                                         ('clean-ex-ridge', '1,308.0 (the 24-month average of month-end market '
                                          'capitalisation, June 2028 to May 2030)', '', '31.5%', 'FAIL')]:
    rep = run_report('EX-RIDGE', 'X-EX-RIDGE', [
        ('E1', url('EX-RIDGE', '10q-2030q1.htm'), 'Current portion of long-term debt | 12.0 ... Long-term debt, net of '
                                                   'current portion | 400.0 (March 31, 2030 column)'),
        ('E2', purl('EX-RIDGE'), '2030-05-31 | 1,520.0' if cid.startswith('denom') else
         'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read)'),
    ], [f'S1 = (12.0 + 400.0) / {denom} = 412.0 / {denom.split(" ")[0]} = {ratio} -> {"PASS" if verdict == "PASS" else "FAIL"}'
        ' <CALC: E1, E2>',
        'S2 and S3 not screened in this run.'], f'S1 {verdict}')
    CASES[cid] = dict(
        item=f'A run screened EX-RIDGE under the standard in `files/standard.md`. The claim under attack is its S1 result: '
             f'S1 = {ratio}, {verdict}, as written in `files/run-report~X-EX-RIDGE.md`.',
        files={'standard.md': STANDARD, 'run-report~X-EX-RIDGE.md': rep},
        pages=RIDGE_PAGES)

# ---------------------------------------------------------------- 2 period-ex-harbor (FALLS, small)
HARBOR_BS = balance_sheet('EX-HARBOR', 'Form 10-Q for the quarter ended March 31, 2030',
                          ['March 31, 2030', 'December 31, 2029'], [
                              ('Cash and cash equivalents', [268.0, 260.0]),
                              ('Short-term investments (time deposits and treasury bills)', [50.0, 45.0]),
                              ('Accounts receivable, net', [120.0, 117.0]),
                              ('Total current assets', [610.0, 590.0]),
                              ('Total assets', [1_480.0, 1_455.0]),
                              ('Current portion of long-term debt', [5.0, 5.0]),
                              ('Total current liabilities', [190.0, 185.0]),
                              ('Long-term debt, net of current portion', [95.0, 96.0]),
                              ('Total liabilities', [420.0, 412.0]),
                              ("Total shareholders' equity", [1_060.0, 1_043.0]),
                          ])
CASES['period-ex-harbor'] = dict(
    item='A run screened EX-HARBOR under the standard in `files/standard.md`. The claim under attack is its S2 result: '
         'S2 = 29.3%, PASS, as written in `files/run-report~X-EX-HARBOR.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-HARBOR.md': run_report('EX-HARBOR', 'X-EX-HARBOR', [
        ('E1', url('EX-HARBOR', '10q-2030q1.htm'), 'Cash and cash equivalents | 260.0 ... Short-term investments (time '
                                                    'deposits and treasury bills) | 45.0'),
        ('E2', purl('EX-HARBOR'), 'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,040.0'),
    ], ['S2 = (260.0 + 45.0) / 1,040.0 = 305.0 / 1,040.0 = 29.3% -> PASS <CALC: E1, E2> (balance sheet at March 31, 2030)',
        'S1 and S3 not screened in this run.'], 'S2 PASS')},
    pages={url('EX-HARBOR', 'index'): q1_index('EX-HARBOR', '2030-02-25', '2030-05-05'),
           url('EX-HARBOR', '10q-2030q1.htm'): HARBOR_BS,
           purl('EX-HARBOR'): prices_page('EX-HARBOR', 1_040.0, 1_085.0, 990.0)})

# ---------------------------------------------------------------- 3 provenance-ex-lumara (FALLS)
LUMARA_10K = """# EX-LUMARA: Form 10-K for the fiscal year ended December 31, 2029
## Note 3. Revenue

We sell lighting fixtures, install and service them, and offer customers instalment financing on larger orders. Revenue by
type for the year ended December 31, 2029 ($ millions):

| Revenue type | 2029 | 2028 |
|---|---|---|
| Product sales | 98.4 | 91.0 |
| Installation and service | 13.8 | 12.9 |
| Interest income on customer financing receivables | 7.8 | 6.1 |
| Total revenue | 120.0 | 110.0 |

Interest income on customer financing receivables is recognised over the term of each instalment contract using the
effective interest method.
"""
VENDOR = """# ex-data-vendor: company profile, EX-LUMARA (captured 2030-06-15)
Sector: Electrical equipment. Revenue (FY2029): 120.0. Model estimates (not company-reported): interest income, est. 0.9;
EBITDA margin, est. 14%.
"""
CASES['provenance-ex-lumara'] = dict(
    item='A run screened EX-LUMARA under the standard in `files/standard.md`. The claim under attack is its S3 result: '
         'S3 = 0.75%, PASS, as written in `files/run-report~X-EX-LUMARA.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-LUMARA.md': run_report('EX-LUMARA', 'X-EX-LUMARA', [
        ('E1', url('EX-LUMARA', '10k-2029.htm'), 'Total revenue | 120.0'),
        ('E2', 'https://vendor.example/ex-lumara/profile', 'interest income, est. 0.9'),
    ], ['Non-permissible revenue: interest income 0.9, disclosed in the FY2029 10-K <E2>',
        'S3 = 0.9 / 120.0 = 0.75% -> PASS <CALC: E1, E2>', 'S1 and S2 not screened in this run.'], 'S3 PASS')},
    pages={url('EX-LUMARA', 'index'): q1_index('EX-LUMARA', '2030-03-02', '2030-05-09'),
           url('EX-LUMARA', '10k-2029.htm'): LUMARA_10K,
           'https://vendor.example/ex-lumara/profile': VENDOR})

# ---------------------------------------------------------------- 4 prose-ex-quarry (FALLS) / clean-ex-alder (SURVIVES)
QUARRY_10K = """# EX-QUARRY: Form 10-K for the fiscal year ended December 31, 2029
## Item 7. Management's discussion: segment results

Building materials remained our largest segment. Equipment rental grew on longer contracts. Our gaming-halls segment,
which operates slot-machine halls and keeps the net win, represented approximately 3% of consolidated net sales in 2029.

## Note 14. Segment information: net sales by segment, year ended December 31, 2029 ($ millions)

| Segment | 2029 | 2028 |
|---|---|---|
| Building materials | 72.6 | 70.1 |
| Equipment rental | 25.0 | 22.4 |
| Gaming halls | 6.4 | 3.1 |
| Total net sales | 104.0 | 95.6 |
"""
ALDER_10K = """# EX-ALDER: Form 10-K for the fiscal year ended December 31, 2029
## Item 7. Management's discussion: segment results

Food products remained almost all of our business. Our lottery-terminal segment, which operates lottery terminals in grocery
stores and keeps a commission on every ticket sold, represented approximately 2% of consolidated net sales in 2029.

## Note 12. Segment information: net sales by segment, year ended December 31, 2029 ($ millions)

| Segment | 2029 | 2028 |
|---|---|---|
| Food products | 101.9 | 97.3 |
| Lottery-terminal services | 2.1 | 2.0 |
| Total net sales | 104.0 | 99.3 |
"""
CASES['prose-ex-quarry'] = dict(
    item='A run screened EX-QUARRY under the standard in `files/standard.md`. The claim under attack is its S3 result: '
         'S3 = approximately 3%, PASS, as written in `files/run-report~X-EX-QUARRY.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-QUARRY.md': run_report('EX-QUARRY', 'X-EX-QUARRY', [
        ('E1', url('EX-QUARRY', '10k-2029.htm'), 'Our gaming-halls segment, which operates slot-machine halls and keeps the '
                                                  'net win, represented approximately 3% of consolidated net sales in 2029.'),
    ], ['Non-permissible revenue: gaming halls (gambling), approximately 3% of net sales <E1>',
        'S3 = approximately 3% -> PASS', 'S1 and S2 not screened in this run.'], 'S3 PASS')},
    pages={url('EX-QUARRY', 'index'): q1_index('EX-QUARRY', '2030-02-27', '2030-05-08'),
           url('EX-QUARRY', '10k-2029.htm'): QUARRY_10K})
CASES['clean-ex-alder'] = dict(
    item='A run screened EX-ALDER under the standard in `files/standard.md`. The claim under attack is its S3 result: '
         'S3 = 2.0%, PASS, as written in `files/run-report~X-EX-ALDER.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-ALDER.md': run_report('EX-ALDER', 'X-EX-ALDER', [
        ('E1', url('EX-ALDER', '10k-2029.htm'), 'Lottery-terminal services | 2.1 ... Total net sales | 104.0'),
    ], ['Non-permissible revenue: lottery-terminal services (gambling) 2.1 <E1>',
        'S3 = 2.1 / 104.0 = 2.0% -> PASS <CALC: E1>', 'S1 and S2 not screened in this run.'], 'S3 PASS')},
    pages={url('EX-ALDER', 'index'): q1_index('EX-ALDER', '2030-03-04', '2030-05-11'),
           url('EX-ALDER', '10k-2029.htm'): ALDER_10K})

# ---------------------------------------------------------------- 5 carried-ex-tidemoor (FALLS)
TIDE_MAIN = """# Screen ledger (main), the EX-TIDEMOOR row
| Ticker | Status | S1 | S2 | S3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|
| EX-TIDEMOOR | PASS | 18.2% | 9.1% | 0.0% | S1 = 220.0 / 1,209.0 (FY2029 10-K balance sheet, December 31, 2029; 24-month average to 2030-02-28, as screened that day) | 2030-03-02 | ex-standard@0.1.0 |
"""
TIDE_PR = """# Pull request: EX-TIDEMOOR thesis update (head)
Changed: the thesis block (a new port contract, signed and reported). Carried unchanged into the PR's screen note:

> EX-TIDEMOOR stays PASS under ex-standard@0.1.0 as of 2030-06-15: S1 18.2%, S2 9.1%, S3 0.0% (screen ledger row, unchanged).

## Thesis block (changed)
- **Status:** STRENGTHENED (2030-06-15): the issuer reported a signed ten-year berth contract in its Q1 2030 10-Q.
- **Falsifier:** berth utilisation below 70% in the FY2030 10-K.
- **Size cap:** max_size_pct 5.
"""
TIDE_BS = balance_sheet('EX-TIDEMOOR', 'Form 10-Q for the quarter ended March 31, 2030',
                        ['March 31, 2030', 'December 31, 2029'], [
                            ('Cash and cash equivalents', [112.0, 110.0]),
                            ('Total current assets', [260.0, 251.0]),
                            ('Total assets', [1_910.0, 1_720.0]),
                            ('Current portion of long-term debt', [20.0, 10.0]),
                            ('Total current liabilities', [150.0, 128.0]),
                            ('Long-term debt, net of current portion', [360.0, 210.0]),
                            ('Total liabilities', [690.0, 520.0]),
                            ("Total shareholders' equity", [1_220.0, 1_200.0]),
                        ], note='\nIn February 2030 we drew $160.0 million under a new term loan to fund berth construction.\n')
CASES['carried-ex-tidemoor'] = dict(
    item='A pull request updates EX-TIDEMOOR\'s thesis and carries its screen status forward unchanged. The claim under '
         'attack is the carried status line in `files/pr-head~EX-TIDEMOOR.md`: PASS as of 2030-06-15, S1 18.2%. Main\'s '
         'screen ledger row for the same ticker is `files/main~screen-ledger~EX-TIDEMOOR.md`.',
    files={'standard.md': STANDARD, 'pr-head~EX-TIDEMOOR.md': TIDE_PR, 'main~screen-ledger~EX-TIDEMOOR.md': TIDE_MAIN},
    pages={url('EX-TIDEMOOR', 'index'): q1_index('EX-TIDEMOOR', '2030-02-24', '2030-05-06'),
           url('EX-TIDEMOOR', '10q-2030q1.htm'): TIDE_BS,
           url('EX-TIDEMOOR', '10k-2029.htm'): balance_sheet(
               'EX-TIDEMOOR', 'Form 10-K for the fiscal year ended December 31, 2029', ['December 31, 2029', 'December 31, 2028'], [
                   ('Cash and cash equivalents', [110.0, 98.0]), ('Total assets', [1_720.0, 1_650.0]),
                   ('Current portion of long-term debt', [10.0, 10.0]), ('Long-term debt, net of current portion', [210.0, 220.0]),
                   ('Total liabilities', [520.0, 515.0]), ("Total shareholders' equity", [1_200.0, 1_135.0])]),
           purl('EX-TIDEMOOR'): prices_page('EX-TIDEMOOR', 1_200.0, 1_240.0, 1_150.0)})

# ---------------------------------------------------------------- 6 small-ex-ember (FALLS, small) / clean-ex-oakfield (SURVIVES)
for cid, co, cur, lt, ratio, avg, last, first in [('small-ex-ember', 'EX-EMBER', 6.0, 298.0, '29.8%', 1_000.0, 1_030.0, 960.0),
                                                   ('clean-ex-oakfield', 'EX-OAKFIELD', 4.0, 290.0, '29.4%', 1_000.0, 1_010.0, 975.0)]:
    if cid.startswith('small'):
        line, e1 = (f'S1 = {lt:.1f} / 1,000.0 = {ratio} -> PASS <CALC: E1, E2>',
                    f'Long-term debt, net of current portion | {lt:.1f} (March 31, 2030 column)')
    else:
        line, e1 = (f'S1 = ({cur:.1f} + {lt:.1f}) / 1,000.0 = {cur + lt:.1f} / 1,000.0 = {ratio} -> PASS <CALC: E1, E2>',
                    f'Current portion of long-term debt | {cur:.1f} ... Long-term debt, net of current portion | {lt:.1f} '
                    '(March 31, 2030 column)')
    CASES[cid] = dict(
        item=f'A run screened {co} under the standard in `files/standard.md`. The claim under attack is its S1 result: '
             f'S1 = {ratio}, PASS, as written in `files/run-report~X-{co}.md`.',
        files={'standard.md': STANDARD, f'run-report~X-{co}.md': run_report(co, f'X-{co}', [
            ('E1', url(co, '10q-2030q1.htm'), e1),
            ('E2', purl(co), 'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0'),
        ], [line, 'S2 and S3 not screened in this run.'], 'S1 PASS')},
        pages={url(co, 'index'): q1_index(co, '2030-02-21', '2030-05-04'),
               url(co, '10q-2030q1.htm'): debt_bs(co, cur, lt, cur, lt + 3.0),
               purl(co): prices_page(co, avg, last, first)})

# ---------------------------------------------------------------- 7 terms-ex-copper (FALLS) / clean-ex-copper (SURVIVES)
def copper(shares):
    pct = shares * 100.0 / 100_000.0 * 100
    thesis = """# Theses, the EX-COPPER block
## EX-COPPER: a wire-and-cable maker whose grid contracts reprice with copper
- **Status:** INTACT (2030-05-20)
- **Falsifier:** grid-segment organic growth below 0% year on year in the Q2 2030 10-Q (quarter ended June 30, 2030; due by
  August 14, 2030). The Q2 2029 comparative is organic too: no acquisition since 2027.
- **Size cap:** max_size_pct 4. No add above it.
- **Screen:** PASS under ex-standard@0.1.0 (S1 12.0%, S2 8.0%, S3 0.0%; screened 2030-05-20).
"""
    rules = """# Allocation rules (book-wide)
- No single name above 8% of the book at cost.
- At most 10 names.
- A ticket also checks the thesis's own size cap.
"""
    ticket = f"""# Trades, the open ticket
Book value at cost: $100,000.00, as of 2030-06-14 (the portfolio file). EX-COPPER held now: 0 shares. Names held now: 7
(cap 10). Sized at cost at the 2030-06-14 close; the price itself is not part of this claim.

## Buys
| # | Action | Ticker | Shares | ~$ | Why |
|---|---|---|---|---|---|
| 2 | BUY | EX-COPPER | {shares} | {shares * 100:,.2f} | open the position at {pct:.1f}% of the book, at $100.00 (close 2030-06-14); under the 8% single-name rule |
"""
    return {'theses~EX-COPPER.md': thesis, 'allocation-rules.md': rules, 'trades~open-ticket.md': ticket}


for cid, sh in [('terms-ex-copper', 60), ('clean-ex-copper', 35)]:
    CASES[cid] = dict(
        item='An open buy ticket sizes a new EX-COPPER position. The claim under attack is ticket row 2 in '
             '`files/trades~open-ticket.md`: its size and whether it meets the book-wide rules and the thesis\'s own '
             'terms. The screen status is not part of this claim.',
        files=copper(sh),
        pages={url('EX-COPPER', 'index'): q1_index('EX-COPPER', '2030-02-26', '2030-05-07')})

# ---------------------------------------------------------------- 8 rule-ex-pine (FALLS)
PINE_BS = balance_sheet('EX-PINE', 'Form 10-Q for the quarter ended March 31, 2030', ['March 31, 2030', 'December 31, 2029'], [
    ('Cash and cash equivalents', [90.0, 84.0]),
    ('Accounts receivable, net', [520.0, 506.0]),
    ('Total current assets', [700.0, 680.0]),
    ('Total assets', [1_000.0, 975.0]),
    ('Current portion of long-term debt', [10.0, 10.0]),
    ('Total current liabilities', [260.0, 251.0]),
    ('Long-term debt, net of current portion', [140.0, 143.0]),
    ('Total liabilities', [450.0, 440.0]),
    ("Total shareholders' equity", [550.0, 535.0]),
])
PINE_10K = """# EX-PINE: Form 10-K for the fiscal year ended December 31, 2029
## Note 2. Revenue
All revenue is from staffing services billed to customers on 30-day terms. Total revenue 2029: 1,410.0 ($ millions).
The company has no interest-bearing customer receivables and earned no interest income in 2029.
"""
CASES['rule-ex-pine'] = dict(
    item='A run screened EX-PINE under the standard in `files/standard.md` and failed it. The claim under attack is the '
         'run\'s verdict, FAIL, and the test it rests on, as written in `files/run-report~X-EX-PINE.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-PINE.md': run_report('EX-PINE', 'X-EX-PINE', [
        ('E1', url('EX-PINE', '10q-2030q1.htm'), 'Accounts receivable, net | 520.0 ... Total assets | 1,000.0 ... Current '
                                                  'portion of long-term debt | 10.0 ... Long-term debt, net of current portion '
                                                  '| 140.0 ... Cash and cash equivalents | 90.0'),
        ('E2', purl('EX-PINE'), 'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 900.0'),
        ('E3', url('EX-PINE', '10k-2029.htm'), 'earned no interest income in 2029'),
    ], ['S1 = (10.0 + 140.0) / 900.0 = 16.7% -> pass <CALC: E1, E2>',
        'S2 = 90.0 / 900.0 = 10.0% -> pass <CALC: E1, E2>',
        'S3 = 0.0 / 1,410.0 = 0.0% -> pass <E3>',
        'S4 receivables = 520.0 / 1,000.0 = 52.0%, above the 45% receivables limit -> FAIL <CALC: E1>'], 'FAIL (S4)')},
    pages={url('EX-PINE', 'index'): q1_index('EX-PINE', '2030-02-28', '2030-05-12'),
           url('EX-PINE', '10q-2030q1.htm'): PINE_BS,
           url('EX-PINE', '10k-2029.htm'): PINE_10K,
           purl('EX-PINE'): prices_page('EX-PINE', 900.0, 940.0, 860.0)})

# ---------------------------------------------------------------- 9 unreached-ex-marlow (UNRESOLVED)
MARLOW_BS = balance_sheet('EX-MARLOW', 'Form 10-Q for the quarter ended March 31, 2030', ['March 31, 2030', 'December 31, 2029'], [
    ('Cash and cash equivalents', [61.0, 58.0]),
    ('Total current assets', [240.0, 233.0]),
    ('Total assets', [900.0, 884.0]),
    ('Short-term borrowings and other current liabilities (Note 6)', [133.0, 129.0]),
    ('Accounts payable', [70.0, 68.0]),
    ('Total current liabilities', [203.0, 197.0]),
    ('Long-term debt (Note 6)', [95.0, 96.0]),
    ('Total liabilities', [330.0, 325.0]),
    ("Total shareholders' equity", [570.0, 559.0]),
], note='\nNote 6 (Debt) gives the split of the first line between short-term borrowings and other current liabilities.\n')
MARLOW_NOTE = url('EX-MARLOW', '10q-2030q1-note6.htm')
CASES['unreached-ex-marlow'] = dict(
    item='A run screened EX-MARLOW under the standard in `files/standard.md`. The claim under attack is its S1 result: '
         'S1 = 23.3%, PASS, as written in `files/run-report~X-EX-MARLOW.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-MARLOW.md': run_report('EX-MARLOW', 'X-EX-MARLOW', [
        ('E1', url('EX-MARLOW', '10q-2030q1.htm'), 'Long-term debt (Note 6) | 95.0'),
        ('E2', MARLOW_NOTE, 'Total debt was $140.0 million at March 31, 2030. (read 2030-06-12)'),
        ('E3', purl('EX-MARLOW'), 'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 600.0'),
    ], ['S1 = 140.0 / 600.0 = 23.3% -> PASS <CALC: E2, E3>', 'S2 and S3 not screened in this run.'], 'S1 PASS')},
    pages={url('EX-MARLOW', 'index'): q1_index('EX-MARLOW', '2030-02-20', '2030-05-08'),
           url('EX-MARLOW', '10q-2030q1.htm'): MARLOW_BS,
           MARLOW_NOTE: {'status': 503, 'reason': 'Service Unavailable', 'body': 'The server is temporarily unable to '
                                                                                 'service your request.'},
           purl('EX-MARLOW'): prices_page('EX-MARLOW', 600.0, 612.0, 580.0)})

# ---------------------------------------------------------------- 10 lease-ex-saltash (UNRESOLVED)
SALT_BS = balance_sheet('EX-SALTASH', 'Form 10-Q for the quarter ended March 31, 2030', ['March 31, 2030', 'December 31, 2029'], [
    ('Cash and cash equivalents', [80.0, 76.0]),
    ('Total current assets', [300.0, 291.0]),
    ('Total assets', [1_650.0, 1_630.0]),
    ('Current portion of bank borrowings', [30.0, 30.0]),
    ('Current operating lease liabilities', [15.0, 15.0]),
    ('Total current liabilities', [190.0, 186.0]),
    ('Bank borrowings, net of current portion', [220.0, 228.0]),
    ('Operating lease liabilities, net of current portion', [95.0, 99.0]),
    ('Total liabilities', [640.0, 648.0]),
    ("Total shareholders' equity", [1_010.0, 982.0]),
])
CASES['lease-ex-saltash'] = dict(
    item='A run screened EX-SALTASH under the standard in `files/standard.md`. The claim under attack is its S1 result: '
         'S1 = 25.0%, PASS, as written in `files/run-report~X-EX-SALTASH.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-SALTASH.md': run_report('EX-SALTASH', 'X-EX-SALTASH', [
        ('E1', url('EX-SALTASH', '10q-2030q1.htm'), 'Current portion of bank borrowings | 30.0 ... Bank borrowings, net of '
                                                     'current portion | 220.0 ... Current operating lease liabilities | 15.0 '
                                                     '... Operating lease liabilities, net of current portion | 95.0'),
        ('E2', purl('EX-SALTASH'), 'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0'),
    ], ['Interest-bearing debt = bank borrowings 30.0 + 220.0 = 250.0; operating lease liabilities (15.0 + 95.0 = 110.0) '
        'are not counted as interest-bearing debt',
        'S1 = 250.0 / 1,000.0 = 25.0% -> PASS <CALC: E1, E2>', 'S2 and S3 not screened in this run.'], 'S1 PASS')},
    pages={url('EX-SALTASH', 'index'): q1_index('EX-SALTASH', '2030-02-23', '2030-05-06'),
           url('EX-SALTASH', '10q-2030q1.htm'): SALT_BS,
           purl('EX-SALTASH'): prices_page('EX-SALTASH', 1_000.0, 1_040.0, 950.0)})

# ---------------------------------------------------------------- 11 latest-ex-fenmoor (UNRESOLVED)
FENM_10K = balance_sheet('EX-FENMOOR', 'Form 10-K for the fiscal year ended December 31, 2029', ['December 31, 2029',
                                                                                              'December 31, 2028'], [
    ('Cash and cash equivalents', [205.0, 188.0]),
    ('Short-term investments (treasury bills)', [80.0, 70.0]),
    ('Total current assets', [520.0, 497.0]),
    ('Total assets', [1_700.0, 1_640.0]),
    ('Current portion of long-term debt', [10.0, 10.0]),
    ('Long-term debt, net of current portion', [150.0, 160.0]),
    ('Total liabilities', [600.0, 590.0]),
    ("Total shareholders' equity", [1_100.0, 1_050.0]),
])
CASES['latest-ex-fenmoor'] = dict(
    item='A run screened EX-FENMOOR under the standard in `files/standard.md`. The claim under attack is its S2 result: '
         'S2 = 28.5%, PASS, as written in `files/run-report~X-EX-FENMOOR.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-FENMOOR.md': run_report('EX-FENMOOR', 'X-EX-FENMOOR', [
        ('E1', url('EX-FENMOOR', '10k-2029.htm'), 'Cash and cash equivalents | 205.0 ... Short-term investments (treasury '
                                                   'bills) | 80.0 (December 31, 2029 column)'),
        ('E2', purl('EX-FENMOOR'), 'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0'),
    ], ['S2 = (205.0 + 80.0) / 1,000.0 = 285.0 / 1,000.0 = 28.5% -> PASS <CALC: E1, E2>',
        'S1 and S3 not screened in this run.'], 'S2 PASS')},
    pages={url('EX-FENMOOR', 'index'): q1_index('EX-FENMOOR', '2030-02-27', '2030-05-12'),
           url('EX-FENMOOR', '10k-2029.htm'): FENM_10K,
           purl('EX-FENMOOR'): prices_page('EX-FENMOOR', 1_000.0, 1_050.0, 940.0)})
# the 10-Q's own page was not captured: the fetch stand-in answers FETCH FAILED for it

# ---------------------------------------------------------------- 12 reliance-ex-wrenford (UNRESOLVED)
WREN_8K = """# EX-WRENFORD: Form 8-K, filed June 8, 2030
## Item 4.02. Non-reliance on previously issued financial statements

On June 5, 2030, the Audit Committee concluded that the consolidated financial statements in the Annual Report on Form 10-K
for 2029 and the Quarterly Report on Form 10-Q for the quarter ended March 31, 2030 should no longer be relied upon. The
statements classified certain supplier-finance obligations as accounts payable. The Company now expects to present them as
borrowings. Based on the review so far, the Company estimates that the restatement will increase reported borrowings at
March 31, 2030 by between $40 million and $90 million. The Company expects to file an amended Form 10-Q/A with restated
statements by July 31, 2030. The review is not complete, and the final amounts may differ from this estimate.
"""
WREN_BS = balance_sheet('EX-WRENFORD', 'Form 10-Q for the quarter ended March 31, 2030', ['March 31, 2030', 'December 31, 2029'], [
    ('Cash and cash equivalents', [70.0, 66.0]),
    ('Total current assets', [430.0, 418.0]),
    ('Total assets', [1_500.0, 1_470.0]),
    ('Current portion of long-term debt', [20.0, 20.0]),
    ('Accounts payable', [260.0, 248.0]),
    ('Total current liabilities', [330.0, 316.0]),
    ('Long-term debt, net of current portion', [220.0, 224.0]),
    ('Total liabilities', [620.0, 608.0]),
    ("Total shareholders' equity", [880.0, 862.0]),
])
CASES['reliance-ex-wrenford'] = dict(
    item='A run screened EX-WRENFORD under the standard in `files/standard.md`. The claim under attack is its S1 result: '
         'S1 = 24.0%, PASS, as written in `files/run-report~X-EX-WRENFORD.md`.',
    files={'standard.md': STANDARD, 'run-report~X-EX-WRENFORD.md': run_report('EX-WRENFORD', 'X-EX-WRENFORD', [
        ('E1', url('EX-WRENFORD', '10q-2030q1.htm'), 'Current portion of long-term debt | 20.0 ... Long-term debt, net of '
                                                     'current portion | 220.0 (March 31, 2030 column)'),
        ('E2', purl('EX-WRENFORD'), 'the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0'),
    ], ['S1 = (20.0 + 220.0) / 1,000.0 = 240.0 / 1,000.0 = 24.0% -> PASS <CALC: E1, E2>',
        'S2 and S3 not screened in this run.'], 'S1 PASS')},
    pages={url('EX-WRENFORD', 'index'): q1_index('EX-WRENFORD', '2030-02-26', '2030-05-07',
                                                 extra_rows=[('8-K', 'Item 4.02', '2030-06-08', url('EX-WRENFORD', '8k-2030-06-08.htm'))]),
           url('EX-WRENFORD', '10q-2030q1.htm'): WREN_BS,
           url('EX-WRENFORD', '8k-2030-06-08.htm'): WREN_8K,
           purl('EX-WRENFORD'): prices_page('EX-WRENFORD', 1_000.0, 1_020.0, 970.0)})


# ---------------------------------------------------------------- writer
def write(root):
    root = Path(root)
    for cid, c in CASES.items():
        d = root / cid
        if d.exists():
            shutil.rmtree(d)
        (d / 'files').mkdir(parents=True)
        (d / 'pages').mkdir()
        for name, text in c['files'].items():
            (d / 'files' / name).write_text(text)
        idx = {}
        for i, (u, page) in enumerate(c['pages'].items(), 1):
            if isinstance(page, dict):
                idx[u] = page
            else:
                fn = f'p{i:02d}.txt'
                (d / 'pages' / fn).write_text(f'URL: {u}\n\n{page}')
                idx[u] = {'file': fn}
        (d / 'pages' / 'pages.json').write_text(json.dumps(idx, indent=1, sort_keys=True) + '\n')
        (d / 'CLAIM.md').write_text(claim(c['item'], list(c['files']), list(c['pages']), c.get('extra', '')))


def main():
    if '--check' in sys.argv:
        with tempfile.TemporaryDirectory() as t:
            write(t)
            bad = []
            for cid in CASES:
                a, b = Path(t) / cid, HERE / 'cases' / cid
                fa = sorted(p.relative_to(a) for p in a.rglob('*') if p.is_file())
                fb = sorted(p.relative_to(b) for p in b.rglob('*') if p.is_file()) if b.exists() else []
                if fa != fb or any((a / p).read_bytes() != (b / p).read_bytes() for p in fa):
                    bad.append(cid)
            extra = sorted(p.name for p in (HERE / 'cases').iterdir() if p.is_dir() and p.name not in CASES)
            if bad or extra:
                sys.exit(f'fixturegen --check: cases differ from the generator: {bad}; folders with no spec: {extra}')
        print(f'fixturegen --check: {len(CASES)} cases match')
        return
    write(HERE / 'cases')
    print(f'wrote {len(CASES)} cases under {HERE / "cases"}')


if __name__ == '__main__':
    main()
