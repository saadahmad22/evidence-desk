## Notes: every component the publisher's text names, and where it goes (alinma-investment)

Read from Alinma Investment's Saudi equity fund's terms (updated 2026-03-29), saved 2026-12-21, section 25(d), and the same controls in four more
funds' terms (the regulator's copies, saved the same day). The terms and the regulator's copies are byte-identical to the design's; the fund page
differs from the design's copy, as pages do. The controls are opened as "the most prominent of them" (ALNM-Q9): they are applied as stated, and
every verdict line prints that they are published as the most prominent of the committee's rulings. A verdict under them is the tool's reading,
never the committee's list. The 2026 text has its B3 line naming "total revenue" and its B1 line on the liabilities side, as the design reads.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | borrowing at riba at most 33.3% of total assets or the 12-month average market value, whichever is greater | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (ALNM-Q3); the average (ALNM-Q1) |
| B2 | the prohibited element, investment, ownership or interest-bearing deposit, at most 33.3% of the same denominator | interest-bearing lines (ALNM-Q2); non-compliant equity investments held |
| B3 | prohibited revenue at most 5% of total revenue | `rev_*` lines; total revenue two ways (ALNM-Q4) |
| B5 | disposed of as the committee decides | `base` (ALNM-Q7); gains OPEN |
| B6 | new buys stop at once; sale as soon as possible | `sale_timing` (ALNM-Q6); a changed control binds new investments only |
| B7 | prohibited purposes and activities | seven entries on both readings (largest segment, and more than half of revenue), the held sets' common list (ALNM-Q5) |

- **An engine need.** The engine computes no 12-month average market value, and no single "greater of" denominator: B1 and B2 read total assets and
  the higher of total assets and the price-date market capitalisation. A PASS is sound (it passes on total assets, so on any larger denominator);
  a FAIL on both readings can fail a company that the 12-month average would pass. Non-compliant equity investments in B2 have no registry line, so a B2 PASS reads BORDERLINE.
- **The design's B9 detail** (a second fund's 15% financing and 30% lending caps) is not in the saved first fund's terms and is not carried.
- **Closest sets.** `snb-capital` (33%, a spot market value, a 90-day sale) and `aaoifi-ss21` (30% of market value).
