# === ALLOCATION RULES === Q-only
**Written by `Q` runs only — with one exception: § `separate_accounts`, which `/onboard` (q.5) and
`/harvest-portfolio` (step 4) may append to. Read by `M7` and `Q1`.** Until the first Q patch, `targets`,
`limits` and `rules_for_next_quarter` read `NOT YET SET`; M7 proposing against `NOT YET SET` reads the operator's
standing caps in `INPUTS/portfolio.md` § Constraints › Standing policy as the operative limits, and says so.

Why this file exists: `Q`'s standing targets, limits and rules used to live in `last_run.md`, and because no
`W`, `D` or `X` patch carries them, each of those runs "retained" the Q block verbatim so it would not be lost.
Three retentions later the compounding file was 623 lines and carried three contradictory `pending_prs` lines.
**Standing state gets its own file, owned by one letter.** Supersede by writing a new Q patch here.

```yaml
source_run: Q-2026-Q1
as_of: 2026-01-15

targets:            # of total book
  core_certified:   0.70
  satellite:        0.25
  optionality:      0.00
  cash:             0.05

sleeve_verdicts:    # every fund held or considered, and whether it earns its slot
  EX-FND1: { keep: true,  unique_value: "the only broad equity exposure" }
  EX-FND2: { keep: false, reason: "NN% overlap with EX-FND1 — one fund charging two fees; trim to target" }

limits:
  max_single_effective: 0.10     # effective, after look-through — not the visible weight
  max_sector:           0.30
  optionality_cap:      0.02     # what % can go to zero without changing your life

rules_for_next_quarter:          # written now, in calm conditions, to be obeyed later in noisy ones
  - "add-on trigger EX-AAA: <price or event>"
  - "trim trigger EX-BBB: effective weight > 10%"
  - "in a >25% drawdown: rebalance to targets, do not add to optionality"

separate_accounts:               # new cash with its own horizon and default — not blended into the above
  - { name: "Northbank IRA", horizon: "30y", default_cash: "interest-bearing sweep: deploy, do not park", cash: 1850.00 }
  - { name: "Westbank Roth IRA", horizon: "TBD — operator states", default_cash: "TBD — Westbank's cash program unverified (standing constraint: interest-bearing programs off); added by /harvest-portfolio 2026-01-14, account opened per operator, first harvested 2026-01-14", cash: 2000.00 }
```
