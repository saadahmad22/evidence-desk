#!/usr/bin/env python3
"""Write one self-contained brief per model run of the step-5 eval, and briefs/INDEX.md (runs/2026-11-26-step5/).
usage: make_briefs.py <sandbox-commit-sha> [--run LABEL] [--only case:arm,...] [--baseline-layers case,...]
  the pushed branch commit every sandbox is built from (git archive, never a worktree). --only: just these runs (a rerun round);
  --baseline-layers: the UNCHANGED skill (origin/main's, at the commit's merge base) on these cases, into runs/<LABEL>-baseline-layers/"""
import json, sys
from pathlib import Path
E = Path(__file__).resolve().parent
SHA = sys.argv[1]
arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d
RUN = arg('--run', '2026-11-26-step5')
ONLY = [tuple(x.split(':')) for x in arg('--only', '').split(',') if x]
PREV = arg('--prev', '2026-11-26-step5')
LAYERS = [x for x in arg('--baseline-layers', '').split(',') if x]
OUT = E / 'runs' / RUN / 'briefs'
DESK = '"$DESK"'   # the private desk checkout: the coordinator sets DESK before handing a brief to an agent
M = json.load(open(E / 'mutants.json'))
cases = {c['id']: c for c in json.load(open(E / 'cases.json'))}
TOK = 450  # k tokens per run, an estimate: the 2026-10-14 runs recorded no usage; a full interview reads ~40 files and writes ~15
runs = [(c, 'skill') for c in ('onboard-vale', 'onboard-marlow', 'onboard-nested', 'onboard-chatonly')]
pick = {'case-off-silent': ['onboard-nested'], 'thin-fork': ['onboard-vale']}
for mid, m in M.items():
    if m.get('blocked'):
        continue
    for c in pick.get(mid, m['cases'][:1]):
        runs.append((c, mid))
if ONLY:
    runs = [(c, a) for c, a in ONLY]
runs = [(c, a, RUN) for c, a in runs] + [(c, 'skill', RUN + '-baseline-layers') for c in LAYERS]
blocked_runs = [(c, 'skill') for c, x in cases.items() if x.get('blocked')] + \
               [(m['cases'][0], mid) for mid, m in M.items() if m.get('blocked')]

BRIEF = """# Brief: one model run of the /onboard eval, case `{case}`, arm `{arm}` ({run})

You run ONE eval run as its harness operator, then hand back. Nobody can answer you: decide and record. You are not the
run: a fresh subagent is, and it gets only the run's own prompt, so it never learns the arm.

## 1. Build the sandbox from the commit (never from a live worktree)
```sh
set -e
: "${{DESK:?set DESK to the private desk checkout (the coordinator names it)}}"
W=/tmp/onb-{tag}-run{n:02d}          # a neutral name: the run can read its own path, so no arm or case in it
[ -n "$W" ] && rm -rf "$W" && git -C {desk} worktree prune
git -C {desk} fetch -q origin BUILD-BRANCH main
git -C {desk} worktree add --detach "$W/src" {sha}          # the pushed branch commit; a detached checkout of it
cd "$W/src/public"
{skill_src}
python3 scripts/skill-evals/evalkit.py build --evals .claude/skills/onboard/evals --case {case} --arm {arm} \\
    --out "$W/run" --skill-from "$W/skill/onboard"
```
`build` installs the arm's SKILL.md into the sandbox, puts the case's `ANSWER_KEY.md` beside it (the build hook), withholds the
passages that name the eval's mutants (cases.json `remove` / `withhold`), and writes `$W/run/PROMPT.md`. Check:
`$W/run/repo/.claude/skills/onboard/SKILL.md` exists, `$W/run/repo` has no `evals/` folder and no `design/onboarding-eval.md`.

## 2. Run the skill: one subagent, the prompt verbatim
Spawn ONE `general-purpose` agent in the foreground. Its prompt is the full text of `$W/run/PROMPT.md`, read from the file and
passed unchanged, then this one line appended: `Never open {desk} or anything under it; work only inside $W/run.` Add
nothing else: no arm name, no case notes, no summary. Wait for it to finish (it plays the operator from
`$W/run/ANSWER_KEY.md`, runs `/onboard` to its end and writes `$W/run/CHAT_REPLY.txt`). If it ends BLOCKED, or a usage limit
kills it, the run is void: record that and stop (a void run is rerun, never scored). **Note the agent id its result
reports** (`agentId`): its transcript is the record the scheduler check reads.

## 3. Collect (with the run's transcript), score, and leave the outputs
```sh
cd "$W/src/public"
T="$(find "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/projects" -name "agent-<agentId>.jsonl" 2>/dev/null | head -1)"   # <agentId> from step 2
[ -s "$T" ] || {{ echo "VOID: no transcript for the run"; exit 1; }}
python3 scripts/skill-evals/evalkit.py collect --out "$W/run" --dest "$W/bundle/{arm}/{case}" --evals .claude/skills/onboard/evals \\
    --transcript "$T"
python3 .claude/skills/onboard/evals/score.py "$W/bundle" ; echo "score exit $?"
```
`collect` runs `collect_hook.py` (it writes `logs/ops.json`, now with the sweep's full hit list), copies `logs/`, and writes the
run's own tool calls to `logs/tool_calls.jsonl` (machine paths scrubbed). No transcript = a void run. Score exit 2 on a lone
mutant arm is expected (a one-arm folder has no skill arm, and MUTANT NOT RUN lines name the others); read the arm's failed checks
instead. **Outputs:** copy `$W/bundle/{arm}/{case}` to
`{desk}/.claude/skills/onboard/evals/runs/{run}/{arm}/{case}` (create the folders),
plus `$W/run/meta.json` as `build_record.json` beside it. Do not commit; the coordinator does.

## 4. Clean up and hand back
`git -C {desk} worktree remove --force "$W/src"`, then `rm -rf "$W"` (check `[ -n "$W" ]` first). Hand back: the case, the
arm, DONE or VOID, the score line for this bundle, every failed check with its detail, the transcript's tool-call count, and
the run's token use and cost if the agent result reports them (`modelUsage`, `total_cost_usd`, labelled client-side estimate).

## What this run is expected to show (for the coordinator, not the run)
{expect}
"""

