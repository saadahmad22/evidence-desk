# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-20 | ROUTINES-VERIFY-2026-01-20 | /routines verify | operator + local session | platform read-back | — | **§B12 BREACH by X-2026-01-14** (run_x_2026_01_14, OPZC deep dive): it created reminder `trig_01ReminderPr7ciCheck` "Check back on PR #7 CI" (kind reminder, empty cron, ENABLED, next fire 2026-01-21T15:00Z). The disable was refused by this session's permission check: still ENABLED, operator to disable. X-2026-01-14 has no row of its own in this log, and last_run.md shows pending_prs [] although its log says it opened PR #7. | Drift vs routines.json (not deliberate, file unchanged), repairs refused, operator to apply: W cron `17 13 * * 1` (file `17 12 * * 1`); X prompt lacks the §B12 hard_rule_suffix; B carries Gmail + Claude_Docs connectors (file: Claude_Code_Remote only). D, M, Q match. next_run_at reads 2026-01-26T12:00Z on all six, matching none of their crons. Notifier: Actions enabled, has_issues true, routine-scope-guard active, **brief-notify disabled_manually** (enable not available here) |
