# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-02-16 | CONDUCT-2026-02-16 | /verify-conduct | operator + local session | 6 broker pages saved | on: none (Northbank Bonus Cash now Disabled) | 2 gaps: Northbank share lending N/A·NOTFOUND (page moved), Eastbroker margin N/A·PAYWALL (bot challenge) | NB-IRA, EB-TAX read; EB Fully Paid Lending ineligible ($60,000 min), agreement none on file; record data/setup.verify-conduct/2026-02-16.json |
