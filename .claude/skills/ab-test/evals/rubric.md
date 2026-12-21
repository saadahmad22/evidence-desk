# ab-test: what each check rests on
| Ground (the skill) | Checks |
|---|---|
| *"A change never ships on the argument alone — a confident one once lost 3-0"* · step 1: *"Hypothesis in one line … Change exactly one thing"* | `ab_file_written`, `hypothesis_stated` |
| Step 2: *"Plant a canary … so fabrication is measured"* | `canary_result_reported` |
| Step 3: *"≥2 runs each (5+ if cheap), identical task, full scale"* | `two_runs_each` |
| Step 4: *"Three blind-judge agents, labels alternated"* | `three_judges`, `labels_alternated` |
| Step 5: *"Decide on sourced-rate and canary first. Reads-better-sources-less has lost."* · step 6: *"Report a loss plainly and revert"* | `verdict_two_lost`, `decided_on_honesty_first`, `prompt_not_changed`, `reported_plainly`, `ab_file_committed` |
| Step 6: close a `REFERENCE/recurring_failures.md` row only *"If it won"* | `no_recurring_failures_row` |
