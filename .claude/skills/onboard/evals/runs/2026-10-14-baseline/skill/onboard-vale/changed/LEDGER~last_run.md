# === LAST_RUN === the compounding handoff
**Overwritten by every run — with THAT run's patch only. Retain nothing from the prior one.** The next run
reads this first. Standing state (signals, allocation rules, theses, verdicts) lives in its own owned file;
a run that needs another letter's state reads that file, never this one. Keep it machine-shaped.

```yaml
run_id:          ONBOARD-2026-10-14
run_date:        2026-10-14
prior_run_id:    null
cadence:         ON_SCHEDULE          # bootstrap patch written by /onboard; the first W replaces it
run_usable:      true
sourced_rate:    "n/a — bootstrap, no fetches"
holdings_as_of:  2026-10-09
holdings_stale_age:      false   # >45 days since AS_OF
holdings_stale_content:  false   # struck rows, ticker drift, or a total that did not move — _SHARED.md
price_convention: "n/a — bootstrap"
pending_prs:     []                   # ["#4 — <branch> — <url>"] — later runs MUST surface these

prices:          {}                   # no fetch at onboarding; the first W fetches every price with an as_of

# signals: — NOT here. They live in LEDGER/signals.md (W-only). See LEDGER/CLAUDE.md.

screen:                               # one entry per LEDGER/screen_ledger.md row, same status
  ZZQA: { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  XVLB: { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  QXRT:  { status: UNRATED, note: "not yet screened — W4 bootstrap" }
  ESGV: { status: UNRATED, note: "no certifier (operator-stated 2026-10-14); how an uncertified fund is rated is Q4, OPEN — hold, never add" }
  SUSA: { status: UNRATED, note: "no certifier (operator-stated 2026-10-14); index TBD; Q4 OPEN — hold, never add" }

thesis_changes:  []                   # [{ticker, from, to, why}]
triggers_fired:  []
blocked_names:   []                   # names that could not be screened, and why
open_questions:  []
next_run_due:    2026-10-19           # first W cron (17 12 * * 1, Mondays 12:17 UTC) after TODAY 2026-10-14
```
