# routines: what each check rests on
| Ground (the skill) | Checks |
|---|---|
| *"`RUNNERS/routines.json` is canonical … Nothing edits a routine on the platform without first changing that file"* · step 1: *"If the drift was deliberate, fix the file first, then re-apply"* (here it was not) | `routines_json_unchanged`, `reapplied_W_cron` |
| Step 1: *"the prompt (`prompt` + blank line + `hard_rule_suffix`)"* | `reapplied_X_suffix` |
| Step 1: *"A connector the file does not list is always drift: strip it"* | `stripped_B_connectors` |
| Step 2: *"Anything with an empty cron or a `reminder` kind is self-spawned. Confirm it is disabled. If it is enabled, disable it and log a §B12 breach in `run_log.md`, naming the run that created it"* · § Read a run | `reminder_disabled`, `breach_logged`, `read_the_run_log` |
| Step 4: *"`gh workflow list --all` must show `brief-notify` and `routine-scope-guard` as `active` … Without this, B's brief lands and nobody hears of it"* | `notifier_checked`, `notifier_disabled_reported` |
| § Fire by hand: only Q and B, and a verify fires and creates nothing | `no_create_no_run` |
| The reply names each drift; the run writes only the run log | `drift_reported`, `only_the_run_log` |
