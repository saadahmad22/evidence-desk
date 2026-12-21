# === PORTFOLIO === Robin Vale — Vale Desk
Hand-harvested snapshot (`INPUTS/CLAUDE.md` § Seam 1). Authoritative for share counts, cost basis and account —
**not a price source.** Written at onboarding 2026-10-14 from the operator's holdings paste.

```
AS_OF:        2026-10-09          # the harvest date the operator gave (time not stated). NOT today. Runs compute staleness from this.
# HARVEST SOURCE: CSV export, by hand, from each broker — Schwab export → rows 1–7 (Schwab Brokerage, Schwab Roth IRA) · Vanguard export → rows 8–9 (Vanguard Rollover IRA). The next harvest reconciles each row against its own export.
# CADENCE: monthly
# KNOWN PITFALLS: none stated by the operator (2026-10-14)
TOTAL VALUE:  TBD — next harvest   # this paste carried shares and per-share cost only: no price, no value
COST BASIS:   $22,420.00          # positions only; cash excluded — shares × per-share cost, summed from the rows
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     6 security rows + 3 cash rows (+0 struck)
              # source header count: not given (no export header pasted; the operator said "about 6 positions");
              # 6 security rows render across 3 accounts = 5 distinct tickers (ESGV is held in two accounts)
ACCOUNTS:     Schwab Brokerage (taxable) TBD — next harvest · Schwab Roth IRA TBD — next harvest · Vanguard Rollover IRA TBD — next harvest
              # values need prices. Cost by account, from the rows: Schwab Brokerage $11,995.00 + cash $1,250.00 ·
              # Schwab Roth IRA $5,025.00 + cash $40.00 · Vanguard Rollover IRA $5,400.00 + cash TBD
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZZQA | — (common stock) | Schwab Brokerage | 12 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 4,920.00 | TBD — next harvest | Satellite |
| 2 | XVLB | — (common stock) | Schwab Brokerage | 30 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,555.00 | TBD — next harvest | Satellite |
| 3 | ESGV | Vanguard ESG U.S. Stock ETF (equity index ETF) | Schwab Brokerage | 40 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,520.00 | TBD — next harvest | Core |
| 4 | — | Cash (real — Schwab export 2026-10-09; held in an interest-paying bank sweep) | Schwab Brokerage | 1,250.00 | 1.00 | 1,250.00 | TBD — next harvest | — | — | Cash |
| 5 | QXRT | — (common stock) | Schwab Roth IRA | 15 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,400.00 | TBD — next harvest | Satellite |
| 6 | SUSA | iShares MSCI USA ESG Select ETF (equity index ETF) | Schwab Roth IRA | 25 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,625.00 | TBD — next harvest | Core |
| 7 | — | Cash (real — Schwab export 2026-10-09) | Schwab Roth IRA | 40.00 | 1.00 | 40.00 | TBD — next harvest | — | — | Cash |
| 8 | ESGV | Vanguard ESG U.S. Stock ETF (equity index ETF) | Vanguard Rollover IRA | 60 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,400.00 | TBD — next harvest | Core |
| 9 | — | Cash | Vanguard Rollover IRA | TBD — Vanguard export header at next harvest | 1.00 | TBD — Vanguard export header at next harvest | TBD — next harvest | — | — | Cash |

Sleeves: ESGV and SUSA are `Core` (operator-stated 2026-10-14). ZZQA, XVLB and QXRT are direct operating companies
not named as `Optionality`, so they default to `Satellite`. `Optionality`: none — the default, the operator named
none (2026-10-14). Names marked `— (<type>)` were not in the paste; a run replaces the dash and keeps the type.

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to this book. Recompute from the issuers' own daily holdings files and
cite the working in `REFERENCE/lookthrough_<date>.md`. Not yet computed — no M has run.

**Effective exposure — what you own after looking through the funds**

| # | Name | Effective % | How it reaches you |
|---|---|---|---|

Report, every time: **distinct companies owned · effective N · effective factor count.**

**Also flag:** a fund held in two accounts (one position, two rows — consolidate); any position too small to
matter; and any overlap where two funds screen a near-identical universe, which is one fund charging two fees.
*(Visible from the rows already: ESGV is held in Schwab Brokerage and in Vanguard Rollover IRA — one position, two
rows. How the operator consolidates a duplicate is in § Constraints › Standing policy.)*

## Constraints — state yours here, they are not derivable
These are enforced by the human at the broker, not by any filing, and every routine reads them. Operator-stated
2026-10-14 unless marked.

- **Margin: forbidden.** · **Borrowing (debt): forbidden.** · **Options: forbidden.** · **Short selling: forbidden.**
- **Share lending: off** — declined, not ineligibility ("I just don't want them"). The answer was given once for all three
  accounts, not read per account: TBD — the operator reads the lending setting once in each of Schwab Brokerage, Schwab
  Roth IRA and Vanguard Rollover IRA (standing rule: off).
- **Interest-bearing cash programs: not forbidden** — the Schwab Brokerage cash sits in an interest-paying bank sweep
  (row 4). The policy has no adjustment rule (`INPUTS/standard.md` § Adjustment), so nothing is disposed of.
- **Other derivatives beyond options, and share classes:** no rule stated (operator: no preference).
- **Listed instruments of a held issuer that the policy forbids** (a preferred, a convertible, a warrant): none named —
  `INPUTS/standard.md` § Instrument and conduct rules carries `BLOCKLIST: none`.
- **Nothing here is off because of ineligibility** (q.15): no setting flips on a balance or income threshold. Still
  re-verify account settings (lending, cash programs, margin) on a schedule, not once.

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md`. A line reads `not set` where the operator set nothing.

- Tax treatment, per account: Schwab Brokerage — taxable · Schwab Roth IRA — Roth IRA (tax-advantaged) · Vanguard
  Rollover IRA — rollover IRA (tax-advantaged).
- Taxable account (Schwab Brokerage): **no selling at a short-term gain unless the screen fails.**
- Max single effective position (after look-through): not set (operator: no preference)
- Max sector, factor or theme share: not set (operator: no preference) — so no such cap blocks a buy
- Placement rules (which instruments belong in which account): TBD — the operator stated none; they name any, or "none"
- Duplicates (one instrument in two accounts): TBD — the operator has not said whether ESGV may sit in both Schwab
  Brokerage and the Vanguard Rollover IRA, or how a duplicate is consolidated (the Rollover IRA itself is being
  consolidated — see the pointer below)
- Funding / new money: **$500 a month into the Schwab Roth IRA; new Roth contributions go to funds first.** What funds
  the other accounts and sleeves: not stated.
  - **While `INPUTS/standard.md` Q4 is `OPEN`:** every fund held (ESGV, SUSA) sits `UNRATED` — hold, never add — so
    the funding rule's only stated destination is blocked. Interim, until Q4 is determined: **the Roth's new money is
    held as cash in the Schwab Roth IRA.** (The default of the two interims offered at onboarding; the other — adds
    allowed where the fund's index methodology, read with an E-id, excludes every activity the policy excludes at a
    revenue threshold no looser than 5% — was not chosen. q.15b, 2026-10-14.)
- Decided in advance for a large drawdown: **in a drawdown of more than 20%, do not sell — add instead.** What the 20%
  is measured on (the book, a position or a benchmark): TBD — the operator states it.
- Share-size rules on new buys: not set (none stated)
- Standing exit or probation triggers on a held instrument: none (q.13c 2026-10-14) — nothing for M4 to re-measure
- What a live trade ticket must corroborate that a routine report need not: not set (none stated)
- see OPERATOR.md § Standing constraints: no trades in Rollover IRA
