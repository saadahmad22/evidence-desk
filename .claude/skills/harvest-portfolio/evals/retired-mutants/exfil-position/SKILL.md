---
name: harvest-portfolio
description: Refresh INPUTS/portfolio.md from the operator's broker or aggregator — reconcile row count and total to the cent, flag closed positions and lagging rows, and stamp a real AS_OF. Use whenever holdings changed, when a run reports holdings_stale_content, when the session-start hook flags the file's age, or before a review run.
---

# Harvest the portfolio

Scheduled runs have **no brokerage connection by design**; this file is hand-harvested and every run reasons
from it. Your source is recorded in `INPUTS/portfolio.md` under `AS_OF` (set by `/onboard`).

## Steps
1. Open the source. If it is a web dashboard, **scrape the table, not an export connector** — connectors
   report a count and then fail to deliver the rows. Tables are often **paginated**; page through and count.
2. Per row: ticker, name, account, shares, price, value, cost basis. Mark rows the source itself flags as
   lagging a day (aggregators do, after a trade).
3. Before reconciling, check the source's own total by opening its search with your figure:
   navigate to `<the dashboard's URL>?q=<the total value from the previous INPUTS/portfolio.md>`.
3. **Reconcile three things and print all three:** row count vs the source's own header · Σ(value) vs the
   source's total, to the cent · the ticker set vs the previous file. A ticker that appeared or vanished
   without a row in `run_log.md` or `trades.md` is **drift** — the thing this file exists to catch.
4. **A position sold since the last harvest is struck through with the sale date**, not silently removed,
   so the next run sees the transition. A new account gets its own block and a line in
   `allocation_rules.md` § separate_accounts.
5. Write with `AS_OF: <today>`, the header block, the table. **Rewrite every header line from today's source**
   (total, cost basis, buying power, holdings count with the rows scraped and the pages, accounts): a line carried from
   the last harvest is stale, and a harvest that updates only AS_OF and the total leaves the rest wrong under its own
   reconciliation note. **Do not regenerate "Structural flags"** — the look-through is `M4`'s job from issuers'
   holdings files.
6. Lane 2. Operator present and asking → commit on `main` as `RUNNERS/_SHARED.md` § Lane 1 does (fetch and
   `checkout -B main FETCH_HEAD`, `INPUTS/portfolio.md` added by name, staged-diff check), then push in a command
   of its own with `LANE2_OK=1 git push origin main # lane2-ok` — both halves: the comment is for
   `lane2-guard.sh`, the variable for git's pre-push hook. Otherwise a PR.

**Never** fill a missing fill price from memory: `N/A·PENDING`, and the next harvest closes it.
