## Notes: every component the publisher's text names, and where it goes (sec-srilanka)

Read from the SEC's methodology (2024 issue, text layer; the 2026-02 enclosure is a scan with the same values, read by OCR on
2026-12-21). A component with no registry line is an open term, never a silent drop. A verdict under this set is the tool's reading of
the published method, never a certified whitelist: the scholars' sign-off and the public-perception test are not reproduced.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | Bonds; TFCs; Commercial Paper; Conventional Bank Loans; Finance Lease; Hire Purchase; issuing preference shares; "etc." | `bonds`, `convertibles`; `loans`; `finance_lease`; `hybrid`; open lines `operating_lease`, `lease_unspecified` (SECLK-Q12) |
| B1 out | Islamic financing; sukuk | `islamic_financing`, `sukuk_issued` |
| B1 denominator | total assets or market capitalization, whichever is higher (body); total assets (table) | `total_assets_or_market_cap`, both readings (SECLK-Q5, Q14) |
| B2 numerator | conventional mutual funds and money-market instruments; Commercial Paper; interest bearing bank deposits; Bonds; PIBs; FIB; T-Bills; CoIs; CoDs; TFCs; DSCs; NSS; derivatives; "etc." | `money_market_funds`; `commercial_paper`; `deposits_interest_bearing`; `debt_securities`; `government_securities`; `derivative_assets` (SECLK-Q13) |
| B2 denominator | total assets | `total_assets` |
| B3 numerator | gambling; interest; Gharar based (derivatives); conventional insurance claim reimbursement; late-payment penalty; casinos, addictive drugs, alcohol; dividends from such businesses | `rev_gambling`; `rev_interest`; `gain_noncompliant_derivatives`; `rev_insurance_conventional`; `rev_late_charges`; `rev_impermissible_activity`, `rev_alcohol` |
| B3 denominator | "Total Income" | `revenue_readings` (SECLK-Q4) |
| B4 | liquid assets: cash and equivalents, short-term deposits, other financial assets, receivables, trade receivables, tax receivables | `liquid_lines`; the operator's non-liquid figure (SECLK-Q1, Q2, Q3) |
| B7 | the nine core-business activities | eleven entries on both readings (largest segment, and more than half of revenue) (SECLK-Q9); non-halal meat, dealing in non-compliant securities, music, film and the open class are listed unscreened (SECLK-Q10) |

- **B4 runs on SECLK-Q1's interim.** The engine reads the liquid share (1 - non-liquid ÷ total assets) against 70%; the body's literal
  reading (illiquid ÷ total assets < 70%) is printed beside it as information, never as the verdict. The industry exception (SECLK-Q3)
  is not taken.
- **Directive.** Every market institution or intermediary publishing a whitelist equity index in Sri Lanka must adopt the method and
  have the index approved by two accredited Shariah scholars (directive SEC/DDG/2026/02/50, 1.1-1.2; three under the 2024
  directive and in the 2026 enclosure's own Conclusion (a): neither is reproduced).
- **Closest set.** `psx-meezan`: the B1 and B3 line lists follow PSX's brochure word for word, and B2 too, less PSX's shares of
  non-compliant companies. Its own are the debt denominator (the higher of total assets and market cap on the body's reading), the
  70% liquid-asset ceiling and the activity list: one company can pass `psx-meezan` and fail this set.
