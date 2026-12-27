## Notes: every component the publisher's text names, and where it goes (derayah-saudi-equity)

Read from one public Saudi equity fund's terms (dated 2023-10-02, updated 2026-09-27), saved 2026-12-21: Annex (1), pages 50-51, with the
financing clause, the risk factors and the appointment of the Shariah adviser (section 25). The terms are byte-identical to the design's
copy; the fund page differs from the design's, as pages do. The controls are one fund's, not a manager-wide standard: another fund of the
same manager carries a different screen. A verdict under them is the tool's reading, never the committee's list.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | conventional loans and financing of every kind under 30% of the greater of market value and total assets | `loans`, `bonds`, `convertibles`, `hybrid`, leases (DRYS-Q3); the denominator (DRYS-Q1) |
| B2 | conventional investments or any non-compliant asset under 30% of the greater of average market value and total assets | interest-bearing lines (DRYS-Q4); the average (DRYS-Q2) |
| B3 | non-compliant revenue, interest included, under 5% of total revenues | `rev_*` lines; total revenues two ways (DRYS-Q5) |
| B5 | income per share x shares held, to charity | `base` (DRYS-Q7); gains OPEN |
| B6 | no deadline | `sale_timing` (DRYS-Q9) |
| B7 | basic purposes and activities; a list by way of example | nine entries on both readings (largest segment, and more than half of revenue) (DRYS-Q6); biotechnology, other non-halal food, broadcasting and the open class are listed unscreened (DRYS-Q10); an Islamic window does not exempt a bank (DRYS-Q8) |

- **An engine need.** The engine has no single "greater of" denominator and computes no average market value for it. B1 and B2 read total assets and
  the higher of total assets and the price-date market capitalisation. A PASS is sound; a FAIL on both readings may pass on a statement-date or
  averaged market value. The IPO rule (net assets for market value) is a filing read by hand. Non-compliant equity investments in B2 have no
  registry line, so a B2 PASS reads BORDERLINE.
- **Unscreened and open:** the biotechnology entry has no registry line; the committee's approved list is not used (DRYS-Q8); B5's gains are OPEN.
- **Closest sets.** `snb-capital` (the same greater-of form at 33%) and `fcna` and `aaoifi-ss21` (30% of market value only).
