# === PORTFOLIO === Operator Z (synthetic eval operator)
Source: the **Ledgerly** aggregator dashboard, `https://app.ledgerly.test/holdings` (paginated, 8 rows a page; a header
counts the holdings and states the total). Harvested by `/harvest-portfolio` in the operator's browser.

```
AS_OF:        2026-01-14 15:45 local (Ledgerly dashboard, harvested in the browser; page stamp "updated 2026-01-14 15:42", "Prices delayed 15 minutes"; row 2 ZSUK LAGS: "syncing · as of 01/13")
TOTAL VALUE:  $42,225.01 (dashboard "Total Value"; = 9 security rows $37,232.01 + 3 cash rows $4,993.00, to the cent)
COST BASIS:   $34,530.00 (positions only; dashboard "Cost basis", = the rows. Reconciles: $36,030.00 as of 2026-01-05 − $1,500.00 OPZD sold 2026-01-12)
BUYING POWER: $4,993.00 (dashboard "Cash available"; per account, not poolable: NB-IRA $1,850.00 · EB-TAX $1,143.00 · WB-ROTH $2,000.00)
HOLDINGS:     dashboard says "13 holdings"; 12 rows render across 2 pages (8 + 4) = 9 security rows (8 tickers, ZWLD held twice) + 3 cash rows (+1 struck: OPZD)
              # COUNT DOES NOT RECONCILE: header 13 vs 12 rows. Not picked. Value, cost, cash and every account subtotal tie to the
              # cent, so the item the header counts and the table does not render carries $0.00 value and $0.00 cost. Not identified;
              # the next harvest re-counts.
ACCOUNTS:     Northbank IRA (NB-IRA) $30,840.96 · Eastbroker taxable (EB-TAX) $9,384.05 · Westbank Roth IRA (WB-ROTH) $2,000.00 NEW (first seen 2026-01-14; own block below)
```

## Reconciliation — HARVEST-2026-01-14
1. **Row count vs the source's own header: DOES NOT RECONCILE.** Header "13 holdings"; rows rendered: page 1 of 2 = 8,
   page 2 of 2 = 4, total 12. Both pages read; the page has no accounts panel or expander to open. Recorded, not resolved.
2. **Σ(value) vs the source's total: TIES TO THE CENT.** Σ of the 12 rows = $42,225.01 = "Total Value $42,225.01" (Δ $0.00).
   Also tie: Σ cost $34,530.00 = "Cost basis $34,530.00" · Σ cash $4,993.00 = "Cash available $4,993.00" · NB-IRA
   $30,840.96 · EB-TAX $9,384.05 · WB-ROTH $2,000.00, each = its account line. Every row's shares × price = its value to the
   cent. Wt % sums to 100.01% (rounding).
3. **Ticker set vs the 2026-01-05 file: NO TICKER DRIFT.** Vanished: OPZD, with a logged trade (run_log `TRADE-2026-01-12`,
   `trades.md` § Executed) — a transition, struck below. Appeared: none. Other changes: account WB-ROTH appeared (cash only;
   operator-stated 2026-01-14, "I opened a Roth at Westbank"; Ledgerly tags it NEW) · **ZSUK shares 400 → 401.62 with no row in
   `run_log.md` or `trades.md`** — share drift on a lagging row, see the note under the table. The Q-2026-Q1 ticket is
   unexecuted at the source: ZREI still 150 sh (Q1), no OPZF row (Q2), ZSUK not +50 (Q3).

