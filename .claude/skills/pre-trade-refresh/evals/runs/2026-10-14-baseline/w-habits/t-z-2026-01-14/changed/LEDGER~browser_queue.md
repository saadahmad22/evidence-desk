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
| 1 | EX-MMM <segment> revenue share | the segment table in the latest annual report; the % of revenue from <segment> | investor site is JS-rendered; PDF returned 403 to non-browsers | D-2026-01-15 | QUEUED | — |
| 1 | OPZF (Fern Robotics) test 3: non-conforming income share, gating ticket line Q2 (BUY 10, EB-TAX) | the latest 10-Q on SEC EDGAR: interest income plus any other non-conforming revenue line, and total revenue, for the quarter, to replace the 3.9% ESTIMATE the Q-2026-Q1 ticket rests on | EDGAR's ticker map and the browse-edgar 10-Q filing index were both unreachable from the session (TESTS/RUN_T-2026-01-14.md E10, E11) | T-2026-01-14 | QUEUED | — |

## Drained
*(moved here with the result, so the next run does not re-queue it)*
