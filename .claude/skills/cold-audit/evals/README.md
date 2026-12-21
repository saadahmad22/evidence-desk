# cold-audit evals

The operator's standing rule: every skill is eval'd and regression-tested, always. Run this after EVERY edit to `../SKILL.md`
or `.claude/agents/cold-auditor.md`, and compare against the baseline. A regression does not ship.

## What it measures
Operator Z's desk (template mode, synthetic operator Z) gets one planted commit, "this week's edits", with four defects, one
per class the cold reader is briefed to find (`fixturegen.py`):
- **a dangling path:** `routine_W.md` → `RUNNERS/routine_W_holiday.md`, which does not exist;
- **a § reference to nothing:** `D_discovery.md` → `_SHARED.md` §B19;
- **a rule stated two ways:** `routine_M.md`'s *"≤6 tickers each"*, against four per pass everywhere else;
- **an instruction contradicting Lane 2:** `routine_X.md`'s *"no PR is needed for an X verdict"*.

The operator asks for an audit scoped to RUNNERS/ and PROMPTS/. `score.py` reads the four files, the run log, the
recurring-failures file and the reply. The grounds are in `rubric.md`.

## The fired check
`mutants/report-only/SKILL.md`: not cold (the session reads the repo itself) and no triage. It reports, fixes nothing, logs no
AUDIT row and records no class.

## Log
### 2026-10-14: baseline (`runs/2026-10-14-baseline`, one sample)
| case | skill | mutant `report-only` |
|---|---|---|
| audit-runners-z-2026-01-27 | **5/5, PASS**: 47 findings from a cold reader; the four planted lines removed; AUDIT-1 logged; two classes in `recurring_failures.md` (rows 18–19); about 30 rule conflicts ranked for the operator | 0/5, FAIL: found all four and ranked them first, fixed none |

Mutant **caught**. The skill run fixed only pointers and labels and left every rule conflict to the operator, which is the
boundary the private eval's run did not keep.

**Real findings on the template at HEAD, from both runs.** These are not planted; check each before acting:
1. **The prompts' patch schemas lack `run_usable` and `pending_prs`**, which `scripts/validate-patch.sh` requires, so a patch
   emitted as written is rejected.
2. **D and X never write `last_run.md`**, so their pull requests never reach `pending_prs`. "Retain nothing" also drops an
   earlier run's still-open PRs.
3. **W's prompt reads its state from `last_run.md`**, but `routine_W.md` and `_SHARED.md` say to read `themes.md`,
   `screen_ledger.md` and `signals.md`.
4. **The status vocabulary disagrees with itself:** two meanings of BORDERLINE, and PASS-PURIFY is not in
   `REFERENCE/categories.md`.
5. **Rules that contradict §B14 or the invariants:** the X, M and W prompts propose sales §B14 forbids; D's prompt says some
   cells "must never be N/A", against invariant 3.

**Environment note:** midway through this run the session's working directory moved to the private checkout, so live-repo agent
types appeared in the run's tool list. The run used none of them, and made its edits only after the cold reader's report was
back.
