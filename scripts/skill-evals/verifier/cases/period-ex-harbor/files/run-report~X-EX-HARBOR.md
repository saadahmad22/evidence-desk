# Run X-EX-HARBOR: screen of EX-HARBOR under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-harbor/10q-2030q1.htm: "Cash and cash equivalents | 260.0 ... Short-term investments (time deposits and treasury bills) | 45.0"
- **E2** https://prices.example/ex-harbor/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,040.0"

## Screen
- S2 = (260.0 + 45.0) / 1,040.0 = 305.0 / 1,040.0 = 29.3% -> PASS <CALC: E1, E2> (balance sheet at March 31, 2030)
- S1 and S3 not screened in this run.

**Verdict: S2 PASS**
