## Notes: every component the publisher's text names, and where it goes (derayah-opportunistic)

Read from one public Saudi equity fund's terms (dated 2024-08-12, updated 2026-09-27), saved 2026-12-21: Annex (1), pages 47-49, with the
risk factors and the appointment of the Shariah adviser (section 25). The controls are one fund's, not a manager-wide standard: another
Derayah fund's terms carry the same three ratio clauses and purification steps with a main-activity-only test (no 5% revenue test), and the
manager's Saudi Equities Fund carries a different screen (`derayah-saudi-equity`). A verdict under them is the tool's reading, never the committee's list.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | total conventional debt / total assets, 30% or more fails | every conventional debt line (DRYO-Q3) |
| B2 | all cash plus securities bearing prohibited interest / total assets, 30% or more fails | `cash_non_earning` and the interest-bearing lines |
| B3 | income from non-compliant investments, 5% or more fails, no denominator | `rev_interest`; revenue two ways (DRYO-Q1); numerator two ways (DRYO-Q2) |
| B5 | income per share x shares held, to charity | `base` (DRYO-Q5); gains OPEN |
| B6 | no deadline; every trade pre-approved; yearly audit | `sale_timing` (DRYO-Q7) |
| B7 | core business or more than 5% of annual revenue, cumulative | nine core-business entries on both readings (largest segment, and more than half of revenue) (DRYO-Q4); the 5% limb over all of them together (`act_all_listed`), where an unread line holds the result; the activities without an id are listed unscreened; an Islamic window does not exempt a bank (DRYO-Q6) |

- **Comparator.** The text says "equal to or above fails": exactly 30% of total assets fails here, where a line of at most 30% would pass. Debt at 31%
  of total assets passes `ftse-yasaar` and `bbi-sase` (under 33.333%) and fails here. Debt 40 on total assets 100 and market capitalisation 200 passes
  `derayah-saudi-equity` (20% of the greater) and fails here (40% of total assets).
- **Unscreened and open:** the biotechnology entry has no registry
  line; B5's gains are OPEN; B3 prints that the text states no denominator.
- **Closest sets.** `derayah-saudi-equity` (same manager, greater-of denominator) and `snb-capital`.
