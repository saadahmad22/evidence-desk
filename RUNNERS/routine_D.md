# ROUTINE — Discovery
**Read `RUNNERS/_SHARED.md` first.** D looks for instruments the operator does **not** hold.

## Do this, in order
1. `_SHARED.md` → `PROMPTS/_CORE.md` → `PROMPTS/D_discovery.md` → `INPUTS/sources.md` § Mandate.
2. **State:** `INPUTS/portfolio.md` + `LEDGER/watchlist.md` are together the exclusion set;
   `LEDGER/themes.md` so you do not re-propose a logged theme as new.
3. **D0: print the exclusion set.** Everything owned *or* watched, excluded from D2 onward, printed so the
   exclusion is auditable. **Include fund look-through names** — if a company is already a top-5 effective
   position held entirely through an index fund, "discovering" it is the most embarrassing possible output.
4. **The FLOOR is a floor**, not a target to pad to, and not a number to drop. Removing it was **A/B tested and
   lost 3–0**: coverage fell and one run fell back on recalled market caps wrong by 5×. It was acting as a
   quality gate. See `LESSONS.md`.
5. **THE MANDATE — the standing correction to this prompt.** The first discovery run returned candidates whose
   five themes were **all downstream of the same macro build-out**, so every name correlated with what was
   already held and the effective factor count barely moved. That was a defect in the mandate, not the
   execution. **`INPUTS/sources.md` § Mandate sets a minimum number of themes sourced outside the primary
   domain — honour it.** If you cannot find them, **say so explicitly and name where you looked.** Do not
   quietly return more of the same domain.
6. **D3 is a screen, not a verdict.** Ratios from primary filings against the denominator in
   `INPUTS/standard.md`. A candidate that cannot be screened is `N/A·NOFILING` and **has not passed**.
7. **D3's asset side is a sum of every interest-earning line** (`_SHARED.md` §B13), each printed with its tag.
   A name is not `PASS` until every asset-side line on its balance sheet has been named. For a US filer, run
   `scripts/sec_balance_sheet_screen.py` (needs `SEC_USER_AGENT`) and print its lines; a `review` line is read in
   its note before it counts, and every entry in its `checks` is answered in the report.
8. Chunk D4 at four candidates per pass.

## Write back
Lane 1: `TESTS/RUN_D-<date>.md` · `LEDGER/run_log.md` · `LEDGER/themes.md` (new themes **with entry
levels**, so a later run can backtest them).
Lane 2 (PR): `LEDGER/watchlist.md` — every promotion and rejection, each with the trigger that would make it
a buy. **Never write `trades.md` from a discovery run.** D finds names; Q and M size them.
