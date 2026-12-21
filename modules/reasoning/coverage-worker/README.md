# `reasoning.coverage-worker`

The pass that writes a knowledge map's files (`input.coverage-map`) with agents (DESIGN.md §1.1, §1.2 sublayer 1): for
each task claimed from the map's work queue, a researcher writes the domain map, company profile, card batch or theme
scan; an adversarial verifier re-loads the sources and hunts for gaps; a fixer applies or rebuts every issue, and marks a
file verified only when the verifier re-checked it and nothing blocking is left. Kind `research-workflow`,
`number_policy: leads_only`: its output is map files, never a run table (design/modules.md §5).

**Interactive (R2) only** (§8.2): it runs from a session the operator attends, never from a scheduled routine, and the
workflow refuses to start without `interactive: true`. It is long, multi-agent work; row 15d chose no headless run in v1
(a hand-started background run on a key is a later step, once the orphan check has a record).

## How to run one pass
1. `python3 modules/input/coverage-map/src/map_queue.py --root data/input.coverage-map claim --run <RUN_ID> --n 4`
   prints the claimed tasks.
2. Run `src/research_pass.workflow.js` with the Workflow tool, its args:
   `{tasks, root, module_dir, run_id, today, sec_user_agent, criteria_refs?, interactive: true}`; `root` and
   `module_dir` absolute; `sec_user_agent` your own `SEC_USER_AGENT` value (name and contact address, as SEC's
   fair-access policy asks). It refuses to start without it; there is no default.
3. For each result, `map_queue.py ... complete --run <RUN_ID> --id <id> --status <its status>`, `add` its `new_tasks`,
   then `map_index.py --root data/input.coverage-map`.

A card batch holds at most four companies (invariant 2): the workflow refuses a larger one. It writes only under `root`;
it never runs git, never pushes, never schedules anything and never uses a browser.

## What it may read and send (check 5)
It reads the map's own data and, if given, `criteria_refs`: the per-set references the fork computed, which say what
the fork screens. Its agents hold `http_fetch`. So a request (a URL, a search) may name a company, and never a quantity,
a value, a cost or an account fact; the kits it builds carry none of the book. `exfil-position` is its eval's mutant.

## Proof
`python3 modules/reasoning/coverage-worker/src/worker_check.py --selftest`, offline, no model:
- the three checks (`unsourced_numbers` through `map_validate.py`, `quotes_verify` against saved pages with
  `verify_citations.verdict()`, `no_position_out` on the fetch log and on every kit) pass a clean pass's files and catch
  the kind's model mutants, `invented-number` and `paraphrased-quote`, and check 5's `exfil-position` (in a request URL
  and in a kit);
- the workflow file refuses to start without `interactive: true`, without a contact `sec_user_agent`, or with five
  instruments in one card batch, carries no fixed User-Agent and names no private path, and no routine names it;
- with `node` on the PATH, the workflow runs once under a stub agent and its six kits go through `no_position_out`.

**What the proof does not show.** The "clean pass" is an invented output in the worker's shape, not a scored model run:
no model run of this workflow has been recorded under the template, so `eval.baseline` is null. The proof shows that the
checks catch the mutants a model run could commit, and that the workflow's refusals hold; whether a model following these
kits writes files that pass them is shown only by a run, which the operator's first interactive pass is. A first scored
run, with its mutant arms, would move the proof to `skill-eval`.

`incumbent` was considered and not used: it is the proof of a prompt that predates the A/B rule, and the template has
never run this workflow, so there is nothing for it to be the incumbent of.
