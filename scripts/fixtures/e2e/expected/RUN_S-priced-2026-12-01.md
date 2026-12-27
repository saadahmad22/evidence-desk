# RUN S: 2026-12-01

SETS: dic-screen@0.1.0
TOOLS: scripts/screen_to_evidence.py · criteria/evaluate.py · modules/input/prices-monthly/src/price_inputs.py; no model was called at any step (the S job uses none)
CITATIONS: not run (--offline); the E-lines are unverified against the filings
reading: not run (no engine)
RUN INPUT: screens recorded

## Screen: sums and ratios are of TOTAL ASSETS, information only; DIC divides by market capitalisation

| Ticker | As of | Total assets | Debt counted | Debt ÷ total assets | Interest-bearing ÷ total assets | Market-value tests | Set result |
|---|---|---|---|---|---|---|---|
| EX-AAA | 2026-06-30 | $1,000.0M ⟨E1⟩ | $200.0M ⟨CALC⟩ | 20.0% ⟨CALC⟩ | 10.0% ⟨CALC⟩ | see below | FAIL |
| EX-BBB | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOTOOL | N/A·NOFILING |
| EX-FND | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOTOOL | N/A·NOFILING |

## Market-value tests: market capitalisation at spot AND the 36-month average; both must pass

A close marked [U..] in the evidence is from your own INPUTS/prices.csv: it has no URL and is not verified.

| Ticker | Spot market cap | 36-month average | Debt ÷ market cap: spot; average (B1, limit 30%) | Interest-bearing ÷ market cap: spot; average (B2, limit 30%) | B1 debt | B2 interest-bearing |
|---|---|---|---|---|---|---|
| EX-AAA | $404.0M ⟨CALC⟩ | $400.0M ⟨CALC⟩ | 49.5% ⟨CALC⟩; 50.0% ⟨CALC⟩ | 24.8% ⟨CALC⟩ (with the rows to read 34.7% ⟨CALC⟩); 25.0% ⟨CALC⟩ (with the rows to read 35.0% ⟨CALC⟩) | FAIL | BORDERLINE |

- EX-AAA, B1 and B2: assumes no split since the share count of 2026-09-25, or shortly before it if that cover still prints the old count; a reverse split you did not list, down to 2-for-3, would make a FAIL read PASS

- EX-AAA: month ends read from the fund holding EX EXAMPLE (CUSIP EX0000001)

## Illiquid floor (B4): what the company owns that is not cash, debt securities or money owed to it

Rows that do not say what they are count once as liquid and once as non-liquid. A result is given only where both ways agree. "Price above net liquid assets" compares the market value with the liquid assets less all liabilities; where that is below zero, every price is above it, so no market value is needed.

| Ticker | Non-liquid ÷ total assets, lowest | highest | Floor (limit non-liquid ≥ 30%) | Price above net liquid assets |
|---|---|---|---|---|
| EX-AAA | 0.0% ⟨CALC⟩ | 90.0% ⟨CALC⟩ | N/A·REVIEW | N/A·NOTFOUND |

## What the companies do (B7)

- **Not read: EX-AAA.** The tests above look at statements only, so a bank or a brewer can pass them. Read the business before you rely on any PASS (SETUP.md, "what the company's business is").

## Gaps (each typed; nothing here is a number)
- EX-AAA: N/A·REVIEW: Notes receivable [E3] is a row to read in the filing's note before it is counted
- EX-AAA: not counted: Operating lease liability [E6] is an operating lease (never in the DIC debt numerator)
- EX-AAA: screen check: read the note before counting: Notes receivable
- EX-AAA: the balance sheet prints no total liabilities, so the price against net liquid assets is not tested: no single row of all equity to take off total assets
- EX-AAA: asset rows not sorted as liquid or non-liquid: Notes receivable
- EX-AAA: B2: the rows still to read change the result (PASS without them, FAIL with them): BORDERLINE. Read: Notes receivable
- EX-BBB: N/A·NOFILING: not in the SEC ticker map (not an SEC registrant?)
- EX-FND: N/A·NOFILING: no screen file for this ticker

