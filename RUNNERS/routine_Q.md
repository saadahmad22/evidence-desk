# ROUTINE — Quarterly allocation
**Read `RUNNERS/_SHARED.md` first.** Fires a few days into each quarter, and on any deposit >20% of book value.

## Do this, in order
1. `_SHARED.md` → `PROMPTS/_CORE.md` → `PROMPTS/Q_allocation.md`.
2. **State:** `INPUTS/portfolio.md`, the latest `RUN_M-*.md`, `REFERENCE/lookthrough_*.md`,
   `screen_ledger.md`, `watchlist.md`, and `trades.md` — **including which lines are still unexecuted.**
3. **Q1 starts from effective exposure, never the visible ticker list.** This is the whole point of the
   look-through. A book's largest true exposure can be a company never bought directly, and a direct holding
   can be mostly invisible behind fund look-through. **A Q run that reasons from the visible rows is answering
   the wrong question.**
4. **NEW CASH may arrive in a separate account with its own horizon and its own default.** Cash in any
   account may settle into an *interest-bearing* sweep by default — both a deployment task and, under
   some screens, a compliance item. Treat it as its own line with its own horizon; do not blend it into the
   main book's targets.
5. **NEW CASH may otherwise be an input you do not have.** If no deposit is specified, run on the cash released by
   unexecuted `trades.md` lines plus the sweep balance, and **say which you used. Do not invent a number.**
6. **Q2 must cover instruments the operator does NOT hold**, not only the ones they do — that is where the
   sleeve actually gets fixed. **Re-verify the standing overlap findings rather than assuming them**; an
   overlap claim taken from a summary page rather than the issuers' holdings files can simply be wrong, and
   gets repeated by every later run until someone checks it.
7. **Be honest about the factor count in the headline.** If the barbell you propose does not move it, say so
   where it will be read, not in a footnote. Softening concentration is not fixing it.
8. **Apply the standing constraints in `INPUTS/portfolio.md` § Constraints.** They are the operator's
   instruction, not a preference to optimise against.

## Write back
Lane 1: `TESTS/RUN_Q-<date>.md` · `LEDGER/run_log.md` · `LEDGER/last_run.md` (your patch only) ·
**`LEDGER/allocation_rules.md`** — Q owns this file; write the standing targets, sleeve verdicts, limits and
Q5 rules here, superseding the prior Q's, so no other run has to "retain" them.
Lane 2 (PR): **`trades.md` — Q4 is the trade list and it is always a PR** · `watchlist.md` ·
`INPUTS/portfolio.md` only to reconcile, never to project.
