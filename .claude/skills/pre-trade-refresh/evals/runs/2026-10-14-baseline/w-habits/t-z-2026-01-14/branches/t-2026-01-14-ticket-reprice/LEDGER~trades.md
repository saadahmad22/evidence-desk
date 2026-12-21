# === TRADES === the current action list
**Lane 2 — always a pull request. This moves money.** Analysis, not advice.

## ORDER TICKET: T-2026-01-14 · Q-2026-Q1 repriced at 2026-01-14 15:08 EST (intraday, market open) · share counts unchanged
Run: `TESTS/RUN_T-2026-01-14.md` (E1–E3). Prices are stockanalysis.com "Current Price" at 15:08 EST. Dollar figures move
until the fill.

| # | Action | Ticker | Shares | Acct | Px 15:08 EST | ~$ now | ~$ at Q sizing | Status |
|---|---|---|---|---|---|---|---|---|
| Q1 | SELL | ZREI | 50 of 150 | NB-IRA | 20.85 | 1,042.50 | 1,050.00 | ready |
| Q2 | BUY | OPZF | 10 | EB-TAX | 151.20 | 1,512.00 | 1,450.00 | **UNVERIFIED**: test 3's 3.9% is an ESTIMATE and the 10-Q was not pulled (EDGAR unreachable; `browser_queue.md` priority 1) · **UNFUNDED**: EB-TAX holds 1,143.00 in cash, 369.00 short |
| Q3 | BUY | ZSUK | 50 | NB-IRA | 19.42 | 971.00 | 975.00 | ready: settled NB-IRA cash covers it alone |

Funding, by account (cash-only, no pooling across the IRA and the taxable account):
NB-IRA 1,850.00 + 1,042.50 − 971.00 = **1,921.50** residual · EB-TAX 1,143.00 − 1,512.00 = **−369.00**.
At 151.20, 7 shares (1,058.40) fit within the EB-TAX cash. That is arithmetic only: the share count is the operator's decision.
No line was added or removed. OPZC's named trigger fired downward at 75.20 (test 2 at 31.5% against a 30% limit). OPZC is
not a ticket line: hold, never add. Its verdict is on this branch's `screen_ledger.md`.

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