## EVIDENCE LOG

**EX-AAA: READ**
[E1] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=https://filings.example.org/EX-AAA/R2.htm quote="Total assets 1,000,000" value=1000000000 subject=EX-AAA as_of=2026-06-30
[E2] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=https://filings.example.org/EX-AAA/R2.htm quote="Cash and cash equivalents 100,000" value=100000000 subject=EX-AAA as_of=2026-06-30
[E3] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=https://filings.example.org/EX-AAA/R2.htm quote="Notes receivable 40,000" value=40000000 subject=EX-AAA as_of=2026-06-30
[E4] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=https://filings.example.org/EX-AAA/R2.htm quote="Term loan 150,000" value=150000000 subject=EX-AAA as_of=2026-06-30
[E5] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=https://filings.example.org/EX-AAA/R2.htm quote="Senior notes 50,000" value=50000000 subject=EX-AAA as_of=2026-06-30
[E6] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=https://filings.example.org/EX-AAA/R2.htm quote="Operating lease liability 10,000" value=10000000 subject=EX-AAA as_of=2026-06-30
[E7] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2026-09-25','val':8000000" value=8000000 subject=EX-AAA as_of=2026-09-25
[E8] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000000/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2023-12-31
[E9] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2023-12-29','val':8000000" value=8000000 subject=EX-AAA as_of=2023-12-29
[E10] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000001/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-01-31
[E11] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000002/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-02-29
[E12] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000003/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-03-31
[E13] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000004/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-04-30
[E14] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2024-03-29','val':8000000" value=8000000 subject=EX-AAA as_of=2024-03-29
[E15] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000005/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-05-31
[E16] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000006/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-06-30
[E17] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2024-06-28','val':8000000" value=8000000 subject=EX-AAA as_of=2024-06-28
[E18] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000007/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-07-31
[E19] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000008/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-08-31
[E20] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000009/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-09-30
[E21] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2024-09-27','val':8000000" value=8000000 subject=EX-AAA as_of=2024-09-27
[E22] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000010/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-10-31
[E23] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000011/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-11-30
[E24] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000012/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2024-12-31
[E25] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2024-12-27','val':8000000" value=8000000 subject=EX-AAA as_of=2024-12-27
[E26] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000013/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-01-31
[E27] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000014/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-02-28
[E28] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000015/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-03-31
[E29] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2025-03-28','val':8000000" value=8000000 subject=EX-AAA as_of=2025-03-28
[E30] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000016/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-04-30
[E31] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000017/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-05-31
[E32] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000018/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-06-30
[E33] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2025-06-27','val':8000000" value=8000000 subject=EX-AAA as_of=2025-06-27
[E34] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000019/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-07-31
[E35] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000020/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-08-31
[E36] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000021/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-09-30
[E37] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2025-09-26','val':8000000" value=8000000 subject=EX-AAA as_of=2025-09-26
[E38] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000022/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-10-31
[E39] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000023/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-11-30
[E40] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000024/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2025-12-31
[E41] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2025-12-26','val':8000000" value=8000000 subject=EX-AAA as_of=2025-12-26
[E42] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000025/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-01-31
[E43] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000026/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-02-28
[E44] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000027/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-03-31
[E45] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2026-03-27','val':8000000" value=8000000 subject=EX-AAA as_of=2026-03-27
[E46] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000028/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-04-30
[E47] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000029/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-05-31
[E48] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000030/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-06-30
[E49] tool=script module=input.prices-monthly@0.1.2 kind=filing access=public url=https://data.sec.gov/api/xbrl/companyconcept/CIK0000000001/dei/EntityCommonStockSharesOutstanding.json quote="'end':'2026-06-26','val':8000000" value=8000000 subject=EX-AAA as_of=2026-06-26
[E50] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000031/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-07-31
[E51] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000032/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-08-31
[E52] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/36405/000000000026000033/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-09-30
[E53] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/904333/000000000026000034/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-10-31
[E54] tool=script module=input.prices-monthly@0.1.2 kind=price access=public url=https://www.sec.gov/Archives/edgar/data/819118/000000000026000035/primary_doc.xml quote="EX0000001 100.00 NS USD 5000.00" value=50.000000 subject=EX-AAA as_of=2026-11-30
[U1] tool=operator module=input.prices-monthly@0.1.2 kind=price access=private source=INPUTS/prices.csv:7 quote="EX-AAA,2026-11-30,50.5," value=50.5 subject=EX-AAA as_of=2026-11-30
⟨CALC:E4+E5⟩ debt_total = 200,000,000
⟨CALC:E2⟩ ib_total = 100,000,000
⟨CALC:(E4+E5)/E1⟩ debt_numerator_over_total_assets = 20.0%
⟨CALC:(E2)/E1⟩ interest_bearing_over_total_assets = 10.0%
⟨CALC:U1*E7⟩ mcap_spot_EX-AAA = 404,000,000
⟨CALC:(E8*E9+E10*E9+E11*E9+E12*E9+E13*E14+E15*E14+E16*E17+E18*E17+E19*E17+E20*E21+E22*E21+E23*E21+E24*E25+E26*E25+E27*E25+E28*E29+E30*E29+E31*E29+E32*E33+E34*E33+E35*E33+E36*E37+E38*E37+E39*E37+E40*E41+E42*E41+E43*E41+E44*E45+E46*E45+E47*E45+E48*E49+E50*E49+E51*E49+E52*E7+E53*E7+E54*E7)/36⟩ mcap_avg36_EX-AAA = 400,000,000
⟨CALC:(0)/E1⟩ non_liquid_low_over_total_assets = 0.0%
⟨CALC:(E1-(E2))/E1⟩ non_liquid_high_over_total_assets = 90.0%
- N/A·REVIEW: Notes receivable [E3] is a row to read in the filing's note before it is counted
- not counted: Operating lease liability [E6] is an operating lease (never in the DIC debt numerator)
- screen check: read the note before counting: Notes receivable
- the balance sheet prints no total liabilities, so the price against net liquid assets is not tested: no single row of all equity to take off total assets
- asset rows not sorted as liquid or non-liquid: Notes receivable
- B2: the rows still to read change the result (PASS without them, FAIL with them): BORDERLINE. Read: Notes receivable

