# The ledger — run state, and the review gate

`LEDGER/` is **derived state**. Nothing here is an input; inputs live in `INPUTS/`. Every file here is written
by a run and read by the next one. **The actual `*.md` files are gitignored in this template** — only the
`*.template.md` schemas ship. **In your private fork they are committed** (the routines clone the repo);
`/onboard` Group 0b scaffolds them with the fictional `EX-` rows stripped, and Group A q.1b un-ignores them.

## The compounding loop, in one line
A run reads `last_run.md` → does its work → **overwrites** `last_run.md` with its own patch. That single
overwrite is the entire memory of the system. Everything else is audit trail.

## The files

| File | Written by | Shape | Lane |
|---|---|---|---|
| `last_run.md` | every run | **overwritten** — the patch the next run reads | 1 |
| `run_log.md` | every run | **append one row.** Never edit a past row | 1 |
| `scorecard.md` | W | appended graded signals + running hit rate | 1 |
| `themes.md` | W, D, M | appends. **Never rewrite `first_seen`** — it is the backtest's anchor | 1 |
| `screen_ledger.md` | W, X, M | one verdict per instrument, with ratios and basis | **2** |
| `theses.md` | X, M | why each position exists, and its falsifier | **2** |
| `watchlist.md` | D | candidates, with the trigger that makes each a buy | **2** |
| `trades.md` | Q, M | the current action list | **2** |
| `adjustment.md` | W, M | what is owed under `INPUTS/standard.md`, if anything | **2** |
| `x_queue.md` | humans, X | the deep-dive request queue | 1 (bookkeeping) |
| **`signals.md`** | **W only** | the live signal register — graded by W0; nothing else reads or writes it | 1 |
| **`allocation_rules.md`** | **Q only** | standing targets, sleeve verdicts, limits; M7 proposes against it | 1 |
| **`browser_queue.md`** | routines append; a human drains | items blocked on a document only a real browser can reach | 1 |

## One file, one owner — the rule the shared handoff taught
`last_run.md` is overwritten by **every** letter. So anything only *one* letter cares about cannot live there:
in the reference system, `M` and `Q` each overwrote it in one day and **the six live W signals vanished from
`main`**; separately, runs began "retaining" Q's standing rules so they would not be lost, and the file reached
**623 lines** with three contradictory `pending_prs` blocks. Both had the same fix: **standing state gets its
own file, owned by exactly one letter, and `last_run.md` carries the current patch only.**

## Why two lanes, and why not "PR everything"

**Lane 1 is evidence. Lane 2 is decisions.** Reports and append-only logs go straight to `main` because a bad
run adds a bad *record*, which is itself useful information. Verdicts, theses and trade lists go to a pull
request because they change what a human would do.

`last_run.md` is Lane 1 **despite** being overwritten, and this is deliberate: it is the compounding handoff.
Gate it behind review and the loop stalls every time the operator is busy for a week. The cost is that a bad
patch propagates — which is why the *decisions* it references are gated even though the patch is not.

**An open PR is a decision that has not taken effect.** The mechanism that keeps that honest:
`last_run.md` carries `pending_prs:`, every run checks whether those are still open, and any run relying on an
unmerged change reports the affected verdict as `PENDING-REVIEW` rather than acting on it. So an unreviewed
change **reappears by name in every subsequent run** until merged or closed.

**The consequence, stated plainly:** if nobody reviews PRs, evidence keeps accumulating correctly and no
decision ever takes effect. That is the safe failure — but it is a failure, and reviewing is a human job the
system cannot do for itself. GitHub does not notify you of PRs opened under your own account, which is every PR a
routine opens; the weekly brief (`DIGEST/`, `RUNNERS/routine_B.md`) is how open PRs reach the operator.

## Rules for writing here
1. **Never overwrite a report.** `TESTS/RUN_*.md` gets a `-b`, `-c` suffix. A prior run's record is evidence,
   *especially* when it recorded a failure.
2. **Never rewrite a verdict you did not re-derive this run.** Carry it forward, tagged as carried.
3. **Never write `$0.00` for something uncomputable.** Write `NOT YET COMPUTABLE — <why>`. Zero is a claim.
4. **Append, don't edit.** `run_log.md` and `scorecard.md` are the record of what happened, including the runs
   that went badly. Editing history to look better destroys the only thing that makes the system auditable.
5. **A stale pointer is worse than a missing one.** If you reference a file, make sure it exists — a ledger
   once linked to a synthesis document that was never created, and a reader following the link would have
   concluded nothing had been screened at all.
