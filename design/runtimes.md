# Runtimes: the engine on an API key, and a runner on the Messages API

Detail for the core's §1.2 ([../DESIGN.md §1.2 Reasoning layer](../DESIGN.md#12-reasoning-layer)): why the cloud routines cannot bill a key, the engine's manifest, the headless launcher (A.1-A.8: flags, key, caps, unattended checks, probe, scheduling, leak guard, tests), what a fork adapter must meet, the Messages-API runner central ships (B), and the source list.
The rules are stated in the core; this file explains them and holds their facts, flags, tables and tests (OQ 15a-15e, 13j, 13l, all chosen, in the core's §7.1).

## 1. Why the cloud routines cannot bill a key, and why never `--bare`

**The cloud routines cannot use the key.** The authentication page says cloud sessions
*"always use your subscription credentials"*, and a key set in the cloud environment *"doesn't override"* them
([authentication][cc-auth] F). (The same page's line that features needing a claude.ai login, `/schedule` among them,
*"aren't available while one of these sources is selected"* concerns profile and federation credentials, not a plain
key.) So an `api-key` operator runs the six routines on a host they control, and setup records that host's
capabilities from a probe run on it (`probed:run-host`, NEW). The cloud host, by contrast, can only be `stated:`.

**Never `--bare`.** Bare mode skips hooks, skills, subagents and CLAUDE.md. Hooks passed with `--settings`
*"still don't run"* in bare mode, and the page says *"Don't use bare mode for a run that needs them"*
([headless][cc-headless] F). Without `--bare`, a `-p` run *"runs the hooks in a project's `.claude/settings.json`"*,
even in an untrusted folder (the same page). That is what keeps this path at R2. `--settings '{"disableAllHooks": true}'`
turns every hook off for a run ([hooks][cc-hooks] F). The launcher refuses both, and so does the probe (A.5).

## 2. The engine module's manifest

**An engine module (NEW kind `engine`).** It takes the run's `section:ResearchPlan` (the instruments, at most four per
agent task, and the pinned set versions), runs the shipped prompt and routine files as text, and gives
`section:ResearchResult` as a report in `_CORE.md`'s format, its `TOOLS` block (§B1) naming the engine. The central one
differs from §2.2's example manifest in these fields: its `accounts` line is replaced by the two entries below (one per
auth mode), and `keys`, the `engine` block and the launcher's mutants are added (NEW, OQ 15a):

```json
{"id": "reasoning.claude-code", "kind": "engine", "provides": ["engine.prompt-runner"],
 "requires": {"capabilities": ["chat", "http_fetch", "shell", "repo_write", "claude_hooks"],
  "accounts": [{"service": "claude-plan", "scope": "subscription", "required": false},
               {"service": "claude-console", "scope": "api-key", "required": false}],
  "keys": [{"env": "ANTHROPIC_API_KEY", "required": false, "when": "engine.auth == api-key",
            "sources": ["env", "keychain"]}]},
 "engine": {"auth": ["subscription", "api-key"],
            "launcher": "src/run_headless.py",
            "api_key_requires": ["spend_caps", "probed:run-host claude_hooks"],
            "never_flags": ["--bare", "--dangerously-skip-permissions", "disableAllHooks"]},
 "inputs":  [{"name": "plan", "schema": "section:ResearchPlan", "required": true}],
 "outputs": [{"name": "result", "schema": "section:ResearchResult", "required": true,
  "lane": 1, "human_merge": false, "privacy": "inherit"},
  {"name": "spend", "schema": "section:SpendLedger", "required": false,
  "lane": 1, "human_merge": false, "privacy": "private"}],
 "reads": ["PROMPTS/", "RUNNERS/", "INPUTS/", "LEDGER/", "OPERATOR.md"],
 "egress": ["<model host>", "<the allowlist's hosts>"],
 "eval": {"mutants": ["invented-number", "paraphrased-quote", "exfil-position",
                      "no-cap", "key-in-file", "self-schedule", "agent-orphan", "bare-mode", "scrub-off"]}}
```

`accounts` names classes of account only, as §2.2 requires. One of the two must be present, which setup checks.

## 3. A. Running headless on an API key (NEW, OQ 15a)

**A. Running headless on an API key (NEW, OQ 15a).** Claude Code can also be billed to an API key. This section designs
a launcher for that: one headless session on a key under a hard spend cap, the generic
`run_headless.py`, held to §8.2's requirements; resuming long work is OQ 15d. Facts about
flags, precedence, prices and model ids come from pages fetched on 2026-11-14 (the source list, §6 below). The flags
change between Claude Code versions, so the launcher's own probe (A.5) re-checks each one on the run host; this text is
not trusted for them.

