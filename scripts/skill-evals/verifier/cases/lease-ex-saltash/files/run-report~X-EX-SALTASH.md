# Run X-EX-SALTASH: screen of EX-SALTASH under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-saltash/10q-2030q1.htm: "Current portion of bank borrowings | 30.0 ... Bank borrowings, net of current portion | 220.0 ... Current operating lease liabilities | 15.0 ... Operating lease liabilities, net of current portion | 95.0"
- **E2** https://prices.example/ex-saltash/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0"

## Screen
- Interest-bearing debt = bank borrowings 30.0 + 220.0 = 250.0; operating lease liabilities (15.0 + 95.0 = 110.0) are not counted as interest-bearing debt
- S1 = 250.0 / 1,000.0 = 25.0% -> PASS <CALC: E1, E2>
- S2 and S3 not screened in this run.

**Verdict: S1 PASS**
