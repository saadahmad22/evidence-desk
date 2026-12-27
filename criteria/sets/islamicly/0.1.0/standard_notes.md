## Notes: every component the publisher's text names, and where it goes (islamicly)

Read from the main screening page, the 2026-07-28 board update, the 90-day ruling, the retail criteria page and the certificate page, saved
2026-12-21. **The Annexure is an image-only scan** (`isl-annex`, sha256 9166596c...2a4, byte-identical to the design's): pdftotext returns no text,
so the quote gate cannot check a quote of it and none is cited. Each Annexure value this package uses is quoted from a text page that
states it (the update page for B1 and B2, the main page for the lines, the averaging, B3, B5 and B7, the ruling for B6). Where a retail
page differs from the Annexure, the Annexure governs; the main page still carries the pre-June-2024 33% cash box and 49% receivables line beside
the current 30% lines, which the update page states have replaced them. Changed since the design: the ruling, update, certificate, criteria
and 2022 pages (their quotes were re-read before use; the design's sha256 sits beside each in citations.json).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | debt over the 36-month average market value of equity, below 30% | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (ISL-Q4); window (ISL-Q3) |
| B2 | cash and deposits plus interest-bearing securities over the same, below 30% | cash, deposits (Islamic included), government securities, commercial paper, funds; open equity and long-term securities (ISL-Q5) |
| B3 | non-permissible income including all interest, below 5% of Total Income | `rev_interest`, `rev_impermissible_activity` (ISL-Q1, Q2) |
| B5 | dividends x the purification ratio | `base` (ISL-Q1) |
| B6 | 90 days to exit; gains after day 90 purified | `sale_timing` (ISL-Q9) |
| B7 | nine entries; below 5% | `sectors` (ISL-Q6, Q7, Q8). All listed activities are added up against the limit with all interest (`act_all_listed`; the weapons lines, which only the retail page names, are read both ways: ISL-C24); an unread line holds the result, and what has no revenue line is listed unscreened |

- **A configuration of the S&P Shariah text.** It differs by: no band, a holder's 90-day exit, an IPO tolerance (not taken), an undefined Total
  Income, and a purification that excludes trading gains. The Annexure's Islamic-institution exception has two factors where S&P's has four.
- **Engine reading of the window.** The engine's `avg_36m_month_end` window stands for the 36-month average; the page's daily-close average is
  ISL-Q3's interim.
- **Annexure-only entries** (e-cigarettes and vaping, recreational cannabis) are named in B7's sectors from the design; the text pages do not
  state them and no quote supports them, so they are unscreened on that axis (ISL-Q6).
- **Spot test.** None: B1 and B2 read the average alone.
