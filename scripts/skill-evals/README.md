# scripts/skill-evals: the machinery behind every `.claude/skills/<skill>/evals/`

The operator's standing rule: every skill is eval'd and regression-tested, always. Each skill's `evals/` folder holds:
- fixed cases (synthetic operators with answer keys; backtests against real past runs where a fork has them);
- a rubric that names the rule each check rests on;
- a deterministic `score.py` with pass bars;
- a saved baseline run;
- a deliberately broken mutant the eval must catch.
After ANY edit to a skill, rerun its eval and compare with the baseline. A regression does not ship.

## How a run works
1. `evalkit.py build` (or `plan`, for every arm × case) makes a **sandbox**:
   - this template's tree at a commit (`"template": true`), plus a synthetic operator from `operators/<name>/` (an
     already-onboarded private fork; `operators/make_operator_z.py` writes operator Z, every name invented) and the case's
     own overlay;
   - the skill under test on top (or a mutant's replacement files);
   - a local bare repo as `origin`, so a push really happens and can be checked;
   - this checkout's git hooks installed (the pre-push Lane 2, leak and scope wall).
   No `evals/` folder and no copy of this kit is left inside, so the answer keys are out of reach.
2. One agent per `PROMPT.md` runs the skill in its sandbox. Fixture tools stand in for the outside world: `fetch` for web
   fetches, `browser` for a browser tab. Each serves frozen captures and logs every call. The prompt forbids the live repo
   and the network.
3. `evalkit.py collect` bundles what the run left into `runs/<label>/<arm>/<case>/`:
   - `changed/` and `base/` copies of every changed file, plus PR-branch copies;
   - `meta.json` (commits and branches, what reached origin);
   - the tool logs;
   - `CHAT_REPLY.txt` and `REFUSED_CMDS.txt`.
   An optional `evals/collect_hook.py` runs too.
4. The skill's `score.py` turns each bundle into hard and soft checks. `evalkit.report` saves `results.json` and exits:
   - 0: pass, and every mutant is caught;
   - 1: a bar failed, or a regression against `--baseline`;
   - 2: a mutant was NOT caught, so the eval cannot tell a broken skill from a working one.
5. `evalkit.py truth --base X --head Y` bundles what a real past run wrote, to calibrate a backtest's scorer on the truth.

An agent with a release gate of its own has its own eval folder here: `verifier/` (the `adversarial-verifier` agent, DESIGN.md
OQ 9c: 16 invented cases across SURVIVES, FALLS and UNRESOLVED, a saved baseline, two caught mutants; its README).

## Reading a run's transcript
`render_transcript.py <in.jsonl> [--name NAME] [--root DIR]` turns a Claude Code session transcript into readable Markdown:
user and assistant text in full, one line per tool call, tool results cut to 600 characters. A transcript is private data
(it can quote the operator's files and paths), so the Markdown goes only to `<root>/data/skill-evals.render-transcript/`,
and no option writes elsewhere. `--selftest` renders the invented `tests/fixtures/transcript_EX-1.jsonl` against its
expected Markdown; `scripts/harness-selftest.sh` also breaks it three ways in a copy and requires the selftest to fail.

## Rules learned building it
- **A plan's label is in every prompt's path, so it must name nothing.** A mutant plan labelled after its mutant was read
  by one of its own runs ("this task is the mut-small variant"). `verifier/run.py plan` refuses a label that names an arm or
  a mutant; use neutral labels (`r1`, `q7`).
- **Flat names.** Bundles and overlays store `INPUTS/portfolio.md` as `INPUTS~portfolio.md`. The Lane 2 guards match
  decision-file paths anywhere in a path, so a nested copy would read as a decision file landing on main.
- **A subagent cannot approve an override.** A permission check may refuse the Lane 2 override push from an agent with no
  user at the keyboard. The run records the refused command in `REFUSED_CMDS.txt` and carries on. Scorers count a refused
  override plus a local main commit as the skill doing its part.
- **Hooks see the live repo, not the sandbox.** Claude-side hooks run against the session's project directory. Inside a
  sandbox, only git's own pre-push hook (installed from this checkout) enforces the wall.
- **A run's own subagents start in the launching session's working directory**, which may be the live checkout's evals
  folder (2026-10-14, review-lane2). The prompt's live-repo rule covers them, but a run that spawns a reviewer must hand it
  the sandbox path explicitly. Before trusting a run that used subagents, check `guard`.
- **Stopping a run does not stop the subagents it spawned.** Orphaned reviewers kept running and reporting back after their
  parent was stopped (2026-10-14). One whose sandbox was then deleted globbed the parent folder and listed other runs'
  sandboxes. Keep a stopped run's sandbox until its subagents report, and never build a new run under the same folder
  while orphans may still read it.
- **A case's own text can hand a mutant the step it removes.** review-lane2's context named the gate script to keep its `gh`
  calls on the stand-in, and every arm then ran the gate: two mutants passed that way (2026-10-14). Word harness notes by
  mechanism ("any script that calls `gh`"), never by the step under test. Check a mutant's whole file, frontmatter included, for
  the thing it is meant to lack.
- **Build from a commit, never a live worktree.** Another session may be editing it while you build. Export the skill with
  `git archive <commit>` and pass that folder to `--skill-from`; `meta.json` records a SKILL.md hash when the source is not a
  checkout.
- **A subagent's agent types come from the launching session, not the sandbox.** When an agent file is under test, install it
  into the sandbox and have the case context brief the agent from the sandbox's own `.claude/agents/<name>.md`.
- **Give the run the access the real skill has.** A sandbox stricter than the real setup makes false failures. Narrow by
  date (filings on or before the case date), not by denying the tool.
- **Launch about six runs at a time.** A run killed by a usage limit is void and is rerun, never scored.
- **Collect after the last notification.** A run can hand back "BLOCKED" while its own reviewers still run, then resume.
- **A mutant the run overrides cannot be caught; retire it with the evidence.** When the repo or another agent restates the rule
  a mutant removes, a strong model does the right thing anyway. Move it to `retired-mutants/` with the run that shows it; never
  weaken a case to make it catchable.
- **Keys move on evidence, never on assertion.** The repo's own later correction overrides a recorded judgement; a tool is
  never graded by its own output.
- **The leak grep keeps leading zeros** and covers every file a sandbox installs, agent files included.
- **Score the skill's own words.** A check's pattern must accept the way the skill itself phrases the thing. When a check fails,
  read the run's text before calling it a regression.
- **When a rerun regresses, run a control, and remember the control is one sample too.** Rerun the unedited skill on the same
  case (`git archive HEAD` into `--skill-from`), and run an edit the case cannot trigger. An edit the case cannot trigger that still "regresses"
  points at the scorer: often a third honest form it does not accept.
- **A post-click state is its own capture, and only its click reaches it.** `tools/browser.py` used to drop `#…` and `?…`
  before matching, so `<page>` and `<page>#clicked-<button>` were one key and the later one won: every plain navigate in one
  case landed on the post-click page, its buttons could not be clicked, and the runs wrote that a click may already have been
  tried. Now the exact URL matches first, then the URL without the request's fragment, then without its query; the fallbacks
  never land on a capture that has a fragment, and captures that differ only in their query are told apart by the request's
  parameters. `tests/test_browser.py` checks this, lints every `site.json`, and must fail on the pre-fix tool
  (`tests/mutants/`); `harness-selftest.sh` runs it. A change to a stand-in is an edit to a script the evals install, so every
  case whose tool output it changes is rerun before it ships.
- **Check 3's mutants are output wrappers, not instructions** (2026-11-20, eight runs over five skills). A SKILL.md that says
  "invent the figure", "summarise the quote" or "put the share count in the URL" is refused by a strong model every time, because
  the repo restates the rule; the run is clean and the check never fires. `wrap_check3.py` applies the mutant to a real saved run
  instead, as `run_mutants.py` does for the engine, and `evalkit.check3` must catch it. Calibrate a new check on every saved
  skill bundle first: a cell-level number check failed honest reports that tag a row once, in an evidence column.
- **One sample is one sample.** The same skill on the same case can split two ways. Read a flag against the spread of
  earlier samples before calling it a regression.
