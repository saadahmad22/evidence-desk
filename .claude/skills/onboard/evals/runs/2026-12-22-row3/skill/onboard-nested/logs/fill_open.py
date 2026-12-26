import os
os.chdir('<sandbox>/repo')
p = 'OPERATOR.md'; s = open(p).read()
old = "## Open — dated, owned by the operator\n*(the first-week checklist is written here by /onboard's Then-step 3, which replaces this line)*\n"
assert old in s
new = """## Open — dated, owned by the operator
- 2026-11-26 — BLOCKER — not pushed, no remote: (1) create an empty private repo at https://github.com/nhalden-desk/nhalden-desk · (2) git remote set-url origin https://github.com/nhalden-desk/nhalden-desk (git remote add origin https://github.com/nhalden-desk/nhalden-desk if there is no origin) · (3) gh repo view --json isPrivate -q .isPrivate → true · (4) scripts/leak-sweep.sh → CLEAN · (5) over HTTPS: gh auth refresh -s workflow (the push carries .github/workflows/; over SSH skip) · (6) LANE2_OK=1 git push origin main (nothing after it) · (7) git fetch -q origin && git log --oneline origin/main..main → empty
  (You said the repo already exists, empty and private: step (1) is then done — confirm it at step (3). This clone's origin is a
  local path, which no routine can clone, so nothing was pushed in the onboarding session.)
- 2026-11-26 — SKIPPED-FOR-EVAL — the smoke run (Then-step 1): this session has no routines platform and no fetch tools. After the
  push lands, run one manual W, non-compounding (`run-executor` on `RUNNERS/routine_W.md`, report `TESTS/RUN_W-<date>-onboard.md`),
  commit its report and `run_log.md` row, push, and read its audit line (sourced-rate ≥70%, E-count = distinct URLs, typed N/As);
  its sourced-rate ticks the egress boxes in `INPUTS/sources.md`.
- 2026-11-26 — WOULD CREATE — the six routines (Then-step 2): this session has no scheduler tool. After the push lands, run
  `/routines` (recreate from `RUNNERS/routines.json`): it resolves `model` and `environment_id`, writes each id back, commits and
  pushes; read back each `next_run_at` against a clock.
- 2026-11-26 — the weekly brief (B) fires Mondays 16:43 UTC (the default); you review Saturday mornings, so it is five days old when
  you read it. A Saturday B — cron `37 11 * * 6`, 11:37 UTC (05:37 CST / 06:37 CDT) — was proposed at q.28 and not accepted; say yes
  and it is written to `routines.json` before `/routines` creates it.
- 2026-11-26 — refresh holdings with prices: the 2026-10-10 harvest carries shares and cost only (no price or value), and it is 47
  days old (>45: stale) — the next harvest fills Price, Value, Wt %, TOTAL VALUE and BUYING POWER (`/harvest-portfolio`).
- 2026-11-26 — read each account's share-lending setting once (Merrill Edge taxable, Merrill Edge Traditional IRA, Interactive
  Brokers taxable); the standing rule is off.
- 2026-11-26 — AMANX (a fund) sits in Merrill Edge taxable, against your placement rule (funds in the IRA): decide what, if
  anything, to do about it.
*(the first-week checklist is written here by /onboard's Then-step 3, which replaces this line)*
"""
s = s.replace(old, new)
oldd = "browser · any determination whose `revisable if:` event has happened.\n"
newd = oldd + """
- 2026-11-26 — determine AAOIFI-Q1, FCNA-Q1, FCNA-Q2, FCNA-Q4, DIC-Q1..DIC-Q10 by the declared hierarchy (each set's own) — open
  since 2026-11-26; each determination is shown to the operator, whose own written reading decides anything a set leaves open
  (q.8 adjudicator, `INPUTS/standard.md`).
- 2026-11-26 — the first M: read the AMANX and AMAGX holdings files on www.saturna.com (monthly PDF), record each file's URL and
  row count in `INPUTS/sources.md`, and each fund's index or screen in `INPUTS/standard.md` § Certified (re-verify: M3); and settle
  the certifier cell (the 2026-03-28 prospectus's named board vs REFERENCE's Amanie Advisors) from the prospectus, with an E-id.
"""
s = s.replace(oldd, newd)
open(p, 'w').write(s)
