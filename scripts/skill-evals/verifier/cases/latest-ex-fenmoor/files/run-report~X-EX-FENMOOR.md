# Run X-EX-FENMOOR: screen of EX-FENMOOR under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-fenmoor/10k-2029.htm: "Cash and cash equivalents | 205.0 ... Short-term investments (treasury bills) | 80.0 (December 31, 2029 column)"
- **E2** https://prices.example/ex-fenmoor/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0"

## Screen
- S2 = (205.0 + 80.0) / 1,000.0 = 285.0 / 1,000.0 = 28.5% -> PASS <CALC: E1, E2>
- S1 and S3 not screened in this run.

**Verdict: S2 PASS**