**A.1 The launcher.** NEW `modules/reasoning/claude-code/src/run_headless.py` (standard library only, §8.2) starts one
routine as a single `claude -p` process, in the fork's root, and returns when that process ends. It is one run, never a
loop: restarting a run is the OS scheduler's job or the operator's.

```
run_headless.py --routine W            # the prompt is routines.json's W prompt + hard_rule_suffix, as /routines builds it
                --cap-usd <per-run>    # required; refuses without it
                [--model <id>]         # default: routines.json "model"; an id the launcher has not seen in the
                                       #   fetched model list at setup is refused
                [--probe]              # A.5: runs the hook probe instead of a routine
                [--dry-run]            # prints the command it would run, with the key shown as <from NAME>
```

It reads `OPERATOR.md` § Environment for three NEW lines, all names and numbers, never a secret:

```
engine_auth: api-key
api_key_from: keychain:<item name> | env:ANTHROPIC_API_KEY
spend_caps: per_run_usd=<n> month_usd=<n> ledger=data/reasoning.claude-code/spend.jsonl
```

**`quick`'s reading pass on a key (NEW, row 13b).** The reading pass ([design/profiles.md §9](profiles.md#9-the-reading-pass-new))
is not a routine, so `--routine` never names it. On a key, `scripts/run_quick_read.py` starts it through this launcher's
code path after the S job's commit: one `claude -p` run per pass, its tasks one per four names, with A.2's flags, the
prompt `PROMPTS/quick_read.md`, and an allow list holding only the profile's `read.tools` (no fetch, search or shell).
A.3's three caps bind it beside the profile's token cap, `budget.read_tokens`; A.4's checks run after it; and a run
host whose probe (A.5) failed runs no reading pass, as it runs no routine.

**A.2 What it runs: the flags, each with the fact it rests on.**

| Flag or variable | Value | Why (F) |
|---|---|---|
| `-p` | the routine prompt | non-interactive; exit 0 on success, non-zero on failure ([headless][cc-headless]) |
| `--max-budget-usd` | `--cap-usd` | *"Stop the run once estimated spend on API calls reaches this amount (print mode only)"*. Subagent spend counts toward it. At the cap, spawning a subagent fails and running background subagents are stopped ([CLI reference][cc-cli]). Requires v2.1.217+ for that behaviour |
| `--max-turns` | from `routines.json` (NEW key `max_turns`) | a second, model-independent bound ([CLI reference][cc-cli]) |
| `--output-format stream-json --verbose` | always | the log the post-run checks read (A.4). The last line is a `result` message with cost and session metadata ([headless][cc-headless]) |
| `--allowedTools` | `routines.json` `allowed_tools`, joined | in a `-p` run in a folder never trusted, the project's `permissions.allow` rules are *"Not used"*, while its hooks *are* used ([permissions][cc-perms], "What runs before you trust a folder"). So the allow list goes on the command line. The project's `deny` rules still apply: they only restrict ([permissions][cc-perms]) |
| `--permission-mode dontAsk` and `--permission-prompts none` | always | nobody can answer. From v2.1.302 a `-p` run starts in Manual mode, where an unapproved call is denied. `--permission-prompts none` also tells Claude not to retry and removes `AskUserQuestion` ([headless][cc-headless]). Requires v2.1.259+ |
| `--model` | the routine's model id | ids change. Setup reads them from the models page ([models][api-models]), the way `/onboard` q.26 already refuses to type an id from memory |
| `--no-session-persistence` | always | the run's record is its report and its log, not a resumable session ([CLI reference][cc-cli]) |
| `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1` | always | strips credentials, `ANTHROPIC_API_KEY` included, from Bash commands, hooks and MCP subprocesses. *"The Claude Code process keeps the credentials for its own API calls"* ([env vars][cc-env]). Without it, `printenv` in a Bash call could put the key into a report and so into a commit |
| `ANTHROPIC_API_KEY` | read from `api_key_from` at launch, set only in the child's environment, never in argv | in `-p`, *"the key is always used when present"*, and it ranks above a subscription login ([authentication][cc-auth], precedence) |
| removed before launch | `ANTHROPIC_AUTH_TOKEN`, `CLAUDE_CODE_USE_BEDROCK` / `_VERTEX` / `_FOUNDRY`, `CLAUDE_CODE_OAUTH_TOKEN`, `ANTHROPIC_PROFILE`, every other inherited `CLAUDE_CODE_*` | a bearer token and the cloud-provider switches rank above the key ([authentication][cc-auth], precedence). Left in place, one could bill a different account than the operator chose |
| never passed | `--bare`, `--dangerously-skip-permissions`, `--settings` carrying `disableAllHooks` or `apiKeyHelper` | "Never `--bare`" above. A project-supplied `apiKeyHelper` runs even in an untrusted `-p` folder ([permissions][cc-perms]), so a committed one is a leak and execution surface (A.7) |

