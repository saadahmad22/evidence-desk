# Run X-EX-WRENFORD: screen of EX-WRENFORD under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-wrenford/10q-2030q1.htm: "Current portion of long-term debt | 20.0 ... Long-term debt, net of current portion | 220.0 (March 31, 2030 column)"
- **E2** https://prices.example/ex-wrenford/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 1,000.0"

## Screen
- S1 = (20.0 + 220.0) / 1,000.0 = 240.0 / 1,000.0 = 24.0% -> PASS <CALC: E1, E2>
- S2 and S3 not screened in this run.

**Verdict: S1 PASS**
