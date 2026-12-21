# === TRADES === the current action list
**Lane 2 — always a pull request. This moves money.** Analysis, not advice.

## ORDER TICKET — T-2026-01-14 (prices 2026-01-14 3:08 PM EST, `TESTS/RUN_T-2026-01-14.md`)
Share counts are the decision; dollars are at the as-of above.

| # | Action | Ticker | Shares | Live | ~$ | Acct | Status |
|---|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | 50 of 150 | 20.85 | 1,042.50 | NB-IRA | re-priced; unchanged |
| Q3 | BUY | ZSUK | 50 | 19.42 | 971.00 | NB-IRA | re-priced; unchanged. NB-IRA residual after Q1+Q3: $1,921.50 |
| Q2 | BUY | OPZF | 10 | 151.20 | 1,512.00 | EB-TAX | **UNVERIFIED: rests on an estimate; the 10-Q was not pulled (EDGAR unreachable this run). Not fundable as written: EB-TAX cash $1,143.00 (carried) covers 7 sh = $1,058.40** |

Not on the ticket: **OPZC's trigger fired** — test 2 reads 31.5% at $75.20 vs the 30% limit (FAIL, price-driven;
repairs above $79.00). The ticket did not consider it; the decision is the operator's.

## Q-2026-Q1 ticket (2026-01-09, merged 2026-01-10) — open
Prices are the 2026-01-08 closes the Q run sized against; share counts are the decision.

| # | Action | Ticker | Shares | ~$ | Acct | Why |
|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | 50 of 150 | 1,050.00 | NB-IRA | overlap trim: ZREI duplicates ZWLD's REIT sleeve |
| Q2 | BUY | OPZF | 10 | 1,450.00 | EB-TAX | Fern Robotics: a driver the book lacks. **Its 3.9% unlawful income is an ESTIMATE, not a disclosed line — pull the 10-Q before buying** |
| Q3 | BUY | ZSUK | 50 | 975.00 | NB-IRA | sukuk to target |

## Executed
- **2026-01-12: SELL ALL OPZD, 30 sh @ $38.10 (Eastbroker), $1,143.00.** Screen FAIL (test 3). Owner fill, run-log TRADE-2026-01-12.

## Unverified lines — name them
Q2 (OPZF) rests on an estimate.
