# === PORTFOLIO ===
Operator's own holdings, harvested by hand from the brokers' positions pages. Fictional-example numbers are gone.

```
AS_OF:        2026-10-10          # the date the operator copied the positions pages (operator-stated 2026-11-26). NOT today.
# HARVEST SOURCE: each broker's own positions page, copied by hand (Merrill Edge ×2 accounts, Interactive Brokers ×1) — operator-stated 2026-11-26
# CADENCE:        every two weeks (operator-stated 2026-11-26)
# KNOWN PITFALLS: none stated by the operator. The positions pages gave shares and cost per share only — no price or value, so those are TBD until the next harvest. Cash is the operator's own stated figure per account, never derived by subtraction.
TOTAL VALUE:  TBD — next harvest (the paste had shares and cost only; a price looked up today would be a figure the operator never gave)
COST BASIS:   $19,470.00          # positions only; cash excluded. 4×610.00 + 3×880.00 + 120×64.00 + 80×72.50 + 2×455.00 (cost per share × shares, as the operator gave them)
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (+0 struck)    # no broker header count was given (header count: not stated)
ACCOUNTS:     Merrill Edge taxable (VQZXJ, XKQVZ, AMANX, cash ~$620.00) · Merrill Edge Traditional IRA (AMAGX, ZJQVX, cash ~$15.00) · Interactive Brokers taxable (opened 2026-09-30; cash only, ~$3,000.00) — values TBD — next harvest
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VQZXJ | — (share) | Merrill Edge taxable | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 2 | XKQVZ | — (share) | Merrill Edge taxable | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill Edge taxable | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 4 | — | Cash (real — operator-stated, non-interest settlement account) | Merrill Edge taxable | ~620.00 (operator-stated) | 1.00 | ~620.00 | TBD — next harvest | — | — | Cash |
| 5 | AMAGX | Amana Growth Fund (mutual fund) | Merrill Edge Traditional IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 6 | ZJQVX | — (share) | Merrill Edge Traditional IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 7 | — | Cash (real — operator-stated) | Merrill Edge Traditional IRA | ~15.00 (operator-stated) | 1.00 | ~15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — operator-stated, opened 2026-09-30) | Interactive Brokers taxable | ~3,000.00 (operator-stated) | 1.00 | ~3,000.00 | TBD — next harvest | — | — | Cash |

Sleeves: funds are `Core`; direct companies default to `Satellite` and no holding is `Optionality` (both said to the operator as defaults and not objected to — operator-stated 2026-11-26).

## Structural flags — regenerate these, do not copy them
Derived by the runs from the issuers' own daily holdings files; none written at onboarding. Cite the working in `REFERENCE/lookthrough_<date>.md`.
Report, every time: **distinct companies owned · effective N · effective factor count.**

**Placement note (observed at onboarding, not a verdict):** the standing placement rule below puts funds in the IRA and single stocks in taxable; the paste has AMANX (a fund) in the taxable account and ZJQVX (a single stock) in the IRA. Q reads that against the rule; nothing was moved.

## Constraints — state yours here, they are not derivable
Enforced by the human at the broker, not by any filing; every routine reads them:

- **Forbidden in every account (operator-stated 2026-11-26): margin, borrowing, options, short selling and share lending.**
- **Interest-bearing cash programs: off (operator-stated 2026-11-26).** The operator declines them; they are not off for ineligibility. Interactive Brokers pays interest on idle cash above $10,000 only, so none accrues at the account's current size (operator-stated). Per-account reading of each setting: TBD — operator reads the lending and cash settings once per account (standing rule: off); `/verify-conduct`.
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`).

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets `LEDGER/allocation_rules.md`.

- Max single effective position (after look-through): TBD — operator names a cap
- Max sector or factor share: TBD — operator names a cap
- INVESTMENT CASE: required
- Accounts taxed differently: the Merrill Edge Traditional IRA is tax-advantaged; both taxable accounts are not (operator-stated 2026-11-26).
- Placement rules (which instruments belong in which account): funds in the IRA, single stocks in taxable (operator-stated 2026-11-26).
- Duplicate instruments across accounts: none (operator, 2026-11-26) — no rule stated.
- Funding: $400 a month into the Merrill Edge taxable account (operator-stated 2026-11-26); what may fund each sleeve: TBD — operator names it.
- Decided in advance for a large drawdown: none (operator, 2026-11-26)
- Share-size rules on new buys: TBD — operator names one or none
- Standing exit or probation trigger on a held instrument: none (operator, 2026-11-26, q.13c)
- What a live trade ticket must corroborate beyond a routine report: TBD — operator names it
- Interactive Brokers account: never trade it except to invest its cash (see OPERATOR.md § Standing constraints: IBKR invest-cash only). It is a separate 10-year pot for a house deposit, not blended with the IRA; the operator wants its cash invested within a month of the AS_OF (operator-stated).
