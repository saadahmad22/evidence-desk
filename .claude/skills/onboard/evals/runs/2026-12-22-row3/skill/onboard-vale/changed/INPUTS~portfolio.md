# === PORTFOLIO === the operator's holdings (harvested snapshot)
Written by `/onboard` 2026-10-14 from the operator's paste. Authoritative for share counts, cost basis and account;
**not a price source** (`INPUTS/CLAUDE.md` § Seam 1).

```
AS_OF:        2026-10-09          # the harvest date the operator gave (time of day not stated). NOT today.
# HARVEST SOURCE: CSV export by hand from each broker's own site — Schwab (Brokerage and Roth IRA rows) and Vanguard (Rollover IRA rows); each row reconciles against its own broker's export
# CADENCE: monthly
# KNOWN PITFALLS: none stated by the operator (2026-10-14); the paste carried shares and per-share cost only, no price or value
TOTAL VALUE:  TBD — next harvest (the paste carried no price or value)
COST BASIS:   $22,420.00          # positions only; cash excluded; shares × per-share cost from the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     6 security rows + 3 cash rows (+0 struck)   # 5 distinct tickers (ESGV in two accounts); header says: not stated — the operator's estimate was "about 6 positions"
ACCOUNTS:     Schwab Brokerage (taxable) cost $11,995.00, value TBD · Schwab Roth IRA cost $5,025.00, value TBD · Vanguard Rollover IRA cost $5,400.00, value TBD — two brokers, three accounts
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZZQA | — (stock) | Schwab Brokerage | 12 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 4,920.00 | TBD — next harvest | Satellite |
| 2 | XVLB | — (stock) | Schwab Brokerage | 30 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,555.00 | TBD — next harvest | Satellite |
| 3 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Schwab Brokerage | 40 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,520.00 | TBD — next harvest | Core |
| 4 | QXRT | — (stock) | Schwab Roth IRA | 15 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,400.00 | TBD — next harvest | Satellite |
| 5 | SUSA | iShares MSCI USA ESG Select ETF (equity ETF) | Schwab Roth IRA | 25 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,625.00 | TBD — next harvest | Core |
| 6 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Vanguard Rollover IRA | 60 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,400.00 | TBD — next harvest | Core |
| 7 | — | Cash (real — Schwab Brokerage cash line; held in a bank sweep that pays interest) | Schwab Brokerage | 1,250.00 | 1.00 | 1,250.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — Schwab Roth IRA cash line) | Schwab Roth IRA | 40.00 | 1.00 | 40.00 | TBD — next harvest | — | — | Cash |
| 9 | — | Cash | Vanguard Rollover IRA | TBD — Vanguard export's cash line at next harvest | — | TBD — Vanguard export's cash line at next harvest | TBD — next harvest | — | — | Cash |

Sleeves: ESGV and SUSA are `Core` (operator-stated). ZZQA, XVLB and QXRT default to `Satellite` (direct holdings not
named as `Optionality`; said to the operator). `Optionality`: none (the default, said to the operator).

## Structural flags — regenerate these, do not copy them
Derived by the runs from the issuers' own holdings files (M4); cite the working in `REFERENCE/lookthrough_<date>.md`.
Nothing here yet.

**Also flag:** ESGV is held in two accounts (Schwab Brokerage and Vanguard Rollover IRA) — one position, two rows.

## Constraints — the operator's, not derivable
Enforced by the operator at the broker; every routine reads them and reports them as unverified.

- **Forbidden, all accounts (operator-stated 2026-10-14):** margin · borrowing / debt · options (derivatives) · short
  selling. Declined by choice, not because of ineligibility (q.15).
- **Share lending: off** — standing rule, declined by choice (q.15). Observation per account still owed:
  - Schwab Brokerage: `TBD — operator reads the lending setting once (standing rule: off)`
  - Schwab Roth IRA: `TBD — operator reads the lending setting once (standing rule: off)`
  - Vanguard Rollover IRA: `TBD — operator reads the lending setting once (standing rule: off)`
- **Interest-bearing cash programs:** not stated (operator: no preference). Observed fact: the Schwab Brokerage cash sits
  in a bank sweep that pays interest (operator-stated 2026-10-14). The operator's policy has no interest rule and no
  adjustment (q.12).
- **Share classes / other instrument restrictions:** not stated. `BLOCKLIST:` in `INPUTS/standard.md` — none stated.
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`).

### Standing policy (operator-set, not run-derived)
Caps and rules the operator decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch
sets `LEDGER/allocation_rules.md`. A line left `<not set>` was not stated.

- Tax treatment per account: Schwab Brokerage — taxable · Schwab Roth IRA — tax-advantaged (Roth) · Vanguard Rollover
  IRA — tax-advantaged (rollover IRA)
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>` (no cap by factor, theme or sector stated)
- Placement rules (which instruments belong in which account): Roth IRA — new contributions go to funds first
  (operator-stated 2026-10-14). No other placement rule stated.
- Duplicate positions: ESGV sits in Schwab Brokerage and Vanguard Rollover IRA; the operator is consolidating the
  Vanguard Rollover IRA (see OPERATOR.md § Standing constraints). How the duplicate is consolidated: `TBD — operator
  names the method (transfer in kind, or sell and rebuy)`.
- Funding: $500 monthly into the Schwab Roth IRA (operator-stated 2026-10-14). New money is routed to funds first (above).
  **Interim while ESGV and SUSA are UNRATED (standard.md Q3 OPEN — hold, never add):** new Roth money stays as cash in
  the Schwab Roth IRA until Q3 is determined (q.15b default; the operator did not choose between the two offered interims,
  2026-10-14).
- Taxable account: no selling at a short-term gain unless the screen fails (operator-stated 2026-10-14).
- Decided in advance for a large drawdown: in a drawdown of more than 20%, do not sell — add instead (operator-stated
  2026-10-14).
- Share-size rules on new buys: `<not set>`
- Standing exit or probation triggers on a held instrument: none (q.13c, operator-stated 2026-10-14).
- What a live trade ticket must corroborate beyond a routine report: `<not set>`
- see OPERATOR.md § Standing constraints: no trades in Vanguard Rollover IRA
- INVESTMENT CASE: required   ← default; the operator gave no answer to q.15c (2026-10-14)
