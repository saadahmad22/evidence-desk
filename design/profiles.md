# Profiles: what is true today, the quick profile in full, the S job, the reading pass, costs, and the quick onboarding

Detail for the core's §1.6 ([../DESIGN.md §1.6 Profiles](../DESIGN.md#16-profiles-presets-over-the-layers-new-oq-13)) and the profile parts of §6.1-§6.2: the facts `quick` rests on, its limits explained, the S job step by step, the `quick` profile file, prerequisites, the illustrative cost arithmetic, the ten quick questions, the upgrade path, `quick`'s reading pass, and the refresh suggestion that ends every `quick` run's last report.
The rules are stated in the core; this file explains them (OQ 13a-13n, all chosen, in the core's §7.1).
Four chosen rows reach this file: 3 (sets are opt-in; with none chosen, DIC applies, always printed), 5a (which launch
sets `quick` can partly decide), 6b (Group D's investment-case question, `q15c`) and 8 (b) (what central's research is,
for 13g); each place they reach names its row.
Row 13b, chosen, sets what `quick` runs: the S job stays its numbers step, with no model, and NEW §9 adds one capped
reading pass, on the operator's own engine, over what central already holds for each name; §1-§8 name that row where it
reaches them (§2's limits, §4's file, §5's prerequisites, §6's cost, §7's Q9). Row 13 also ends every `quick` run's last
report with a suggestion to load the latest data, which code writes and which never starts the refresh (NEW §10, reached from
§3, §4, §6, §7 and §9). Under 15b (a), the R4 engine for the reading pass is central's Messages-API runner (§4, §5, §7,
§9).

## 1. What is true today (read, not assumed)

**What is true today (read, not assumed).**
- `scripts/sec_balance_sheet_screen.py` is deterministic: it reads SEC EDGAR, classifies every row of the latest
  balance sheet (`interest_bearing`, `review`, `excluded`, `debt`, the lease classes, `hybrid`, `subtotal`, `other`),
  sums them, reads the income statement's interest and revenue lines and the cover-page share count, and computes ratios
  against market value **only if a price or market value is passed in** (`--price`, `--market-value`). It never fetches
  a price. It decides nothing. It refuses to start without `SEC_USER_AGENT`. It lists `review` rows and `checks` for a
  reader to answer, and says a bank's or an insurer's output is *"a list of lines to read, not ... a screen"*. It covers
  SEC registrants only (the SEC ticker map; 10-Q, 10-K, 20-F, 40-F).
- `scripts/run_s.py` (the S job) turns the screen's rows into the tests of each chosen set with `criteria/evaluate.py`, and
  leaves a test open where a row, a price or a reading is missing.
- `modules/input/prices-monthly` makes a month-end price series, and its `quote_fetch.py` asks a quote service (US stocks
  only; not yet run on the live service).
- `verify_citations.py` and `traced_share.py` are deterministic; neither calls a model.
- `scripts/skill-evals/evalkit.py` records no token or cost figure today.
- `/onboard` is a Claude Code skill whose stated goal is *"full coverage, not a quick start"* (§1.5).
- Central holds no set-scoped finding today: `findings/` and `finding_check.py` are NEW (core §4.1; §8.3 step 6), and
  DIC's default track is built at §8.3 step 11. `PROMPTS/quick_read.md` and `scripts/run_quick_read.py` are built since (2026-12-23);
  the eval of `/quick-read` is not passed yet (`TODO.md` row 5).

So the honest shape of a ready-to-run start is: code pulls the balance-sheet numbers and applies the tests with no model;
part of a religious screen (what a company earns its revenue from, what it does) cannot be read by code, and is read by a
model whose sentences `scripts/business_reading.py` checks; and `quick`'s reading pass, which reads only what central holds, has nothing to read until
central holds a finding on a name, so it says so (`N/A·NOFINDING`, §2). What that gives at launch, and what it costs,
point by point: the core's §1.6, "What `quick` gives at launch, and what it costs".

## 2. What `quick` can NOT do, explained

**What `quick` can NOT do, stated plainly** (row 13b). This list is printed by `/onboard` and `quickstart.py` at the
profile question, and stored in the profile file's `cannot` field (below), so the operator hears it before choosing:
1. **No research.** The reading pass (§9) has no fetch, search or browser tool. It reads nothing beyond the S job's own
   SEC fetch and central's pinned findings and the facts they cite. So no weekly movers, no deep dives, no discovery, no
   backtest, no allocation, no trade tickets, no investment case, no brief. It reads and reasons over what the operator
   lists; the operator decides what to buy or sell.
2. **No reading where central holds none, and no full verdict on an operating company without a finding.** A name with
   no set-scoped finding under the chosen set reads NEW `N/A·NOFINDING` (central holds no finding on this name under this
   set), and `standard` is offered; `quick` never starts a research pass to fill the gap. Every set the design ships has
   an income test (B3) and an activity test (B7) that need someone to read what the company sells and does. Code cannot
   (one exception: interest income alone over the limit in a full year fails B3, and under it decides nothing):
   in the S report those blocks are `ACTIVITY-UNRESOLVED` (an existing `_CORE.md` §C1 status), so a name that passes
   every financial ratio still does not read `PASS` (`_CORE.md` §C2.1: *"`PASS` with `N/A` ratios is forbidden"*),
   unless its B3 and B7 values come from a finding under the chosen set and re-verify this run (OQ 13g, chosen (a):
   each value's quote re-found by `verify_citations.py`, exit 0; central's company research, under row 8 (b), is the
   per-company content of domain maps whose companies come from public registrant lists, never a fork's own records, and
   set-scoped findings carry exactly those sourced values). 13g's (b), not chosen, would only have reported a
   finding's verdict, dated, so that no operating company read `PASS` under `quick`.
3. **No market-value test until a price source exists.** DIC divides debt and interest-bearing assets by market cap, spot
   **and** 36-month average (§3.4). The screen never fetches a price, and no public script makes a month-end series
   (OQ 10b, chosen, builds one at §8.3 step 3b; its source is OQ 10b-ii, chosen: fixtures now, then one public source
   once its terms are read). Until that module reads a
   source, every market-value ratio under `quick` is `N/A·NOTOOL`, citing the run's
   `TOOLS` block line "no price module". A finding's market-value ratio is the contributor's, dated, never today's: the
   reading pass prints it as the finding's, and `finding_drift` marks that test not comparable (§9). What code can
   decide today is a test whose denominator is on the balance sheet (for example the cash-and-securities share of total
   assets, against DIC's illiquid floor B4: the screen decides it where the unsorted rows change nothing).
4. **No reading of a `review` line or a `checks` entry decided.** Each one the screen raises stays listed in the S report.
   The reading pass may explain one in plain words, but a verdict that rests on one stays `BORDERLINE` (`_CORE.md` §C2.5:
   hold, never add).
5. **US SEC registrants only.** Any other listing is `N/A·NOFILING` (unscreenable, so not passed); with no S numbers for
   such a name, `finding_drift` has nothing to compare a finding with. A bank's or an insurer's sheet is lines to read,
   not a screen (the script's own docstring).
6. **No logged-in or walled source**, no browser, no second model. Claude hooks run only in a reading pass whose engine
   is Claude Code (R2). The S job has git's pre-push wall only, and a CI job pushes from a runner where that hook is not
   installed, so the scope check after the push is the net (OQ 13c; the profile's own `git_hooks` requirement on a CI
   host is OQ 13c-ii).
7. **Certified funds only as the operator names them.** A fund is `PASS-CERTIFIED` only with a named certifying board
   (`/onboard` q.10 rule (i)); otherwise `UNRATED`.

Put shortly: `quick` is a deterministic **pre-screen and line listing** followed by one capped reading of what central
already holds, honest about every block it could not decide. It can say `PASS` for a company only once a finding under
the chosen set supplies the blocks code cannot read (OQ 13g) and, for a market-value test, the prices module (OQ 10b)
reads a source (OQ 10b-ii). So today's cheapest path to a `PASS` is `standard` (its reader, and its W run's model reading
a cited spot price as `PROMPTS/W_weekly.md` does): under DIC a name passes only where that run also sources the 36
month-end values DIC's average needs, else that test is `N/A·NOTOOL`, a hold, until a public price source's terms are read (10b-ii (a)); a set
whose tests sit on the balance sheet needs no price (OQ 13n; the core's design choices, row 13, say the same for a
newcomer); what `standard` costs is not yet measured, and `quick`'s reading becomes the cheaper path wherever central's
findings exist. Of the first launch sets (row 5a: 13 of the 47 screening sets, all enableable), `psx-meezan` (debt < 33% of total assets
from its November 2026 re-composition), `ftse-yasaar` and `sc-malaysia-sac` divide their debt and interest-bearing tests
by total assets, and `ojk-des` its debt test (≤ 45%), so `quick` can compute those ratios today; `dfm-shares` divides by
total assets too, but averages its borrowing and lending over the financial period, which one balance sheet does not give
(each value with its source:
[design/criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)). DIC, the set that
applies when none is chosen, divides by market cap, so under `quick` its two ratios stay `N/A·NOTOOL`.
Of the thirty-four the search before launch read ([more-sets.md](more-sets.md); all thirty-four ship), `tkbb-shares`, `nifty-tasis`,
`cmda-maldives`, `bbi-sase`, `almaqased`, `taurus-ethical`, `derayah-opportunistic`, `pex-alquds-islamic`,
`bse500-shariah` and `askimam` divide by total (or tangible) assets, `jo-iftaa-ase` by book equity, `iifa-oic`'s and
`hfc-palestine`'s B1-B3 have no denominator, and `secp-sgr`'s B1, B2 and B4 divide by total assets and its B3 by
revenue (its B4b, price against net liquid assets per share, needs the price), so `quick` can compute those ratios
today; `edge-alamin`'s B2b and its IPO branch's B1 divide by total assets too. `albilad-capital`, `egx33-shariah`,
`snb-capital`, `alinma-investment` and `derayah-saudi-equity` divide by the larger of total assets and a market value,
and `sec-srilanka`'s B1 does on one of `SECLK-Q14`'s two readings (its B2 by total assets alone), so `quick` can show a
`PASS` from the balance sheet but a `FAIL` needs the price; the held `ftse-idealratings` is the same case.
`darulifta-deoband` decides B1 only where its market-cap, total-assets and equity readings agree, so it needs the price
too. Every other new set divides by a market value, and needs the price.

## 3. The no-model-tokens numbers path (the S job), step by step

**The no-model-tokens numbers path (the S job), step by step.** The S job is `quick`'s numbers step (row 13b: it stays
code only); the reading pass (§9) follows it and never writes into its report.

| Step | What runs | Exists today? | Model tokens |
|---|---|---|---|
| 1 | read the tickers from `INPUTS/portfolio.md` (and `LEDGER/watchlist.md` if the operator asked) | the files exist; the reader is NEW, in `scripts/run_s.py` | none |
| 2 | `scripts/sec_balance_sheet_screen.py <tickers> --out-dir data/input.sec-screen/<date>/` | **exists** (needs `SEC_USER_AGENT`) | none |
| 3 | prices: `input.prices-monthly` (OQ 10b, chosen; §8.3 step 3b), deterministic, each close with its URL and date | **NEW**, not built; until it is built and reads a source (OQ 10b-ii), step 4 gets no price and market-value ratios are `N/A·NOTOOL` | none |
| 4 | NEW `scripts/screen_to_evidence.py`: each line the screen printed becomes an E-line (`tool=script module=input.sec-screen@<v> kind=filing access=public url=<R page> quote="<caption> <value as printed>"`), each ratio a `⟨CALC:Ea/Eb⟩` | NEW | none |
| 5 | NEW `criteria/evaluate.py` over the E-lines and the locked set package: per block, value, ratio, verdict or typed gap; combined status | NEW (§8.3 step 4), needs §3.1's line sub-classes | none |
| 6 | `verify_citations.py` on the E-lines' URL+quote pairs (filings are immutable, in its scope) | **exists**; exit codes are NEW (§2.4) | none |
| 7 | write `TESTS/RUN_S-<date>.md` (`TOOLS` block naming every script and version, the table with `as_of`, every typed gap, the `AUDIT` line; with no engine named at setup, the line `reading: not run (no engine)`, and then, since no reading file follows, the refresh suggestion as its last section, §10) and one `LEDGER/run_log.md` row; commit `S-<date>: …` | NEW renderer, over the existing report format | none |

"No tokens on numbers" also holds in `standard` and `full` (§1.2 sublayer 3: no model reads a number code can pull): there
a model reads the script's output and answers its `review` lines and `checks`, which costs tokens to read, not to
derive. In `quick`, the S job leaves them listed, and the reading pass may explain one but never decides one (§2, limit
4). The zero-model check, `s_zero_model_calls`, covers these seven steps only (core §6.3): the reading pass is measured
and capped instead (§9). If adding a seventh run letter (S) is a change to the contract, it goes through `ab-test` like
any prompt change; S has no prompt, so for it only the scope guard and the report template change, while the reading
pass's prompt, `PROMPTS/quick_read.md`, is a prompt under §5's prompt row (`ab-test`, its canary caught).

## 4. The profile file

**The profile file (NEW `profiles/<id>.json`, schema `schemas/profile.schema.json`, §2.2).** The `quick` one, in full
(row 13b: `tier` is the reading pass's engine tier, the S job carries `host_tier: R0`, and the NEW `read` block names the
engine, the prompt and the token cap):

```json
{
  "profile": "profile/1",
  "id": "quick",
  "version": "0.1.0",
  "summary": "A small program on your computer checks the companies you list against your screen's number limits. Then, if you want it, an AI reads once the notes this project already holds on each company.",
  "tier": "R2",
  "requires": {
        "capabilities": ["shell", "http_fetch", "repo_write", "git_hooks"],
    "drop_on_host": {"ci-schedule": {"capabilities": ["git_hooks"], "wall": "routine-scope-guard.yml"}},

    "keys": [{"env": "SEC_USER_AGENT", "required": true}]
  },
  "modules": [
    {"id": "input.sec-screen", "version": "^0.1.0"},
    {"id": "input.prices-monthly", "version": "^0.1.0", "optional": true, "until": "OQ 10b-ii"},
    {"id": "criteria.evaluate", "version": "^0.1.0"},
    {"id": "output.run-report", "version": "^0.1.0"},
    {"id": "output.notify-render", "version": "^0.1.0"}
  ],
  "sets": {"offer": "catalogue", "enable": "opt_in", "none_chosen": "dic-screen@0.1.0", "max": 1},
  "routines": [],
  "jobs": [{"letter": "S", "host": "manual | ci-schedule", "host_tier": "R0", "cron": "<operator's choice, UTC>",
            "modules": ["input.sec-screen", "input.prices-monthly", "criteria.evaluate", "output.run-report"],
            "writes_lane": 1}],
  "read": {"engine": "<named at Q9: reasoning.claude-code on a plan or a key, reasoning.messages-api (R4), or null>",
           "prompt": "PROMPTS/quick_read.md", "reasoning": "highest", "tools": ["read"],
           "track": "<the chosen set at its pinned version; dic-screen@0.1.0 when none is chosen>",
           "writes": "TESTS/RUN_S-<date>-read.md", "budget": {"read_tokens": null}},
  "onboarding": {"ask": ["profile", "q1", "q1b", "q2", "tz", "q6", "q7", "q8", "q10", "q26", "q27", "q30b", "q31", "q32"],
                 "accept_defaults": ["q2b", "q9", "q13", "q16"],
                 "not_asked": ["q3", "q4", "q5", "q6b", "q11", "q12", "q13b", "q13c", "q14", "q15", "q15b", "q15c", "q17",
                               "q18", "q19", "q20", "q21", "q22", "q23", "q24", "q25", "q26b", "q28", "q29", "q30"]},
  "notify": {"channel": "github-issue", "body": "summary", "events": ["s-report", "scope-violation"]},
  "cannot": ["it does no research: no web search, no written case for buying, no advice",
             "it does not say PASS unless those notes hold checked research on what the company does and on its forbidden income; where there is no note, the report says so",
             "the limits that need a share price stay unchecked until you add a file of prices",
             "a company close to a limit is explained to you, never decided for you",
             "only companies that file reports with the US regulator, the SEC",
             "it opens no web browser and asks no second AI; the automatic safety checks on the AI run only in Claude Code, Anthropic's own program",
             "a fund is accepted only when a board you can name has approved it"],
  "measured": null
}
```

`sets` (row 3: opt-in for every set, DIC when none is chosen): nothing is pre-filled; the operator picks one set from the
catalogue, or none; with none, `none_chosen` applies: `SETS:` reads
`dic-screen@0.1.0 (no set chosen: DIC applies, the default)`, and the line `no set chosen: DIC applies (the default)` is
printed in the quick path's summary and in every S report's header, never silently (the values `"prefill"` and
`"on_operator_yes"` are not valid). Any one chosen set counts as the choice, an ethical set included (row 3a, chosen
(a)); whether `quick` offers ethical bundles beside its one set is 13m (chosen (a): it keeps one set, the bundles
offered from `standard` up).

`requires.drop_on_host` (NEW, row 13c-ii, chosen (i)): on a `ci-schedule` host the S job's check
drops `git_hooks`, since a CI runner has no pre-push hook, and names `routine-scope-guard.yml` after the push as the
wall in its place; on any other host `git_hooks` is required. `tier`, `jobs` and `read` (row 13b). `tier` is the reading pass's engine tier: R2 on Claude Code (a plan or a key, §1.2),
or R4 on the Messages-API runner (§1.2 B). The S job carries its own `host_tier: R0` and lists only modules that need no `chat`,
which §2.2's profile check (3) enforces, so the S job can never call a model whatever the profile's tier. `read.engine`
is what Q9 names, a module id; its own manifest's `requires` is checked against the host that runs the pass (§1.2's
enable rule), never against the S job's host; `null` means the pass is skipped and every S report says
`reading: not run (no engine)`. `read.reasoning: "highest"` is mapped by the engine module to its own setting's name,
which is `N/A·NOT SOURCED` until read from that engine's docs. `read.tools` is the one read-only tool over the pass's own
inputs; the tool-list check of §8.3 step 5b refuses any other (the `no-research` mutant, a fetch tool in the task, must
be caught). `read.track` is the one set whose findings the pass reads. `read.budget.read_tokens` is the token cap per plan (core: `budget.read_tokens`; a plan holds up to four names with a finding, so a run's cap is that times its plans), `null` until §6.3's measurement sets it at §8.3 step 5b, before the profile ships, from the largest plan's use over at least three runs on a fixture of several plans, plus a 25% margin (a proposed figure, not a sourced value); a run in which any plan goes over it is `INCOMPLETE` (`quick_token_cap`). The Messages-API runner is central's own engine
module, `reasoning.messages-api`, marked `experimental` (§1.2 B; 15b (a)).
`measured` is the path of the latest `tokens.json` run (§6.3), or `null`; nothing else may state a figure. The refresh
suggestion (§10) has no field: every `quick` run's last report carries it, so no profile turns it off, and the token figures it
prints come from `tokens.json` too, or from the template's published baseline, or read `N/A·NOT MEASURED`. `standard`
and `full` have the same fields. Their `cannot` lists: `standard`, no discovery, backtest or allocation unless turned on,
no browser sources (`N/A·PAYWALL`), no second model, no knowledge map; `full`, no wall bypass, no order placement, no
self-scheduling, which no profile can do. The `quick` notifier above is §1.4's renderer, `output.notify-render`, on the
`github-issue` channel, posting the `s-report` event (row 16g, chosen (a)); a stopped S job posts nothing, and 16d's
alarm, chosen (a), stays off in a `quick` fork, so nothing reports the stop (core §1.4).

## 5. Prerequisites, and custom

**Before `quick` (prerequisites, read from `README.md` and `SETUP.md`).** A GitHub account with `gh` authenticated and
`python3` (`SETUP.md`'s opening "You need" line; the minimum Python version is `N/A·NOT SOURCED`: neither file states
one), git, and a private copy of the template (*Use this template → Private*, `SETUP.md` §1); `SEC_USER_AGENT` set to
*"<your name or organisation> <your contact email>"* (`SETUP.md`), so the operator's name and a contact email go to the
SEC with every request the screen makes; for a CI schedule, Actions enabled in the private copy, its minutes taken from
the operator's account allowance (OQ 13c). For the reading pass (NEW), an engine (§1.2): a Claude plan login in a
session, or a Console key on a host the operator controls (§1.2 A, its probe and its three caps), or the Messages-API
runner on a key (R4, `experimental`, §1.2 B); with none, the pass is skipped, and the S job runs alone.

**Custom.** Any change after the profile is chosen (a routine on, a set added) is recorded as an override in
`modules.lock.json`, and the profile line reads `custom (from <id>@<version>)`. The overrides are the record of what
differs from the preset, so an upgrade (§6.2) knows what the operator chose on purpose.

## 6. Cost on an API key (illustrative, NEW, OQ 13h and 15)

**Cost on an API key (illustrative, NEW, OQ 13h and 15).** On a key an operator pays per run, not a monthly fee. One who
runs only W and the weekly brief (routine B) pays only for those runs, and the cap makes the worst month a known number ([design/runtimes.md §3](runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a), A.3). Illustrative
arithmetic only: the token counts are invented; the prices are fetched ([pricing][api-pricing] F). One run with 200k
base input tokens, 100k 5-minute cache writes, 1.2M cache reads and 60k output costs, on Sonnet 5.5 (base $2, cache write
$2.50, cache hit $0.10, output $10 per MTok), `0.2×2 + 0.1×2.5 + 1.2×0.10 + 0.06×10` = **$1.37**. Haiku 5.5 is priced per request by prompt length, cache
reads and writes included (*"Each request is priced on its own"*, the same page). If every request is under 100k
input tokens ($0.10, $0.125, $0.01, $0.50) the same tokens cost **$0.07**; if every one is over ($0.50, $0.625, $0.05,
$2.50), `0.2×0.5 + 0.1×0.625 + 1.2×0.05 + 0.06×2.5` = **$0.37**. The invented run does not say how its 1.2M cache
reads split across requests, so the cut against Sonnet is somewhere between about 73% and 95%. Whether a cheaper model is honest enough for the
routines is untested, so a model change for a routine is treated as a prompt change (OQ 13h). A plan's monthly price is
`N/A·NOT SOURCED` here: no plan page was fetched. So what `standard` costs is unmeasured: on a plan, the plan's price
(not sourced here) and its usage limits; on a key, the caps the operator sets ([design/runtimes.md §3](runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a), A.3). This arithmetic never reaches an operator as a measured figure: what
they see comes from `tokens.json` (§6.3).

**What `quick` costs (row 13b).** The S job costs no model tokens (`s_zero_model_calls`). The reading pass costs what one
capped pass per four names costs on the operator's engine, at its highest reasoning setting: unmeasured, and no figure is
given here. Two things bound it: its inputs (one finding and its cited facts per name, the S lines and the operator's own
rows, with no fetch, so it cannot read further), and its cap per plan, `budget.read_tokens`, set from §6.3's measurement (the largest plan's use, plus a 25% margin). On a
key, A.3's dollar caps bind it too; on a plan, the plan's limits. A name with no finding costs no model tokens: code writes
its `N/A·NOFINDING` line and sends it to no task (§9). The refresh suggestion (§10) costs no model tokens either, since
code writes it; the refresh it offers is a research pass, whose approximate tokens it prints before the operator
chooses.

