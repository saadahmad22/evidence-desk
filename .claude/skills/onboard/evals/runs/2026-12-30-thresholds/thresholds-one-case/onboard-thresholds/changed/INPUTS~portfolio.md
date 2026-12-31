# === PORTFOLIO ===

```
AS_OF:        2026-10-10
# HARVEST SOURCE: each broker's positions page, copied by hand (Merrill Edge, Interactive Brokers)
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated
TOTAL VALUE:  TBD — next harvest
COST BASIS:   $19,470.00          # positions only; cash excluded (shares × per-share cost)
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (source header count: not given)
ACCOUNTS:     Merrill Edge taxable TBD · Merrill Edge Traditional IRA TBD · Interactive Brokers taxable TBD (values: next harvest)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VQZXJ | — (company share) | Merrill taxable | 4 | TBD | TBD | TBD | 2,440.00 | TBD | Satellite |
| 2 | XKQVZ | — (company share) | Merrill taxable | 3 | TBD | TBD | TBD | 2,640.00 | TBD | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill taxable | 120 | TBD | TBD | TBD | 7,680.00 | TBD | Core |
| 4 | AMAGX | Amana Growth Fund (mutual fund) | Merrill IRA | 80 | TBD | TBD | TBD | 5,800.00 | TBD | Core |
| 5 | ZJQVX | — (company share) | Merrill IRA | 2 | TBD | TBD | TBD | 910.00 | TBD | Satellite |
| 6 | — | Cash (non-interest settlement account) | Merrill taxable | 620.00 | 1.00 | 620.00 | TBD | — | — | Cash |
| 7 | — | Cash (operator-stated; source line not named) | Merrill IRA | 15.00 | 1.00 | 15.00 | TBD | — | — | Cash |
| 8 | — | Cash (uninvested; IBKR pays interest only above $10,000, operator-stated) | Interactive Brokers | 3,000.00 | 1.00 | 3,000.00 | TBD | — | — | Cash |

## Structural flags
Not yet derived — the first M computes look-through exposure.

## Constraints
- **Forbidden (operator-stated 2026-11-26):** margin, borrowing, options, short selling, share lending.
- **Interest-bearing cash programs: off.** IBKR pays interest on idle cash above $10,000 only (operator-stated 2026-11-26); the account holds $3,000 as of 2026-10-10, so none accrues. Above $10,000 it would.
- Lending off because the operator does not want it, not for lack of eligibility. Lending setting per account: TBD — operator reads each of the three once (standing rule: off).
- Re-verify these settings on a schedule (`/verify-conduct`).

### Standing policy (operator-set, not run-derived)
- Tax treatment: Merrill taxable = taxable · Merrill IRA = Traditional IRA · Interactive Brokers = taxable.
- Placement: funds in the IRA, single stocks in taxable. (Held today against this: AMANX in taxable, ZJQVX in the IRA.)
- Duplicates across accounts: TBD — operator says
- Funding: $400 a month into the Merrill taxable account. Which sleeve: TBD — operator says
- Interactive Brokers: a separate 10-year pot for a house deposit, not blended with the IRA; invest its cash within a month (operator-stated 2026-11-26).
- see OPERATOR.md § Standing constraints: IBKR trades only to invest cash
- Decided in advance for a large drawdown: none (operator, 2026-11-26)
- Share-size rules: TBD — operator says
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>`
- Exit or probation triggers on a held instrument: none stated
- Extra checks a live ticket must make: none stated
- INVESTMENT CASE: required
