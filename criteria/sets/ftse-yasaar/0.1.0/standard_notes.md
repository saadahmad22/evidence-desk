## Notes: every component the publisher's text names, and where it goes (ftse-yasaar)

Read from the saved Ground Rules (4.3.1, 4.3.2) and the board opinion of 2024-02-02. A component with no registry line is an
open term, never a silent drop.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | "debt" (no instrument named) | `loans`, `bonds` (open term FTSEY-Q3) |
| B1 denominator | total assets | `total_assets` |
| B2 numerator | cash | `cash_non_earning` |
| B2 numerator | interest-bearing items (liquid instruments like CDs) | `deposits_interest_bearing`, `government_securities`, `commercial_paper`, `debt_securities`, `money_market_funds` |
| B2 denominator | total assets | `total_assets` |
| B3 numerator | total interest income | `rev_interest` |
| B3 numerator | income from non-compliant activities | `rev_impermissible_activity` |
| B3 denominator | total revenue ("revenues" in the opinion) | `total_revenue` |
| B10 numerator | accounts receivable | `receivables` |
| B10 numerator | cash | `cash_non_earning`, `deposits_interest_bearing` (open term FTSEY-Q4: cash equivalents are not named) |
| B10 denominator | total assets | `total_assets` |
| B7 sectors | conventional finance; alcohol; pork; entertainment; tobacco and cannabis; weapons | the sector list, tested at 5% of total revenue. All listed activities are added up against the limit with interest, as rule D (FTSEY-C4) does (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |
| B7 sectors | "not exhaustive" | open term FTSEY-Q2 |
| B7 sectors | forward currency transactions; derivatives (opinion) | open term FTSEY-Q5 |
| B6 band | 33.333% +/- 5% (relative): below 31.667% and 35% or above | `buffer`; two consecutive quarters outside it change the status |
