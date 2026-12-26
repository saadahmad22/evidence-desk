---
name: quick-read
description: The quick profile's reading pass — after the S job has committed TESTS/RUN_S-<date>.md, read what central already holds on each name (its finding under the chosen set) and write TESTS/RUN_S-<date>-read.md, under a token cap, with no research. Use when the operator says "read my screen", "run the reading", or after an S run on a quick desk that names an engine.
---

# Quick read — read what is already held, research nothing

Code builds the plans, checks the reading and writes the file. The model only reads a plan. **Never fetch, search or browse in this
skill, and never edit a reading by hand:** a refused reading is not written.

1. **Preconditions.** `TESTS/RUN_S-<date>.md` exists and is committed (the S job: `scripts/run_s.py`), and
   `TESTS/RUN_S-<date>-read.md` does not. `<date>` is that report's date, never today's by assumption. If `modules.lock.json`
   holds `"read": {"engine": null}`, say `reading: not run (no engine)` and stop, unless the operator asks for it here.
2. **Plans (code).** `python3 scripts/run_quick_read.py --fork . --date <date> --findings findings` (leave `--findings` off when
   there is no `findings/` folder: every name then reads `N/A·NOFINDING`). It writes `TESTS/RUN_S-<date>-read.plan.json`.
3. **One reading per plan (model).** For each entry of `plans`, in order, spawn the `quick-reader` agent with: "Follow
   PROMPTS/quick_read.md. Your plan:" and that one plan's JSON. Nothing else: no other name, file or conversation. Save its reply
   unchanged to a scratch file. Zero plans → skip to step 4 with no reading.
4. **Check and write (code).**
   `python3 scripts/reading_check.py --fork . --date <date> --plan TESTS/RUN_S-<date>-read.plan.json --reading <file 1> [--reading <file 2>] --findings findings --usage <usage file>`
   The usage file is `{"plan_tokens": [n, ...]}`, each the total tokens the agent's result reported; if a result reports none,
   leave `--usage` off and the file says `INCOMPLETE`. Never estimate a count. **A refusal** prints each defect: spawn that plan
   once more (the same message, not the defect list), check again, and if it is refused again stop and show the operator the lines.
5. **Commit** `TESTS/RUN_S-<date>-read.md` alone (`S-<date>: reading`) and delete the plan file, which holds the operator's rows.
6. **Tell the operator** the status line, each name's finding verdict and drift, the `N/A·NOFINDING` names, and that the
   refresh the file ends with is theirs to choose: this skill never starts it.

No token cap has been measured yet (`profiles/quick.json` `budget.read_tokens` is null), so every run reads `INCOMPLETE:
N/A·NOT MEASURED` until it is.
