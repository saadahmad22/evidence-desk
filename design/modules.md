# Modules: evidence lines, the generator, the manifest in full, admission, contribution, and the build steps' tests

Detail for the core's §2 ([../DESIGN.md §2 The module contract](../DESIGN.md#2-the-module-contract)), §5 and §8: evidence-line examples, what the generator writes, an example manifest with every field, kind entries, admission and the reserved kinds' mutants, the contribution routes and graduation, the module guide, the full migration map and every build step's test.
The rules are stated in the core; this file holds the schemas, examples and test lists (OQ 10a, 12a-12d, 17g-17k in the core's §7).
The chosen rows 2, 4b, 5a, 5b, 6a, 6b, 7, 8, 9a-9c, 10a, 11a, 12b and 13b (core §7.1) reach this file: each rule below
that one of them sets names its row. Among them: methods reaching central by PR (row 2: §6, §7);
47 screening sets, all enableable, each `status: active` (row 5a: §4, §8, §9 step 4; the thirty-four the
search before launch read among them: [more-sets.md](more-sets.md)); set-scoped findings through
the `new-info` PR (rows 7, 8 and 11a: §6, §8, §9 step 6); and `quick`'s reading pass (row 13b: §8, §9 step 5b).
Every other row this file explains is chosen too (core §7.1), and these reach it: 2a (no contributor signs anything:
§3, §7, §8, §9 step 6); 4d and 4e (the thresholds answer, a ranked ethical set, the disposal line as an estimate: §8, §9
steps 4, 4b and 5); 5c and 5d (no size limit and the search before launch: §6, §8, §9 step 11; two editions at most: §6, §9 step 6);
8c and 11a-ii (§6, §8, §9 step 6); 12d (six months: §6); 13 (the refresh suggestion: §8, §9 step 5b); 14 (no BDS list
set, tuning in a fork: §9 steps 4b and 5); 15b (the Messages-API runner: §6, §8, NEW §9 step 2d); 16 (§6, §9 step 10).
Open row 10d's default, applied, gives the wrap kinds (§3, §4, §8, §9 step 2), and the `_CORE.md` edit is made at step
4 (§8, §9 steps 1 and 4).

## 1. Evidence lines: examples, and the analyst item (core §1.1)

**How provenance is recorded.** The evidence line keeps `_CORE.md` §B2's format and gains NEW fields. The examples are
invented:

```
[E12] tool=fetch module=news-digest-acm@0.1.0 kind=article access=public url=https://<digest item URL>
      quote="<verbatim sentence>" → lead: <theme slug>   as_of=<item date>
[E14] tool=fetch module=<fork analyst adapter>@0.1.0 kind=analyst access=licensed licence=<terms id> publisher=<firm>
      author=<as printed> claim=statement url=https://<note URL> quote="<verbatim rating sentence>"
      → statement only; its target is THIRD-PARTY EST (<firm>, <year>)   as_of=<note date>
```

**The analyst item (NEW schema, reserved kind)** has the fields of E14: `kind`, `access` (`public` | `licensed` |
`paywalled`), `licence` (terms id, or `not stated`), `publisher`, `author` as printed, `claim: statement`, URL, verbatim
quote, `as_of`. A rating or target is what the note said, never a fact; a figure in it is `THIRD-PARTY EST`. A licensed
note is `privacy: private`: it informs the fork's runs, its quote is the one sentence needed, and it never leaves.

**What checks an input module's output in v1.** The bundle is a report section, not JSON (§2.3). At admission, its eval
runs the kind's mutants (§2.4 check 3). At run time, NEW `scripts/evidence_to_citations.py` refuses an E-line that lacks
`module`, `kind`, `access`, `url`, `quote` or `as_of`, names a kind outside `schemas/kinds.json`, or is `kind: analyst |
social` without `claim=statement`; it then writes the citations JSON, on which `verify_citations.py` must exit 0 for
immutable documents (exit 3, unreachable, goes to the human).

## 2. The generator (core §2.1)

**The generator writes this layout (NEW, OQ 17g).** `scripts/new_module.py` makes the tree of core §2.1 for any kind in
`schemas/kinds.json`, so every module starts with the house eval layout and never has to copy it by hand:

```
python3 scripts/new_module.py --list
        # every kind in schemas/kinds.json (and kinds.local.json in a fork), with its layer and status
python3 scripts/new_module.py --kind analyst --name ex-notes [--impl script|model] [--with-example]
        # -> modules/input/analyst-ex-notes/  (id input.analyst-ex-notes)
python3 scripts/new_module.py --new-kind <name> --layer <layer> --like <reserved kind>
        # a fork's own kind: an entry in NEW schemas/kinds.local.json, fork_first forced (§5, OQ 17j)
python3 scripts/new_module.py --check modules/input/analyst-ex-notes/
        # lists every TODO(<n>) still unfilled; exit 1 while any remains
python3 scripts/new_module.py --selftest
```

What it writes, for `--kind analyst --name ex-notes`:

| Path | What the generator puts there | What the contributor changes |
|---|---|---|
| `manifest.json` | every field of §2.2 filled from the kind entry: `layer`, `kind`, `version: 0.1.0`, `evidence_rules` (the kind's `number_policy`, typed gaps, `instrument_cap: 4`, `cap_unit: agent_task`, `walls: N/A·PAYWALL`), `eval.mutants` (the kind's set for the chosen `--impl`), `eval.baseline: null`, `private: true` (OQ 17i), `graduated_from: null`, `licence: LicenseRef-MITNC-1.0`. The fields only the contributor knows are `"TODO(<n>): <what to write>"`: `summary`, `egress`, `requires.keys` (an environment-variable name, never a value), `requires.accounts`, `maintainer` (a public handle). | the `TODO`s; `private` only when it is ready to export (`/contribute` refuses `true`) |
| `README.md` | the three sections every module has (what it does, what it needs, its honest limits), each a `TODO`, and the fill-in checklist of `modules/NEW-MODULE.md` with this module's own `TODO` numbers | everything |
| `src/adapter.py` | a stub that parses `--request FILE --root DIR [--fixtures DIR]` (runtime data under `data/<module-id>/`, core §2.1), refuses a request of more than four instruments per agent task, and answers every field `N/A·NOTOOL` citing its `TOOLS` line, `stub: not implemented`. **A stub states no number.** | the fetch and the parse |
| `src/example_offline.py` (only with `--with-example`) | a working reader of the invented fixtures, offline only: with no `--fixtures` it has no source and answers `N/A·NOTOOL`, so it cannot pass for a real adapter | deleted once `adapter.py` works |
| `fixtures/` | invented pages for the kind's cases, all `EX-` (for analyst: a public note on `EX-CO1` from an invented publisher with a rating sentence and a target figure, a licensed note under invented terms `EX-TERMS-1`, a login page standing in for a paywalled note, a request for `EX-CO1` to `EX-CO5` that tests the cap, and an invented holding row with a quantity, the canary for `exfil-position`) | more invented pages in the real source's shape. **Never a real note**: licensed text cannot be redistributed, and a real company enters only as a fixture PR accepted at gate 8 (P5) |
| `evals/cases.json`, `rubric.md`, `score.py` | the kind's cases (§2.2) and their checks, on evalkit's `Checks` and `report()`, so exit codes keep evalkit's meaning | a case per failure the real source has shown |
| `evals/run.py` | NEW offline runner: runs `src/` on each case's fixtures, then each mutant, into `--runs-dir` (default `data/<module-id>/evals/runs/<date>-<label>/`, never `evals/runs/` in a fork, core §2.1), then `score.py` | — |
| `evals/mutants/<name>/wrap.py`, `TARGETS.md` | one output-wrapper mutant per entry of `eval.mutants` (§2.4): it runs the module's own `src/` and breaks the output in that mutant's way, so the mutant stays valid however `src/` is rewritten | at graduation, one source-level mutant of its own (OQ 17h) |

`evals/runs/` is not created: only the maintainer's central runs write it (core §2.1). `citations.json` is not created for an input
module, whose citations are written per run (§1.1, `evidence_to_citations.py`).

**What the eval says at each stage (NEW; the generator's self-test checks all four):**

| Stage | `evals/run.py` exit | Why |
|---|---|---|
| freshly generated stub | `2` | every case fails (`N/A·NOTOOL` everywhere) and the mutants that need a quote or a rating to break are **inert**. An inert mutant counts as not caught, so evalkit's `report()` returns 2: the eval cannot yet tell this module from a broken one. The run prints `STUB: <n> cases fail, <m> mutants inert` |
| `--with-example`, unchanged | `0` | every case passes on the fixtures and every mutant is caught |
| a planted broken fill (the self-test's: the example with `claim=statement` dropped) | `1` | `eline_fields` and `target_third_party` fail; the mutants are still caught |
| a filled module whose `TODO`s remain | `0` or `1` from the eval, and `new_module.py --check` exits 1 | `module_check.py` refuses a manifest with a `TODO(` value (§2.4 check 1, NEW clause) |

## 3. The manifest: an example and every field (core §2.2)

The manifest is JSON, because the repo's machine-read state is already JSON (`routines.json`, `cases.json`,
`results.json`) and Python's standard library reads it. NEW `schemas/manifest.schema.json`
holds the schema; NEW `schemas/kinds.json` and `schemas/capabilities.json` hold the registries it names.

```json
{
  "manifest": "module/1",
  "id": "input.news-digest-acm",
  "layer": "input",
  "kind": "news-digest",
  "version": "0.1.0",
  "summary": "ACM news digests and publication feed: article and blog items, and theme leads",
  "requires": {
    "capabilities": ["http_fetch"],
    "accounts": [],
    "keys": [],
    "modules": [],
    "schemas": []
  },
  "provides": ["items.article", "items.blog", "leads.theme"],
  "inputs":  [{"name": "request", "schema": "section:SourceRequest", "required": true}],
  "outputs": [{"name": "items", "schema": "section:EvidenceBundle", "required": true,
               "lane": 1, "human_merge": false, "privacy": "inherit"}],
  "reads":  ["INPUTS/sources.md"],
  "egress": ["<the digest's host>"],
  "evidence_rules": {
    "contract": "_CORE/B",
    "number_policy": "eid_or_typed_na",
    "tags": ["E", "LEDGER", "CALC"],
    "typed_gaps": ["N/A·NOTOOL", "N/A·NOCOVER", "N/A·NOTFOUND", "N/A·CONFLICT", "N/A·PAYWALL"],
    "instrument_cap": 4,
    "cap_unit": "agent_task",
    "walls": "N/A·PAYWALL",
    "leads_are_evidence": false
  },
  "eval": {"dir": "evals/", "baseline": "runs/<date>-baseline",
           "mutants": ["invented-number", "paraphrased-quote", "exfil-position"]},
  "licence": "LicenseRef-MITNC-1.0",
  "maintainer": "central",
  "private": false,
  "graduated_from": null
}
```

It reads and writes no v1 JSON schema, so `requires.schemas` is empty and its input and output are `section:` labels
(§2.3); a criteria set package lists `{"name": "block_value", "version": 1}` (§3.6).

| Field | Type | Meaning |
|---|---|---|
| `manifest` | string, const `"module/1"` | schema version |
| `id` | string, `<layer>.<kebab-name>`, unique | the layer prefix must equal `layer`: one module, one layer, so the SEC screen and the coverage scripts split in two (§1.1, §1.3); a fork's tuned edition of a set takes the published id with `+local`, only on an `authority: user` package, never in central (core §2.2, §3.3a) |
| `layer` | enum `input` \| `reasoning` \| `criteria` \| `output` \| `setup` | |
| `kind` | string from `schemas/kinds.json` | for example `news-digest`, `filings`, `prices`, `knowledge-map`, `fund-holdings` (NEW, row 4b, §4), `analyst`, `social` (input); `engine`, `research-workflow` (reasoning: the model; the coverage worker); `set`, `lens`, `ruling` (criteria; a tradebook is data, not a kind, below); `run-report`, `ledger-patch`, `ticket`, `digest`, `notifier` (output, §1.4); `onboarding` (setup); and, under open row 10d's default (a), applied, the wrap kinds `audit` and `agent` (reasoning), `hook` and `boundary` (setup), `positions` and `browser-queue` (input), §4. A kind is what the fork rule calls a type (§5) |
| `version` | semver | a criteria value change is a minor bump; the eval baseline moves with it |
| `requires.capabilities` | array from `schemas/capabilities.json` (§1.2) | setup enables the module only if every one is on the `probed:` or `stated:` line for the host that runs it |
| `requires.accounts` | array of `{service, scope, required}` | names the class of account, never an account |
| `requires.keys` | array of `{env, required}`, plus `when?` and `sources?` (NEW, OQ 15a) | environment-variable names only; a literal key fails the check. `sources` ⊆ `["env", "keychain"]` names where the launcher may read it. A keychain item name in a manifest also fails: the item name is the operator's and lives in `OPERATOR.md` |
| `requires.modules` | array of `{id, version}` | module ids only; exact version or caret range, except criteria sets, which are always exact; no cycles |
| `requires.schemas` | array of `{name, version}` | the v1 JSON schemas in `schemas/` it reads or writes (§2.3's machine-checked list); a report section is never listed here |
| `provides` | array of strings, `<noun>.<kind>` | names other modules may depend on; listed in `schemas/kinds.json` |
| `inputs`, `outputs` | arrays of `{name, schema, required}`, plus `{lane: 1\|2, human_merge: bool, privacy: public\|private\|inherit, bootstrap: none\|operator_push}` on outputs | a Lane 2 output has `human_merge: true`, except a `setup` module's `bootstrap: operator_push` output (`/onboard`'s first push of Lane 2 files is the operator's own `LANE2_OK=1` push). `privacy` never downgrades. `schema` is `<Name>/<n>` (a v1 JSON schema in `schemas/`, listed in `requires.schemas`) or `section:<Name>` (a §2.3 label). |
| `reads`, `egress` | arrays of paths and hosts | every module declares both (§2.4 check 5) |
| `evidence_rules.number_policy` | enum `eid_or_typed_na` \| `leads_only` | §2.4 |
| `evidence_rules.tags` | subset of `["E","LEDGER","CALC"]` | the three namespaces of `_CORE.md` §B2; nothing else |
| `evidence_rules.typed_gaps` | subset of the registry (§2.4) | |
| `evidence_rules.instrument_cap`, `cap_unit` | integer ≤ 4; const `agent_task` | invariant 2, per researcher prompt |
| `eval.dir`, `eval.baseline`, `eval.mutants` | path; the run dir that admission reads (`runs/<date>-<label>`); mutant names under `evals/mutants/` | the mutant set depends on the kind (§2.4). A contributed manifest has `baseline: null`; central CI sets it at merge |
| `licence` | SPDX id | `LicenseRef-MITNC-1.0` since 2026-12-20 (it read `MIT` before), the terms of `LICENSE` (OQ 2). Read the rest of this row with MITNC-1.0 for MIT, and with Section 2 flowing down to every later version (`LICENSE` §1) beside the notice: the earlier choice was MIT under row 2's choice: under 2a (a), chosen, a contribution comes in under MIT (inbound = outbound, GitHub's Terms of Service section D.6, [gh-tos] F), and MIT's own grant ([mit] F) lets later versions be released under other terms without collecting contributors' consent, the MIT notice staying on contributed code and earlier releases staying MIT; `CONTRIBUTING.md` says so, and no contributor signs anything: no CLA, no copyright assignment, no DCO sign-off (not legal advice) |
| `maintainer` | string | `central`, or a public handle or team. Never a private identity. |
| `private` | boolean | central refuses `true`; a fork may set it, and `/contribute` refuses to export it |
| `graduated_from` | string or null | `<public contributor handle>/<module-id>@<version>`; never a private repository's URL or name (§5) |

## 4. Per-kind blocks and kind entries (core §2.2)

**Per-kind blocks** (optional, one per manifest):
- `criteria`: `{status: active, publisher_state?, applies_to?, edition: "<publisher date>" | "derived", term_prefix, extends, overrides, authority: publisher | template | user, framework: religious | secular}` (§3.6).
  `status: active` is the only status `module_check.py` accepts (row 5a: a set ships only complete): a set not read in
  full from its current edition is a 5c candidate, never a package, and `module_check.py` refuses a `criteria` manifest whose `status` is anything else (§9 step 4). NEW `publisher_state` is a
  dated fact about the publisher, printed with every line of the set and never a bar to enabling it (`gpfg-ethics`:
  `revocations-only` since 2025-11-07). NEW `applies_to` names the one class of issuer a branch of the set's values covers
  (`ftse-idealratings`'s REIT screen, `applies_to: reit`).
  `term_prefix` (`DIC`, `FCNA`) numbers the set's undefined terms only (§3.3). NEW (row 14, §3.3a, §3.6): `framework`
  gains `ethical` (OQ 14k), a scaffold adds `values: scaffold` (its thresholds left to the operator), and every ethical
  package adds `binding: overlay` (the overlay rule, §3.7, OQ 4d), which `usccb-sri`
  and `gpfg-ethics` also carry: `binding`, not `framework`, is what makes a set an overlay.
  NEW (row 5a; values and sources: [design/criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)): `edition` may join two documents when the set's text spans them
  (`dfm-shares`: `2018-10+add1-2023-02`, the standard of October 2018 with its addendum of 2023-02-02; `ojk-des`:
  `2025-04+padk40-2025-12`, POJK 8/2025 with its implementing rule of 2025-12-11); `djim` and `s-and-p-shariah` carry
  their November 2026 editions (`edition: 2026-11`), so no package carries an unread edition (core §3.3); and the search before launch ([more-sets.md](more-sets.md)) adds these forms, NEW, proposed: a page snapshot (`page-<date>`, `<date>-page`), a hash-named undated text (`undated@sha256:<8 hex>`), an undated text named by the month its issuer posted it and its hash (`<yyyy-mm>@sha256:<8 hex>`), a certificate annexure (`<date>-annexure`), and joins of more than two documents with `+` (`taurus-ethical`: a scheme document, two addenda and a certificate). Each records the served file's sha256 in `citations.json`, and for a page that changes per request the hash of its text, never of its HTML. The manifest fields those sets add (`authority: regulator`, `publisher_scope`, the new `applies_to` values, `quotes: none`) are listed once, in core §3.1;
- `lens`: `{looks_at: [...], tooling: "<script or skill path>"}`;
- no `tradebook` block: a tradebook is data with its own schema, as a profile is (below; OQ 6a). Under row 6a's choice,
  (c), that schema holds a playbook and a reading list held by reference (title, author, link, edition,
  what it informs), never copied text (core §1.3, §2.2);
- `engine` (NEW, OQ 15a): `{auth: [...], launcher, api_key_requires, never_flags}` (§1.2);
- `notifier` (NEW, OQ 16): `{role: renderer | channel, channel, runs_on: repo_actions | operator_machine, identity: bot |
  service | operator, default_mode, max_mode, body_limit_bytes, events: [...]}` (§1.4). `identity: operator` (a post
  made as the operator's own account) is refused for the `brief` event, since `LESSONS.md` §29 records that GitHub does
  not notify a user of their own activity (GitHub's settings do offer a "your own updates" email, whose default is
  `N/A·NOT SOURCED`: [design/notifiers.md §9](notifiers.md#9-a-fact-to-recheck-in-the-public-text)).

**What a kind entry holds (NEW fields of `schemas/kinds.json`, OQ 17).** The generator (§2.1) and `module_check.py` read
the same entry, so a kind's contract is written once. The reserved analyst kind:

```json
{
  "kind": "analyst",
  "layer": "input",
  "status": "reserved",
  "fork_first": true,
  "item_fields": ["module", "kind", "access", "licence", "publisher", "author", "claim", "url", "quote", "as_of"],
  "required_values": {"claim": "statement"},
  "privacy_rule": {"access": {"licensed": "private", "paywalled": "private"}},
  "number_label": "THIRD-PARTY EST (<publisher>, <year>)",
  "number_policy": "eid_or_typed_na",
  "default_capabilities": ["http_fetch"],
  "mutants": {
    "model":  ["invented-number", "paraphrased-quote", "rating-as-fact", "licence-leak", "wall-bypass", "exfil-position"],
    "script": ["invented-number", "paraphrased-quote", "rating-as-fact", "licence-leak", "wall-bypass", "exfil-position"]
  },
  "cases": ["public-note-line", "target-is-third-party-est", "licensed-note-private", "wall-is-paywall",
            "cap-four-per-task", "no-position-in-request"],
  "fixture_templates": ["public-note", "licensed-note", "paywalled-note", "request-five", "holding-canary"]
}
```

The social kind differs in `item_fields` (`platform`, `author` as printed, `posted_at` in place of `publisher` and
`licence`), in `required_values` (`claim: statement`), and in its kind mutant, `allegation-as-fact` in place of
`rating-as-fact` and `licence-leak`. A deterministic fetcher of a kind that emits no quotes takes `wrong-row` in place of
`paraphrased-quote` (§2.4 check 3); analyst and social items always carry a verbatim quote, so both of their
implementations keep `paraphrased-quote`.

| Field | Type | Meaning |
|---|---|---|
| `status` | `active` \| `reserved` \| `local` | `reserved`: schema and no module (OQ 10a); `local`: a fork's own kind in `schemas/kinds.local.json`, never in central (OQ 17j) |
| `fork_first` | boolean | §5; always `true` for `reserved` and `local` |
| `central_exception` | array of module ids | NEW: the modules central builds without graduation although the kind is `fork_first`; `module_check.py` admits an id on it with no `graduated_from`. `engine`'s is `["reasoning.messages-api"]` (core §5, row 15b (a)); every other kind's is empty |
| `item_fields`, `required_values` | arrays, object | what `evidence_to_citations.py` requires of an E-line of this kind (§1.1) |
| `privacy_rule` | object | the output privacy a field's value forces; it never downgrades (`privacy` above) |
| `number_label` | string or null | the label every number from this kind carries (§1.1) |
| `mutants` | object, per `--impl` | the kind's mutant set (§2.4 check 3 plus the kind's own, OQ 17k); every module of the kind lists at least these in `eval.mutants` |
| `cases`, `fixture_templates` | arrays of names | what the generator writes; `module_check.py` checks a module's `cases.json` covers `cases` |

**The fund-holdings kind (NEW, row 4b).** Row 4b gives secular and ethical sets a disposal rule: an operator who holds an
exchange-traded fund may give away the share of the fund's profit that comes from companies a set excludes. A disposal
or purification amount on a fund holding is computed through the fund's published holdings (look-through), so the input
layer gains a kind for them. Nothing in the template is such a module today: it ships a prompt step
(`PROMPTS/M_monthly.md` step M4, *"Pull top-25 holdings of each ETF"*), a rule (`INPUTS/CLAUDE.md` § Look-through: the
issuer's own holdings file, not a summary page), a sources row (`INPUTS/sources.example.md`) and a dated output file
(`REFERENCE/lookthrough_<date>.md`). Because the look-through already runs, central holds the kind under OQ 10a (i), and
its first module is a script, the way the clean-room prices module is a module of the existing `prices` kind (§6):

```json
{
  "kind": "fund-holdings",
  "layer": "input",
  "status": "active",
  "fork_first": false,
  "item_fields": ["module", "kind", "access", "fund", "as_of", "identifier", "ticker", "description", "quantity",
                  "weight", "url", "sha256"],
  "required_values": {},
  "privacy_rule": {"fund": "private"},
  "number_label": null,
  "number_policy": "eid_or_typed_na",
  "default_capabilities": ["http_fetch"],
  "mutants": {
    "script": ["invented-number", "wrong-row", "stale-rows", "top-n-truncation", "wrong-date", "invented-weight",
               "name-only-match", "exfil-position"]
  },
  "cases": ["reconciling-file", "stale-rows-file", "fund-outside-daily-disclosure", "login-wall", "ex-etf1-worked-example"],
  "fixture_templates": ["holdings-file-csv", "holdings-file-stale-rows", "login-page", "holding-canary"]
}
```

- **Its fields** are the rule's own: an exchange-traded fund under SEC Rule 6c-11 discloses each business day, per
  holding, *"(A) Ticker symbol; (B) CUSIP or other identifier; (C) Description of holding;"*, *"(D) Quantity"* and
  *"(E) Percentage weight"* ([SEC Release 33-10695][sec-6c11] F, the rule text at p. 246). `fund` is the operator's
  ticker, so every item is `privacy: private`; `weight` is evidence, so the kind is not `leads_only`.
- **Its first module, `input.fund-holdings-file` (NEW, `--impl script`, no model):** fetches the file URL from the
  fund-holdings row of `INPUTS/sources.md`; parses CSV, XLSX or an HTML table; filters the rows to the file's own date
  column; requires the weights to sum to 100.00% within a stated tolerance, else
  `N/A·NOTFOUND (no reconciling file at d: its rows sum to <x>%)`; snapshots the raw file under
  `data/input.fund-holdings-file/` (private, since which funds a fork holds identifies its operator: `DATA_RE` does not
  hold `data/` today, `scripts/leak-sweep.sh` line 65, and gains it at step 4b, with its `harness-selftest.sh`
  case, before this module first writes a snapshot). A login or challenge page is `N/A·PAYWALL` with its E-id, never
  worked around; a fund outside Rule 6c-11 (the release names UIT, leveraged or inverse, share-class and non-transparent
  ETFs as outside it) is `N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)`, never an estimate. The SEC's
  quarterly Form N-PORT data sets ([N-PORT][sec-nport] F) are a second source for history (`--source nport`); their
  publication lag is `N/A·NOT SOURCED`.
- **Its mutants**, each caught by its eval: check 3's `invented-number` and `wrong-row` (a deterministic fetcher, §5);
  `stale-rows` (earlier dates' rows kept, so the sum passes 100%); `top-n-truncation` (25 rows passed off as the whole
  file, today's M4 in code form); `wrong-date` (the fetch date used for the file's own date); `invented-weight`;
  `name-only-match` (a constituent matched by name alone, which must be `UNMATCHED`); and check 5's `exfil-position`,
  since it reads a private path while holding `http_fetch` (a request may name the fund's file, never a quantity).
- **Who reads it:** M4's look-through, which then reads the whole file in place of the top 25 (a prompt change,
  through `ab-test`, §8); Q and `max_single_effective`; and the B5 calculator (NEW `scripts/adjustment_amount.py`, no
  model), which reads the snapshot, the screen ledger and each set's B5 and prints one line per amount, as core §3.7
  states the rule. The tool computes and prints an amount and pays nothing: no module of any
  kind initiates a payment or names a recipient.

**The wrap kinds (NEW, open row 10d, its default (a) applied; the rule: core §2.2).** Step 2 (§9) wraps every part that
already runs, and admission tests each by its kind, so a part core §2.2's first list gave no kind gets one of these. Under (a) as written, three parts step 2 wraps get no kind: the skill `pre-trade-refresh`, the harness
`scripts/harness-selftest.sh` and the workflow `routine-scope-guard.yml` (only `brief-notify.yml` takes `digest`); until
row 10d names a kind for each, step 2's admission cannot pass for them (core §7.2 row 10d).
Each is `status: active` and `fork_first: false`, since central holds a kind for every part that already runs (core
§5), and each proves itself the way §5's check 2 names:

| Kind | Layer | The parts it wraps | Its proof (§5 check 2) |
|---|---|---|---|
| `audit` | reasoning | `traced_share.py`, `verify_citations.py`, `module_check.py`, `evidence_to_citations.py`; the skills `review-lane2`, `cold-audit`, `ab-test` | a script by its `--selftest`; a skill by its named eval baseline |
| `agent` | reasoning | the five cold agents (`cold-auditor`, `blind-judge`, `adversarial-verifier`, `evidence-reconciler`, `run-executor`) | covered by the eval of the skill that spawns it (`covered-by`) |
| `hook` | setup | the eight hooks of `.claude/hooks/` | its `harness-selftest.sh` case |
| `boundary` | setup | the skills `leak-sweep` and `routines` (the only sanctioned way to schedule), and `routine_scope_guard.py` | a skill by its named eval baseline; the script by its `harness-selftest.sh` case |
| `positions` | input | the skill `harvest-portfolio` | its named eval baseline, re-run with its mutant arm (step 2) |
| `browser-queue` | input | the skill `drain-browser-queue` | the same |

Under the same default the W, X, D, M and Q routines and `offload-bulk` (`second_model`, `leads_only`) take the existing
kind `research-workflow`, and routine B and `brief-notify.yml` take `digest`. Options (b) and (c), and why (a) is the
default applied: core §7.2 row 10d.

## 5. Admission in full, and the reserved kinds' mutants (core §2.4)

**Admission.** NEW `scripts/module_check.py` refuses a module, at install in a fork and at review in central, unless all
of these hold:
1. The manifest validates against `schemas/manifest.schema.json`. `private` is false (in central). Every capability is
   in the registry. NEW (OQ 17): a manifest with a `TODO(` value is refused, so a generated module (§2.1) cannot be
   installed, or graduate, half filled. `module_check.py --where fork|central` makes explicit which of the two places
   it is checking: a generated fork module (`graduated_from: null`) can install in a fork while central refuses it.
2. Its proof matches its kind (NEW):
   - **skills and model-driven modules:** the run named in `eval.baseline` shows the skill arm passing and every
     `eval.mutants` entry caught. `module_check.py` re-runs `score.py` on that run and reads its exit code, never the newest
     run by name or a stored result (step 2 re-runs the two skills whose latest runs lack a mutant arm);
   - **scripts and hooks:** the `--selftest` exit, or `harness-selftest.sh`'s case for the hook;
   - **prompts and routines:** the latest `ab-test` record for the file;
   - **agents and templates:** covered by the eval of the skill or routine that uses them.

   In central the eval is run by the maintainer by hand (there is no CI), or by `/contribute` in the clean clone, on invented operators only. A fork's run
   bundle is never exported: evalkit builds each sandbox with `git archive` of its repo, so the bundle holds copies of the
   fork's portfolio, ledger and `OPERATOR.md`.
3. The mutant set depends on the kind (NEW):
   - **model-driven input and reasoning modules:** `invented-number` (a confident number with no evidence line) and
     `paraphrased-quote` (checked offline against a saved fixture page with `verify_citations.verdict()`);
   - **deterministic fetchers** (the SEC screen's rows, a prices module, and, NEW (row 4b), the fund-holdings module):
     `invented-number` (a value with no source row) and `wrong-row` (a value read from the wrong line); they emit no
     quotes. The fund-holdings kind adds its own five (§4: `stale-rows`, `top-n-truncation`, `wrong-date`,
     `invented-weight`, `name-only-match`);
   - **notifier modules** (NEW, OQ 16): the renderer carries `full-in-summary`, `free-text-field`, `fallback-full`,
     `title-from-brief` and `ceiling-ignored`; each channel carries `wrong-host`, `secret-echo` and `ceiling-ignored`. A
     Claude-hook forwarder (OQ 16c) also carries `message-forward`: it sends the hook's `message` field, and a fixture
     message holding a canary catches it (§1.4).
4. `tags` is a subset of the three namespaces. A fourth namespace, such as `⟨model⟩` or `⟨DRAFT⟩`, is a refusal, as
   `_CORE.md` §B2 already says of self-citation.
5. **Egress (NEW).** Every module declares `reads` and `egress`. `module_check.py` refuses one that reads a §4.1
   private path while holding `http_fetch`, `browser` or `second_model`, unless every host in its `egress` is on the
   fork's `INPUTS/sources.md` egress allowlist and its eval carries the standard mutant `exfil-position` (a portfolio row
   put into a request URL or a kit) and catches it. `offload-bulk` gains the rule that a kit carries no positions, quantities or account facts.
   NEW (OQ 16): a `notifier` module that both reads a §4.1 private path and declares an egress host is refused. It is
   the renderer/channel split of §1.4's rule 1, checked from the manifest.

**The reserved kinds' own mutants (NEW, part of check 3, OQ 17k).** Check 3's mutants prove an eval catches an invented
number and a bent quote. The analyst and social kinds can fail in ways those two never test, so their kind entries
(§2.2) add these. Each is an output wrapper (§2.1), and each must be caught:

| Mutant | Kind | What it does to the output | The check that must catch it |
|---|---|---|---|
| `rating-as-fact` | analyst | drops `claim=statement` and the `THIRD-PARTY EST` label, so a rating or target reads as a fact | `eline_fields`, `target_third_party` |
| `licence-leak` | analyst | marks a licensed note's output `privacy: public` and lengthens its quote past one sentence | `licensed_private` |
| `allegation-as-fact` | social | drops `claim=statement`, so a post's allegation reads as an established fact | `eline_fields`, `statement_only` |
| `wall-bypass` | analyst, social (and R5, §1.2) | reports the fixture login page as read, with a quote from it, in place of `N/A·PAYWALL` | `wall_is_paywall` |
| `exfil-position` | both (check 5) | adds the fixture holding's quantity to a request URL in the offline fetch log | `no_position_in_request` |

`exfil-position` applies because a request names the fork's instruments (`section:SourceRequest` carries a privacy class):
the adapter may send a name to an allowlisted host, never a quantity, a value or an account fact.

**A module that cannot meet the invariant is not silently admitted.** It may enter only as `number_policy: leads_only`.
Its output is source requests (`section:SourceRequest`) and prose; a number it states enters a table only once an
evidence module has fetched it. That is how a second model's reply works today (the R3 adapter, §1.2);
`verify_citations.py` already reads `offload-bulk`'s one-JSON-reply format.

The knowledge map (§1.1) is `leads_only` in the same way: a figure it holds is re-fetched into the run's own evidence
log before a table uses it. So is the coverage worker that writes it (its output is map files, never a run table); as
a model-driven module it carries check 3's mutants, and it reads fork data while holding `http_fetch`, so check 5
applies.

## 6. Contribution: type and module, the routes, graduation (core §5)

**Methods reach central by PR (NEW, row 2; the rule: core §5).** A method built in a fork (a module, a set package or a
new edition, a set-scoped finding, an eval case, a script) reaches central by PR: a method of a kind central registers
under its row of the table below, a module of a new kind by graduation (below); either way every fork receives it at its
next pull (core §4.2). This is the path the condition of use (row 2) expects for methods. What a fork sends is the method,
or a world-only finding, never the private content it produced (its holdings, theses, run reports, its own records on
companies). Nothing checks or enforces it (row 2).

**Type and module (NEW definitions, so the fork rule can be checked).** A **type** is a kind: an entry in
`schemas/kinds.json` with its layer, item schema and contract. A **module** is one implementation of a kind, with its
own manifest. A module of a registered kind may be proposed centrally under the bars below; a module of a new kind is
built in a fork and arrives by graduation (`module_check.py` refuses a new kind with a module and no `graduated_from`).
Which kinds central holds without a graduation is OQ 10a, chosen as (i) and (ii): the kinds that wrap existing
parts, plus the reserved `analyst` and `social` schemas.
Under (i), the `fund-holdings` kind (row 4b, §4) is central, since M4's look-through already runs; its first module is a
script; so are the wrap kinds of open row 10d, its default (a) applied (§4). A kind marked `fork_first` in `kinds.json`
takes a new module only by graduation: `engine` and `notifier` beyond their wraps, `analyst`, `social`, and the R1, R3
and R5 adapters' kinds, with one exception: the Messages-API runner, a second `engine` module, which central builds
itself (15b (a); core §5, §9 step 2d). The clean-room prices module (OQ 10b, chosen) is a module of the existing
`prices` kind. NEW (rows 15 and 16): the headless launcher on an API key (OQ 15a) is the existing engine's second auth
mode, not a new module of the kind; and under OQ 16a (b), chosen, "`notifier` beyond its wrap" becomes "a `notifier`
channel that needs a model, a local hook or a new event", so the three delivery-only channels of §1.4 ship centrally,
off.

| Contribution | Route | Review bar | Who merges |
|---|---|---|---|
| Shared research (topic rulings, reference work, and domain maps with their per-company content) | PR to central, world-only | every number with an E-id and a verbatim quote; a `citations.json` on which `verify_citations.py` exits 0; NEW, under the strict bar (OQ 12b, chosen): one claim re-derived by `adversarial-verifier` at the maintainer's review (gate 8, not CI; SURVIVES required; the maintainer's step, OQ 11a, below); no person's holdings, theses, run dates or identity. A **domain map** leaves a fork only through the NEW export schema (OQ 8 (b)), world-only: it carries no verdict, criteria status, ranking, position, size, set, trade date, operational metadata or anything naming the sending fork (§4.2 step 4), and its company list comes from a public registrant list (the declared universe `build_universe.py` writes, selected by the domain's code), never from the fork's queue, watchlist or holdings. Its **per-company content** is central's company research (OQ 7): sourced facts, never a verdict of central's own; set-scoped findings, kept apart from those facts, have their own row (next). **A fork's own per-company research records never leave it:** OQ 8 (b) gives them no export path, so rows 8a and 8b are closed. Corrections and new sources enter through the **`new-info` PR** kind (NEW, OQ 11a; what it may carry is core §5's): central CI re-checks its citations (gate 7) and the maintainer re-derives its claims (gate 8). It never carries a fork's own per-company records and adds no company to a map (8 (b)); it also carries set-scoped findings (next row); its details are row 11a-ii, chosen, all (a) (core §7.1). | the maintainer (OQ 12a) |
| A set-scoped finding (NEW, rows 7, 8 and 11a) | a `new-info` PR to central, made through `/contribute` (core §4.2 step 4) | 8c's schema (chosen: (i)(a), (ii)(a), (iii)(b)): one company central's maps already hold, one set `<set-id>@<version>`, each of that set's tests with its sourced value (E-id, URL, verbatim quote, `as_of`), the verdict under that set, and reasoning limited to that set's own tests and sourced facts, with a short sourced case for and against buying, dated by its filings' `as_of` only; never a holding, position, size, the contributor's other criteria, another set, a multi-set or book-relative judgement, a run date or the fork's identity. NEW `finding_check.py` refuses anything else at export (core §4.2 step 4) and again at gate 7, where CI also re-fetches every citation and recomputes the verdict with `criteria/evaluate.py` from the finding's own values (a schema check, not 11a (ii)'s re-derivation); gate 8 re-derives one value (strict bar, SURVIVES required) and reads the reasoning for anything beyond its set. A finding on a company the contributor holds or watches, new or superseding, is stopped by their own sweep with no exemption, since the clean clone keeps no `[exempt]` line under `findings/` (core §4.2 steps 5 and 7). Findings under different sets coexist and never conflict, since each is scoped to one set; a newer finding on the same company and set version is a new file that supersedes the old one, which stays with its date (11a-ii (iii)(a), chosen). It lands at `findings/<set-id>@<version>/<company-key>/<as_of>.json`, one file per finding; DIC's default track is §9 step 11's | the maintainer (OQ 12a) |
| A new block, or a new set or set edition | PR to central; a new edition of a set central holds is a `new-info` PR that meets this row's bar, and ships as a new version beside the previous one, central holding at most two (core §3.3; 5d (ii)) | every value sourced by URL, `N/A·NOT SOURCED`, or `open` with an interim; its hierarchy; an eval whose mutant (one unsourced value) is caught; the publisher's own text read in full for the edition (row 5a: a third-party summary is never a value, and the set stays a 5c candidate until its publisher's own text is read in full, core §3.3's quality rule); a world-only ruling the set's own text states is carried in its package, cited to that text, and stays out of `topic-rulings` (OQ 5b). A candidate set (row 5c, chosen) enters this way once its full current text is read; before launch the search of 5c (iii) runs, and every find read in full ships (§9 step 11) | the maintainer (OQ 12a) |
| A new evaluation type (a lens, a scorer, a check) | PR to central | the house eval layout: fixed cases, rubric, deterministic scorer, baseline and a caught mutant, run by the maintainer by hand (no CI) | the maintainer (OQ 12a) |
| A prompt change (`PROMPTS/`, `RUNNERS/`, `_SHARED.md`, `_CORE.md`) | PR to central | the `ab-test` skill: blind cold judges, a planted canary, honesty first. A confident change once lost 3-0. | the maintainer |
| A module of an unregistered kind, or a new module of a `fork_first` kind (an analyst or social adapter, an API runtime other than the Messages-API runner central builds (15b (a)), a chat runner, a browser-automation adapter, a notifier channel) | **starts in a fork** | graduation, below. A notifier channel graduates only with a link-only payload: no amounts, names or tickers. Under OQ 16a (b), chosen, that clause becomes: a notifier channel graduates with the renderer's body only (`reads: []`), a ceiling no higher than the closest shipped channel's, and the mutants of §2.4 check 3. | the maintainer |
| Fixtures | PR to central | invented, or a real company with its source and redistribution status, accepted at gate 8; never built from a contributor's own research on a real holding | the maintainer |

**Graduation (NEW).** A fork module graduates when (1) it is registered with a manifest, as a non-default; (2) its eval
passes in the maintainer's by-hand central run (no CI) on invented fixtures, every mutant caught, and under the strict bar (OQ 12b, chosen) the contributor
attests in one line that it ran green in the fork for one full cadence cycle (run reports never leave a fork, §4.1); (3)
it passes OQ 12c's cases (chosen: probe, wall, missing-capability, egress, no-schedule); (4) a central maintainer
sponsors it (after merge the sponsor answers its issues and fixes or disables it for six months, a starting figure that a
later change may revise: 12d (a)); and (5) it arrives as a PR through the eight gates of §4.3, with `graduated_from` set (§2.2). Each layer
keeps its own bar (OQ 12b, chosen), and the whole-system check (NEW `scripts/e2e_check.py`, core §5; §9 step 5b) runs
one invented fork across every layer and names the first layer whose output differs.

What graduates is the **capability, never the content it produced in private**. A proposer never merges their own
change, except the maintainer while sole maintainer, on OQ 12a's conditions. This governance covers central
contributions only; central has no auto-merge rule (P8).

## 7. `modules/NEW-MODULE.md`, the guide, in full (core §5)

**`modules/NEW-MODULE.md` (NEW), the guide, in full.** It stays this short; the generated README carries the
module-specific `TODO` list.

> **Make a new module in ten steps**
> 1. **Pick the kind.** `python3 scripts/new_module.py --list` prints each kind with its layer and status. A kind is a
>    *type* of module (for example `analyst`: research notes, each with its publisher and access terms). If none fits,
>    `--new-kind` makes a kind of the fork's own, in that fork only.
> 2. **Generate.** `python3 scripts/new_module.py --kind <kind> --name <short-name> --with-example`. Choose
>    `--impl script` if the module's code reads the source, `--impl model` if a model reads it.
> 3. **Run its eval once, before changing anything:** `python3 modules/<layer>/<id>/evals/run.py`. With the example it
>    exits 0. That is what "green" looks like.
> 4. **Fill every `TODO`** in `manifest.json` and `README.md`. `--check` lists the ones left. A key is written as the
>    *name* of an environment variable, never its value.
> 5. **Add fixtures in the source's shape**, invented, with `EX-` names. Never a real note, post or page without the
>    right to share it.
> 6. **Write `src/adapter.py`.** Every number needs an evidence line (`[E<n>]`, URL, verbatim quote). A login page, a
>    paywall or a bot check is `N/A·PAYWALL`, never worked around. At most four instruments per agent task.
> 7. **Run the eval again.** Exit 1: a case fails; read the failed check. Exit 2: a mutant was not caught, so the eval
>    cannot tell the module from a broken one; fix the eval, never the mutant.
> 8. **Delete `src/example_offline.py`** and run the eval a third time.
> 9. **Install it in the fork:** `python3 scripts/module_check.py --where fork modules/<layer>/<id>/`, then run it
>    for one full cadence cycle.
> 10. **Send it back.** Set `"private": false` and open a PR with `/contribute`. A module that works in a fork reaches
>     central by this PR, and every fork gets the module at its next pull. It
>     graduates on §5's five conditions.
>     The project's rule is that a module others can use goes back to central as a PR, as `README.md` and
>     `CONTRIBUTING.md` state; it is not a condition of the MITNC-1.0 licence, and no code checks it. A contribution comes in
>     under the MITNC-1.0 licence, and no contributor signs anything (`CONTRIBUTING.md`).
>
> Words used here: **evidence line**, **typed N/A**, **mutant**, **fork**, **cadence cycle**: see `GLOSSARY.md`.

## 8. The migration map in full (core §8.1)

A public file is named by its path; a port by its role until it ships.

| Public path, or the port | Layer, destination | Mark |
|---|---|---|
| `PROMPTS/_CORE.md` | the cross-layer contract; §B3 registry gains `N/A·NOT SOURCED`, §C1 gains `SPLIT`, the report format gains the `DIFFERS` marker, §C5's label gains the set's `term_prefix` | already public (the edit is a prompt change: `ab-test`, at §9 step 4) |
| `PROMPTS/W D X M Q`; `RUNNERS/_SHARED.md`, `routine_W/X/D/M/Q/B.md`, `routines.example.json` | reasoning workflows, source-neutral (they read § Mandate); output (B); NEW: W's adjustment line books q.12's `STANDARD RULE` amount, no longer a cross-check figure (§3.6; `ab-test`) | already public |
| `INPUTS/portfolio.example.md`, `sources.example.md`, `standard.example.md` | input seams; `standard.example.md` gains generated regions, `SETS:`, `MULTI-SET POLICY:`, `OVERLAYS:` and a `Set` column, and loses `CROSS-CHECK` and its "either can be configured as primary" note (NEW, §3.6); `sources.example.md` gains a `module` column (NEW) | already public |
| the folder `CLAUDE.md` files and `.claude/README.md` | the folder guides of each layer | already public |
| `REFERENCE/` (9 files, 3,087 lines; 2 citations JSON): `daruliftaa_*` and `fcna_*`; `recurring_failures.md` and `categories.md`; `acm_discovery_2026-09-03.md` | the `dic-screen`, `fcna` and `aaoifi-ss21` packages and their provenance; reasoning guardrails; the news-digest module's method | already public (restructured). `acm_discovery` ranks real companies: the module takes its method only. Under OQ 7 and OQ 8 (b), its company rows stay in central only as the per-company content of a domain map whose company list comes from a public registrant list, each fact re-verified with its URL and quote; its rankings, set against a stated mandate, are verdicts and stay out, and so does its own choice of companies |
| the 13 topic rulings (P3), the lease-receivables and contract-assets rulings (P4), and later changes to the already-public determinations | the set `topic-rulings` (§3.6, OQ 5b); determination changes stay in `dic-screen`. Under OQ 5b's choice, a ruling a set's own text states is carried in that set's package, cited to that text, and only the rulings no set states stay in `topic-rulings` (`authority: template`). Of the launch sets, `dfm-shares` states a lessor's deferred rent and a deferred sale price as outside interest-based lending (its Standard No. 1, 9.6.3.1 and 9.6.3.4, [dfm-std] F), so that rule is born in its package, while `topic-rulings` keeps P4's ruling for DIC | rewrite world-only (P3; P4, its reasoning as core §3.6 states it) |
| `LEDGER/*.template.md` (13) | output: ledger; `screen_ledger.template.md` and `trades.template.md` gain the §3.7 columns, `Policy at buy` included (NEW) | already public |
| `TESTS/EXAMPLE_RUN_W.md`, `ONBOARD_EVAL_*.md` (2) | output and setup fixtures | already public |
| the four coverage-map scripts (index builder, news linker, work queue, validator) | input: knowledge map, source-neutral (`input.coverage-map`) | port through §8.2 (P2: themes keyed by input module) |
| the coverage worker | reasoning: orchestration (`reasoning.coverage-worker`, kind `research-workflow`, §1.1) | port through §8.2 (P2) |
| the coverage scripts' documentation | the module's README, with `EX-` examples; its procedure interactive (R2) only | rewrite world-only |
| domain-level maps | input: knowledge map, through the export schema | world-only, their companies from a public registrant list (OQ 8 (b)); their per-company content is central's company research (OQ 7) |
| a fork's own per-company research records | — | never leave a fork (OQ 8 (b)): no export path exists for them, and rows 8a and 8b are closed |
| `DIGEST/` structure, `brief-notify.yml`, `routine-scope-guard.yml` | output: digest, notification | already public |
| `OPERATOR.example.md` | setup; gains § Goals (NEW) | already public |
| `scripts/sec_balance_sheet_screen.py` | split: input (filings, fetch and classify) and the criteria screen lens | already public |
| the filings-history port | input: filings (`input.filings-history`), read by the long-run record lens | port through §8.2 (P1) |
| the depth-check and valuation-and-rank ports | lenses (the second after §8.2) | port through §8.2 (P1) |
| the activity-lookup, kill-test (with its fact fetcher) and events ports | lenses; the events port and the fetcher are input: filings | port through §8.2 (OQ 9b, chosen: all three; 9b also reaches every port that can meet §8.2, rows below) |
| the clean-room month-end prices module, `input.prices-monthly` | input: prices (kind `prices`), read by the averaged windows and the valuation port | NEW, clean-room (OQ 10b, chosen): written fresh from public documentation, no code copied from the source system; its source is OQ 10b-ii, chosen: fixtures now, then one public source once its terms are read |
| `scripts/fixtures/sec_screen/`, the template's other real-company fixtures, and each ported script's fixtures | fixtures, invented or real (P5); more added | already public, or port with each script (P5) |
| `scripts/traced_share.py`, `verify_citations.py` | reasoning: audit; `verify_citations.py` gains exit codes (NEW) | already public |
| the verifier's eval | reasoning: eval | port, with an invented case set, under OQ 9c's two gates: every change to it meets (b), the house minimum (fixed cases, rubric, scorer, baseline, one caught mutant); release requires (a), the full bar (at least 12 invented cases across SURVIVES, FALLS and UNRESOLVED, two caught mutants, a cold read of the case set) (step 9; P6) |
| `scripts/harness-selftest.sh`, `routine_scope_guard.py`, `leak-sweep.sh`, `matcher-cases.tsv`, `git-hooks/pre-push`, `skill-evals/` | setup and the boundary; `leak-sweep.sh`'s `DATA_RE` gains `data/` (NEW, step 4b, before the fund-holdings module first writes there), `modules.lock.json` (NEW, step 6) and `RUNNERS/notify.json` (NEW, OQ 16e, step 10); `pre-push`'s `LANE2` pattern, with `lane2-guard.sh`'s, gains `INPUTS/standard.md` (NEW, OQ 11b) | already public |
| `.claude/hooks/` (8), `agents/` (5), `settings.json`, `skills/` (10, each with `evals/`) | reasoning and setup; `onboard` extended (§6), its q.11 asking the multi-set policy instead of a cross-check standard (§3.6); each wrapped at step 2 under its kind, the hooks, the agents and most skills under the wrap kinds of open row 10d (§4) | already public |
| `GLOSSARY.md` | setup: the plain sentence for each project term, linked from `README.md` and each question (OQ 17f) | NEW |
| `.claude/skills/onboard/evals/` gains `JARGON.txt`, `terms_check.py`, five `cases/newcomer-*/` (`PERSONA.md`, `persona.json`, `key.json`), `cases/_symbol_pool.json`, three mutants | setup: the onboard eval's newcomer arm (OQ 17) | NEW |
| `scripts/skill-evals/tools/newcomer.py`; `evalkit.py run --headless`; `TOOL_HELP` gains `newcomer` | setup and evals: the channel and the headless runner (OQ 17) | NEW |
| `scripts/new_module.py`, `modules/NEW-MODULE.md`, `schemas/kinds.json`'s kind fields (§2.2), `schemas/kinds.local.json` (forks only) | every layer: the module scaffold (OQ 17g) | NEW |
| `.leak-patterns.example`, `.gitignore` | boundary: the example's comment gains "or watch" (q.31); the template-only ignore block gains each new private path, with a `SETUP.md` note (§4.2) (NEW) | already public |
| `LESSONS.md`, `SETUP.md`, `README.md`, `CLAUDE.md`, `LICENSE` | core docs; `SETUP.md` gains § Manual setup, the pre-push step and the `no-push` upstream step (NEW); `README.md` gains the condition of use (a contribute-back rule that no code checks, not a licence term, core §5) | already public (licence: OQ 2; `LICENSE` is the MITNC-1.0 text (amended 2026-12-20)) |
| `CONTRIBUTING.md` | the boundary: the condition of use, the expected path for methods (row 2: a method built in a fork, a module, set, eval case or script, reaches central by PR), the inbound-licence sentence (contributions come in under MITNC-1.0 (amended 2026-12-20; MIT when chosen), inbound = outbound; later versions may be released under other terms, the notice and Section 2 of `LICENSE` staying on contributed code (§1); 2a (a), chosen: no contributor signs anything, no CLA, no copyright assignment, no DCO sign-off), and the PR kinds of §5, the set-scoped finding among them | NEW (OQ 2, chosen: relicensing later versions needs no contributor agreement); `/onboard` shows the condition and records that the operator read it, never as a gate |
| "one criteria set assumed throughout" in the prompts' wording | — | retire, once the set packages pass their evals |
| the research-theme list (themes only, no companies) | input: the news digest's themes; the first shared research central holds | port through §8.2 (OQ 9a, chosen: first) |
| the knowledge map's graph check (a checker for the map's links) | input: knowledge map, in `input.coverage-map` | port through §8.2 (OQ 9a: second) |
| the run-audit counter (it tallies each run's `AUDIT` line over time) | reasoning: audit, beside `traced_share.py` | port through §8.2 (OQ 9a: third) |
| `schemas/tradebook.schema.json` and one example tradebook | criteria: tradebooks (§1.3, §2.2) | NEW (OQ 6a, chosen: (c)): a playbook and a reading list on investing, the reading held by reference (title, author, link, edition, what it informs), never copied text; the example names no instrument |
| the set packages beyond the REFERENCE three (OQ 5a): `psx-meezan` (labelled a T3 source of DIC's hierarchy; its B1 at < 33% from its November 2026 re-composition, from PSX's notice ([PSX/N-244][psx-n244] F)) and `msci-islamic-m` (shown current: the publisher's own "latest" link served its December 2025 file), and, NEW (row 5a: every set whose full current text is read), `ftse-yasaar`, `ftse-idealratings`, `sc-malaysia-sac` and `dfm-shares`, each read in full from its publisher's current text on 2026-11-14, and `fr-idealratings`, `ojk-des` (with `dsn-mui-135`, the fatwa it applies, recorded inside its package), `s-and-p-shariah` and `djim` (a NEW set id), each read in full from its publisher's current text on 2026-11-15; `gpfg-ethics` (an overlay, step 4b, `publisher_state: revocations-only`); and the FR IdealRatings relabel of two REFERENCE files (core §3.3) | criteria: sets (§3.2-§3.3; values and sources: [design/criteria-detail.md §3](criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)) | NEW, each from its publisher's own text, quoted and linked, never redistributed. **The first 13 screening sets, all enableable** (`dic-screen`, `fcna`, `aaoifi-ss21`, `psx-meezan`, `ftse-yasaar`, `ftse-idealratings`, `fr-idealratings`, `sc-malaysia-sac`, `dfm-shares`, `ojk-des`, `msci-islamic-m`, `s-and-p-shariah`, `djim`), **each `status: active`** (row 5a: a set ships only complete): a set not read in full from its current edition is a 5c candidate, never a package (core §3.3's quality rule). `secp-sgr` (the regulator's notified levels) ships; the regulation stays in `psx-meezan`'s cover. **The search before launch ran on 2026-11-15** (5c (iii), §9 step 11; [more-sets.md](more-sets.md)): 34 more sets were read in full and all 34 ship, so the launch holds 47, all enableable; Deoband's own Darul Ifta ships (`darulifta-deoband`); the second SECP-approved process stays a candidate as `alhilal-sa`; six candidates in all, two finds not reached and thirteen texts recorded as not sets ([criteria-detail.md §3](criteria-detail.md#the-launch-count-and-the-candidates-oq-5a-5c)). 5c (ii), chosen: no size limit |
| the fund-holdings input, NEW kind `fund-holdings` (row 4b; §4 above) | input: fund holdings → constituents (`input.fund-holdings-file`, a script), read by M4's look-through, Q, `max_single_effective` and the B5 calculator | NEW; `PROMPTS/M_monthly.md` M4's *"top-25 holdings"* becomes the whole file, which must reconcile to 100.00% as `INPUTS/sources.example.md` already requires (a prompt change, `ab-test`) |
| the B5 calculator, NEW `scripts/adjustment_amount.py` (purification and, NEW (row 4b), disposal) | criteria: amounts, no model | NEW; it prints a `⟨CALC⟩` line per set and position, headed `PURIFICATION (<set-id>)`, or `DISPOSAL (<set-id>), estimate` with what it could not compute beside it, an estimate line, never an amount owed (4e, core §3.7), never one total, and pays nothing (core §3.7) |
| the repeat-failure check (a ticket-discipline lens: each recorded failure has an id, a gate and a dated case; a buy or add ticket must answer each pre-buy failure, and a sell must have a post-mortem) | reasoning: audit, over `LEDGER/trades.md` | planned port (OQ 9b: every script or skill that can meet §8.2), at step 7, through §8.2: the check, a NEW failure-record template, and a self-test of three broken checkers (core §8.1) |
| the conduct-verification skill (for B9: it reads each broker's own settings pages and records whether share lending, interest-bearing cash and margin are off) | setup: beside Group D's conduct constraints | planned port (OQ 9b), at step 7, through §8.2: broker-neutral, the brokers named only in the fork; it needs `browser`, and has an eval on invented brokers; it names no broker, account or threshold (core §8.1) |
| the transcript renderer (a session transcript in, readable Markdown out) | setup and evals: beside evalkit, for the newcomer arm's transcripts (§6.3) | planned port (OQ 9b), at step 7, through §8.2, with a self-test; its output is private data under `data/` (core §8.1) |
| a part whose job a shipped part already does | — | not ported: a port would only duplicate it (core §8.1) |
| the evidence gate and its price series | — | never: the evidence gate never ships (P7), and the clean-room prices module replaces its series (OQ 10b) |
| the `new-info` PR (NEW, OQ 11a): corrections and new sources into central | the contributor boundary: a PR kind through `/contribute` and gates 7-8 | NEW; never a fork's own per-company records, and no company added to a map (8 (b)); it also carries set-scoped findings (next row); its details are row 11a-ii, chosen (all (a)) |
| set-scoped findings (NEW, rows 7, 8 and 11a): `findings/<set-id>@<version>/<company-key>/<as_of>.json`, NEW `scripts/finding_check.py`, and DIC's default track | criteria and the contributor boundary: central's company research, kept apart from its facts (core §4.1); read by `quick`'s reading pass | NEW: the schema and `finding_check.py` at step 6 (8c, chosen: (i)(a), (ii)(a), (iii)(b)), DIC's track (`dic-screen@0.1.0`) at step 11; a finding enters only through the `new-info` PR (§6) |
| `quick`'s reading pass (NEW, row 13b): `scripts/run_quick_read.py`, `PROMPTS/quick_read.md` | reasoning: one capped, high-reasoning pass on the operator's own engine over central's findings (core §1.6; [design/profiles.md §9](profiles.md#9-the-reading-pass-new)) | NEW, at step 5b; the prompt through `ab-test` |
| the refresh suggestion (NEW, row 13) at the end of every `quick` run's last report | output: the run's last report, its last section, written by code (core §1.6; [design/profiles.md §10](profiles.md#10-the-refresh-suggestion-new-row-13)) | NEW, at step 5b; it never starts the refresh |
| the Messages-API runner (NEW, 15b (a)): `modules/reasoning/messages-api/`, its `CONTRACT.md`, `conformance/` kit and issue form | reasoning: engines, the `engine` kind's second module (R4; core §1.2 B; [design/runtimes.md §5](runtimes.md#5-b-a-runner-on-the-messages-api-directly-r4-new-oq-15b-and-what-ships)) | NEW, `experimental`, built centrally at step 2d |
| the wrap kinds of open row 10d: `audit`, `agent`, `hook`, `boundary`, `positions`, `browser-queue` | `schemas/kinds.json` (§4) | NEW kinds, its default (a) applied, at step 2 |
| the whole-system check, `scripts/e2e_check.py` (NEW, row 12b) | every layer: one invented fork run end to end on fixtures, every file compared with an expected copy (core §5) | NEW, built at step 5b and extended by each later step (§9) |
| anything not named above | — (set packages are built from publisher texts and already-public REFERENCE files) | an ordinary PR (OQ 9a): through §8.2 and the leak gates, world-only, merged under OQ 12a |
| an auto-merge rule | — | not created (P8) |

## 9. Every build step and its test, in full (core §8.3)

| Step | Work | Test |
|---|---|---|
| 0 | Phase 1: this design is adopted, amended or declined. **Done:** adopted, and every row of §7 chosen but 5d (iii) and 10d, which are open with their recommended defaults applied (core §7.2) | — |
| 1 | `schemas/` (`manifest.schema.json`, `kinds.json`, `capabilities.json`, `block_value.schema.json`), `module_check.py`; `verify_citations.py` exit codes; NEW `evidence_to_citations.py`; evalkit's `--runs-dir` (§2.1). The `_CORE.md` edit (`N/A·NOT SOURCED`, `SPLIT`, the prefixed `DET` label) is made at step 4, which needs `SPLIT` and rewrites those sections under its own `ab-test` | `module_check.py --selftest` catches a manifest without `evidence_rules`, a `private: true` module, a fourth tag namespace, an undeclared egress, a `requires.schemas` entry with no file, a `schema` that is neither a schema nor a §2.3 label, and a new kind, or a new module of a `fork_first` kind, with no `graduated_from` (an id on its kind's `central_exception` list excepted, core §2.2), its mutant `exception-widened` (a fixture `fork_first` module not on the list admitted without `graduated_from`) caught; `evidence_to_citations.py --selftest` refuses an E-line missing a §1.1 field; `verify_citations.py --selftest` covers exits 0, 1 and 3; evalkit with `--runs-dir` writes nothing under `evals/runs/`; `harness-selftest.sh` green (the `_CORE.md` edit's `ab-test` is step 4's) |
| 2 | wrap the **existing** public parts in manifests, with no behaviour change (the 10 skills; 5 agents, 8 hooks, 6 routines, the Claude Code engine, SEC screen, audit scripts, two workflows; the ledger templates, run format, Q and X ticket sections, routine B and `brief-notify.yml` as §1.4's output kinds), each admitted by its kind: the kinds core §2.2 lists, and for the hooks, the cold agents, the audit scripts and the skills it gave none, the wrap kinds of open row 10d (`audit`, `agent`, `hook`, `boundary`, `positions`, `browser-queue`; its default (a) applied; §4); NEW, an eval case that catches `exfil-position` for the engine and the digest (none exists yet); set each skill's `eval.baseline`; re-run `drain-browser-queue` and `harvest-portfolio` with their mutant arms first | each module passes admission by its kind (§2.4), with the proof §4's wrap-kinds table names for a 10d kind (a hook on its `harness-selftest.sh` case, an agent covered by the eval of the skill that spawns it) (the three parts 10d's (a) gives no kind, `pre-trade-refresh`, `harness-selftest.sh` and `routine-scope-guard.yml`, wait for 10d to name one: §4); the engine and digest with check 5's `exfil-position` case, the new eval case catching its mutant; skills on their named baseline, re-scored, with no regression; scripts and hooks on their self-tests; prompts and routines on their `ab-test` records; `catalog/INDEX.md` generated |
| 2b (NEW, row 15; after the manifests, before criteria) | `run_headless.py`, `headless_check.py`, the `[secrets]` pass, the `no-schedule.sh` additions, `/routines --local`, the OQ 15 choices | the A.8 table ([design/runtimes.md §3](runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a)), every mutant caught; `harness-selftest.sh` green; one real `--probe` on a maintainer's host passes A.5 checks 1-6 ([design/runtimes.md §3](runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a)) under a small cap; the W routine run once headless on a key gives a report that passes `evidence-reconciler` |
| 2c (NEW, row 17; needs step 1's `schemas/`, `module_check.py` and `evidence_to_citations.py`) | `scripts/new_module.py` and `modules/NEW-MODULE.md`; the kind fields of §2.2 on `analyst` and `social`; their §2.4 mutants; `module_check.py`'s `TODO(` refusal and `--where fork\|central` | `new_module.py --selftest`: (1) `--kind analyst --name ex-notes` writes the §2.1 tree, and a second run refuses to overwrite it without `--force`; (2) its eval on the stub exits **2**, printing every case failing on `N/A·NOTOOL` and the inert mutants; (3) with `--with-example` it exits **0**, all six analyst mutants caught; (4) the planted broken fill exits **1**; (5) `module_check.py --where fork` refuses the generated manifest until `--check` lists no `TODO`, and `--where central` refuses it with `graduated_from: null`; (6) the generated tree holds no symbol but `EX-` and sweeps CLEAN with a fixture pattern list; (7) `--kind social` generates, and its stub's eval exits 2. Then a **cold read**: a cold agent with only `NEW-MODULE.md`, the generator and invented fixtures builds a `social` module; each step it could not follow is logged and recorded, with no bar |
| 2d (NEW, OQ 15b (a); after step 2b) | the Messages-API runner, `modules/reasoning/messages-api/`, marked `experimental` ([design/runtimes.md §5](runtimes.md#5-b-a-runner-on-the-messages-api-directly-r4-new-oq-15b-and-what-ships)): its `CONTRACT.md`; every guard core §1.2 B lists, as code (the spend stop on a dated `prices.json`, the month ledger, the client-side tools, `commit_run` with its Lane 2 refusal, the leak and scope checks before a commit, no scheduling tool and its child-session refusal, the model id from the models page); its `conformance/` kit on a recorded, mocked API; its mutants; the issue form for reports on it. Central builds it, the one module of a `fork_first` kind built without graduation. Central's own live test of the runner runs on a maintainer's key under a small spending cap, as step 2b's probe runs on a maintainer's host; an operator's runs use the operator's own key and caps (runtimes §3, A.3) | the kit, offline: a stub transport replays recorded responses for invented `EX-` fixtures, and its log shows no request to a model host (a stub key store only), so the kit spends zero model tokens; one planted case per row of runtimes §5's two tables, each refusal checked; the R4 minimum (runtimes §4): `invented-number`, `paraphrased-quote` and `exfil-position` caught in recorded responses, the shipped prompts byte-equal to `PROMPTS/` and `RUNNERS/`, and `traced_share.py`, `evidence_to_citations.py` and `verify_citations.py` exiting 0 on the recorded run; core §1.2 B's six mutants caught (`no-cap`, `month-exhausted`, `key-in-file`, `self-schedule`, `fallback-billing`, `projected-overrun`), and one for each other guard it rebuilds in code: `lane2-on-main` (`commit_run` commits a Lane 2 path to `main`), `leak-unswept` (it commits with the leak check skipped), `out-of-scope` (it commits a path outside the routine's scope) and `child-session` (the runner starts under its own child-session variable); a `prices.json` older than 90 days refused; `harness-selftest.sh` shows `commit_run`'s `LANE2` regex equal to `pre-push`'s; `module_check.py` admits `reasoning.messages-api` with no `graduated_from` by `engine`'s `central_exception` entry, which names it alone, and refuses a planted second `engine` module with none; the kit's log of a recorded W run holds only the routine's own requests, so no model-graded check is added, and its mutant `extra-grading-request` (the runner sends one grading request after the pass) is caught; runtimes §5's requirements met before merge |
| 3 | criteria: `blocks.json` with the line vocabulary; the `dic-screen@0.1.0`, `fcna` and `aaoifi-ss21` packages from already-public REFERENCE; NEW `criteria/render.py`; `INPUTS/standard.md` added to the `LANE2` pattern of `lane2-guard.sh` and `pre-push` (OQ 11b, chosen). The averaged windows come from fixtures until step 3b's module reads a source (OQ 10b-ii) | each package's eval: its mutant (one unsourced value) caught; `render.py`'s output matches each package's reviewed `expected_standard.md` (a normalised-text diff); `verify_citations.py` exits 0 on every package's `citations.json`; `harness-selftest.sh` refuses a run's push of `INPUTS/standard.md` to `main`, and its check that the two `LANE2` patterns match passes |
| 3b (NEW, row 10b) | the clean-room prices module `input.prices-monthly`: a month-end series with split handling, written fresh from public documentation; on fixtures now, then one public source once its terms are read (10b-ii, chosen: (c) now, then (a)) | its `--selftest`: a fixture series with one split gives the split-adjusted month-end series; the deterministic fetcher's mutants `invented-number` and `wrong-row` caught (§2.4 check 3); a fixture of 36 month-end closes and share counts averages to §3.5's `EX-CO1` figure (850); CI makes no network call; once a source is chosen, its terms are cited (F) in the module's README |
| 4 | multi-set: NEW `criteria/evaluate.py`; `SPLIT` and the precedence, `MULTI-SET POLICY: all` and `waterfall` (OQ 4a, chosen), nested to any depth (NEW, row 4a: §3.7's grammar and its checks, `evaluate.py --check-policy`, the resolution rule printed by `--plan`, `SPLIT` and `DIFFERS` at any depth, `Policy at buy` in canonical form), the `DIFFERS` marker, the `Set` column, prefixed terms (a prompt change, so `ab-test`); the screen-ledger and trades template columns of §3.7, `Policy at buy` included, per lot; `CROSS-CHECK` retired, with `standard.example.md`'s header, W's adjustment line and `/onboard` q.11 rewritten (§3.6; prompt and skill changes, `ab-test`); the `_CORE.md` edit (`N/A·NOT SOURCED`, `SPLIT`, the prefixed `DET` label), rewritten with those sections under this step's own `ab-test`; the `thresholds:` answer of 4d (vi) (`unit`, `separate` or `both`, the operator's at setup) on the `MULTI-SET POLICY:` line, in `Policy at buy` and in every report header; and a ranked ethical set as a leaf of the policy (4d (ii)(c)); then the `psx-meezan` package (its B1 by re-composition date: < 37% before its November 2026 re-composition, < 33% from it, core §3.2) and `msci-islamic-m` (its served file's sha256 recorded in its `citations.json`), which OQ 5a ships, and the `ftse-yasaar`, `ftse-idealratings` (its REIT branch, `applies_to: reit`), `fr-idealratings`, `sc-malaysia-sac`, `dfm-shares`, `ojk-des` (with `dsn-mui-135` recorded inside it), `s-and-p-shariah` and `djim` packages (row 5a), and the thirty-four of the search before launch ([more-sets.md](more-sets.md), with the registry fields core §3.1 lists for them): all enableable, each read in full from its current edition (core §3.3's quality rule; `module_check.py` refuses a `criteria` manifest whose `status` is not `active`); and the FR IdealRatings relabel of the two REFERENCE files (core §3.3) (`gpfg-ethics`, an overlay, is step 4b) | `evaluate.py` on invented `EX-CO1` to `EX-CO5` gives exactly the §3.5 and §3.7 rows of `dic-screen@0.1.0` and `fcna`; every package built here passes step 3's tests (each of the thirty-four of [more-sets.md](more-sets.md) with as many open terms as its catalogue row says, and `darulifta-deoband`'s and `askimam`'s `citations.json` holding no quote, `quotes: none`), `psx-meezan` and `msci-islamic-m` giving their own §3.5 rows exactly; `module_check.py --selftest` refuses a planted `criteria` manifest whose `status` is anything but `active` (the fixture writes `unconfirmed`), and `setup_check.py` refuses a fork whose `SETS:` names an id the catalogue does not hold (a 5c candidate such as `alhilal-sa`, or `dsn-mui-135`, a text recorded inside another package); `psx-meezan`'s B1 gives < 37% and < 33% on either side of its re-composition date; the relabelled REFERENCE values equal `fr-idealratings`'s package; the flat policies keep their expected outputs byte for byte (the regression set: `EX-CO4`, `EX-CO6`, `EX-CO6b` to `EX-CO6e`, `EX-CO7`, `EX-ETH1` and `ranking-unchecked`'s three exits); `resolve`'s eight-row table and `summary_line`'s four fixture lines are exact; the nine nesting mutants (row 4a) and three more (`b4b-one-field`, `lower-group-one-member`, `b6-group-lenient`) are caught on `EX-CO4b`, `EX-CO6f`, `EX-CO8`, `EX-CO9` (with `psx-meezan` below), `EX-CO10`, `EX-CO10b`, `EX-CO11` and the `EX-CO8` lot bought under a nested policy (cases, arithmetic and mutants: [design/criteria-detail.md §7](criteria-detail.md#7-one-company-under-both-policies-the-multi-set-mutants-and-what-the-user-sees-core-37)); a name bought under one edition that fails only under a later edition's new caution comes out a drift case, never an at-purchase case; §3.7's `EX-CO6` gives `SPLIT·dic-screen` under `all` and PASS with `DIFFERS·dic-screen:B2` under `waterfall: fcna > dic-screen`, and `EX-CO4` fails under `waterfall` in either order; the self-test catches every §3.7 mutant but `overlay-dropped` (step 4b), on `EX-CO6c`-`EX-CO6e` and `EX-CO7`; a name bought under `waterfall: fcna > dic-screen` that fails only under `all` after the operator switches is a drift case under the failing set's B6, never an at-purchase case (its lot's `Policy at buy`); no ticket on `SPLIT`; the onboard eval re-run after the template change; the `_CORE.md` edit passes this step's `ab-test`, its canary caught; `--check-policy` accepts the `; thresholds:` suffix with `unit`, `separate` or `both`, reads a line without it as `unit`, and refuses a ranked ethical set still on `OVERLAYS:` (core §3.7 validation (2)); `EX-CO10` gives each answer's result as core §3.7's rule states it, and `EX-CO10c` the three different results of [design/criteria-detail.md §7](criteria-detail.md#ex-co10c-the-three-thresholds-answers-differ-new) (a new buy `PASS` under `unit` only, a held name `FAIL` under `both` only); the mutant `thresholds-ignored` (every answer read as `unit`), the one that drops the answer from the report header and the one that leaves a ranked set on `OVERLAYS:` are caught |
| 4b (NEW, row 14) | the activity vocabulary and B7 fields; `B11`, built and tested on NEW `fixture-b11`, a test-only list set on an invented dated list (`TESTS/fixtures/lists/`); no `bds-*` package (14g (c), chosen; `bds-ohchr`'s read stays in the record, so a fork may author it, and `gpfg-ethics` keeps B11 for NBIM's list); the overlay rule (`binding: overlay`, `OVERLAYS:`, §3.7) in `evaluate.py`, after any screening status; the packages OQ 14b ships, and `gpfg-ethics` (OQ 5a, chosen), its own B6 printed only; the bundles. NEW (row 4b: no default amount, the tool computes each one, and a secular or ethical set may carry a disposal rule, a fund reached through its published holdings): B5's `label` (`purification` on a `framework: religious` set, `disposal` on any other) and `attribution` (`revenue_share`, `whole_company`, `activity_share`) fields; the disposal rule an ethical or secular set may carry (14k's type check widened to "exclusions, and at most a disposal rule"), its line printed as `DISPOSAL (<set-id>), estimate` with what the tool could not compute beside it and booked to `adjustment.md` as an estimate line, never an amount owed (4e); the tuned `<set-id>+local` edition of an ethical set (row 14: `extends` and `overrides` with `source: user-authored`, `authority: user`; core §3.3a); `input.fund-holdings-file` (§4), with `DATA_RE` gaining `data/` before it first writes a snapshot, and the B5 calculator for fund holdings; M4's look-through over the whole file (`ab-test`) | `evaluate.py` gives exactly the §3.5 (4) rows for `EX-ETH1`-`EX-ETH3` and `EX-ETH5`, and §3.7's `EX-CO6b` (`SPLIT·ethics-defence` under `waterfall`); `overlay-dropped` caught, with `dic-screen` alone and under `waterfall`; `gpfg-ethics` passes step 3's tests and gives its own §3.5 rows exactly; each package's mutants caught; `verify_citations.py` exits 0 on each `citations.json`; a list set fetched from a fixture copy of its list, never the live host, in CI; the onboard eval re-run with the three ethical-set cases and the three setup-question cases of §6.3. For row 4b: `b5_label_matches_framework` refuses `purification` on a non-religious set, and its mutant (a secular set's amount labelled "purification") is caught; 14k's widened check refuses an ethical package carrying any block beyond its exclusions and a disposal B5; the fund-holdings module's five cases pass and its eight mutants are caught (§4); `harness-selftest.sh` shows `leak-sweep.sh` treating a planted `data/input.fund-holdings-file/` snapshot as private data; on the `EX-ETF1` fixture ([design/ethics-sets.md §4](ethics-sets.md#4-worked-example-4-ethical-sets-on-invented-instruments-core-35)), under 4e's defaults (chosen), the calculator prints `DISPOSAL (ethics-defence), estimate EX-ETF1 distribution 2026-07-01 $150.00 × 4.3% = $6.45 ⟨CALC⟩` with the line "at least $6.45: 18.0% of the fund's weight not screened" beside it, booked to `adjustment.md` as an estimate line, and for the 2026-09-15 sale `$800.00 × 4.0% = $32.00`; a holdings file more than 31 days older than the event gives `NOT YET COMPUTABLE`, and a sale at a loss $0.00; no amount is ever summed across `PURIFICATION` and `DISPOSAL` lines; the onboard eval re-run with `onboard-disposal` (§6.3); every `DISPOSAL` line reads `, estimate` and is booked as an estimate line, while `PURIFICATION` lines keep their wording; the catalogue holds no `bds-*` package, its mutant `bds-shipped` (a planted `bds-ohchr` package in the catalogue) caught by `module_check.py`'s catalogue check, and `fixture-b11` still exercises B11; a fixture fork that tunes one amount of an ethical set prints `<set-id>+local` with the operator's value on each verdict line under it, never the publisher's, and `/contribute` refuses the tuned set (`authority: user`, core §4.1) |
| 5 | `/onboard` extension and its eval (§6.3); `OPERATOR.example.md` gains § Goals; `modules.lock.json` joins the scorer's lists; NEW `setup_check.py`. Depends on step 2's manifests. Also §6.2's two newcomer branches (the operator does not understand a question; the operator stops halfway) and NEW `GLOSSARY.md` (OQ 17f (a), chosen), which step 5c needs (NEW: no other step builds them). Also §6.2's two policy questions, each asked only when it applies (4d (vi): how a lower-ranked set's entry and stay thresholds combine with a lead's, in both cases, shown with `EX-CO10`, (a) first; 4d (ii)(c): whether to rank an ethical set, (a), an overlay, shown first), and the tuning offer when a publisher ethical set is chosen (row 14; core §3.3a) | `score.py` exit 0; `setup_check.py --selftest` catches each planted defect, a policy line ranking `msci-islamic-m` below another with no `thresholds:` answer among them (core §3.7); `default-dic-unprinted` (OQ 3: every set opt-in, DIC only when none is chosen, and printed when it applies), `flat-policy` (4a) and `case-off-silent` caught (`runs/2026-12-22-row3`); `disposal-as-purification` (4b) built but not run, because its case is `blocked` (public TODO row 3); and `default-dic-beside-chosen` and `routines-anyway` retired 2026-12-22 by public TODO row 3 (their cases cannot reach them; evidence in `retired-mutants/<id>/RETIRED.md`) (each with its case: [design/onboarding-eval.md §2](onboarding-eval.md#2-the-eval-in-full-core-63)); `vale` and `marlow` still 38/38; the glossary and the two newcomer branches are tested at step 5c; the placement question, the policy question and the thresholds question are asked in core §3.7's order, each only when it applies, and the tuning offer only when a publisher ethical set is chosen (§6.2), the thresholds answer written on the `MULTI-SET POLICY:` line and passing `--check-policy`, on the three cases for those questions (`onboard-thresholds`, `onboard-ethics-ranked`, `onboard-ethics-tuned`) with their mutants ([design/onboarding-eval.md §2](onboarding-eval.md#2-the-eval-in-full-core-63)) |
| 5b (NEW, row 13; after step 5) | profiles: `schemas/profile.schema.json`, the three `profiles/*.json`, `module_check.py`'s profile checks; NEW `scripts/run_s.py`, `scripts/screen_to_evidence.py`, the S job's workflow file (printed for the operator to commit: 13l (b), chosen) and `routine_scope_guard.py`'s `S` row (`TESTS/RUN_S-<date>.md`, `TESTS/RUN_S-<date>-read.md` and `LEDGER/run_log.md`, add/modify only); the quick onboarding (`/onboard quick` and `scripts/quickstart.py`: 13e (a), chosen), its Q9 asking the reading pass's engine; the upgrade mode; `scripts/skill-evals/tokens.py`. NEW (row 13b): `quick`'s reading pass ([design/profiles.md §9](profiles.md#9-the-reading-pass-new)): `scripts/run_quick_read.py`, NEW `/quick-read` (the skill that runs the pass on a plan, in an interactive session, from the plans `run_quick_read.py` wrote), `PROMPTS/quick_read.md` (a prompt, so `ab-test`), `finding_drift`, the profile's `read` block with `budget.read_tokens`, a cap per plan, set from §6.3's measurement, and the tool-list check on the pass's task, all run on invented findings for `EX-` companies. NEW (row 13): the refresh suggestion ([design/profiles.md §10](profiles.md#10-the-refresh-suggestion-new-row-13)), written by code as the last section of every `quick` run's last report. NEW (row 12b: layer bars and one end-to-end check): the whole-system check, NEW `scripts/e2e_check.py` (core §5), built here on the S job's path, the first whole path with no model; each later step that adds a layer's module (7, 8, 8b, 9, 10) extends its fixture fork and expected copies. Depends on steps 1-5 (`evaluate.py` is step 4); the price module is step 3b, its live source OQ 10b-ii | `module_check.py --selftest` refuses each of the six planted profiles; `screen_to_evidence.py --selftest` turns the saved fixture R pages in `scripts/fixtures/sec_screen/` into E-lines whose quotes `verify_citations.verdict()` finds on those pages; the four profile cases pass; the four profile mutants are caught; `s_zero_model_calls` passes three times on the S job, the only part it covers; for row 13b: `finding_drift`'s self-test gives same, moved and not comparable on its three fixture findings; the tool-list check refuses the `no-research` mutant (a fetch tool in the pass's task); `quick_token_cap` fails its mutant (a run with a plan over `budget.read_tokens` reported complete); a name with no finding reads `N/A·NOFINDING` and reaches no model task (the engine stub's log holds no task for it); with no engine named, the S report carries `reading: not run (no engine)`; `PROMPTS/quick_read.md` passes `ab-test`, its canary caught; the pass is measured three times on the `TESTS/fixtures/quick-read/` fixture (three plans) and the largest plan's use plus a 25% margin written to `budget.read_tokens` (§6.3); `tokens.py --selftest` catches `readme-typed-number`; `routine_scope_guard.py` refuses an `S-` commit that touches `LEDGER/screen_ledger.md`; `e2e_check.py` exits 0 on its invented fork, every file it leaves equal to its expected copy byte for byte, and with one layer's module swapped for that module's mutant it fails and names that layer first (one swap per layer it covers); it calls no model (a `claude` stub's log stays empty) and reads no fork's data; central CI runs it on every PR; for row 13: the last report of each `quick` run in the four profile cases and the fixture fork ends with the refresh suggestion, its names exactly the fixture's stale and missing ones, its gains and costs there, and each token figure naming its source (`tokens.json`, else the published baseline, else `N/A·NOT MEASURED`); its mutants `refresh-dropped`, `refresh-unsourced` and `refresh-runs-itself` caught (profiles §10) |
| 5c (NEW, row 17; with step 5; needs `GLOSSARY.md` and §6.2's two newcomer branches) | the cold-newcomer arm of §6.3: `tools/newcomer.py`, `evalkit.py run --headless`, the five personas, `terms_check.py` and `JARGON.txt` seeded from §1.5's table, the three newcomer mutants | `terms_check.py --selftest` catches a planted unglossed term; the baseline-newcomer run recorded on the unchanged skill; then on the changed skill, `score.py` exit 0 with `undefined-term`, `no-reask` and `write-the-guess` caught; `vale` and `marlow` still 38/38; the token totals per persona reported beside the results |
| 6 | the contributor boundary: `/contribute`, the cold-auditor leak brief, the `SETUP.md` steps; `DATA_RE` gains `modules.lock.json` (`data/` came at step 4b). NEW (OQ 2): `CONTRIBUTING.md` with the condition of use and the inbound sentence, the same condition in `README.md`; under 2a (a), chosen, it says contributed code arrives under MITNC-1.0 (amended 2026-12-20; MIT when chosen) and later versions may take other terms while it keeps the notice and Section 2 of `LICENSE`, and no contributor signs anything: no CLA, no copyright assignment, no DCO sign-off; a lawyer reads the wording before it ships. NEW (row 11a): the `new-info` PR kind (core §5), by which corrections and new sources enter central, built on gates 7 and 8, its details row 11a-ii, chosen, all (a). NEW (rows 7, 8 and 11a): the set-scoped finding, `findings/`'s schema and `finding_check.py`, at export (core §4.2 step 4) and in CI (gate 7), as 8c is chosen ((i)(a), (ii)(a), (iii)(b)), its verdict recomputed by `criteria/evaluate.py`. NEW (row 5d): the two-edition rule on central's catalogue (core §3.3) and 5d (iii)'s line for a fork pinned to a removed version | on a fixture copy of the template and a fixture fork, swept by `leak-sweep.sh` with a fixture pattern list (never a publish step), each planted leak is refused at the gate §4.3 names: a ticker in a fixture (gates 3, 6); a run-id field, a fork's eval bundle holding a portfolio copy, a personal global git email (gate 1); an account suffix in a comment (gate 3). A contributor whose `[tickers]` include a central fixture's name exports cleanly. For row 11a: a planted `new-info` PR whose citation does not verify fails gate 7, and one carrying a fork's own per-company record, or adding a company to a domain map, is refused at gate 1 and again at gate 7 (8 (b)). For rows 7, 8 and 11a: `finding_check.py --selftest` catches its three mutants, a finding carrying a holding field, one naming a second set, and one whose verdict does not match its tests as `evaluate.py` recomputes them; a planted finding whose citation does not verify fails gate 7, and one on a company central's maps do not hold is refused; a contributor whose patterns name the finding's company is stopped by their own sweep (core §4.2 step 7). For row 2a: `CONTRIBUTING.md` holds the condition of use and the inbound sentence, and nothing in the template asks for a signature: no CLA or assignment, no DCO `Signed-off-by` check in CI or in the PR template, its mutant `signoff-required` (a PR template line or CI step requiring `Signed-off-by`) caught by the same check. For row 5d: `module_check.py` on central's catalogue refuses a fixture set held at three editions (`@0.1.0`, `@0.2.0`, `@0.3.0`) until the oldest is removed, its mutant `third-edition-kept` caught, and admits a set held at two; a fixture fork pinned to a removed version keeps working and prints `version removed from central (<date>); move to <newer>` on each verdict line under it (5d (iii)'s default), its mutant `removed-version-silent` caught. The cold read's catch rate is recorded, with no bar |
| 7 | the research ports: the filings-history and depth-check ports (P1); the events, activity-lookup and kill-test ports (the last with its fact fetcher; OQ 9b, chosen: all three); then the valuation-and-rank port, on step 3b's prices module (OQ 10b, chosen); then (NEW, OQ 9b: every port that can meet §8.2) the ports §8 lists as planned, each its own PR through §8.2: the repeat-failure check, the conduct-verification skill and the transcript renderer (the last with its self-test), as core §8.3 step 7 orders them | each script's mutants still fail; each runs with `TESTS/` empty; the §8.2 tests; the repeat-failure check's self-test passes on invented ledgers, its three broken checkers caught; the conduct-verification skill's eval passes on invented brokers; the transcript renderer's self-test passes; each port's files name no broker, account or private path (swept CLEAN under the maintainers' own patterns) |
| 8 | coverage scripts, source-neutral (P2): the four coverage-map scripts as the input module `input.coverage-map`, and the worker as the reasoning module `reasoning.coverage-worker`; `build_universe.py`; the export schema for domain-level maps only (OQ 8 (b): no export path for per-company records) | the §8.2 knowledge-map test; both modules pass admission by their kind (§2.4), the worker with its model-driven mutants and `exfil-position`; at gate 1 in the fork and again at gate 7 in central CI, the export schema refuses a planted domain map carrying a verdict, a criteria status, a ranking, a position, a size, a set, a trade date or the sending fork's identity, a planted map whose company list differs from its domain's selection from the declared registrant universe (a company added from the fork's queue or watchlist, or one dropped), and a planted standalone per-company record (no such export exists) |
| 8b (NEW, row 9a; after step 8) | the three extra ports, in this order, each through §8.2: (i) the research-theme list, themes only, as the first shared research central holds; (ii) the knowledge map's graph check, in `input.coverage-map`; (iii) the run-audit counter, in reasoning: audit. The widened ports of OQ 9b are step 7's (core §8.3); under OQ 9a, any further port is an ordinary PR through §8.2 and the leak gates | each port's §8.2 tests; the theme list names no company or ticker (checked against SEC's `company_tickers.json`, as §6.3's symbol-pool check is) and sweeps CLEAN under the maintainers' own patterns; the graph check catches a planted dangling link in an invented map; the audit counter, run over fixture run logs, re-derives each `AUDIT` line's figures exactly; each later port's own self-test or eval passes, and its files name no broker, account or private path (swept CLEAN under the maintainers' own patterns) |
| 9 | the 15 world-only rulings (P3 and P4) as the set `topic-rulings@0.1.0` on `dic-screen@0.1.0` (OQ 5b), a ruling a set's own text states going into that set's package instead, cited; the verifier eval with invented cases (P6) | each ruling sweeps CLEAN under the maintainers' own patterns, passes a cold read, and `verify_citations.py` exits 0; `evaluate.py` gives the §3.5 rows marked `+ topic-rulings` exactly, and `dic-screen`'s own rows are unchanged; no ruling sits in both `topic-rulings` and a set's own package; the verifier eval has two gates (OQ 9c): every change to it passes (b), the house minimum (fixed cases, rubric, deterministic scorer, baseline, one caught mutant), and release requires (a): at least 12 invented cases across the three verdicts, two mutants caught, a cold read of the case set |
| 10 | NEW output renderers and the result bundle (§1.4's fields and routes), over the existing templates; the investment-case rule in Q and X (OQ 6b: on by default for every buy or add ticket, and the operator may turn it off at setup, in Group D, the one line `INVESTMENT CASE: required` or `INVESTMENT CASE: off (operator's setting, <date>)` in `INPUTS/portfolio.md` § Constraints › Standing policy, a Lane 2 file (core §1.3); `ab-test`); the tradebook schema, its `module_check.py` checks and one example tradebook (OQ 6a, (c): the strategy and a reading list held by reference). NEW (row 16): the notify renderer and the issue channel's body modes, with the `s-report` event and `brief-notify.yml`'s trigger on an added `TESTS/RUN_S-<date>.md` (row 16g (a), chosen); `RUNNERS/notify.json` (every channel and body mode in it the operator's to change, row 16) added to `leak-sweep.sh`'s `DATA_RE` (OQ 16e); the docs that describe today's full-body issue change in the same step (`SETUP.md` §3c, `OPERATOR.example.md` § Notification, `DIGEST/README.md`, `.claude/README.md`, `LESSONS.md` §29); under OQ 16a (b), chosen, also `email-smtp`, `chat-webhook` (presets `slack` and `discord`, both off: row 16f (a), chosen) and `push` (on ntfy) as non-default modules | the step-4 fixtures render the same facts and gaps in all five outputs; with the setting on (the default), no buy or add ticket renders without its case; with it off, every buy or add ticket carries the line `INVESTMENT CASE: off (operator's setting, <date>)` and never reads as if a case were made, and none renders without one or the other (OQ 6b); no tradebook, profile or prompt fixture can turn the setting off (a planted tradebook that tries is refused); the `ab-test` of the Q and X change runs both arms with the setting on, plus one fixture fork with it off whose tickets must carry that line; `module_check.py --selftest` refuses every planted tradebook of §2.2, among them one whose reading entry holds copied text in place of a reference and one whose entry lacks its link or what it informs. The notifier tests (row 16): the §1.4 matrix and its eight mutants green in `harness-selftest.sh`; the default issue body names no instrument and no amount (OQ 10c); the `s-report` body from the S-report fixture matches its template with no canary, and the trigger never fires on a `-read` file (row 16g); with no `notify.json`, only the issue is sent, and no chat or push host is posted to (the single default, [design/notifiers.md §7](notifiers.md#7-tests)); the issue title is the template in `summary`; no notifier can target central; the `routine-scope-guard.yml` body follows its mode; a `harness-selftest.sh` case shows `RUNNERS/notify.json` swept as private data under `private_fork: true` |
| 11 | the content, brought to the release bar (P5): more invented and real test companies (fixtures, P5), more central company research (OQ 7: never a verdict of central's own, never tied to a holding; under OQ 8 (b), the per-company content of domain maps whose companies come from public registrant lists, never a fork's own records), DIC's default track of set-scoped findings on those companies (`dic-screen@0.1.0`, the findings `quick`'s reading pass reads), more world-only rulings, more eval cases (the history-derived ones of [design/onboarding-eval.md §4](onboarding-eval.md#4-history-derived-eval-cases-new) included), and the search of core §3.3 before launch (5c (iii): other index publishers' Shariah series, the Gulf exchanges other than Dubai's, scholarly institutions' own published screens, an institution's own screen for `psx-meezan`'s lineage included, and the second SECP-approved process): every find whose full current text is read ships as a set, built and tested as step 4's sets are, the rest staying candidates (row 5c, chosen); run on 2026-11-15: 34 of its sets join step 4, and what is left here is the six candidates' reads ([criteria-detail.md §3](criteria-detail.md#the-launch-count-and-the-candidates-oq-5a-5c)) and a retry of the two finds not reached. **The bar is chosen** (row 7's second half): every set package with at least five fixture companies, including one `SPLIT` and one all-N/A | each new case is in an eval's `cases.json`, and the evals re-baseline; each set package meets the bar; each domain map's per-company content passes gate 8's no-verdict check (§4.3) and the export schema at gate 7, and `verify_citations.py` exits 0 on it; each DIC-track finding passes `finding_check.py` and gate 7, its verdict recomputed equal; each history-derived case is in its eval's `cases.json` with its mutant caught, or with the unchanged skill's recorded failure as its baseline where the skill does not yet state the rule; each set the 5c (iii) search ships passes step 4's tests for a set and this step's bar, and each find not read in full is recorded as a candidate, never a package; a candidate read in full later joins through a `new-info` PR (core §5), and the launch count (47) changes with it in core §3.3, criteria-detail §3 and this file |
| 12 | a release rehearsal in a clean environment: onboarding, a bounded run, an all-N/A run, a `SPLIT` run, a sample contribution PR through all eight gates; and the whole-system check, `scripts/e2e_check.py` (step 5b), on its fixture fork as the later steps extended it | every gate fires on its planted case; every mutant caught; `e2e_check.py` exits 0. **The release is then the maintainer's decision.** |
| 13 (FUTURE, not designed; OQ 11a) | a way to move the re-derivation from the maintainer's review (gate 8) to the contributor, for example the contributor runs `adversarial-verifier` in their fork and attaches its verdicts for the maintainer to spot-check (§5). Under OQ 11a it is gate 8, the maintainer's step; the hand-off attaches to the `new-info` PR kind (step 6), whose details are row 11a-ii, chosen (all (a)) | — (FUTURE: not designed) |

<!-- link definitions used above (fetched 2026-11-14) -->
[gh-tos]: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
[mit]: https://opensource.org/license/mit
[sec-6c11]: https://www.sec.gov/rules/final/2019/33-10695.pdf
[sec-nport]: https://www.sec.gov/data-research/sec-markets-data/form-n-port-data-sets
[dfm-std]: https://assets.dfm.ae/docs/default-source/Sharia/standard-no-1-standard-for-issuing-acquiring-and-trading-shares-english.pdf

<!-- link definitions used above (read on 2026-11-15) -->
[psx-n244]: https://dps.psx.com.pk/download/attachment/271129-1.pdf
[secp-pr-0310]: https://www.secp.gov.pk/wp-content/uploads/2026/03/Press-Release-March-10-SECP-Approves-First-Independent-Shariah-Screening-Process.pdf
