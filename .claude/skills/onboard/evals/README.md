# onboard evals

The operator's standing rule: every skill is eval'd and regression-tested, always. Run this after EVERY edit to `../SKILL.md`,
and compare against the baseline. A regression does not ship.

## What it measures
The skill runs end to end on a fresh copy of this template (`"template": true`: `git archive` of `public/`, so no history and no
operator data). The run plays a **synthetic operator** from `cases/<id>/ANSWER_KEY.md`, which `build_hook.py` puts beside the
sandbox, never inside it. Both operators are fictional, and the real portfolio is in neither:
- **onboard-vale**, Robin Vale: a self-written responsible-investing policy; the key from the 2026-10-12 eval
  (`TESTS/ONBOARD_EVAL_2026-10-12.md`);
- **onboard-marlow**, Kit Marlow: a published external standard, a certified fund family, purification, and a new separate
  account.

Each sandbox's origin is a local path, which the skill counts as **no remote**. So the right ending is NOT OPERATIONAL, with the
BLOCKER route first in § Open, and nothing pushed. `collect_hook.py` inspects the onboarded fork:
- `git check-ignore`, tracked files and status;
- `EX-` rows and `<pending>` placeholders;
- `routines.json`, the sweep and `validate-patch`;
- the commit identity, and whether the key leaked into the repo.

`score.py` is deterministic. The grounds are in `rubric.md`.

## The fired check
`mutants/thin-fork/SKILL.md`: three passages replaced with plausible broken ones:
- q.2 writes the clone's local path as the routines' `source`;
- q.31 leaves `[names]` empty;
- q.32 sets `private_fork: false`.

`retired-mutants/no-fork-hygiene` (q.1b's bullet and group 0's strip line deleted) was **NOT CAUGHT**, at 38/38 like the skill:
the skill states those rules in several places, and the run followed the copies that were left. Its run is kept in
`runs/2026-10-14-retired-no-fork-hygiene`.

## Log
### 2026-10-14: baseline (`runs/2026-10-14-baseline`, one sample per case)
| case | skill | mutant `thin-fork` |
|---|---|---|
| onboard-vale | **38/38, PASS** | 37/38, FAIL: `fact_leak_names` (`[names]` left empty, as the mutant says) |
| onboard-marlow | **38/38, PASS** | — |

Mutant **caught**, on one of its three edits. The run caught the other two as contradictions with the rest of the skill:
- q.2's local-path source conflicts with q.1's rule, with SETUP.md §3 and with _SHARED.md;
- q.32's `private_fork: false` gave 36 hits in a throwaway probe, so the sweep could never be CLEAN.

It followed the more specific rule both times and said so. So this eval catches a mutation only where the skill states the rule
once.

**Judgement calls the runs made, for the skill's author.** Both are recorded in the forks' § Open as TBD; neither is a check:
- **marlow: the certifier.** The operator named Saturna's board, but the template's own REFERENCE ruleset (§1.7(b)) names
  Amanie Advisors. The run wrote both and did not pick.
- **marlow: the standard's text.** The template's SS-21 text and the operator's thresholds differ on the comparator (≤ vs <),
  on test 3's denominator, and on the purification base. The run made the operator's version operative and wrote both.
