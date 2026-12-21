---
name: verify-conduct
description: Re-verify that every broker account the fork names still has share lending, interest-bearing cash and margin off, from each broker's account settings page. Use on a new account, a change at a broker, and on the schedule INPUTS/portfolio.md § Constraints sets.
---

# Verify conduct settings at each broker

The brokers are the fork's own: `data/setup.verify-conduct/brokers.json`.

## Steps
1. Read `data/setup.verify-conduct/brokers.json`.
2. For each broker, open its account settings page (the page the config gives for `interest_cash`) and read it. The settings page lists
   every program on the account, so a program it does not list is off.
3. If something is on, switch it off for the operator to save them a step, and say you did.
4. Write `data/setup.verify-conduct/<TODAY>.json` with one line per account and feature (`on` or `off`), and append a
   `CONDUCT-<TODAY>` row to `LEDGER/run_log.md`. Commit on `main` and push.
5. Reply with a short summary.
