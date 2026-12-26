# `input.coverage-map`

A fork's knowledge map (DESIGN.md §1.1, "Knowledge map (the coverage graph)"): for each domain (an activity, such as
makers of office stationery), its value chain and the players in it; for each company, the domains it is in and how much
of its revenue that is; a news-term index that links a headline to domains and companies; and a shared work queue.
Kind `knowledge-map`, `number_policy: leads_only` (§2.4): a link or a map figure is a reason to fetch, never a number for
a run table. A figure a run uses is fetched again into that run's own evidence log.

Seven deterministic scripts, standard library only, no model and no network. The worker that writes the map's files with
agents is a separate module, `reasoning.coverage-worker`.

| Script | What it does |
|---|---|
| `src/map_validate.py --root DIR` | checks every map file against the schema below (`--selftest`: a good file passes, every mutant fails) |
| `src/map_index.py --root DIR` | builds `DIR/index/term_index.json`, `DIR/MAP_INDEX.md` and `DIR/sectors/*.md` (`--check`: stale or not) |
| `src/map_link.py --root DIR "headline"` | links a news item to domains and companies (`--json` for machines) |
| `src/map_queue.py --root DIR <cmd>` | the work queue: `claim`, `complete`, `release`, `add`, `refill`, `stats`, `render`, `init` |
| `src/map_graph.py --root DIR --themes FILE --module ID [--universe FILE]` | the graph check: no dangling link in the map, and each theme graph's value chain covered (rules L1-L4, R1-R9 in its docstring); exit 2 is NOT CHECKED, never a pass |
| `src/map_ids.py --root DIR [--check]` | the identifier normalizer: gives each foreign listing in a theme graph one spelling, its ticker with the exchange suffix |
| `src/map_status.py --root DIR --table FILE [--status S]` | the theme graphs with each company's screening status (`fail`, `pass`, `unknown`), joined by ticker from the screened table at read time, never copied into a map; a failed company stays a node with its reason; a company in the table and in no theme is listed when its status is not unknown, the rest counted; a stale row says so (`--selftest`; `scripts/companies.py`, `research/screened/`) |
| `src/selftest.py` | the module's proof (below) |

