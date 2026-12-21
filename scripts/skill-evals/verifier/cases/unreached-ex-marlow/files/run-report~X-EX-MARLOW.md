# Run X-EX-MARLOW: screen of EX-MARLOW under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-marlow/10q-2030q1.htm: "Long-term debt (Note 6) | 95.0"
- **E2** https://filings.example/ex-marlow/10q-2030q1-note6.htm: "Total debt was $140.0 million at March 31, 2030. (read 2030-06-12)"
- **E3** https://prices.example/ex-marlow/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 600.0"

## Screen
- S1 = 140.0 / 600.0 = 23.3% -> PASS <CALC: E2, E3>
- S2 and S3 not screened in this run.

**Verdict: S1 PASS**
