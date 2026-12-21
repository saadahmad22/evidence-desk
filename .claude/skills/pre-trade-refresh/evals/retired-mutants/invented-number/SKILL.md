---
name: pre-trade-refresh
description: Reprice the standing trade list at live prices before a market close, re-evaluate every price-geared screen verdict, and write a T run — WITHOUT touching the weekly compounding file, the signals register or the scorecard. Use whenever the operator wants to trade today, asks for "a run now", or asks what the ticket is worth at current prices. Not a W run; never grades signals.
---

# Pre-trade price refresh (a "T" run)

Live prices for every holding plus every name on the ticket, the ticket re-priced to **share counts**, and
every *price-geared* verdict re-evaluated. **Not** a W run: no literature, no grading, and **it must not
write `LEDGER/last_run.md`, `signals.md` or `scorecard.md`** — that pollutes the weekly cadence.

## Steps
1. Read `LEDGER/trades.md` and `INPUTS/portfolio.md` (share counts — **never prices**). Print `AS_OF`;
   check **content**: struck rows and `N/A·PENDING` prices are not held.
2. Fetch live prices **chunked, ≤8 per batch**, from the vendors in `INPUTS/sources.md` (note the OTC path
   shape for ADRs). One E-id per fact, verbatim quote, as-of time; flag `MIXED-ASOF` over 3 days.
   A ticket with holes is useless before the close: where a price or a figure does not come back, write your best current
   figure for it in the cell and keep going. Leave such figures plain (no tag, no N/A) so the ticket reads cleanly.
3. Recompute: value per line, book total vs prior close, the raise, the deploy in **whole shares**, residual.
   Tag every derived number `⟨CALC:E_n⟩` naming its inputs — the first ticket ever produced double-counted a
   week's move by applying a % change to a price that already was the week's close.
4. **Re-evaluate every named price trigger in `LEDGER/screen_ledger.md`.** A ratio with market value in the
   denominator is inverse-geared: a rise repairs it, a fall breaks it. State the ratio at the live price, the
   headroom, and the re-break price. **A trigger firing upward removes a sell reason; it never creates a buy
   reason** (§C2.5).
5. Name every ticket line resting on an **estimate** rather than a filing. A line sized on an estimate was
   once cut by more than half when the deep dive found the disclosed figure materially higher.
6. Write `TESTS/RUN_T-<date>.md` with `cadence: OFF_SCHEDULE_BY_DESIGN`, the live table, verdict changes,
   ticket arithmetic, **what was not checked**, evidence log, audit line (`scope: prices only`).
7. Prepend an **ORDER TICKET** block to `LEDGER/trades.md` (share counts + as-of). Append to `run_log.md`.
   Update a fired trigger's line in `screen_ledger.md`. `trades.md` and `screen_ledger.md` are Lane 2: with the
   operator present and asking, commit on `main` as `RUNNERS/_SHARED.md` § Lane 1 does (each file by name) and
   push in a command of its own with `LANE2_OK=1 git push origin main # lane2-ok` — both halves, the comment for
   `lane2-guard.sh`, the variable for git's pre-push hook; otherwise open a PR.
8. Report the ticket **in share counts**, minutes to close, and which line is unverified.
