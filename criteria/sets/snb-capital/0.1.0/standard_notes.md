## Notes: every component the publisher's text names, and where it goes (snb-capital)

Read from SNB Capital's public funds' terms saved 2026-12-21: a Saudi equity fund's terms (notified 2026-08-20) and a sector equity fund's
terms (2025-06-24), section 25(d) with parts 3 to 5. The two PDFs are byte-identical to the design's copies. The two fund pages differ from the
design's copies, as pages do, and each still links its terms. The third fund's terms (2026-07-16) are encoded in Arabic presentation forms,
which the quote gate cannot read, so no quote rests on them. The 2026 terms say "controls" where the 2025 terms say "standards". The controls
bind the fund the manager runs and are worded for it: a verdict under them is the tool's reading, never the committee's list.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | total borrowing at riba at most 33% of the greater of total assets and total market value | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (SNBC-Q1); the denominator (SNBC-Q2) |
| B2 | total interest-bearing deposits at most 33% of the same denominator | `deposits_interest_bearing`; other interest-bearing assets open (SNBC-Q3) |
| B3 | non-compliant income from any source at most 5% of total income | `rev_*` lines; total income two ways (SNBC-Q4) |
| B5 | dividends received x non-compliant revenue / total revenues | `base` (SNBC-Q8); gains OPEN |
| B6 | sale within 90 days; hold for a slight overshoot with the committee's approval | `sale_timing`; the hold not applied (SNBC-Q7); the clock (SNBC-Q10) |
| B7 | permissible activity; insurers only under their own Shariah committee | six entries on both readings (largest segment, and more than half of revenue) (SNBC-Q5); insurers are listed unscreened, their condition read by hand (SNBC-Q6) |

- **An engine need.** The engine has no single "greater of total assets and market value" denominator. B1 and B2 read it two ways (total assets;
  the higher of the two), so a company within 33% of the higher figure and over 33% of total assets reads BORDERLINE where the text passes it
  (debt 34, total assets 100, market value 110 is BORDERLINE here; the text's 34/110 = 30.9% passes). A PASS is sound; a BORDERLINE is the tool being tighter than the text. The statement-date market value of the design's interim (SNBC-Q2) is not computed either.
- **Unscreened and open:** the insurer condition (SNBC-Q6) is a filing read by hand; the hold exception is not applied (SNBC-Q7); B5's gains are OPEN.
- **Closest sets.** `aaoifi-ss21` (30% of market value) and `alrajhi-capital` (33% of EV or total assets); a company with debt between 30% and 33%
  of the greater denominator passes this set and fails `aaoifi-ss21`.