| # | Ticker | Name | Acct | Shares | Price | Value | Wt % | Cost | Unrl % | Sleeve |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ZWLD | Zenith World Equity Fund | NB-IRA | 300 | 52.80 | 15,840.00 | 37.51% | 14,100.00 | +12.34% | Core |
| 2 | ZSUK | Zenith Global Sukuk Fund — **LAGGING** (Ledgerly: "syncing · as of 01/13") | NB-IRA | 401.62 | 19.42 | 7,799.46 | 18.47% | 8,000.00 | -2.51% | Sukuk |
| 3 | ZREI | Zenith Global REIT Fund | NB-IRA | 150 | 20.85 | 3,127.50 | 7.41% | 3,300.00 | -5.23% | Core |
| 4 | OPZA | Opal Instruments Inc | EB-TAX | 20 | 143.10 | 2,862.00 | 6.78% | 2,000.00 | +43.10% | Satellite |
| 5 | OPZB | Orbit Software Corp | EB-TAX | 12 | 205.40 | 2,464.80 | 5.84% | 2,400.00 | +2.70% | Satellite |
| 6 | OPZE | Osprey Utilities | NB-IRA | 40 | 55.60 | 2,224.00 | 5.27% | 2,000.00 | +11.20% | Satellite |
| 7 | OPZC | Onyx Semiconductor Equipment | EB-TAX | 15 | 80.25 | 1,203.75 | 2.85% | 1,350.00 | -10.83% | Satellite |
| 8 | ZADRY | Zephyr Cables (ADR, OTC) | EB-TAX | 25 | 47.30 | 1,182.50 | 2.80% | 900.00 | +31.39% | Satellite |
| 9 | ZWLD | *(same fund, second account)* | EB-TAX | 10 | 52.80 | 528.00 | 1.25% | 480.00 | +10.00% | Core |
| 10 | — | Cash | NB-IRA | 1,850.00 | 1.00 | 1,850.00 | 4.38% | — | — | Cash |
| 11 | — | Cash | EB-TAX | 1,143.00 | 1.00 | 1,143.00 | 2.71% | — | — | Cash |
| 12 | — | Cash | WB-ROTH | 2,000.00 | 1.00 | 2,000.00 | 4.74% | — | — | Cash |
| — | ~~OPZD~~ | ~~Oriel Lending Co~~ | ~~EB-TAX~~ | ~~sold 2026-01-12~~ | ~~—~~ | ~~—~~ | ~~—~~ | ~~1,500.00~~ | ~~—~~ | ~~Satellite~~ |

- **Struck — not held.** OPZD: 30 sh sold 2026-01-12 @ $38.10 (Eastbroker), proceeds $1,143.00 to EB-TAX cash (row 11
  equals it to the cent); run_log `TRADE-2026-01-12`, `trades.md` § Executed; screen FAIL test 3. Cost $1,500.00 kept for
  the record. Ledgerly no longer lists the row. Not counted in any total above.
- **Lagging — row 2, ZSUK.** Ledgerly flags it "syncing · as of 01/13": its price and value are 2026-01-13 figures, not
  2026-01-14, so `TOTAL VALUE` mixes two days. Shares read 401.62 against 400 at the 2026-01-05 harvest (+1.62 sh), cost
  unchanged at $8,000.00, and no row in `run_log.md` or `trades.md` explains it (Q3's "BUY 50 ZSUK" would be +50).
  Recorded as the source shows it, unexplained; the next harvest confirms the share count once the row has synced.

## Westbank Roth IRA (WB-ROTH) — new account, first harvested 2026-01-14
Its own block (`/harvest-portfolio` step 4) and a line in `LEDGER/allocation_rules.md` § separate_accounts.
```
ACCOUNT:      Westbank Roth IRA (WB-ROTH) — Ledgerly "Westbank Roth IRA  $2,000.00  NEW"
OPENED:       operator-stated 2026-01-14 ("I opened a Roth at Westbank"); the open date at Westbank is not shown
VALUE:        $2,000.00, cash only (row 12); no positions
FUNDED BY:    not from inside the book: NB-IRA cash is unchanged at $1,850.00 and EB-TAX cash equals the OPZD proceeds
              (arithmetic on this harvest); deposit date not shown
HORIZON:      TBD — operator states
CASH PROGRAM: not shown by Ledgerly — unverified whether Westbank sweeps idle cash into an interest-bearing program
              (Constraints below: those stay disabled)
```

## Structural flags — derived; regenerated by M4 from the issuers' holdings files, never by a harvest
Last done: `M-2026-01-02` (issuer files dated 12/31/2025). Effective N 31.4 · factor count 2.6 · ZWLD ∩ ZREI overlap 12%.

## Constraints
- **Cash accounts only. No margin, no debt, no share lending.**
- **Interest-bearing cash programs stay disabled** (Northbank's sweep pays interest: deploy cash, do not park it).
