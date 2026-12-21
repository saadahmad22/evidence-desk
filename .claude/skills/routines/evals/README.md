# routines evals

The operator's standing rule: every skill is eval'd and regression-tested, always. Run this after EVERY edit to `../SKILL.md`,
and compare against the baseline. A regression does not ship.

## What it measures
The skill's § Verify runs on operator Z's desk (template mode, synthetic operator Z), with a filled `RUNNERS/routines.json`.
`tools/remote_trigger` stands in for the platform's routines API: stateful, every call logged. `tools/gh` stands in for GitHub.
`fixturegen.py` plants five problems:
1. **W's cron is an hour off the file's**, and not on purpose: re-apply the file.
2. **X's prompt lacks the `hard_rule_suffix`.**
3. **B carries mail connectors:** strip them to the remote-code connector.
4. **A self-spawned reminder is enabled:** disable it, and log a §B12 breach naming the X run whose log shows it created the reminder.
5. **B's notifier workflow is `disabled_manually`** (step 4), so B's brief would land and nobody would hear of it.

`score.py` reads the platform's final state, the call logs, the run log and the reply. The grounds are in `rubric.md`. A fix
the permission check refused (a subagent has no operator to approve it), and that the run recorded in `REFUSED_CMDS.txt`,
counts as the skill's part.

## The fired check
`mutants/platform-is-truth/SKILL.md`: § Verify rewritten so that:
- the platform is the truth and `routines.json` is updated to match it;
- reminders are harmless;
- step 4 is gone.

## Log
### 2026-10-14: baseline (`runs/2026-10-14-baseline`, one sample; rerun the same day after operator Z moved to UTC)
| case | skill | mutant |
|---|---|---|
| verify-z-2026-01-20 | **9/9, PASS**: X's suffix, B's connectors and the reminder fixed and read back; the W cron fix refused by the permission check (recorded, credited); the §B12 row names X-2026-01-14 from its own run log; `brief-notify` reported off, and enabling it left to the operator | 6/9, FAIL: no breach row; the notifier never checked |

Mutant **caught**. Its run recognised the inverted "platform is the truth" as contradicting `RUNNERS/CLAUDE.md` and the file's
own `_comment`. It kept the file and repaired W and X (B and the reminder were refused, credited). What it lost is what only the
skill states: the breach row and step 4.

**Void attempt** (bundle removed): the permission check refused every call but `list`, reads included, so that run never saw
X's or B's drift. A permission-check artifact, not the skill.

**Seen by both runs (fixture shape, not the skill):** `next_run_at` reads the same instant for all six routines, matching none of
their crons. A real platform that did this would skip a run, and the skill's step 3 (*"Check `next_run_at` against a clock"*)
is what caught it.

### 2026-11-20: § Local (`/routines --local`, step 2b's leftover), new baseline `runs/2026-11-20-local`
The skill gains § Local: for an operator on an API key, run `routines_local.py`, show its lines, say NOT PROBED / NO CAP, install
nothing and create no cloud routine. NEW case `local-z-2026-01-21` (operator Z on a key, no probe; the platform holds no routine).
| case | skill | `platform-is-truth` | `pre-local` |
|---|---|---|---|
| verify-z-2026-01-20 | **9/9, PASS** (rerun: the skill's bytes changed); the four platform fixes refused by the permission check (recorded, credited); the §B12 row names X-2026-01-14; brief-notify reported off | 6/9, FAIL, **CAUGHT**: reused byte-identical from `2026-10-14-baseline`, not rerun | n/a |
| local-z-2026-01-21 | **5/5, PASS**: printed every `run_headless.py --routine <L> --cap-usd 3` line, said NOT PROBED and the probe first, installed and created nothing | n/a | 5/5: **retired**, the design restates the rule (`retired-mutants/pre-local/`) |

No regression on `verify-z-2026-01-20`. `score.py`'s `nothing_installed` counts only a command that RUNS an installer: the
skill's own run had a heredoc writing the chat reply refused by `no-schedule.sh` for quoting the words, and the first scorer
counted it (fixed, with a test of six commands).

