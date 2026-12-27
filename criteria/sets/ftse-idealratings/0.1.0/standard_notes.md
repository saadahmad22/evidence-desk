
## Notes: every component the publisher's text names, and where it goes (ftse-idealratings)

Read from the saved Ground Rules (4.3, 4.4, 5, 6) and the Screening guide (2.1, 2.2, 3). A component with no registry line is an
open term, never a silent drop.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 numerator | "total conventional debt" (no instrument named) | `loans`, `bonds` (open term FTSEIR-Q4) |
| B1 denominator | the 24-month average daily market cap, or total assets where that average is below them | `larger_of_market_cap_and_total_assets` over the registry's `avg_24m_month_end` window (open term FTSEIR-Q3: month-end for daily) |
| B2 numerator | cash | `cash_non_earning` |
| B2 numerator | short-term interest-bearing securities | `deposits_interest_bearing`, `money_market_funds`, `commercial_paper`; `government_securities` and `debt_securities` have no term split, so they are open lines counted (FTSEIR-Q6) |
| B3 numerator | conventional interest income | `rev_interest` |
| B3 numerator | income from any non-compliant activity | `rev_impermissible_activity`, every B7 sector's revenue line, `rev_late_charges`, `fx_forward_income`, `gain_noncompliant_derivatives`, `income_other_unexplained` |
| B3 denominator | "total income" (undefined) | `revenue_readings`: total revenue, and total revenue plus other income, decided only where both agree (open term FTSEIR-Q1) |
| B7 sectors | twelve activities, cumulatively over 5% of total revenue | the sector list (4.3.1); the exemption for Islamic financial institutions is FTSEIR-Q2. All listed activities are added up against the limit (`act_all_listed`); an unread line holds the result, and what has no revenue line is listed unscreened |
| B9 | fixed-income preferred shares; trust units | the conduct rules |
| REIT branch | the guide's section 3 | not a block: FTSEIR-Q5 (below) |

### The REIT branch (guide section 3), recorded and not applied

The guide screens a REIT by its tenants and its assets' value, not by the equity rules. Until the registry has an `applies_to` field,
a REIT is reported not screened by these blocks. Its rules: B1, interest-bearing debt at most 33% of the assets' market value as
independently valued and reported (book value where no market value is available or market value is below book; enterprise value for
US, Canadian and Japanese REITs, 3.2.1, FTSEIR-C27); B3, two tests, tenants' non-compliant income at most 5% of the REIT's total income and
interest income from conventional investments at most 5% of its net income (3.1, FTSEIR-C28); B2 and B10, no test; B9, no fixed-income preferred shares (3.2.2);
B7, a tenant list narrower on defence (military aerospace and weapons of mass destruction) and wider on stem-cell operations, intended abortion,
donation-based fertility and surrogacy (3.1.1 to 3.1.10).

### Differences between the publisher's current edition and the design's table

None found: v1.7 (July 2026) and guide v1.4 (March 2026) read as the design's table prints them. The design's B1 denominator, "the larger of the
24-month average daily market cap and total assets", is now a registry denominator; the window is month-end, not daily (FTSEIR-Q3).

## Fixtures held by the open debt term (2026-12-22)

The engine reads a ratio as BORDERLINE, never PASS, when its numerator holds an open term the engine does not apply (evaluate.py, `numerator_held`). Here that term is FTSEIR-Q4: "total conventional debt": the texts name no instrument, and its interim is not one the engine applies. The fixtures were restated to the stricter verdict; nothing moved toward PASS.

- `ex-fir1-alone`: PASS to BORDERLINE; the open term in the numerator is FTSEIR-Q4.
- `ex-fir3-alone`: PASS to BORDERLINE; the open term in the numerator is FTSEIR-Q4.
- `ex-fir7-alone`: PASS to BORDERLINE; the open term in the numerator is FTSEIR-Q4.
- `ex-fir3-all-dic-ftseir`: SPLIT·dic-screen to SPLIT·dic-screen,ftse-idealratings; the open term in the numerator is FTSEIR-Q4.

B1 also reads BORDERLINE in ex-fir4-alone, ex-fir5-alone, ex-fir4-all-dic-ftseir; their verdicts rest on a FAIL and do not move.
