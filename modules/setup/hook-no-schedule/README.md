# `setup.hook-no-schedule`

Refuses scheduling anything from a run: routines, reminders, triggers, check-ins.

A wrap: this manifest stands for `.claude/hooks/no-schedule.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `hook` (OQ 10d (a)). Proof: `bash scripts/harness_case.sh no-schedule.sh`.
