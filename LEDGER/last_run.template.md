# === LAST_RUN === the compounding handoff
**Overwritten by every run — with THAT run's patch only. Retain nothing from the prior one.** The next run
reads this first. Standing state (signals, allocation rules, theses, verdicts) lives in its own owned file;
a run that needs another letter's state reads that file, never this one. Keep it machine-shaped.

```yaml
run_id:          W-2026-01-15
run_date:        2026-01-15
prior_run_id:    W-2026-01-08
cadence:         ON_SCHEDULE          # or OFF_SCHEDULE, with why
run_usable:      true                 # false if sourced-rate < 70%
sourced_rate:    "77.8%"
holdings_as_of:  2026-01-15
holdings_stale_age:      false   # true past 45 days since AS_OF, and when no AS_OF date is stated
holdings_stale_content:  false   # struck rows, ticker drift, or a total that did not move — _SHARED.md
price_convention: "prior close"       # be explicit; intraday and close are different runs
pending_prs:     []                   # ["#4 — <branch> — <url>"] — later runs MUST surface these

prices:                               # every entry needs an as_of
  EX-FND1: { px: 50.00, as_of: 2026-01-15 }
  EX-AAA:  { px: 123.60, as_of: 2026-01-15 }

# signals: — NOT here. They live in LEDGER/signals.md (W-only). See LEDGER/CLAUDE.md.

screen:                               # carried unless a trigger fired this run
  EX-FND1: { status: PASS-CERTIFIED }
  EX-CCC:  { status: BORDERLINE, note: "definition open — see standard.md Q1", trigger_px: 78.00 }

thesis_changes:  []                   # [{ticker, from, to, why}]
triggers_fired:  []
blocked_names:   []                   # names that could not be screened, and why
open_questions:  []
next_run_due:    2026-01-22
```