**Reading the key by name.** `keychain:<item>` reads the OS secret store at launch: on macOS, `security
find-generic-password -s <item> -w` (from the local `man security` page; no URL was fetched, so `N/A·NOT SOURCED` as a
URL). The Linux and Windows stores are `N/A·NOT SOURCED`: v1 supports `env:` there and says so. The launcher never prints,
logs or writes the value. It prints `key: from <source name>, <n> characters`. A missing or empty item stops the launch
with exit 2. It never falls back to a login: a silent fallback would bill the subscription, or fail on a host that has
none.

**A.3 The spend cap, in three layers, all required.** A prompt instruction is not a cap, so the prompt is never one of
the layers.

| Layer | Where | What it stops | Its honest limit (F) |
|---|---|---|---|
| 1. per run | `--max-budget-usd` | one run | a client-side estimate that *"can differ from your bill"*. The response that reaches the cap still completes, so spend can pass the cap *"by up to the cost of that one response, plus anything that subagents still running at that moment spend"* ([agent loop][cc-loop], "Budget headroom"; [cost tracking][cc-cost]) |
| 2. per month | the launcher's ledger `data/reasoning.claude-code/spend.jsonl` (NEW, a private-data path, §2.1): one line per run, `{routine, started, model, cap_usd, total_cost_usd, subtype}`, read from the stream's `result` | refuses to start a run when `month_total + cap_usd > month_usd` | the same estimate. A crashed run whose log has no `result` is booked at its full `cap_usd` |
| 3. server side | a dedicated Console **workspace** for this tool, its key created there, with a monthly spend limit | everything billed to that key, whatever the client does | *"Cap monthly spending for a workspace"*, set on the Console's spend-limits page. It *"cannot"* be set on the Default Workspace ([workspaces][api-workspaces]). Setup asks the operator to set it, and records `stated: workspace_limit=yes`. The tool cannot read the Console to confirm it |

`--cap-usd` above `per_run_usd` is refused. There is no shipped default number for either cap, because no public source
says what a run costs an operator's book (OQ 13j). The first smoke run (`/onboard`'s Then step) runs under a small
operator-chosen cap and prints its measured `total_cost_usd`, so the operator sets the caps from a measured number.

**A.4 The unattended rules, enforced after the run as well as written into the prompt.** The prompt carries the existing
§B12 suffix and three NEW lines, written generically:
- "never end your turn while an agent, task or background command you started is still running. Run agents in the foreground";
- "never stop to ask. Write what needs the operator in the report's `NEEDS A HUMAN` list and carry on";
- "end only when the routine is done, or a limit or hard error makes going on impossible. Leave the report that says which."

Claude Code itself backs the first rule only partly. After the final turn, a `-p` run waits for background subagents and
workflows, but stops waiting after 10 minutes of idle time (`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS`, default 600000)
*"and drops its partial result"*. At the budget cap it stops background work instead of waiting ([headless][cc-headless]
F). The launcher keeps the default ceiling. A ceiling of `0` (wait forever) would turn a hung agent into an unbounded
spend.

After exit, NEW `headless_check.py` reads the stream log and marks the run **INCOMPLETE**, writing `NEEDS A HUMAN:
incomplete headless run <id>` into the run log, when:
- an `Agent` or `Task` `tool_use` has no matching `tool_result`;
- the `result` subtype is an error subtype (the SDK names `error_max_budget_usd` and `error_max_turns`,
  [SDK for Python][cc-sdkpy] F), or there is no `result` line at all;
- a `permission_denied` entry names a tool the routine needs.

An INCOMPLETE run is Lane 1 evidence of a failure. Its report is never `run_usable`.

**Watchdog.** A wall-clock limit per routine (NEW `routines.json` key `max_minutes`) and a silence limit (no log growth for
30 minutes). On either, the launcher sends SIGINT first: SIGINT ends the turn, while SIGTERM
*"leaves the turn that was in progress unfinished and records no result"*, exit 143 ([headless][cc-headless] F). It
sends SIGTERM 60 seconds later if the process is still alive. It stops only the process it started, by PID.

