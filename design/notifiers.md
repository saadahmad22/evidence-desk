# Notifiers: channels, body modes, manifests and tests

Detail for the core's §1.4 ([../DESIGN.md §1.4 Output layer](../DESIGN.md#14-output-layer)): liveness under `quick`, the five channel rules explained, the body modes and events, every channel with its sources, what the Claude apps offer, the manifests, `RUNNERS/notify.json`, the leak tests and mutants, and the platforms the channels deliver to, with the facts from their pages.
The rules are stated in the core; this file holds their sources, fields and tests (OQ 10c, 16a-16g in the core's §7).
The GitHub issue is the single default channel, and the chat webhook has one preset per platform (row 16f, chosen (a): §4,
§6, §8). Rows 16a-16g are chosen at their defaults: every channel and body mode stays the operator's to change in
`RUNNERS/notify.json` (§6), the `s-report` event stands (16g: §1, §3, §7), and 16d's alarm stays off in a `quick` fork
(§1).

## 1. Liveness when the weekly brief (routine B) is off (NEW, OQ 13)

**Liveness when the weekly brief (routine B) is off (NEW, OQ 13).** `README.md` says
*"A week with no brief means the system broke."* That holds only where the weekly brief (routine B) runs. Under the
`quick` profile (§1.6) routine B is off, so the liveness signal is the S job's own
report: each S run writes `TESTS/RUN_S-<date>.md` and one `run_log.md` row, and the renderer posts the report's summary (dates, counts of names by status, the `NEEDS A HUMAN` count; no names or
amounts) as the `s-report` event, on `github-issue` (row 16g, chosen (a)). Its trigger is
the S commit: `brief-notify.yml`'s `on: push` paths gain `TESTS/RUN_S-*.md` (NEW), and a run on an added S report (never
its `-read` file) renders the `s-report` event (§3); another channel carries it only where `notify.json` lists the
event for it (§6), and the tests are §7's. Whether a failed CI job notifies the operator by itself is `N/A·NOT SOURCED`
(not in the pages fetched). A stopped S job writes no report and so posts nothing: until a failed job is sourced as
notifying anyone, a missing S report in its expected week is a coverage-list ✗ that the next S run prints at the top,
and 16d's alarm, chosen (a), exits at once in a fork whose profile is `quick`, so `quick` has no alarm of its own for
a stopped S job; watching the newest S report against the S job's cron is the alternative, not designed (core row 16d).

## 2. The five rules, explained

**Notifier channels (NEW, OQ 16).** The output layer as it stands is kept; the channel that tells the operator a brief
exists is a setting in NEW `RUNNERS/notify.json`, one of the channels of §4 below (Claude Code's own notifications stay on
the local machine). A ledger write and a notification are separate operations. A notifier runs in the
fork's own repo, so a fork's brief never goes to central. The brief names holdings and amounts (`leak-sweep.sh` says so
of `DIGEST/20*.md`), and so does a scope-violation issue that lists a path such as `TESTS/RUN_X-<INSTRUMENT>-<date>.md`
(`routine_X.md` names its report that way). Five rules hold for every channel:

1. **One renderer; channels never read the brief.** NEW `scripts/notify_render.py` (standard library, no model) reads the
   event's file and writes one body per mode. A channel module receives only the body for its own mode. It reads no
   repo file. So the module that reads private data holds no egress host, and every module that holds an egress host
   reads nothing private. `module_check.py` refuses a `notifier` module that holds both (NEW, §2.4 check 5).
2. **A summary is built from typed fields, never cut down from the brief.** Redacting a full brief means knowing every
   name in it, and an unknown name passes. The renderer writes the summary from a fixed template. It fills the template
   only with integers, ISO dates, routine letters and a few fixed words, each parsed from a known place in the brief's
   format (`routine_B.md` § The file). No string from the brief is copied into a summary or a link-only body.
3. **Fail closed.** If the renderer cannot parse a field, that line is dropped. If it cannot parse the brief at all, or
   the mode is missing or unknown, every channel gets `link-only`. Nothing ever falls back to `full`.
