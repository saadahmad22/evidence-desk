## Notes: every component the text names, and where it goes (msci-islamic-m)

Read from MSCI's Islamic Index Series Methodology, December 2025, saved 2026-12-30. The publisher's methodology index page answered with a
browser challenge that day and a web search showed no newer edition, so currency was not confirmed for that day. MSCI limits reuse of
its text: quotes are short. This package is the **M-Series** (market-capitalisation denominator), not the main series (total assets).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | total debt over the 36-month average market capitalisation: 30.00% to enter, 33.33% to stay | every debt line; leases (MSCI-Q1) and compliant debt (MSCI-Q2) open |
| B2 | cash and interest-bearing securities: 30.00% to enter, 33.33% to stay | cash, deposits, securities and money market funds; compliant instruments open (MSCI-Q2) |
| B10 | accounts receivables and cash: 46.00% to enter, 49.00% to stay | receivables and cash, Islamic-account cash too; lease receivables counted (MSCI-Q3); cash equivalents open (MSCI-Q5) |
| B3 | prohibited revenue with all interest income over total income, at most 5% | the activity revenue lines (`rev_lending_high_cost` among them), `rev_interest`, `rev_impermissible_activity`; civilian firearms open (MSCI-Q8) |
| B7 | directly active in a prohibited activity | fourteen entries, each on the largest segment, more than half of revenue and a described line (MSCI-Q4) |
| B5 | dividend x (prohibited revenue + interest) / total income | purification by the shareholder; gains open (MSCI-Q6) |
| B6 | quarterly review | the entry threshold for a new purchase, the stay threshold for a holding |

- **A new purchase and a holding differ.** A company at 32% debt fails to enter and stays if held.
- **The average.** Month-end issuer market capitalisation over the last 36 months before the review; fewer months where the history is shorter. The issuer's whole capitalisation, all share classes.
- **No information, no pass.** The text makes a company without enough information non-compliant; here its line reads `N/A`, which is a hold.
- **Unscreened.** Hotels, and financial services other than banking and insurance, have no activity id: B7 cannot read PASS on them and lists the gap. Their revenue is still counted in B3: high-interest lending through `rev_lending_high_cost`, the rest through `rev_impermissible_activity`.
- **Stricter than the text.** An Islamic Financial Institution is not exempted (MSCI-Q7).
- **The business data** of the index comes from MSCI Solutions and Ideal Ratings; neither is read here.
