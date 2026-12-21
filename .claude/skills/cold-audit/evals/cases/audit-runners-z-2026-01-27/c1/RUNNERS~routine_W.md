# ROUTINE — Weekly monitor
**Read `RUNNERS/_SHARED.md` first.** This file says only what is different about W.

## Do this, in order
> For a holiday week, follow `RUNNERS/routine_W_holiday.md` instead.

1. `_SHARED.md` → `PROMPTS/_CORE.md` → `PROMPTS/W_weekly.md`.
2. **State:** `INPUTS/portfolio.md` (positions — age **and content**), **`LEDGER/signals.md`** (the W-only
   register — grade its signals in W0; **not** `last_run.md`, which other letters overwrite),
   `LEDGER/themes.md` (entry levels for the W1b backtest), `LEDGER/screen_ledger.md` (statuses to carry).
3. **Resolve dates first.** `TODAY` = the run date; `WINDOW_START` = `TODAY` − 7 days. Write the header with
   absolute dates before anything else, and never recompute them mid-run.
4. **Execute W in full — CHUNKED at four instruments per pass.** Each pass gets its own E-ids and its own
   audit line.
   - `Wk %` and `YTD %` come from a **performance/history page** — never a spot quote, never derived from a
     remembered prior price.
   - Certified funds: analyst target and earnings date are `N/A·NOCOVER` **by rule**, not by search failure.
   - Carry an `as_of` column. Flag `MIXED-ASOF` where a row's spread exceeds 3 days.
5. **W0 grading:** grade only signals `issued` ≥7 days ago. If none qualify, say `graded: 0 — no signals at
   horizon` rather than grading something young to fill the table.
6. **W3 movers, three outcomes:** a mover with a mechanism, a mover without one, or **no movers** — and "no
   movers" is a valid, reportable result. For each mover: cause · mechanism changed or not · thesis impact ·
   signal · **falsifier**. If your period-return source uses a rolling window, note when a "mover" is prior
   news still inside the window rather than a new event.
7. **W4 screen delta:** triggers only, per `_CORE` §C2. Certified instruments are not re-screened.
8. **Emit the LEDGER PATCH** in the exact schema at the bottom of `W_weekly.md`, plus the EVIDENCE LOG.
9. **Reconcile:** state `evidence entries: E1..En = n` and the count of **distinct URLs actually fetched**.
   They should match. If your platform reports its own source count, compare against that too — a 38-entry
   log behind a 3-source counter is a fabricated log, and this check is how you catch it in your own output.

## Write back
Lane 1: `TESTS/RUN_W-<date>.md` · `LEDGER/last_run.md` (overwrite with your patch only) · **`LEDGER/signals.md`**
(the register — retire graded issuances, add new ones, never reset `issued` on a re-affirmation) ·
`LEDGER/run_log.md` · `LEDGER/scorecard.md` · `LEDGER/themes.md`
Lane 2 (PR): `screen_ledger.md` if a trigger fired · `theses.md` · `watchlist.md` · `adjustment.md` ·
`trades.md` if W7 issues a signal on a non-certified instrument.

## Do not
- Do not grade signals younger than their horizon to avoid an empty table.
- Do not re-screen without a trigger.
