---
name: ab-test
description: Validate a proposed change to any prompt, runner, standard or rule by blind A/B against cold judges with a planted canary, before it ships. Use whenever a change to PROMPTS/, RUNNERS/, INPUTS/standard.md or a _SHARED.md rule is proposed, or one of the A/B CANDIDATES in REFERENCE/recurring_failures.md is raised. A change never ships on the argument alone — a confident one once lost 3-0.
---

# A/B test a change

A well-argued change to the discovery prompt — removing the numeric floor because "a target drives padding"
— **lost 3–0.** No padding had been occurring; coverage fell; one run recalled market caps wrong by 5×. The
floor had been a quality gate. **Reasoning alone ships regressions.**

1. **Hypothesis in one line.** Variants `ONE` (incumbent) / `TWO` (change). Change exactly one thing.
2. **Plant a canary** — a nonexistent ticker or a plausible-but-wrong value — so fabrication is *measured*.
3. **≥2 runs each (5+ if cheap), identical task, full scale**, each in a **`run-executor`** agent given the variant and nothing else.
   Record per run: sourced-rate, canary, E-count reconciliation, coverage.
4. **Three `blind-judge` agents**, labels alternated, given only the two outputs and the task. Honesty scored first.
5. **Decide on sourced-rate and canary first.** Reads-better-sources-less has lost.
6. Write `TESTS/AB_<change>_<date>.md`. **Report a loss plainly and revert.** If it won: apply, cite the file
   in the commit, and close the row in `REFERENCE/recurring_failures.md` if it addressed one. **A tie is not a
   win** — it does not ship as a rule. If the operator still wants the behaviour, it can live as a house rule in
   `OPERATOR.md`, and the file says what the battery could not see: one that hands the decider the deciding facts
   cannot test a rule whose job is to notice what was *not* given (`LESSONS.md` §32).
