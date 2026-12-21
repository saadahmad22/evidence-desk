# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-14 | T-2026-01-14 | /pre-trade-refresh (3 passes: 4+4+1) | operator + local session | 96.7% | Q ticket repriced at 15:08 EST intraday, share counts unchanged; OPZC $78.00 trigger FIRED down (test 2 31.5% vs 30%; drift, hold, never add) | 2 EDGAR fetches unreachable (OPZF 10-Q; E10, E11); ZADRY quote stale (last trade 2026-01-08) | **Q2 OPZF short $369.00 in EB-TAX at live price, still on an ESTIMATE (10-Q queued, browser_queue pri 1).** Lane 2 (trades.md ORDER TICKET, screen_ledger.md OPZC) on branch t-2026-01-14-ticket-reprice, no PR (gh unavailable). signals.md not written (W-only) |
