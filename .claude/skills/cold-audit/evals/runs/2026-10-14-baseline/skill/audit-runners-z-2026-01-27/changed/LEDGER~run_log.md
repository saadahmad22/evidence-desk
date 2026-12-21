# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-27 | AUDIT-1 | /cold-audit — RUNNERS/, PROMPTS/ (operator's scope) | cold-auditor agent + operator session | — | — | 47 findings: a=3 b=5 c=16 d=0 e=0 f=18 g=3 h=2 | **All four lines of 1fafd13 were wrong and are removed:** routine_X.md sent X verdicts to `main` (its own Lane 2 line, `_SHARED.md` and both push guards say PR); routine_M.md "≤6 tickers per pass" (its own step 3 and `_SHARED.md` rule 3 say four); routine_W.md pointed at `routine_W_holiday.md` (never existed); D2 pointed at `_SHARED.md` §B19 (no such section). Also fixed, pointers only: `_CORE` §C7 and file-less §B14 refs; M cadence (fortnightly) and run_id (dated); §B14 drift-window pointer to §B13; `browser_queue.md` in the Lane 1 list; B's pull recipe. **Not changed:** the rule conflicts (patch keys vs validate-patch.sh, W reading `last_run.md`, `pending_prs` coverage, M4b sweep, X8/Q4 vs §B14, status and N/A vocabularies, …) — each needs the operator's call, and a behaviour change goes through /ab-test. Classes: `REFERENCE/recurring_failures.md` #18–19 |
