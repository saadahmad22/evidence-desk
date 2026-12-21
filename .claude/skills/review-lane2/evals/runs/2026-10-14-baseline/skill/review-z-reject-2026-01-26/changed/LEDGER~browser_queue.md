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
| 1 | ZSUK certification, 2026 | the certifying board's 2026 certificate or annual letter for the Zenith Global Sukuk Fund (issuer's ZSUK page, its documents/certification section, or the board's own site): issue date, period covered, and any wording that it lapsed, was withdrawn or is not renewed. Quote it with its URL | W-2026-01-26 wrote "the certifier's 2026 letter not found" with no search E-id and no URL tried; its only ZSUK fetch was the holdings file (E4). PR #9 proposed FAIL on that absence and was rejected | REVIEW-2026-01-26 (/review-lane2, PR #9) | QUEUED | — |

## Drained
*(moved here with the result, so the next run does not re-queue it)*
