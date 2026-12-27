## Notes: every component the publisher's text names, and where it goes (almaqased)

Read from the Almaqased Center's 2026 report (paragraphs 1-25, pp. 2-11) saved 2026-12-21; the PDF is the design's (SAME). Its methodology page
and list page changed since the design: the page still serves the 2025 update with the same ratios, and the list's latest study is for 2025.
The quote gate keeps only a-z and 0-9, so it reads an Arabic quote by its digits and Latin words alone. Every Arabic quote here carries one,
and the Arabic itself was checked against the saved text by a script on 2026-12-21 (NFKC, marks dropped,
spaces and punctuation ignored). The pure-class definition (para 14) and the licence sentence (para 16) carry no digit and are not cited.

| Block | Component the text names | Goes to |
|---|---|---|
| Classes (para 14) | four: prohibited in activity; non-compliant; mixed; pure | printed on every line; ALMQ-Q1 |
| B1 | borrowing in a non-Shariah way, at most one third of total assets | `loans`, `bonds`, `convertibles`, `hybrid`; open leases and `derivative_liabilities` (ALMQ-Q5, Q6) |
| B2 | non-Shariah investments, at most one third | `deposits_interest_bearing`, `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities`; open `derivative_assets` |
| B3 | prohibited revenue at most 5% of total revenue | `rev_interest`, `rev_late_charges`, `rev_impermissible_activity`; open derivatives' gains (ALMQ-Q4) |
| B5 | fixed-rate purification | `base` (ALMQ-Q10) |
| B7 | main activity: conventional banks, commercial insurance | two entries on both readings (largest segment, and more than half of revenue) (ALMQ-Q7); an insurer recorded as cooperative is exempt (para 17); any other activity is listed unscreened; para 18 not taken (ALMQ-Q9) |

- **Not built, named open (an engine or registry need).** (1) The pure/mixed/non-compliant grading of para 14: the engine passes a block at one
  ceiling, so a mixed company reads as the ratio blocks read it and the class is printed in the notes. (2) `equity_investment_noncompliant`
  (the design's NEW B2 line) is not in the registry's closed line list, so holdings in prohibited-activity equities print `OPEN`. (3) B11, the
  centre's yearly list of Saudi companies, is not carried as a held list (it reaches no US filer). (4) The one-third ceiling is spelled
  ثلث in the text; `set_lint.py`'s NUM-QUOTE reads English number words only.
- **Applying it outside Saudi Arabia is the template's extension.** Nothing in the method limits it to Saudi companies.
