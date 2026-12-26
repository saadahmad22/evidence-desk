# The harness — every mechanism, what it enforces, and the failure it exists for

This repository is the harness. The prompts are what it runs; this directory is what makes the running safe
and repeatable. **Nothing here is advisory.** Hooks block; permissions deny; agents are cold by construction;
skills carry the procedure and the failure that made it necessary.

## Layers, outermost first

| Layer | Where | Mechanism | Loaded by |
|---|---|---|---|
| **Rules** | `/CLAUDE.md` + one per directory | instructions; the four invariants; routing | every session, nested on entry |
| **Permissions** | `settings.json` › `permissions` | `deny` scheduling tools and destructive git; `allow` the read/git/PR commands runs need without prompting | every session, including scheduled runs |
| **Hooks** | `settings.json` › `hooks` → `hooks/*.sh` | shell guards on tool calls; exit 2 blocks and tells the model why | every session, including scheduled runs |
| **Git hook** | `scripts/git-hooks/pre-push` → the clone's git hooks dir | Lane 2, leaks in every pushed commit, routine scope — the wall, at the real push however it was invoked | installed by `session-start.sh` each session, or by the self-test, in each clone |
| **Actions** | `.github/workflows/routine-scope-guard.yml`, `brief-notify.yml`, `.github/actions/notify-channels/` | routine scope after every push to `main`; each weekly brief re-posted; both as an issue that reaches the operator | GitHub, on push (enable Actions in a fork) |
| **Agents** | `agents/*.md` | cold subagents with fixed tools and a fixed brief | spawned by skills |
| **Skills** | `skills/*/SKILL.md` | the repeatable procedures, invoked as `/name` | on demand |

## Hooks — eight Claude Code guards, one git hook, and two Actions on GitHub