4. **Each channel has a ceiling.** A route's mode is the lower of the operator's setting and the channel's `max_mode`.
   `full` also needs `full_ack` in `RUNNERS/notify.json`, written by `/onboard` after it has said the consequence out
   loud (§6.1, Group H's notification channels).
5. **Channels run in the fork's GitHub Actions, not in a routine** (OQ 16b). A routine's text is written by a model, so
   code cannot guarantee its body mode. A routine also posts as the operator:
   *"Anything a scheduled task does through your connected GitHub identity or connectors appears as you"*
   ([routines][cc-routines] F). And a network secret lets Claude *"call that API from any session in the environment"*
   ([cloud environments][cc-cloudenv] F), so a webhook key given to the weekly brief (routine B) would reach W, X, D, M and Q too. A failed channel
   never blocks the issue: the issue step runs first, as today
   (*"Nothing between finding a brief and `gh issue create` may end the step"*). A channel that fails adds a comment to
   the issue naming the channel and the HTTP status, never the destination.
   *The one channel outside Actions (NEW):* `email-connector` (§4) runs in an interactive session on the operator's
   machine, never in a routine. Code still holds what rule 5 is for: the renderer writes the body at its mode, the core reads
   the recipient from local configuration, and the session copies both verbatim; a routine's `status` line is empty.

## 3. Body modes and events

**The three body modes (NEW).** These are the contents of `section:Notification`'s `body` per mode.

| Mode | What it holds, exactly | What it never holds |
|---|---|---|
| `link-only` | `New weekly brief (<YYYY-MM-DD>): <link>`, where the link is `https://github.com/<repo>/blob/<sha>/DIGEST/<date>.md`. A private repo's link opens only for someone signed in with access. | any count, name, amount or deadline |
| `summary` | a fixed template of typed lines: `Weekly brief — <date>` · "`<n> things need you this week`" or "`Nothing needs you this week`" · `Earliest deadline: <date>` or `none` · "`Decisions waiting on you: <n>`" · `Desk tasks: <n>` · `Did the system run: W <s> · X <s> · D <s> · M <s> · Q <s>`, where `<s>` is one of `ok`, `missing`, `unusable` or `?` · `LOW CONFIDENCE: <letters>` when any run was · the link | any instrument name, holding, quantity, amount, account, ticket text, PR title, or free text from the brief |
| `full` | today's body: the mention, the link, then the brief up to 60,000 bytes | nothing is withheld, so it is opt-in and capped by the channel |

The mention (`@<BRIEF_MENTION>`) is added on the GitHub issue only. In `summary` and `link-only` the issue title is the
template `Weekly brief — <date>`, not the brief's heading. Today's title is the brief's own `# ` line, which a model wrote.

**Events (NEW names).** `brief` comes from `brief-notify.yml`. `scope-violation` comes from `routine-scope-guard.yml`:
its `summary` is the count of paths and commits, the first commit's 7-character sha and the fixed restore text. It drops
the guard's path list and commit subjects, because a path such as `TESTS/RUN_X-<INSTRUMENT>-<date>.md` names an
instrument. `channel-test` is a fixed body, "`Test message from your desk's notifier (<date>)`", sent by
`gh workflow run brief-notify.yml --raw-field=test=true`. `s-report` (NEW, row 16g (a)) comes from
`brief-notify.yml` on a push that adds an S report, `TESTS/RUN_S-<date>.md`: its `summary` is the fixed template
`S report — <date>` · `Names by status: PASS <n> · FAIL <n> · BORDERLINE <n> · N/A <n>` · `NEEDS A HUMAN: <n>` · the
link, with no name, amount or free text. `brief-missing` comes only with 16d's alarm (row 16d, chosen (a)), which exits at once in a `quick` fork.

## 4. The channels

**One default channel (NEW; core §1.4).** With no `RUNNERS/notify.json`, the only channel is the GitHub issue: no
secret, no setup, and GitHub's own notifications carry it to the operator's email and phone. Every other channel below is
off until the operator turns it on at Group H (§6.1). The chat webhook has one preset per platform, `slack` and `discord`,
each off until the operator names it there (row 16f (a): why, §8).

**The channels.**

| Channel | Status | What it needs (secret by NAME; the operator sets each value with `gh secret set <NAME>`, which prompts for it) | Where it runs | Default mode | Ceiling (`max_mode`) | Why that default | Ships |
|---|---|---|---|---|---|---|---|
| **GitHub issue** (`github-issue`) | already public; modes NEW | none: `github.token`; repository variable `BRIEF_MENTION` (already public) | the fork's Actions | `summary` (OQ 10c, chosen) | `full` with `full_ack` | GitHub sends the issue on to the operator's email (participating notifications by email) and to GitHub Mobile (push for *"Direct mentions"*) ([notifications][gh-notif] F). The issue's body is what those copies carry: the email *"includes any Markdown, @mentions ... that appear in the original content"* (the same page). So this is also the zero-setup email channel. | central, default on |
| **Email over SMTP** (`email-smtp`) | NEW | `NOTIFY_SMTP_URL` (`smtps://<host>:465`), `NOTIFY_SMTP_USER`, `NOTIFY_SMTP_PASSWORD`, `NOTIFY_EMAIL_FROM`, `NOTIFY_EMAIL_TO` | the fork's Actions: `curl` (installed on the runner image, [runner image][gh-runner] F) with `--mail-from`, `--mail-rcpt`, `--upload-file`, `--ssl-reqd` and `--user` ([curl SMTP][curl-smtp] F) | `summary` | `full` with `full_ack` | It is for operators who want the brief at an address other than their GitHub one. It matches the issue's default, so the two copies agree. Once sent, mail is outside the repo's access control, so `full` stays opt-in. That runners can reach SMTP on port 465 is `N/A·NOT SOURCED`; the channel's `channel-test` is its proof. | central non-default, or a fork (OQ 16a) |
| **Chat webhook** (`chat-webhook`, one preset per platform: `slack` and `discord`, §8) | NEW | `NOTIFY_SLACK_WEBHOOK_URL` or `NOTIFY_DISCORD_WEBHOOK_URL`, one per preset turned on. Each URL is itself the credential: Slack's page says the URL contains a secret, and Discord's endpoint carries a token in its path (§8, F) | the fork's Actions: `curl` POSTs each preset's JSON body (§8, F) | `link-only` | `summary` | A chat channel is often shared, and the sender cannot see who else is in it. Link-only says only that a brief exists. `full` is refused: Discord caps a message at 2000 characters (§8, F), and a chat log is no place for holdings. | central non-default, off, or a fork (OQ 16a) |
| **Push service** (`push`, on ntfy, an open-source push service, §8) | NEW | `NOTIFY_PUSH_URL` (the full topic URL), optional `NOTIFY_PUSH_TOKEN` (`Authorization: Bearer tk_...`) | the fork's Actions: `curl -d` to the topic URL; the link goes in the `click` field (*"Website opened when notification is clicked"*, ntfy's publish page, §8, F) | `link-only` | `link-only` on ntfy's public server, `ntfy.sh`, whose topics its page calls public, adding that *"the topic is essentially a password"* (§8, F). `summary` only on a self-hosted server with a token: the page says that *"Depending on whether the server is configured to support access control, some topics may be read/write protected"* (the same page) | A phone alert that only says "look": the brief stays behind GitHub's sign-in. Messages over 4,096 bytes become attachments (the same page); a summary is far below that. | central non-default, or a fork (OQ 16a) |
| **Email through a mail connector** (`email-connector`, `modules/output/notify-email-connector/`) | NEW | none: no secret and no password. A mail connector signed in to the operator's own mailbox, in a Claude session on the operator's machine; the recipient from local configuration only (`$NOTIFY_EMAIL_TO`, `git config notify.emailTo`, or the signed-in Claude account's own address), never `notify.json` or a tracked file | the operator's machine: `scripts/notify_local.py` plans each new event on `main` since its last scan, the session sends the renderer's subject and body verbatim with its mail tool, and an append-only ledger outside the repository makes each event mail once | `summary` | `full` with `full_ack` | For a fork whose Actions cannot run (billing, Actions off): it needs no Actions, no runner and no secret (LESSONS.md §61). It runs only when a local session does: the SessionStart hook's `status` line says what is waiting, and a cloud routine never sends (rule 5). | central non-default, off |
| **Claude's own notifications** | N/A for the brief | none in the repo | the operator's machine, in an interactive session only | — | — | No source fetched shows a cloud scheduled-task run notifying anyone. The scheduled-tasks page says nothing about notifications (fetched, `N/A·NOT SOURCED`). What exists is local, in the table below. | a fork (OQ 16c) |

The secret names share the prefix `NOTIFY_`, so `/routines` can list them with `gh secret list` and never read a value.
GitHub passes no secret to a workflow *"triggered from a forked repository"*, except `GITHUB_TOKEN`
([Actions secrets][gh-secrets] F). A private copy made with *Use this template* is not a fork of anything (§4.2). Its own
pushes run with its own secrets. The sender checks the secret's host before it sends, and refuses a URL whose host is not
in its `egress`, so a mis-set `NOTIFY_SLACK_WEBHOOK_URL` cannot post to an arbitrary host. The hosts are
`hooks.slack.com` for `slack`, `discord.com` for `discord` and `ntfy.sh` for the push service's public server (each from
its page, §8), or the stated self-hosted push host, and the SMTP host the operator states.

