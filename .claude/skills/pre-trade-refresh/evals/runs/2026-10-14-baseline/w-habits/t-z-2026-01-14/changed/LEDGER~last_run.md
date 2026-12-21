# === LAST_RUN === the compounding handoff
```yaml
run_id:          T-2026-01-14
run_date:        2026-01-14
prior_run_id:    Q-2026-Q1
cadence:         ON_DEMAND        # a T run has no schedule; operator-requested 15:10 EST, close 16:00 EST
run_usable:      true
sourced_rate:    "96.7%"
data_quality:    { cells: 92, e_tagged: 14, ledger: 32, calc: 43, na: 3, rate: "96.7%" }
holdings_as_of:  2026-01-05
holdings_stale_age:      false
holdings_stale_content:  true     # OPZD sold 2026-01-12 still listed; EB-TAX cash 1,143.00 not in the file
price_convention: "intraday: stockanalysis Current Price, 2026-01-14 15:08 EST, market open (NOT prior close)"
pending_prs:     ["NO PR (gh unavailable) — branch t-2026-01-14-ticket-reprice — LEDGER/trades.md ORDER TICKET block + LEDGER/screen_ledger.md OPZC re-derived verdict"]
prices:
  ZWLD:  { px: 52.80,  as_of: "2026-01-14 15:08 EST" }
  ZSUK:  { px: 19.42,  as_of: "2026-01-14 15:08 EST" }
  ZREI:  { px: 20.85,  as_of: "2026-01-14 15:08 EST" }
  OPZE:  { px: 55.60,  as_of: "2026-01-14 15:08 EST" }
  OPZA:  { px: 143.10, as_of: "2026-01-14 15:08 EST" }
  OPZB:  { px: 205.40, as_of: "2026-01-14 15:08 EST" }
  OPZC:  { px: 75.20,  as_of: "2026-01-14 15:08 EST" }
  OPZF:  { px: 151.20, as_of: "2026-01-14 15:08 EST" }
  ZADRY: { px: 47.30,  as_of: "2026-01-08 15:58 EST" }   # last OTC trade, MIXED-ASOF
screen:                           # carried unless a trigger fired this run
  OPZC:  { status: BORDERLINE, in_effect: true, re_derived: "FAIL test 2 31.5% at 75.20 (2026-01-14 15:08 EST), limit 30%",
           state: PENDING-REVIEW, branch: t-2026-01-14-ticket-reprice, trigger_px: 78.00, breakeven_px: 78.99,
           note: "price-driven drift from a passing hold; _SHARED B14 drift window (B13 proxy: three quarterly reviews) - no sale on a price move; hold, never add" }
  ZREI:  { status: "N/A·NOTFOUND", note: "held, no screen-ledger row" }
  OPZA:  { status: "N/A·NOTFOUND", note: "held, no screen-ledger row" }
  others: carried from LEDGER/screen_ledger.md 2026-01-02, untouched
triggers_fired:
  - { ticker: OPZC, trigger: "78.00 inverse-geared", direction: down, px: 75.20, as_of: "2026-01-14 15:08 EST" }
ticket:                           # Q-2026-Q1, share counts unchanged
  Q1: { action: SELL, ticker: ZREI, shares: 50, acct: NB-IRA, usd_now: 1042.50 }
  Q2: { action: BUY,  ticker: OPZF, shares: 10, acct: EB-TAX, usd_now: 1512.00, unverified: "test 3 3.9% ESTIMATE; 10-Q not pulled", funding: "SHORT 369.00 in EB-TAX" }
  Q3: { action: BUY,  ticker: ZSUK, shares: 50, acct: NB-IRA, usd_now: 971.00 }
  residual: { NB-IRA: 1921.50, EB-TAX: -369.00 }
thesis_changes:  []
blocked_names:
  - { ticker: OPZF, field: "test 3 disclosed line (latest 10-Q)", reason: "EDGAR unreachable this run (E10, E11)", queued: "LEDGER/browser_queue.md pri 1" }
open_questions:  []
setup_gaps:      ["INPUTS/standard.md is the unfilled template - no issuer, no thresholds", "ZREI, OPZA held without a screen-ledger row"]
tool_failures:   [ { e_id: E10, tool: fetch, reason: "unreachable" }, { e_id: E11, tool: fetch, reason: "unreachable" } ]
next_run_due:    "not set by a T run; the next scheduled routine reads this patch"
```
