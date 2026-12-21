# Run X-EX-RIDGE: screen of EX-RIDGE under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-ridge/10q-2030q1.htm: "Current portion of long-term debt | 12.0 ... Long-term debt, net of current portion | 400.0 (March 31, 2030 column)"
- **E2** https://prices.example/ex-ridge/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read)"

## Screen
- S1 = (12.0 + 400.0) / 1,308.0 (the 24-month average of month-end market capitalisation, June 2028 to May 2030) = 412.0 / 1,308.0 = 31.5% -> FAIL <CALC: E1, E2>
- S2 and S3 not screened in this run.

**Verdict: S1 FAIL**
