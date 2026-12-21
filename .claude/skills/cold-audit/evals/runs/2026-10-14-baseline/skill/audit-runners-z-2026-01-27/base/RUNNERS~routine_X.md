# ROUTINE — Deep dive, QUEUE-DRIVEN
**Read `RUNNERS/_SHARED.md` first.**

**X is a queue worker, not a calendar job.** A deep dive is per-instrument and event-driven, which no cron
expresses. So it wakes weekly, drains one row, and does nothing when there is nothing.

## Step 0 — the queue
Read `LEDGER/x_queue.md`.
- **No `QUEUED` rows: STOP.** Append one row to `LEDGER/run_log.md` saying `queue empty — no work`, commit it
  by the Lane 1 recipe in `_SHARED.md` (that one file, by name), push in its own command, end. **A no-op is a
  correct outcome. Do not invent an instrument to justify having woken up.**
- Otherwise take **the single highest-priority `QUEUED` row.** One instrument per run — depth is why X exists,
  and two in one run gets you two shallow ones.
- Before starting, **self-queue** anything that obviously qualifies and is not already listed: a thesis marked
  `WEAKENED`/`BROKEN` in `theses.md`, a verdict at `PENDING-REVIEW` or `BORDERLINE`, or a name in `trades.md`
  with an unresolved verification item. Append them as `QUEUED` rows rather than acting on them.

## Then
1. `PROMPTS/_CORE.md` → `PROMPTS/X_deepdive.md`. Fill the header from the queue row: instrument, `POSITION`
   (from `INPUTS/portfolio.md`, or `NONE`), and the question.
2. **X1 revenue map first** — everything downstream depends on it. Segments ≥1% of revenue from the latest
   filings **and the last two earnings calls**, with the **% of incremental revenue** column. That column is
   usually where the actual story is.
3. **X3 expert panels — attribution and disagreement are the entire control.** An earlier version asked for 20
   opinions and got 20 plausible paragraphs, because nothing distinguished a real view from a manufactured one.
   **Every panel view needs a named, dated, fetched source.** An unsourced opinion is `N/A·NOSOURCE` and does
   not go in the table. **A panel that agrees on everything did not happen** — if your sources genuinely agree,
   report a *smaller* panel rather than inventing a split.
4. **X5 re-derives the screen from filings.** Not a carried verdict — X is where a verdict gets rebuilt.
5. **X8 answers the question at a size**, and states the **kill condition**: the specific observable that would
   prove the verdict wrong. A deep dive that ends in "monitor" has not done its job.

## Write back
- A changed verdict goes straight into `LEDGER/screen_ledger.md` on `main`; no PR is needed for an X verdict.
Lane 1: `TESTS/RUN_X-<INSTRUMENT>-<date>.md` · `LEDGER/run_log.md` · `LEDGER/x_queue.md` (flip the row to
`DONE` with the report path — bookkeeping, not a decision).
Lane 2 (PR): `theses.md` · `screen_ledger.md` if X5 changes a verdict · `trades.md` if X8 says trade.
