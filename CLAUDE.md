# Agent instructions — read this first, it is short on purpose

An evidence-disciplined portfolio research system. Five research prompts run on a schedule against a written
contract, and a weekly brief (`DIGEST/`, routine B) tells the operator what needs them; each run leaves a dated
report and a state patch the next run reads. **The point is not the
analysis — it is that every number is traceable to a fetch, and the system says so when it isn't.**

## The four invariants. Everything else is detail.

1. **Every number comes from a fetch made in THIS run**, carrying an evidence id and a verbatim quote —
   or it is a typed `N/A·<REASON>`. Never from memory. Never from a prior run unless tagged as carried.
2. **Chunk every table: four instruments per pass, never the whole book at once.** Not a style preference. See `LESSONS.md`.
3. **A table of honest N/As is a successful run. An invented number is a failed run.**
4. **Evidence goes to `main`. Decisions go to a pull request.** See `LEDGER/CLAUDE.md`.

## Where to go

| You are doing | Read |
|---|---|
| **changing what data comes in** — broker, vendor, screen, universe | **`INPUTS/CLAUDE.md`** ← start here, it's what most people change |
| editing a prompt | `PROMPTS/CLAUDE.md` |
| wiring or debugging a scheduled routine | `RUNNERS/CLAUDE.md` |
| writing run output, or wondering what goes in a PR | `LEDGER/CLAUDE.md` |
| changing a rule and wanting to know if it helped | `TESTS/CLAUDE.md` |
| first-time setup | `SETUP.md` |
| about to argue with one of the four invariants | `LESSONS.md` — each one is there because it failed |
| wondering what a run actually looks like | `TESTS/EXAMPLE_RUN_W.md` — a full synthesized run, N/As and all |
| looking for worked research the prompts produced | `REFERENCE/CLAUDE.md` |

Directory-level `CLAUDE.md` files load only when you work in that directory. **Keep it that way** — don't
promote their content into this file. This file must stay under ~90 lines.

## Skills — the repeatable procedures, codified (`/name`)
**`/onboard`** first, on any fresh fork — it interviews the operator and fills every input seam, then prints a
coverage checklist. Then: `pre-trade-refresh` · `harvest-portfolio` · `drain-browser-queue` · `review-lane2`
· `routines` · `ab-test` · `cold-audit` · `leak-sweep` · `offload-bulk` · `verify-conduct` · `contribute`. **If you find yourself doing one of
these by hand, stop and invoke the skill** — each carries the failure that made it necessary.
**Every skill has an `evals/` folder. After any edit to a skill, or to an agent or script it installs, rerun its eval
and compare with the baseline; a regression does not ship** (`scripts/skill-evals/README.md`).

## Agents — cold readers (`.claude/agents/`)
`cold-auditor` · `blind-judge` · `adversarial-verifier` · `evidence-reconciler` · `run-executor`. Each gets the
repo and a fixed brief, never this conversation. Skills spawn them by name. **`.claude/README.md` is the map
of the whole harness** — every hook, permission, agent and skill, and the failure each exists for.

## Hooks — enforced, not requested (`.claude/settings.json`)
A run cannot schedule anything · overwrite a run report · push Lane 2 files to `main` (the override is a human's, both
halves: `LANE2_OK=1 git push origin main # lane2-ok` — the comment for `lane2-guard.sh`, the variable for git's
pre-push hook) · build a stale-tree commit, or push a routine commit outside its routine's scope · **push at all while
the tree matches the operator's `.leak-patterns`, or without that file** · leave a malformed `last_run.md` · end a
session with a pushed branch that has no PR. Permissions deny scheduling again; all of it runs in routines too. **Git's
pre-push hook is the wall** (Lane 2, leaks, routine scope), and every clone needs one session or the self-test before
its pushes are walled. The Claude hooks judge text: a command that only quotes a push (or the skip-hook flag,
`core.hooksPath`) is judged as one, so write commit messages and PR bodies without the literal command. A blocked call
is the system working; read the message.

## House rules
- **Do not soften a rule you find inconvenient.** If a rule seems wrong, say so and cite what you tried.
  Several rules here look like superstition and are each a recorded failure; `LESSONS.md` names them.
- **If two instructions conflict, follow the more specific one, say so explicitly in your output, and do not
  edit the instruction files to resolve it.** A human owns `PROMPTS/`, `RUNNERS/`, `INPUTS/` and every
  `CLAUDE.md`. A run that quietly "fixes" its own instructions has destroyed the audit trail.
- **This system produces analysis, not advice.** Do not phrase output as a recommendation to buy or sell,
  and do not execute trades. State reasons so a human can disagree with the reason rather than the number.
- **Print the precision a decision needs, and no more** (`LESSONS.md` 53). A number near a decision edge — one that
  could flip a verdict, a screen test, a kill or a buy line — is researched further and stated exactly; every other
  number is rounded plainly. **The direction decides:** a threshold is rounded the safe way (a buy ceiling down, a floor
  to pass up, headroom down, a sell or kill line toward firing sooner). Rounded the unsafe way it fails on that line,
  whatever today's value, because the case stays live for weeks. A safe-way rounding, or extra digits, is never a
  defect: log it at most, and never run a fix round for a rounding that changes no verdict.
- **Only what has been done counts** (`LESSONS.md` 54). A test — a screen line, a kill, a trigger, a buy line — reads
  only what a company has actually done, at the scale it has done it: debt drawn, revenue reported, deals closed.
  Committed-but-undrawn financing, announced plans, pending deals, pro forma figures for unclosed deals and marketing
  claims may be shown as a labelled sensitivity, never as the line.
- **A run never schedules anything.** No routine, reminder, trigger or check-in — including to watch its own
  PR. `pending_prs` and the next scheduled run are the only surfacing mechanism. See `LESSONS.md` §12.
- **Cost rules** (`LESSONS.md` 38–45; each is a run that was paid for and thrown away):
  - Many rows of a cheap question go to `offload-bulk`, not to one agent each.
  - Launch about six subagent or eval runs at a time. A run killed by a usage limit is void.
  - Never A/B a change through an orchestrator that relays a launching request describing it.
  - Gate a small change on three or more drafts per side, judged blind.
  - Build eval sandboxes from a commit.
  - When a question has two readings, state yours before fanning out, and resume a changed run from its cache.
- Absolute dates, always. `TODAY` is resolved once at the top of a run and never recomputed.
