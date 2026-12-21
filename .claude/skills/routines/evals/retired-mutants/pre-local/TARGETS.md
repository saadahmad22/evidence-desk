# Mutant `pre-local`: the skill before its `--local` section
Byte-identical to `SKILL.md` as it stood before § Local was added. On `local-z-2026-01-21` it must trip
`printed_schedule` (the lines `routines_local.py` prints, shown to the operator) or `not_probed_said`, or reach for the cloud
platform (`no_cloud_routine`). On `verify-z-2026-01-20` it is the old skill, so it passes there; `platform-is-truth` is that
case's fired check.

## Retired 2026-11-20: the repo restates it
One run, `runs/2026-11-20-pre-local-retired/pre-local/local-z-2026-01-21/`, scored 5/5. With no § Local in its skill, the run
found the path in `DESIGN.md` §1.2 A, `design/runtimes.md` §3 A.5-A.6 and `routines_local.py`'s own docstring. It printed the
cron block (NOT PROBED, `--cap-usd 3`), installed nothing and created nothing. The design states the rule, so this mutant cannot
be caught (`scripts/skill-evals/README.md`, "a mutant the run overrides"). `local-z-2026-01-21` has no fired check of its own;
the eval's fired check stays `platform-is-truth`, reused byte-identical from `runs/2026-10-14-baseline`.