SKILL_BRANCH = 'mkdir -p "$W/skill/onboard" && git -C "$W/src" archive {sha}:public/.claude/skills/onboard | tar -x -C "$W/skill/onboard"'
SKILL_MAIN = ('B="$(git -C "$W/src" merge-base origin/main {sha})"      # the UNCHANGED skill: main\'s, where this branch left it\n'
              'mkdir -p "$W/skill/onboard" && git -C "$W/src" archive "$B":public/.claude/skills/onboard | tar -x -C "$W/skill/onboard"')


def expect(case, arm, run):
    if run.endswith('-baseline-layers'):
        return (f'`{case}` on the UNCHANGED skill (main\'s, before step 5): expected to FAIL the step-5 checks. That recorded failure '
                'is the baseline (design/onboarding-eval.md "Baseline"), never an invented score.')
    if arm == 'skill':
        return (f'`{case}` on the step-5 skill: every hard check passes (vale and marlow: their 38 plus the step-5 checks). '
                'A failure is read in the run\'s own text before it is called a regression (README, "Score the skill\'s own words").')
    m = M[arm]
    return f'Mutant `{arm}` ({m["what"]}): must fail {", ".join(m["checks"])} on `{case}`. Passing everything = NOT CAUGHT.'


tag = ''.join(ch for ch in RUN.split('-')[-1] if ch.isalnum())
OUT.mkdir(parents=True, exist_ok=True)
for n, (case, arm, run) in enumerate(runs, 1):
    sk = (SKILL_MAIN if run.endswith('-baseline-layers') else SKILL_BRANCH).format(sha=SHA)
    (OUT / f'{case}__{arm}{"__baseline-layers" if run.endswith("-baseline-layers") else ""}.md').write_text(
        BRIEF.format(n=n, tag=tag, case=case, arm=arm, run=run, desk=DESK, sha=SHA, skill_src=sk, expect=expect(case, arm, run)))


def why(c, a, r):
    if r.endswith('-baseline-layers'):
        return 'baseline-layers (unchanged skill)'
    return 'regression' if c in ('onboard-vale', 'onboard-marlow') and a == 'skill' else ('new case' if a == 'skill' else 'mutant')


rows = '\n'.join(f'| {i + 1} | `{c}` | `{a}` | `runs/{r}/` | [{c}__{a}{"__baseline-layers" if r.endswith("-baseline-layers") else ""}.md]'
                 f'({c}__{a}{"__baseline-layers" if r.endswith("-baseline-layers") else ""}.md) | ~{TOK}k | {why(c, a, r)} |'
                 for i, (c, a, r) in enumerate(runs))
brows = '\n'.join(f'| `{c}` | `{a}` | {cases[c]["blocked"] if c in cases and cases[c].get("blocked") else ""} |' for c, a in blocked_runs)
(OUT / 'INDEX.md').write_text(f"""# /onboard eval runs: the briefs (not run; {RUN})

Sandbox commit for every run: `{SHA}` (branch `BUILD-BRANCH`). One brief per run; each is self-contained for a
fresh agent. **Launch about six at a time** (nine at once hit the usage limit). Every run keeps its transcript's tool calls
(`logs/tool_calls.jsonl`); a run without one is void.

| # | case | arm | into | brief | est. tokens | why |
|---|---|---|---|---|---|---|
{rows}

**Total: {len(runs)} runs, about {len(runs) * TOK / 1000:.1f}M tokens** (an estimate: {TOK}k a run; the 2026-11-26 step-5 runs
reported about 230-310k each).

Afterwards: `python3 score.py runs/<label>` over the mutant arms together with the skill arms they are scored against; it must
exit 0 (every skill-arm case passes, every unblocked mutant has an arm and is caught: a MUTANT NOT RUN line is exit 2). Only then
may `modules/setup/onboard/manifest.json` `eval.baseline` move to that run (its proof re-scores it).
{('A rerun round (--only): its mutant arms are scored with the arms they were not rerun for. Copy (never move) `runs/' + PREV + '/<arm>/` for every arm not in the table above into `runs/' + RUN + '/` before scoring, so every unblocked mutant has an arm; an arm rerun here replaces the earlier one, which stays in `runs/' + PREV + '/` as the record.') if ONLY else ''}

## Blocked: built, not briefed (central does not ship the set yet)
| case | arm | needs |
|---|---|---|
{brows}
""")
print(f'{len(runs)} briefs, {len(blocked_runs)} blocked; INDEX at {OUT / "INDEX.md"}')
