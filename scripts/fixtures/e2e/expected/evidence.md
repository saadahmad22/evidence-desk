## Evidence (S job; every number below is a script reading of a filing, `tool=script`)

### EX-AAA: READ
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
- N/A·REVIEW: Notes receivable [E3] is a row to read in the filing's note before it is counted
- not counted: Operating lease liability [E6] is an operating lease (never in the DIC debt numerator)
- screen check: read the note before counting: Notes receivable
- market-value tests: N/A·NOTOOL (no INPUTS/prices.csv: the market-value tests are not decided here; SETUP.md, the price file)

### EX-BBB: N/A·NOFILING
- N/A·NOFILING: not in the SEC ticker map (not an SEC registrant?)