**EX-BBB: N/A·NOFILING**
- N/A·NOFILING: not in the SEC ticker map (not an SEC registrant?)

**EX-FND: N/A·NOFILING**
- N/A·NOFILING: no screen file for this ticker

## Load the latest data?
These names' findings are older than the newest filing this run saw, or there is none:
- EX-AAA: finding dic-screen@0.1.0 of 2026-03-31; newest filing seen 2026-06-30
- EX-BBB: no finding under dic-screen@0.1.0 (N/A·NOFINDING)
- EX-FND: no finding under dic-screen@0.1.0 (N/A·NOFINDING)
Refreshing them means the research pass `standard` makes, on these names; no command runs it in a quick fork,
so taking it up means moving to `standard` (not built yet: TODO.md row 5).
Pros: the newer filings read; the verdict on current numbers; a finding that can be contributed back (core §5).
Cons: model tokens on the operator's own engine; time; a research pass instead of a reading.
Approximate tokens: N/A·NOT MEASURED (no measured run in this fork, and no published baseline)
Nothing has been run: the operator chooses whether to refresh.

AUDIT (whole run) — cells: 31 | E-tagged: 1 | LEDGER: 0 | CALC: 13 | blank: 17 | untagged: 0 | sourced-rate: 45.2% | counted-by: audit_count.py