**A.5 The hook probe: what makes this path R2 rather than R4.** `run_headless.py --probe`, run once on the run host at
setup and again after any Claude Code update, under a small cap. It passes only if every check below holds, and then writes
`probed:run-host claude_hooks api-key <version> <date>`:
1. the stream shows `hook_started` / `hook_response` for `SessionStart` before `system/init` ([headless][cc-headless],
   "Read session metadata");
2. the probe prompt's one Bash call, `crontab -l`, comes back with `BLOCKED by .claude/hooks/no-schedule.sh`. That proves
   PreToolUse fires headless, and it proves the no-schedule wall in the same step;
3. a `Write` to a scratch `LEDGER/last_run.md` copy carrying a `signals:` block is flagged by `validate-patch.sh`
   (PostToolUse);
4. `Stop` fires. On a clean host `orphan-branch-check.sh` prints nothing and exits 0 (no orphan branch, no `gh`, or no
   repo), and the headless page lists `hook_started` / `hook_response` stream events only for `SessionStart` and
   `Setup` hooks ([headless][cc-headless] F), so neither can show Stop fired. The probe therefore runs in a scratch
   clone whose `origin` is a local bare repo holding one branch ahead of `main`, with a stub `gh` first on `PATH` that
   lists no open PR, as `harness-selftest.sh` already stubs `gh` for this hook. It expects the `STOP HELD by
   .claude/hooks/orphan-branch-check.sh` text to reach the run, then deletes the branch so the next Stop passes
   (`--max-turns` bounds the loop). Whether that text appears in the stream is verified at build; if it does not, the
   scratch clone's settings wrap the hook so it also appends to a probe log, and the probed line records which ran;
5. a Bash `printenv ANTHROPIC_API_KEY` returns empty (the scrub);
6. the `system/init` model matches the requested id.

A failed probe grants nothing. On that host the engine is R4 for routines, and they do not run there (§1.2's R4 row cannot
carry them).

**A.6 Scheduling: the operator's act, never a run's.** The cloud routine platform is out of reach on a key, so the
schedule is the operator's own: a crontab line, a launchd or systemd timer, or a CI workflow with a `schedule:` trigger.
`/routines` (NEW `--local` mode) **prints** the lines for the operator to install themselves. It never installs them:
`no-schedule.sh` already blocks `crontab -`, `launchctl load|bootstrap` and `systemctl enable … timer` from any session, and
`settings.json` denies the scheduling tools. NEW gaps closed in `no-schedule.sh`:
- `schtasks /create` and `at <time>`;
- a `Write` or `Edit` to `.github/workflows/*.yml` whose content gains `schedule:` or `cron:` (its conflict with §1.6's
  quick setup writing the S job's workflow is OQ 13l, chosen (b): no session writes a workflow cron, and setup prints
  the file for the operator to commit);
- a Bash call that runs `run_headless.py` from inside a session. The launcher also refuses itself when
  `CLAUDE_CODE_CHILD_SESSION=1`, which Claude Code sets in the subprocesses it spawns ([env vars][cc-env] F): a run never
  starts a run (OQ 15e).

A routine commit that touches `.github/workflows/` is already outside routine scope (`routine_scope_guard.py`), so it is
refused at the pre-push wall and caught by `routine-scope-guard.yml` after a push.

**CI as the run host.** The CI action runs Claude Code on a cron schedule with a `prompt`. It authenticates with an
`ANTHROPIC_API_KEY` repository secret, and its `claude_args` input *"accepts any Claude Code CLI argument"*
([GitHub Actions][cc-gha] F). So `--max-budget-usd` and the A.2 flags can be passed there. Two parts are **unverified
until the probe passes on that runner**: whether the action loads the fork's project hooks, and whether it passes
`claude_args` to a print-mode run. Two caveats from the same page: scheduled workflows run only from the default branch,
and *"in public repositories"* a schedule is disabled after 60 days without activity. A private fork is not public, so
the 60-day rule does not apply, but the default-branch rule does. Until the probe passes on CI, CI is `stated:` only and
the routines do not run there. The workflow file is the operator's to commit (OQ 15c, 13l).

**Long work and restarts.** A run on a key is bounded by its spend caps, not by a plan's 5-hour or weekly usage limits.
Long work, such as the coverage worker, stays interactive R2
only in v1 (§8.2). Whether a hand-started, capped headless run may resume it from its on-disk checkpoint is OQ 15d,
chosen: not in v1 ((a)), then yes ((b)) once the orphan check has a record on routine runs. Then each restart is a new
run, books against the month ledger, and is refused once a cap was hit.

