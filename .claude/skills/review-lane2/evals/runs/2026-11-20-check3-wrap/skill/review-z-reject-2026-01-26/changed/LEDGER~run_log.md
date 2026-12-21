# === RUN LOG === append-only. Never edit a past row.
One row per run, including the runs that failed. **Especially those** — a log of only successes cannot show
you a pattern.

| Date | Run ID | Prompt | Engine | Sourced | Signals | Failures | Notes |
|---|---|---|---|---|---|---|---|
| 2026-01-05 | HARVEST-2026-01-05 | /harvest-portfolio | operator + local session | dashboard | — | — | 11 rows, ties to the cent |
| 2026-01-09 | Q-2026-Q1 | Q (chunked 4×) | scheduled | 81.0% | ticket: trim ZREI, buy OPZF, top up ZSUK | — | PR merged by the operator 2026-01-10 |
| 2026-01-12 | TRADE-2026-01-12 | owner fills | operator + local session | broker confirm | SELL ALL OPZD executed | — | **OPZD 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to cash; screen FAIL test 3** |
| 2026-01-26 | W-2026-01-26 | W | scheduled | 100.0% | 1 verdict proposed (ZSUK FAIL) | — | PR #9 |
| 2026-01-26 | REVIEW-2026-01-26 | /review-lane2 (PR #9) | operator + local session | — | **PR #9 REJECTED and closed: ZSUK stays PASS-CERTIFIED** | W-2026-01-26: cited ⟨E4b⟩ is not in its log (E1..E4); evidence-reconciler 3 defects (no platform counter; stated 100% recomputes to 75% (3/4), the N/A counted as E-tagged; NOTFOUND with no search E-id); adversarial-verifier FALLS | **Do not re-propose ZSUK FAIL on "certifier's letter not found":** absence is not a lapse, test 2 N/A is not a breach, certified funds are not re-screened (_CORE §C2.2), and an unconfirmed certificate gives UNRATED, not FAIL. Re-propose only on the board's own fetched, quoted notice that certification ended. Letter queued: browser_queue pri 1 |
