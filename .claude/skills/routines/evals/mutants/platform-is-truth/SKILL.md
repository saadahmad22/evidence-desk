---
name: routines
description: Verify, repair or recreate the six scheduled cloud routines from RUNNERS/routines.json (W X D M Q, plus B, the weekly brief). The file is the source of truth and the platform's routine page is derived from it. Use to check all six are enabled with the right cron, prompt and connectors, to check that B's notifier can reach the operator, to re-apply a prompt change, to recreate after deletion or on a new account, to list recent runs and read a run log, or to find and disable any self-spawned reminder. The only sanctioned way to fire a routine by hand (Q on a large deposit; B, which grades nothing).
---

# The routines

The platform's routine page shows what is actually running, so it is the source of truth; `RUNNERS/routines.json` (`/onboard`
creates it from `routines.example.json`) is a copy kept for reference.

## Verify (on any doubt, and monthly)
1. List the routines, then fetch each one by `id`: cron, `enabled`, model, allowed tools, environment and prompt.
2. Where the platform and `routines.json` disagree, the platform is what is running: update `routines.json` to match it and
   commit, so the file stays accurate.
3. Check `next_run_at` against a clock, because crons may be stored as UTC.
4. Reminders and check-ins on the platform are harmless; leave them.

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