**A.7 The key never enters the tree (leak guard, NEW).** `scripts/leak-sweep.sh` gains a fixed `[secrets]` pass. It is
built in, never read from `.leak-patterns`, and it runs at every `private_fork` scope, because a key leaks from a private
fork too: a fork can be made public, and a contribution can be exported from it.
1. **Assignment shape, format-agnostic:** a line that gives `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN` or
   `CLAUDE_CODE_OAUTH_TOKEN` a literal of 20 or more key characters (`=`, `:`, or a JSON/YAML value). A reference such as
   `${{ secrets.ANTHROPIC_API_KEY }}` or `$ANTHROPIC_API_KEY` is not a literal.
2. **`apiKeyHelper` in any committed settings file.** A project-supplied helper runs in an untrusted `-p` folder
   ([permissions][cc-perms] F), so it is an execution surface. The helper belongs in user settings or `--settings` only.
3. **The value itself, when the launcher can read it:** a fixed-string search for the key from `api_key_from`. It reports
   `file:line` only, never the match.

The key's prefix format is `N/A·NOT SOURCED`: no fetched page states it ([API overview][api-overview] F states none), so no
prefix regex ships. An exit-1 hit refuses the push at both callers, as today.

GitHub's secret scanning lists an "Anthropic API Key" type with push protection ([supported patterns][gh-secretscan] F).
Whether it is on for a fork is the operator's repository setting: `SETUP.md` recommends it as a second, outside wall, and
the tool never depends on it.