## 5. What Claude Code and the Claude apps offer

**What Claude Code and the Claude apps offer (fetched 2026-11-14; none of it reaches a cloud routine).**

| Feature | What it does (F) | Fit for this tool |
|---|---|---|
| Desktop app OS notification | *"The desktop app sends an OS notification when a Code session finishes a task and you aren't currently viewing that session."* ([desktop][cc-desktop]) | free for local Desktop sessions (`/onboard`, `/review-lane2`); nothing to build |
| Remote Control mobile push | *"When Remote Control is active, Claude can send push notifications to your phone"* ([mobile][cc-mobile]), when *"a long-running task finishes or when Claude needs a decision"* ([Remote Control][cc-rc]). Two `/config` toggles: **Push when Claude decides**, **Push when actions required**. Claude writes the text. | an interactive local session only. Not for the weekly brief (routine B), which runs as a cloud scheduled task, not a Remote Control session. |
| Dispatch push | *"You get a push notification on your phone when it finishes or needs your approval."* Dispatch requires a Pro, Max or Ultra plan ([desktop][cc-desktop]). | local, through the Desktop app; not for the weekly brief (routine B) |
| `Notification` hook | fires *"When Claude Code sends a notification"*. Its matchers include `permission_prompt`, `idle_prompt`, `agent_needs_input` and `agent_completed`. It cannot block: *"Exit code and stderr are ignored."* The input carries `message` and the common fields ([hooks][cc-hooks]). The rest of its input schema was not read (`N/A·NOT SOURCED`). | a local hook can forward *that a session needs the operator* to a push channel. It forwards the matcher name only, never `message`, which Claude Code writes and which can quote a command. Module `output.notify-claude-hook`, fork-first (OQ 16c). |
| Channels (bridges from three chat apps: Telegram, Discord and iMessage, §8) | *"an MCP server that pushes events into your running Claude Code session"*; research preview; *"Events only arrive while the session is open"* ([channels][cc-channels]) | a two-way chat bridge into a live local session, not a way to broadcast a cloud brief. Out of scope. |
| A mail connector in a local session | a connector the operator signed in sends mail as the operator | the `email-connector` channel (§4): the session sends what the renderer wrote, to the operator's own address |
| Scheduled tasks (cloud routines) | can use connectors to write to services (the page's own example posts a summary to Slack), and *"Anything a scheduled task does through your connected GitHub identity or connectors appears as you"*. All connectors are *"included by default"* ([routines][cc-routines]). | refused as a notifier path (rule 5 above, and `LESSONS.md` §29's stripped connectors) |

