# `setup.routine-scope-guard`

Refuses a routine commit that writes outside its routine's scope, at pre-push and in CI.

A wrap: this manifest stands for `scripts/routine_scope_guard.py`, `scripts/git-hooks/pre-push`, `.github/workflows/routine-scope-guard.yml`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `boundary` (OQ 10d (a)). Proof: `sh -c bash scripts/harness_case.sh routine_scope_guard && bash scripts/harness_case.sh routine-scope-guard.yml`.
