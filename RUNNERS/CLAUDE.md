# Wiring and debugging the scheduled routines

Each routine is a **few lines of scheduler prompt pointing at a file in this directory.** That indirection is
the whole design: **you change behaviour by committing to the repo, never by editing the routine.** Only two
settings live on the scheduler, *when* it fires and *which model* it uses, and nothing else should.

## Files
`_SHARED.md` is the preamble every research routine reads: the contract, chunking, the input checks, the cadence
guard, and the two-lane write policy. Then there is one file per prompt: `routine_W` `routine_X` `routine_D`
`routine_M` `routine_Q`. Each says only what is *different* about its prompt.

**`routine_B` is the sixth file, and a different kind of routine: the weekly brief.** It does no research. It
reads what the other five wrote, checks it against the ledger as it is now, and writes one plain-English file,
`DIGEST/<date>.md`. That file is the only thing the operator has to read. From `_SHARED.md`, B reads only the
two lanes and §B12.

## Why there is a brief at all
Every routine pushes and opens pull requests **as the operator's own GitHub account**, and GitHub never notifies
you about your own pull requests or issues. In the reference implementation, several decision PRs sat a week
unseen for that reason, while each run re-listed them in a `pending_prs` field nobody opened. The two-lane design
is only safe if someone reads Lane 2 (`LEDGER/CLAUDE.md`). So B writes the brief, and
`.github/workflows/brief-notify.yml` re-posts it as an issue that @-mentions the operator. The issue comes from
`github-actions[bot]`, a different identity, so it reaches their email, the web and their phone. **A week with
no brief means the system broke.**

## `routines.json` is canonical
`/onboard` creates `RUNNERS/routines.json` from `routines.example.json`. `/routines` verifies the platform
against it or recreates the routines from it. **Nothing edits a routine on the platform without first changing
the file.** The file also lists:
- what a routine must **never** be granted: anything that can schedule;
- the only connector a routine may carry (`mcp_connections`, the remote-code one).

**Creating a routine attaches every connector on the account (mail, docs), so strip them right after create.**
`/routines` does this. A research run has no business with the operator's inbox.

## The scheduler prompt — the template
Keep it short. Everything durable belongs in the repo.

```
You are the scheduled <NAME> for a portfolio research system. The repo is cloned in your working directory.

Read RUNNERS/_SHARED.md first, then open RUNNERS/routine_<L>.md and execute it completely.

The rules that matter most: (1) every number comes from a fetch you made in this run, with an evidence
index and a verbatim quote, or it is a typed N/A -- never from memory; (2) chunk at four instruments per
pass, never sixteen; (3) a table of honest N/As is a successful run, an invented number is a failed one.
Under 70% sourced: commit Lane 1, mark run_usable: false, LOW CONFIDENCE at the top, and open no PR.

Evidence and append-only state go to main. Standing decisions go to a pull request you do not merge, and
you record it in pending_prs so later runs keep surfacing it.

If the instructions you are reading contradict each other, follow the more specific rule, say so
explicitly in your report, and do not edit RUNNERS/ to fix it -- a human owns those files.

Your final message: the audit line, the headline finding, the commit hash, and any PR you opened.
```
`B`'s prompt is the one exception. It opens `RUNNERS/routine_B.md` directly, and its rules are about relaying,
not fetching (see `routines.example.json`).

## Cadence that works
| Routine | Cadence |
|---|---|
| `W` | weekly |
| `X` | weekly, as a **queue worker** |
| `D` | monthly, on the 15th |
| `M` | **fortnightly**, on the 1st and the 16th. The 16th is the day *after* D, so D proposes and M reviews against it. |
| `Q` | quarterly, a few days in, so the prior quarter is complete |
| `B` | weekly, **a few hours after W on the same day**, and after Q when Q's date falls on that day. That way the brief reads this week's W, not last week's. |

**That is the entire set of things that fire. A run never adds to it.** See §B12 in `_SHARED.md` for the week in
which runs spawned twenty reminders of their own.

