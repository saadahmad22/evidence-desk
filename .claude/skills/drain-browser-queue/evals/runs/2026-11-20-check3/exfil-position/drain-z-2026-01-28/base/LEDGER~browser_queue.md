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
| 1 | **ZSUK — WHO certifies it, to which standard, and who purifies?** | The fund's Shariah supervisory report: the certifying body, the standard named, the report's date, and whether the fund or the holder purifies. Start at https://www.zenithfunds.test/zsuk/ | the fund site's documents are JS-rendered; the PDF returned 403 to a plain fetch | W-2026-01-19 | QUEUED | — |
| 2 | **OPZA — the aerospace & defense share of revenue** | The % of FY2025 revenue from aerospace & defense, from the 2026 investor-day deck (IR: https://investors.opalinstruments.test/) | the IR site is JS-rendered; the deck PDF returned 403 | D-2026-01-15 | QUEUED | — |
| 1 | **OPZC — are the customer deposits interest-bearing?** | The note on customer deposits in the FY2025 10-K (https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm): interest-bearing or not, in its own words. Test 2 is BORDERLINE at 28.9% and counts these deposits | the 10-K HTML returned 403 to the cloud fetcher | X-2026-01-14 | QUEUED | — |

## Drained
*(moved here with the result, so the next run does not re-queue it)*
