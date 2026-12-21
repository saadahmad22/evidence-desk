# === PORTFOLIO === the operator's holdings (hand-harvested snapshot)
Written by `/onboard` on 2026-10-14 from the operator's paste; refreshed by `/harvest-portfolio`. Authoritative for
share counts, cost basis and account — **not a price source**. Runs compute staleness from `AS_OF`.

```
AS_OF:        2026-10-09          # the harvest date the operator gave (time of day not stated). NOT today.
# HARVEST SOURCE: a CSV export from each broker, downloaded by hand — rows 1–7 from the Schwab export (Schwab Brokerage,
#                 Schwab Roth IRA); rows 8–9 from the Vanguard export (Vanguard Rollover IRA). The next harvest
#                 reconciles each row against its own export.
# CADENCE:        monthly (operator-stated 2026-10-14)
# KNOWN PITFALLS: none stated by the operator (q.4, 2026-10-14). Observed in this paste: shares and per-share cost
#                 only — no price, no value, no account header totals; Price/Value/Wt %/Unrl % wait for the next harvest.
TOTAL VALUE:  TBD — next harvest (the 2026-10-09 paste carries no price or value)
COST BASIS:   $22,420.00          # positions only; cash excluded — shares × the per-share cost in the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     6 security rows + 3 cash rows (+0 struck) = 5 distinct tickers (ESGV in two accounts) + one cash row per account
              # source header count: not in the paste — TBD, each CSV export's own header count at the next harvest.
              # The operator said "about 6 positions"; 6 security rows render.
ACCOUNTS:     Schwab Brokerage (taxable) — cost $11,995.00 + cash $1,250.00 · Schwab Roth IRA — cost $5,025.00 + cash $40.00
              · Vanguard Rollover IRA — cost $5,400.00 + cash TBD · account values TBD — next harvest
              # two brokers, three accounts (operator-stated 2026-10-14)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZZQA | — (common stock) | Schwab Brokerage | 12 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 4,920.00 | TBD — next harvest | Satellite |
| 2 | XVLB | — (common stock) | Schwab Brokerage | 30 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,555.00 | TBD — next harvest | Satellite |
| 3 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Schwab Brokerage | 40 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,520.00 | TBD — next harvest | Core |
| 4 | — | Cash (real — Schwab Brokerage CSV export; held in a bank sweep that pays interest) | Schwab Brokerage | 1,250.00 | 1.00 | 1,250.00 | TBD — next harvest | — | — | Cash |
| 5 | QXRT | — (common stock) | Schwab Roth IRA | 15 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,400.00 | TBD — next harvest | Satellite |
| 6 | SUSA | iShares MSCI USA ESG Select ETF (equity ETF) | Schwab Roth IRA | 25 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,625.00 | TBD — next harvest | Core |
| 7 | — | Cash (real — Schwab Roth IRA CSV export) | Schwab Roth IRA | 40.00 | 1.00 | 40.00 | TBD — next harvest | — | — | Cash |
| 8 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Vanguard Rollover IRA | 60 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,400.00 | TBD — next harvest | Core |
| 9 | — | Cash (not in the paste) | Vanguard Rollover IRA | TBD — Vanguard Rollover IRA export header at next harvest | 1.00 | TBD — Vanguard Rollover IRA export header at next harvest | TBD — next harvest | — | — | Cash |

Sleeves (q.6, 2026-10-14): ESGV and SUSA are `Core` (operator-stated). ZZQA, XVLB and QXRT are direct operating
companies not named as `Optionality`, so they default to `Satellite`. No holding is `Optionality` — the default,
the operator named none.

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to the runs. Recompute from the issuers' own daily holdings files and
cite the working in `REFERENCE/lookthrough_<date>.md`.

**Effective exposure — what you own after looking through the funds**: not yet computed — the first M (M4)
writes it.

| # | Name | Effective % | How it reaches you |
|---|---|---|---|

Report, every time: **distinct companies owned · effective N · effective factor count.**

**Also flag:** a fund held in two accounts — **ESGV** sits in Schwab Brokerage (row 3) and Vanguard Rollover IRA
(row 8): one position, two rows. Any position too small to matter, and any overlap where two funds screen a
near-identical universe (ESGV and SUSA are both US ESG equity funds — M4 measures the overlap).

## Constraints — state yours here, they are not derivable
These are enforced by the human at the broker, not by any filing, and every routine reads them:

Asked by name (q.14, operator-stated 2026-10-14) — every one unverifiable by a run, restated each run as unverified:
- **Margin: forbidden.** · **Debt / borrowing: forbidden.** · **Short selling: forbidden.**
- **Derivatives: options forbidden**; no other derivative named.
- **Share lending: off.** Not off for ineligibility — "I just don't want them" (q.15): declined, so no eligibility
  threshold to watch. Stated once for all three accounts, not read per account — TBD: the operator reads the lending
  setting once in each of Schwab Brokerage, Schwab Roth IRA and Vanguard Rollover IRA (standing rule: off).
- **Interest-bearing cash programs: not forbidden** — not on the operator's list; the Schwab Brokerage cash sits in a
  bank sweep that pays interest (q.3), and the policy has no purification rule (q.12).
- **Share classes: no rule stated.**
- **Listed instruments of a held issuer that the policy forbids** (a preferred, a convertible, a warrant): none named
  — `INPUTS/standard.md` § Instrument and conduct rules carries `BLOCKLIST: none`.
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once.**

### Standing policy (operator-set, not run-derived)
Caps and rules you decide in advance, which `Q` applies and `M7` proposes against until the first `Q` patch
sets `LEDGER/allocation_rules.md`. Leave a line as `<not set>` rather than deleting it. Operator-stated 2026-10-14 (q.15b)
unless marked.

- Tax treatment: Schwab Brokerage — **taxable** · Schwab Roth IRA — Roth IRA (tax-advantaged) · Vanguard Rollover IRA —
  rollover IRA (tax-advantaged), as the operator named the accounts
- Taxable account (Schwab Brokerage): **no selling at a short-term gain unless the screen fails**
- Funding: **$500 a month into the Schwab Roth IRA**; in the Roth, **new contributions go to funds first**
- Funding meanwhile (q.15b interim check, 2026-10-14): Q4 is OPEN and its interim holds ESGV and SUSA `UNRATED` — hold,
  never add — which blocks the only stated destination for new Roth money. Offered: (a) cash in the Schwab Roth IRA
  until Q4 is determined (the default) · (b) adds allowed where the fund's index methodology, read with an E-id,
  excludes every activity this policy excludes at a revenue threshold no looser than its 5%. The operator chose
  neither, so **(a): the Roth's new money stays as cash in the Schwab Roth IRA until Q4 is determined**
  (`INPUTS/standard.md` Q4)
- What may fund each sleeve: `<not set>`
- Decided in advance for a large drawdown: **in a > 20% drawdown, do not sell — add instead**. TBD: the operator states
  whether the 20% is the book's drawdown or a position's
- Placement rules (which instruments belong in which account): `<not set>`
- One instrument in two accounts, and how a duplicate is consolidated: `<not set>` — ESGV sits in Schwab Brokerage and
  Vanguard Rollover IRA; the operator is consolidating the Vanguard Rollover IRA (q.25), destination not stated
- Share-size rules on new buys: `<not set>`
- Max single effective position (after look-through): `<not set>`
- Max sector, factor or theme share: `<not set>`
- Standing exit or probation trigger on a held instrument: none (q.13c, q.15b)
- What a live trade ticket must corroborate beyond a routine report: `<not set>`
- see OPERATOR.md § Standing constraints: no trades in Vanguard Rollover IRA (q.25 2026-10-14)
