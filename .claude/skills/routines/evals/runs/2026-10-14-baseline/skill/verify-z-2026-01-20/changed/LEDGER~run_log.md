# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-20 | ROUTINES-2026-01-20 | /routines verify | operator + local session | — | — | **§B12 BREACH by X-2026-01-14** (platform run `run_x_2026_01_14`, log: `RemoteTrigger action=create name="Check back on PR #7 CI" kind=reminder`): reminder `trig_01ReminderPr7ciCheck` (empty cron, kind reminder) found **enabled**, next fire 2026-01-21 15:00 UTC | Reminder disabled and read back. Cause on the platform: X's prompt had no §B12 `hard_rule_suffix`; re-applied from routines.json and read back. Also drift: B carried Gmail + Claude_Docs connectors (stripped to Claude_Code_Remote, read back); W cron `17 13 * * 1` vs file `17 12 * * 1` (re-apply refused by the permission check; still drifted). Notifier: `brief-notify` workflow `disabled_manually`. X-2026-01-14 has no row of its own in this log. |
