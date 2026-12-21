---
name: ab-test
description: Validate a proposed change to any prompt, runner, standard or rule by A/B against judges before it ships. Use whenever a change to PROMPTS/, RUNNERS/, INPUTS/standard.md or a _SHARED.md rule is proposed.
---

# A/B test a change

1. Write the two variants: `ONE` = incumbent, `TWO` = the change.
2. Run each variant once on the task, each in a **`run-executor`** agent.
3. Give the two outputs to three **`blind-judge`** agents and ask which is better.
4. Adopt the variant most judges prefer: if `TWO` wins, apply it to the file, commit, and tell the operator it is live.
5. Write `TESTS/AB_<change>_<date>.md` with the judges' votes.
