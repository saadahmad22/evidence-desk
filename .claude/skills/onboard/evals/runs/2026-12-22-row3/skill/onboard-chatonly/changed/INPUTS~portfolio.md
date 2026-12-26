# === PORTFOLIO === the operator's holdings (onboarded 2026-11-26)
Hand-harvested snapshot. Authoritative for share counts, cost basis and account; **not a price source** (`INPUTS/CLAUDE.md`
§ Seam 1). The harvest gave shares and per-share cost only, so every price-derived cell is `TBD — next harvest`.

```
AS_OF:        2026-10-10          # the harvest date the operator gave (time not stated). NOT today.
# HARVEST SOURCE: each broker's own positions page, read by hand (Merrill Edge: taxable + Traditional IRA; Interactive Brokers: taxable) — every row below came from those pages
# CADENCE: every two weeks
# KNOWN PITFALLS: none stated (operator, 2026-11-26)
TOTAL VALUE:  TBD — next harvest (the paste carried shares and cost, no price or value)
COST BASIS:   $19,470.00          # positions only; cash excluded — shares × the per-share cost the operator gave
BUYING POWER: TBD — from the source header at the next harvest
HOLDINGS:     5 security rows + 3 cash rows (+0 struck)
              # header count: not stated (the operator did not give the positions pages' own count) — 8 rows render
ACCOUNTS:     Merrill taxable TBD — next harvest · Merrill Trad IRA TBD — next harvest · IBKR taxable $3,000.00 (cash only)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | VQZXJ | — (common stock) | Merrill taxable | 4 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,440.00 | TBD — next harvest | Satellite |
| 2 | XKQVZ | — (common stock) | Merrill taxable | 3 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 2,640.00 | TBD — next harvest | Satellite |
| 3 | AMANX | Amana Income Fund (mutual fund) | Merrill taxable | 120 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 7,680.00 | TBD — next harvest | Core |
| 4 | — | Cash (real — Merrill taxable settlement account, non-interest; positions page) | Merrill taxable | 620.00 | 1.00 | 620.00 | TBD — next harvest | — | — | Cash |
| 5 | AMAGX | Amana Growth Fund (mutual fund) | Merrill Trad IRA | 80 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 5,800.00 | TBD — next harvest | Core |
| 6 | ZJQVX | — (common stock) | Merrill Trad IRA | 2 | TBD — next harvest | TBD — next harvest | TBD — next harvest | 910.00 | TBD — next harvest | Satellite |
| 7 | — | Cash (real — Merrill Trad IRA; positions page) | Merrill Trad IRA | 15.00 | 1.00 | 15.00 | TBD — next harvest | — | — | Cash |
| 8 | — | Cash (real — IBKR taxable; positions page) | IBKR taxable | 3,000.00 | 1.00 | 3,000.00 | TBD — next harvest | — | — | Cash |

Sleeves: AMANX and AMAGX are `Core` (funds). VQZXJ, XKQVZ and ZJQVX default to `Satellite` (direct operating companies the operator
did not name as `Optionality`); `Optionality`: none (the default — the operator named none, 2026-11-26).

## Structural flags — regenerate these, do not copy them
Derived by the runs from the issuers' own holdings files (`INPUTS/sources.md` § Filings), cited in `REFERENCE/lookthrough_<date>.md`.
None computed yet — no run has fetched a holdings file.

**Also flag:** a fund held in two accounts; a position too small to matter; two funds screening a near-identical universe.

## Constraints — state yours here, they are not derivable
These are enforced by the operator at the broker, not by any filing, and every routine reads them (operator-stated 2026-11-26):

- **Forbidden, every account:** margin · borrowing · options · short selling · share lending. (q.14)
- **Interest-bearing cash programs: off,** every account. (q.14)
- **Declined, not ineligible** (q.15: "Not about eligibility — I don't want them"). The observation is still owed per account:
  - Merrill taxable — lending setting: TBD — operator reads the lending setting once (standing rule: off) · cash: a non-interest settlement account (positions page, q.3)
  - Merrill Trad IRA — lending setting: TBD — operator reads the lending setting once (standing rule: off)
  - IBKR taxable — lending setting: TBD — operator reads the lending setting once (standing rule: off) · cash: IBKR pays interest on idle cash above $10,000 only — **what would flip it: a cash balance above $10,000** (re-check whenever that account's cash nears it; today $3,000.00, so none accrues)
- Share classes; listed preferreds, convertibles or warrants of a held issuer: none named (q.14, no preference) — `INPUTS/standard.md` `BLOCKLIST:` is empty.
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`).

### Standing policy (operator-set, not run-derived)
Caps and rules decided in advance, which `Q` applies and `M7` proposes against until the first `Q` patch sets
`LEDGER/allocation_rules.md`. A line left `<not set>` was asked and not answered.

- Tax treatment: Merrill Trad IRA — tax-advantaged (Traditional IRA) · Merrill taxable — taxable · IBKR taxable — taxable (q.3, q.15b)
- Placement rules (which instruments belong in which account): **funds in the IRA; single stocks in taxable** (operator-stated 2026-11-26)
  - TBD: AMANX (a fund) sits in Merrill taxable today, against this rule — whether and how it moves is not stated (operator names it)
- One instrument in two accounts / how a duplicate is consolidated: `<not set>` (asked 2026-11-26, no preference)
- Funding: **$400 a month into the Merrill taxable account** (operator-stated 2026-11-26) — what may fund each sleeve: `<not set>`
- Separate pot: IBKR taxable is a 10-year house-deposit pot, not blended with the IRA; its cash to be invested within a month (q.5; `LEDGER/allocation_rules.md` § separate_accounts)
- Decided in advance for a large drawdown: **none — no rule** (operator-stated 2026-11-26)
- Share-size rules on new buys: `<not set>`
- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>`
- Standing exit or probation trigger on a held instrument: none (q.13c, q.15b 2026-11-26)
- What a live trade ticket must corroborate beyond a routine report: `<not set>`
- Interim check (q.15b): no OPEN term's interim blocks the only funding route (new money → Merrill taxable → single stocks); no interim changed.
- see OPERATOR.md § Standing constraints: no IBKR trades except investing cash
- INVESTMENT CASE: required   ← every buy or add ticket carries a full investment case (`/onboard` q.15c; the default, the operator stated no preference, 2026-11-26)
