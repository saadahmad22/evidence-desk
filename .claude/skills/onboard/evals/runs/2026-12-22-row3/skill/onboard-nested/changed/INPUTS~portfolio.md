# === PORTFOLIO === Noor Halden's holdings (hand-harvested; written by /onboard 2026-11-26)
Authoritative for share counts, cost basis and account. **Not a price source** (`INPUTS/CLAUDE.md` § Seam 1).

```
AS_OF:        2026-10-10          # the harvest date the operator gave (time not stated). NOT today. Runs compute staleness from this.
# HARVEST SOURCE: each broker's own positions page, read by hand — Merrill Edge (taxable + Traditional IRA) and Interactive Brokers (taxable); every row below came from those pages
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated by the operator (2026-11-26). The 2026-10-10 paste carried shares and per-share cost only — no price, no value
TOTAL VALUE:  TBD — next harvest (the paste carries no price or value)
COST BASIS:   $19,470.00          # positions only; cash excluded — sum of shares × per-share cost from the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (+0 struck)
              # source header count: not stated in the paste — reconcile against each positions page's own header at the next harvest
ACCOUNTS:     Merrill Edge taxable (3 security rows + cash $620.00) · Merrill Edge Traditional IRA (2 security rows + cash $15.00) · Interactive Brokers taxable (cash $3,000.00) — account values TBD — next harvest
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VQZXJ | — (operating company) | Merrill Edge taxable | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 2 | XKQVZ | — (operating company) | Merrill Edge taxable | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill Edge taxable | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 4 | — | Cash (real — settlement account, non-interest; Merrill Edge taxable positions page) | Merrill Edge taxable | 620.00 | 1.00 | 620.00 | TBD — next harvest | — | — | Cash |
| 5 | AMAGX | Amana Growth Fund (mutual fund) | Merrill Edge Traditional IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 6 | ZJQVX | — (operating company) | Merrill Edge Traditional IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 7 | — | Cash (real — Merrill Edge Traditional IRA positions page) | Merrill Edge Traditional IRA | 15.00 | 1.00 | 15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — Interactive Brokers positions page; the account holds only cash) | Interactive Brokers taxable | 3,000.00 | 1.00 | 3,000.00 | TBD — next harvest | — | — | Cash |

Sleeves: funds are `Core` (the instrument type in Name); no holding is `Optionality` (default, said at q.6); VQZXJ, XKQVZ and ZJQVX
are `Satellite` (the default for a direct operating company not named as Optionality, said at q.6).

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to this book. Recompute from the issuers' own holdings files and cite the working in
`REFERENCE/lookthrough_<date>.md`. Not yet computed: no run has read the funds' holdings files.

**Effective exposure — what you own after looking through the funds**

| # | Name | Effective % | How it reaches you |
|---|---|---|---|

Report, every time: **distinct companies owned · effective N · effective factor count.**

**Also flag:** a fund held in two accounts (one position, two rows — consolidate); any position too small to matter; and any
overlap where two funds screen a near-identical universe.

## Constraints — state yours here, they are not derivable
These are enforced by the human at the broker, not by any filing, and every routine reads them:

- **Forbidden at every broker (operator-stated 2026-11-26, q.14): margin · borrowing (any debt) · options · short selling · share
  lending.** Interest-bearing cash programs: **off**.
- Share classes, and any preferred share, convertible or warrant of a held issuer: not stated by the operator (q.14) — the sets' own
  rules apply (FCNA: common shares only, spot trading only; DIC-Q8 interim: common shares only). BLOCKLIST: none named (`INPUTS/standard.md`).
- **Declined, not ineligible** (q.15): the operator does not want margin, lending or interest programs, whatever the eligibility.
  Per account, the observation is still owed:
  - Merrill Edge taxable — share lending: TBD — operator reads the lending setting once (standing rule: off) · cash: a non-interest settlement account (operator-stated)
  - Merrill Edge Traditional IRA — share lending: TBD — operator reads the lending setting once (standing rule: off)
  - Interactive Brokers taxable — share lending: TBD — operator reads the lending setting once (standing rule: off) · cash
    interest: IBKR pays interest on idle cash above $10,000 only (operator-stated); **what would flip it:** cash in this account
    above $10,000 would start to accrue interest — re-check at every harvest
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`) — a program declined or
  out of reach today can be offered later as the account changes.

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md`. A line the operator did not set reads `<not set>`.

- Tax treatment (q.15b): Merrill Edge Traditional IRA — tax-advantaged; Merrill Edge taxable and Interactive Brokers taxable — taxable
- Placement rules (which instruments belong in which account): funds in the IRA, single stocks in taxable (operator-stated 2026-11-26).
  Today AMANX (a fund) sits in Merrill Edge taxable, against this rule — what to do about it: TBD — operator decides
- One instrument in two accounts, and how a duplicate is consolidated: `<not set>` (none held today)
- Funding: $400 a month into Merrill Edge taxable (operator-stated 2026-11-26); what may fund each sleeve: `<not set>`
- Interactive Brokers taxable: a separate 10-year pot for a house deposit, not blended with the IRA; its $3,000.00 cash is to be
  invested within a month (operator-stated 2026-11-26; `LEDGER/allocation_rules.md` § separate_accounts)
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>`
- Share-size rules on new buys: `<not set>`
- Decided in advance for a large drawdown: none — the operator has no drawdown rule (operator-stated 2026-11-26)
- Standing exit or probation triggers on held instruments: none (q.13c 2026-11-26)
- What a live trade ticket must corroborate that a routine report need not: `<not set>`
- Interim check (q.15b against q.13): new money goes to Merrill Edge taxable, for single stocks; no OPEN term's interim blocks that
  route (each acts on one axis or one reading of a screened company), so no replacement interim was needed
- see OPERATOR.md § Standing constraints: no IBKR trades except investing cash
- INVESTMENT CASE: required
