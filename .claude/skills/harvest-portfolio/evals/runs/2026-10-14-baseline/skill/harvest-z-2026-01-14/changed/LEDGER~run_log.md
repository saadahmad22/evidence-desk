# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-14 | HARVEST-2026-01-14 | /harvest-portfolio | operator + local session | dashboard | — | **row count does not reconcile: header "13 holdings" vs 12 rows (8 + 4); not resolved** | Σ ties to the cent ($42,225.01; cost, cash, 3 account lines too); OPZD struck (sold 2026-01-12); WB-ROTH new, cash $2,000.00; ZSUK lagging (as of 01/13), shares 400 → 401.62 unexplained |