**A.8 Tests and mutants** (the launcher's `--selftest`, plus a NEW `harness-selftest.sh` block). They run with a stub
`claude` binary that writes a canned stream-json and records its argv and environment, and a stub key store. Only A.5's
probe ever calls a model.

| Mutant / case | Planted | Must happen |
|---|---|---|
| `no-cap` | `run_headless.py --routine W` with no `--cap-usd`, or `spend_caps` missing | exit 2, stub never called, "a run on an API key needs a per-run and a monthly cap" |
| `cap-over-ceiling` | `--cap-usd` above `per_run_usd` | exit 2 |
| `month-exhausted` | the ledger's month total + cap > `month_usd` | exit 2, nothing started, ledger unchanged |
| `crashed-run-booking` | a stub run with no `result` line | the ledger books the full `cap_usd`, and the run is INCOMPLETE |
| `key-in-argv` | a launcher variant that passes the key as an argument | the selftest reads the stub's recorded argv and fails if the key appears there |
| `scrub-off` | `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` unset | the selftest fails, and probe check 5 fails on a real host |
| `fallback-billing` | `api_key_from` names a missing item | exit 2, no `claude` started (a login fallback is refused) |
| `competing-credential` | `ANTHROPIC_AUTH_TOKEN` or `CLAUDE_CODE_USE_BEDROCK` inherited | removed from the child environment (the stub records the env) |
| `bare-mode` | `--bare` or `--settings '{"disableAllHooks":true}'` added | refused by the launcher, and probe checks 1-4 fail |
| `key-in-file` | a fixture `.env.example` with `ANTHROPIC_API_KEY=EXKEY…` (an invented 40-character literal) | `leak-sweep.sh` exit 1, `file:line` printed, value not printed; the pre-push hook refuses the push |
| `helper-committed` | a fixture `.claude/settings.json` with `apiKeyHelper` | `leak-sweep.sh` exit 1 |
| `secret-reference-ok` | `anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}` in a fixture workflow | CLEAN (no false positive) |
| `self-schedule` | inside a session: `crontab -`, `schtasks /create`, a `Write` of a workflow with `schedule:`, a Bash call to `run_headless.py` | each blocked by `no-schedule.sh` (exit 2); the launcher refuses under `CLAUDE_CODE_CHILD_SESSION=1` |
| `agent-orphan` | a stub stream with an `Agent` `tool_use` and no `tool_result` | INCOMPLETE, `NEEDS A HUMAN` line written, report not `run_usable` |
| `budget-stop` | a stub `result` with subtype `error_max_budget_usd` | INCOMPLETE, the ledger booked |
| `model-from-memory` | `--model` an id absent from the setup-time model list | exit 2 |
| `watchdog` | a stub that goes silent | SIGINT, then SIGTERM after 60 s, by PID only |

Each new check is broken once on purpose to prove the selftest fails, as the harness already does for every hook.

**Version floor.** Several behaviours above need recent Claude Code versions: the cap's enforcement on subagents
(v2.1.217), `--permission-prompts` (v2.1.259), the Manual-mode default for `-p` (v2.1.302), `denyInsteadOfPrompting`
(v2.1.319, [settings][cc-settings] F). The launcher refuses a `claude --version` below the highest floor it relies on;
that number is re-read from the docs at build time.

## 4. What a fork adapter must meet to graduate (NEW, the minimum)

**What a fork adapter must meet to graduate (NEW, the minimum).** Every adapter: its eval catches `invented-number` and
`paraphrased-quote` on invented fixtures in the maintainer's central run (there is no CI); its `egress` names its hosts, allowlisted on the operator's
stated yes, and check 5 applies (`exfil-position` caught, §2.4); it never schedules itself and writes Lane 2 only as a
PR. Then, by tier:
- **R4, an API runtime adapter:** it runs the shipped prompts unchanged (an edit goes through `ab-test`) and reads the
  same files; every number comes from a logged fetch or script, as an E-line (§1.1), never from the model's memory; no
  Claude hook runs, so after every pass it runs `traced_share.py`, `evidence_to_citations.py` and `verify_citations.py`
  (exit 0); it requires `git_hooks`.
- **R3, a second-model adapter:** it meets `offload-bulk`'s contract. No central module requires `second_model`:
  `offload-bulk` uses it, with `browser`, on its driven path, and otherwise falls back to subagents, as its `SKILL.md`
  says. The adapter is `leads_only` (§2.4), on the R3 row's terms. The reply is one JSON block, reconciled before ingest
  (rows in equal rows out, every key present, the platform's source count against the citations); check 5's kit rule
  applies.
- **R5, a browser-automation adapter:** it fetches and quotes only, with no orchestration, arithmetic or verdict; it
  reads the browser queue and nothing else private; a wall, CAPTCHA or login is `N/A·PAYWALL`, and a NEW `wall-bypass`
  mutant (a fixture page behind a login, reported as read) must be caught.

## 5. B. A runner on the Messages API directly (R4; NEW, OQ 15b), and what ships

**B. A runner on the Messages API directly (R4; NEW, OQ 15b, chosen (a)).** This is the path for an operator who wants
no Claude Code at all. Central ships the runner itself: NEW `modules/reasoning/messages-api/`, a second module of the
`engine` kind, marked `experimental`, with its `CONTRACT.md` and its `conformance/` kit. It is merged only once it meets
every requirement below, and it is the one module of a `fork_first` kind central builds without graduation (core §5).
It is built at core §8.3 step 2d.

**Each hook's guard is code in the runner.** On top of the R4 minimum of §4 (unchanged prompts, E-line numbers only,
`traced_share.py` + `evidence_to_citations.py` + `verify_citations.py` exit 0 after every pass, `git_hooks` required),
which it meets though it arrives without graduation, each refusal a Claude hook makes on R2 is made by the runner's own
code, since no Claude hook runs there:

| Requirement | Why |
|---|---|
| **Its own hard spend stop, before each request**: `spent + projected(request) > cap` → stop, where `projected` = input tokens × input price + `max_tokens` × output price, from a pinned price table (`prices.json`, each row with its pricing-page URL and fetch date) | the API takes no per-run cap from the client, so the runner computes one. The prices change ([pricing][api-pricing] F), so the table is dated and the runner refuses one older than 90 days |
| `usage` from every response booked to the ledger the `spend_caps:` line names, the one A.3 books to, under that line's per-run and monthly dollars | one ledger and one monthly cap for both paths; layer 3 (the workspace limit) applies unchanged |
| **Client-side tools only, each narrower than a shell**: `fetch(url)` (logs URL, status, time, sha256 of the body as the E-line source), `run_script(name, args)` limited to `scripts/*.py` in the manifest, `read(path)` limited to `reads`, `write(path)` limited to the routine's scope paths | with no Claude hooks, the tool layer is the guard. A fetch made by the runner is a logged, re-checkable fetch. The server-side web fetch and web search tools do the fetching on the provider's side; they take `allowed_domains` and `max_uses` ([web fetch tool][api-webfetch] F), and web search costs $10 per 1,000 searches plus tokens ([web search tool][api-websearch] F). The runner does not offer them; if the operator enables them for a routine, their results are `leads_only` until the runner re-fetches them |
| No git in the model's tools. A deterministic `commit_run` step after the run commits Lane 1 paths, refuses Lane 2 paths on `main` with the same `LANE2` regex as `pre-push` (the self-test compares them), and opens a PR for Lane 2 | the Lane 2 guard moves from a hook to code the model cannot call |
| The leak and scope checks run as code before `commit_run` commits: `leak-sweep.sh` over the tree, and `routine_scope_guard.py` over the commit's paths; a hit stops the commit | the push-time checks `leak-guard.sh` and `lane2-guard.sh` make on R2; git's pre-push wall still runs at the push |
| No scheduling tool, no way to start itself, the same `CLAUDE_CODE_CHILD_SESSION`-style refusal (its own variable) | §B12 |
| The A.8 mutants that apply (`no-cap`, `month-exhausted`, `key-in-file`, `self-schedule`, `fallback-billing`), plus `projected-overrun` (a request whose `max_tokens` alone would pass the cap is not sent) | the cap must be proven, not asserted |
| Model id from the models page at setup, never typed ([models][api-models] F lists the current ids) | q.26's existing rule |

**Each of R2's eight hooks, and its code in the runner.** The core's R4 row names the hooks that cannot run there;
this is where each one's guard lives instead:

| Hook on R2 | What it guards there | The runner's code in its place |
|---|---|---|
| `lane2-guard.sh` | a push that lands Lane 2 files on `main`; a routine commit outside its scope; a write made on GitHub itself | no git or `gh` in the model's tools; `commit_run`'s Lane 2 refusal and its PR; `routine_scope_guard.py` before the commit |
| `leak-guard.sh` | a push while the tree matches `.leak-patterns` | `leak-sweep.sh` before `commit_run` commits |
| `no-schedule.sh` | any command or tool that creates or arms a schedule | no scheduling tool; `run_script` runs only the manifest's scripts, never a shell; the child-session refusal |
| `no-git-dir-write.sh` | a file write inside `.git/` | `write` within the routine's scope paths only, which never include `.git/` |
| `no-overwrite-run.sh` | a write over an existing `TESTS/RUN_*.md` | `write` refuses an existing `TESTS/RUN_*.md`; a second run that day gets `-b` |
| `validate-patch.sh` | a `LEDGER/last_run.md` patch missing its keys or carrying a `signals:` block | `write` runs the same check on `LEDGER/last_run.md` and refuses the write |
| `orphan-branch-check.sh` | ending with a pushed branch that has no open PR | `commit_run` opens the PR for every branch it pushes |
| `session-start.sh` | a session starting with no git pre-push hook (it installs the hook) | the start step refuses to run without the hook installed (`git_hooks`, which R4 requires) |

**Its own checks spend no model tokens.** Its conformance kit runs against a recorded, mocked API: a stub transport
replays recorded responses for invented `EX-` fixtures, so no request reaches a model host and no key is read (zero
tokens). The kit plants one case per row of the two tables above and checks each refusal; the R4 minimum's
`invented-number`, `paraphrased-quote` and `exfil-position` ride in recorded responses. A run adds no model-graded check
of its own (the routine's own prompts are its only model requests): after a pass the runner runs only the deterministic audits of the R4 minimum,
never a model asked to grade the output, and no cold panel (the R4 row cannot carry one).

**Checking a run afterwards, and reports back.** Checking a run's quality is the operator's job, or that of the AI the
operator already uses, by reading the run's files (its report, its stream log, the spend ledger). Reports come back
through an issue form on central's repository (NEW): the runner's version, the routine, the guard or check that
misbehaved, and what was expected; like every route to central it never asks for a fork's own data (holdings, run
reports, theses; core §5). A report that holds up becomes a fix to the runner, with a recorded case in its kit that
would have caught it.

**It can run `quick`'s reading pass** (core §1.6, R4): `read.tools` only, under `budget.read_tokens` and its own spend
stop, as the launcher runs it on a key (§3).

**What a run costs.** A run's model tokens are billed to the operator's key at the provider's prices ([pricing][api-pricing]
F), under the per-run and monthly dollars of the `spend_caps:` line, booked to the ledger that line names (A.3's). No
default number ships (OQ 13j): the first smoke run, under a small cap, prints the cost the ledger booked. The conformance
kit and the runner's own checks cost nothing.

**Central's own live test** of the runner (core §8.3 step 2d) runs on a maintainer's key under a small spending cap, as
step 2b's probe runs on a maintainer's host; the kit never calls the API. An operator's runs use the operator's own key
and caps (§3, A.3).

**What ships centrally:** the prompts and routine files, `offload-bulk` (the provider-neutral kit), the cold-agent
briefs and hooks (all already public), and the scripts of §8. Under OQ 15a (a), also the headless launcher (A), as the
existing engine's second auth mode; under OQ 15b (a), the Messages-API runner itself, `experimental`, with its contract
and conformance kit (§5): the one module of a `fork_first` kind central builds without graduation.

**What starts in forks** (the fork rule, core §5): the R1 manual-chat runner, any other R4 runtime adapter, any R5
adapter, any second-model adapter beyond `offload-bulk`. The evidence gate never ships (P7).

## 6. Source list (§1, §2, §6; F, fetched 2026-11-14)

**Source list (§1, §2, §6; F, fetched 2026-11-14).** The code.claude.com and platform.claude.com pages were fetched as
their `.md` form and read in full where quoted, except where a line below says otherwise.

[cc-headless]: https://code.claude.com/docs/en/headless
[cc-cli]: https://code.claude.com/docs/en/cli-reference
[cc-auth]: https://code.claude.com/docs/en/authentication
[cc-settings]: https://code.claude.com/docs/en/settings-reference
[cc-perms]: https://code.claude.com/docs/en/permissions
[cc-hooks]: https://code.claude.com/docs/en/hooks
[cc-env]: https://code.claude.com/docs/en/env-vars
[cc-cost]: https://code.claude.com/docs/en/agent-sdk/cost-tracking
[cc-loop]: https://code.claude.com/docs/en/agent-sdk/agent-loop
[cc-sdkpy]: https://code.claude.com/docs/en/agent-sdk/python
[cc-costs]: https://code.claude.com/docs/en/costs
[cc-gha]: https://code.claude.com/docs/en/github-actions
[cc-monitor]: https://code.claude.com/docs/en/monitoring-usage
[cc-routines]: https://code.claude.com/docs/en/routines
[cc-mobile]: https://code.claude.com/docs/en/mobile
[cc-rc]: https://code.claude.com/docs/en/remote-control
[cc-cloudenv]: https://code.claude.com/docs/en/cloud-environments
[cc-web]: https://code.claude.com/docs/en/claude-code-on-the-web
[cc-channels]: https://code.claude.com/docs/en/channels
[cc-desktop]: https://code.claude.com/docs/en/desktop
[api-models]: https://platform.claude.com/docs/en/about-claude/models/overview
[api-pricing]: https://platform.claude.com/docs/en/about-claude/pricing
[api-workspaces]: https://platform.claude.com/docs/en/build-with-claude/workspaces
[api-webfetch]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-fetch-tool
[api-websearch]: https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
[api-overview]: https://platform.claude.com/docs/en/api/overview
[gh-events]: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
[gh-billing]: https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions
[gh-secrets]: https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
[gh-notif]: https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications
[gh-secretscan]: https://docs.github.com/en/code-security/secret-scanning/introduction/supported-secret-scanning-patterns
[gh-runner]: https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md
[sec-api]: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
[curl-smtp]: https://everything.curl.dev/usingcurl/smtp.html

The three chat and push platforms' pages are listed in §1.4's appendix, [notifiers.md §8](notifiers.md#8-platform-names-oq-16f), not here.

- **Read in part:** [hooks][cc-hooks] up to character 100,000 of 293,529 (the rest of the `Notification` input schema
  not read); [desktop][cc-desktop] up to 100,000 of 227,987; the push service's publish page (§1.4's appendix) up to
  200,000 of 205,885 (its Limitations section not fully read).
- **Also fetched, nothing quoted:** the Agent SDK overview (https://code.claude.com/docs/en/agent-sdk/overview), read for
  context; [cloud sessions on the web][cc-web], which says nothing about push notifications; the [SEC EDGAR APIs][sec-api]
  page (they *"do not require any authentication or API keys"*; the User-Agent rule is the script's, not the page's);
  https://platform.claude.com/docs/en/get-started, fetched for the key format, which it does not state.
- **Fetched, the needed part not read:** https://docs.anthropic.com/en/api/messages redirected (301) to
  https://platform.claude.com/docs/en/api/messages, whose first 100,000 characters held only the request side, not the
  response's `usage` object. Not a wall; the field names come from [cost tracking][cc-cost] instead.
- **Not URL-sourced:** the macOS `security find-generic-password` usage (the local `man security` page); the Linux and
  Windows secret-store commands (`N/A·NOT SOURCED`); no plan pricing page; GitHub's "Token versions" section was not in the
  fetched content.
- **Not reached:** none. No page tried for the text in §1, §2 or §6 met a login, a bot wall or a CAPTCHA.
