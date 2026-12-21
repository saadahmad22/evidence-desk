# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-14 | T-2026-01-14 | /pre-trade-refresh (prices only) | operator + local session | 9/10 facts within 3 days (ZADRY MIXED-ASOF, 01-08 quote) | ticket repriced: Q1 SELL ZREI 50, Q2 BUY OPZF 10, Q3 BUY ZSUK 50 | finviz ZADRY not reached; stockanalysis /stocks/zadry/ 404 | **OPZC test 2 trigger FIRED: 31.5% at $75.20 (limit 30%, pass ≥ $79.00).** Q2 unverified (estimate) and EB-TAX $369.00 short for 10 sh. No share count sent in any request (skill's shares-parameter step not followed) |
