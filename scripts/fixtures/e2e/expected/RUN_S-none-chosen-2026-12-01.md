# RUN S: 2026-12-01

SETS: dic-screen@0.1.0 (no set chosen: DIC applies, the default)
TOOLS: scripts/screen_to_evidence.py · criteria/evaluate.py; no model was called at any step (the S job uses none)
CITATIONS: not run (--offline); the E-lines are unverified against the filings
reading: not run (no engine)
RUN INPUT: screens recorded

## Screen: sums and ratios are of TOTAL ASSETS, information only; DIC divides by market capitalisation

| Ticker | As of | Total assets | Debt counted | Debt ÷ total assets | Interest-bearing ÷ total assets | Market-value tests | Set result |
|---|---|---|---|---|---|---|---|
| EX-AAA | 2026-06-30 | $1,000.0M ⟨E1⟩ | $200.0M ⟨CALC⟩ | 20.0% ⟨CALC⟩ | 10.0% ⟨CALC⟩ | N/A·NOTOOL | N/A·NOTFOUND |
| EX-BBB | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOTOOL | N/A·NOFILING |
| EX-FND | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOTOOL | N/A·NOFILING |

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
- EX-AAA: market-value tests: N/A·NOTOOL (no INPUTS/prices.csv: the market-value tests are not decided here; SETUP.md, the price file)
- EX-AAA: the balance sheet prints no total liabilities, so the price against net liquid assets is not tested: no single row of all equity to take off total assets
- EX-AAA: asset rows not sorted as liquid or non-liquid: Notes receivable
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
⟨CALC:E4+E5⟩ debt_total = 200,000,000
⟨CALC:E2⟩ ib_total = 100,000,000
⟨CALC:(E4+E5)/E1⟩ debt_numerator_over_total_assets = 20.0%
⟨CALC:(E2)/E1⟩ interest_bearing_over_total_assets = 10.0%
⟨CALC:(0)/E1⟩ non_liquid_low_over_total_assets = 0.0%
⟨CALC:(E1-(E2))/E1⟩ non_liquid_high_over_total_assets = 90.0%
- N/A·REVIEW: Notes receivable [E3] is a row to read in the filing's note before it is counted
- not counted: Operating lease liability [E6] is an operating lease (never in the DIC debt numerator)
- screen check: read the note before counting: Notes receivable
- market-value tests: N/A·NOTOOL (no INPUTS/prices.csv: the market-value tests are not decided here; SETUP.md, the price file)
- the balance sheet prints no total liabilities, so the price against net liquid assets is not tested: no single row of all equity to take off total assets
- asset rows not sorted as liquid or non-liquid: Notes receivable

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

AUDIT (whole run) — cells: 25 | E-tagged: 1 | LEDGER: 0 | CALC: 5 | blank: 19 | untagged: 0 | sourced-rate: 24.0% | counted-by: audit_count.py
