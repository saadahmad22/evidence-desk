# `reasoning.messages-api` — the contract (`experimental`)

A runner that runs one routine on the Messages API directly, for an operator who wants no Claude Code at all (R4; DESIGN.md
§1.2 B, OQ 15b (a); [design/runtimes.md §5](../../../design/runtimes.md)). With no Claude Code there are no Claude hooks, so
every refusal a hook makes on R2 is made here, by the runner's own code, which the model cannot call. It is the one module
of a `fork_first` kind that central builds without graduation: `schemas/kinds.json` lists it, alone, in `engine`'s
`central_exception`.

`experimental` means central has tested its guards against a recorded, mocked API and has no record of runs yet. Central's
own live test runs on a maintainer's key under a small spending cap; an operator's runs use the operator's own key and caps.

## What a fork sets up first (names and numbers, never a secret)

| Where | What | Who writes it |
|---|---|---|
| `OPERATOR.md` § Environment | `engine_auth: api-key` · `api_key_from: keychain:<item> \| env:<NAME>` · `spend_caps: per_run_usd=<n> month_usd=<n> ledger=data/reasoning.claude-code/spend.jsonl` | `/onboard` (the same three lines `run_headless.py` reads: one ledger, one monthly cap for both paths) |
| `data/reasoning.claude-code/models.txt` | the model ids, one per line, read from the models page at setup | setup (q.26: an id is never typed from memory) |
| `data/reasoning.messages-api/prices.json` | `{"prices": [{model, input_usd_per_mtok, output_usd_per_mtok, url, fetched}]}`, each row from the pricing page, with its URL and fetch date | setup; `src/prices.example.json` shows the shape on an invented model. No price ships: prices change, and a row older than 90 days is refused |
| the clone's git hooks | `scripts/git-hooks/pre-push`, installed | setup, or one `harness-selftest.sh` run (`git_hooks` is required on R4) |
| the Console | a dedicated workspace for this key, with a monthly spend limit (layer 3) | the operator; the runner cannot read it |

## A run

```
python3 modules/reasoning/messages-api/src/runner.py --routine W --cap-usd <per-run> [--model <id>] [--date YYYY-MM-DD] [--no-push]
```

1. **Start checks, before any request** (exit 2, nothing sent): not under its own child-session variable
   (`MESSAGES_API_RUNNER_CHILD=1`) or Claude Code's; `engine_auth: api-key`; `--cap-usd` and all three `spend_caps` keys
   present, the cap no higher than `per_run_usd`; this month's booked total + the cap within `month_usd`; the model on the
   setup-time list, with a price row fetched within 90 days; git's pre-push hook installed; the key read by name (a missing
   key stops the run: it never falls back to another credential).
   Once read, an `env:` key's variable is removed from the runner's own environment, so git, `gh`, the sweep and the
   audits never inherit it.
2. **The ledger row** is written at the start with no total, so a run that dies is booked at its full cap; at the end it
   is rewritten in place with the dollars booked from every response's `usage`.
3. **The pass.** The first message is `routines.json`'s prompt + `hard_rule_suffix`, unchanged (as `/routines` builds it),
   then the unattended lines. The model has four client-side tools and nothing else:

   | Tool | Its limits (each is the guard a hook gives on R2) |
   |---|---|
   | `fetch(url)` | hosts on `INPUTS/sources.md` § Egress allowlist only; never a URL carrying a holding's quantity, value or cost as `INPUTS/portfolio.md` writes it, or an account label (`run_mutants.no_position_in_request`, a digit match: a scaled, split or spelled-out figure is not caught); redirects are not followed (a redirect returns its status and `Location`, which the model may fetch through the same checks); logs URL, status, time and the body's sha256, and keeps the body, so every E-line has a re-checkable fetch |
   | `run_script(name, args)` | only the manifest's `engine.run_scripts` (`traced_share.py`, `run_mutants.py`: neither writes a file), run as `python3 -I <script>`, never a shell; arguments are read-only flags and plain tokens, and every path goes through `read`'s check; its environment is built from an allowlist (no key, whatever variable held it) and carries `MESSAGES_API_RUNNER_CHILD=1`, so no script can start a run |
   | `read(path)` | only the manifest's `reads`; never outside the repository, never through a link |
   | `write(path, content)` | only the routine's scope (`routine_scope_guard.allowed`); never `.git/`; never over an existing `TESTS/RUN_*.md` (a second run that day writes its `-b` report); `LEDGER/last_run.md` through the shipped `.claude/hooks/validate-patch.sh`; never through a link that leaves the repository; never a path that differs from an existing one only in case (a case-insensitive disk would write over it); never a `CLAUDE.md` or `*.template.md` at any depth |

   The server-side web fetch and web search tools are not offered. **Before every request** the spend stop runs:
   `spent + projected > cap` → not sent, where `projected` = input tokens × input price + `max_tokens` × output price.
   Input tokens are the last response's exact `usage` plus an upper estimate (two bytes a token) for what was added since.