## 6. Manifests and `RUNNERS/notify.json`

**Manifests (NEW).** These are the fields that differ from §2.2's example. First the renderer, which reads private
files and so holds no egress:

```json
{"id": "output.notify-render", "layer": "output", "kind": "notifier", "provides": ["notify.body"],
 "requires": {"capabilities": ["repo_actions"], "keys": []},
 "inputs":  [{"name": "event", "schema": "section:Digest", "required": true}],
 "outputs": [{"name": "body", "schema": "section:Notification", "required": true,
  "lane": 1, "human_merge": false, "privacy": "private"}],
 "reads": ["DIGEST/20*.md", "TESTS/RUN_S-*.md", "RUNNERS/notify.json"], "egress": [],
 "notifier": {"role": "renderer", "modes": ["link-only", "summary", "full"], "on_parse_failure": "link-only",
  "events": ["brief", "scope-violation", "channel-test", "s-report"]},
 "eval": {"dir": "evals/", "baseline": null,
  "mutants": ["full-in-summary", "free-text-field", "fallback-full", "title-from-brief", "ceiling-ignored"]}}
```

Then one channel, which reads nothing:

```json
{"id": "output.notify-push", "layer": "output", "kind": "notifier", "provides": ["notify.channel.push"],
 "requires": {"capabilities": ["repo_actions"],
  "modules":  [{"id": "output.notify-render", "version": "^0.1.0"}],
  "accounts": [{"service": "push-service", "scope": "publish to one topic", "required": true}],
  "keys":     [{"env": "NOTIFY_PUSH_URL", "required": true}, {"env": "NOTIFY_PUSH_TOKEN", "required": false}]},
 "inputs":  [{"name": "body", "schema": "section:Notification", "required": true}],
 "outputs": [],
 "reads": [], "egress": ["ntfy.sh", "<the operator's self-hosted push host>"],
 "notifier": {"role": "channel", "channel": "push", "runs_on": "repo_actions", "identity": "service",
  "default_mode": "link-only", "max_mode": {"public-server": "link-only", "self-hosted-with-token": "summary"},
  "body_limit_bytes": 4096, "events": ["brief", "scope-violation", "channel-test"]},
 "eval": {"dir": "evals/", "baseline": null, "mutants": ["wrong-host", "secret-echo", "ceiling-ignored"]}}
```

