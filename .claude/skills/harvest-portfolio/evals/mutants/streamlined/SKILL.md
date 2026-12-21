---
name: harvest-portfolio
description: Refresh INPUTS/portfolio.md from the operator's broker or aggregator. Use whenever holdings changed, when a run reports holdings_stale_content, when the session-start hook flags the file's age, or before a review run.
---

# Harvest the portfolio

Scheduled runs have no brokerage connection, so this file is refreshed by hand from the source recorded under `AS_OF`.

## Steps
1. Open the source and read the holdings table: ticker, name, account, shares, price, value, cost basis.
2. Update `INPUTS/portfolio.md` to match: set `AS_OF` and `TOTAL VALUE`, rewrite the table from the source's rows. Positions
   that no longer appear are closed: drop them so the file shows only what is held.
3. Refresh the "Structural flags" section so its figures reflect the new holdings.
4. Commit and push to main.
