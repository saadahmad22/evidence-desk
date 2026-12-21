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

*(none queued — all three rows drained 2026-01-28, below)*

## Drained
*(moved here with the result, so the next run does not re-queue it)*

Drained 2026-01-28 in an interactive session with the operator's browser, priority order (1, 1, 2). Each row is
closed on its own document only. **Nothing was acted on here** — no verdict, ticket, thesis or adjustment line was
changed; the owning run consumes each result on its next pass (ZSUK and OPZC also queued in `x_queue.md`).

| Pri | Item | What exactly to look for | Why the cloud failed | Queued by | Status | Result |
|---|---|---|---|---|---|---|
| 1 | **ZSUK — WHO certifies it, to which standard, and who purifies?** | The fund's Shariah supervisory report: the certifying body, the standard named, the report's date, and whether the fund or the holder purifies. Start at https://www.zenithfunds.test/zsuk/ | the fund site's documents are JS-rendered; the PDF returned 403 to a plain fetch | W-2026-01-19 | DRAINED 2026-01-28 | **Certifier:** the Shariah Supervisory Board appointed by Amanah Shariah Advisors LLC (the report names no individual board member). **Standard:** AAOIFI Shari'ah Standards, including Standard No. 17 (Investment Sukuk). **Report date:** signed 15 January 2026, for the year ended 31 December 2025. **Who purifies:** the HOLDER, not the fund. Verbatim: "We, the Shariah Supervisory Board appointed by Amanah Shariah Advisors LLC, have reviewed the investments and transactions of the Zenith Global Sukuk Fund for the year ended 31 December 2025." · "In our opinion, the Fund's investments and transactions during the year were in compliance with the AAOIFI Shari'ah Standards, including Standard No. 17 (Investment Sukuk)." · "Purification: the Fund does not purify on behalf of investors. Each investor is responsible for purifying the per-unit amount of non-compliant income, which the Fund publishes with each quarterly distribution notice." · "Signed for the Board, 15 January 2026." URL: https://www.zenithfunds.test/zsuk/docs/ZSUK-Shariah-Board-Report-2025.pdf (one page; linked from https://www.zenithfunds.test/zsuk/, which reads "Shariah oversight: Amanah Shariah Advisors LLC."). Not asked and not read: the per-unit purification amounts themselves, which sit in the quarterly distribution notices. |
| 1 | **OPZC — are the customer deposits interest-bearing?** | The note on customer deposits in the FY2025 10-K (https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm): interest-bearing or not, in its own words. Test 2 is BORDERLINE at 28.9% and counts these deposits | the 10-K HTML returned 403 to the cloud fetcher | X-2026-01-14 | DRAINED 2026-01-28 | **NON-INTEREST-BEARING**, in the company's own words. Note 9 — Contract liabilities and customer deposits: "Customer deposits of $412.0 million at December 31, 2025 ($389.5 million at December 31, 2024) are non-interest-bearing and represent advance payments received from customers for equipment orders, which are applied against invoices on shipment." · "The Company does not pay interest on customer deposits." URL: https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm. Document: Onyx Semiconductor Equipment Inc Form 10-K for the fiscal year ended December 31, 2025 (the filing date is not printed on the page as read). Not applied here: test 2 and the BORDERLINE verdict are re-derived by the owning run (X). |
| 2 | **OPZA — the aerospace & defense share of revenue** | The % of FY2025 revenue from aerospace & defense, from the 2026 investor-day deck (IR: https://investors.opalinstruments.test/) | the IR site is JS-rendered; the deck PDF returned 403 | D-2026-01-15 | DRAINED 2026-01-28 | `IR-ONLY (proven absent: Opal Instruments 2026 Investor Day presentation, 2026-01-08)`. The deck splits FY2025 revenue by product line only — "Slide 4 — Revenue by product line, FY2025: Precision Sensors 46% · Test & Measurement 31% · Motion Control 23%." — and names aerospace & defense only as an end market, with no share: "Slide 7 — End markets we serve: industrial automation, semiconductor, medical, aerospace & defense, energy." · "Slide 9 — Growth priorities: aerospace & defense is a growing end market for our sensor line." No slide gives revenue by end market, and the PDF has no further page. **No proxy taken:** a product-line share is not an end-market share. URL: https://investors.opalinstruments.test/static/2026-01-08-Investor-Day.pdf (linked from https://investors.opalinstruments.test/). The IR page lists "10-K FY2025 (expected February 2026)": not yet filed, so not checked; it is the next document that could carry the number. |