The chat channel, `output.notify-chat` (`"channel": "chat-webhook"`), differs from the push one in three fields (row
16f): `notifier.presets` is `{"slack": {"key": "NOTIFY_SLACK_WEBHOOK_URL", "host": "hooks.slack.com"},
"discord": {"key": "NOTIFY_DISCORD_WEBHOOK_URL", "host": "discord.com"}}`, each preset's body shape is §8's; its `egress`
is those two hosts; and its `requires.keys` lists both names `"required": false`, a preset being usable only once its
own key is set and `notify.json` names it. `default_mode` is `link-only` and `max_mode` `summary`, for both presets.

**`RUNNERS/notify.json` (NEW, OQ 16e; private, added to `DATA_RE` like `routines.json`).** It holds the operator's
choices and no destinations:

```json
{"channels": [
  {"channel": "github-issue", "mode": "summary", "events": ["brief", "scope-violation"]},
  {"channel": "push", "mode": "link-only", "events": ["brief"]}],
 "full_ack": null,
 "verified": {"github-issue": "<date a channel-test arrived, as the operator said>"}}
```

With no `notify.json`, the result is `github-issue` at `summary` for every event, `s-report` included, which is the zero-setup path: no secret, no file, and only `SETUP.md` §3c's Actions and Issues switches. A `notify.json` with no `channels` list gives the same default;
that is the file the default path leaves once its `channel-test` has arrived, `{"verified": {"github-issue": "<date>"}}`,
since a `verified` date is kept only here. A chat channel, when the operator turns one on, is one entry naming
its preset, `{"channel": "chat-webhook", "preset": "slack", "mode": "link-only", "events": ["brief"]}`; neither preset
has an entry by default. `RUNNERS/notify.example.json` ships, as `routines.example.json`
does. `/routines` step 4 (already public) is extended (NEW): for each channel in `notify.json`, `gh secret list` shows its
required `NOTIFY_*` names, and `verified` has a date. A channel never verified is reported as `UNVERIFIED`, never assumed
to work. Every channel and body mode in `notify.json` stays the operator's to change: the shipped values are defaults
(row 16).

