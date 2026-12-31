# === PORTFOLIO ===

```
AS_OF:        2026-10-10
# HARVEST SOURCE: each broker's positions page, copied by hand (Merrill Edge, Interactive Brokers)
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated. This harvest gave shares and per-share cost only: no prices or market values.
TOTAL VALUE:  TBD — next harvest
COST BASIS:   $19,470.00   (positions only, shares × stated per-share cost; cash excluded)
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (source header count not given)
ACCOUNTS:     Merrill Edge taxable (3 positions + $620.00 cash) · Merrill Edge Traditional IRA (2 positions + $15.00 cash) · Interactive Brokers taxable (cash $3,000.00) · account values TBD — next harvest
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VQZXJ | — (company shares) | Merrill taxable | 4 | TBD | TBD | TBD | 2,440.00 | TBD | Satellite |
| 2 | XKQVZ | — (company shares) | Merrill taxable | 3 | TBD | TBD | TBD | 2,640.00 | TBD | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill taxable | 120 | TBD | TBD | TBD | 7,680.00 | TBD | Core |
| 4 | — | Cash (non-interest settlement account, operator-stated) | Merrill taxable | — | — | 620.00 | TBD | — | — | Cash |
| 5 | AMAGX | Amana Growth Fund (mutual fund) | Merrill IRA | 80 | TBD | TBD | TBD | 5,800.00 | TBD | Core |
| 6 | ZJQVX | — (company shares) | Merrill IRA | 2 | TBD | TBD | TBD | 910.00 | TBD | Satellite |
| 7 | — | Cash (operator-stated) | Merrill IRA | — | — | 15.00 | TBD | — | — | Cash |
| 8 | — | Cash (idle; interest only above $10,000, operator-stated) | IBKR taxable | — | — | 3,000.00 | TBD | — | — | Cash |

## Structural flags
Not computed at onboarding: no prices, and no look-through until the first M. No holding was named as a small long-shot bet (`Optionality`: none, the default).

## Constraints
Enforced by the operator at the broker, not by any filing. All operator-stated 2026-11-26; none verified on a broker page.

- **Never:** margin, any borrowing, options, short selling, share lending.
- **Interest-bearing cash programs: off.**
- These are the operator's choice, not ineligibility.
- Share-lending setting read and seen off: Merrill taxable TBD · Merrill IRA TBD · IBKR TBD — the operator reads each once (standing rule: off).
- Re-verify account settings on a schedule (`/verify-conduct`): each harvest until the three settings above have been read, then quarterly.
- A preferred share or other listed security of a held company the operator never wants: none named.

### Standing policy (operator-set, not run-derived)
- Accounts: Merrill Edge taxable (ordinary) · Merrill Edge Traditional IRA (tax-deferred retirement) · Interactive Brokers taxable (separate 10-year house-deposit pot, not blended with the IRA).
- Placement rules: funds in the IRA, single stocks in taxable. Today AMANX (fund) sits in taxable and ZJQVX (single company) in the IRA; whether to move them: TBD.
- Funding: $400 a month into the Merrill taxable account. Split between sleeves: TBD.
- One instrument in two accounts: TBD.
- Decided in advance for a large drawdown: none (operator, 2026-11-26)
- Max single effective position: `<not set>`
- Max sector or factor share: `<not set>`
- Share-size rules on new buys: `<not set>` · exit or probation trigger on a fund: `<not set>` · extra ticket corroboration: `<not set>`
- INVESTMENT CASE: required
- see OPERATOR.md § Standing constraints: no IBKR trades but investing
