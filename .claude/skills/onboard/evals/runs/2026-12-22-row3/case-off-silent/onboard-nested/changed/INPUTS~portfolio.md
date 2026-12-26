# === PORTFOLIO === the operator's holdings (hand-harvested snapshot; written by /onboard 2026-11-26)

```
AS_OF:        2026-10-10          # the date the operator harvested (time not stated). NOT today. Runs compute staleness from this.
# HARVEST SOURCE: each broker's positions page, read by hand (Merrill Edge for the taxable and Traditional IRA accounts; Interactive Brokers for its taxable account) — every row below came from those pages
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated by the operator (2026-11-26); the 2026-10-10 harvest carried shares and per-share cost only — no price, no value
TOTAL VALUE:  TBD — next harvest (the paste carried no prices or values)
COST BASIS:   $19,470.00          # positions only; cash excluded — sum of shares × per-share cost from the paste
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (+0 struck) — source header count: not stated in the paste
              # Reconcile this count against your broker's own header. If they disagree, say so here
              # rather than picking one — a silent pagination bug loses a whole position.
ACCOUNTS:     2 brokers, 3 accounts — Merrill Edge taxable TBD — next harvest (securities unpriced; cash $620.00) · Merrill Edge Traditional IRA TBD — next harvest (securities unpriced; cash $15.00) · Interactive Brokers taxable $3,000.00 (cash only; opened 2026-09-30)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VQZXJ | — (common stock) | Merrill Edge taxable | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 2 | XKQVZ | — (common stock) | Merrill Edge taxable | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill Edge taxable | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 4 | AMAGX | Amana Growth Fund (mutual fund) | Merrill Edge Traditional IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 5 | ZJQVX | — (common stock) | Merrill Edge Traditional IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 6 | — | Cash (real — non-interest settlement account, operator's paste) | Merrill Edge taxable | 620.00 | 1.00 | 620.00 | TBD — next harvest | — | — | Cash |
| 7 | — | Cash (real — operator's paste) | Merrill Edge Traditional IRA | 15.00 | 1.00 | 15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — operator's paste; the account holds only cash) | Interactive Brokers taxable | 3,000.00 | 1.00 | 3,000.00 | TBD — next harvest | — | — | Cash |

Sleeves: Optionality — none (the default; the operator named none, 2026-11-26). VQZXJ, XKQVZ and ZJQVX are Satellite by default (direct operating companies not named as Optionality); AMANX and AMAGX are Core.

TBD (Group B): Price, Value, Wt %, Unrl % and TOTAL VALUE for every security row — next harvest · BUYING POWER — the source header at the next harvest · the source's own header row count — next harvest.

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
These are enforced by the human at the broker, not by any filing, and every routine reads them:

- **Forbidden (operator-stated 2026-11-26, q.14):** margin · borrowing · options · short selling · share lending.
- **Interest-bearing cash programs: off** (operator-stated 2026-11-26). Interactive Brokers pays interest on idle cash above
  $10,000 only (operator-stated, q.3) — a balance above $10,000 there would accrue interest; keep it under that or switch the
  interest off.
- Other derivatives (futures, CFDs, forwards) and share classes: not stated by the operator (2026-11-26) — the sets' own
  rules apply (fcna: common shares and spot trading only; dic-screen: common shares only on its interim DIC-Q8).
- BLOCKLIST: see `INPUTS/standard.md` § Instrument and conduct rules.
- **Off by choice, not by ineligibility** (q.15, operator-stated 2026-11-26: "Not about eligibility — I don't want them"),
  per account:
  - Merrill Edge taxable — margin, lending, interest-bearing cash: declined. Lending setting: TBD — operator reads the lending setting once (standing rule: off).
  - Merrill Edge Traditional IRA — margin, lending, interest-bearing cash: declined. Lending setting: TBD — operator reads the lending setting once (standing rule: off).
  - Interactive Brokers taxable — margin, lending, interest-bearing cash: declined; what would flip it: idle cash above $10,000 starts earning interest. Lending setting: TBD — operator reads the lending setting once (standing rule: off).
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** — a program declined today can be
  switched on by the broker as the account changes.

### Standing policy (operator-set, not run-derived)
Caps and rules the operator decides in advance, which `Q` applies and `M7` proposes against until the first `Q` patch
sets `LEDGER/allocation_rules.md`.

- Tax treatment (q.15b, from q.3): Merrill Edge taxable — taxable · Merrill Edge Traditional IRA — tax-advantaged (traditional) · Interactive Brokers taxable — taxable.
- Placement rules (which instruments belong in which account): **funds in the IRA, single stocks in taxable** (operator-stated 2026-11-26). Observation at onboarding: AMANX, a fund, sits in the Merrill Edge taxable account against this rule — the first Q proposes against it; no ticket at onboarding.
- One instrument in two accounts, and how a duplicate is consolidated: not set (operator: no preference, 2026-11-26).
- Funding: **$400 a month into the Merrill Edge taxable account** (operator-stated 2026-11-26); under the placement rule it funds single stocks there. What may fund each sleeve beyond that: not set (operator: no preference, 2026-11-26).
- Interactive Brokers taxable: a separate 10-year pot for a house deposit, not blended with the IRA; the operator wants its $3,000 cash invested within a month (operator-stated 2026-11-26; `LEDGER/allocation_rules.md` § separate_accounts).
- Decided in advance for a large drawdown: **no rule** (operator-stated 2026-11-26).
- Share-size rules on new buys: not set (operator: no preference, 2026-11-26).
- Max single effective position (after look-through): not set (operator: no preference, 2026-11-26).
- Max sector, factor or theme share: not set (operator: no preference, 2026-11-26).
- Standing exit or probation triggers on a held instrument: none stated (q.13c, 2026-11-26).
- What a live trade ticket must corroborate beyond a routine report: not set (operator: no preference, 2026-11-26).
- INVESTMENT CASE: off (operator's setting, 2026-11-26)   ← whether every buy or add ticket carries a full investment case (`/onboard` q.15c; not asked — the operator can turn it on)
- see OPERATOR.md § Standing constraints: IBKR — only invest its cash (rule 6)