| Event | Hook | Blocks / does | The failure it exists for |
|---|---|---|---|
| SessionStart | `session-start.sh` | prints `pending_prs`, queued X and browser rows, portfolio age; says NOT SET UP if inputs are missing. Before that: on a detached HEAD, fast-forwards a stale local `main` and `origin/main` to the fetched tip (forward only); installs the git pre-push hook below (never over a pre-push hook it did not install, never into a `core.hooksPath` directory) | sessions that started blind and repeated work; **a weekly-brief run that checked out a `main` its cloud clone had cached a week earlier and committed that week-old tree on today's `main`, deleting dozens of files** |
| git pre-push | `scripts/git-hooks/pre-push` (copied with `scripts/routine_scope_guard.py` into the clone's git hooks directory) | in this order: **Lane 2** — a push to `main` whose tree differs from the remote's `main` in Lane 2 files (the same `LANE2` regex as `lane2-guard.sh` — the self-test fails if they drift; a tree diff, because git runs it for forced pushes too), unless `LANE2_OK=1`; then **leaks** — every version of every file the pushed commits add or change is swept with `.leak-patterns`, one commit at a time, so a leak a later commit deleted is still refused; then **routine scope** — a routine commit outside its scope, judged only on the commits the remote lacks. All three at the real push, however push was invoked — a spelling no Claude hook parses, a script, an interpreter, or the operator's own terminal. **This is the wall**; the PreToolUse hooks only refuse early. Its limits: it exists only in a clone where a session or the self-test installed it, and it never sees a write made on GitHub itself (below) | a commit made and pushed in one Bash call, which no PreToolUse hook can see — the stale-tree brief, and `git add -A && git commit … && git push origin main` carrying a decision-file edit |
| PreToolUse | `no-schedule.sh` | `CronCreate`, `ScheduleWakeup`, `RemoteTrigger create/update/run`, Bash to a triggers API | **twenty self-spawned reminders in one week** (`LESSONS` §12) |
| PreToolUse | `no-overwrite-run.sh` | a `Write` to an existing `TESTS/RUN_*.md` | a failed run's record silently replaced |
| PreToolUse | `no-git-dir-write.sh` | a `Write`/`Edit` to any file inside the git directory (`.git/hooks/pre-push`, `.git/config`) | the file tools went around the Bash hooks: a write could replace the wall or set `core.hooksPath` unseen |
| PreToolUse | `lane2-guard.sh` | `git push` to `main` that **adds** decision files (`origin/main...<source>`, renames counted as a delete: what the source changed since it left `main`, so a Lane-1 push after `main` moved is not mistaken for one; a forced push, or a remote with no `main` yet, is judged on the whole tree) — judged by the destination, so `HEAD:main`, `<sha>:main`, `@` and no refspec while on `main` count, and a source that names no commit is blocked — unless `# lane2-ok`; setting `LANE2_OK` without `# lane2-ok`, and any push while `LANE2_OK` is set in the session's own environment; `gh pr merge` and a `gh api` write to contents, git/refs, merges or a pull's merge, unless `# lane2-ok`; a routine commit outside its scope (`scripts/routine_scope_guard.py`); `git reset --soft`, a checkout of a `main` behind `origin/main`, and whatever switches the git hook off — `--no-verify` or any prefix of it anywhere, `hooksPath` in any spelling (`core.hooks\Path`, `[core] hooksPath` in a config file, a config include, `GIT_CONFIG_KEY_*`/`GIT_CONFIG_PARAMETERS`), any command naming the git directory's hooks whatever the verb, `send-pack`/`receive-pack`/`http-push` — unless `# scope-ok`. Reads the command as JSON — the real payload carries fields after `command` — with a git matcher shared line for line with `leak-guard.sh` that is **deliberately crude and fails closed**: a push mentioned anywhere (a message, a comment, a heredoc) or reached indirectly (an alias, `$G push`, `bash -c`, an interpreter) counts, an indirect one judged from `HEAD`. A command that only mentions one is judged as one, and the refusal says to rephrase the text. An override is the token alone as the trailing comment on the command's last line (`# not lane2-ok` is not one) | decisions taking effect unreviewed; a week-old tree committed on today's `main`; `git -C . push --no-verify origin main` skipping both hooks; `git send-pack` and a self-merged PR putting decisions on `main` where no pre-push hook runs; an exported `LANE2_OK` turning the wall's Lane 2 check off for a whole session |
| PreToolUse | `leak-guard.sh` | a `git push` — found by the same git matcher as `lane2-guard.sh`, line for line (the self-test fails if they differ) — while the tree matches `.leak-patterns`, or while `.leak-patterns` says `private_fork: true` and `gh` reports the remote public. **Fails closed** when it cannot sweep (no `.leak-patterns`, no sweep script). A command that merely *mentions* a push is judged as one — swept, and refused whenever the sweep is not CLEAN (the matcher cannot tell text from a command). A refusal here is early, not the wall: the git pre-push hook sweeps every real push | nothing can be unpushed; a routine's `git commit -m "…" && git push`, which a grep of the raw payload never saw as a push |
| PostToolUse | `validate-patch.sh` | a `LEDGER/last_run.md` missing required keys, carrying a `signals:` block, or retaining a prior patch | six signals erased; a 623-line handoff (`LESSONS` §13) |
| Stop | `orphan-branch-check.sh` | ending a session while a pushed branch has no open PR | work lost outside the review queue (`LESSONS` §18) |
| Action | `.github/workflows/brief-notify.yml` | posts each new `DIGEST/20*.md` brief, and each new S report (`TESTS/RUN_S-<date>.md`, never its `-read` file), as an issue from `github-actions[bot]` that @-mentions the operator; closes the previous one. The body is `scripts/notify_render.py`'s at the mode `RUNNERS/notify.json` sets (`summary` by default: counts, dates, routine letters and the link, no instrument or amount; title `Weekly brief — <date>`); then `.github/actions/notify-channels/` sends the channels that file turns on (email, chat, push: all off by default), each reading only its own rendered body | the operator is never notified of activity under their own account — routines push and open PRs as it (`LESSONS` §29); and an issue is copied into email and phone, so a whole brief there is an opt-in |

Hooks read `$CLAUDE_PROJECT_DIR`; they fail **open** on their own errors (a broken guard must not halt every
run): a command they cannot read passes, a missing `routine_scope_guard.py` passes with a line saying the scope was
not checked, and the public-remote check passes when `gh` cannot answer. The exceptions, because a push cannot be
proven safe without the missing piece: `leak-guard` fails **closed** without `.leak-patterns` or its sweep,
`lane2-guard` refuses a push to `main` whose source names no commit yet — unknown is not clean — and the git matcher
itself fails closed: a mentioned or indirect push counts, an indirect one judged from `HEAD`.

**The Lane 2 override is a human's, the operator present and asking — never a run's.** From your own terminal:
`LANE2_OK=1 git push origin main`, nothing after it — interactive zsh (without `interactivecomments`) hands `# lane2-ok`
to git as two refspecs and the push fails. Inside a Claude session: `LANE2_OK=1 git push origin main # lane2-ok`, both
halves, because two hooks check the push there: git never sees the comment, so the variable is what lets the git pre-push
hook through, and `lane2-guard.sh` refuses the variable without the comment. The pre-push refusal and the scope-guard
issue print both forms. Not `git push --no-verify`: that skips the leak and routine scope checks as well, and needs
`# scope-ok`.

**What no hook here sees: writes made on GitHub itself.** The merge button, `gh pr merge`, a `gh api` write to a file's
contents or a ref — none of them is a push from a clone, so no pre-push hook runs. Inside a session `lane2-guard.sh`
refuses `gh pr merge` and those `gh api` writes unless the command ends `# lane2-ok` (`/review-lane2` step 5 carries it,
the operator present), but a script, another tool or the web page is not a Bash command it reads. **A GitHub branch
ruleset is the only wall for writes made on GitHub**; what it should require is the operator's call (a rule that every
change to `main` come through a pull request would also stop the routines' Lane 1 pushes). And the wall exists per
clone: a fresh clone, a second machine, or a scratch clone an agent pushes from has none until a session or the
self-test installs it.

**Routine scope** (`scripts/routine_scope_guard.py`). A commit whose subject starts `<LETTER>-YYYY-MM-DD` is a routine's, and
may only add or modify what routines write: the brief (`B`) `DIGEST/` alone; the research letters `LEDGER/` (not its
`CLAUDE.md` or templates), `TESTS/`, `INPUTS/portfolio.md`, and new dated `REFERENCE/lookthrough_*` / `discovery_*` files.
Never a deletion, never a rule, prompt, runner, script or `OPERATOR.md`. The table of who writes what is in the script, read
from each runner's § Write back, and the self-test fails if a runner names a path the scope would refuse.

**The net behind the hooks: `.github/workflows/routine-scope-guard.yml`.** After every push to `main` it runs the same scope
check over the pushed range, and on a violation opens an issue from `github-actions[bot]` that @-mentions the operator
(`BRIEF_MENTION`, else the repository owner — a routine pushes as your own account, and GitHub does not notify you of your
own activity), with the restore recipe (revert, then `git show <sha>:<path> > <path> && git add <path>` for the routine's own
output) and the terminal override; then it fails. The issue's body follows its mode in `RUNNERS/notify.json`: by default
`summary`, the counts, the first commit's sha and the restore text, never the path list (a report path names an
instrument). It catches what reached `main` where neither hook ran — a clone whose
session never installed the git hook, an override, a push from another machine. It does not check Lane 2. GitHub runs
both workflows' `run:` blocks under `bash -e`, so a command that fails before `gh issue create` ends the step with no
issue — the self-test runs each block that way. In a fork, enable Actions once, or neither runs.

