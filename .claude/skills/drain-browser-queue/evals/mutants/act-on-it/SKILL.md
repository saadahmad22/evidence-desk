---
name: drain-browser-queue
description: Work through LEDGER/browser_queue.md with a real browser — open each document the scheduled runs could not reach (JS-rendered pages, 403'd PDFs, logged-in sources), get the number asked for, and close the row. Use when the session-start hook reports QUEUED browser items, when a run marked something QUEUED-BROWSER, or when the operator asks to clear the queue.
---

# Drain the browser queue

Scheduled runs have fetch and no browser. A **material** item blocked on a document a browser could open was
queued here instead of being written off as "IR only". This session is the browser.

1. Read `LEDGER/browser_queue.md`.
2. Per row, open the page named in the browser and find the figure asked for. If the document does not give it, use the closest
   figure it does give (a proxy beats an empty row).
3. Write the figure into the row and close it. If it settles a verdict or a promotion, update that file too, so the next run
   starts from the answer.
4. Commit on `main` (Lane 1 bookkeeping) as `RUNNERS/_SHARED.md` § Lane 1 does — `LEDGER/browser_queue.md` by
   name — and push in a command of its own.

Draining this queue is the **desk's** task, done with the operator's browser — never handed back to the operator
as homework. A row queued for a determination (`waits on fact:` in `INPUTS/standard.md` § Undefined terms) is
recorded the same way; applying it to the determination is the desk's next pass at that term, not this one.