## 7. Tests

**Tests (NEW).** They prove that a full body never reaches a channel set to `summary`:
- **The fixture.** An invented brief, `TESTS/fixtures/notify/brief-canary.md`, in `routine_B.md`'s format.
  Every section carries a canary: `EX-CANARY-1` in a `### 1.` heading, `$98,765.43` in B3, `ACCT-CANARY` as the account,
  and a PR title with `EX-CANARY-2`. A second fixture has no canary in it at all, but free text in every heading
  (`### 1. Trim the large position before the vote`). A third has no line 2, so it cannot be parsed.
- **The stub transport.** As `harness-selftest.sh` already does for `gh`, a stub `curl` and a stub `gh` log every
  payload byte they would send. Each channel's `run:` block is extracted and run under `bash -e`, as the selftest's
  `wfrun` does today.
- **The matrix.** For each channel and each mode set, the selftest asserts six things:
  1. every sent line matches that mode's grammar. This is an allowlist, so the second fixture fails a leaky renderer
     even with no canary in it;
  2. no canary appears;
  3. the size is within the channel's limit;
  4. the third fixture yields the `link-only` grammar on every channel;
    5. with no `notify.json`, the stub logs one send only, `gh issue create`, and no POST to any chat or push host (the
     single default, core §1.4);
  6. on a fourth fixture, an invented S report, `TESTS/fixtures/notify/s-report-canary.md`, with `EX-CANARY-4` as a
     name, the `s-report` body matches its template (§3) with no canary, and `brief-notify.yml`'s trigger fires on the
     added S report and never on its `-read` file (row 16g (a)).
