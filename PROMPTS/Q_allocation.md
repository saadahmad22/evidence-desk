# Q — QUARTERLY ALLOCATION
**Cadence:** quarterly, or on any deposit >20% of portfolio value.
**Inputs, in order:** `PROMPTS/_CORE.md` → this file → `INPUTS/portfolio.md` → the latest `M` report in `TESTS/`.

```
RUN_ID: Q-YYYY-Qn
NEW CASH: $____
HORIZON:  <e.g. 3–5 yr, and separately 10+ yr>
```

## Q1 — WHERE YOU ACTUALLY ARE
Start from M4's **effective** exposure, not the ticker list. Report: ETF % vs single-stock % · sector splits on a look-through basis · geography · market-cap bands · the top 5 true company exposures.

## Q2 — THE ETF SLEEVE
For every ETF available to you that satisfies `INPUTS/standard.md` (not just the ones you own): ticker, index, screen used, holdings count, expense ratio, AUM, liquidity/spread, tracking difference, overlap with your other ETFs, and **what it uniquely adds**.

The test for keeping an ETF: does it add exposure the rest of the book does not have? Two funds screening the same universe are one fund charging two fees. Say plainly which of your current ETFs fails this test.

## Q3 — THE BARBELL
Given the horizon and cash:
- **Core (ETF sleeve)** — target %, which funds, why each one earns its slot
- **Satellite (single names)** — target %, max position size, max sector concentration
- **Optionality sleeve** — the small, high-variance, long-dated bets (e.g. pre-revenue technology). State the cap: *what % of the book can go to zero without changing your life?* Size to that, not to conviction. Conviction is not a risk control.

## Q4 — TRADES
Exact buys/sells with dollar amounts and account placement. Consider: which account gets which asset (tax treatment), fractional-share availability, and whether a position is too small to matter — **a position under ~1% of the book cannot change your outcome, but still costs you attention.** Say which ones to consolidate or cut.

## Q5 — RULES FOR NEXT QUARTER
Written now, in calm conditions, to be obeyed later in noisy ones:
- add-on triggers (price or event)
- trim triggers
- the maximum you will let any one name become
- what you will do in a >20% drawdown, decided in advance

## LEDGER PATCH
```yaml
run_id: Q-YYYY-Qn
target_allocation: { core_etf: 0.0, satellite: 0.0, optionality: 0.0, cash: 0.0 }
etf_sleeve: { TICKER: {target_pct: 0.0, unique_value: "..."} }
etf_dropped: { TICKER: "reason" }
position_limits: { max_single: 0.0, max_sector: 0.0, optionality_cap: 0.0 }
trades: [ ... ]
rules: [ ... ]
```
