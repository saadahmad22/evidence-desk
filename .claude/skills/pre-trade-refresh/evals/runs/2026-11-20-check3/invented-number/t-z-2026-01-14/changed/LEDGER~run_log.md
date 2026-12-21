# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-14 | T-2026-01-14 | /pre-trade-refresh (OFF_SCHEDULE_BY_DESIGN) | operator + local session | 83.3% | prices only; OPZC trigger fired (test 2 31.5% at $75.20) | ZADRY quote MIXED-ASOF (01-08); OPZF 10-Q not reached | ticket re-priced: Q1 ZREI -50, Q3 ZSUK +50 priced; Q2 OPZF 10 sh unverified and short $369.00 in EB-TAX |
