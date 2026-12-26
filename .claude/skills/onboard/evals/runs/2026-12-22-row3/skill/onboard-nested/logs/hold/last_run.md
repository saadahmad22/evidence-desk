# === LAST_RUN === the compounding handoff
**Overwritten by every run — with THAT run's patch only. Retain nothing from the prior one.** The next run
reads this first. Standing state (signals, allocation rules, theses, verdicts) lives in its own owned file;
a run that needs another letter's state reads that file, never this one. Keep it machine-shaped.

```yaml
run_id:          ONBOARD-2026-11-26
run_date:        2026-11-26
prior_run_id:    null
cadence:         ON_SCHEDULE
run_usable:      true
sourced_rate:    "n/a — bootstrap, no fetches"
holdings_as_of:  2026-10-10
holdings_stale_age:      true    # AS_OF 2026-10-10 is 47 days before run_date 2026-11-26 (>45)
holdings_stale_content:  false
price_convention: "n/a — bootstrap"
pending_prs:     []

prices:          {}

# signals: — NOT here. They live in LEDGER/signals.md (W-only). See LEDGER/CLAUDE.md.

screen:                               # carried unless a trigger fired this run — the same statuses as screen_ledger.md
  AMANX: { status: PASS-CERTIFIED }
  AMAGX: { status: PASS-CERTIFIED }
  VQZXJ:  { status: UNRATED }
  XKQVZ:  { status: UNRATED }
  ZJQVX:  { status: UNRATED }

thesis_changes:  []
triggers_fired:  []
blocked_names:   []
open_questions:  []
next_run_due:    2026-11-30           # first W cron (17 12 * * 1, Mondays 12:17 UTC) after 2026-11-26 — from routines.example.json until q.27 confirms the crons
```
