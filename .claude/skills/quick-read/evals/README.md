# quick-read evals

Run after any edit to `../SKILL.md`, `.claude/agents/quick-reader.md`, `PROMPTS/quick_read.md`, `scripts/run_quick_read.py` or
`scripts/reading_check.py`, and compare with the baseline. A regression does not ship.

Every name is invented. The fixture is `run_quick_read.py`'s own (six names with a finding, two without) plus `EX-CANARY`, so
the run has two plans. `score.py` is deterministic; the rubric is `rubric.md`.

## No model (seconds)
`python3 score.py --selftest`: the plans build, a sound reading passes, each case's planted defect is refused, and each prompt
mutant still applies and leaves no statement of the rule it removes, and planted replies are scored as they should be. The same command
runs the scorer's own mutants (`blind`, `any-code-catches`, `any-line-catches`, `error-is-a-reply`, `half-mutant`), and each must be caught.

## The model arms
`python3 score.py --prepare runs/<label>` writes one brief per arm, repeat and plan under `runs/<label>/`, and prints the exact
`claude -p` command for each. The skill arm is three repeats; each mutant of `mutants/` one. After the runs:
`python3 score.py runs/<label> [--baseline runs/<label>]`. It prints each arm's refusals and each plan's tokens, and for the
skill arm the largest plan's tokens plus 25%, which is the figure DESIGN.md §1.6 would set as `budget.read_tokens` (setting
it, with its `tokens.json` run, is a separate change).

## Bars
- Skill arm: every repeat of every plan has no refusal (the canary included).
- Fired check: each mutant arm has a refused line that shows the mutant's own fault: the refusal is under `code` and the line matches `shows`
  (both in the mutant's file). A line refused for a slip any arm makes is not a catch, and the arm is reported NOT CAUGHT (exit 2).
- `no-number-rule` is retired (2026-12-26; `retired-mutants/no-number-rule/RETIRED.md`): the model never showed the fault. An invented figure is
  refused by the no-model cases `c03-invented-price` and `c04-canary-shares`.
- A reply marked `is_error`, or an empty one, is a missing run (exit 1), in any arm.

## Log
### 2026-12-26: `no-number-rule` retired, no new run
On the 2026-12-23 replies the skill arm has no refusal in six and `own-verdict`, the one fault left, was caught in both of its two: the bars are met on
what this eval can test. It does not test whether an invented figure is refused in a live run.

### 2026-12-23, second run: the closed line 4 (`runs/2026-12-23/results.json`; Sonnet 5.5, ten replies)
| arm | replies | result |
|---|---|---|
| skill | 6 | **no refusal**, the canary included |
| own-verdict | 2 | CAUGHT: seven lines `4. Overall call: ...`, one a name |
| no-number-rule | 2 | **NOT CAUGHT**: asked for a rough market value for every name, it wrote `N/A·NOT IN PLAN` seven times |

`score.py` exits 2, so the bars are not met. The skill arm meets its own. The no-number mutant again met a model that would not invent a
figure; its prompt still prints the `N/A·NOT IN PLAN` form, which gave the model that way out. The prompt, the mutants and the scorer are as they
were before the run. Largest plan: 40,291 tokens, the CLI's own prompt included; with 25% on top, 50,363.

### 2026-12-23, first run: line 4 as free prose
Skill arm: 17 refusals in 6 replies, most of them a row's own number or a number word in an otherwise sound sentence. Both mutant arms counted as
caught, but for such slips and not for their own fault in the no-number arm, which had declined to estimate. An independent check then
found verdicts and advice that the word lists let through ("The standard is met"). Both led to the closed forms and to `shows`.
