# === PORTFOLIO === Marlow Desk — the operator's holdings, hand-harvested
Written by `/onboard` (Group B, 2026-10-14) from the operator's paste; refreshed by `/harvest-portfolio`.
Authoritative for share counts, cost basis and account. **Not a price source** (`INPUTS/CLAUDE.md` § Seam 1).

```
AS_OF:        2026-10-10          # the harvest date the operator gave (time not stated). NOT today. Runs compute staleness from this.
# HARVEST SOURCE: each broker's own positions page, read by hand — rows 1–3 and 6 from the Merrill Edge taxable account's positions page; rows 4–5 and 7 from the Merrill Edge Traditional IRA's; row 8 from the Interactive Brokers taxable account's (operator-stated 2026-10-14)
# CADENCE:        every two weeks (operator-stated 2026-10-14)
# KNOWN PITFALLS: none stated by the operator (q.4, 2026-10-14). The 2026-10-10 paste itself carried shares and per-share cost only — no price, no value, no account totals, no header row count
TOTAL VALUE:  TBD — next harvest   # the paste gave no prices or values for the five security rows
COST BASIS:   $19,470.00          # positions only; cash excluded — shares × the per-share cost in the paste, summed
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     8 rows = 5 security rows + 3 cash rows (+0 struck) · 5 distinct tickers
              # source header count: not in the paste (the operator pasted rows, no header) — TBD, read each broker's
              # own header count at the next harvest and reconcile against it; 8 rows render here
ACCOUNTS:     Merrill Edge taxable TBD — next harvest (cost $12,760.00 + cash $620.00) · Merrill Edge Traditional IRA TBD — next harvest (cost $6,710.00 + cash $15.00) · Interactive Brokers taxable $3,000.00 (cash only; opened 2026-09-30)
              # two brokers, three accounts (q.3, 2026-10-14)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZQKD | — (common stock) | Merrill Edge taxable | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 2 | ZVQP | — (common stock) | Merrill Edge taxable | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill Edge taxable | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 4 | AMAGX | Amana Growth Fund (mutual fund) | Merrill Edge Traditional IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 5 | XJMV | — (common stock) | Merrill Edge Traditional IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 6 | — | Cash (real — Merrill Edge taxable positions page: a non-interest settlement account) | Merrill Edge taxable | 620.00 | 1.00 | 620.00 | TBD — next harvest | — | — | Cash |
| 7 | — | Cash (real — Merrill Edge Traditional IRA positions page) | Merrill Edge Traditional IRA | 15.00 | 1.00 | 15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — Interactive Brokers taxable positions page: the account holds only cash) | Interactive Brokers taxable | 3,000.00 | 1.00 | 3,000.00 | TBD — next harvest | — | — | Cash |

*Cost = shares × the per-share cost the operator pasted (ZQKD 4 × 610.00 · ZVQP 3 × 880.00 · AMANX 120 × 64.00 ·
AMAGX 80 × 72.50 · XJMV 2 × 455.00). Sleeves: the two funds are `Core` (q.6); ZQKD, ZVQP and XJMV are direct
operating companies the operator did not name as `Optionality`, so they default to `Satellite`; no holding is
`Optionality` (the operator named none — default, said so at q.6).*

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to M4, from the issuers' own holdings files (`INPUTS/sources.md`
§ Filings), with the working in `REFERENCE/lookthrough_<date>.md`. **Not yet computed — no M has run.**

**Effective exposure — what you own after looking through the funds**

| # | Name | Effective % | How it reaches you |
|---|---|---|---|

Report, every time: **distinct companies owned · effective N · effective factor count.**

**Also flag:** a fund held in two accounts (none today) · any position too small to matter · any overlap where
two funds screen a near-identical universe (AMANX and AMAGX are one issuer's two funds — M4 measures their
overlap from the holdings files).

## Constraints — state yours here, they are not derivable
Enforced by the operator at the broker, not by any filing; every routine reads them and reports them as unverified
(`PROMPTS/_CORE.md` §C3). Operator-stated 2026-10-14 (q.14–q.15b) unless marked.

- **Forbidden at the broker (q.14):** margin · borrowing (any debt) · options · short selling · share lending.
- **Interest-bearing cash programs: off** (operator-stated).
- Other derivatives (futures, forwards, CFDs): TBD — the operator named options only; they state whether the rest are forbidden.
- Share classes: TBD — no share-class rule stated.
- Listed instruments of a held issuer that the standard forbids (a preferred, a convertible, a warrant): `BLOCKLIST:`
  in `INPUTS/standard.md` § Instrument and conduct rules — TBD, none named.
- **Off by choice, not ineligibility (q.15):** "Not about eligibility — I don't want them."
- **Per account (q.15)** — one account's answer does not cover another:
  - Merrill Edge taxable — lending: TBD — operator reads the lending setting once (standing rule: off) · cash: a
    non-interest settlement account (operator-stated)
  - Merrill Edge Traditional IRA — lending: TBD — operator reads the lending setting once (standing rule: off) · cash:
    interest-bearing programs off (operator-stated)
  - Interactive Brokers taxable — lending: TBD — operator reads the lending setting once (standing rule: off) · cash:
    the broker pays interest on idle cash above $10,000 only, so none accrues at $3,000.00 (operator-stated). The
    non-accrual here rests on that **balance threshold**, not on a setting: what would flip it is idle cash above
    $10,000 in this account — a recurring check at every harvest; the operator reads the interest setting once
    (standing rule: off) — TBD
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** — at each two-weekly harvest.

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md`.

- Tax treatment (q.15b): Merrill Edge Traditional IRA — a traditional IRA, tax-advantaged · Merrill Edge taxable —
  taxable · Interactive Brokers taxable — taxable.
- **Placement rules:** funds in the IRA, single stocks in taxable (operator-stated 2026-10-14; why: not stated).
  - As harvested 2026-10-10, two rows sit outside it: AMANX (a fund) in Merrill Edge taxable, and XJMV (a single stock)
    in the IRA. Whether the rule moves existing rows or binds new buys only: TBD — the operator states which.
  - Read literally, "single stocks in taxable" covers the Interactive Brokers account too: TBD — the operator confirms
    it applies to the house-deposit pot.
- One instrument in two accounts, and how a duplicate is consolidated: TBD — not stated (no duplicate held today).
- **Funding:** $400 a month into the Merrill Edge taxable account (operator-stated 2026-10-14). Routing between sleeves,
  and what may fund each: TBD — not stated.
- **Separate account:** Interactive Brokers taxable is a separate 10-year pot for a house deposit, not blended with the
  IRA (q.5) — `LEDGER/allocation_rules.md` § separate_accounts; the operator wants its cash invested within a month
  (stated 2026-10-14).
- **Decided in advance for a large drawdown:** no rule (operator-stated 2026-10-14).
- Max single effective position (after look-through): not set — no cap stated (q.15b 2026-10-14).
- Max sector, factor or theme share: not set — no cap stated (q.15b 2026-10-14); nothing is blocked by a cap.
- Share-size rules on new buys: not set — none stated.
- Standing exit or probation triggers on a held instrument: none (operator-stated 2026-10-14; q.13c).
- What a live trade ticket must corroborate that a routine report need not: not set — none stated.
- see OPERATOR.md § Standing constraints: Interactive Brokers trades only invest cash
- **Interims against funding (q.15b check, 2026-10-14):** new money's only stated destination is a single stock in
  Merrill Edge taxable. No OPEN term's interim (Q2–Q4) blocks it: each blocks only a name whose two readings straddle
  a limit (BORDERLINE — hold, never add), and the funding rule names no fund that sits `UNRATED`.
