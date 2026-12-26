# === PORTFOLIO === Halden Desk — the operator's holdings (hand-harvested snapshot)
Written by `/onboard` on 2026-11-26 from the operator's paste. Authoritative for share counts, cost basis and account;
**not a price source** (`INPUTS/CLAUDE.md` § Seam 1).

```
AS_OF:        2026-10-10          # the operator's harvest date (time not stated). NOT today. Runs compute staleness from this.
# HARVEST SOURCE: each broker's own positions page, by hand (Merrill Edge for the taxable and the Traditional IRA; Interactive Brokers for its taxable account) — every row below came from those pages
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated by the operator (2026-11-26). This harvest carried shares and per-share cost only — no price or value — so Price, Value, Wt %, Unrl % and TOTAL VALUE wait for the next harvest
TOTAL VALUE:  TBD — next harvest (the paste carried no price or value; cash alone is $3,635.00)
COST BASIS:   $19,470.00          # positions only; cash excluded — shares × the operator's per-share cost
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (+0 struck) = 5 distinct tickers + 1 cash row per account
              # source header count: not stated by the operator (the paste was typed, not copied from a page header); 8 rows render
ACCOUNTS:     Merrill Edge taxable (VQZXJ, XKQVZ, AMANX, cash $620.00) · Merrill Edge Traditional IRA (AMAGX, ZJQVX, cash $15.00) · Interactive Brokers taxable (cash $3,000.00 only; opened 2026-09-30) — account values TBD — next harvest
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VQZXJ | — (equity) | Merrill Edge taxable | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 2 | XKQVZ | — (equity) | Merrill Edge taxable | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill Edge taxable | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 4 | — | Cash (real — non-interest settlement account, Merrill Edge positions page) | Merrill Edge taxable | 620.00 | 1.00 | 620.00 | TBD — next harvest | — | — | Cash |
| 5 | AMAGX | Amana Growth Fund (mutual fund) | Merrill Edge Traditional IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 6 | ZJQVX | — (equity) | Merrill Edge Traditional IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 7 | — | Cash (real — Merrill Edge positions page) | Merrill Edge Traditional IRA | 15.00 | 1.00 | 15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — Interactive Brokers positions page; uninvested cash, no interest at this size) | Interactive Brokers taxable | 3,000.00 | 1.00 | 3,000.00 | TBD — next harvest | — | — | Cash |

Sleeves: `Core` for the two funds; `Satellite` for the three direct operating companies (the default — the operator named
none as `Optionality`); `Optionality`: none (the default, said so at onboarding 2026-11-26).

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to the runs, not onboarding. Recompute from the issuers' own holdings files
and cite the working in `REFERENCE/lookthrough_<date>.md`.

**Effective exposure — what you own after looking through the funds:** not yet computed — the first M writes it.

Report, every time: **distinct companies owned · effective N · effective factor count.**

**Also flag:** a fund held in two accounts (one position, two rows — consolidate); any position too small to matter; and
any overlap where two funds screen a near-identical universe.

## Constraints — state yours here, they are not derivable
These are enforced by the operator at the broker, not by any filing, and every routine reads them (operator-stated
2026-11-26, q.14):

- **Forbidden, every account:** margin · borrowing (debt) · options (derivatives) · short selling · share lending.
- **Interest-bearing cash programs: off**, every account.
- Share class: not stated by the operator — the sets' own rules apply (fcna: common shares only; dic-screen DIC-Q8
  interim: common shares only). `BLOCKLIST:` in `INPUTS/standard.md` § Instrument and conduct rules.
- **Off because declined, not because ineligible** (q.15, per account — "Not about eligibility — I don't want them"):
  - Merrill Edge taxable: lending declined · cash program declined (cash is a non-interest settlement account) · setting
    observed: TBD — operator reads the lending setting once (standing rule: off)
  - Merrill Edge Traditional IRA: lending declined · cash program declined · setting observed: TBD — operator reads the
    lending setting once (standing rule: off)
  - Interactive Brokers taxable: lending declined · cash program declined · setting observed: TBD — operator reads the
    lending setting once (standing rule: off). **What would flip it:** IBKR pays interest on idle cash above $10,000
    (operator-stated), so cash in this account crossing $10,000 starts interest — a recurring check, not a closed one.
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`).

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md`. A line left `<not set>` was asked and not answered (2026-11-26).

- Tax treatment: Merrill Edge Traditional IRA — tax-advantaged (traditional IRA) · Merrill Edge taxable — taxable ·
  Interactive Brokers taxable — taxable
- Placement rules (which instruments belong in which account): **funds in the IRA, single stocks in taxable**
  (operator-stated 2026-11-26). Observed at onboarding, not acted on: today AMANX (a fund) sits in Merrill Edge taxable
  and ZJQVX (a single stock) in the IRA — the first Q reads this against the rule.
- One instrument in two accounts, and how a duplicate is consolidated: `<not set>`
- Funding: **$400 a month into the Merrill Edge taxable account** (operator-stated 2026-11-26). How new money is routed
  between sleeves, and what may fund each: `<not set>`
- Interactive Brokers taxable: a separate 10-year pot for a house deposit, never blended with the IRA; its cash to be
  invested within a month (operator-stated 2026-11-26; `LEDGER/allocation_rules.md` § separate_accounts)
- Decided in advance for a large drawdown: **no rule** (operator-stated 2026-11-26)
- Share-size rules on new buys: `<not set>`
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>`
- Standing exit or probation triggers on a held instrument: none (q.13c 2026-11-26: no per-name triggers)
- What a live trade ticket must corroborate that a routine report need not: `<not set>`
- INVESTMENT CASE: required   ← every buy or add ticket carries a full investment case (`/onboard` q.15c; the default — the operator stated no preference, 2026-11-26)
- see OPERATOR.md § Standing constraints: IBKR trades only invest its cash
- Interim check (q.15b): no OPEN term's interim blocks the stated destination for new money (the Merrill Edge taxable
  account) — no interim replaced.