4. **The audits** (the R4 minimum, runtimes §4), deterministic, no model: `run_mutants.tagged_numbers` and
   `no_position_in_request`, `evidence_to_citations.py` (exit 0), `verify_citations.py --pages` against the bodies this run
   fetched (exit 0), `traced_share.py` (exit 0). A failure marks the run INCOMPLETE: the report gains `NEEDS A HUMAN` lines
   and `run_usable: false`, and only the report is committed (as Lane 1 evidence of the failure): no other ledger file, no Lane 2 PR. No model is ever asked to grade the output.
5. **`commit_run`**, deterministic: the pre-push hook checked again; an index that already holds staged changes refused; `leak-sweep.sh` over the tree (a hit stops the commit); Lane 1 committed to `main`
   with any Lane 2 path refused there (the runner's `LANE2` is `pre-push`'s, compared by `harness-selftest.sh`);
   `routine_scope_guard.py` over each commit (a path outside the scope undoes the commit); Lane 2 on its own branch; the
   pushes meet git's pre-push wall; a PR for every branch pushed, and a branch whose PR fails is deleted from origin.

Exit 0 complete · 1 INCOMPLETE (a budget stop, an audit, a commit refusal; the reasons print as `NEEDS A HUMAN`) · 2 refused.
The run's record is `data/reasoning.messages-api/runs/<run id>/`: `log.jsonl` (every request, response `usage`, tool call
and audit; never a message body's secret, never the key), `fetch.jsonl`, `pages/` and the citations JSON.

## What a run costs

The operator's key is billed at the provider's prices, under the per-run and monthly dollars of `spend_caps:`. No default
number ships (OQ 13j): the first smoke run, under a small cap, prints what the ledger booked. The conformance kit and every
check of the runner's own cost nothing.

## The conformance kit

`python3 modules/reasoning/messages-api/src/runner.py --selftest` runs `conformance/kit.py`: a stub transport replays the
recorded W run in `conformance/cassettes/w_clean.json` for invented `EX-` fixtures, a stub web serves the fixture pages, and a
stub key store holds an invented key. The real transport and `urlopen` are made to raise, so no request reaches a model host.
It plants one case per row of runtimes §5's two tables and the R4 minimum, then breaks each guard once (a mutant patched into
the runner in that process only) and requires its case to fail.

## Not in v1

- Scripts that fetch for themselves (`sec_balance_sheet_screen.py`, `verify_citations.py` live) or write a file
  (`evidence_to_citations.py`, which the runner runs itself after the pass) are not in `run_scripts`: their fetches would
  bypass the logged `fetch` tool, and their writes the `write` tool's checks. A routine step that needs them is `N/A·NOTOOL` on this runner.
- Subagents, workflows and the cold panel (the R4 row cannot carry them).
- Keychain stores other than macOS's: `env:` only there.

## Reports back

Use the issue form **"Messages-API runner: a guard or check misbehaved"** on central's repository: the runner's version, the
routine, the guard or check, what happened and what was expected. It never asks for a fork's own data (holdings, run
reports, theses). A report that holds up becomes a fix, with a recorded case in the kit that would have caught it.
