## Notes: every component the publisher's text names, and where it goes (ratings-intelligence)

Read from Ratings Intelligence's Shariah Screening Criteria For Equities page (its Shariah Screening Services page), saved 2026-12-21; the page
is byte-identical to the design's copy. It is the vendor's own text, not the S&P methodology that names it. The vendor's own history (five
Internet Archive captures: 2019 and 2021 leave interest out of the income test, 2025-01-16 to 2026-09-06 count it, the served text leaves it
out twice) is history only and no value rests on it. The page's Research Reports, sent by email after a name-and-email form, were not
reached (nothing was submitted).

**The two ceilings are not filled.** The page's HTML prints the leverage and cash ceilings inside markup that the citation check's
visible-text rule removes (a raw less-than sign opens a fake tag), so no quote of the visible text holds them and `check_package.py` refuses a
ceiling without one. B1 and B2 are therefore `not_sourced` with their numerators, lines and averaging quoted, and read N/A·NOT SOURCED in every
verdict, which fails closed. A tool fix in `scripts/verify_citations.py` `visible()` lets the saved HTML's own words be quoted.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | debt over the 36-month average market value of equity | numerator and averaging quoted; ceiling not filled (RI-Q1, RI-Q2) |
| B2 | cash plus interest-bearing securities, a closed sum of nine lines | quoted; ceiling not filled (RI-Q3) |
| B3 | non-permissible income other than interest income over revenue, under 5% | `rev_*` lines; `revenue_readings` (RI-Q4) |
| B5 | dividends × the ratio that counts interest, over total revenue | defined; who owes and gains N/A·NOT SOURCED |
| B7 | nine sectors, the same 5% | `revenue_share` (RI-Q5 to RI-Q7) |

- **Closest set.** `s-and-p-shariah` differs on B2, B3, B5, B6 and B7 (this page leaves interest out of B3 and divides B5 by total revenue).
