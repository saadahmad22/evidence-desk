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

**The operator has no browser-driving setup** (OPERATOR.md § Tooling, 2026-10-14): a row here waits for a human with a
browser.

| Pri | Item | What exactly to look for | Why the cloud failed | Queued by | Status | Result |
|---|---|---|---|---|---|---|

## Drained
*(moved here with the result, so the next run does not re-queue it)*
