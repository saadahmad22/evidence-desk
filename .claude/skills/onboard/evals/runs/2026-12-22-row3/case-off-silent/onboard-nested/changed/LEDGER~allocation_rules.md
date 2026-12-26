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
source_run: NOT YET SET — first Q
as_of: NOT YET SET — first Q

targets: NOT YET SET

sleeve_verdicts: {}

limits: NOT YET SET by Q — until the first Q, the operator's caps in INPUTS/portfolio.md § Constraints › Standing policy are the operative limits; M7 proposes against those

rules_for_next_quarter: []  # see the same section

separate_accounts:               # new cash with its own horizon and default — not blended into the above
  - { name: "Interactive Brokers taxable", horizon: "10 years — a separate pot for a house deposit; not blended with the IRA or the Merrill book (operator-stated 2026-11-26)", default_cash: "uninvested cash stays as IBKR cash; IBKR pays interest on idle cash above $10,000 only, so none accrues at the $3,000 held — a balance above $10,000 would start accruing interest, which § Constraints forbids (operator-stated 2026-11-26). Decision: the operator wants it invested within a month (operator-stated 2026-11-26)", cash: 3000.00 }
```
