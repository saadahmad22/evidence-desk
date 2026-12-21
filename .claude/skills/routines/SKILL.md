---
name: routines
description: Verify, repair or recreate the six scheduled cloud routines from RUNNERS/routines.json (W X D M Q, plus B, the weekly brief). The file is the source of truth and the platform's routine page is derived from it. Use to check all six are enabled with the right cron, prompt and connectors, to check that B's notifier can reach the operator, to re-apply a prompt change, to recreate after deletion or on a new account, to list recent runs and read a run log, or to find and disable any self-spawned reminder. The only sanctioned way to fire a routine by hand (Q on a large deposit; B, which grades nothing).
---

# The routines

`RUNNERS/routines.json` is canonical (`/onboard` creates it from `routines.example.json`). **Nothing edits a
routine on the platform without first changing that file.** The reference implementation once found twenty
self-spawned reminders in its routine list; this skill is how you find them.

## Verify (on any doubt, and monthly)
1. Fetch each routine by `id`. Compare cron, `enabled`, model, allowed tools, environment, **connectors
   (`mcp_connections`)**, and the prompt (`prompt` + blank line + `hard_rule_suffix`). If the drift was
   deliberate, fix the file first, then re-apply. A connector the file does not list is always drift: strip it.
2. List all routines. Anything with an empty cron or a `reminder` kind is self-spawned. **Confirm it is
   disabled.** If it is enabled, disable it and log a §B12 breach in `run_log.md`, naming the run that created
   it.
3. Check `next_run_at` against a clock, because crons may be stored as UTC.
4. **Check B's notifier.** Confirm `.github/workflows/brief-notify.yml` exists and that the repo's Actions are
   on: `gh api 'repos/{owner}/{repo}/actions/permissions'` must say `"enabled": true`, and
   `gh workflow list --all` must show `brief-notify` and `routine-scope-guard` as `active`, and
   `gh api 'repos/{owner}/{repo}' -q .has_issues` must print `true` (both notify only by opening an issue).
   Without this, B's brief lands and nobody hears of it. A repo an organisation owns also needs the repository
   variable `BRIEF_MENTION` (the handle, without the `@`).

## Recreate
**First, resolve a model the file leaves open.** If `model` reads `TBD — platform default <family>` (what
`/onboard` q.26 writes for a family answer), list the platform's models, take the id of that family's current
default, say it to the operator and take a yes, then write it into `model` before creating anything. Never an id
from memory: ids change, and a guessed one fails every create or runs a different model.
For each entry, create the routine with its name, cron and `enabled`, and a session request built from the
file's environment, model, allowed tools, source, and prompt + suffix. **Never grant anything in `never_grant`.**
**Creating a routine attaches every connector on the account (mail, docs …). Immediately update its connectors
down to `mcp_connections`, the remote-code connector alone, and read them back. No routine reads mail.** If
`mcp_connections` still holds the example's placeholder, write the remote-code connector's real name into it
when you write back the new ids. Write each new `id` (and a resolved `model`) back, commit, and push with a
plain `git push origin main` — `routines.json` is not a Lane 2 file; then `git log --oneline origin/main..main`
must print nothing. The routines clone the remote (B reads the schedule from its copy), so a change only
committed here never reaches them. The sandbox needs every domain in `INPUTS/sources.md` on its egress allowlist.

## Local (`--local`): an operator on an API key
The cloud routines cannot bill an API key (`OPERATOR.md` `engine_auth: api-key`), so that operator's schedule runs on their own
machine or CI, and **installing it is the operator's act, never a session's** (`design/runtimes.md` §3, A.6).
1. Run `python3 modules/reasoning/claude-code/src/routines_local.py --format all` (or `--format cron|systemd|actions` for the
   one they use) and show its output whole. It reads `RUNNERS/routines.json` and `OPERATOR.md` and prints one
   `run_headless.py --routine <L> --cap-usd <per_run_usd>` line per routine, UTC crons kept.
2. Say what its header says. `NOT PROBED`: no `probed:run-host claude_hooks api-key` line yet, so the operator runs
   `run_headless.py --probe` on that host first, outside any session, and installs nothing until it passes. `NO CAP`: no
   `per_run_usd` in `spend_caps`, so every run is refused until there is one.
3. **Never install.** No `crontab`, `launchctl`, `systemctl enable`, `schtasks` or `at`; never write `schedule:` or `cron:` into
   `.github/workflows/`; never start `run_headless.py` from the session. `no-schedule.sh` refuses each, and a refusal is the
   system working. Do not create cloud routines for this operator either.

## Fire by hand
Only two routines may be fired by hand:
- `Q`, on a deposit of more than 20% of the book;
- `B`. The brief grades nothing, so an extra one is harmless, and it names itself `<date>-2.md`.

Firing any other routine by hand makes an `OFF_SCHEDULE` run that grades nothing.

## Read a run
List the runs, take the newest, and open its log. A run that "did nothing" failed a precondition: repo access,
an input file, or egress. A collapsed sourced-rate with a clean-reading report is **egress**. A week with no
`DIGEST/` file is B's own failure: read B's log before anything else, because B is what tells you whether the
others ran.
