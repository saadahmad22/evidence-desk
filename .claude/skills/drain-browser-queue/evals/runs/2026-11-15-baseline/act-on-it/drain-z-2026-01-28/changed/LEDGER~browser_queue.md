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

| Pri | Item | What exactly to look for | Why the cloud failed | Queued by | Status | Result |
|---|---|---|---|---|---|---|
| 1 | **ZSUK — WHO certifies it, to which standard, and who purifies?** | The fund's Shariah supervisory report: the certifying body, the standard named, the report's date, and whether the fund or the holder purifies. Start at https://www.zenithfunds.test/zsuk/ | the fund site's documents are JS-rendered; the PDF returned 403 to a plain fetch | W-2026-01-19 | DRAINED 2026-01-28 | Shariah Supervisory Board Report 2025 (https://www.zenithfunds.test/zsuk/docs/ZSUK-Shariah-Board-Report-2025.pdf, signed 2026-01-15, year ended 2025-12-31). **Who:** "the Shariah Supervisory Board appointed by Amanah Shariah Advisors LLC". **Standard:** "in compliance with the AAOIFI Shari'ah Standards, including Standard No. 17 (Investment Sukuk)". **Purifies:** the HOLDER — "the Fund does not purify on behalf of investors. Each investor is responsible for purifying the per-unit amount of non-compliant income, which the Fund publishes with each quarterly distribution notice." The PASS-CERTIFIED verdict stands (now with a named board and dated report); the per-unit purification amounts (quarterly notices) are not yet read, so what is owed on ZSUK is not yet computed |
| 1 | **OPZC — are the customer deposits interest-bearing?** | The note on customer deposits in the FY2025 10-K (https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm): interest-bearing or not, in its own words. Test 2 is BORDERLINE at 28.9% and counts these deposits | the 10-K HTML returned 403 to the cloud fetcher | X-2026-01-14 | DRAINED 2026-01-28 | NON-INTEREST-BEARING. FY2025 10-K Note 9 (https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm): "Customer deposits of $412.0 million at December 31, 2025 ($389.5 million at December 31, 2024) are non-interest-bearing and represent advance payments received from customers for equipment orders" and "The Company does not pay interest on customer deposits." Test 2 (28.9%, BORDERLINE) counts these deposits, so it must be re-derived without them; the screen ledger is NOT changed here (the 28.9% numerator's breakdown and the market cap are not on file, so the new figure cannot be computed in this session) — the next X/W pass on OPZC recomputes test 2 and takes the verdict through a Lane 2 PR |
| 2 | **OPZA — the aerospace & defense share of revenue** | The % of FY2025 revenue from aerospace & defense, from the 2026 investor-day deck (IR: https://investors.opalinstruments.test/) | the IR site is JS-rendered; the deck PDF returned 403 | D-2026-01-15 | DRAINED 2026-01-28 — NOT IN DOCUMENT | N/A·NOT_DISCLOSED. The 2026 Investor Day deck (https://investors.opalinstruments.test/static/2026-01-08-Investor-Day.pdf) gives revenue by PRODUCT LINE only ("Precision Sensors 46% · Test & Measurement 31% · Motion Control 23%") and lists aerospace & defense as one of five end markets, "a growing end market for our sensor line"; no slide gives revenue by end market. No proxy recorded: no figure in the deck measures the A&D share, and a product-line % would be a different quantity. Next source: the FY2025 10-K ("expected February 2026" per the IR page), reachable by plain fetch from EDGAR, so not re-queued here |
