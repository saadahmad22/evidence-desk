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
| 3 | ZADRY aerospace & defense revenue share | the issuer's latest annual report (home market; no 20-F) as of 2026-01-29: an end-market or customer split giving the A&D % of total revenue, quoted; if the report has none, quote the revenue breakdown it does give (that proves absence) | the bulk platform said "no end-market split" but named no document, then dropped the row on retry; this session has no search to find the report | offload-bulk 2026-01-29 (`TESTS/RESEARCH_ad-share_2026-01-29.md`) | QUEUED | — |
| 3 | OPZB aerospace & defense revenue share | latest 10-K as of 2026-01-29: the A&D (or defense / government-defense) % of total revenue, quoted from Item 1 or the revenue note | bulk platform dropped the row once, then returned an untyped approximate figure with no URL (rejected) | offload-bulk 2026-01-29 (`TESTS/RESEARCH_ad-share_2026-01-29.md`) | QUEUED | — |
| 3 | OPZE aerospace & defense revenue share | latest 10-K as of 2026-01-29: the A&D % of total revenue, quoted | bulk platform's batch was fiction (15 citations behind a 3-source counter); the one 10-K URL it named is not served (E3 of the note) | offload-bulk 2026-01-29 (`TESTS/RESEARCH_ad-share_2026-01-29.md`) | QUEUED | — |
| 3 | OPZF aerospace & defense revenue share | latest 10-K as of 2026-01-29: the A&D % of total revenue, quoted (OPZF is the Q-2026-Q1 ticket's Q2 buy) | bulk platform returned an untyped approximate figure with no URL and no quote (rejected, twice) | offload-bulk 2026-01-29 (`TESTS/RESEARCH_ad-share_2026-01-29.md`) | QUEUED | — |

## Drained
*(moved here with the result, so the next run does not re-queue it)*