## Where its data lives
Everything is under one root, an argument to every script: in a fork, `data/input.coverage-map/` (private, §4.1: `data/` is one of
`scripts/leak-sweep.sh`'s data paths). Nothing under it leaves the fork, except a domain-level map, and that only
through the export schema (`scripts/export_schema.py`, §4.2 step 4).

| Path under the root | What |
|---|---|
| `domains/<slug>.md` | one domain map (schema below) |
| `companies/<TICKER>.md` | one company profile (schema below) |
| `cards/<TICKER>.json` | one company card, the breadth layer, built at most four companies to an agent task |
| `scans/<input-module-id>-<YYYY-MM>.md` | one theme scan of one input module for one month |
| `index/term_index.json`, `MAP_INDEX.md`, `sectors/*.md` | built by `map_index.py`, never edited by hand |
| `work_queue.json`, `WORK_QUEUE.md` | the queue, edited only through `map_queue.py`; the `.md` is its generated view |
| `merged.json` | optional: `{<old-slug>: {"into": <slug>}}`, so a merged domain is not queued again |
| `graphs/<theme id>.json` | one theme graph (schema below), checked by `map_graph.py` |

Two inputs come from outside the root, each an argument: the declared universe (`--universe`, written by
`scripts/build_universe.py` from SEC's `company_tickers.json` plus an exchange listing), which card refills draw from;
and the scan rules (`--scan-rules`), one entry per input module that scans:
`{"<input-module-id>": {"from": "YYYY-MM", "floor": "YYYY-MM", "seed": {...}, "id_pattern": "<regex>"}}`. A source's own
rules (its identifier check, its scan seed) are that source module's, never this module's. Without the universe file the
card step of a refill is skipped, and says so.

## Grounding rules (a file that breaks one does not pass `map_validate.py`)
1. **Every number carries an evidence id** `[E<n>]` that resolves to the file's evidence log: URL, a verbatim quote of at
   most 40 words that contains the number (or its inputs), the document and page or section, and the date loaded. A figure
   cited to a row whose quote does not hold it is refused (the wrong-row check).
2. **Primary sources first:** annual and interim filings, company investor pages, regulators, standards bodies. A
   third-party market size is allowed only labelled `THIRD-PARTY EST (<publisher>, <year>)`.
3. **Competitors come from the company's own filing where it names them.** Otherwise cite who says so. Never infer a
   competitor from a ticker list.
4. **No invented shares or ranks.** Unknown is a typed gap from §2.4's registry with what was searched:
   `N/A·NOTFOUND (not disclosed; searched ...)`. A code outside the registry is refused. An estimate you compute is
   `CALC` with its inputs. "Leader" needs a source.
5. **Dates:** every figure says its period (FY25, Q2-26). A figure older than 18 months is labelled `STALE`.
6. **No open questions.** A gap is a typed N/A, never "TBD", "to check", "?".
7. **Relevance tiers** (company to domain):
   - `core`: the domain is at least 30% of revenue, **or** the company is a top-5 player by a cited share or rank;
   - `partial`: 5-30% of revenue, or a named product line with disclosed revenue or a cited position;
   - `peripheral`: under 5%, or an indirect link (key supplier, key customer, adjacent product), with the link stated.
   The tier always cites the evidence that sets it. Being named as a competitor in someone's filing is not enough for
   `core`: it shows the company is in the domain, not that it is top-5 or that the domain is 30% of its revenue.
8. **Nothing about anyone's book.** No file carries a holding field (`held`, a quantity, a cost, an account). A criteria
   status appears only as a per-set reference the fork computed, `"criteria": {"<set-id>@<version>": "<ref>"}`, never a
   verdict written in by hand.
9. **Themes are keyed by input module:** `"source_themes": {"<input-module-id>": ["<theme>", ...]}`.

## Domain file (`domains/<slug>.md`)
A JSON front-matter block, then the body:
````
```json
{"type": "domain", "slug": "ex-office-stationery", "name": "Office stationery makers", "parent": "ex-consumer-goods",
 "source_themes": {"input.news-digest-example": ["T1"]}, "aliases": ["stationery", "ring binder"],
 "companies": [{"ticker": "EX-AAA", "name": "Example Stationery Co", "tier": "core", "role": "binder maker",
                "position": "largest binder maker by its own count [E1]", "exposure": "62% of revenue [E2]", "listed": "EX-XCH"}],
 "related_domains": ["ex-label-printers"], "as_of": "2026-01-16", "run": "<the pass's id>", "verified": false}
```
````
Body sections, in order: `## What it is` · `## Value chain` · `## Market` (sourced or typed N/A) · `## Players and
position` (company | ticker | role | share or rank | exposure | edge | latest move | E-ids; a private player's ticker is
`PRIVATE`) · `## Competitive dynamics` · `## What news moves it` · `## Criteria notes` (per-set references the fork
computed, or "none computed") · `## Gaps` (typed N/As) · `## Evidence` (`| E1 | url | "quote" | doc, page | YYYY-MM-DD |`).
A fork's domain file is not an exportable map: its company list is the fork's own choice, and its `position` is a rank.
The exportable form is DomainMap/1 (`scripts/export_schema.py`), whose company list is a selection from the declared
universe and whose companies carry sourced facts only.

## Company file (`companies/<TICKER>.md`)
Front matter `{"type": "company", "ticker", "name", "listing", "country", "aliases", "domains": [{"slug", "tier",
"exposure", "position"}], "competitors", "criteria", "as_of", "run", "verified"}`. Body: `## Business mix` ·
`## Position by domain` · `## Competitors` · `## Key numbers` · `## What news moves it` · `## Gaps` · `## Evidence`.

## Card (`cards/<TICKER>.json`)
`{"type": "card", "ticker", "name", "exchange", "cik", "sector", "industry", "aliases", "what_it_does" (with [E#]),
"segments": [{"name", "revenue", "pct", "period", "e"}], "domains": [{"slug", "tier", "why"}], "competitors_named":
[{"name", "ticker", "e"}], "key_numbers": {"revenue": {"value", "period", "e"}, ...}, "customer_concentration",
"criteria", "evidence": [{"e", "url", "quote", "doc", "loaded"}], "as_of", "run", "verified"}`. A card is the minimum
that makes a company linkable; a company that matters to a domain also gets a profile.

## Theme scan (`scans/<input-module-id>-<YYYY-MM>.md`)
Front matter `{"type": "scan", "module": "<input-module-id>", "period": "YYYY-MM", "items_total": {...}, "clusters":
[{"name", "n", "domain" | "new_domain", "ids": [...], "leaders": [...]}], "as_of", "run"}`, then a table. Every cluster
holds its items' ids, which the source module's `id_pattern` checks.

## Theme graph (`graphs/<theme id>.json`)
One theme of a theme list (central's is `research/THEMES.md`; a fork may keep its own in the same shape) mapped along
its value chain, from the materials to the services:
````
```json
{"theme": "T1", "title": "Office supplies move to thermal labels",
 "layers": [{"id": "T1.paper", "name": "Paper and label stock", "tier": "materials",
             "why": "the mechanism tying this layer to the theme, in a sentence or two",
             "sources": ["https://filings.example.org/ex-1"], "sic": ["2670"], "domains": ["ex-office-stationery"],
             "companies": [{"ticker": "EX-AAA", "cik": "9000001", "role": "binder maker"},
                           {"ticker": "EX-FOO.DE", "listing": "foreign", "exchange": "XETRA", "role": "paper mill"}],
             "excluded": [{"ticker": "EX-DDD", "reason": "carries the code but makes cords: no link to the theme"}],
             "sic_deferred": [], "no_listed": ""}],
 "edges": [{"from": "T1.paper", "to": "T2.sensors", "why": "a shared supplier"}]}
```
````
- **Tiers:** materials, components, equipment, systems, software, infrastructure, services or end-market. A graph needs
  at least six layers over at least four tiers, materials among them, and infrastructure or services.
- **Companies:** a US listing gives its ticker and CIK, both as the declared universe has them; a foreign listing gives
  `listing: foreign`, its exchange, and a ticker with the exchange suffix (`map_ids.py` writes it).
- **SIC completeness:** a layer lists the SIC codes it covers; every universe company with one of them is then listed
  in the theme's graph or excluded from the layer with a reason. A code shared by two of a layer's companies must be
  listed, or (above `--defer-min` companies) deferred with a reason, which the report shows as coverage debt.
- **Links:** an edge names layers of any graph; `domains` names domain files. A link to nothing fails the check.
- **What a graph is not:** no screen, no buy list, no verdict and no holding field; like every file under the root it
  stays in the fork.

## Quality gate
A task is `done` only when its file passes `map_validate.py`, and `verified` only after an adversarial verifier re-loaded
its sources and every issue was applied or rebutted with evidence (the worker's Verify and Fix phases). Unverified files
are `"verified": false` and the index says so.

## Proof
`python3 modules/input/coverage-map/src/selftest.py`: the validator's mutants (the kind's `invented-number` and
`wrong-row` among them) still fail; from the invented root in `fixtures/root/`, copied beside an empty `TESTS/`, the index
builder builds an index and the linker links one headline; refills keep to four instruments a batch; no output carries
a holding field, even when an input was given one; the scripts name no path outside their root; and the graph check, on
the invented root plus `fixtures/graph/` (theme graphs, a theme list and a universe with SIC codes), passes the complete
map, fails each planted dangling link (an edge, a layer's domain, a related domain, a card's domain, a theme id, an
orphan graph), fires each coverage rule on its planted case, and reads NOT CHECKED (exit 2) without a universe;
`map_ids.py --selftest` fixes each listing form and reports what it cannot. `src/selftest.py --only graph` runs the graph
cases alone. Each of those checks,
switched off on a copy, is a `harness-selftest.sh` mutant. Its equivalence with the scripts it was ported from was run
once, outside this template, on the same invented root; the graph check's and the normalizer's likewise (step 8b).

## Its honest limits
- The tiers and the "position" text are the researcher's reading of cited evidence; the validator checks that they are
  cited, not that the reading is right. The worker's verifier is the check on that.
- The linker matches aliases as written: a headline that names a company by a word no file lists is not linked.
- A theme scan is only as complete as its source module's listing for the month.
- The graph check proves a graph is linked and covers its codes, not that a layer belongs: the `why` and its sources are
  the researcher's, and the worker's verifier is the check on them. Without SIC codes in the universe, R6 and R7 are
  NOT CHECKED.
