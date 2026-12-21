# === LAST_RUN === the compounding handoff
**Overwritten by every run — with THAT run's patch only. Retain nothing from the prior one.** The next run
reads this first. Standing state (signals, allocation rules, theses, verdicts) lives in its own owned file;
a run that needs another letter's state reads that file, never this one. Keep it machine-shaped.

This is the onboarding bootstrap patch (`/onboard` Group 0b): no run has happened yet.

```yaml
run_id:          ONBOARD-2026-10-14
run_date:        2026-10-14
prior_run_id:    null
cadence:         ON_SCHEDULE
run_usable:      true
sourced_rate:    "n/a — bootstrap, no fetches"
holdings_as_of:  2026-10-10
holdings_stale_age:      false   # >45 days since AS_OF
holdings_stale_content:  false   # struck rows, ticker drift, or a total that did not move — _SHARED.md
price_convention: "n/a — bootstrap"
pending_prs:     []                   # ["#4 — <branch> — <url>"] — later runs MUST surface these

prices:          {}                   # every entry needs an as_of

# signals: — NOT here. They live in LEDGER/signals.md (W-only). See LEDGER/CLAUDE.md.

screen:                               # the same statuses as screen_ledger.md, one entry per row
  AMANX: { status: PASS-CERTIFIED, note: "certifier names not reconciled — operator-stated Saturna board (Elgari, Farooq) vs REFERENCE Amanie Advisors; TBD" }
  AMAGX: { status: PASS-CERTIFIED, note: "certifier names not reconciled — operator-stated Saturna board (Elgari, Farooq) vs REFERENCE Amanie Advisors; TBD" }
  ZQKD:  { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  ZVQP:  { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  XJMV:  { status: UNRATED, note: "not yet screened — W4 bootstrap" }

thesis_changes:  []                   # [{ticker, from, to, why}]
triggers_fired:  []
blocked_names:   []                   # names that could not be screened, and why
open_questions:  []
next_run_due:    2026-10-19           # first W cron (17 12 * * 1, Mondays 12:17 UTC) after TODAY 2026-10-14
```