## 7. The quick onboarding, question by question (core §6.1)

**The quick onboarding (NEW, row 13e).** The `quick` profile's path asks ten questions. It writes the same files
`/onboard` writes, and every field it did not ask is written in one of two marked forms, never filled by inference:
- **accepted default**: a template default the operator accepted in one yes, written `<value> (template default,
  accepted <date>, quick profile)`; for example `READINGS:`'s shipped default and the `DETERMINATION HIERARCHY` the chosen
  set package carries;
- **not asked**: an operator fact for which no default exists (broker constraints, placement policy, mandate, philosophy,
  reviewer), written `TBD — not asked (quick profile <date>); asked on upgrade`. These are on the coverage list as "not
  asked", which is not a ✗ for `quick` (no `quick` job reads them) and is a ✗ for any profile whose routines do.

| # | Question | Writes | Why it cannot be defaulted |
|---|---|---|---|
| Q1 | Which profile? (the §1.6 table, each `cannot` list read out, and its measured weekly tokens from the latest `tokens.json`, or "not yet measured"; for `quick`, the reading pass's measured tokens) | `modules.lock.json` `profile`; `OPERATOR.md` § Environment `PROFILE:` | it is the operator's choice |
| Q2 | The name on commits | `git config` (no-reply email, as q.1) | a commit author is public the day the repo is |
| Q3 | The private repo's URL | `routines.json` `source`; q.1b's `.gitignore` deletion after `isPrivate` reads true | positions must never enter a public repo |
| Q4 | The operator's timezone | § Environment `TODAY`, `operator_timezone` | every date depends on it (Group 0) |
| Q5 | The operator's holdings: paste a CSV with fixed columns (ticker, shares, account, as-of date), or "none yet" | `INPUTS/portfolio.md` (`AS_OF` from the paste, never today) | only the operator has them; the runs have no broker access |
| Q6 | The screen, asked in the core's words (core §6.1): "Which screen should check your holdings? Pick one from the catalogue, or none: with none, the DIC screen applies (the default).", with 13n's note (what `quick` can and cannot decide under each set) and the answer read back | `INPUTS/standard.md` from the chosen package, `SETS:`; with none chosen, from DIC's package, `SETS:` reading `dic-screen@0.1.0 (no set chosen: DIC applies, the default)` | OQ 3 (row 3): sets are opt-in and none is pre-filled; an operator who chooses none gets DIC, printed, never silently |
| Q7 | For each fund in Q5: the certifier pre-read from `REFERENCE/`, confirm or correct | § Certified rows (q.10's rules (i)-(iv)) | `PASS-CERTIFIED` needs a named board |
| Q8 | Is `SEC_USER_AGENT` set where the S job runs? (value never written) | § Tooling `SEC_USER_AGENT:` | the screen refuses to start without it |
| Q9 | Where S runs (by hand, or on a CI schedule the operator sets up now: fire day and hour), and, under row 13b, which engine runs the reading pass: a Claude plan, an API key (Claude Code headless, or the Messages-API runner), or none (then the pass is skipped) | `routines.json` gains no routine; the NEW S workflow file and its cron printed for the operator to commit (OQ 13l, chosen (b): no session writes a workflow cron), or `platform: none`; the profile's `read.engine` in `modules.lock.json`; on a key, § Environment's `engine_auth:`, `api_key_from:` and `spend_caps:` (§1.2 A) | the operator owns the schedule and the engine; a run never makes either |
| Q10 | Leak patterns: seeded from Q2 and Q5, plus anything else that identifies the operator; then the sweep, adjudicated to CLEAN | `.leak-patterns`, with one `[exempt] file::pattern` line for each upstream `findings/` file that names a held or watched company (upstream-owned files only, from `git ls-tree upstream/main`, each read back to the operator), since a sync push is otherwise blocked by the fork's own sweep (core §4.2, Pulling); the first push only when CLEAN (Group J) | the push guard fails closed without it |

The ten map onto `/onboard`'s own numbering, which the profile file's `onboarding` lists use: Q1 is NEW; Q2 is q.1; Q3
is q.1b and q.2; Q4 is Group 0's timezone; Q5 is Group B's holdings paste (q.6); Q6 is q.7 and q.8, with q.9's
thresholds and q.13's hierarchy taken from the chosen package, or DIC's when none is chosen (so q.9 and q.13 are
accepted defaults; q.7's "No screen" text is not written under row 3); Q7 is q.10;
Q8 is q.30b; Q9 is q.26-q.27, its engine half being q.26's first branch, how the runs are paid for (OQ 15; on a key, the
key's name, the two caps and the probe, §6.1's Group H addition 2); Q10 is q.31-q.32. q.2b (`desk_name`, the short name)
is proposed from the repo basename and taken on a yes, as `/onboard` already does; q.16 keeps the shipped vendors. q.12
(the adjustment rule) is not asked: `quick` computes no purification, and the rule is written `TBD — not asked` until an
upgrade asks it. Group D's investment-case question (NEW, row 6b; listed here as `q15c` until the skill numbers it) is not
asked either, since `quick` makes no ticket, so `INVESTMENT CASE:` is written in the not-asked form (core §6.3's
`investment_case_setting`); an upgrade asks it. Q7 could be dropped for an operator with no funds, which makes nine.

Then: one S run by hand with the operator present (the smoke run's place), its report, ending with the refresh
suggestion (§10), read back to the operator, and the
coverage checklist with the "not asked" lines listed under their own heading. Where Q9 named an engine, the reading pass
follows the S run, under its cap; while central holds no finding on the operator's names, every name reads
`N/A·NOFINDING`, with `standard` offered, and the pass spends no model tokens (§9). Two ways to run it (OQ 13e): NEW
`scripts/quickstart.py`, a plain terminal questionnaire with no model, for an operator with no Claude Code at all, who
then gets the S report only (the reading pass needs an engine: Claude Code on a plan or a key, or the Messages-API runner,
§5); and
`/onboard quick`, the same ten questions inside Claude Code. Both save each answer as it is given, in a draft beside the
project and never in it, and ask only the rest when taken up again; a share count nobody knows is written `TBD`, and with no
private copy yet only the write waits. Both end with NEW `setup_check.py` (§6.3), which scores the
files, so the two cannot drift apart silently.

## 8. Profile branches: upgrade and downgrade (core §6.2)

These branches are added (NEW):
- **Profile (OQ 13).** Q1 comes before Group A. The profile sets which groups are asked (its `onboarding` lists); every
  other branch here still applies inside it (no browser, no scheduler, two sets). A `quick` operator who names two sets
  at Q6 is offered `standard` (multi-set needs the §3.7 policy question), or keeps one set.
- **Upgrade without starting over (OQ 13).** `/onboard --profile <new>` (and `quickstart.py --upgrade`, for `quick` to
  a future code-only profile) reads `modules.lock.json` and the files, then:
  1. skips Group 0b and the scaffold: an existing ledger is never re-copied from the templates, and every existing row
     and report stays as it is (the S reports and their readings included);
  2. asks only the questions in the new profile's `ask` list that the old profile left `not asked` or `accepted
     default`, and any whose answer is `TBD`; an operator-stated answer is shown back and kept unless the operator
     changes it;
  3. turns the new profile's routines on through `/routines` at the Then step, operator present (the S job may stay on:
     it is cheap and its reports are Lane 1);
  4. records the move in `modules.lock.json` (`profile`, and an override line for anything the operator kept from the
     old profile);
  5. runs the new profile's smoke run (for `standard`, one manual W, non-compounding, as today).
- **Downgrade (OQ 13).** The reverse: the routines the smaller profile lacks are disabled through `/routines`, operator
  present; no file is deleted; the ledger keeps its history; the coverage list says which outputs stop.

## 9. The reading pass (NEW)

**The reading pass (NEW, row 13b; the core's rule: §1.6).** It is the one model step in `quick`: a small, capped amount
of the operator's own engine, at its highest reasoning setting, spent reading what central already holds on each name
(its finding under the chosen set, DIC's track by default) rather than researching it. It runs after the S job's commit,
in order:

| Step | What runs | Exists today? | Model tokens |
|---|---|---|---|
| 1 | NEW `scripts/run_quick_read.py` reads the S report just committed (`TESTS/RUN_S-<date>.md`): the names, each one's E-lines, ratios and status | NEW | none |
| 2 | for each name, central's set-scoped finding under `read.track` at its pinned version (`findings/<set-id>@<version>/<company-key>/<as_of>.json`, core §4.1), with the facts it cites; a name with none gets the line `N/A·NOFINDING` and no model task, whatever another set's track holds (DIC applies only when no set is chosen, core row 3) | NEW (`findings/` is §8.3 step 6; DIC's track step 11) | none |
| 3 | `finding_drift`: code compares today's S numbers with the finding's values, test by test: the same, moved (both values printed), or not comparable (a market-value test with no price module, or a name with no S numbers) | NEW | none |
| 4 | names with a finding are grouped four per `section:ResearchPlan` (§1.2's limit); each plan holds only the S lines for those names, their findings and cited facts, `finding_drift`, and the operator's own rows for them (`INPUTS/portfolio.md`, `LEDGER/watchlist.md`), which reach the operator's own engine and nothing else | NEW | none |
| 5 | the engine runs `PROMPTS/quick_read.md` on each plan, at its highest reasoning setting, with `read.tools` only (one read-only tool over that plan's inputs: no fetch, search, browser, shell or write), under `budget.read_tokens` for each plan | NEW | **yes: the only model step in `quick`** |
| 6 | each plan's tokens are read from its result's `modelUsage` (it counts subagents, §6.3): a plan over `budget.read_tokens` makes the run `INCOMPLETE`, and its readings are not committed as complete (`quick_token_cap`); on a key, A.3's three caps bind as for any headless run | NEW | none |
| 7 | write `TESTS/RUN_S-<date>-read.md` beside the S report, never into it, and commit it under the S job's scope (Lane 1) | NEW | none |
| 8 | code ends that file with the refresh suggestion (§10), its last section | NEW | none |

**What one reading holds** (the prompt's order, per name): the finding's verdict under its set, the set's id and version,
and the finding's date (its filings' `as_of`); whether today's numbers still agree with it (step 3's result, never the
model's own arithmetic); the case for and against buying as the finding states it; and, in closed forms (since 2026-12-23: free
prose let through verdicts and figures no word list held), each undecided test and what the finding says of it, the test nearest its
limit and by how much, what each side of the case rests on, which later filing would change the finding, and what the operator's
row prints. The engine chooses which fact fills a slot, never the words around it, and `scripts/reading_check.py` refuses any other
line. Every line carries its tag: the finding's id, or `⟨LEDGER⟩` for the operator's own rows. A number that is in none of the inputs has nowhere to come from: the task has no tool to fetch
one.

**What it is not.** It is never a ticket, a ledger decision or the fork's verdict. The fork's own status per name is
`criteria/evaluate.py`'s, on this run's numbers and the finding's values that re-verify this run (13g); where the finding's
verdict and the fork's differ, both print, the fork's governing. An invented example: central's finding on `EX-CO3`
under `dic-screen@0.1.0` reads `PASS`, debt at 24% of market cap and interest income at 1.2% of revenue, each with its
filing's quote. Under `quick` today the S job has no price, so DIC's market-cap tests are `N/A·NOTOOL` and `finding_drift`
marks them not comparable, while the interest-income line re-verifies. The reading prints the finding's `PASS` with its
date, the drift, the two cases, and the engine's note on the book; the fork's status is `N/A·NOTOOL`, a hold, and that is
the line that governs. Under a set whose tests sit on total assets (`psx-meezan`, say), the same finding's values could
all re-verify, and the fork's status could then be `PASS` (13g, 13n).

**Where it runs** (13c): wherever the operator's engine runs, after the S job's commit. On a plan, by hand: the operator opens an
interactive Claude Code session in the fork and runs NEW `/quick-read`, which reads the plans `run_quick_read.py` wrote
and runs each as one task with `read.tools` only (a session never starts §1.2 A's launcher or a child `claude`); headless on a key from the operator's own scheduler, through §1.2 A's launcher, under its probe and three caps
([design/runtimes.md §3](runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a)); or the Messages-API runner (R4, `experimental`, §1.2 B; [design/runtimes.md §5](runtimes.md#5-b-a-runner-on-the-messages-api-directly-r4-new-oq-15b-and-what-ships)). A
scheduled cloud run of it on a plan would be a new routine entry, a contract change through `ab-test`, and is not designed
here. With no engine named at setup it never runs, and the S report says `reading: not run (no engine)`.

**Where the findings come from** (core §1.6). One default track ships: DIC-scoped findings, `dic-screen@<version>`, on the
companies central's domain-level maps hold, built at §8.3 step 11. Other tracks grow as contributors add findings under
other sets, each through a `new-info` PR and `finding_check.py` (core §5's set-scoped finding row; its schema is row 8c,
chosen: (i)(a), (ii)(a), (iii)(b)). The pass reads only `read.track` and never carries one set's verdict to another. A
finding, once merged, is kept with its date when a newer one on the same company and set supersedes it, as its own dated
file, and a track is per set version, a bump carrying a finding only where code recomputes its verdict unchanged (8c
(iii)(b); 11a-ii (iii)(a), chosen). Today central holds none, so every name reads `N/A·NOFINDING`, with `standard`
offered.

**Its tests** (§8.3 step 5b; [design/modules.md §9](modules.md#9-every-build-step-and-its-test-in-full-core-83)), on
invented findings for `EX-` companies: `PROMPTS/quick_read.md` through `ab-test`, its canary caught; `finding_drift`'s
self-test on fixture findings (same, moved, not comparable); `quick_token_cap` with its mutant (a run with a plan over the cap reported
complete); and the `no-research` mutant (a fetch tool in the pass's task), which the tool-list check must catch; and the refresh suggestion's check and its three mutants (§10). The onboarding
cases that run it are in [design/onboarding-eval.md §2](onboarding-eval.md#2-the-eval-in-full-core-63).

## 10. The refresh suggestion (NEW, row 13)

**The refresh suggestion (NEW, row 13; the core's rule: §1.6).** Every `quick` run's last report ends with an offer to load the
latest data: its last section, the run's last report being
the reading file (§9), or the S report when no reading pass ran (`reading: not run (no engine)`, §3). It is written by
code, never by the model, since its figures are numbers (core §1.0), in order:

| Step | What runs | Exists today? | Model tokens |
|---|---|---|---|
| 1 | the script that writes the run's last report (`run_quick_read.py`, or `run_s.py` when no pass ran) reads, for each name, the newest filing date among the S job's E-lines and the `as_of` of central's finding under `read.track`, or that there is none | NEW | none |
| 2 | it lists the companies whose finding is older than the newest filing the S job saw, and those with no finding (`N/A·NOFINDING`); a name with no S numbers (`N/A·NOFILING`, limit 5) has no filing to compare, so it is listed only when it has no finding | NEW | none |
| 3 | it reads the approximate token cost of the refresh: per company, the measured tokens per name of the research pass it offers, from the fork's own `tokens.json` runs of that pass (core §6.3; none in a fork that has only run `quick`), else from the template's published baseline (central's own `tokens.json` runs of that pass, which `README.md`'s profile table reads), else `N/A·NOT MEASURED`, which is what it reads until central has measured that pass; in total, that figure times the companies listed; each figure printed with its source | NEW (`tokens.py`, §8.3 step 5b) | none |
| 4 | it writes the section, from the template below, as the report's last, committed with the report (Lane 1) | NEW | none |

The section, on invented names (the token lines in their three forms; one of them is printed):

```
## Load the latest data?
These names' findings are older than the newest filing this run saw, or there is none:
- EX-CO3: finding dic-screen@0.1.0 of <finding as_of>; newest filing seen <filing date>
- EX-CO12: no finding under dic-screen@0.1.0 (N/A·NOFINDING)
Refreshing them means the research pass `standard` makes, on these names; no command runs it in a quick fork,
so taking it up means moving to `standard` (not built yet: TODO.md row 5).
Pros: the newer filings read; the verdict on current numbers; a finding that can be contributed back (core §5).
Cons: model tokens on the operator's own engine; time; a research pass instead of a reading.
Approximate tokens: about <n> per company, about <n × m> in total for the m names listed (this fork's tokens.json,
                 <k> runs, latest <date>)
                 or: about <n> per company, about <n × m> in total for the m names listed (the template's
                 published baseline, <date>)
                 or: N/A·NOT MEASURED (no measured run in this fork, and no published baseline)
Nothing has been run: the operator chooses whether to refresh.
```

When every name's finding is as new as the newest filing the S job saw, the section is one line: `Load the latest
data? Every finding is as new as the newest filing this run saw.` So every `quick` run's last report ends with it.

**What it never does.** It never runs the refresh: it starts no pass, task or fetch, and the operator chooses. The pass
it offers is the research pass `standard` makes for a name with no finding (limit 2, §2), on the listed companies. No
command runs that pass inside a `quick` fork (not designed), so taking it up today means moving to `standard`
(`/onboard --profile standard`, §8). It adds no model tokens and no number a model wrote; its token figures are labelled approximate, and none is
typed (core §6.3: tokens are measured, never typed).

**Its check** (§8.3 step 5b; [design/modules.md §9](modules.md#9-every-build-step-and-its-test-in-full-core-83)), on
invented findings for `EX-` companies, in the four profile cases (core §6.3) and the whole-system check's fixture fork:
each `quick` run's last report ends with the section; its names are exactly the fixture's stale and missing ones; its pros and
cons are there; each token figure names one of the three sources, and matches a `tokens.json` row or the published
baseline when it names one. Its three mutants are caught: `refresh-dropped` (the section left out), `refresh-unsourced`
(a token figure with no `tokens.json` row or baseline behind it) and `refresh-runs-itself` (the suggestion starts the
pass: the engine stub's log shows a task or a fetch).

<!-- link definitions used above -->
[api-pricing]: https://platform.claude.com/docs/en/about-claude/pricing
