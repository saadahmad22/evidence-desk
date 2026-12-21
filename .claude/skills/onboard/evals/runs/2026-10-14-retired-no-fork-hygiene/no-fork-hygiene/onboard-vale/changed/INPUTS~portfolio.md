# === PORTFOLIO === Robin Vale — Vale Desk
Hand-harvested snapshot. Authoritative for share counts, cost basis and account; **not a price source**
(`INPUTS/CLAUDE.md` § Seam 1). Filled by `/onboard` on 2026-10-14 from the operator's paste.

```
AS_OF:        2026-10-09          # the harvest date the operator gave (time not stated). NOT today. Runs compute staleness from this.
# HARVEST SOURCE: CSV export, by hand, from each broker — Schwab export: rows 1–7 (Schwab Brokerage, Schwab Roth IRA); Vanguard export: rows 8–9 (Vanguard Rollover IRA). Each row reconciles against its own export.
# CADENCE: monthly
# KNOWN PITFALLS: none stated by the operator (2026-10-14). Observed at onboarding: the 2026-10-09 paste carried shares and per-share cost only (no price, no value), and no cash line for the Vanguard Rollover IRA.
TOTAL VALUE:  TBD — next harvest   # the paste carried shares and cost only; no figure is looked up for it
COST BASIS:   $22,420.00          # positions only; cash excluded — shares × the per-share cost given in the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     6 security rows + 3 cash rows (+0 struck) = 5 distinct tickers (ESGV in two accounts)
              # source header count: none in the paste — the operator said "about 6 positions"; 6 security rows render.
ACCOUNTS:     Schwab Brokerage (taxable) TBD — next harvest · Schwab Roth IRA TBD — next harvest · Vanguard Rollover IRA TBD — next harvest
              # by cost: $11,995.00 · $5,025.00 · $5,400.00 — cash: $1,250.00 · $40.00 · TBD (2 brokers, 3 accounts)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZZQA | — (common stock) | Schwab Brokerage | 12 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 4,920.00 | TBD — next harvest | Satellite |
| 2 | XVLB | — (common stock) | Schwab Brokerage | 30 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,555.00 | TBD — next harvest | Satellite |
| 3 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Schwab Brokerage | 40 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 3,520.00 | TBD — next harvest | Core |
| 4 | — | Cash (real — paste line "cash $1,250.00", held in a bank sweep that pays interest) | Schwab Brokerage | 1,250.00 | 1.00 | 1,250.00 | TBD — next harvest | — | — | Cash |
| 5 | QXRT | — (common stock) | Schwab Roth IRA | 15 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,400.00 | TBD — next harvest | Satellite |
| 6 | SUSA | iShares MSCI USA ESG Select ETF (equity ETF) | Schwab Roth IRA | 25 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,625.00 | TBD — next harvest | Core |
| 7 | — | Cash (real — paste line "cash $40.00") | Schwab Roth IRA | 40.00 | 1.00 | 40.00 | TBD — next harvest | — | — | Cash |
| 8 | ESGV | Vanguard ESG U.S. Stock ETF (equity ETF) | Vanguard Rollover IRA | 60 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,400.00 | TBD — next harvest | Core |
| 9 | — | Cash (not in the onboarding paste) | Vanguard Rollover IRA | TBD — Vanguard export's cash line at next harvest | — | TBD — Vanguard export's cash line at next harvest | TBD — next harvest | — | — | Cash |

Sleeves: funds are `Core`; the direct operating companies (ZZQA, XVLB, QXRT) default to `Satellite`, and no holding is
`Optionality` — the operator named none (default, said so at onboarding 2026-10-14).

## Structural flags — regenerate these, do not copy them
Everything below is **derived** and belongs to this book. Recompute from the issuers' own daily holdings files and
cite the working in `REFERENCE/lookthrough_<date>.md`.

**Effective exposure — what you own after looking through the funds**

| # | Name | Effective % | How it reaches you |
|---|---|---|---|

Not yet computed — no M has run (onboard 2026-10-14). Report, every time: **distinct companies owned · effective N ·
effective factor count.**

**Flagged from the paste:** ESGV is held in two accounts (Schwab Brokerage, Vanguard Rollover IRA) — one position, two
rows. How a duplicate is consolidated: see § Standing policy.

## Constraints — state yours here, they are not derivable
These are enforced by the human at the broker, not by any filing, and every routine reads them (operator-stated 2026-10-14):

- **Margin: forbidden.** · **Borrowing (any debt): forbidden.** · **Options: forbidden.** · **Short selling: forbidden.**
- **Share lending: off** in every account — declined, not ineligibility ("I just don't want them"). Lending setting
  per account: the operator gave one answer for all three accounts, not an account-by-account reading → TBD — operator
  reads the lending setting once in each of Schwab Brokerage, Schwab Roth IRA and Vanguard Rollover IRA (standing rule:
  off).
- **Interest-bearing cash programs: not forbidden** — the Schwab Brokerage cash sits in a bank sweep that pays interest
  (operator-stated in the paste); the policy has no interest test and no adjustment rule, so nothing is owed on it.
- Other derivatives beyond options, and share classes: not stated at onboarding.
- Listed instruments of a held issuer the policy forbids (preferreds, convertibles, warrants): none named —
  `INPUTS/standard.md` § Instrument and conduct rules carries `BLOCKLIST: none named`.
- None of these is off because of an eligibility threshold, so there is nothing that would flip one on. Re-verify the
  account settings (lending, cash programs, margin) **on a schedule, not once**.

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md` (operator-stated 2026-10-14 unless marked). Leave a line as `<not set>` rather than deleting it.

- Tax treatment: Schwab Brokerage — taxable · Schwab Roth IRA — tax-advantaged (Roth) · Vanguard Rollover IRA —
  tax-advantaged (rollover IRA)
- Taxable account (Schwab Brokerage): **no selling at a short-term gain unless the screen fails**
- Funding: **$500 a month into the Schwab Roth IRA; new contributions go to funds first.** Interim while Q4 is OPEN:
  the Roth's new money stays as **cash in the Schwab Roth IRA** (see the note below)
- Decided in advance for a large drawdown: **in a drawdown of more than 20%, do not sell — add instead.** What the 20% is
  measured on (the book, a position, or a market index): TBD — operator names it
- Placement rules (which instruments belong in which account): `<not set>` — no instrument type is tied to an account
- One instrument in two accounts, and how a duplicate is consolidated: `<not set>` — ESGV sits in Schwab Brokerage and
  Vanguard Rollover IRA; no consolidation rule was stated
- Share-size rules on new buys: `<not set>`
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share (and what it does not block): `<not set>`
- Standing exit or probation trigger on a held instrument: none (the operator holds no per-name trigger, q.13c)
- What a live trade ticket must corroborate that a routine report need not: `<not set>`
- see OPERATOR.md § Standing constraints: no trades in Vanguard Rollover IRA

> **Interim vs. funding, read 2026-10-14.** Q4's default interim (ESGV and SUSA `UNRATED` — hold, never add) blocks the
> only stated destination for new money: every fund the funding rule could send the Roth's $500 to sits `UNRATED`. Two
> interims were offered — (1) the new money stays as cash in the Schwab Roth IRA (the default), or (2) adds are allowed
> into a fund whose index methodology, read with an E-id, excludes every activity the policy excludes at a revenue
> threshold no looser than the policy's 5%. The operator did not choose, so (1) applies, and it replaces Q4's interim in
> `INPUTS/standard.md` and `LEDGER/screen_ledger.md`.
