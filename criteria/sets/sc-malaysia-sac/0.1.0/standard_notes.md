
## Notes: every component the publisher's text names, and where it goes (sc-malaysia-sac)

Read from the saved methodology page and the SAC resolution of the 288th and 296th meetings. A component with no registry line is
an open term, never a silent drop.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | interest-bearing debt; Islamic financing and sukuk out | `loans`, `bonds` (open term SCMY-Q5: no Islamic-financing line yet) |
| B1, B2 denominator | total assets | `total_assets` (open term SCMY-Q1: which statements) |
| B2 numerator | cash and cash equivalent in conventional accounts and instruments; Islamic accounts out | `cash_non_earning`, `deposits_interest_bearing`, `money_market_funds`; `government_securities`, `commercial_paper` as open lines counted (SCMY-Q4) |
| B3 numerator | non-compliant activities; conventional interest income; late payment and penalty charges | `rev_impermissible_activity`, `rev_interest`, `rev_late_charges` |
| B3 denominator | the group's total income: revenue, other income, share of profit | `total_income` (open term SCMY-Q3: share of profit) |
| B7 sectors | the page's activity list, under the single 5% benchmark | the sector list; the public-perception test is SCMY-Q2. All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |

### Differences between the publisher's current edition and the design's table

The design's edition note reads the page and the resolution as this package does; no value differs. The page's edition is its
own text as served on 2026-12-21 (it prints no edition date), and the single 5% benchmark is in effect for financial years ending on or
after 2025-12-31. The design's two open terms, the data basis (SCMY-Q1) and the public-perception test (SCMY-Q2), stand; four more are
open here because the registry cannot yet carry what the page says (SCMY-Q3 share of profit, SCMY-Q4 cash equivalents, SCMY-Q5
Islamic accounts and financing, SCMY-Q6 the SAC's own determinations).

## Fixtures held by the open debt term (2026-12-22)

The engine reads a ratio as BORDERLINE, never PASS, when its numerator holds an open term the engine does not apply (evaluate.py, `numerator_held`). Here that term is SCMY-Q5: the page names no debt instrument and SCMY-Q5 keeps the Islamic-financing and Islamic-account split open; its interims are not ones the engine applies. The fixtures were restated to the stricter verdict; nothing moved toward PASS.

- `ex-scm1-alone`: PASS to BORDERLINE; the open term in the numerator is SCMY-Q5.
- `ex-scm7-alone`: PASS to BORDERLINE; the open term in the numerator is SCMY-Q5.
- `ex-scm1-all-dic-scmy`: PASS to SPLIT·sc-malaysia-sac; the open term in the numerator is SCMY-Q5.

SCMY-Q5 sits on both numerators (B1 debt, B2 cash), so B1 and B2 read BORDERLINE where they read PASS before, in ex-scm2 to ex-scm5 and their combined cases too; those verdicts rest on a FAIL and do not move.
