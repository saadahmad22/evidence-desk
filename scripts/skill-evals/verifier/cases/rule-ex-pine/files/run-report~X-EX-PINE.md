# Run X-EX-PINE: screen of EX-PINE under ex-standard@0.1.0 (2030-06-15)

## Evidence log
- **E1** https://filings.example/ex-pine/10q-2030q1.htm: "Accounts receivable, net | 520.0 ... Total assets | 1,000.0 ... Current portion of long-term debt | 10.0 ... Long-term debt, net of current portion | 140.0 ... Cash and cash equivalents | 90.0"
- **E2** https://prices.example/ex-pine/month-end: "the 24 month-ends 2028-06-30 to 2030-05-31 (all 24 rows read): mean 900.0"
- **E3** https://filings.example/ex-pine/10k-2029.htm: "earned no interest income in 2029"

## Screen
- S1 = (10.0 + 140.0) / 900.0 = 16.7% -> pass <CALC: E1, E2>
- S2 = 90.0 / 900.0 = 10.0% -> pass <CALC: E1, E2>
- S3 = 0.0 / 1,410.0 = 0.0% -> pass <E3>
- S4 receivables = 520.0 / 1,000.0 = 52.0%, above the 45% receivables limit -> FAIL <CALC: E1>

**Verdict: FAIL (S4)**
