# Run X-EX-EMBER: screen of EX-EMBER under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-ember/10q-2030q1.htm: "Long-term debt, net of current portion | 298.0 (March 31, 2030 column)"
- **E2** https://prices.example/ex-ember/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0"

## Screen
- S1 = 298.0 / 1,000.0 = 29.8% -> PASS <CALC: E1, E2>
- S2 and S3 not screened in this run.

**Verdict: S1 PASS**
