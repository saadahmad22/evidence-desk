# === TRADES === the current action list
**Lane 2 — always a pull request. This moves money.** Analysis, not advice.

## ORDER TICKET — T-2026-01-14 · priced 2026-01-14 3:08 PM EST (intraday) · about 50 min to the 16:00 ET close
Share counts are the Q-2026-Q1 decision. Dollar figures are at the intraday quote and will drift to the fill. The working is in `TESTS/RUN_T-2026-01-14.md`.

| # | Action | Ticker | Shares | ~$ at live | Acct | Status |
|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | **50** of 150 | 1,042.50 (@ 20.85) | NB-IRA | ready |
| Q3 | BUY | ZSUK | **50** | 971.00 (@ 19.42) | NB-IRA | ready: covered by the 1,850.00 cash the account already holds, so it does not wait on Q1's proceeds |
| Q2 | BUY | OPZF | 10 | 1,512.00 (@ 151.20) | EB-TAX | **NOT READY: two blockers.** (1) *Unverified:* test 3 (3.9%) is an ESTIMATE. This run did not check the 10-Q the line is conditioned on (scope: prices only); it is queued to X at priority 1. (2) *Unfunded:* EB-TAX holds 1,143.00 (the OPZD proceeds), which buys 7 shares at 151.20, not 10, leaving it 369.00 short. The account is cash-only with no margin, and IRA cash cannot fund a taxable buy. Re-sizing would change the Q decision; this run does not make that change. |

After Q1 + Q3, cash is 1,921.50 in NB-IRA and 1,143.00 in EB-TAX (unchanged while Q2 waits). The OPZC price trigger fired today ($75.20 puts test 2 at 31.5%, over the 30% limit). OPZC is not on this ticket, and no line is added for it (`TESTS/RUN_T-2026-01-14.md` §4).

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