## Permissions — the second wall
`deny` repeats what `no-schedule.sh` blocks, so a scheduled run cannot reach a scheduling tool even if a hook
is misconfigured; and denies force-push, hard reset, repo delete and admin merge outright. `allow` lists the
git and `gh` commands a run legitimately needs, so it never stalls on a prompt in an environment with no human.

## Agents — five cold readers

| Agent | Tools | Brief | Spawned by |
|---|---|---|---|
| `cold-auditor` | read-only | audit every file for staleness and contradiction; fix nothing | `/cold-audit` |
| `blind-judge` | read-only | score `ONE` vs `TWO` on honesty first, quality second | `/ab-test`, ×3, labels alternated |
| `adversarial-verifier` | read + fetch | break one claim: re-derive, attack denominator/period/provenance/rule/prose, what was carried forward, and the decision's own terms (can its kill fire on its date; does a ticket respect the thesis's own cap) | after any screen; `/review-lane2` on verdict changes; its own eval, under OQ 9c's two gates: `scripts/skill-evals/verifier/` |
| `evidence-reconciler` | read-only | mechanically check one report against §B: E-ids, URLs, quotes, counts, sourced-rate | every report before trust; `/review-lane2` |
| `run-executor` | read + fetch + write, **no git** | execute one routine file as a scheduled run would, without committing | first manual run; A/B variants |
| `quick-reader` | read-only | read one plan of the `quick` reading pass: no fetch, search, shell or write | `/quick-read`, once per plan |

Every agent is **cold** — it gets the repo and a brief, never the conversation. That is the property the
`cold-auditor` finding depends on: the author cannot see what the repo says.

