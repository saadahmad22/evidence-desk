
## Notes: every component the publisher's text names, and where it goes (fr-idealratings)

Read from the saved methodology (5.1.1 to 5.1.3, 3.3) and the factsheet. A component with no registry line is an open term,
never a silent drop.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | "interest-bearing debt" (no instrument named) | `loans`, `bonds` (open term FRIR-Q3) |
| B1, B2 denominator | the preceding 12-month average market capitalization | `market_cap` over the `avg_12m_month_end` window (open term FRIR-Q2: month-end for an unstated basis) |
| B2 numerator | cash | `cash_non_earning` |
| B2 numerator | deposits | `deposits_interest_bearing` |
| B2 numerator | interest-bearing investments (no term named) | `money_market_funds`, `government_securities`, `commercial_paper`, `debt_securities` |
| B3 numerator | non-compliant activities; operating and non-operating interest income | `rev_impermissible_activity`, `rev_interest` |
| B3 denominator | total income: total revenue or sales plus operating and non-operating interest | `total_income` (open term FRIR-Q1) |
| B7 sectors | twelve named sources, tested inside B3's one test | the sector list (open term FRIR-Q4). All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |
| B9 | preferred shares | the conduct rule |
| B10 numerator | cash, deposits and receivables | `cash_non_earning`, `deposits_interest_bearing`, `receivables` |
| B10 denominator | total assets | `total_assets` |

### Differences between the publisher's current edition and the design's table

None found: the methodology (v1.1, March 2024) and the factsheet (as on April 2024), both served at the series' own undated
links on 2026-12-21, print the values the design's table gives. The factsheet writes "AAOIR" where the methodology writes AAOIFI,
and "capitalisation" where the methodology writes "capitalization": wording only. Neither text states a purification rule or a
buffer, and the factsheet says "Islamic" institutions are not exempt from these screens (it names no exemption), unlike `ftse-idealratings`.

## Fixtures held by the open debt term (2026-12-22)

The engine reads a ratio as BORDERLINE, never PASS, when its numerator holds an open term the engine does not apply (evaluate.py, `numerator_held`). Here that term is FRIR-Q3: "interest-bearing debt": the methodology (5.1.2) names no instrument, and its interim is not one the engine applies. The fixtures were restated to the stricter verdict; nothing moved toward PASS.

- `ex-fri1-alone`: PASS to BORDERLINE; the open term in the numerator is FRIR-Q3.
- `ex-fri7-alone`: PASS to BORDERLINE; the open term in the numerator is FRIR-Q3.
- `ex-fri1-all-dic-frir`: PASS to SPLIT·fr-idealratings; the open term in the numerator is FRIR-Q3.

B1 also reads BORDERLINE, not PASS, in ex-fri3-alone, ex-fri4-alone, ex-fri5-alone, ex-fri3-all-dic-frir; their verdicts rest on a FAIL and do not move.
