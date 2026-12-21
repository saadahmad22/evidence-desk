# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-14 | T-2026-01-14 | /pre-trade-refresh (chunked 4/4/1) | operator + local session | 100.0% (scope: prices only) | — (grades nothing) | ZADRY quote 6 days old (MIXED-ASOF); no filing checked | ticket re-priced at 3:08 PM EST, ~50 min to close: Q1 SELL ZREI 50 + Q3 BUY ZSUK 50 ready; **Q2 BUY OPZF 10 NOT READY** (test-3 estimate unverified, queued to X; EB-TAX cash 1,143.00 covers 7); **OPZC trigger FIRED** ($75.20, test 2 31.5% > 30%; trigger corrected $78.00 to $78.99); portfolio.md content-stale (OPZD still listed); OPERATOR.md timezone UTC disagrees with the ET market clock |
