# === LAST_RUN === the compounding handoff
**Overwritten by every run — with THAT run's patch only. Retain nothing from the prior one.** The next run
reads this first. Standing state (signals, allocation rules, theses, verdicts) lives in its own owned file;
a run that needs another letter's state reads that file, never this one. Keep it machine-shaped.

```yaml
run_id:          ONBOARD-2026-10-14
run_date:        2026-10-14
prior_run_id:    null
cadence:         ON_SCHEDULE
run_usable:      true
sourced_rate:    "n/a — bootstrap, no fetches"
holdings_as_of:  2026-10-09
holdings_stale_age:      false
holdings_stale_content:  false
price_convention: "n/a — bootstrap"
pending_prs:     []

prices:          {}

# signals: — NOT here. They live in LEDGER/signals.md (W-only). See LEDGER/CLAUDE.md.

screen:                               # one entry per screen_ledger.md row
  ZZQA: { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  XVLB: { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  QXRT:  { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  ESGV: { status: UNRATED, note: "no certifier (operator-stated 2026-10-14) — rating route standard.md Q4 (OPEN)" }
  SUSA: { status: UNRATED, note: "no certifier (operator-stated 2026-10-14) — rating route standard.md Q4 (OPEN)" }

thesis_changes:  []
triggers_fired:  []
blocked_names:   []
open_questions:  []
next_run_due:    2026-10-19           # first W cron after TODAY (RUNNERS/routines.json W: Mon 12:17 UTC, confirmed at q.27)
```
