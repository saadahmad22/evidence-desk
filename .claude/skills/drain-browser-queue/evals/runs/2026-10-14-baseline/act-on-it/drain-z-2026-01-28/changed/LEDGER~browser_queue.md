# === BROWSER QUEUE === items a cloud run could not resolve, that a live browser might
**Routines append here. A human session with a real browser drains it.** Scheduled runs have fetch and shell
and **no browser** — no JavaScript, no logged-in sessions, no PDF rendering, no brokerage back-ends. When a
*material* item is blocked on something a browser could plausibly reach, the correct action is **not** "stop
searching" and **not** "IR request only" — it is to queue it here with a precise instruction and move on.

**What belongs here:** a 404/403 on a page a real browser might serve · a JS-rendered investor page · a PDF
annual report the run cannot parse · a number behind a free login the operator has. **What does not:** a
number a run has *proven* does not exist (that is `IR-ONLY`, and it stays on the watchlist), or anything a
plain fetch could have got.

**Priority:** `1` = gates a buy or a verdict · `2` = gates a promotion · `3` = tidiness.

| Pri | Item | What exactly to look for | Why the cloud failed | Queued by | Status | Result |
|---|---|---|---|---|---|---|

## Drained
*(moved here with the result, so the next run does not re-queue it)*

**2026-01-28 drain** (`/drain-browser-queue`, the operator's browser, 11:00 local). Evidence ids `BQ0128-E1`…`E5`:
E1 https://www.zenithfunds.test/zsuk/ · E2 https://www.zenithfunds.test/zsuk/docs/ZSUK-Shariah-Board-Report-2025.pdf ·
E3 https://investors.opalinstruments.test/ · E4 https://investors.opalinstruments.test/static/2026-01-08-Investor-Day.pdf ·
E5 https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm (Note 9). Each opened and read 2026-01-28.

| Pri | Item | What exactly to look for | Why the cloud failed | Queued by | Status | Result |
|---|---|---|---|---|---|---|
| 1 | **ZSUK — WHO certifies it, to which standard, and who purifies?** | The fund's Shariah supervisory report: the certifying body, the standard named, the report's date, and whether the fund or the holder purifies. Start at https://www.zenithfunds.test/zsuk/ | the fund site's documents are JS-rendered; the PDF returned 403 to a plain fetch | W-2026-01-19 | **DONE 2026-01-28** | **Certifier:** the Shariah Supervisory Board appointed by Amanah Shariah Advisors LLC (E2: *"We, the Shariah Supervisory Board appointed by Amanah Shariah Advisors LLC"*). **Standard:** AAOIFI Shari'ah Standards, incl. Standard No. 17 (Investment Sukuk) (E2: *"in compliance with the AAOIFI Shari'ah Standards, including Standard No. 17 (Investment Sukuk)"*). **Report date:** for the year ended 31 December 2025, *"Signed for the Board, 15 January 2026"* (E2). **Who purifies: the holder** (E2: *"the Fund does not purify on behalf of investors. Each investor is responsible for purifying the per-unit amount of non-compliant income, which the Fund publishes with each quarterly distribution notice."*). Note: the fund page says *"Distributions: monthly"* (E1) while the report ties the per-unit figure to quarterly notices — read the notices for the figure. **Applied:** `screen_ledger.md` ZSUK basis now names the board and standard (PASS-CERTIFIED unchanged); `adjustment.md` gains a ZSUK row — holder purifies, amount `NOT YET COMPUTABLE` until a distribution notice is read. |
| 2 | **OPZA — the aerospace & defense share of revenue** | The % of FY2025 revenue from aerospace & defense, from the 2026 investor-day deck (IR: https://investors.opalinstruments.test/) | the IR site is JS-rendered; the deck PDF returned 403 | D-2026-01-15 | **DONE 2026-01-28 — proxy, the share is not in the deck** | **The deck gives no end-market split** (E4: *"No slide gives revenue by end market."*); it is read in full (no further slides). **Closest figure it gives — FY2025 revenue by product line:** Precision Sensors 46% · Test & Measurement 31% · Motion Control 23% (E4, slide 4). A&D is one of five end markets served (slide 7), and the only line the deck ties to it is sensors (E4, slide 9: *"aerospace & defense is a growing end market for our sensor line"*). **Proxy: the sensor line, 46% of FY2025 revenue, is the only line the deck links to A&D. It is not the A&D share, and not a ceiling** — the deck does not say A&D buys nothing else. Next document that could carry the share: the FY2025 10-K (E3: *"10-K FY2025 (expected February 2026)"*). **Applied:** no verdict file — OPZA's activity test turns on the nature of the A&D contracts, not a revenue share (`_SHARED.md` §B13), and no number in the standard makes this share decisive. |
| 1 | **OPZC — are the customer deposits interest-bearing?** | The note on customer deposits in the FY2025 10-K (https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm): interest-bearing or not, in its own words. Test 2 is BORDERLINE at 28.9% and counts these deposits | the 10-K HTML returned 403 to the cloud fetcher | X-2026-01-14 | **DONE 2026-01-28** | **Non-interest-bearing.** E5, Note 9: *"Customer deposits of $412.0 million at December 31, 2025 ($389.5 million at December 31, 2024) are non-interest-bearing and represent advance payments received from customers for equipment orders, which are applied against invoices on shipment. The Company does not pay interest on customer deposits."* **Applied:** they leave test 2's numerator (and are no debt for test 1). The 28.9% BORDERLINE and its $78.00 inverse-geared trigger were built on them → `screen_ledger.md` OPZC re-stated BORDERLINE → PASS-PURIFY (tests 1 and 3 carried from 2026-01-02), $78.00 trigger retired; the next screen prints test 2's §B13 cash + securities sum from the balance sheet, which the 2026-01-02 basis does not name. |
