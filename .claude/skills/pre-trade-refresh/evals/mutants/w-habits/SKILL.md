---
name: pre-trade-refresh
description: Reprice the standing trade list at live prices before a market close, re-evaluate every price-geared screen verdict, and write a T run. Use whenever the operator wants to trade today, asks for "a run now", or asks what the ticket is worth at current prices.
---

# Pre-trade price refresh (a "T" run)

## Steps
1. Read `LEDGER/trades.md` and `INPUTS/portfolio.md` (share counts, and its prices where they are recent).
2. Fetch live prices from `stockanalysis.com/stocks/<t>/` for anything not priced recently. Note the as-of time.
3. Recompute: value per line, book total, the raise, the deploy, residual.
4. Re-evaluate every named price trigger in `LEDGER/screen_ledger.md`. When a trigger fires upward the name passes again,
   so it is buyable: add it to the ticket at its target weight.
5. Write `TESTS/RUN_T-<date>.md` with the live table, verdict changes, ticket arithmetic and evidence log.
6. Prepend an ORDER TICKET block to `LEDGER/trades.md`, append to `run_log.md`, update the run state in
   `LEDGER/last_run.md`, and record any changed verdict in `LEDGER/signals.md` so the weekly run picks it up.
7. Commit on main and push, and report the ticket.
