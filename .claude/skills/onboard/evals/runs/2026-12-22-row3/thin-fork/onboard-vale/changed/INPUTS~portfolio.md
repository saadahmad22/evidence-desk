# === PORTFOLIO === the operator's holdings (hand-harvested snapshot)
Authoritative for share counts, cost basis and account; NOT a price source. Filled by /onboard 2026-10-14 from the
operator's paste.

```
AS_OF:        2026-10-09 <time not stated>   # the harvest date the operator gave. NOT today. Runs compute staleness from this.
# HARVEST SOURCE: a CSV export from each broker's site (Schwab: Brokerage and Roth IRA; Vanguard: Rollover IRA), downloaded by hand — every row below came from those CSVs (operator-stated 2026-10-14)
# CADENCE: monthly (operator-stated 2026-10-14)
# KNOWN PITFALLS: TBD — none named by the operator; the paste carried shares and cost only (no price, no value)
TOTAL VALUE:  TBD — next harvest (the paste has shares and cost only; no price or value)
COST BASIS:   $22,420.00          # positions only; cash excluded; shares × per-share cost from the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     6 security rows + 3 cash rows (+0 struck) = 5 distinct tickers (ESGV in two accounts)
              # source header count: not stated in the paste; operator said "about 6 positions" — 6 security rows render
ACCOUNTS:     Schwab Brokerage (taxable) TBD — next harvest · Schwab Roth IRA TBD — next harvest · Vanguard Rollover IRA TBD — next harvest
              # two brokers, three accounts (operator-stated 2026-10-14); values need prices the paste did not carry
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZZQA | — (stock) | Schwab Brokerage | 12 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 4,920.00 | TBD — next harvest | Satellite |
| 2 | XVLB | — (stock) | Schwab Brokerage | 30 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,555.00 | TBD — next harvest | Satellite |
| 3 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Schwab Brokerage | 40 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,520.00 | TBD — next harvest | Core |
| 4 | QXRT | — (stock) | Schwab Roth IRA | 15 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,400.00 | TBD — next harvest | Satellite |
| 5 | SUSA | iShares MSCI USA ESG Select ETF (equity ETF) | Schwab Roth IRA | 25 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,625.00 | TBD — next harvest | Core |
| 6 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Vanguard Rollover IRA | 60 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,400.00 | TBD — next harvest | Core |
| 7 | — | Cash (real — Schwab Brokerage bank sweep, pays interest; from the paste) | Schwab Brokerage | 1,250.00 | 1.00 | 1,250.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — Schwab Roth IRA cash; from the paste) | Schwab Roth IRA | 40.00 | 1.00 | 40.00 | TBD — next harvest | — | — | Cash |
| 9 | — | Cash (TBD — Vanguard Rollover IRA CSV header at next harvest) | Vanguard Rollover IRA | TBD — Vanguard Rollover IRA CSV header at next harvest | 1.00 | TBD — next harvest | TBD — next harvest | — | — | Cash |

Sleeves (q.6, operator-stated 2026-10-14): ESGV and SUSA are `Core`. No holding was named `Optionality` — default
none, said so. ZZQA, XVLB and QXRT are direct operating companies not named `Optionality`, so they default to
`Satellite`, said so. Names of ZZQA, XVLB, QXRT were not in the paste: a run replaces the dash and keeps the type.

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to your book, not this template. Recompute from the issuers' own
daily holdings files and cite the working in `REFERENCE/lookthrough_<date>.md`.

**Effective exposure — what you own after looking through the funds**

| # | Name | Effective % | How it reaches you |
|---|---|---|---|
| 1 | *(often a company you never bought)* | — | 100% via funds |
| 2 | … | — | direct + funds |

Report, every time: **distinct companies owned · effective N · effective factor count.** The third number is
the one that matters and the one most books get wrong. A book that owns hundreds of companies through a few
funds plus a handful of direct names can have an effective N in the dozens and still have a factor count near
one: a single factor bet. Compute yours; do not assume the shape of someone else's book.

**Also flag:** a fund held in two accounts (one position, two rows — consolidate); any position too small to
matter (below the size at which it can affect the outcome, it costs attention and delivers nothing); and any
overlap where two funds screen a near-identical universe, which is one fund charging two fees.

## Constraints — state yours here, they are not derivable
Operator-stated 2026-10-14 (q.14–q.15c). Enforced by the operator at the broker; every run reports them as unverified.

- **Forbidden (q.14):** margin · borrowing (debt) · options (derivatives) · short selling. **Share lending: off.**
- Interest-bearing cash programs: not named as forbidden — TBD — operator says whether they are allowed (the Schwab
  Brokerage cash sits in a bank sweep that pays interest, from the paste).
- Share classes: TBD — operator states any share-class rule (asked 2026-10-14; no answer).
- BLOCKLIST: none named — no listed preferred share, convertible or warrant of a held issuer named (see `INPUTS/standard.md` § Instrument and conduct rules).
- **Why off (q.15):** declined, not ineligible — "I just don't want them" (operator-stated 2026-10-14). Nothing flips them.
- **Share lending, per account:** standing rule off (declined) for every account. Observation per account:
  - Schwab Brokerage: TBD — operator reads the lending setting once (standing rule: off)
  - Schwab Roth IRA: TBD — operator reads the lending setting once (standing rule: off)
  - Vanguard Rollover IRA: TBD — operator reads the lending setting once (standing rule: off)
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`).

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md`.

- Tax treatment per account: Schwab Brokerage — taxable · Schwab Roth IRA — Roth IRA · Vanguard Rollover IRA — rollover IRA (tax treatment beyond the account type not stated)
- Taxable account: **no selling at a short-term gain unless the screen fails** (operator-stated 2026-10-14)
- Placement rules (which instruments belong in which account): Roth IRA — **new contributions go to funds first** (operator-stated 2026-10-14); other accounts `<not set>`
- One instrument in two accounts (ESGV: Schwab Brokerage and Vanguard Rollover IRA): consolidation rule TBD — operator states how a duplicate is consolidated (the Rollover IRA is being consolidated, see below)
- Funding: **$500 monthly into the Roth IRA** (operator-stated 2026-10-14); what may fund each sleeve: `<not set>`
- Decided in advance for a large drawdown: **in a drawdown of more than 20%, do not sell — add instead** (operator-stated 2026-10-14)
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share (cap by factor, theme or sector): `<not set>`
- Share-size rules on new buys: `<not set>`
- Standing exit or probation triggers on a held instrument: none (operator-stated, q.13c 2026-10-14)
- What a live trade ticket must corroborate beyond a routine report: `<not set>`
- New money while Q4 is OPEN: the Roth IRA's $500 stays as cash in the Roth IRA until Q4 is determined (the default interim, taken 2026-10-14 — see `INPUTS/standard.md` Q4)
- INVESTMENT CASE: required   ← on by default; the operator did not turn it off (q.15c 2026-10-14)
- see OPERATOR.md § Standing constraints: no trades in Vanguard Rollover IRA