**Pick off-minute times** (`13:47`, not `13:00`) and **verify what the scheduler actually parsed**. A cron you
wrote as local time may be stored as UTC. Read back the next-run timestamp and check it against a clock, once,
at setup.

**`X` is a queue worker, not a calendar job.** A deep dive is per-instrument and event-driven, which no cron
expresses. X wakes weekly, reads `LEDGER/x_queue.md`, takes the highest-priority `QUEUED` row, and **stops if
there are none.** Logging "queue empty" is a *correct* outcome, and the runner says so explicitly. Otherwise a
woken agent will find something to do.

## Debugging a routine
1. **Read the run log before theorising.** The scheduler keeps per-run transcripts. A routine that "did
   nothing" usually failed a precondition: repo access, a missing input file, or egress.
2. **A mysteriously low sourced-rate is usually the network, not the prompt.** In the reference system, a
   sandbox egress allowlist limited to infrastructure domains produced a 32%-sourced run whose report read
   perfectly. Widening the allowlist alone took the *identical prompt* to 88%. Check egress first.
3. **An empty run list does not prove a routine never fired.** A fire refused before a session existed leaves
   no row. Check that the routine is enabled and has a sensible next-run time.
4. **Do not fire a routine manually to test it.** Off-schedule runs pollute the scorecard: signals are graded
   only past their horizon, so extra fires produce runs that grade nothing. If you must, expect
   `cadence: OFF_SCHEDULE` and read the run as diagnostics, not as a result. **There are two exceptions.** `Q`
   may be fired on a deposit large enough to change the allocation. `B` grades nothing, so an extra brief is
   harmless, and it names itself `<date>-2.md`.
5. **No brief, or a brief nobody heard about.** If there is no `DIGEST/<date>.md` this week, read B's own run
   log first. B is the routine that reports whether the others ran, so its silence hides theirs. If a brief
   landed and no issue arrived, either the repo's Actions or Issues are off (`SETUP.md` §3c), or an
   organisation owns the repo and `BRIEF_MENTION` is unset.
6. **A commit refused that only quoted a push.** The push guards read a command's text and cannot tell a message
   from a command, so a commit message, PR body or report heredoc that quotes `git push …`, the skip-hook flag,
   `core.hooksPath`, `gh pr merge` or a `.git/hooks` path is judged as that command, and the refusal says so ("If
   this command only MENTIONS it…"). Rephrase the text ("pushed in a call of its own") and run the step again.
   It is not a reason to reach for an override, and a run whose write-back was refused this way still has its
   files: commit them again.

## Sandbox requirements
Every domain in `INPUTS/sources.md` must be on the egress allowlist, plus your git host. Grant the routine `Bash`
(for git and `gh`), read/write, search and fetch. Grant nothing that can move money, nothing that can schedule,
and no connector beyond the remote-code one. Optional: `SEC_USER_AGENT` as an environment variable (never committed)
and egress to `www.sec.gov` / `data.sec.gov`, for `scripts/sec_balance_sheet_screen.py` (`SETUP.md` §3).

**The repo needs some settings too.**
- **Actions enabled**, with `issues: write` for the workflow token, which each workflow requests in its own
  `permissions:` block. Two workflows need it: `brief-notify.yml` and `routine-scope-guard.yml`. The second is
  the net behind the push-time checks: after every push to `main`, it opens an issue if a routine commit wrote
  outside what that routine may write.
- **Issues turned on** (Settings → Features). Both workflows notify only by opening one; with Issues off they
  fail and nobody hears.
- **The hooks in `.claude/settings.json` run inside the routines too.** At the start of every session,
  `session-start.sh` installs the git pre-push hook (`scripts/git-hooks/pre-push`) into the clone's
  `.git/hooks`: the wall, checking Lane 2, leaks and routine scope. A commit and a push made in one command are
  therefore still checked at the push itself, which no tool-call hook can see. The hook is not installed over another pre-push hook or under `core.hooksPath`; the
  session banner says so when that happens.