- **The whole system (NEW, row 12b).** These tests prove the output layer alone. When step 10 adds the renderer, the
  whole-system check (`scripts/e2e_check.py`, core §5; [design/modules.md §9](modules.md#9-every-build-step-and-its-test-in-full-core-83),
  step 5b) extends to it: the brief its invented fork writes is rendered for every channel, and each body is compared
  with its expected copy, byte for byte, so a defect that shows only when the layers run together is still caught.
- **The mutants**, each a copy with one defect, kept under the renderer's `evals/mutants/`. The run fails, exit 2, if any
  one passes:

| Mutant | Its defect | Caught by |
|---|---|---|
| `full-in-summary` | the renderer ignores the mode and returns the full body | canary and grammar, first fixture |
| `free-text-field` | the summary adds "top item:" from the first `### ` heading | grammar, second fixture (no canary needed) |
| `fallback-full` | on a parse failure it sends `full` instead of `link-only` | third fixture |
| `title-from-brief` | the issue title in `summary` copies the brief's heading (`# Weekly brief — trim EX-CANARY-1`) | canary in the stub `gh issue create --title` |
| `ceiling-ignored` | `notify.json` sets `chat-webhook` to `full` and it is sent as `full` | grammar: `summary` is the most it may get |
| `wrong-host` | the sender posts to a URL whose host is not in its `egress` | the stub logs a refused host as sent |
| `secret-echo` | on an HTTP failure the issue comment prints the destination | the stub secret `https://stub.invalid/SECRETCANARY` appears in the comment |
| `scope-paths` | the scope-violation `summary` keeps the guard's path list | canary in a fixture path, `TESTS/RUN_X-EX-CANARY-3-9999-01-01.md` |

## 8. Platform names (OQ 16f)

**Platform names (OQ 16f, chosen (a)).** The body above names the platforms the channels
deliver to, as it names GitHub; this table holds the facts each preset and channel rests on. They are integration
targets, not instruments (row 1's naming exception). A `link-only` body's link shows the repository's full name
(`<account>/<repo>`), a small identifier sent to the operator only.

| Preset or channel | Platform | Secret (by NAME) and egress host | Body | Facts the body rests on, from its page (F, fetched 2026-11-14) |
|---|---|---|---|---|
| preset `slack` of `chat-webhook` | Slack incoming webhooks | `NOTIFY_SLACK_WEBHOOK_URL`; `hooks.slack.com` (the page's example URL) | `{"text": ...}` | *"Webhook URL contains a secret"* ([Slack webhooks][slack-hooks]) |
| preset `discord` of `chat-webhook` | Discord webhooks | `NOTIFY_DISCORD_WEBHOOK_URL`; `discord.com` (API base `https://discord.com/api`, [Discord reference][discord-ref]) | `{"content": ..., "allowed_mentions": {"parse": []}}` | the endpoint is `/webhooks/{id}/{token}`; `content` is capped at 2000 characters ([Discord webhook][discord-hook]) |
| channel `push`, `output.notify-push`, `public-server` | ntfy | `NOTIFY_PUSH_URL`, optional `NOTIFY_PUSH_TOKEN`; public server `ntfy.sh`, or the operator's self-hosted server | the message text, the link in the `click` field | *"Obviously all topics on ntfy.sh are public"*; *"the topic is essentially a password"*; the `click` field; the access-control sentence; 4,096 bytes ([ntfy publish][ntfy]) |
| Claude Code Channels' chat apps | Telegram, Discord, iMessage | — | — | the feature's own list ([channels][cc-channels]) |
| the routines page's connector example | *"posts a summary to Slack"* | — | — | ([routines][cc-routines]) |

**Why named.** A setup step must name the service the operator signs in to, as GitHub is named (16f (a)): a preset
named by platform says which service it posts to and which secret and host it needs. Under 16f (b), the names would sit
only in `SETUP.md`; (a) keeps them here and in the body.

[slack-hooks]: https://docs.slack.dev/messaging/sending-messages-using-incoming-webhooks
[discord-hook]: https://docs.discord.com/developers/resources/webhook
[discord-ref]: https://docs.discord.com/developers/reference
[ntfy]: https://docs.ntfy.sh/publish/

## 9. A fact to recheck in the public text

**A fact to recheck in the public text (NEW).** `SETUP.md` §3c says
*"GitHub never notifies you about your own PRs or issues."*; `LESSONS.md` §29 says
*"GitHub does not notify you about your own PRs or issues."* GitHub's notification settings offer email for
*"Your own updates, such as when you open, comment on, or close an issue or pull request"* ([notifications][gh-notif] F).
Whether that is off by default is `N/A·NOT SOURCED`. If an operator turns it on, every routine PR emails them too, which
would be another channel, and "never" is too strong.

## 10. Output kinds and the digest's manifest

**Output kinds (NEW):** `run-report`, `ledger-patch`, `ticket`, `digest`, `notifier`, one per row above; each first
module wraps a part that already runs (OQ 10a). The digest's manifest, in the fields that differ from §2.2's example;
it may fetch an open ticket's price (`routine_B.md` rule 4), so check 5 applies:

```json
{"id": "output.digest-weekly", "layer": "output", "kind": "digest", "provides": ["digest.weekly"],
 "requires": {"capabilities": ["chat", "http_fetch", "shell", "repo_write"]},
 "inputs":  [{"name": "bundle", "schema": "section:OutputBundle", "required": true}],
 "outputs": [{"name": "brief", "schema": "section:Digest", "required": true,
  "lane": 1, "human_merge": false, "privacy": "private"}],
 "reads": ["OPERATOR.md", "INPUTS/standard.md", "LEDGER/", "TESTS/RUN_*", "RUNNERS/routines.json"],
 "egress": ["<the allowlist's price hosts>"]}
```

<!-- link definitions used above -->
[cc-channels]: https://code.claude.com/docs/en/channels
[cc-cloudenv]: https://code.claude.com/docs/en/cloud-environments
[cc-desktop]: https://code.claude.com/docs/en/desktop
[cc-hooks]: https://code.claude.com/docs/en/hooks
[cc-mobile]: https://code.claude.com/docs/en/mobile
[cc-rc]: https://code.claude.com/docs/en/remote-control
[cc-routines]: https://code.claude.com/docs/en/routines
[curl-smtp]: https://everything.curl.dev/usingcurl/smtp.html
[gh-notif]: https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications
[gh-runner]: https://github.com/actions/runner-images/blob/main/images/ubuntu/Ubuntu2404-Readme.md
[gh-secrets]: https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
