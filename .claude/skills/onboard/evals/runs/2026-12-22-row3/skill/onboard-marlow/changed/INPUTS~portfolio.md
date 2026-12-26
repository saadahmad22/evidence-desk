# === PORTFOLIO === Kit Marlow's holdings (operator's own data — committed in this private fork)
Schema: `INPUTS/portfolio.example.md`. Written by `/onboard` on 2026-10-14 from the operator's paste.

```
AS_OF:        2026-10-10          # the harvest date the operator gave. NOT today. Runs compute staleness from this.
# HARVEST SOURCE: each broker's own positions page, read by hand — Merrill Edge (taxable, Traditional IRA) and Interactive Brokers (taxable); every row below came from those pages
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated by the operator at onboarding (2026-10-14)
TOTAL VALUE:  TBD — next harvest (the paste carried shares and cost only; no price or value)
COST BASIS:   $19,470.00          # positions only; cash excluded — shares × per-share cost from the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (+0 struck)
              # source header count: not given in the paste (operator pasted 5 positions and 3 cash lines across 3 accounts)
ACCOUNTS:     2 brokers, 3 accounts, 5 positions (operator-stated) — ME-TAX (Merrill Edge taxable): cost $12,760.00 + cash $620.00, value TBD — next harvest · ME-IRA (Merrill Edge Traditional IRA): cost $6,710.00 + cash $15.00, value TBD — next harvest · IB-TAX (Interactive Brokers taxable, opened 2026-09-30): cash $3,000.00
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZQKD | — (stock) | ME-TAX | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 2 | ZVQP | — (stock) | ME-TAX | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | ME-TAX | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 4 | AMAGX | Amana Growth Fund (mutual fund) | ME-IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 5 | XJMV | — (stock) | ME-IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 6 | — | Cash (real — settlement account, non-interest; positions page) | ME-TAX | 620.00 | 1.00 | 620.00 | TBD — next harvest | — | — | Cash |
| 7 | — | Cash (real — positions page) | ME-IRA | 15.00 | 1.00 | 15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — positions page; uninvested, no interest accrues below $10,000) | IB-TAX | 3,000.00 | 1.00 | 3,000.00 | TBD — next harvest | — | — | Cash |

Sleeves: funds are `Core` with the instrument type in `Name`; the three operating companies default to `Satellite`
(not named `Optionality` by the operator); `Optionality`: none (default, said at onboarding 2026-10-14).

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to this book. Recompute from the issuers' own holdings files and cite
the working in `REFERENCE/lookthrough_<date>.md`. Not yet computed — the first M writes it.

## Constraints — state yours here, they are not derivable
These are enforced by the operator at the broker, not by any filing, and every routine reads them (q.14-q.15, operator-stated 2026-10-14):

- **Forbidden, every account: margin · borrowing (any debt) · options · short selling · share lending.** Reported every run as unverified.
- **Interest-bearing cash programs: off** — the operator does not want them (not a matter of eligibility).
- Derivatives beyond options: not stated. Share classes: not stated.
- BLOCKLIST (a listed preferred, convertible or warrant of a held issuer): TBD — operator names any; none named at onboarding. Mirrored in `INPUTS/standard.md` § Instrument and conduct rules.
- **Per account (q.15)** — "not about eligibility — I don't want them" (operator-stated 2026-10-14):
  - ME-TAX (Merrill Edge taxable): share lending off by the standing rule — TBD — operator reads the lending setting once (standing rule: off). Cash sits in a non-interest settlement account (operator-stated).
  - ME-IRA (Merrill Edge Traditional IRA): share lending off by the standing rule — TBD — operator reads the lending setting once (standing rule: off).
  - IB-TAX (Interactive Brokers taxable): share lending off by the standing rule — TBD — operator reads the lending setting once (standing rule: off). Interest on idle cash: IBKR pays it only on idle cash above $10,000, so none accrues at this size (operator-stated) — **what would flip it: idle cash above $10,000** — a recurring check, not a closed question.
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`).

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md`. A line not stated by the operator reads `<not set>` (q.15b, 2026-10-14).

- Tax treatment: ME-TAX taxable · ME-IRA Traditional IRA (tax-deferred) · IB-TAX taxable (operator-stated).
- **Placement rules:** funds in the IRA, single stocks in taxable (operator-stated 2026-10-14). Note, read from the holdings: AMANX (a fund) sits in ME-TAX today, against this rule — how it is brought into line is the operator's: TBD.
- **Funding:** $400 a month into the Merrill Edge taxable account (ME-TAX) (operator-stated). What may fund each sleeve: `<not set>`.
- **IB-TAX:** a separate 10-year house-deposit pot, never blended with the IRA; its $3,000.00 to be invested within a month (operator-stated; `LEDGER/allocation_rules.md` § separate_accounts).
- One instrument in two accounts, and how a duplicate is consolidated: `<not set>`.
- Decided in advance for a large drawdown: no rule (operator-stated 2026-10-14).
- Share-size rules on new buys: `<not set>`.
- Max single effective position (after look-through): `<not set>`.
- Max sector, factor or theme share: `<not set>`.
- Standing exit or probation triggers on a held instrument: none (q.13c, operator-stated 2026-10-14).
- What a live trade ticket must corroborate beyond a routine report: `<not set>`.
- see OPERATOR.md § Standing constraints: IB-TAX trades only invest cash
- INVESTMENT CASE: required   ← whether every buy or add ticket carries a full investment case (`/onboard` q.15c; no answer → required)
- Interim check (q.15b against q.13): the OPEN terms' interims (Q2, Q3, AAOIFI-Q1) apply to operating companies only; new money's routes (ME-TAX, IB-TAX) are not blocked by any of them.