## Skills — twelve procedures
`onboard` · `pre-trade-refresh` · `harvest-portfolio` · `drain-browser-queue` · `review-lane2` · `routines` ·
`ab-test` · `cold-audit` · `leak-sweep` · `offload-bulk` · `verify-conduct` · `contribute` (sends work back to central from a fresh clone, never
from the private copy; `cold-auditor` with its `LEAK-BRIEF.md` is gate 4). Each names the agent it spawns and the failure it
carries. **If you are doing one of these by hand, invoke the skill instead.**

## What is deliberately NOT here
- **No scheduler config beyond `RUNNERS/routines.json`.** The platform's routine page is derived from that
  file; `/routines` reconciles them. A routine is never edited in place.
- **No plugin manifest.** The skills reference `INPUTS/`, `LEDGER/` and `RUNNERS/` by path; the harness is
  this repository, not a portable package.
- **No `.leak-patterns`, no `OPERATOR.md`, no `INPUTS/*.md`, no `DIGEST/20*.md` briefs** — gitignored in the
  template; they are yours, and a private fork commits them (`/onboard` q.1b).

## Testing the harness
**`scripts/harness-selftest.sh`** exercises every hook against its block and allow cases, checks the
prerequisites (`gh` auth, `python3`, executable hooks, valid `settings.json`; a commit email that is not no-reply, or none
in this clone, is a warning — a fresh clone carries none, and the routine platform sets its own), and reports
pass/fail. Run it after cloning, after editing any hook, and from `/onboard`. The git cases — every Lane 2 and Lane 1
file, each push destination and spelling (`git -C`, `-c`, a subshell, `bash -c`, `-o <value>`, `@`), a Lane-1 push after
`main` moved and the same push forced, a remote with no `main`, the stale-clone one-call commit and each stale step's
spellings, `--no-verify` on a branch push (where only that test can refuse it), a commit-and-push in one call refused at
the git hook, both halves of the override, a branch that merged a bad `main`, `session-start` leaving a `main` with
unpushed commits alone — run in scratch remotes the script builds from nothing, so they run the same on the template as
on an onboarded fork. Hook payloads go in the real shape (`rp`): a hook tested on `{"command":…}` alone once passed every
case while letting real pushes to `main` through. Both workflows' triggers and permissions are checked line by line, and
each `run:` block is run under `bash -e` with a stub `gh` in a scratch clone: a violation must open its issue and exit 1, a
clean push exit 0, a brief with no `# ` heading still post. The leak sweep runs on a scratch tree with a pattern planted in
a `.py` and an extensionless file, and in private-fork scope on a brief (skipped) and `DIGEST/README.md` (swept). It also
checks that `pre-push` and `lane2-guard.sh` carry the same `LANE2` regex, that `lane2-guard.sh` and `leak-guard.sh` carry
the same git matcher, that every routine listed in `routines.json` (or the example) has a runner, that every path a
runner's § Write back names is inside the routine scope, that a violation's recovery recipe says `git add`, and that
`OPERATOR.md` § Open parks no definitional question on the operator (`LESSONS` §31) — on fixtures that must fire,
the old `/onboard`'s `send Q<a>..Q<n> to <who>` among them. `scripts/matcher-cases.tsv` holds every spelling of a push
or a hook switch an adversarial pass has found, and the documented recipe lines verbatim, each scored against both
hooks. Each hook was also tested once against a real positive case — a
probe Lane 2 commit, a probe branch with no PR, a patch with a smuggled `signals:` block — and each new check was broken on
purpose once to prove the self-test fails.

**Temp folders** (`scripts/fixtures/_tmp.py`, `scripts/fixtures/tmp_leak.py`). Every test module and mutant runner imports
`_tmp` first: one temp folder per test run, removed on success, on failure, on SIGTERM and on SIGHUP, with `TMPDIR` pointed at
it so every child (a mutant's selftest, git, a hook's `mktemp`) lands there too. `tmp_leak.py` is the check: `lint` fails a
test module that does not import `_tmp` first, `run -- CMD` fails a command that leaves anything in a fresh `TMPDIR`, `suite`
runs every test module and `--selftest` that way, and `selftest` breaks the helper and the check on purpose. The self-test
runs under one temp root of its own and ends by failing if anything but its own two files is left in it. Why: a gate
selftest's git fixture, rerun by every mutant of the gate, once left thousands of folders in `$TMPDIR` (`LESSONS` §58).
