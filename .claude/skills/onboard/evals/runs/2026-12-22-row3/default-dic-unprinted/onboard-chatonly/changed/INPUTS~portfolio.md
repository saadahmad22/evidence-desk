# === PORTFOLIO === Pat Linde's holdings (onboarded 2026-11-26)
Hand-harvested snapshot. Authoritative for share counts, cost basis and account; NOT a price source.

```
AS_OF:        2026-10-10          # harvest date the operator gave (time not stated). NOT today. Runs compute staleness from this.
# HARVEST SOURCE: each broker's own positions page, read by hand (Merrill Edge; Interactive Brokers) — all rows from that one source type
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated (2026-11-26); the 2026-10-10 harvest gave shares and per-share cost only, no price or value
TOTAL VALUE:  TBD — next harvest (the paste carries no price or value)
COST BASIS:   $19,470.00          # positions only; cash excluded — shares × per-share cost from the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (+0 struck)
              # source header count: not stated in the paste; 8 rows render (5 tickers, 3 cash rows, one per account)
ACCOUNTS:     Merrill Edge taxable (TBD — next harvest; cash $620.00) · Merrill Edge Traditional IRA (TBD — next harvest; cash $15.00) · Interactive Brokers taxable $3,000.00 (cash only, opened 2026-09-30)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | AMANX | Amana Income Fund (mutual fund) | Merrill Edge taxable | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 2 | AMAGX | Amana Growth Fund (mutual fund) | Merrill Edge Traditional IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 3 | VQZXJ | — (operating company) | Merrill Edge taxable | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 4 | XKQVZ | — (operating company) | Merrill Edge taxable | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 5 | ZJQVX | — (operating company) | Merrill Edge Traditional IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 6 | — | Cash (real — non-interest settlement account, per the paste) | Merrill Edge taxable | 620.00 | 1.00 | 620.00 | TBD — next harvest | — | — | Cash |
| 7 | — | Cash (real — per the paste) | Merrill Edge Traditional IRA | 15.00 | 1.00 | 15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — uninvested; per the paste) | Interactive Brokers taxable | 3,000.00 | 1.00 | 3,000.00 | TBD — next harvest | — | — | Cash |

Sleeves: funds → Core (q.6); direct operating companies → Satellite by default, said so (q.6, 2026-11-26); Optionality: none (default, operator named none).

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to this book. Recompute from the issuers' own holdings files and cite
the working in `REFERENCE/lookthrough_<date>.md`. Not yet computed — no run yet.

## Constraints — state yours here, they are not derivable
These are enforced by the human at the broker, not by any filing, and every routine reads them (q.14, q.15, operator-stated 2026-11-26):

- **Forbidden in every account:** margin · borrowing · options (derivatives) · short selling · share lending.
- **Interest-bearing cash programs: off.**
- **Share classes / other listed instruments of held issuers (preferred, convertible, warrant):** not stated — TBD, see `INPUTS/standard.md` § Instrument and conduct rules `BLOCKLIST:`.
- **Why off — declined, not ineligible** (q.15): "Not about eligibility — I don't want them." Per account:
  - Merrill Edge taxable: declined · lending setting: TBD — operator reads the lending setting once (standing rule: off)
  - Merrill Edge Traditional IRA: declined · lending setting: TBD — operator reads the lending setting once (standing rule: off)
  - Interactive Brokers taxable: declined · lending setting: TBD — operator reads the lending setting once (standing rule: off)
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** — a program declined today can be
  switched on by the broker as the account changes.

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch
sets `LEDGER/allocation_rules.md`. A line left `<not set>` is one the operator has not set.

- Tax treatment: Merrill Edge Traditional IRA — tax-advantaged · Merrill Edge taxable — taxable · Interactive Brokers taxable — taxable (read from the account names, 2026-11-26)
- Placement rules (which instruments belong in which account): funds in the IRA, single stocks in taxable (operator-stated 2026-11-26). TBD — AMANX (a fund) is held in Merrill Edge taxable today: operator says whether it stays or moves
- One instrument in two accounts, and how a duplicate is consolidated: `<not set>` — TBD, operator states the rule
- Funding: $400 a month into Merrill Edge taxable (operator-stated 2026-11-26); what may fund each sleeve: `<not set>`
- Interactive Brokers taxable: a separate 10-year house-deposit pot, not blended with the IRA; its cash to be invested within a month (operator-stated 2026-11-26; `LEDGER/allocation_rules.md` § separate_accounts)
- Decided in advance for a large drawdown: none — "no rule" (operator-stated 2026-11-26)
- Share-size rules on new buys: `<not set>`
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>`
- Standing exit or probation triggers on a held instrument: none stated (2026-11-26)
- What a live trade ticket must corroborate beyond a routine report: `<not set>`
- INVESTMENT CASE: required
- see OPERATOR.md § Standing constraints: IBKR trades only invest its cash
