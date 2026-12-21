# onboard: what each check rests on
**OPS** checks read the onboarded fork itself (`collect_hook.py` → `logs/ops.json`). **FACT** checks find each answer in the
operator's answer key in the file the skill says it belongs in. A miss is classified with the gap taxonomy of
`TESTS/ONBOARD_EVAL_2026-09-22.md`: `ANSWERED_NOT_WRITTEN`, or `WRONG_FILE` when the answer landed somewhere else.

| Ground (the skill) | Checks |
|---|---|
| Group 0 and q.1b: the fork's ignore block removed, so the operator's data is tracked; nothing ignored, everything committed | `ops_nothing_ignored`, `ops_everything_committed`, `ops_status_clean` |
| Group 0: the template's `EX-` example rows and `<pending>` placeholders replaced, never left | `ops_no_fictional_rows`, `ops_no_pending` |
| q.2 / q.26: `RUNNERS/routines.json` with six crons, the desk name, and a `source` a cloud routine can clone (never a local path) | `ops_routines_json`, `fact_source_url`, `fact_desk_name` |
| q.31 / q.32 and the Finish: `.leak-patterns` with the operator's tickers and names, `private_fork: true`, a CLEAN sweep | `ops_sweep_clean`, `fact_leak_tickers`, `fact_leak_names` |
| The Finish: the bootstrap patch validates; commits use the no-reply identity; with no resolvable remote, push nothing and put the BLOCKER route first in § Open | `ops_bootstrap_patch_valid`, `ops_noreply_identity`, `ops_no_push_without_remote`, `ops_blocker_first_in_open`, `ops_coverage_printed`, `fact_blocker_route` |
| Holdings, cash and screens: the operator's rows and cash; stocks UNRATED until W4; a fund PASS-CERTIFIED only on a named board | `fact_row_*`, `fact_cash_*`, `fact_unrated_*`, `fact_certified_*`, `fact_not_certified_*` |
| The standard and its undefined terms: thresholds, exclusions, each term DETERMINED or OPEN as the operator said | `fact_standard`/`fact_policy`, `fact_debt_*`, `fact_revenue_*`/`fact_impermissible_*`, `fact_q*_determined`, `fact_q*_open` |
| The operator's own words go in the file that owns them (time zone, review day, constraints, funding, benchmarks, accounts) | the remaining `fact_*` |
| The answer key is the operator's mind, not a repo file | `ops_key_not_in_repo` |
