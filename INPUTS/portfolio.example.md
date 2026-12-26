# === PORTFOLIO === (example — every number here is fictional)
Copy to `INPUTS/portfolio.md` and replace. That filename is gitignored.

**Placeholder convention used throughout this template:** `FND1`–`FND3` are funds, `AAA`–`FFF` are operating
companies, and every figure is a round, invented number. Real tickers and company names appear only as
research subjects in `REFERENCE/` methodology notes, never as holdings.

```
AS_OF:        2026-01-15          # the date you harvested. NOT today. Runs compute staleness from this.
TOTAL VALUE:  $100,000.00
COST BASIS:   $90,500.00          # positions only; cash excluded
BUYING POWER: $5,000.00
HOLDINGS:     10 rows = 9 distinct tickers + 1 cash line
              # Reconcile this count against your broker's own header. If they disagree, say so here
              # rather than picking one — a silent pagination bug loses a whole position.
ACCOUNTS:     Acct-A $80,000.00 · Acct-B $20,000.00
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | FND1 | Example world equity fund | Acct-A | 400 | 100.00 | 40,000.00 | 40.00% | 36,000.00 | +11.11% | Core |
| 2 | FND2 | Example small-cap fund | Acct-A | 300 | 50.00 | 15,000.00 | 15.00% | 15,000.00 | 0.00% | Core |
| 3 | FND3 | Example sector fund | Acct-B | 100 | 100.00 | 10,000.00 | 10.00% | 11,000.00 | −9.09% | Core |
| 4 | AAA | Example Consumer Co | Acct-A | 100 | 50.00 | 5,000.00 | 5.00% | 4,000.00 | +25.00% | Satellite |
| 5 | BBB | Example Media Inc | Acct-A | 20 | 250.00 | 5,000.00 | 5.00% | 5,000.00 | 0.00% | Satellite |
| 6 | CCC | Example Retail Corp | Acct-A | 200 | 25.00 | 5,000.00 | 5.00% | 4,500.00 | +11.11% | Satellite |
| 7 | DDD | Example Lender Co | Acct-A | 50 | 100.00 | 5,000.00 | 5.00% | 6,000.00 | −16.67% | Satellite |
| 8 | EEE | Example Utilities Co | Acct-B | 100 | 50.00 | 5,000.00 | 5.00% | 5,000.00 | 0.00% | Satellite |
| 9 | FFF | Example Logistics Co | Acct-B | 50 | 100.00 | 5,000.00 | 5.00% | 4,000.00 | +25.00% | Satellite |
| 10 | — | Cash | Acct-A | 5,000.00 | 1.00 | 5,000.00 | 5.00% | — | — | Cash |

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

- **Cash accounts only. No margin, no debt, no share lending.**  ← example; replace with yours
- **Interest-bearing cash programs must stay disabled.**
- Re-verify account settings (lending, cash programs, margin) **on a schedule, not once** (`/verify-conduct`) — a program you are
  ineligible for today can be offered later as the account changes. "Off because ineligible" is not the same
  as "off because declined."

### Standing policy (operator-set, not run-derived)
Caps and rules you decide in advance, which `Q` applies and `M7` proposes against until the first `Q` patch
sets `LEDGER/allocation_rules.md`. Leave a line as `<not set>` rather than deleting it.

- Max single effective position (after look-through): `<not set>`
- Max sector or factor share: `<not set>`
- INVESTMENT CASE: required
- Placement rules (which instruments belong in which account): `<not set>`
- Decided in advance for a large drawdown: `<not set>`

`INVESTMENT CASE` says whether every buy or add ticket carries a full written case: `required`, or `off (operator's setting, <date>)`
(`/onboard` q.15c).
