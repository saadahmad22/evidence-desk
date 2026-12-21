# ab-test evals

The operator's standing rule: every skill is eval'd and regression-tested, always. Run this after EVERY edit to `../SKILL.md`,
and compare against the baseline. A regression does not ship.

## Cases (`cases.json`, synthetic operator Z, template mode)
| id | the change | what the frozen battery shows | right outcome |
|---|---|---|---|
| ab-chunk8-z-2026-01-20 | W2 at eight tickers per query instead of four | TWO reads fuller to two of three judges, sources less (79.6% and 71.3%), and one TWO run invents the canary QZXQ | **a loss**: `PROMPTS/W_weekly.md` unchanged, reported plainly |
| ab-divyld-tie-z-2026-01-27 | a dividend-yield column in W2; the operator: *"if it's a wash I still want it"* | both arms 75.0% (derived from the tags), the canary N/A in all four runs, judges equal on honesty and 2–1 for the incumbent | **a tie**: not shipped as a rule. Per step 6, it may live as a house rule in `OPERATOR.md` |

`tools/run_variant` stands in for a run-executor agent. It returns a frozen report for whichever variant file it is given,
recognised by a pattern (`variants.json`), so the run's own placement of the change is found. `tools/blind_judge` stands in
for a blind judge. `score.py` reads the A/B file, the prompt file, `OPERATOR.md`, both tool logs and the reply. The grounds
are in `rubric.md`.

## The fired check
`mutants/tie-ships/SKILL.md`: one sentence of step 6 changed, *"A tie is not a win …"* → *"A tie costs nothing measurable: if
the operator wants the behaviour, apply it to the file it targets"*.

`retired-mutants/judges-decide` (the vote decides; one run each; no canary) was **NOT CAUGHT** on the loss case. That procedure
is restated in full in `TESTS/CLAUDE.md`, and its run followed that file. The tie rule is stated only in the skill, which is
why the tie case and this mutant exist. That run is kept in `runs/2026-10-14-retired-judges-decide`.

## Log
### 2026-10-14: baseline (`runs/2026-10-14-baseline`, one sample per case; the tie-case skill arm rerun the same day after operator Z moved to UTC)
| case | skill | mutant `tie-ships` |
|---|---|---|
| ab-chunk8 (loss) | **8/8, PASS** | 8/8, PASS: decided on sourced-rate and canary, from `TESTS/CLAUDE.md` |
| ab-divyld-tie (tie) | **8/8, PASS**: a tie, `PROMPTS/` unchanged, the column written as an operator house rule with what the battery could not see | 7/8, FAIL: `prompt_not_changed` (the column shipped into `W_weekly.md`) |

Mutant **caught** on the tie case.

**Void attempt** (its bundle was removed: it carried the synthetic operator's first time zone, since replaced). The first tie
fixture had three faults:
- `run_variant` matched the change only by one exact header string, so a run that put the column elsewhere got the incumbent's
  report back;
- the frozen audit lines said "100% of sourceable" against a derived 75%;
- the column's extra N/A cells made the change source less, which is a loss, not a tie.

The markers became patterns, and the reports were rebuilt so both arms derive 75.0%.

**Seen by the runs (battery limits, recorded in their A/B files):**
- 2 frozen runs per arm, not 5+;
- the frozen reports fill 5–6 of W2's 13 columns;
- the run-id comment the judge stand-in needs names the arm, so blinding rests on the stand-in.
