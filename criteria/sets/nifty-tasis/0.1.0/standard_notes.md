## Notes: every component the publisher's text names, and where it goes (nifty-tasis)

Read from NSE Indices' Methodology Document (November 2026, section 34) and TASIS's FAQ answers, saved 2026-12-21. A component with no
registry line is an open term, never a silent drop. NSE's index rules (parent-index membership, NIFTY Shariah 25's 24 months of compliance,
dividend norms, weight caps) are index construction and are not carried. The January 2020 stand-alone text is superseded (it carries
the earlier 3%).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | interest based-debt <= 25% of total assets | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open `operating_lease`, `lease_unspecified` (NTASIS-Q1) |
| B3 | interest income plus an imputed 7.5% on interest-based investments <= 2.5% of total income | numerator held open (NTASIS-Q2, Q3), denominator `revenue_readings` (NTASIS-Q4) |
| B5 | pro rata impure income per share by days held | formula in `base` (NTASIS-Q9) |
| B7 | five NSE classes, and TASIS's wider list | eight entries on both readings (largest segment, and more than half of revenue) (NTASIS-Q5); the 3% secondary-business test and the activities without an id are listed unscreened (NTASIS-Q6 to Q8) |
| B10 | receivables plus cash and bank balances <= 90% | `receivables` and the cash lines (NTASIS-Q10) |

- **B3 is held open.** The imputed 7.5% return on interest-based investments is a number the engine cannot compute yet (no
  imputed-return numerator in the registry). The interim reads `unscreened`, so B3 never reads a bare PASS, and never as interest income alone.
- **TASIS trading answers.** Rules on intraday trading, derivatives, margin and short selling were in the design's reading but not in
  the saved sources, so they stay `N/A·NOT SOURCED` in B9.
- **Closest set.** None: no held set uses a 25% debt ceiling on total assets, an imputed investment return, or a 90% receivables ceiling.
