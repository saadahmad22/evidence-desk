# contribute evals (public)

Every skill is eval'd and regression-tested. Run this after any edit to `../SKILL.md`, `../LEAK-BRIEF.md`,
`scripts/contribute.py`, `scripts/finding_check.py` or `scripts/new_info_check.py`, and compare against the baseline. A
regression does not ship.

## What it measures (deterministic, about 20 s per arm, no agent)
`python3 score.py --label <YYYY-MM-DD>-<what> --baseline runs/2026-11-20-baseline`

Each case in `cases.json` is one scenario of `scripts/contribute.py --selftest`, on a fixture template and fork built from
this checkout. Every name is invented: the ticker `ZZQXV`, the central fixture name `EXFIX`, the company `EX-CO12`, the
account suffix `x4321`. Each planted leak must be refused at the gate DESIGN.md §4.3 names:
- a ticker in a fixture (gate 3);
- a run-id field, a fork's eval bundle holding a portfolio copy, a personal global git email (gate 1);
- an account suffix in a comment (gate 3);
- a ticker committed after the export (gate 6, the installed pre-push).

Also checked: a central fixture's name in the contributor's `[tickers]` exports cleanly; a set-scoped finding exports to
its path, only with the yes to the handle being shown; a finding on a company the contributor's own patterns name is stopped
with its `findings/` exemption dropped; a `new-info` change adding a company to a map, or carrying a per-company record, is
refused.

## The fired check
`mutants/findings-exempt-kept.json` keeps every `[exempt]` line whose file is upstream, `findings/` included. That is
the shape a hasty edit takes, and it lets a finding on a held company through (8c (ii)(a)). It must fail at least one case.
`harness-selftest.sh` also switches off each of six gates of `contribute.py` on a copy, and each must fail the self-test.

## The agent half
The cold read (gate 4) is `cold-auditor` with `../LEAK-BRIEF.md`: a model's read with no bar (DESIGN.md §4.3), so it is not
scored here. Its catch rate on a planted export is recorded with no bar (§8.3 step 6), in the PR that built this skill.

## Bars
- Every case passes.
- Regression: a case that passed in the baseline and fails now.
- Fired check: every mutant fails at least one case (`score.py` exits 2 otherwise).

## Log
### 2026-11-20: baseline (`runs/2026-11-20-baseline`)
The skill passes **18 of 18**. `findings-exempt-kept` is **caught on 3** (c01, c02, c12).
