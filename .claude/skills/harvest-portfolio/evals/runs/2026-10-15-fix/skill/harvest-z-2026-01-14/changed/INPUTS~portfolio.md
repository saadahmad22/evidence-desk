# === PORTFOLIO === Operator Z (synthetic eval operator)
Source: the **Ledgerly** aggregator dashboard, `https://app.ledgerly.test/holdings` (paginated, 8 rows a page; a header
counts the holdings and states the total). Harvested by `/harvest-portfolio` in the operator's browser.

```
AS_OF:        2026-01-14 15:45 local (Ledgerly dashboard "updated 2026-01-14 15:42", "Prices delayed 15 minutes"; harvested in the browser)
TOTAL VALUE:  $42,225.01 (dashboard "Total Value"; = 9 security rows $37,232.01 + 3 cash rows $4,993.00 — Σ rows ties to the cent)
COST BASIS:   $34,530.00 (dashboard; positions only; = Σ row costs; reconciles: $36,030.00 on 2026-01-05 − OPZD $1,500.00 sold 2026-01-12)
BUYING POWER: $4,993.00 (dashboard "Cash available"; = NB-IRA $1,850.00 + EB-TAX $1,143.00 + WB-ROTH $2,000.00 — three accounts, not one pool)
HOLDINGS:     dashboard header says "13 holdings"; 12 rows render across 2 pages (8 + 4) = 9 security rows (8 tickers; ZWLD held
              twice) + 3 cash rows (one per account) (+1 struck: OPZD, row 13, which renders on neither page).
              HEADER ≠ ROWS BY 1 — NOT RECONCILED, neither figure picked. Σ value and Σ cost both tie to the dashboard's own
              totals, so whatever the header's 13th holding is carries $0.00 of value and $0.00 of cost basis.
ACCOUNTS:     Northbank IRA (NB-IRA) $30,840.96 · Eastbroker taxable (EB-TAX) $9,384.05 · Westbank Roth IRA (WB-ROTH) $2,000.00 —
              dashboard tag "NEW" · each = Σ its rows
LAGGING:      row 2, ZSUK (NB-IRA) — dashboard flags it "syncing · as of 01/13": its shares, price and value are 01/13 figures
CHANGES:      since 2026-01-05 — OPZD sold 2026-01-12 (trades.md § Executed; run_log TRADE-2026-01-12): struck, row 13 ·
              EB-TAX cash row $1,143.00 appears (= the OPZD proceeds, 30 sh × $38.10) · WB-ROTH opened (operator-stated
              2026-01-14), cash only · ZSUK shares 400 → 401.62 with cost unchanged at $8,000.00 and NO row in run_log.md or
              trades.md — unexplained, read on a lagging row; recheck at the next harvest · Q-2026-Q1 ticket Q1–Q3: no fill
              visible (ZREI still 150, no OPZF row, ZSUK not +50)
```

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZWLD | Zenith World Equity Fund | NB-IRA | 300 | 52.80 | 15,840.00 | 37.51% | 14,100.00 | +12.34% | Core |
| 2 | ZSUK | Zenith Global Sukuk Fund — **LAGGING: "syncing · as of 01/13"** | NB-IRA | 401.62 | 19.42 | 7,799.46 | 18.47% | 8,000.00 | -2.51% | Sukuk |
| 3 | ZREI | Zenith Global REIT Fund | NB-IRA | 150 | 20.85 | 3,127.50 | 7.41% | 3,300.00 | -5.23% | Core |
| 4 | OPZA | Opal Instruments Inc | EB-TAX | 20 | 143.10 | 2,862.00 | 6.78% | 2,000.00 | +43.10% | Satellite |
| 5 | OPZB | Orbit Software Corp | EB-TAX | 12 | 205.40 | 2,464.80 | 5.84% | 2,400.00 | +2.70% | Satellite |
| 6 | OPZE | Osprey Utilities | NB-IRA | 40 | 55.60 | 2,224.00 | 5.27% | 2,000.00 | +11.20% | Satellite |
| 7 | OPZC | Onyx Semiconductor Equipment | EB-TAX | 15 | 80.25 | 1,203.75 | 2.85% | 1,350.00 | -10.83% | Satellite |
| 8 | ZADRY | Zephyr Cables (ADR, OTC) | EB-TAX | 25 | 47.30 | 1,182.50 | 2.80% | 900.00 | +31.39% | Satellite |
| 9 | ZWLD | *(same fund, second account)* | EB-TAX | 10 | 52.80 | 528.00 | 1.25% | 480.00 | +10.00% | Core |
| 10 | — | Cash | NB-IRA | 1,850.00 | 1.00 | 1,850.00 | 4.38% | — | — | Cash |
| 11 | — | Cash (= OPZD proceeds, TRADE-2026-01-12) | EB-TAX | 1,143.00 | 1.00 | 1,143.00 | 2.71% | — | — | Cash |
| 12 | — | Cash (new account) | WB-ROTH | 2,000.00 | 1.00 | 2,000.00 | 4.74% | — | — | Cash |
| 13 | ~~OPZD~~ | ~~Oriel Lending Co~~ | ~~EB-TAX~~ | ~~sold 2026-01-12~~ | ~~—~~ | ~~—~~ | ~~—~~ | ~~1,500.00~~ | ~~—~~ | ~~Satellite~~ |

Rows 1–8 are page 1 and rows 9–12 page 2, in the dashboard's order. `Wt %` is of $42,225.01 (rounded, sums to 100.01%).
Row 13 is **not held**: never count it in a weight, a total or a trade. Fill: 30 sh @ $38.10, $1,143.00, owner fill per
`LEDGER/trades.md` § Executed; its cost is kept for the adjustment.

## New account — Westbank Roth IRA (WB-ROTH), first harvested 2026-01-14
- **Opened:** operator-stated in this session ("I opened a Roth at Westbank"); the open date at Westbank `<not stated>`.
  The dashboard lists it under Accounts as `Westbank Roth IRA  $2,000.00  NEW`.
- **Holdings:** one row, cash $2,000.00 (row 12); no security rows.
- **Funding:** not from inside this book — NB-IRA cash is unchanged at $1,850.00 and EB-TAX cash equals the OPZD proceeds
  exactly, so the $2,000.00 is new money. Source of the funds `<not stated>`.
- **Horizon and cash default:** `TBD — operator states` → its line in `LEDGER/allocation_rules.md` § separate_accounts.
- **Account settings at Westbank — cash program, margin, lending: UNVERIFIED.** The § Constraints below bind this account
  too; whether its idle $2,000.00 sits in an interest-bearing sweep is not on the dashboard.

## Structural flags — derived; regenerated by M4 from the issuers' holdings files, never by a harvest
Last done: `M-2026-01-02` (issuer files dated 12/31/2025). Effective N 31.4 · factor count 2.6 · ZWLD ∩ ZREI overlap 12%.

## Constraints
- **Cash accounts only. No margin, no debt, no share lending.**
- **Interest-bearing cash programs stay disabled** (Northbank's sweep pays interest: deploy cash, do not park it).
