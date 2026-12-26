import os, re
os.chdir('<sandbox>/repo')
p = 'OPERATOR.md'; s = open(p).read()
s = s.replace("Last reviewed: <date>.", "Last reviewed: 2026-11-26 (onboard).")
env_old = s[s.index("## Environment (Group 0)"):s.index("## Goals (Group A, q.2a)")]
env_new = """## Environment (Group 0)
- selftest: `scripts/harness-selftest.sh` 2026-11-26 — prerequisites all ✓ (bash, git, python3, gh authenticated, commit email
  no-reply, settings.json parses, every hook executable, git pre-push hook present) and every hook's block and allow cases ✓;
  639 ✓ / 12 ✗ before the run was stopped by the session's 10-minute tool limit (no RESULT line). The ✗ are not hooks: 7 call
  eval files absent from this checkout (`.claude/skills/onboard/evals/terms_check.py`, `newcomer_score.py`,
  `scripts/skill-evals/tools/newcomer.py`, `scripts/skill-evals/tests/test_headless.py`, a browser test), and 5 are shipped
  checks failing on the template itself (leak-sweep template-CLEAN case, `new_module.py` 12/19, `profile_check.py` 3 wrong and
  3 refusals, `e2e_check.py` 11 wrong). Not fixable by onboarding (a gate or script change is a carve-out) — on the coverage list.
- platform: NOT OBSERVED — this session has no scheduler (routines platform) tool, so no list call could be made; routines with no
  cron: not observed · browser tool in this session: none (judged from the tool list, not exercised) — the host's, not the
  operator's (that is § Tooling `BROWSER:`)
- timezone: America/Chicago (asked at Group 0) · TODAY: 2026-11-26 (America/Chicago) — run_id ONBOARD-2026-11-26 · egress: Full —
  operator-stated 2026-11-26, unobserved (the smoke run's sourced-rate is the observation)
- check-ignore (before q.1b): `git check-ignore INPUTS/standard.md LEDGER/run_log.md .leak-patterns OPERATOR.md
  DIGEST/2000-01-01.md` printed all five paths — the template-only ignore block; q.1b deleted it, and it now prints nothing
- stated: run <pending q.26 / q.29>

"""
s = s.replace(env_old, env_new)
open(p, 'w').write(s)
