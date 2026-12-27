# DESIGN.md: the public tool, rebuilt as five layers of modules

**Status.** The adopted design: §8.3 step 0 (Phase 1, this design alone) is done, and every row of §7 is chosen but
two, 5d (iii) and 10d, which §7.2 sets out with their options, each held at its recommended default until it is decided.
Nothing in it is built until its own step of §8.3, each step its own PR with its own
test. **Amended 2026-12-26: the built steps ship as release 0.1.0 (a pre-release since 2026-12-21), and what is not built yet is listed in [`TODO.md`](TODO.md), each row with its acceptance check, to be tackled gradually in the open.**
Passages marked NEW, "does not exist" or "today" describe the tree on the day the design was written; what is built is in
[`catalog/INDEX.md`](catalog/INDEX.md), and what is open is in [`TODO.md`](TODO.md). The licence base is MITNC-1.0 (OQ 2, amended below).

**The core and its appendices.** This file is the core: each section's purpose, rules, decision-bearing tables and
interface facts, and §7 with every row, option and default (where a section states a rule in full, the row
points to it, and each open row keeps its plain question). This file and its eight appendices under `design/` are NEW;
each appendix is linked from the sections it serves:
[`design/runtimes.md`](design/runtimes.md) (§1.2 A-B), [`design/notifiers.md`](design/notifiers.md) (§1.4),
[`design/profiles.md`](design/profiles.md) (§1.6 and the quick path of §6), [`design/modules.md`](design/modules.md) (§1.1's evidence lines and its fund-holdings kind, §2, §5, §8),
[`design/criteria-detail.md`](design/criteria-detail.md) (§3, with §3.7's worked cases and nested fixtures), [`design/more-sets.md`](design/more-sets.md) (§3.3's thirty-four sets of the search before launch), [`design/ethics-sets.md`](design/ethics-sets.md) (§3.1's B7 and B11, §3.3a, §3.5's example (4), §3.6's
scaffolds, §3.7's disposal and fund look-through detail, §6.1's Group C and §6.2's disposal at setup) and [`design/onboarding-eval.md`](design/onboarding-eval.md) (§1.5, §6.1's Group H, §6.3).

**Terms used below** (each set out in full in the section named):
- **set**: one published screen, or an operator's own, packaged as data (§3.2-§3.3): `dic-screen` is Darul Iftaa
  Chicago's (DIC's), `fcna` the Fiqh Council of North America's, `aaoifi-ss21` the Shariah Standard 21 of AAOIFI (the
  Accounting and Auditing Organization for Islamic Financial Institutions), `psx-meezan` the Pakistan Stock Exchange's
  screening text with Meezan, `msci-islamic-m` MSCI's Islamic M-Series index method, `gpfg-ethics` the ethical
  guidelines of Norway's sovereign fund (GPFG), and more in §3.3 (forty-seven screening sets at launch, thirty-four
  of them in [design/more-sets.md](design/more-sets.md)). A **screening set** applies ratios and rules;
  an **overlay** only excludes activities ("no defence", say), at most with a rule to give away the matching share of
  profit (a disposal rule, OQ 4b), and applies on top of what the screening sets decide, unless the operator ranks it
  in the policy (§3.7, OQ 4d (ii)). A **policy** says how
  two or more screening sets combine: all must pass, or ranked, nested if the operator wants (§3.7).
- **block**: one test every set fills in its own way, such as B1 (debt) or B7 (excluded activities) (§3.1).
- **open term** and **interim**: a word a set's text leaves undefined (FCNA never says over what period its debt ratio
  is measured), and the cautious rule applied until it is decided (§3.6, `_CORE.md` §C5).
- **typed gap**: a coded reason a number is missing, such as `N/A·NOTOOL` (no tool could compute it this run) (§2.4).
- **fork** and **central**: each user's own private copy of the template, and the shared public repository it comes
  from (§4). **kind**: a type of module, such as `prices` or `analyst` (§2.2, §5).
- **domain-level map** and **per-company record** (OQ 8 (b), §4.2): a domain-level map is one domain (an activity, such
  as makers of office stationery), its company list taken whole from a public registrant list cited with its URL and date,
  and for each listed company sourced facts only, each with its URL, quote and `as_of`; it leaves a fork only through
  the **export schema**, the check `/contribute` runs on everything a fork sends. A per-company record is anything a fork
  wrote about one company outside such a map (its queue and watch rows, its notes, research on a company it chose, a
  verdict or a status); it never leaves a fork. A **set-scoped finding** (row 7, 8c) is not one: it is written for
  central to a fixed schema that carries nothing of the fork's book, and leaves only through `finding_check.py` (§4.2
  step 4).
- **tiers** and **routines** (set out under "How to read it", below): R0 code only up to R5 a browser add-on, R1
  being one chat; W the weekly monitor, X a deep dive, D discovery, M the book review, Q allocation, B the weekly brief,
  S the code-only screen job.
- **Lane 1** and **Lane 2**: evidence and append-only records a run commits straight to `main`, and a change to a
  standing decision that waits for a human to merge it (§1.0).
- **OQ** and **row**: a row of §7, one design choice with its options and its default; every row is chosen (§7.1) but
  5d (iii) and 10d, which are open (§7.2), each with a recommended default that applies until the row is decided.

**Design choices and their defaults.** Every row is chosen but two; the full rows are in §7.1. The list gives rows
1-12 and 13b, then the points those rows raise and the rows of the added parts, each explained for a reader new to the
project, with an example, and last the two rows still open, whose options and recommended defaults are in §7.2.

*Chosen (rows 1-12 and 13b; each row in full in §7.1):*
- **1** names: a neutral tool name; the publishers and the fund named.
- **2** MITNC-1.0 (amended 2026-12-20; MIT when chosen) plus a condition of use: `README.md` and NEW `CONTRIBUTING.md` state a contribute-back rule that is not a
  licence term and that no code checks; contributions come in under MITNC-1.0, inbound = outbound, so later versions can be
  relicensed while contributed code keeps the notice and Section 2 of `LICENSE` (LICENSE §1; how: 2a). A method built in a fork (a module, set, eval case or
  script) reaches central by PR, the path the condition of use expects (§5).
- **3** a set is on only when the operator opts into it; with none chosen, DIC applies, printed in setup's summary and
  every report header, never silent.
- **4a** two policies in one grammar (§3.7): `all`, an intersection and the default, and `waterfall: ... > ...`, its
  ranks read highest first; a group of either kind may sit inside the other.
- **4b** purification: each set's amount is printed and q.12 picks which is owed, none preselected; a set whose
  `framework` is not `religious` may carry a B5 rule, labelled `disposal`, with `attribution`, `profit`, `holdings_date`
  and `companies`, a fund's amount computed from its holdings file (§3.1, §3.7).
- **4c** conduct follows the policy, at each level of a nested one.
- **5a** every published set read in full from its current edition ships, the index methodologies and the GPFG
  guidelines among them: at launch 47 screening sets, all enableable (§3.3's quality rule); a set not so read is a 5c
  candidate, never a shipped package; more as their texts are read (§3.2-§3.3).
- **5b** `topic-rulings` ships; a ruling a set's own text states lives in that set's package instead (§3.6).
- **6a** a tradebook holds a playbook and curated reading, the reading by reference (§1.3).
- **6b** the investment case is required on every buy or add ticket by default; the operator may turn it off at setup.
- **7** central stores sourced facts per company, as the per-company content of domain-level maps (row 8), and, kept
  apart from those facts, set-scoped findings: one company's reading under one named set, with that set's verdict (§5,
  8c); no verdict of central's own: each fork computes its verdicts with its opted-in sets (§3.7) and exports none, except inside a set-scoped finding
  written for central under one set, which code recomputes and which carries nothing of the fork's book (§4.2 step 4); step 11's
  content bar for the release (P5) is chosen.
- **8** (b): domain-level maps leave a fork through the export schema, world-only; per-company records never do (both
  terms are defined above). A set-scoped finding is written for central, world-only by construction (8c).
- **9a** port the theme list (research themes, no companies), the graph check (dangling links in the coverage map) and the
  audit counter (re-derives a run's `AUDIT` line), in that order; any further port is an ordinary PR through §8.2 and
  the leak gates, merged under 12a.
- **9b** port every script or skill that can meet §8.2 (§8.1 lists them).
- **9c** the verifier eval, two gates: every change to it meets the house minimum (fixed cases, rubric, deterministic
  scorer, baseline, one caught mutant); release requires the full bar (12+ cases across the three verdicts, two caught
  mutants, a cold read).
- **10a** central kinds for the wrapped existing parts (§2.2's kind list), plus the reserved `analyst` and `social` schemas.
- **10b** a clean-room price module.
- **10c** a summary notification by default.
- **11a** gate 7 (run by hand: no CI) checks citations only; re-derivation is gate 8, the maintainer's review step; NEW, the `new-info` PR kind
  (§5), which also carries set-scoped findings; a one-chat (R1) pass is never usable.
- **11b** `INPUTS/standard.md` is Lane 2, in each fork.
- **12a** the maintainer merges every central PR; delegation per layer starts once two graduated modules exist in it.
- **12b** each layer has its own bar (strict for shared research and criteria values, standard for evaluation types and
  fixtures), and one end-to-end check, NEW `scripts/e2e_check.py`, runs across every layer (§5).
- **12c** five graduation tests for a fork module (probe, wall, missing capability, egress, no schedule).
- **13b** `quick` reads, never researches: S's numbers (code, no model), then one capped, high-reasoning pass on the
  operator's own engine over what central already holds for each name (§1.6).
- **Lane 1 and Lane 2** apply in forks, where runs happen; central has no runs and takes every change as a PR (§1.0, §5).

*Chosen as well (each row in full in §7.1):*
- **2a. How the licence rule is made true (NEW).** *Amended 2026-12-20: the base licence is now MITNC-1.0 ("MIT + NO CLAUDE", `LicenseRef-MITNC-1.0`, source-available, not OSI open source), by the maintainer's decision; read "MIT" below as the earlier choice, with inbound = outbound unchanged and contributed code keeping the notice in `LICENSE` and Section 2 (NO CLAUDE EXCLUSION) flowing down to every later version (`LICENSE` §1).*
  A project under MIT may later change the licence of new versions;
  the question is whether contributors sign anything. *Example:* a year from now the project wants to release version
  2 under a stricter licence. Chosen: contributions come in under MIT, as GitHub's terms already make the default, said
  out loud in `CONTRIBUTING.md`, so later versions may take other terms while contributed code keeps the notice and Section 2 (amended 2026-12-20: MITNC-1.0, `LICENSE` §1); no
  contributor signs anything (no CLA, no copyright assignment, no DCO sign-off); earlier releases stay under the terms they were made under (not legal
  advice).
- **3a. Does choosing only an ethical set count as choosing (NEW)?** DIC applies when nothing is chosen. *Example:* an
  operator picks only "no weapons". Chosen: yes, any chosen set counts, so that operator gets no Islamic screen they did
  not ask for; an ethical set is a criteria set like any religious one, and `framework: ethical` is a label (§3.3a). The
  cost: such a fork has no financial screen at all, so a heavily indebted bank that makes no weapons reads `PASS`; setup
  says so before the yes, and setup's summary and every report header print `no screening set chosen: overlays only (no
  financial screen)` (§1.3).
- **4d. Points of the multi-set rules (NEW), at every depth of a nested policy:** in a ranking, a test passes to a
  lower rank only where the higher one "has no value" for it; what counts as no value, the unit that passes, how ethical
  sets join, whose sale rule applies when two sets fail a held name, (v) what a set inside a group does about a test
  only its partner has, and (vi) how a lower-ranked set's entry and stay thresholds combine with a lead's.
  *Examples:* (i) `waterfall: dic-screen > psx-meezan` with no price this run: DIC's debt test (over market cap) cannot be
  computed, PSX–Meezan's (over total assets) can; (ii) "no defence" beside a DIC-first ranking, where DIC never fails
  defence alone; (iii) FCNA ranked first with its debt window undefined: does only the window pass down, or the whole
  debt test; (iv) a held name failing two sets that give different sale deadlines; (vi) a held name at 31% of market cap
  under DIC's "< 30%", ranked above MSCI, whose 33.33% stay threshold would keep it. Chosen: a gap the run met stays a
  gap (hold, never add); only a test the higher set's own package marks absent (`—`), `N/A·NOT SOURCED` or open passes
  down, field by field; with two failing sets, the earlier sale; inside a group, a test only one member has binds only
  that member; (vi) is asked at setup, its three options shown on `EX-CO10`; and an ethical set binds on top as an
  **overlay** unless the operator ranks it in the policy at setup (§3.7, §6.2).
- **4e. A disposal rule's details (NEW).** A B5 rule with `label: disposal` needs a value for each of its fields
  (which profit, which holdings file, which companies, which attribution). *Example:* under `ethics-defence`, a $150.00
  distribution from `EX-ETF1`, whose holdings file puts 4.3% of its weight in excluded companies, gives $6.45. Chosen:
  distributions and realised gains (each loss counted as zero), the latest holdings file before the event (at most 31
  days old), the companies the operator names plus those the fork's ledger already fails, the whole company's weight;
  for a company held directly, the whole gain of a lot sold while the rule names it (vii). The line is an estimate,
  labelled `DISPOSAL (<set-id>), estimate`, printed with what the tool could not compute and booked to `adjustment.md`
  (Lane 2) as an estimate line, which no total, ticket or report counts as owed; the tool never pays.
- **5c. The candidate sets not yet read (NEW).** A set ships only once its full current text is read; a find that
  cannot be read in full is a candidate, added when its full current text is read and transcribed; the catalogue has no
  size limit (47 sets at launch, all enableable). The search before launch ran on 2026-11-15, over other index
  publishers' and data vendors' Shariah series, the Gulf exchanges other than Dubai's and the wider Middle East and North
  Africa, South and Southeast Asia and Africa, and scholarly institutions' own published screens (an institution's own screen for `psx-meezan`'s
  lineage included), with the second SECP-approved process. Thirty-four sets were read in full
  ([design/more-sets.md](design/more-sets.md)), Deoband's own Darul Ifta and `secp-sgr` (Pakistan's regulator's notified
  levels, S.R.O. 1348(I)/2023) among them. All thirty-four ship, and the regulation under which screening methods are approved stays in `psx-meezan`'s cover. Six stay candidates, each with the read that would ship it, the second SECP-approved process
  (`alhilal-sa`) among them; two finds were not reached; thirteen texts read are recorded as not sets (criteria-detail
  §3). (`ojk-des`, Indonesia's regulator's list rule, and `fr-idealratings`, a second FTSE Russell series, ship as sets,
  §3.3; `dsn-mui-135`, the fatwa OJK's rule applies, is that set's religious basis, recorded inside its package.)
  *Example:* the regulator's press release says that process screens quarterly on the latest financial information; its
  posted 2024 criteria have been read, but not the method the regulator approved, so it has no values to ship yet.
  Chosen: each candidate is added when its full current text is read and transcribed; what is left is the candidates'
  reads (§3.3, §8.3 step 11).
- **5d. How a set is shown current, and a newer edition after launch (NEW).** §3.3's quality rule needs a read showing
  the edition current. *Example:* a regulation has no list of editions, only later instruments that amend it; and a
  publisher may issue a new methodology after launch. Chosen: a regulation is current while its issuer's own page, read
  on a stated date, shows it in force and names no instrument amending or repealing it (so `ojk-des` ships); and a set
  is held in two versions at most: a newer edition, or an instrument that amends or replaces a regulation, is read in
  full and ships as a new version naming its edition exactly, beside the previous one; new setups and the default take
  the newer; a pinned fork keeps its version and is offered the move; a third edition takes the oldest out of central;
  until the newer is read, a pinned package says so on every verdict line (§3.3).
- **8c. A set-scoped finding: its schema and privacy floor (NEW).** A contributor may publish to central one company's
  reading under one named set (rows 7, 8 and 11a). *Example:* a contributor sends `EX-CO3` under `dic-screen@0.1.0`:
  debt at 24% of market cap and interest income at 1.2% of revenue, each with its filing's URL and quote, `PASS`, and
  two sourced lines for and two against buying; the PR shows the contributor's handle beside that company and that set.
  Chosen: one fixed schema (a company central's maps already hold, one `<set-id>@<version>`, each test's sourced value,
  the verdict, short sourced reasoning with the case for and against, dated by the filings' `as_of` only; nothing about
  a holding, size, other criteria, another set, a portfolio, a run or the fork), its verdict recomputed by code at gate
  7; `/contribute` says before the export that the PR shows the handle with that company and set; a company the
  contributor's own patterns name is stopped by their own sweep, with no exemption, whether the finding is new or
  supersedes one (§4.2 steps 5 and 7); a finding drafted by `/contribute --finding` in the fork's private
  `data/findings-drafts/`, on its own branch; a set-version bump carrying a finding to the new version only where code
  recomputes the same verdict from its own values ((iii)(b)).
- **10b-ii. Which price source the price module reads.** *Example:* a page serving split-adjusted month-end closes under
  terms that allow a script to fetch them; no source's terms have been read. Chosen: fixtures only now, then one public
  source once its terms of use are read and cited.
- **11a-ii. The `new-info` PR kind's details (NEW).** Central's research has to take in corrections and new sources
  without carrying anyone's private records. *Example:* a set's publisher posts a new edition, or a filing restates a
  figure central holds; a contributor opens a PR with the new document's URL and the changed passage. Chosen: a
  `new-info` PR on content central already holds, every citation re-fetched at gate 7 (by hand: no CI), one claim re-derived by the
  maintainer, the old fact kept with its date; never a per-company record from a fork (row 8 (b)).
- **12d. What a sponsor owes after merge.** *Example:* a graduated module's source changes its page format and the module
  starts failing. Chosen: the sponsor answers its issues and fixes or disables it for six months, a starting figure a
  later change may revise.
- **13. Profiles (NEW).** A profile is a ready-made bundle of settings, from `quick` (the S job's numbers by
  code, then one capped, high-reasoning reading on the operator's own engine of what central already holds, never a
  research pass) to `full` (every module); one word settles the setup questions it covers, and only a measured NEW
  `tokens.json` may state its cost. *Example:* someone who wants five holdings checked picks `quick`, answers ten
  questions, and gets S's numbers (code, no model) and one capped reading of what central holds on each name: its finding
  under the chosen set, with the case for and against buying. **What a newcomer gets at launch:** under `quick` with no set chosen (so DIC), DIC's two market-cap ratios are `N/A·NOTOOL` (no price module), and a name's reading is its DIC finding where DIC's track holds one (built at §8.3 step 11 on the companies central's domain-level maps hold), else `N/A·NOFINDING`, with `standard` offered (before step 11, `quick` does not exist); under `quick`
  with a set whose ratios sit on total assets (`psx-meezan`, `ftse-yasaar`, `sc-malaysia-sac`; `ojk-des`'s debt test),
  those ratios are decided from the balance sheet, and still no operating company passes until a finding under that set
  supplies income and activity values that re-verify (13g). Under `standard`, the W run's model reads what the company
  sells and its spot price from a cited quote page, as `PROMPTS/W_weekly.md` does today; DIC's 36-month average needs 36
  cited month-end values, so a name passes under DIC only where that run sources them, and is otherwise `N/A·NOTOOL`, a
  hold, until a public price source's terms are read (10b-ii (a)). So today's cheapest path to a pass is `standard`, its cost unmeasured (§1.6).
  Every `quick` run's last report ends with an offer to bring the data up to date: which findings are stale or missing,
  what a refresh gains and costs, and an approximate token figure; it never starts that refresh, and taking it up today
  means moving to `standard` (§1.6). Rows 13a-13n.
- **14. Ethical options (NEW).** Opt-in overlay packages (§3.3a): the scaffolds `ethics-banking`, `ethics-defence`,
  `ethics-insurance`, `ethics-sfr` (single-family rental homes held at scale) and `ethics-weapons`, and the
  common-concerns pack; no kosher package ships (14e), and no BDS list set ships (14g), B11 staying for a list set a fork
  authors. An operator may tune an ethical set's amounts in their fork, the tuned copy being the fork's own edition,
  `<set-id>+local` (§3.3a). *Example:* a defence-electronics maker passes DIC (defence alone never fails there) but fails
  an operator's own "no defence" rule. Rows 14a-14l.
- **15. Claude on an API key (NEW).** Claude Code run headless and billed to a key keeps its hooks (R2, ships
  centrally); a runner on the Messages API has none (R4), and central ships it too, marked `experimental`, each refusal
  a hook would make rebuilt in the runner's own code and no model tokens spent on its own checks (§1.2 B). *Example:*
  `run_headless.py --routine W --cap-usd <n>` on the operator's own machine. Rows 15a-15e.
- **16. Notifier channels (NEW).** Which channel says a brief is ready is a setting in NEW `RUNNERS/notify.json`:
  the GitHub issue, email, a chat webhook or a push service (§1.4's table; the Claude apps' own notifications stay
  local). *Example:* a phone push saying only "a brief is ready" with a link,
  against an email saying "3 things need you this week". Rows 16a-16g; 16f's (a) names the platforms (the chat presets `slack` and `discord`, both off), and every
  channel and body mode is the operator's to change in `RUNNERS/notify.json`.
- **17. The cold-newcomer eval and a module scaffold (NEW).** Five persona cards play newcomers to `/onboard`, scored
  by checks such as `terms_glossed` and `confusion_recovered`; NEW `scripts/new_module.py` starts a module from the
  kind's entry in NEW `schemas/kinds.json`. *Example:* a
  pretend newcomer asks "what is a numerator line?", and the eval checks the interview explains it and writes `TBD`
  rather than a guess; `new_module.py --kind analyst` writes a module skeleton with its tests. Rows 17a-17k; the bars
  17d and 17e leave to measurement are set from the baseline's spread.

*Still open (§7.2), each with its recommended default applied:*
- **5d (iii). A fork pinned to a version central has removed (NEW).** Under 5d's two-version rule a third edition takes
  the oldest version of a set out of central. *Example:* a fork still pinned to `ojk-des@0.1.0` after two later
  amendments of OJK's rule were read and shipped. Default: the fork keeps its own installed copy, which goes on working,
  and each verdict line under it prints `version removed from central (<date>); move to <newer>` until the operator
  moves. The row also counts a correction under one edition (it replaces that edition's version) and keeps a removed
  version's findings, dated, under its path.
- **10d. Kinds for the parts §8.3 step 2 wraps (NEW).** Step 2's test admits each wrapped part by its kind; without this
  row, §2.2's list names no kind for the hooks, the cold agents, the audit scripts or most skills (the kinds it lists
  for them are this row's default). *Example:* `leak-sweep` has no kind,
  so step 2 cannot admit it. Default: NEW wrap kinds for parts that already run (`audit`, `agent`, `hook`, `boundary`,
  `positions`, `browser-queue`), each `active` and not `fork_first` (§2.2); it leaves three wrapped parts without a kind
  (`pre-trade-refresh`, `harness-selftest.sh`, `routine-scope-guard.yml`).

*Closed:* **8a** and **8b**, both about exporting per-company records, which row 8's choice (b) removes; §7.1 lists
them as closed, and §7.2 keeps their ids.

**How to read it.**
- **NEW** marks what does not exist today; **already public** marks what ships in the template today (restructured, not
  ported).
- Paths are relative to the template's root. Every other path (not NEW, not marked already public) is checked against
  the template; a port is named by its role until it ships.
- **Routines** (from `RUNNERS/routine_<letter>.md`): W the weekly monitor of what is held, which also grades past
  signals; X a deep dive on one queued instrument (a no-op on an empty queue); D discovery of instruments not held; M the
  review of the book over a 37-day window (fortnightly); Q allocation, quarterly and on a large deposit; B the weekly
  plain-English brief, which does no research; S (NEW, §1.6) the code-only screen job, which `quick` follows with one capped
  reading pass on the operator's engine.
- **Tiers** (§1.2): R0 code only (NEW); R1 one chat; R2 Claude Code with agents and its hooks; R3 R2 plus a browser and
  a second model; R4 any model by API, no Claude hooks; R5 a browser add-on.
- **Port decisions.** *P1* to *P8* are chosen decisions on what the template ports, by layer:
  - research and inputs: *P1*, the research scripts port, each through §8.2; *P2*, the knowledge map's coverage scripts
    port, their themes keyed by input module so that any input module can feed them (§8.2);
  - criteria: *P3*, the 13 topic rulings port, rewritten world-only; *P4*, the two balance-sheet rulings (lessor lease
    receivables, contract assets) port world-only with their reasoning as §3.6 states it, each passing §8.2 and gate 8;
  - tests: *P5*, the fixture registry (the template's real-company fixtures included) grows to step 11's release
    bar; *P6*, the verifier's eval ports with an invented case set and ships under OQ 9c's two gates;
  - boundary: *P7*, the evidence gate stays private; *P8*, central has no auto-merge rule: every central PR is merged
    under 12a.
- Quotations are publishers' texts or the template's own files, verbatim.
- *OQ 4a* and the like name a row of §7: a design choice, its options and its default.
- Criteria values carry the URL their repo source gives, or a URL fetched from the publisher's page in 2026-11
  (marked *F*), or `N/A·NOT SOURCED`. A value with no public source is written as an open term of its set, never filled in.
- **Dates** in file names are those of already-public files; dates in §3 are publishers' editions.
- **Naming.** Made-up instruments use the templates' `EX-` prefix. No other company or ticker is named: only criteria
  publishers, and the scholars whose published answers DIC's hierarchy cites (§3.2), as `REFERENCE/` does:
  - religious standard-setters: Darul Iftaa Chicago (DIC), the Fiqh Council of North America (FCNA), AAOIFI;
  - one exchange's screening text (PSX, with Meezan);
  - index-methodology publishers, some of them listed companies: MSCI, S&P Dow Jones Indices, FTSE Russell (its Yasaar,
    FTSE IdealRatings and FR IdealRatings series, with their Shariah boards), and STOXX, cited only for why it does not
    ship;
  - regulators' and exchange boards' screens: the Securities Commission Malaysia's Shariah Advisory Council, the Dubai
    Financial Market's Fatwa and Sharia Supervisory Board, and Indonesia's OJK, whose rule applies DSN-MUI's fatwas
    (their texts served by the Indonesia Stock Exchange); Pakistan's SECP, whose regulation approves PSX's method, and
    PSX's own notices; Darul Ifta Birmingham, searched as a candidate;
  - one sovereign fund's ethical guidelines (Norway's GPFG: the Ministry of Finance's guidelines, and the list its
    manager NBIM keeps);
  - the ethical sets' publishers: USCCB; CJLS and OU, cited only for why kosher does not ship; Wespath; a
    consumer-ethics publisher; MSCI's Screened methodology; the UN human rights office, AFSC and the BDS movement; GAO, a
    Senate committee and one state's code;
  - the SEC, for its ETF rule; for the licence, the texts of the Open Source Initiative, the Apache Software Foundation,
    the FSF, the DCO and opensource.guide; and GitHub, the host the template runs on.

  The platforms §1.4's channels deliver to are named (row 16f (a)): Slack and Discord for the two chat presets and ntfy for
  the push service, beside GitHub, with the facts from their pages in [design/notifiers.md §8](design/notifiers.md#8-platform-names-oq-16f). The index publishers and the fund are named: the choice of row 1 (§7.1).

---

## 1. The five layers and their sublayers

### 1.0 What every layer keeps

These invariants are not modules. A module that breaks one is refused, or admitted only as `leads_only` (§2.4).

| Invariant | Where it lives today (already public) |
|---|---|
| Every number is fetched this run, with an E-id, a full URL and a verbatim quote; or carried (`⟨LEDGER:…⟩`); or computed from tagged cells (`⟨CALC:E3/E7⟩`); or a typed `N/A·<REASON>`. E, LEDGER and CALC are the three tag namespaces, "and only three"; N/A is a typed value. | `PROMPTS/_CORE.md` §B2, §B3, §B4 |
| Four instruments per pass (one researcher prompt, one agent task), never sixteen. **Why:** one weekly prompt that asked for every holding and every column at once made 2 real tool calls and wrote a 38-entry evidence log that looked perfect, almost none of it fetched; chunked to four per pass, it went from 29% to 83% honestly sourced. The cap is per agent task, not per run: sixteen names run as four tasks of four, in parallel. | the prompts; `LESSONS.md` §1 |
| A table of honest N/As is a successful run; an invented number is a failed run; below 70% sourced-rate the run is stamped `LOW CONFIDENCE — DO NOT ACT` and `run_usable: false` | `_CORE.md` §B8 |
| **Two lanes.** Lane 1: evidence and append-only records (run reports, the run log, themes, the scorecard) commit straight to `main`; a bad run adds a bad record, which is itself useful. Lane 2: anything that changes a standing decision (screen verdicts, trades, theses, the watchlist, purification, holdings; NEW, OQ 11b, the fork's `INPUTS/standard.md`) goes through a PR a human merges. A run can propose a decision, never make one. Lane 1 and Lane 2 apply in forks, where runs happen; central has no runs and takes every change as a PR the maintainer merges (§5). | `RUNNERS/_SHARED.md` § Two lanes; `lane2-guard.sh`; `scripts/git-hooks/pre-push` |
| A run never schedules anything | `.claude/hooks/no-schedule.sh` |
| Every prompt change is A/B tested against blind cold judges with a planted canary; every skill has an eval with fixed cases, a rubric, a deterministic scorer, a baseline and a mutant it must catch. | `ab-test` skill; `.claude/skills/*/evals/`; `scripts/skill-evals/evalkit.py` |

**Profiles never relax an invariant (NEW, OQ 13).** A profile (§1.6) only chooses which modules, sets and routines are
on; every row above binds every profile, the cheapest included (a script's number carries its E-id, URL and source row;
a gap is a typed N/A; a run under 70% is `run_usable: false`; a standing decision only through Lane 2; nothing scheduled
from inside a run). A profile spends fewer tokens by running less, never by checking less.

### 1.1 Input layer

**Contract (§2.3):** an input module takes a `section:SourceRequest` (what to fetch and why, the permitted access, the
privacy class) and gives a `section:EvidenceBundle`: evidence lines, typed gaps and research leads. Its purpose is to turn
the outside world into evidence lines and research leads: it fetches, records what it could not reach, and reasons about
nothing. A script that runs agents to write, tier or verify what it fetched is therefore a reasoning module (§1.2), even
when it serves an input sublayer (the coverage worker is one). Which input kinds a fork reads is the operator's choice
(Group E, §6.1), among the input kinds of `schemas/kinds.json` (§2.2): `news-digest`, `filings`, `prices`,
`knowledge-map` and `fund-holdings`, with `analyst` and `social` reserved.

| Sublayer | What it emits | Ships centrally; first module |
|---|---|---|
| News digests (`news-digest`) | items `kind: article` or `kind: blog`; theme **leads** (a reason to fetch, never a number) | NEW `modules/input/news-digest-acm/`, from already-public material: the § Mandate example, the **method** of `REFERENCE/acm_discovery_2026-09-03.md`, the source-neutral D and W prompts, `LEDGER/themes.template.md`. The company rows it writes in a fork never leave the fork as records (OQ 8 (b)); central's company research is the per-company content of domain-level maps, each fact re-verified with URL and quote, never its rankings (a ranking against a mandate is a verdict, kept in forks, OQ 7). NEW (OQ 9a, first): the research-theme list, themes only, the first shared research central holds |
| Knowledge map (the coverage graph) | news-term index; headline → domain → company links; a shared work queue; kind `knowledge-map` (OQ 10a), `leads_only` (§2.4) | the four coverage scripts (index builder, news linker, work queue, validator) as NEW `input.coverage-map` (P2; §8.2), with NEW (OQ 9a, second) the map's graph check; the worker, which runs agents, is NEW `reasoning.coverage-worker`. Only domain-level maps go to central, world-only, through the NEW export schema, their company lists from a public registrant list; per-company records never leave a fork (OQ 8 (b), §4.2) |
| Fund holdings → constituents (NEW, row 4b) | items `kind: fund-holdings`: one row per constituent of a fund the fork holds (`fund`, `as_of` from the file's own date column, `identifier`, `ticker`, `description`, `quantity`, `weight`, the file's `url` and `sha256`, an E-id per row); evidence, not leads | NEW `input.fund-holdings-file` (a deterministic script): fetches the issuer's holdings file named in `INPUTS/sources.md`, parses CSV, XLSX or an HTML table, keeps only the rows of the file's own date, requires the weights to reconcile to 100.00% (`sources.example.md`'s rule), and snapshots the raw file under `data/` (which funds a fork holds identifies its operator; `DATA_RE` gains `data/` at §8.3 step 4b, before the module first writes there). A login or challenge page is `N/A·PAYWALL`; a fund outside the SEC's daily-disclosure rule is `N/A·NOTFOUND`; SEC Form N-PORT data is a quarterly second source (`--source nport`). Its mutants, eight: its own five (`stale-rows`, `top-n-truncation`, `wrong-date`, `invented-weight`, `name-only-match`), plus §2.4 check 3's `invented-number` and `wrong-row` and check 5's `exfil-position`. The kind is OQ 10a (i)'s: the look-through already runs as M's step M4, which reads holdings by model today. It feeds M4 (whose "top-25" is replaced by the whole file, a prompt change through `ab-test`), Q, `max_single_effective` and §3.7's B5 amounts on fund holdings |
| Filings and financial facts | XBRL facts and filed lines, each with an E-id | the SEC screen's fetch half (already public, `scripts/sec_balance_sheet_screen.py`); `input.filings-history` (each value with its 10-K accession; P1); the events port and the kill-test's fact fetcher (OQ 9b) |
| Company publications, transcripts | IR pages, call transcripts, with source identity | rows in the sources seam (`INPUTS/sources.example.md`, already public) |
| Prices | dated closes; month-end series for averaged windows | NEW clean-room `input.prices-monthly`, kind `prices` (OQ 10b): month-end closes with split handling, written fresh from public documentation (§8.3 step 3b); fixtures now, then one public source once its terms are read and cited (10b-ii) |
| The user's own positions | holdings rows, harvested by the user | template and procedure only: `INPUTS/portfolio.example.md`, `harvest-portfolio` (already public) |
| Restricted documents | a queue of pages only a logged-in browser reaches | the queue template and drain procedure, needing `browser`: `LEDGER/browser_queue.template.md`, `drain-browser-queue` (already public) |
| Analysts | items `kind: analyst`, with attribution and access status | a reserved kind: item schema, no module (OQ 10a); the first adapter is built in a fork (§5) |
| Social media | items `kind: social`, `claim: statement`: what its author said, never that an allegation is true | a reserved kind, schema only, fork-first |

**Sources** stay configured in `INPUTS/sources.md` (Seam 2: one row per vendor, with its failure mode) and its § Mandate
(Seam 4: `PRIMARY` / `SECONDARY` / `CADENCE`, the floors, `BENCHMARKS`); NEW, each row gains a `module` column
(`id@version`). A key is an environment-variable **name** in the manifest, never a value in a committed file (as
`SEC_USER_AGENT` is today). **Provenance:** the evidence line keeps `_CORE.md` §B2's format and gains NEW fields
`module`, `kind`, `access`, `url`, `quote` and `as_of`; **the analyst item** (NEW schema) adds `access` (`public` |
`licensed` | `paywalled`), `licence`, `publisher`, `author` as printed and `claim: statement`. A rating or target is what
the note said, never a fact, and a figure in it is `THIRD-PARTY EST`; a licensed note is `privacy: private`, quoted by
the one sentence needed, and never leaves (examples: [design/modules.md §1](design/modules.md#1-evidence-lines-examples-and-the-analyst-item-core-11)).

**A scaffold for new modules (NEW, OQ 17g).** A contributor never starts a new kind from an empty
folder: NEW `scripts/new_module.py`
writes a complete, honest skeleton from the kind's entry in `schemas/kinds.json` (manifest, invented fixtures, a stub that
emits only typed gaps, an eval with the kind's cases and mutants), and NEW `modules/NEW-MODULE.md` is the guide (§2.1,
§5); it is a script, so it costs no model tokens, and the reserved `analyst` kind is its end-to-end test (§8.3 step 2c).

**Checks on an input module's output (v1).** The bundle is a report section, not JSON (§2.3); at admission its eval runs
the kind's mutants (§2.4); at run time NEW `scripts/evidence_to_citations.py` refuses an E-line missing a NEW field,
naming a kind outside `schemas/kinds.json`, or of `kind: analyst | social` without `claim=statement`, then writes the
citations JSON, on which `verify_citations.py` must exit 0 for immutable documents (exit 3, unreachable, goes to the
human). A wall or a login is `N/A·PAYWALL` with its E-id, never worked around.

### 1.2 Reasoning layer

**Purpose:** from evidence, produce findings, criteria verdicts and the audit line, under §1.0. A reasoning module is
enabled by the capabilities a fork records for its hosts (the `probed:` and `stated:` lines below), which the tier table
(R0-R5) groups into presets. A new module of a kind marked `fork_first` (beyond the kind's wrap), or any module of a
kind missing from `schemas/kinds.json`, starts in a fork and graduates (§5), with one exception, the Messages-API runner
central builds (B below).

**Sublayers:** (1) orchestration: the routines, and the coverage worker (§1.1), a multi-agent script that writes and
verifies the knowledge map (`workflow`, `subagents`); (2) engines: NEW kind `engine`, its first module wrapping Claude
Code as it runs today (OQ 10a), its second the Messages-API runner central builds (§1.2 B, 15b), any other engine starting
in a fork; (3) deterministic scripts: no model reads a number
that code can pull; (4) the cold panel in `.claude/agents/` (already public): `cold-auditor`, `blind-judge`,
`adversarial-verifier` (verdicts `SURVIVES | FALLS | UNRESOLVED`), `evidence-reconciler`, `run-executor`; (5) audit:
`traced_share.py`, `verify_citations.py`, and NEW (OQ 9a, third) the run-audit counter, which tallies each run's `AUDIT`
line over time (§8.3 step 8b).

**Capabilities, not brands (NEW).** A module requires capabilities: `chat`, `http_fetch`, `shell`; `repo_write` (push to
the fork's own remote); `git_hooks` (git's pre-push wall, which works without Claude; granted only when installed, §4.3
gate 6); `claude_hooks` (SessionStart, PreToolUse, PostToolUse and Stop; the probe fires one of each, since
`session-start.sh` installs the pre-push wall); `subagents`; `workflow`; `browser`; `second_model`; `scheduler`; and
(NEW, OQ 16) `repo_actions`: the fork's Actions enabled, GitHub-authored actions allowed, the workflow token with
`issues: write`, Issues on (the four conditions of `SETUP.md` §3c), probed with the commands `/routines` step 4 runs, not
on the onboarding host. Setup writes `probed:` lines in `OPERATOR.md` § Environment for what a probe exercised on the
host running `/onboard` (Group 0 already separates observed from said, q.29), and `stated:` lines for what the operator
says the **run host** has. The routines' cloud host has no browser and no Agent tool, so its line comes from the answers
(q.26, q.29), never a probe; a run host the operator controls is probed there (`probed:run-host`, A below). **A module is
enabled only when every capability it needs is on the line for the host that will run it.** The tiers are presets of
capabilities, not a ranking:

| Tier | Capabilities | Can carry | Cannot carry |
|---|---|---|---|
| **R0** code only (NEW, OQ 13k) | `shell` `http_fetch` `repo_write` `git_hooks` (± `scheduler`, from a CI schedule the operator sets up) | the deterministic scripts only: the SEC screen, NEW `screen_to_evidence.py` and `criteria/evaluate.py` (§1.6), `verify_citations.py`, `traced_share.py`, the leak sweep; the only tier with no model tokens at run time: `quick`'s S job runs its numbers step here, while `quick`'s reading step runs on the operator's engine (§1.6) | every prompt and routine (each needs `chat`); any block that needs reading (B3 revenue classes, B7 activities, B8 counterparties, a `review` line's note); the cold panel; Claude hooks (git's pre-push wall only); a gap a model would have closed stays typed |
| **R1** chat only | `chat` | drafts only: manual passes of at most four instruments from pages the user pastes, each logged `tool=manual-paste` (NEW, §B1) with its URL and quote; `offload-bulk` kits pasted by hand; criteria comparisons | **an R1 pass is never `run_usable` and never writes Lane 2** (OQ 11a, chosen): a pasted price can never be re-verified (§2.4). No scripts, hooks (the human is the lane guard), scheduler or browser queue |
| **R2** agent harness with Claude hooks | `chat` `http_fetch` `shell` `repo_write` `git_hooks` `claude_hooks` `subagents` `workflow` (± `scheduler`) | all six routines W X D M Q B; the five cold agents and workflows in interactive sessions; skills and their evals; the eight hooks; every script; A/B tests | logged-in sources and the browser queue (`N/A·PAYWALL`); a second model family (a cold agent is a fresh context of the same family, not an independent system) |
| **R3** agent harness, browser and second model | R2 + `browser` + `second_model` | R2, plus the browser queue, logged-in sources the user is entitled to, and second-model drafts (many-row kits, long reasoning over sources) | second-model output as evidence: a draft until its numbers are re-fetched or re-derived, its URL+quote pairs pass `verify_citations.py` (exit 0) and a cold skeptic has read it; a wall bypass |
| **R4** API runtime | `chat` `http_fetch` `shell` `repo_write` `git_hooks` (± `scheduler` from the user's own cron) | the scripts; the prompts as text; the offload JSON contract; git's pre-push wall; central's Messages-API runner (§1.2 B), whose own code makes each refusal a hook would | **Claude hooks** (`lane2-guard`, `leak-guard`, `no-schedule` and the other five), so no hook refuses early; skill evals as built (they run inside the Claude harness); a cold panel unless the runtime has one; a central runtime adapter other than the Messages-API runner (any other graduates from a fork) |
| **R5** browser add-on (to R2 or R4) | + `browser` | draining the browser queue; pages a cloud fetcher cannot reach; logged-in sources the user has accounts for | bypassing a bot wall, CAPTCHA or login (`N/A·PAYWALL`, never a workaround); acting alone as an orchestrator, a calculator or a verifier |

**How the engine is paid for is not a tier (NEW, OQ 15).** `reasoning.claude-code` runs under one of two **auth modes**,
both R2 when the run host passes the hook probe:

| Auth mode | What pays | Where it can run | Scheduler | Spend stop |
|---|---|---|---|---|
| `subscription` (today) | a Claude plan login | interactive sessions; cloud routines (`/routines`) | the cloud routine platform, created by `/routines` with the operator present | the plan's own usage limits |
| `api-key` (NEW) | a Claude Console API key, per token | the operator's own machine or CI runner, through NEW `run_headless.py` | the operator's own OS scheduler or CI schedule, installed by the operator (who writes a workflow file is OQ 13l) | three layers, all required (A) |

**One operator, one account (NEW).** The design assumes one operator running one fork, on one account of each
engine and host it uses: one Claude login or one Console key for a run (§1.2 A removes every other credential first), one
GitHub account. Every default, preset, check and channel is built for that one account, and an operator who works across
several accounts does so in their own fork, outside what central ships or tests.

The cloud routines cannot use a key (cloud sessions *"always use your subscription credentials"*, [authentication][cc-auth]
F), so an `api-key` operator runs them on a host they control, probed there; the cloud host can only be `stated:`.
**Never `--bare`:** bare mode skips hooks, skills, subagents and CLAUDE.md, while a `-p` run without it runs the project's
`.claude/settings.json` hooks even in an untrusted folder ([headless][cc-headless] F), which keeps this path at R2; the
launcher and the probe refuse `--bare` and `--settings '{"disableAllHooks": true}'` ([design/runtimes.md §1](design/runtimes.md#1-why-the-cloud-routines-cannot-bill-a-key-and-why-never---bare)). **An engine
module (NEW kind `engine`)** takes `section:ResearchPlan` (at most four instruments per agent task, the pinned set
versions), runs the shipped prompt and routine files as text, and gives `section:ResearchResult` in `_CORE.md`'s format,
its `TOOLS` block (§B1) naming the engine; `reasoning.claude-code` names the account classes `claude-plan` and
`claude-console`, one of which must be present, and the key `ANTHROPIC_API_KEY` by name (manifest: [design/runtimes.md §2](design/runtimes.md#2-the-engine-modules-manifest)).

**A. Running headless on an API key (NEW, OQ 15a).** A launcher that runs Claude Code headless on a key under a hard
spend cap, generic and admitted like any module. Its rules (every flag with the fact it rests on, the probe's six checks, the 17 test cases: [design/runtimes.md §3](design/runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a)):
- **One run, never a loop:** NEW `modules/reasoning/claude-code/src/run_headless.py` (standard library) starts one routine
  as one `claude -p` in the fork's root and returns when it ends; restarting is the OS scheduler's or the operator's job.
  It reads three NEW § Environment lines, names and numbers only: `engine_auth: api-key`, `api_key_from:` (a keychain
  item or `env:ANTHROPIC_API_KEY`) and `spend_caps:` (per-run and monthly dollars, the ledger path).
- **Never passed:** `--bare`, `--dangerously-skip-permissions`, `--settings` carrying `disableAllHooks` or `apiKeyHelper`.
  Always: `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB=1`, the routine's allow list on the command line, no permission prompts, a
  model id read from the models page at setup (an unseen id is refused), the version floor checked.
- **The key** is read by name at launch, set only in the child's environment, never in argv, never printed; a missing key
  stops the launch with exit 2 and never falls back to a login; competing credentials (a bearer token, the cloud-provider
  switches, every other inherited `CLAUDE_CODE_*`) are removed first, so nothing bills another account.
- **The spend cap, in three layers, all required;** a prompt instruction is not a cap. Per run, `--max-budget-usd`; per
  month, the ledger `data/reasoning.claude-code/spend.jsonl` (a private-data path), which refuses a run when
  `month_total + cap_usd > month_usd` and books a crashed run at its full `cap_usd`; server side, a dedicated Console
  workspace's monthly limit, recorded `stated: workspace_limit=yes`. `--cap-usd` above `per_run_usd` is refused. No
  default number ships (OQ 13j): the first smoke run runs under a small cap and prints its measured `total_cost_usd`.
- **Unattended rules, in the prompt and checked after the run:** never end the turn while an agent the run started still runs;
  never stop to ask (write `NEEDS A HUMAN`); end only when done or blocked. NEW `headless_check.py` marks a run
  **INCOMPLETE** (writing `NEEDS A HUMAN: incomplete headless run <id>`) on an agent call with no result, an error or
  missing `result`, or a needed tool denied; an INCOMPLETE run is never `run_usable`. A watchdog (NEW `max_minutes`; 30
  minutes of silence) sends SIGINT, then SIGTERM 60 seconds later, to its own process, by PID only.
- **The hook probe makes it R2, not R4:** `run_headless.py --probe`, on the run host at setup and after each Claude Code
  update, under a small cap, passes only if all four hook events fire, the no-schedule wall blocks, the scrub hides the
  key and the model matches; it then writes `probed:run-host claude_hooks api-key <version> <date>`. A failed probe grants
  nothing: on that host the routines do not run.
- **Scheduling is the operator's act:** `/routines --local` (NEW) prints the crontab, launchd, systemd or CI lines and
  never installs them; `no-schedule.sh` closes NEW gaps (`schtasks /create`, `at <time>`, a `Write` or `Edit` adding
  `schedule:` or `cron:` to `.github/workflows/*.yml`, which conflicts with §1.6's quick setup: OQ 13l; a session calling
  `run_headless.py`), and the launcher refuses itself under `CLAUDE_CODE_CHILD_SESSION=1`: a run never starts a run (OQ
  15e). CI stays `stated:` until the probe passes there (15c); long work stays interactive R2 in v1 (§8.2, 15d).
- **The key never enters the tree:** `scripts/leak-sweep.sh` gains a built-in `[secrets]` pass at every `private_fork`
  scope that refuses a literal key assigned to `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN` or `CLAUDE_CODE_OAUTH_TOKEN`, a
  committed `apiKeyHelper`, and the key's own value (reporting `file:line` only); no prefix regex ships (the format is
  `N/A·NOT SOURCED`); GitHub's secret scanning is a recommended second wall, never relied on.
- **Tests** run on a stub `claude` and a stub key store; only the probe calls a model; each new check is broken once on
  purpose to prove it fires.

**What a fork adapter must meet to graduate (NEW, the minimum; [design/runtimes.md §4](design/runtimes.md#4-what-a-fork-adapter-must-meet-to-graduate-new-the-minimum)).** Every adapter catches
`invented-number` and `paraphrased-quote` on invented fixtures in the maintainer's central run (no CI), names its `egress` hosts (allowlisted on the
operator's yes; `exfil-position` caught, §2.4), never schedules itself, and writes Lane 2 only as a PR. **R4:** the
shipped prompts unchanged (an edit through `ab-test`); every number an E-line from a logged fetch or script, never the
model's memory; after every pass `traced_share.py`, `evidence_to_citations.py` and `verify_citations.py` (exit 0);
`git_hooks` required. **R3:** `offload-bulk`'s contract, `leads_only`, its one-JSON reply reconciled before ingest; no
central module requires `second_model`. **R5:** fetch and quote only (no orchestration, arithmetic or verdict), the
browser queue and nothing else private, a wall `N/A·PAYWALL`, a NEW `wall-bypass` mutant caught.

**B. A runner on the Messages API directly (R4; NEW, OQ 15b),** for an operator who wants no Claude Code. Central
ships the runner itself, NEW `modules/reasoning/messages-api/` (a second module of the `engine` kind), marked
`experimental`, with its `CONTRACT.md` and its `conformance/` kit, and merges it only once it meets the requirements
below (detail: [design/runtimes.md §5](design/runtimes.md#5-b-a-runner-on-the-messages-api-directly-r4-new-oq-15b-and-what-ships)). It is the one module of a `fork_first` kind central builds without graduation (§5).
**Each hook's guard is code in the runner,** since no Claude hook runs there: its own stop before each request when
`spent + projected(request) > cap`, from a dated `prices.json` refused when older than 90 days; every response's
`usage` booked to the ledger the `spend_caps:` line names, the one A books to, so one monthly cap covers both engines; only client-side tools narrower than a shell (`fetch`, `run_script` within the
manifest's `scripts/*.py`, `read` within `reads`, `write` within scope), a server-side fetch or search result
`leads_only` until re-fetched; no git in the model's tools (a deterministic `commit_run` refuses Lane 2 paths on `main`
with the `pre-push` `LANE2` regex and opens a PR); no scheduling tool, and its own `CLAUDE_CODE_CHILD_SESSION`-style
refusal; the leak and scope checks run as code before `commit_run` commits; `no-cap`, `month-exhausted`,
`key-in-file`, `self-schedule`, `fallback-billing` and `projected-overrun` caught; its model id from the models page at
setup (q.26's rule). **Its own checks spend no model tokens:** its conformance kit runs against a recorded, mocked API
(zero tokens), and a run adds no model-graded check of its own: the routine's own prompts are its only model requests. **What a
run costs:** its model tokens are billed to the operator's key at the provider's prices, under the per-run and monthly
dollars of the `spend_caps:` line (as A); no default number ships (OQ 13j), and its first smoke run, under a small cap,
prints the cost the ledger booked; the conformance kit and the runner's own checks cost nothing. Checking a run's quality
afterwards is the operator's job, or that of the AI the operator already uses, by reading the run's files; reports come
back through an issue form (NEW) and improve the scripts. It is built at §8.3 step 2d. Central's own live test of it there
runs on a maintainer's key under a small spending cap, as step 2b's probe runs on a maintainer's host; an operator's runs
use the operator's own key and caps (A).

**What ships centrally:** the prompts and routine files, `offload-bulk`, the cold-agent briefs and hooks (already
public), the scripts of §8; under OQ 15a (a), the headless launcher, as the existing engine's second auth mode;
under 15b (a), the Messages-API runner itself, `experimental`, with its contract and kit: the one module of a
`fork_first` kind central builds without graduation (§5). **What starts in forks** (the fork rule, §5): the R1
manual-chat runner, any other R4 runtime adapter, any R5 adapter, any second-model adapter beyond `offload-bulk`. The
evidence gate never ships (P7).

### 1.3 Criteria layer

**Purpose:** the standard as data, opt-in, on the seam the template has: `_CORE.md` §C is *"loaded from
`INPUTS/standard.md`, never inlined here"*, and `INPUTS/standard.example.md` already has the format a set renders into
(§3.6), its Undefined terms under a `DETERMINATION HIERARCHY` (T1-T4) included.

**The rule.** Criteria are opt-in per set (OQ 3), and a package may still extend a parent and override single
fields (§3.6). Each block (§3.1) defines one measurement, field by field, and each set fills those fields with its own
values (§3.2-3.4), so two sets' verdicts on a company can be compared field by field (§3.5).

**Sets are opt-in, and DIC is the fallback (OQ 3).** The operator chooses any sets at setup, or none. With none chosen,
`dic-screen` applies, and the fallback is never silent: setup's summary and the header of every run report print `no set
chosen: DIC applies (the default)`, and `SETS:` records it (§3.6). Any chosen set counts as a choice, an ethical one
included (3a: an ethical set is a criteria set like any religious one, §3.3a), so an operator who picks only "no
weapons" does not get DIC's screen. Such a fork has no
financial screen at all: setup says so before the yes, and setup's summary and the header of every run report print
`no screening set chosen: overlays only (no financial screen)`; a name no overlay excludes reads `PASS` on the overlays' tests alone
(§3.7). DIC is the fallback because its package rests on the public REFERENCE determinations, each quotation re-checked
word for word against its page (R-det, with `REFERENCE/daruliftaa_determinations_citations.json`).

| Sublayer | What it is | Ships centrally |
|---|---|---|
| Building blocks | NEW `criteria/blocks.json`: one measurement definition per concept (§3.1), with a closed line vocabulary | the registry |
| Criteria sets | NEW `criteria/sets/<set-id>/<semver>/`: a set's value per block, its hierarchy, its attached rulings, rendered into `INPUTS/standard.md`'s format (§3.6) | DIC, FCNA, AAOIFI SS-21; per OQ 5a, PSX–Meezan, FTSE–Yasaar, FTSE IdealRatings, FR IdealRatings, the SC Malaysia SAC's screen, DFM's shares standard, OJK's list rule, MSCI M-Series, S&P Shariah and DJIM, every one read in full from its current edition and enableable (47 screening sets: the first 13, §3.2-3.3, and the 34 the search before launch read on 2026-11-15, [design/more-sets.md](design/more-sets.md)), and the GPFG guidelines as an overlay; NEW ethical sets (§3.3a), each adding exclusions and at most a disposal rule (OQ 4b). From `REFERENCE/daruliftaa_determinations_2026-10-11.md` and `fcna_ruleset_2026-09-02.md`, and the publishers' own texts for the new sets |
| Evaluation | NEW deterministic `criteria/evaluate.py`: classified lines with E-ids and the resolved packages in, `CriteriaEvaluation/1` out | the script, with a self-test and mutants; today nothing decides, since the SEC screen deliberately does not (*"Nothing here decides PASS or FAIL: INPUTS/standard.md does"*) |
| Topic rulings | determinations attached to blocks; a ruling fixes how a block's fields are read and never changes a threshold the set's text states (§3.6) | the ten already-public determinations (§1, §1A, §2-§9) in `dic-screen`; the 13 topic rulings and the two balance-sheet rulings, world-only (P3, P4), as `topic-rulings` (OQ 5b) |
| Hierarchy | each set's T1-T4 chain, as data | per set (today `standard.example.md` § Undefined terms; `_CORE.md` §C5) |
| Multi-set policy | what happens when two opted-in sets disagree (§3.7) | NEW (OQ 4a): `MULTI-SET POLICY: all` (the default) or `MULTI-SET POLICY: waterfall: <set-a> > <set-b>`, and nested groups such as `waterfall: all(dic-screen, aaoifi-ss21) > fcna`; the status `SPLIT`; the `DIFFERS` marker; the `OVERLAYS:` line (OQ 4d); today `_CORE.md` §C2.5 ("hold, never add") |
| **Research lenses and tradebooks** | a lens's `looks_at` (questions or metrics) and `tooling` (the script, skill or plugin bundle that computes them); a tradebook's playbook and reading list | NEW lens modules, a catalogue and tradebooks (below; OQ 6a), from P1's research scripts and the X thesis block |

**Lenses (NEW)** declare `looks_at` (the questions or metrics) and `tooling` (the script or skill that computes them), and
ship as a script, a skill or a plugin bundle with the same manifest. The first catalogue: screen per set
(`criteria/evaluate.py`); depth, long-run record and valuation-and-rank (P1's ports); thesis kill-test (the
port, and the X deep dive's `kill_condition`), activity lookups and events (OQ 9b's ports); citations
(`verify_citations.py`); and the **investment case** (OQ 6b, chosen): why the business compounds, evidence the edge is
real, valuation against growth, the next dated test, a kill condition, why it beats the core holding or waiting.
`LESSONS.md` §43 states it, X's X6 and X8 cover part, no shipped prompt requires all six, so it becomes a rule in the Q
and X prompts on every buy or add ticket, through `ab-test` (§8.3 step 10). **Required by default; off is an operator setting
(OQ 6b).** The setting is one line in `INPUTS/portfolio.md`
§ Constraints › Standing policy (operator-set, in a Lane 2 file, so no run can change it): `INVESTMENT CASE: required` (the default) or `INVESTMENT CASE:
off (operator's setting, <date>)`. `/onboard` Group D asks it, on by default (§6.1). A buy or add ticket made with it off
says so on the ticket, `INVESTMENT CASE: off (operator's setting, <date>)`, and never reads as if a case were made. Only
the operator's setting turns it off: no tradebook, profile or prompt can.

**Tradebooks (NEW; OQ 6a).** A
tradebook holds a **playbook** and **curated reading on investing**, as data in NEW
`tradebooks/<id>/tradebook.json` (schema §2.2). The playbook is row 6a's option (a), widened: `lenses` (which, in what
order), `entry` and `exit` (conditions on lens outputs and named triggers), `triggers` (a named price trigger, §C2.4; a
filing; an event), `sizing` (inside the fork's § Constraints and Q's allocation rules) and `ticket` (the buy-ticket
rules, from 6b's case). The reading is a `reading` list **held by reference, never as copied text**: each entry is a
title, an author as printed, a link, an edition, and what it informs (a lens, an entry or exit rule, or a ticket rule of
the same tradebook). Like a profile it only selects and orders: it never changes a criteria verdict (a name the fork's
sets do not pass is never an entry), never overrides a set's B6, never drops part of the investment case, names no
instrument and places no order (a ticket stays Lane 2, a human's to place). Central ships the schema and one example
naming no instrument; a fork's own tradebook, its reading list included, stays in the fork.

**Catalogue (NEW).** `module_check.py` generates `catalog/INDEX.md` from every central manifest (id, layer, `looks_at`,
capabilities, last eval result, maintainer); `/onboard` Group G picks
lenses from it. A fork's regenerated copy lists its private modules, so it never leaves the fork.

### 1.4 Output layer

**Contract (§2.3):** an output module takes the run's `section:OutputBundle` and its routes (below) and gives one of
the five outputs in the table below; it strengthens no claim and keeps each route's lane and privacy. NEW: every output
renders from one validated result bundle, and a renderer cannot add a fact, hide an unresolved criterion, change a
disposition or place a trade (none exists today; §8.3 step 10 builds them).

| Output | What it is | Lane | Never leaves a fork |
|---|---|---|---|
| **Ledger** | append-only state the next run reads: screen ledger, theses, watchlist, trades, adjustment (purification and, NEW, disposal, booked as an estimate, §3.7), signals, scorecard, themes, run log, last-run patch, x-queue, browser queue, allocation rules; the 13 `LEDGER/*.template.md` and the `validate-patch` hook ship (already public) | decision files are Lane 2 (the pre-push `LANE2` pattern: `screen_ledger`, `trades`, `theses`, `watchlist`, `adjustment`, `INPUTS/portfolio.md`); the rest Lane 1 | every filled `LEDGER/*.md` |
| **Run report** | the dated, audited record of one pass: `TOOLS` block (§B1), tables with `as_of` (§B4c), evidence log, typed gaps, `AUDIT` line (§B8), `FOR DETERMINATION` (§C5), NEW per-set verdict columns (§3.7), and NEW, a header line naming the sets and policy in force, which reads `no set chosen: DIC applies (the default)` when the operator chose none (OQ 3), and `no screening set chosen: overlays only (no financial screen)` when only overlays are on (3a); the format, `TESTS/EXAMPLE_RUN_W.md`, the `no-overwrite-run` hook and `traced_share.py` ship | Lane 1, append-only | every run report (`TESTS/RUN_*.md`) |
| **Trade ticket** | an instruction a human reads and places (the system places no orders): thesis and kill condition (X), sizing (Q), live repricing (`pre-trade-refresh`), the investment case on a buy or add, or `INVESTMENT CASE: off (operator's setting, <date>)` where the operator turned it off (OQ 6b), a tradebook's ticket rules (OQ 6a) | Lane 2 | every filled ticket; `LEDGER/trades.md` |
| **Digest** | the weekly plain-English brief, `DIGEST/20*.md`, written by routine B (`RUNNERS/routine_B.md`) | Lane 1 | the briefs |
| **Notification** | telling a human something needs them. Today `brief-notify.yml` posts each brief as an issue, the whole brief in the body, and `routine-scope-guard.yml` opens an issue on a scope violation; NEW (OQ 16): one renderer, `output.notify-render`, and channels (below) | n/a | every destination and credential (secrets by NAME); `BRIEF_MENTION`; `RUNNERS/notify.json` (NEW, private) |

**Liveness when routine B is off (NEW, OQ 13).** `README.md`'s *"A week with no brief means the system broke."* holds
only where the weekly brief (routine B) runs; under `quick` each S run writes `TESTS/RUN_S-<date>.md` and one `run_log.md` row, and the renderer posts its summary (dates, counts of names by status and the `NEEDS A HUMAN` count; no names or amounts) as the `s-report` event on `github-issue` (row 16g (a); its trigger and tests: [design/notifiers.md §1](design/notifiers.md)). A stopped S job writes no report, so it posts nothing: until a failed CI job is sourced as notifying anyone (`N/A·NOT SOURCED`), a missing S report is a coverage-list ✗ the next S run prints at the top, and 16d's no-brief alarm stays off in a `quick` fork (16d), so `quick` has no alarm for a stopped S job.

**Notifier channels (NEW, OQ 16).** The channel is a setting in `RUNNERS/notify.json` (the channels: the table
below). A notification is separate from a ledger write; a
notifier runs in the fork's own repo, so a brief never goes to central. Briefs name holdings and amounts, and a
scope-violation issue's path list can name an instrument (`TESTS/RUN_X-<INSTRUMENT>-<date>.md`). Five rules hold for every
channel (explained, with sources: [design/notifiers.md §2](design/notifiers.md#2-the-five-rules-explained)):
1. **One renderer; channels never read the brief.** NEW `scripts/notify_render.py` (standard library, no model) writes
   one body per mode; a channel receives only its mode's body and reads no repo file, so no module both reads private data
   and holds an egress host (`module_check.py` refuses one that does, §2.4 check 5).
2. **A summary is built from typed fields, never cut down from the brief:** a fixed template filled only with integers,
   ISO dates, routine letters and a few fixed words parsed from known places in the brief's format; no string from the
   brief is copied into a summary or link-only body.
3. **Fail closed:** an unparsable field is dropped; an unparsable brief, or a missing or unknown mode, gives every channel
   `link-only`; nothing ever falls back to `full`.
4. **Each channel has a ceiling:** a route's mode is the lower of the operator's setting and the channel's `max_mode`;
   `full` also needs `full_ack` in `RUNNERS/notify.json`, written by `/onboard` after saying the consequence out loud.
5. **Channels run in the fork's GitHub Actions, never in a routine** (OQ 16b): code fixes the body mode, while a routine's
   text is a model's and it posts as the operator ([routines][cc-routines] F). A failed channel never blocks the issue (the issue step runs first, as
   today: *"Nothing between finding a brief and `gh issue create` may end the step"*); it comments on the issue with the
   channel and the HTTP status, never the destination.

**Body modes and events (NEW; exact templates: [design/notifiers.md §3](design/notifiers.md#3-body-modes-and-events)).** `link-only`: one line, the date and a link to
the brief (which opens only for someone signed in with access), never a count, name, amount or deadline. `summary`: a
fixed template of typed lines (how many things need the operator, the earliest deadline, decisions and tasks waiting, whether each
routine ran, any `LOW CONFIDENCE` letters, the link), never an instrument, holding, quantity, amount, account, ticket
text, PR title or free text. `full`: today's body, up to 60,000 bytes, opt-in and capped by the channel. The mention
(`@<BRIEF_MENTION>`) goes on the GitHub issue only, and outside `full` the issue title is the template `Weekly brief — <date>`, never the brief's model-written heading. Events: `brief`, `scope-violation` (its summary is counts, the first
commit's 7-character sha and the restore text, never the path list or commit subjects), `channel-test`, and
`brief-missing`, sent by 16d's alarm (16d (a)), which exits at once in a `quick` fork.

**One default channel (NEW).** The default notifier is the single GitHub issue channel, on with no setup and
carried to email and the phone by GitHub's own notifications. Every other channel is off until the operator turns it on
at Group H; the chat webhook has one preset per platform, `slack` and `discord` (row 16f (a)), each off
until named there.

**The channels** (needs, hosts and why each default: [design/notifiers.md §4](design/notifiers.md#4-the-channels)):

| Channel | Status | Needs (secrets by NAME, set with `gh secret set <NAME>`) | Default mode | Ceiling (`max_mode`) | Ships |
|---|---|---|---|---|---|
| **GitHub issue** (`github-issue`) | already public; modes NEW | `github.token`; variable `BRIEF_MENTION` | `summary` (OQ 10c, chosen) | `full` with `full_ack` | central, default on; GitHub's own email and app carry it ([notifications][gh-notif] F), so it is also the zero-setup email channel |
| **Email over SMTP** (`email-smtp`) | NEW | `NOTIFY_SMTP_URL`, `NOTIFY_SMTP_USER`, `NOTIFY_SMTP_PASSWORD`, `NOTIFY_EMAIL_FROM`, `NOTIFY_EMAIL_TO` | `summary` | `full` with `full_ack` | central non-default, or a fork (OQ 16a) |
| **Chat webhook** (`chat-webhook`, one preset per platform: `slack`, `discord`) | NEW | `NOTIFY_SLACK_WEBHOOK_URL` or `NOTIFY_DISCORD_WEBHOOK_URL` (the URL is the credential) | `link-only` | `summary` | central non-default, off, or a fork (OQ 16a) |
| **Push service** (`push`, on ntfy) | NEW | `NOTIFY_PUSH_URL`, optional `NOTIFY_PUSH_TOKEN` | `link-only` | `link-only` on the public server; `summary` only self-hosted with a token | central non-default, or a fork (OQ 16a) |
| **Email through a mail connector** (`email-connector`) | NEW | none: a mail connector in a local Claude session; the recipient from local configuration (`scripts/notify_local.py`) | `summary` | `full` with `full_ack` | central non-default, off; for a fork whose Actions cannot run |
| **Claude's own notifications** | N/A for the brief | none | — | — | a fork (OQ 16c): local to the operator's sessions; no fetched source shows a cloud run notifying anyone |

`NOTIFY_*` names let `/routines` list secrets with `gh secret list` and never read a value; a sender refuses a URL whose
host is not in its `egress`; a private copy made with *Use this template* is not a fork, so its pushes run with its own
secrets (GitHub withholds secrets only from workflows triggered from a fork: [Actions secrets][gh-secrets] F). **`RUNNERS/notify.json` (NEW, OQ 16e; private, in `DATA_RE`)** holds channels, modes, events, `full_ack` and
`verified` dates, never a destination, and every channel and body mode in it is the operator's to change (row 16); with no file, or no `channels` in it, the result is `github-issue` at `summary`, the zero-setup path,
and `RUNNERS/notify.example.json` ships. `/routines` step 4 (extended) checks each channel's `NOTIFY_*` names and a
`verified` date, and reports a never-verified channel `UNVERIFIED`. The manifests, the file's shape and the test matrix
whose eight mutants prove a full body never reaches a `summary` channel: [design/notifiers.md §6-§7](design/notifiers.md#6-manifests-and-runnersnotifyjson).

**Output kinds (NEW):** `run-report`, `ledger-patch`, `ticket`, `digest`, `notifier`, each first module wrapping a part
that already runs (OQ 10a); the digest may fetch an open ticket's price, so check 5 applies ([design/notifiers.md §10](design/notifiers.md#10-output-kinds-and-the-digests-manifest)).

**Routes and the bundle (NEW).** A **route** is one `{output, module, destination, lane, privacy}` entry in
`section:OutputBundle`. Its body mode is the lower of the operator's and the channel's `max_mode`; `full` needs
`full_ack`; a mode that cannot be established is `link-only`; **a route to central is refused whatever its mode** (OQ 10c;
the broader rule "a route to anywhere outside the fork is refused unless its body is link-only" is not used, since it
contradicts `full`). In v1 the bundle is the report and patch (§2.3): `RunReport` (run id and routine, `TOOLS`, the plan,
the evidence log, tables with `as_of`, typed gaps, per-set verdicts and `COMBINED`, `FOR DETERMINATION`, `AUDIT` with
`run_usable`); `LedgerPatch` (per row its file, key, old and new values, their tags (E-ids, `⟨LEDGER⟩`, `⟨CALC⟩`) and its
lane); `Ticket` (instrument, action, size, price with `as_of`, combined status, `Sets at buy` and `Policy at buy` (§3.6),
thesis and kill condition, the investment case on a buy or add (or the line saying the operator turned it off, OQ 6b),
`APPROVED` or `PROPOSED`, `routine_B.md` rule 3);
`Digest` (the window, whether each routine ran, items that need the human with dates, each number's source);
`Notification` (destination, body mode, mention variable).

### 1.5 Setup layer

**Contract (§2.3):** the setup layer takes `section:SetupAnswers`, probe results and manifests, and gives the fork's files
(§6) and NEW `modules.lock.json`; its interview groups (0 and A-J, §6.1's table) write the fork's files, from identity,
positions and the screen to cadence, tooling, leak patterns and the host capability lines. It invents no answer, writes no credential value, and creates routines only through
`/routines` at the Then step, with the operator present. Which group writes which file (the capability lines that fix the
tier, the set and lens selections and § Goals among them) is §6.1's table.

**Sublayers:** the environment self-test (`scripts/harness-selftest.sh` exercises every hook's block and allow path); the
neutralised ledger scaffold; the interview; capability probes (`probed:`) and the operator's statements about the run
host (`stated:`); module and set selection; the coverage checklist. **Ships:** the extended `/onboard` and its extended
eval (§6). **First module:** `.claude/skills/onboard/` (already public), as `setup.onboard` of the NEW setup kind
`onboarding` (OQ 10a). `/onboard` is a Claude Code skill: it needs `shell` and `claude_hooks` to run at all, installs
git's pre-push wall itself (through `session-start.sh`), and grants `git_hooks` only once Group 0 records the wall
installed.

**The newcomer checks (NEW, OQ 17).** Setup is scored
through: (1) a cold-newcomer eval (§6.3): five newcomer personas, each played by a cold
model that knows only its persona card and what the interview tells it, scored on the files it leaves, on every question
it could not answer or had to guess, and on the tokens onboarding cost; (2) NEW `GLOSSARY.md` (OQ 17f): one or two
plain sentences for every project term an interview question uses (fork, routine, Lane 2, typed N/A, numerator line,
egress allowlist and so on), with a deterministic check (`terms_glossed`) that fails the eval when a question uses a
listed term with no gloss.

**What a cold read finds today** (one cold read so far: a seed, not an eval result; the terms by question:
[design/onboarding-eval.md §1](design/onboarding-eval.md#1-what-a-cold-read-finds-today-core-15)). The interview has 40 numbered items (q.1 to q.32, plus 1b, 2b, 6b, 13b, 13c, 15b, 26b and
30b) against the "~30-question interview" `README.md` promises; either the README says 40, or a lighter path
(§1.6) makes 30 or fewer true for most users. `SKILL.md`'s first line is *"The goal is full coverage, not a quick
start"*, the opposite of the low-token newcomer's goal. It has no branch for an operator who does not understand a
question, and none for one who stops halfway (§6.2). The terms it leaves unexplained seed the onboard skill's NEW `evals/JARGON.txt` (§6.3); the
live arm then finds the ones this read missed.

A user who has no Claude Code (R1, R4) sets up from NEW `SETUP.md` § Manual setup, the same groups as a checklist; NEW
`setup_check.py` scores the files it leaves, not the checklist's wording (§6.3).

### 1.6 Profiles: presets over the layers (NEW, OQ 13)

A profile fixes which modules, routines and jobs are on, which sets are offered and which engine runs any model step,
across every layer; `quick` keeps its numbers at R0 (code only, the S job) and runs one capped reading pass on the
operator's own engine (§1.2) over what central already holds. No measured token number appears here: no profile has been measured
(§6.3 designs the measuring), and the one cost example is illustrative arithmetic ([design/profiles.md §6](design/profiles.md#6-cost-on-an-api-key-illustrative-new-oq-13h-and-15)).

**What is true today** (read, not assumed; [design/profiles.md §1](design/profiles.md#1-what-is-true-today-read-not-assumed)): `scripts/sec_balance_sheet_screen.py` is
deterministic, classifies the latest balance sheet's rows, computes market-value ratios **only if a price or market value
is passed in**, never fetches a price, decides nothing, refuses to start without `SEC_USER_AGENT`, and covers SEC
registrants only; `scripts/run_s.py` turns its rows into each chosen set's tests with `criteria/evaluate.py`, and leaves a test
open where a row, a price or a reading is missing; `modules/input/prices-monthly` makes the month-end series and its
`quote_fetch.py` asks a quote service (US stocks, not yet run live); `verify_citations.py` and `traced_share.py` call no model;
`/onboard`'s goal is *"full coverage, not a quick start"*. So code pulls the balance-sheet numbers and applies the tests with no
model; what a company does is read by a model from the filing's own sentences and checked by `scripts/business_reading.py`.

**A profile** is a named, versioned preset of which modules are on, which sets are offered, which routines and jobs run,
the capabilities and tier the run host needs, and which onboarding questions are asked; it is data, not a module, and only
selects. Three ship, plus `custom` (OQ 13a):

| | **quick** (ready as shipped) | **standard** | **full** (every control) |
|---|---|---|---|
| For | a reading of what they hold or weigh, from what central already holds, under a token cap per plan of four names | weekly monitoring and a brief, on a plan or a key | the whole tool, as the template runs today |
| Tier; model tokens at run time | the S job at **R0**, no model (`s_zero_model_calls`, §6.3); then one **reading pass** on the operator's own engine (§1.2: R2 on a plan or a key, or R4 on the Messages-API runner), at its highest reasoning setting, token-capped and measured (§6.3) | R2; model tokens where code cannot decide, plus the W, B and X runs | R2, or R3 / R5 where `browser` and `second_model` are probed or stated; all six routines, lenses, cold reviews, the coverage worker |
| Inputs | the SEC screen's fetch half; the operator's holdings and watchlist; central's set-scoped findings and sourced facts on those names, read, never re-researched (§4.1) | + news digest and filings as W uses them | + knowledge map (`leads_only`), browser queue, graduated analyst/social adapters |
| Criteria | one set, the operator's choice from the catalogue; with none chosen, DIC applies, printed (OQ 3); the findings read are that set's track, DIC's shipped, others as contributors add them (§5) (an ethical bundle beside it: 13m; what Q6 says while no price module exists: 13n) | one or more, the policy asked (§3.7) | any sets, `topic-rulings`, user-authored values |
| Lenses | screen, citations; the finding's case for and against, as central holds it | + investment case | the whole §1.3 catalogue |
| Routines and jobs | **none of the six routines**; NEW job **S** (screen), by hand or on an operator-set CI schedule (13c, 13l), then NEW the reading pass, wherever the engine runs (13c) | W, B, X; D, M, Q off, one question each (13d) | W X D M Q B, as `routines.example.json` ships them |
| Outputs | the S report and its reading, `TESTS/RUN_S-<date>-read.md` (both Lane 1), the run's last report ending with the refresh suggestion (below); no ticket, no ledger decision (13f) | reports, ledger patches, Lane 2 PRs, the brief; tickets only from X | all five |
| Onboarding | about ten questions (§6.1), the engine among them (Q9): NEW `scripts/quickstart.py` (zero tokens, 13e) or `/onboard quick` | `/onboard`, every group offering "accept the template defaults" | `/onboard` with §6's additions |
| Notification | the S summary (its event: 16g) | the brief, `summary` (OQ 10c) | the brief, as chosen |

**What `quick` gives at launch, and what it costs (NEW).**
1. **The S report, on SEC registrants only** (limit (5) below). Under DIC, the set that applies when none is chosen, the
   market-cap tests are `N/A·NOTOOL` until a price source exists (10b-ii), so no operating company reads `PASS` under
   DIC; a set whose tests sit on total assets has those ratios decided from the balance sheet (13n).
2. **A reading only for names in the chosen set's track.** At launch the one track is DIC's, built at §8.3 step 11 on
   the companies central's domain-level maps hold (until then central holds no finding); every other name reads
   `N/A·NOFINDING`, with `standard` offered. How much of a typical book those maps cover is not measured.
3. **Under any set but DIC, no reading at launch:** that set has no track until contributors add findings under it
   (§5), so every name reads `N/A·NOFINDING`; DIC's findings are never carried to another set (row 3).
4. **An engine for the reading:** Claude Code on a plan or a key (R2, §1.2 A), or the Messages-API runner (R4, `experimental`, §1.2 B).
   `scripts/quickstart.py` alone, with no Claude Code, gives the S report only.
5. **Cost:** the S job uses no model tokens (`s_zero_model_calls`); the reading is one pass per plan of up to four names that have a finding, each plan capped at `budget.read_tokens`, and a name with none costs no model tokens. Its cost is unmeasured until §8.3 step 5b measures it and sets the cap; no figure is given before then.
6. **A sync push with exemptions:** central names every company its findings cover, so each upstream `findings/` file
   on a held or watched company blocks the fork's sync push (§4.2, Pulling) until an `[exempt] file::pattern` line
   names it. Setup writes those lines at Q10, for upstream-owned files only, and reads them back to the operator (§6.1);
   a finding merged later blocks a later sync push the same way, and the block names the file.

**What `quick` can NOT do,** printed at the profile question and stored in the profile's `cannot` field (explained:
[design/profiles.md §2](design/profiles.md#2-what-quick-can-not-do-explained)): (1) no research: the reading pass has no fetch, search or browser tool and reads nothing beyond
the S job's own SEC fetch and central's pinned findings and facts; no ticket, investment case or brief: it reads and
reasons, and the operator decides; (2) no reading where central holds none: a name with no set-scoped finding under the
chosen set reads NEW `N/A·NOFINDING` (central holds no finding on this name under this set), with `standard` offered
(`quick` runs no research pass itself); and a name passing every ratio still does not read `PASS` unless its B3 and B7 values come from
such a finding and re-verify this run (13g; `_CORE.md` §C2.1: *"`PASS` with `N/A` ratios is forbidden"*); (3) no
market-value test until a price source exists (what a newcomer gets at launch under each profile: row 13 of the design choices, above): DIC's spot **and** 36-month
average market-cap tests are `N/A·NOTOOL`, citing the `TOOLS` line "no price module", while a balance-sheet test (DIC's
illiquid floor B4) can be decided; (4) no `review` line or `checks` entry decided: the reading pass may explain one, but a
verdict resting on one stays `BORDERLINE` (§C2.5); (5) US SEC registrants only, others `N/A·NOFILING`, a bank's or
insurer's sheet lines to read, not a screen; (6) no logged-in source, browser or second model; Claude hooks only in a
reading pass whose engine is Claude Code (R2), while the S job has git's pre-push wall only, absent on a CI runner, so
the post-push scope check is the net (13c, 13c-ii); (7) `PASS-CERTIFIED` only with a named certifying board (q.10 rule
(i)), else `UNRATED`. So `quick` is a deterministic **pre-screen and line listing** followed by one capped reading of what
central already holds, honest about every block it could not decide; it can say `PASS` for a company only once a finding
under the chosen set supplies the blocks code cannot read (13g) and, for a market-value test, the prices module reads a
source. Today's cheapest path to a `PASS` is `standard`: its W run's model reads a cited spot price, and under DIC a name
passes only where that run also sources the 36 month-end values the average needs (else `N/A·NOTOOL`, a hold, until
a public source's terms are read, 10b-ii (a)), while a set whose tests sit on the balance sheet needs no price (13n); its cost is unmeasured, and `quick`'s
reading becomes the cheaper path wherever central's findings exist.

**The S job uses no model at any step** ([design/profiles.md §3](design/profiles.md#3-the-no-model-tokens-numbers-path-the-s-job-step-by-step)): NEW `scripts/run_s.py` reads the tickers from
`INPUTS/portfolio.md`, runs the SEC screen, takes prices once `input.prices-monthly` reads a source, turns each printed
line into an E-line and each ratio into a `⟨CALC:Ea/Eb⟩` (NEW `scripts/screen_to_evidence.py`), runs
`criteria/evaluate.py` and `verify_citations.py`, and writes `TESTS/RUN_S-<date>.md` and one `LEDGER/run_log.md` row,
committed `S-<date>: …`. "No tokens on numbers" holds in every profile (§1.2 sublayer 3), and the zero-model check
(`s_zero_model_calls`) covers the S job only. A seventh run letter is a contract change through `ab-test`: S has no
prompt, so for it only the scope guard and the report template change, while the reading pass's prompt,
`PROMPTS/quick_read.md`, is a prompt under §5's prompt row (`ab-test`, its canary caught).

**The reading pass (NEW; detail: [design/profiles.md §9](design/profiles.md#9-the-reading-pass-new)).** After the S job commits, NEW
`scripts/run_quick_read.py` gives the operator's engine (§1.2) one `section:ResearchPlan` per four names (§1.2's limit),
each holding only: the S report's lines for those names; for each name, central's set-scoped finding under the chosen set
at its pinned version (DIC's track when none is chosen), with the facts it cites (§4.1); and the operator's own rows for
it (`INPUTS/portfolio.md`, `LEDGER/watchlist.md`), which never leave the fork. Before the model runs, code compares
today's S numbers with the finding's values and hands in the result (`finding_drift`). Its prompt, NEW
`PROMPTS/quick_read.md`, asks for one reading per name: the finding's verdict under its set and its date; whether
today's numbers still agree with it; the case for and against buying as the finding states it; and, in closed forms whose
slots the engine fills (never free prose), what the finding leaves open, which test is nearest its limit, what the case rests
on, what would change it, and what the operator's book holds, every line tagged to the finding's id or `⟨LEDGER⟩`. **No research:** the task's tools read
those inputs only, with no fetch, search or browser, so its tokens are bounded by what central holds. It runs at the
engine's highest reasoning setting (the setting's name is the engine module's, `N/A·NOT SOURCED` until read from its
docs) under a token cap per plan, NEW `budget.read_tokens` in the profile file (a run's cap is that times its plans): no number ships; the cap is set from §6.3's measurement, the largest plan's use over at least three runs on a fixture of several plans, plus a 25% margin (a proposed figure, not a sourced value), and a run in which any plan goes over it is `INCOMPLETE` (`quick_token_cap`); on an API key, §1.2 A's dollar caps bind too. It
writes `TESTS/RUN_S-<date>-read.md` beside the S report, never into it, so the model can neither add nor alter a number
there. It is never a ticket, a ledger decision or the fork's verdict: the fork's own status per name is
`criteria/evaluate.py`'s, on this run's numbers and the finding's values that re-verify (13g); where the finding's
verdict and the fork's differ, both print, the fork's governing. With no engine named at setup, the pass is skipped and
the S report says `reading: not run (no engine)`.

**The refresh suggestion (NEW).** Every `quick` run's last report ends with an offer to load the latest data, as its
last section (the reading file, or the S report when no reading pass ran). Code writes it, never the model,
from the S run's filings, central's findings and `tokens.json`, since its figures are numbers (§1.0). It lists the
companies whose finding predates the newest filing the S job saw, and those with no finding; what a refresh gains (newer
filings read, a verdict on this run's numbers, a finding the fork could contribute back, §5) and what it costs (model
tokens on the operator's own engine, time, and a research pass in place of a reading); and an approximate token figure
per company and for the whole refresh: the research pass's measured tokens per name, from the fork's own `tokens.json`
runs of that pass (§6.3; none in a fork that has only run `quick`), else from the template's published baseline
(central's own `tokens.json` runs of that pass, which `README.md`'s profile table reads), else `N/A·NOT MEASURED`, which
is what it reads until central has measured that pass. The refresh it offers is the research pass `standard` makes for
a name with no finding (limit (2) above), on those companies. It never starts that pass: the operator decides. No
command runs that pass inside a `quick` fork (not designed), so taking it up today means moving to `standard`
(`/onboard --profile standard`, §6.2's upgrade). Its test is at §8.3 step 5b.

**Where the findings come from (NEW).** One default track ships: DIC-scoped findings (`dic-screen@<version>`) on the
companies central's domain-level maps hold, built at §8.3 step 11. Other tracks grow as contributors add findings under
other sets (§5's set-scoped finding row; its schema is 8c). The reading pass reads only the chosen set's track and never
carries one set's verdict to another: where the chosen set has no finding on a name, the name reads `N/A·NOFINDING`,
whatever another set's track holds (DIC applies only when no set is chosen, row 3). A finding, once merged, is kept with
its date when a newer one supersedes it, as its own dated file, and a track is per set version, a bump carrying a finding only where code recomputes its verdict unchanged (8c (iii)(b)) (§4.1; 11a-ii (iii)(a)).

**The profile file** is NEW `profiles/<id>.json` (schema §2.2; `quick`'s in full: [design/profiles.md §4](design/profiles.md#4-the-profile-file)): `tier`,
`requires`, `modules`, `sets` (`quick`: one catalogue set the operator chooses, `"max": 1`, or none, in which case DIC applies and is printed, OQ 3), `routines`, `jobs`,
`onboarding` (`ask`, `accept_defaults`, `not_asked`), `notify`, `cannot`, `measured`. `measured` is the latest
`tokens.json` run's path, or `null`; nothing else may state a figure. `quick`'s `tier` is its reading pass's engine tier
(R2, or R4 on the Messages-API runner), its S job carries `host_tier: R0`, and its NEW `read` block names the engine, the prompt and
`budget.read_tokens` (`null` until measured). `standard`'s `cannot`: no discovery, backtest or
allocation unless turned on, no browser sources (`N/A·PAYWALL`), no second model, no knowledge map; `full`'s: no wall
bypass, no order placement, no self-scheduling, which no profile can do. `quick`'s notifier is §1.4's renderer, `output.notify-render`, posting the `s-report` event on `github-issue` (row 16g (a)).

**Custom:** a change after the profile is chosen is an override in `modules.lock.json`, the profile line reading
`custom (from <id>@<version>)`, so an upgrade (§6.2) knows what was chosen on purpose. **Before `quick`:** `gh`
authenticated, `python3` (minimum version `N/A·NOT SOURCED`), git, a private copy (*Use this template → Private*), and
`SEC_USER_AGENT`, which sends the operator's name and a contact email to the SEC with every request; for a CI schedule, Actions
enabled, its minutes from the operator's allowance (13c) ([design/profiles.md §5](design/profiles.md#5-prerequisites-and-custom)). **On an API key** an operator pays per run, and the
caps make the worst month a known number (§1.2 A); a model change for a routine is a prompt change (13h); a plan's price
is `N/A·NOT SOURCED`; what an operator sees as a cost comes only from `tokens.json` (§6.3).

---

## 2. The module contract

### 2.1 Layout of one module (NEW), reusing the house eval layout

```
modules/<layer>/<module-id>/
  manifest.json          # §2.2; the module is refused without it
  README.md              # what it does, what it needs, its honest limits
  src/                   # scripts, prompts, declarative data
  fixtures/              # invented, or real-company fixtures accepted at gate 8 (P5)
  citations.json         # {id, tier, url, quote} for scripts/verify_citations.py (research modules)
  evals/
    cases.json           # fixed cases
    rubric.md            # what each check rests on
    score.py             # deterministic; uses scripts/skill-evals/evalkit.py (Checks, score_run)
    mutants/<name>/      # a deliberately broken copy and its TARGETS.md
    runs/<date>-baseline/results.json  # central runs only (§2.4); <date>-<label>, as every shipped run
    # optional, as some skills have today: cases/<case-id>/, retired-mutants/, fixturegen.py, build/collect hooks
```

The ten public skills share its core; the optional parts stay optional. A criteria set and a
lens use the same layout. A lens's `src/` may also hold a plugin bundle, for a harness that supports plugins, under the
same manifest (§1.3). `score.py`'s exit code keeps evalkit's meaning (`report()` returns it; `results.json` does not
store it): `0` every case passes and every mutant is caught; `1` a bar failed or a regression against the baseline; `2` a
mutant was not caught, so the eval's passes mean nothing.

**The generator (NEW, OQ 17g).** `scripts/new_module.py --kind <kind> --name <name>` writes this tree for any kind in
`schemas/kinds.json`; `--new-kind` makes a fork's own kind in NEW `schemas/kinds.local.json`, `fork_first` forced (§5, OQ
17j); `--check` exits 1 while any `TODO(<n>)` remains. It fills every manifest field from the kind entry and leaves those
only the contributor knows as `"TODO(<n>): <what to write>"`; writes `private: true` (OQ 17i) and `graduated_from: null`;
writes invented `EX-` fixtures, **never a real note**; installs one output-wrapper mutant per `eval.mutants` entry,
valid however `src/` is rewritten (OQ 17h); and writes a stub that **states no number** (every field `N/A·NOTOOL`,
`stub: not implemented`, at most four instruments per agent task). It creates no `evals/runs/` (only central CI writes
it). A freshly generated stub's eval exits `2` (its mutants are inert, and an inert mutant counts as not caught), the
`--with-example` copy `0`, a planted broken fill `1`; `module_check.py` refuses any manifest with a `TODO(` value
(commands, every path it writes and the four stages: [design/modules.md §2](design/modules.md#2-the-generator-core-21)).

**Runtime data (NEW rule).** A module writes runtime data only under `data/<module-id>/` in the fork, never inside its
module directory, which central tracks; every script takes `--root DIR`. `data/` is a private-data path (§4.1), and so are
a fork's eval runs: evalkit's `plan` writes them under `<evals>/runs/` today, so it gains `--runs-dir` (NEW, step 1), set to
`data/<module-id>/evals/runs/` in a fork and outside the clean clone by `/contribute`. Only central CI writes a module's
`evals/runs/`.

### 2.2 Manifest schema (NEW)

The manifest is JSON (the repo's machine-read state already is, and the standard library reads it), validated by NEW
`schemas/manifest.schema.json` against the registries NEW `schemas/kinds.json` and `schemas/capabilities.json`; an
example manifest and every field's type: [design/modules.md §3](design/modules.md#3-the-manifest-an-example-and-every-field-core-22). The rules its fields carry:
- `id` is `<layer>.<kebab-name>`, unique, its prefix equal to `layer`: one module, one layer, so the SEC screen and the
  coverage scripts split in two. One suffix is allowed: a fork's tuned edition of a set (§3.3a) takes the published id
  with `+local` (`criteria.gpfg-ethics+local`, set id `gpfg-ethics+local`), only on an `authority: user` package, and
  central never holds one (`module_check.py --where central` refuses it). `layer` is `input` | `reasoning` | `criteria` | `output` | `setup`.
- `kind` comes from `schemas/kinds.json`: `news-digest`, `filings`, `prices`, `knowledge-map`, `fund-holdings` (NEW,
  row 4b), `analyst`, `social` (input); `engine`, `research-workflow` (reasoning); `set`, `lens`, `ruling` (criteria); `run-report`, `ledger-patch`,
  `ticket`, `digest`, `notifier` (output); `onboarding` (setup); and, under open row 10d's default (a), applied, wrap
  kinds for parts that already run, each `active` and not `fork_first`: `audit` and `agent` (reasoning; an agent proved
  `covered-by` the skill that spawns it), `hook` and `boundary` (setup; a hook proved by its `harness-selftest.sh`
  case), `positions` and `browser-queue` (input), with the W, X, D, M and Q routines and `offload-bulk`
  (`second_model`, `leads_only`) as `research-workflow`, and routine B and `brief-notify.yml` as `digest`. A kind is
  the fork rule's "type" (§5); a tradebook is
  data, not a kind.
- `version` is semver; a criteria value change is a minor bump, and the eval baseline moves with it. Until 1.0 the shipped sets
  keep `0.1.0` while their values are still being written out (nine gained their business entries on 2026-12-27): a copy learns of
  it from `setup_check.py`'s `rules_text_current`, which compares the text in its `INPUTS/standard.md` with the sets it holds.
- `requires.capabilities` enable the module only when every one is on the `probed:` or `stated:` line for the host that
  runs it; `requires.accounts` names classes of account (`{service, scope, required}`), never an account;
  `requires.keys` names environment variables only (NEW: `when?` and `sources?` ⊆ `["env", "keychain"]`, OQ
  15a), and a literal key or a keychain item name (the operator's, kept in `OPERATOR.md`) fails; `requires.modules` is
  exact or caret, criteria sets always exact, with no cycles; `requires.schemas` lists only the v1 JSON schemas it reads
  or writes, never a report section.
- `inputs` and `outputs` are `{name, schema, required}`, outputs adding `lane`, `human_merge`, `privacy` and `bootstrap`:
  a Lane 2 output has `human_merge: true`, except a `setup` module's `bootstrap: operator_push` output (`/onboard`'s first
  push of Lane 2 files is the operator's own `LANE2_OK=1` push); `privacy` never downgrades; `schema` is `<Name>/<n>` (a
  v1 JSON schema, listed in `requires.schemas`) or `section:<Name>` (a §2.3 label). `provides` names what other modules
  may depend on. Every module declares `reads` and `egress` (§2.4 check 5).
- `evidence_rules`: `number_policy` (`eid_or_typed_na` | `leads_only`, §2.4), `tags` ⊆ `["E","LEDGER","CALC"]` (§B2's
  three namespaces), `typed_gaps` from the registry, `instrument_cap` ≤ 4 with `cap_unit` const `agent_task` (invariant 2).
- `eval`: `dir`, `baseline` (the run dir admission reads, `runs/<date>-<label>`; `null` in a contributed manifest, set by
  central CI at merge) and `mutants`, which depend on the kind (§2.4).
- `licence` is an SPDX id (`LicenseRef-MITNC-1.0` since 2026-12-20, `LICENSE`'s terms, OQ 2; it read `MIT` before; contributions come in under it, nothing signed, 2a, §5); `maintainer` is `central` or a public handle or team,
  never a private identity; central refuses `private: true`, and `/contribute` refuses to export it; `graduated_from`
  (`<public contributor handle>/<module-id>@<version>`, or null) never names a private repository.

**Per-kind blocks** (one per manifest; in full: [design/modules.md §4](design/modules.md#4-per-kind-blocks-and-kind-entries-core-22)):
- `criteria`: `status: active` (the only status `module_check.py` accepts: a set not read in full from its current
  edition is a 5c candidate, never a package), NEW `publisher_state` (a dated fact
  about the publisher printed with every line of the set, never a bar to enabling it: `gpfg-ethics`'s `revocations-only`,
  §3.3), NEW `applies_to` (a branch of the set's values for one class of issuer, such as a REIT screen), `edition`,
  `term_prefix` (it numbers undefined terms only), `extends`, `overrides`, `authority: publisher | template | user`, `framework: religious | secular` (NEW:
  `ethical`, OQ 14k). Two NEW fields: a scaffold carries `values: scaffold` (its threshold left to the
  operator, §3.3a); every ethical package carries `binding: overlay` (the overlay rule, §3.7), and so do
  `usccb-sri` and `gpfg-ethics`. `binding`, not `framework`, makes a set an overlay (§3.7).
- `lens`: `looks_at`, `tooling`.
- `engine` (NEW, OQ 15a): `auth`, `launcher`, `api_key_requires`, `never_flags`.
- `notifier` (NEW, OQ 16): `role: renderer | channel`, `channel`, `runs_on: repo_actions | operator_machine`,
  `identity: bot | service | operator`, `default_mode`, `max_mode`, `body_limit_bytes`, `events`. `identity: operator`
  is refused for `brief`, since `LESSONS.md` §29 records that GitHub does not notify a user of their own activity (its
  settings do offer a "your own updates" email, [notifications][gh-notif] F, whose default is `N/A·NOT SOURCED`: [design/notifiers.md §9](design/notifiers.md#9-a-fact-to-recheck-in-the-public-text)).
- No `tradebook` block: a tradebook has its own schema, as a profile does.

**A kind entry (NEW fields of `schemas/kinds.json`, OQ 17)** is read by both the generator and `module_check.py`, so a
kind's contract is written once: `status` (`active`; `reserved`, schema and no module, OQ 10a; `local`, a fork's own in
`schemas/kinds.local.json`, never in central, OQ 17j), `fork_first` (always `true` for `reserved` and `local`), `central_exception` (NEW: the module ids central builds
without graduation although the kind is `fork_first`; `engine`'s lists `reasoning.messages-api` alone, row 15b (a), and
every other kind's is empty),
`item_fields` and `required_values` (what `evidence_to_citations.py` requires of the kind's E-lines), `privacy_rule`
(never downgrades), `number_label`, `mutants` per `--impl` (every module of the kind lists at least these, OQ 17k), and
`cases` and `fixture_templates` (a module's `cases.json` must cover `cases`). The analyst entry, and how social differs:
[design/modules.md §4](design/modules.md#4-per-kind-blocks-and-kind-entries-core-22).

**The profile schema** (NEW `schemas/profile.schema.json`, OQ 13): `module_check.py` refuses a profile unless (1) every
module id and version exists centrally; (2) its modules' capabilities are a subset of its own, both allowed at its `tier`
(an R0 profile listing a module that requires `chat`, `subagents` or `claude_hooks` is refused); (3) `routines` is empty
when `tier` is `R0` (a routine is a model run), and a job with `host_tier: R0` (the S job) lists no module that needs
`chat`; (4) `cannot` is non-empty (every tier row in §1.2 has a "cannot carry"
cell); (5) `measured` is `null` or a `tokens.json` that `tokens.py --check` accepts; (6) `ask`, `accept_defaults` and
`not_asked` together cover every `/onboard` question once. Its self-test plants one profile per refusal (six cases).

**The tradebook schema** (NEW `schemas/tradebook.schema.json`, OQ 6a): no manifest and no kind; refused unless (1) every
`lenses` id is in `catalog/INDEX.md`; (2) it names no instrument (§3.6's `no_named_entity`); (3) its `ticket` rules
require all six parts of 6b's investment case (only the operator's own setting turns the case off, §1.3); (4) no field
sets or relaxes a criteria verdict, a set's B6 or the fork's constraints (there is no such field, and an unknown field is
refused); (5) `sizing` reads only § Constraints and Q's allocation rules; (6) NEW (OQ 6a (c)): each `reading`
entry is `{title, author, link, edition, informs}` and nothing else, `link` a full URL, `informs` the id of a lens, an
`entry` or `exit` rule or a `ticket` rule of the same tradebook; there is no field for the work's text, so an excerpt or
a summary is refused as an unknown field and a reading list is held by reference, never copying the work. Its
self-test plants six tradebooks, one per refusal.

**`modules.lock.json`** (NEW; defined here only): one entry per selected module, criteria sets and lenses included:
`{id, version (exact), digest (sha256 of the manifest.json bytes), granted: {<capability>: "probed:onboarding" |
"stated:run"}}`, each capability with the host and the line that granted it (§1.2). `module_check.py` scans
`modules/**`, `criteria/sets/**` and `tradebooks/**` (OQ 6a); the lock lists the tradebooks a fork has on, by
`<id>@<version>`. NEW: `granted` gains a third
value, `"probed:run-host"`, written only by `run_headless.py --probe` (OQ 15a); and the lock gains `"profile":
"<id>@<version>"` and `"overrides": [{"what": "...", "from": "...", "to": "...", "date": "<date>", "by": "operator"}]`
(OQ 13).

### 2.3 What each layer takes and gives (NEW names)

A name written `<Name>/<n>` is a v1 JSON schema; a name written `section:<Name>` is a report section or file, not JSON in
v1 (the list below the table).

| Layer | Takes | Gives | Its own obligation |
|---|---|---|---|
| Input | `section:SourceRequest` (what to fetch and why, the permitted access, the privacy class) | `section:EvidenceBundle`: evidence lines as in §1.1, typed gaps, leads | no number without an evidence line; no wall bypass |
| Reasoning | `section:ResearchPlan` (at most four instruments, selected set versions, required capabilities), evidence bundles | `section:ResearchResult`: findings, `⟨CALC⟩` derivations with operands, gaps, cold-review verdicts | no new number without new evidence; NEW (OQ 15a): on an API key, no run without a per-run and a monthly cap, and no run on a host whose hook probe has not passed |
| Criteria | the screen's classified lines with their E-ids, the resolved set packages | `CriteriaEvaluation/1` from `criteria/evaluate.py`: per set and per block, the value, the measured ratio with its E-ids, the verdict, the rule that decided it; the `policy` (`single`, or the policy line in canonical form, nested groups included) with its `tree`, `leads[]` and each lead's `plan` (every field's source; for a flat waterfall this is the set that decided each field, `decided_by_set`), `split_ids[]` and a `differs[]` list, each entry with its `against[]`; each overlay's status; the combined status (§3.7) | each set's own column on its own numerator and denominator, never a borrowed one; a field a lead takes from a lower rank is labelled with the set that supplied it (§3.7) |
| Output | `section:OutputBundle` and its routes (§1.4) | `section:RunReport`, `LedgerPatch`, `Ticket`, `Digest`, `Notification` | no claim strengthened; each route's lane and privacy kept |
| Setup | `section:SetupAnswers`, probe results, manifests | the fork's files (§6), `modules.lock.json` | no invented answer; no credential value; routines created only by `/routines` at the Then step, with the operator present, and never by a run |

**What is machine-checked in v1 (NEW).** Today no JSON passes between layers. So in v1:
- **Machine-checked JSON boundaries:** the manifest (`module_check.py`), the block value objects
  (`schemas/block_value.schema.json`, §3.6), `CriteriaEvaluation/1` (written by `criteria/evaluate.py`), the citations
  JSON (`verify_citations.py`), and `modules.lock.json`.
- **Report sections, not runtime objects:** every `section:` name in the table (`OutputBundle`'s fields per output are
  in §1.4). The evidence log is checked through the citations JSON (§1.1). Each becomes a JSON schema (`<Name>/1`) only
  when a second runtime needs to exchange it.

### 2.4 The evidence invariant in every module, and refusal

**The typed-gap registry is `_CORE.md` §B3's, reused,** with one code, one status and one report marker added,
and one existing code given a new use:

| Code | Status | Means; must include |
|---|---|---|
| `N/A·NOTOOL` | existing; NEW use | tool errored or unavailable, with the failed call's E-id; NEW use: a tier that lacks the tool cites the run's `TOOLS` line (§B1) instead |
| `N/A·NOCOVER` | existing | the field cannot exist for this instrument |
| `N/A·NOTFOUND` | existing | looked, not found, with the search's E-id; a port's own gap codes map onto this registry (§8.2) |
| `N/A·CONFLICT` | existing | sources disagree beyond tolerance, both values and E-ids; **never** for two criteria sets disagreeing (`SPLIT`) |
| `N/A·PAYWALL` | existing | gated or bot-blocked, with E-id and source: every login and bot wall, the run-time form of REFERENCE's `UNREACHABLE` |
| `N/A·NOFILING` | existing (§C2.1) | unscreenable: no filing |
| `N/A·NOT SOURCED` | **NEW**, registry only | no source establishes a set's value for a block (set id, block id, what was searched); design-time only, never in a run table. Where a lower rank of a waterfall lies below the set, it falls through (§3.7); otherwise a run meets it as that set's undefined term (§C5: `OPEN`, with its interim) |
| `SPLIT·<set-ids>` | **NEW** status, added to §C1 | the policy's leads (§3.7; every set under `all`) fall in different classes, at any depth of a nested policy; the ids name, for each lead not in the pass class, the set whose test carries its label (under flat `all`, the sets not in the pass class), with each set's verdict and the splitting blocks; not an N/A; acted on by its strongest part |
| `DIFFERS·<set-id>:<block>` | **NEW** report marker (OQ 4a), never a status | a set below a lead, in any waterfall on that lead's path (at any depth), has its own result on a block, computed wholly on its own measures, in a different class from the lead's result on that block; its value, ratio, rule and verdict, and with two or more leads the leads it differs `against`, printed in the report and the ledger row, never hidden; the lead's result stands |

`DERIVED` and `CARRIED` values need no new tags: they are `⟨CALC:…⟩` and `⟨LEDGER:…⟩`. `THIRD-PARTY EST (<publisher>,
<year>)` (§1.1) and `STALE` are evidence labels on an E-line, not gaps.

**`verify_citations.py` "passes" means exit 0 (NEW).** Today it exits 0 even when every quote is NOT-FOUND (its only
`sys.exit` is the self-test's). §8.3 step 1 gives it exit codes: `0` every citation VERIFIED; `1` any NOT-FOUND or
PARTIAL; `3` any UNREACHABLE, listed and never counted as passed. Central CI fails on `1` and reports `3` to the human.
Its `--selftest` gains a case for each exit. Its scope stays immutable documents (fatwas, filings); vendor quote pages
and run-report market data are out, as its docstring says.

**Admission.** NEW `scripts/module_check.py` refuses a module, at install in a fork and at review in central (`--where fork|central`), unless all of these hold (in full: [design/modules.md §5](design/modules.md#5-admission-in-full-and-the-reserved-kinds-mutants-core-24)): (1) the manifest validates, `private` is false
in central, every capability is registered, and no value is a `TODO(` (a generated fork module with `graduated_from: null`
can install in a fork while central refuses it); (2) **its proof matches its kind (NEW):** a skill or model-driven module
by the run named in `eval.baseline`, re-scored (its exit code, never the newest run by name or a stored result), a script
or hook by its `--selftest` or `harness-selftest.sh` case, a prompt or routine by its latest `ab-test` record, an agent or
template by the eval of what uses it; in central, on invented operators only, and a fork's run bundle is never exported
(evalkit's sandbox copies the fork's portfolio, ledger and `OPERATOR.md`); (3) **its mutants match its kind (NEW):**
model-driven input and reasoning modules `invented-number` and `paraphrased-quote` (checked offline with
`verify_citations.verdict()`), deterministic fetchers `invented-number` and `wrong-row`, notifiers the renderer's and each
channel's sets (§1.4), the reserved kinds their own (OQ 17k: `rating-as-fact`, `licence-leak`, `allegation-as-fact`,
`wall-bypass`, `exfil-position`); (4) `tags` is a subset of the three namespaces (a fourth, such as `⟨model⟩` or
`⟨DRAFT⟩`, is refused, as §B2 says of self-citation); (5) **egress (NEW):** a module that reads a §4.1 private path while
holding `http_fetch`, `browser` or `second_model` is refused unless every `egress` host is on the fork's
`INPUTS/sources.md` egress allowlist and its eval catches `exfil-position` (a portfolio row put into a request URL or a
kit): an adapter may send an instrument's name to an allowlisted host, never a quantity, value or account fact;
`offload-bulk`'s kit carries no positions, quantities or account facts; and a `notifier` that both reads a private path
and declares an egress host is refused (§1.4 rule 1).

**A module that cannot meet the invariant** enters only as `number_policy: leads_only`: its output is source requests
(`section:SourceRequest`) and prose, and a number it states enters a table only once an evidence module has fetched it, as
a second model's reply does today (`verify_citations.py` reads `offload-bulk`'s format). The knowledge map and the
coverage worker are `leads_only` (the worker also carries check 3's model mutants, and check 5 applies). **A human's paste
at R1** is a fetch logged `tool=manual-paste`, in a draft pass; under OQ 11a nothing promotes it, and a market-value ratio
from it is `BORDERLINE` at best.

---

## 3. The block registry and set values

### 3.1 The block registry (NEW `criteria/blocks.json`)

A block fixes **how a thing is measured**; a set gives the **value**. Matching labels do not prove matching measurements:
"30% vs 33%" usually differs on four fields, not one (§3.5).

| Block id | Fields every set must fill (or write absent / undefined) |
|---|---|
| `B1 interest_bearing_debt` | numerator lines (loans, bonds, hybrids, lessee leases by type, debt-like items); denominator; window(s) and window rule; comparator; threshold; entry/exit thresholds; on breach |
| `B2 interest_bearing_assets` | numerator lines (deposits by term, government securities, commercial paper, bonds, money-market funds, non-earning cash, loans and notes receivable, lessor and financing receivables); the silent-filing default; denominator; windows; comparator; threshold |
| `B2b impermissible_assets` (NEW, proposed, joining at §8.3 step 4; `edge-alamin`) | numerator lines (B2's interest-bearing assets, holdings of non-compliant securities and funds, the identifiable assets of an excluded activity); denominator (gross total assets); comparator; threshold |
| `B3 impermissible_income_share` | the classified revenue lines and which classes count; interest income in or out; denominator (total revenue, total income, revenue plus interest); comparator; threshold; majority test yes/no |
| `B4 illiquid_floor` | what counts as liquid; floor and comparator; denominator; and `B4b` price vs net liquid assets per share (the par rule), with the formula for net liquid assets |
| `B5 purification` | base (dividends, unlawful revenue per share); who owes (holder at period end, any holder pro rata by days); gains in or out; NEW (OQ 4b): `label` (`purification` when the set's `framework` is `religious`, `disposal` otherwise, checked by `b5_label_matches_framework`); `attribution` (`revenue_share`, the impermissible share of a company's income, as the religious sets have it; `whole_company`, the whole profit attributable to an excluded company; `activity_share`, only the excluded activity's share of its revenue); for a disposal rule, also `profit` and `loss_rule` (which profit counts, 4e (i)), `holdings_date` with `max_age_days` (which holdings file, for a fund held, 4e (ii)) and `companies` (which companies count: those the set excludes, those the operator names, or both, 4e (iii)). B5 is never filled from another set (§3.7) |
| `B6 drift_and_grace` | buffer; consecutive periods; what a fail **at purchase** owes; what a drift sale owes |
| `B7 excluded_activities` | sector list; the test (core business, or a revenue share and its denominator); weapons and defence treatment. Under OQ 14a (a) (NEW): one entry per excluded activity, in the fields set out below the line vocabulary |
| `B8 counterparty` | sales to impermissible buyers; supply to oppressive regimes; political support |
| `B9 conduct` | margin, short selling, share lending, interest-bearing cash, interest received, share class, derivatives, fractional shares |
| `B10 receivables_and_cash` | an index-style ratio; most religious standards have no such test (written "—") |
| `B11 published_list` (NEW, for the list sets of OQ 14g) | list id; publisher; URL; edition (a document symbol, or a snapshot date with its sha256); which of the list's categories count; match rule (legal name, LEI or ISIN, each match with its E-id); `entity_scope` (as B7); `max_age_days` before the edition is stale; on breach |

**Conventions** (those of `REFERENCE/fcna_ruleset_2026-09-02.md` §2): `—` means the body has no such screen;
`N/A·NOT SOURCED` means not established; the comparator is the text's own (`<`, `≤`, `≥`), as `/onboard` q.9 requires.

**The line vocabulary (NEW, in `blocks.json`):** numerator and revenue lines are a closed list of ids, each mapped to a
class the SEC screen emits or a NEW sub-class: `interest_bearing` splits into `cash_non_earning`, `deposits` and
`securities` (the silent-filing default stated per set); notes receivable become `financing_receivable`; lessor and
instalment receivables `lease_receivable`, with a contract flag; B3 needs a revenue-classification input from the filing's
segments, with E-ids (the table: [design/criteria-detail.md §1](design/criteria-detail.md#1-the-line-vocabulary-core-31)).

**B7 stores the test as data (NEW, OQ 14a).** Sources disagree on the test, not only the threshold, ([MSCI Screened][msci-screened], [USCCB][usccb] F) so two sets with the
same sector name can screen different companies. B7 holds one entry per excluded activity: `activity` (from NEW
`blocks.json`'s closed activity vocabulary; five ids S&P Shariah's and DJIM's B7 need are NEW, proposed, and join it at §8.3
step 4, and two more, NEW, proposed, with `msci-screened` (Arctic oil and gas, palm oil), and those §3.3's more sets need: [design/ethics-sets.md §1](design/ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a)), `test` (`any_tie` | `producer` | `sole_purpose` | `primary_purpose` |
`revenue_share` | `count`, each set's own word, never upgraded), `share`, `count`, `chain`, `entity_scope` (`consolidated`
by default, `consolidated+controlled_funds`, or `look_through ≥ <x>%`), `exceptions` (each sourced), NEW `types` (optional:
the named kinds an entry covers, as the set's text lists them, such as GPFG's eight weapon types), and `status`,
`term_id`, `interim` (§3.6). `primary_purpose` and `sole_purpose` get no percentage from the template: undefined in a text,
they are open terms (`USCCB-Q1: primary purpose`) whose interim is §C5's (compute both readings, largest revenue segment
and more than half of revenue, decided only where both agree). An activity a filing cannot settle (non-medical animal
testing) is `any_tie` on a sourced policy statement, its rating publisher named as `THIRD-PARTY EST`. The fields, the
vocabulary and their sources: [design/ethics-sets.md §1](design/ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a).

**B11 `published_list` (NEW, OQ 14l)** measures whether a named publisher's dated list names the company, unlike B8,
which measures the company's own conduct from its filings; the list's caveats travel with it, a set that reads a list
repeats its judgement, and `gpfg-ethics` uses B11 at launch (Norges Bank's list, §3.3). **Lists are held by reference (NEW rule):** a package
stores the list's URL, edition, hash and match rule, never the names; the fork fetches the list at screening time, so
central never carries a company list it did not research (§4.1; detail: [design/ethics-sets.md §2](design/ethics-sets.md#2-why-b11-is-a-new-block-not-b8-core-31-oq-14l)).

**Fields the more sets need (NEW, proposed, joining at §8.3 step 4).** The sets are §3.3's search-before-launch
block ([design/more-sets.md](design/more-sets.md)); each field below is built once, with the package that first uses it:
- **Denominators:** `book_equity` (equity attributable to the parent's shareholders) and `book_equity_total` (with
  non-controlling interests), with a rule for book equity at or below zero (`jo-iftaa-ase`; one of `darulifta-deoband`'s
  three B1 readings; `derayah-saudi-equity`'s IPO branch, net assets in place of market value); `total_tangible_assets`
  (`cmda-maldives`); `enterprise_value` (`alrajhi-capital`; `ftse-idealratings`' REIT branch needs it too);
  `total_expenses` (`pex-alquds-islamic`); and `denominator: none`, allowed only with `threshold: 0`, so a block can say
  "none permitted" without a fictitious base (`iifa-oic`, `hfc-palestine`).
- **Ratio blocks:** `joint_with`, two blocks tested as one sum over one denominator, comparator and threshold, each
  `status: defined`, with check `joint_blocks_one_verdict` (`jo-iftaa-ase`); a B3 `expense_share` test over
  `total_expenses` beside the revenue share, both to pass (`pex-alquds-islamic`; the expense line `exp_interest` is
  proposed with `jo-iftaa-ase`, which counts expenditures inside its revenue test); `entity_scope` on a
  ratio block, not only on B7 and B11 (`pex-alquds-islamic`; `dfm-shares`' look-through); a comparator the text states as
  its failing condition, kept in the text's words (`derayah-opportunistic`); and a threshold held as the fraction `1/3`,
  so one third itself passes under `≤` (`almaqased`).
- **B2b `impermissible_assets`**, the registry row above (`edge-alamin`).
- **B4 and B10:** `on_breach: sarf_rules`, printed `BORDERLINE` with its condition (`meethaq-oman`; `aaoifi-ss21`'s 3/19
  and `dfm-shares`' B4 carry the same consequence).
- **B5:** `who owes: issuer`, printed as a note that a holder owes nothing, never turned into a holder's amount
  (`cmda-maldives`); `holder_at_statement_issue` (`alrajhi-capital`); `period: half_year` and `interest_net_of_inflation`
  (`tkbb-shares`); fixed-rate base lines on balances, each with its rate and base, and a line `weight: 0.5`
  (`almaqased`).
- **B6:** a relative band (`band: 10% of threshold`, `periods: 1`, `above_band: fail_at_period_end`; `tkbb-shares`); a
  `sale_window` with `on_breach_new_buys: stop` (`albilad-capital`; `dfm-shares`' 4.4.1 fits it); `edition_change:
  new_buys_only` or `all_holdings`, the default, a verdict line under the first printing `held under <earlier edition>`
  (`albilad-capital`, `alinma-investment`); and a `hold_exception`, printed only, never applied (`snb-capital`;
  `riyad-capital`'s benchmark-index exception in the same form).
- **B7:** `test: stated_objective`, one field for `cham-bank-shares`' objects test, `kib-shares`' articles check and
  `pex-alquds-islamic`'s Art. 4(4); `unless: issuer_shariah_board` (`snb-capital`; `ftse-idealratings`' 4.4 fits it); two
  tests on one entry, either failing (`derayah-opportunistic`; NEW only if `msci-islamic-m`'s package does not already
  model it); a new `entity_scope` value, new `chain` steps and shared, sourced exceptions, all in
  [design/ethics-sets.md §1](design/ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a).
- **B11:** a committee's unpublished list, printed only (`derayah-saudi-equity`).
- **Branches and exceptions:** `applies_to` gains `islamic_bank` (`cham-bank-shares`), `ipo_subscription`
  (`edge-alamin`, `derayah-saudi-equity`) and `fund` (`musaffa`), beside `reit`; each branch is reported unscreened until
  it is built. A shared exception id `shariah_run_company` carries each set's blocks, its `taken` flag and its term
  (`meethaq-oman`; `ftse-idealratings`, `s-and-p-shariah` (not taken), `ojk-des`).
- **Manifest and report:** `authority: regulator` (`secp-sgr`, `pex-alquds-islamic`); `publisher_scope`, the publisher's
  own statement of which companies its criteria cover, printed at setup and on every verdict line, with check
  `publisher_scope_printed` (`bbi-sase`; the other sets whose labels in design/more-sets.md state a publisher's limit
  carry it too); a verdict class (`pure`, `mixed`, `non-compliant`, `prohibited-activity`) printed beside the verdict
  (`almaqased`); and `quotes: none` on a package's `citations.json`, so the package tests accept a citation with a URL
  and a hash and no quote, for a publisher that reserves its text (`darulifta-deoband`, `askimam`).
- **Proposed, not built until accepted:** `on_unevaluable: exclude` (`solactive-world-shariah-select`); until then the template's `OPEN` default
  applies.
The lines these sets add are in [design/criteria-detail.md §1](design/criteria-detail.md#1-the-line-vocabulary-core-31),
their activity ids in [design/ethics-sets.md §1](design/ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a)
and their edition forms in [design/modules.md §4](design/modules.md#4-per-kind-blocks-and-kind-entries-core-22).

### 3.2 Values: four religious sets on the same blocks

Source keys: **R** = from the repo, with the repo file's own grade; **F** = fetched for this design (the source list:
[design/criteria-detail.md §8](design/criteria-detail.md#8-source-list-for-3)). **R-det** = `REFERENCE/daruliftaa_determinations_2026-10-11.md`, its quotations
re-checked word for word against their pages (citations in `daruliftaa_determinations_citations.json`); **R-fcna** =
`REFERENCE/fcna_ruleset_2026-09-02.md` §1-§2. An **open** cell is an undefined term of that set: its package carries it as `status: open`
with an interim, and a run treats it as §C5 does. Every value, with its quote and citation: [design/criteria-detail.md §2](design/criteria-detail.md#2-values-four-religious-sets-on-the-same-blocks-core-32). The sources: DIC [1339][d1339], [793][d793], [179][d179], [389][d389]; [FCNA][fcna]; [SS-21][ss21]; [PSX][psx].
In headline (DIC read through R-det; FCNA's Council fatwa of 2024-10-27; AAOIFI SS-21's 2004 text; PSX–Meezan, a T3
source of DIC's hierarchy): debt **< 30% of market cap**, spot **and** 36-month average both passing (DIC); < 30%
of market value with no window (FCNA); ≤ 30% of market capitalization (AAOIFI); < 33% of total assets from the November 2026 re-composition, < 37% before
(PSX–Meezan).
Interest-bearing assets: < 30% of market cap on every interest-bearing instrument, customer loans and lessor receivables
open (DIC); < 30% on deposits only (FCNA); ≤ 30% (AAOIFI); < 33% of total assets (PSX–Meezan). Impermissible income ≤ 5%,
interest counted, over total revenue (DIC, FCNA), total income (AAOIFI), or gross revenue plus other income (PSX–Meezan).
An illiquid floor under DIC (non-liquid ≥ 30% of total assets, and price above net liquid assets per share, its formula
open), AAOIFI (30%) and PSX–Meezan (25%, with its par rule), none under FCNA. Purification on dividends only (DIC), by days
held (FCNA), or by the holder at period end (AAOIFI).

**PSX–Meezan, cited for its own text.** `psx-meezan` carries PSX's screening text with Meezan, quoted from the
publisher's brochures; among the T3 sources DIC's own hierarchy lists (R-det §0), it was the one found to state a complete
numeric screen (askimam's answer of 2020-09-10, read in the search before launch, states one
too: `askimam`, [design/more-sets.md](design/more-sets.md#askimam)), so it ships labelled as a T3 source of DIC's hierarchy (OQ 5a). Institutions' own published screens are
among 5c's places to search: on 2026-11-14, Darul Ifta Birmingham's two answers on share investing ([Darul Ifta Birmingham 1][dib-1], [Darul Ifta Birmingham 2][dib-2] F) stated no screen of their own (one gives four conditions with no ratio,
the other reports a 33% debt ratio with no denominator). The search before launch (5c (iii)) found two on 2026-11-15: Darul Uloom Deoband's own Darul Ifta sets
interest-bearing loans at no more than 33% of a company's total capital, citing Mufti Taqi Usmani's treatise
([DEOB-8522][deob-8522] F), and ships as `darulifta-deoband` (§3.3); Banuri Town's Darul Ifta, Karachi, rejects PSX's
debt, investment and income ratios by name, and its current answers give two values for the core ratios
([BNR-1967][bnr-1967], [BNR-1599][bnr-1599] F), so it is a 5c candidate (`banuri-darulifta`). `psx-meezan` stays a T3
source of DIC's hierarchy: Deoband's own Darul Ifta cites the same treatise, and Banuri Town's rejects its ratios, so no
one institution's view stands for the lineage. **PSX–Meezan's B1 changed: < 33% from the November 2026 re-composition.** PSX's notice PSX/N-244 of 2026-02-26
([PSX notice N-244][psx-n244] F) says the debt test *"has been revised from 37% to 33%"*, applied *"from November 2026
re-composition based on June 2026 annual / half yearly accounts"*, with the regulator's approval by letter of 2026-02-20;
the regulator's release of the same day agrees ([SECP, 2026-02-26][secp-pr-0226] F). So the package carries `< 33%` of
total assets from that re-composition and `< 37%` for every one before it, the comparator and the debt lines kept from
the brochure. The undated current brochure, re-read on 2026-11-15, still says `< 37%` ([PSX, current][psx-cur] F): the
later dated text, the notice, governs, and the cover check watches for the brochure to catch up. The notice also adds,
from the same re-composition, a star rating by level of compliance (informational, never a `PASS` or `FAIL`) and a
five-working-day objection window before the list is final, and, from its own date, a newly listed company's inclusion
from its listing date once screened. The regulator only *advised* a cut of the investments ratio (B2) to 30%, so B2 stays
`< 33%`, `revisable_if: PSX's notice or brochure states 30%`. **The regulator's rule is the frame; its notified levels are a set:** SECP's
*Shariah Governance Regulations, 2023* ([SECP][secp] F, read in full on 2026-11-15) state a qualitative minimum and have
the regulator notify the minimum ratios (reg. 10(1)(b)), which S.R.O. 1348(I)/2023 did (`secp-sgr`, §3.3); an approved
screener uses those levels or other levels the regulator approves (reg. 11(1)(a)), and PSX's method is one (*"approved
by SECP in May 2024"*, [SECP, 2026-02-26][secp-pr-0226] F), so the regulation stays in `psx-meezan`'s cover as the frame
under which its method is approved, and its amendments of May 2026 are drafts, not in force.

### 3.3 Values: index methodologies (dated) and a secular set

The index methodologies are **NEW**, added beyond the religious sets of §3.2; `gpfg-ethics` is `framework: secular`
(§2.2). Under OQ 5a, MSCI M-Series, S&P Shariah and DJIM ship, with the GPFG guidelines and every other published
Islamic screen whose full current text was read. **The quality rule.** A set ships only complete: read in full from its current
edition, every block its text states transcribed with its quote, every term the text leaves undefined an open term with an
interim (§3.6). A set not so read is a candidate (5c), never a shipped package: `status: active` is the only manifest
status `module_check.py` accepts (§2.2), and no package holds a block marked unread (a block the text does not state is `—`, or `N/A·NOT SOURCED`
where its absence is not established). **Current** (the rule's word) means the read showed no later edition: the text was served at the
publisher's own current link, one that names no edition, or the publisher's list of editions was read and shows none
later; a dated text that no read checked this way is not shown current, whatever its age. A text not issued in editions
(a regulation and its implementing rule) is current while a dated read of its issuer's own page for it shows it in
force and names no instrument amending or repealing it (row 5d (i)(a); NEW). In headline (every
value: [design/criteria-detail.md §3](design/criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)): ([MSCI][msci], [S&P Shariah][sp-live], [DJIM][djim-live], [GPFG guidelines][gpfg-int], [NBIM][nbim] F)
MSCI M-Series, debt and cash plus interest-bearing securities ≤ 33.33% of the 36-month average market cap to stay, 30.00%
to enter, receivables ≤ 49.00%, and a wide activity list (defence and music included); S&P Shariah (November 2026), debt,
and cash, deposits and interest-bearing securities, each < 30% of the 36-month average market value of equity; DJIM
(November 2026), interest-bearing debt, and cash plus interest-bearing securities, each < 30% of the 24-month average
market cap; GPFG, product criteria computed from company data (weapons whose normal use violates fundamental humanitarian
principles, eight types named; tobacco; recreational cannabis; and, for mining companies and power producers, thermal coal
at ≥ 30% of income or of operations, more than 20 million tonnes a year, or more than 10,000 MW of capacity), conduct
criteria followed through Norges Bank's published list (B11), and, since its interim guidelines of 2025-11-07, no new
exclusion or observation, only revocations.
**MSCI is shown current.** Its text is dated (its link names December 2025, [MSCI][msci]) and was read in full for this design (F);
on 2026-11-14 one fetch served a bot-check page (not reached, nothing worked around). On 2026-11-15 the methodology picker
on MSCI's own index-methodology page, asked for the Islamic methodology at "latest", served the same December 2025 file:
the publisher's own pointer to its newest text, so the edition is current by the rule above, and `msci-islamic-m` ships
enableable, `edition: 2025-12`, its values unchanged (no hash was compared, so the package's `citations.json` records the
served file's sha256 at §8.3 step 4). The same picker, asked for "Screened" the same day, served MSCI's February 2026 *MSCI Screened Indexes Methodology* as the latest, so `msci-screened`'s edition is current too; it stays a candidate all the same, not being fleshed out for a fork: four of its screens and its unrated rule rest on MSCI's own assessments and its GHG step on its parent index, which a fork cannot measure (§3.3a, 14b). `bds-ohchr` meets the rule by its second test, OHCHR's own list of its editions read on 2026-11-15 (it does not ship all the same: 14g), and `usccb-sri` by the same test, USCCB's own current Financial Reporting page, which links only the 2021 edition, read as its list of editions the same day (§3.3a, 14b, 14g).

- **S&P Shariah and DJIM, each read in full from its November 2026 edition** at the publisher's live, undated link
  (read 2026-11-15): `s-and-p-shariah@0.1.0` and `djim@0.1.0`, `edition: 2026-11`,
  `status: active`, term prefixes `SPSH` and `DJIM` (six open terms each). Both announcements of 2026-08-20 ([S&P Shariah
  update][spsh-a], [DJIM update][djim-a] F) cut the debt test from < 33% to < 30% and reinstated the cash screen at < 30%,
  in line with the opinion of the S&P Shariah Supervisory Board, *"in conjunction with the upcoming September 2026
  rebalance"*; each methodology's change log dates the change 2026-09-18, after the close. **They stay two sets:** the
  thresholds match, but the window differs (36 months against 24) and the activity lists differ (S&P Shariah alone
  excludes advertising, and gold and silver traded on a deferred basis; DJIM alone excludes weapons other than for
  defence, spyware and offensive components), so one company can pass one and fail the other. S&P Shariah's text also
  exempts a company run on a fully Shariah-compliant basis from the two ratio tests; the package does not take that
  exemption, and a company that would pass only through it is `BORDERLINE` (`SPSH-Q4`). The change logs also date the history R-fcna
  left open: S&P Shariah dropped its receivables and cash screens effective 2023-09-15, DJIM its receivables screen
  effective 2023-03-17 and its cash screen effective 2023-09-15.

**Four more published screens (NEW, row 5a), each read in full from one current edition on 2026-11-14** (every
value with its quote: [design/criteria-detail.md §3, "The four sets read in full"](design/criteria-detail.md#the-four-sets-read-in-full-new-oq-5a)):
- **`ftse-yasaar`**: FTSE Russell's *FTSE Yasaar Global Equity Shariah Index Series Ground Rules* v4.6 (February 2026),
  with the Yasaar Shariah Supervisory Board's opinion of 2024-02-02 ([FTSE–Yasaar Ground Rules][ftsey-gr], [FTSE-Y][ftsey] F). Debt < 33.333% of total
  assets; cash and interest-bearing items < 33.333% of total assets; interest and non-compliant income ≤ 5% of total
  revenue; receivables and cash < 50% of total assets; activities (weapons and music among them) at ≤ 5% of revenue; a
  ±5% band around 33.333% for two consecutive quarters before a status changes. Open: whether dividend purification "at
  5%" is a flat 5% or the company's ratio (`FTSEY-Q1`; interim: compute both, owe the larger).
- **`ftse-idealratings`**: FTSE Russell's *FTSE IdealRatings Islamic Index Series Ground Rules* v1.7 (July 2026)
  ([FTSE IdealRatings][ftseir-gr] F). Conventional debt, and cash plus short-term interest-bearing securities, each ≤ 33% of the larger of
  the 24-month average daily market cap and total assets; non-permissible income ≤ 5% of total income; activities at a
  cumulative ≤ 5% of total revenue; no fixed-income preferred shares; an Islamic financial institution is not subject to
the business or financial screens at all, and its financial-services revenue is not prohibited revenue (4.4). No
purification rule (`N/A·NOT SOURCED`); no drift buffer, a failing company leaving at the next quarterly review. Read again
on 2026-11-15 with its *Screening* guide v1.4 (March 2026, [FTSE IdealRatings guide][ftseir-guide] F), `edition:
2026-07+guide-2026-03`: two terms the texts leave undefined are open, "total income" (`FTSEIR-Q1`) and "Islamic
financial institution" (`FTSEIR-Q2`, whose interim exempts a company only where its own annual report carries a Shariah
supervisory board's report on all its operations), and REITs have a screen of their own (the guide's §3), carried as a values branch with NEW `applies_to: reit` (§2.2); until that field is built, a REIT under
`ftse-idealratings` is reported unscreened on the blocks where the two branches differ (B1, B2, B3, B7, B10), never
screened on the equity rules.
- **`sc-malaysia-sac`**: the Securities Commission Malaysia's Shariah Advisory Council, *Shariah-Compliant Securities
  Screening Methodology*, with the single 5% benchmark of its 288th (2025-02-24) and 296th (2025-11-13) meetings, in
  effect for financial years ending on or after 2025-12-31 ([SC Malaysia][sc-my], [SAC resolution][sc-sac] F). Interest-bearing debt < 33% of total
  assets (Islamic financing out); conventional cash < 33% of total assets; non-compliant activities < 5% of group total
  income. Open: its data basis (`SCMY-Q1`; interim: the latest audited annual statements) and its public-perception test
  (`SCMY-Q2`, interim per §C5).
- **`dfm-shares`**: the Dubai Financial Market's Fatwa and Sharia Supervisory Board, *Standard No. 1: Issuing, Acquiring and
  Trading Shares* (updated October 2018) with its *Addendum No. (1)* of 2023-02-02, edition `2018-10+add1-2023-02`
  ([DFM Standard 1][dfm-std], [DFM Addendum 1][dfm-add] F). Average interest-based borrowing, and lending, each ≤ 30% of total assets over the last
  financial period, with holdings looked through pro rata; other prohibited income ≤ 10% of total income (interest
  income is not counted in it: B1 and B2 govern interest); no illiquid floor since 2023 (the addendum repeals it); a per-share purification owed at distribution; no
  lending or leasing of shares. Open: whether its "haram income" includes interest (`DFM-Q1`; interim: include it) and
  "weapons against law of the land" (`DFM-Q2`).
- **Not shipped:** STOXX's Islamic indices, decommissioned by their publisher in June 2016 ([STOXX][stoxx-guide] F), so no
  current text exists to ship or list; nor the Edbiz-NASDAQ OMX Sharia Index Family, which its publisher no longer
  lists among its indexes ([NQ-DIR][nq-dir] F; its 2012 overview restates SS-21's ratios: `nasdaq-sharia`, recorded in
  criteria-detail §3). The candidates not yet read are 5c's (§7.1); the search for more ran before launch (below).

**Two more sets, and two texts recorded inside others (NEW, rows 5a and 5c), each read in full on 2026-11-15**
(every value with its quote: [design/criteria-detail.md §3](design/criteria-detail.md#3-values-index-methodologies-dated-and-a-secular-set-core-33)):
- **`ojk-des`**: Indonesia's financial regulator OJK, *POJK 8/2025* (its regulation no. 8 of 2025) on the Sharia Securities List and the Foreign
  Sharia Securities List (enacted 2025-04-10, promulgated 2025-04-25), with its implementing rule PADK 40/PADK.04/2025
  (2025-12-11), which defines both ratios line by line; `edition: 2025-04+padk40-2025-12` ([OJK, POJK 8/2025][ojk-id],
  [OJK, English][ojk-en], [OJK, PADK 40][ojk-padk40] F; the Indonesian text prevails over OJK's own unofficial
  translation). Interest-based debt ≤ 45% of total assets, to fall to ≤ 33% in stages OJK has not yet set, by 2035-04-25
  at the latest (`OJK-Q1`); no interest-bearing-assets test (the text's list of ratios is closed, so B2 is `—`); interest
  and other non-halal income ≤ 5% of operating revenue plus other income from 2026-04-25 (≤ 10% before); activities as the
  regulation lists them and as DSN-MUI determines; data from the latest annual or half-year statements; lists effective 1
  June and 1 December. Its Foreign Sharia Securities List applies the same criteria to companies listed outside
  Indonesia, so applying it to a US filer is the regulation's own route. Term prefix `OJK` (seven open terms). Shown current under row 5d (i)(a): OJK's own
  pages for POJK 8/2025 and PADK 40/PADK.04/2025, read 2026-11-15, give each in force (from 2025-04-25 and
  2025-12-11) and name no instrument amending or repealing it ([OJK, POJK 8/2025 page][ojk-page], [OJK, PADK 40
  page][ojk-padk40-page] F).
- **`dsn-mui-135` is not a set of its own.** DSN-MUI's *Fatwa 135/DSN-MUI/V/2020* on shares, read with *Fatwa
  40/DSN-MUI/X/2003* (both served by the Indonesia Stock Exchange, [DSN-MUI 135][dsn-135], [DSN-MUI 40][dsn-40] F), is the
  religious basis OJK's rule names: its Sharia principles are DSN-MUI's fatwas, so far as they do not conflict with OJK's
  rules. The fatwa's own ceilings (debt ≤ 45% of total assets, non-halal income ≤ 10%) equal or are looser than OJK's in
  force, and it states no data basis or activity list of its own, so it is recorded inside `ojk-des`'s package, as §3.6's
  rule for a ruling a set's own text states: its common-shares rule, Fatwa 40's prohibited trades and the holder's duty to
  cleanse, cited to the fatwas, and its ceilings printed beside OJK's, never applied in their place.
- **`secp-sgr` is the regulator's notified levels, a set of its own** (the block below; shown current, since the
  Notifications list's one row listed by number only, read 2026-11-16, is S.R.O. 1351(I)/2023, on company-law powers);
  SECP's *Shariah Governance Regulations, 2023* (S.R.O. 1314(I)/2023, 2023-09-14) stay the frame in `psx-meezan`'s
  cover (§3.2).
- **`fr-idealratings`**: FTSE Russell's *FR IdealRatings Islamic Indices: Index Methodology* v1.1 (March 2024), with its
  *Shariah mandate screening criteria* factsheet (as of April 2024), both linked, undated, from the series' own page on
  2026-11-15; `edition: 2024-03`, on AAOIFI's Shariah mandate ([FR IdealRatings][fr-ir], [FR IdealRatings criteria][fr-ir-fs]
  F). Interest-bearing debt, and all cash, deposits and interest-bearing investments, each ≤ 30% of the 12-month average
  market cap; non-permissible income ≤ 5% of total income, defined (revenue plus operating and non-operating interest),
  one test with the activity list; cash, deposits and receivables ≤ 67% of total assets; no preferred shares; a quarterly
  review with no buffer. Term prefix `FRIR` (three open terms). **Not the same screen as `ftse-idealratings`:** they share
  a screening provider and an index group, and every financial block differs (threshold, window, denominator; a
  liquidity ceiling only here; Islamic institutions screened here, exempt there), so both ship. The template's April 2024
  "FTSE/IdealRatings" figures (`REFERENCE/fcna_ruleset_2026-09-02.md` §2.2, and
  `daruliftaa_determinations_2026-10-11.md`'s "Not carried over" item 3) are FR IdealRatings' current values, not a
  superseded FTSE IdealRatings edition; §8.3 step 4 relabels them.
- **`gpfg-ethics`, read in full** (an overlay, not counted): Norway's Ministry of Finance, *Interim ethical guidelines for
  the Government Pension Fund Global*, established 2025-11-07 (page dated 2026-01-21), which repeal the 2014 guidelines
  (read as amended to 2022-09-05) ([GPFG guidelines][gpfg-int], [GPFG 2022][gpfg-2022] F), with Norges Bank's list of excluded and observed companies
  ([NBIM][nbim] F, last updated 2026-08-11). `gpfg-ethics@0.1.0`, `framework: secular`, `binding: overlay`, `edition:
  2025-11-07-interim`, `status: active`, NEW `publisher_state: revocations-only` since 2025-11-07, term prefix `GPFG`
  (five open terms). Its product criteria are B7 entries computed from company data, each with its E-id; its conduct
  criteria, and whatever only a judgement can decide, come through B11 on Norges Bank's list, matched by legal name (the
  list carries no ISIN or LEI), a near-match held, never failed. Every GPFG line prints that the list is frozen apart
  from revocations, and that a criteria line is the tool's reading of the guidelines, never a GPFG decision (§6.2).
  At setup (proposed) its two halves are each a toggle, the operator's choice as B11's categories are: `criteria` (B7,
  computed) and `list` (B11), both on by default, an exclusion binding and an observation printed, never applied; where
  the halves disagree both lines print, and the overlay fails if any enabled half fails.

**More screening sets: the search before launch (NEW, 5c (iii)), each read in full on 2026-11-15** (every value with
its quote, the scope label of each, its open terms and its sources: [design/more-sets.md](design/more-sets.md)). Each
set ships labelled for what it is: a regulator's or an exchange's screen, a Shariah board's screen, an index publisher's
screen, a screening vendor's screen, one fund manager's screen, one fund's screen, or a configuration of a held set. A
publisher's own scope limit is printed with its verdicts (the labels: design/more-sets.md's catalogue).

- **`tkbb-shares`** (NEW; a Shariah board's screen, market-wide, Türkiye): TKBB's participation-finance share standard, with the Central Advisory Committee's Guide and purification guide, `edition: 2024-07-18+guide+purif-2023-07-13` ([TKBB Standard][tkbb-std] F); debt and interest-bearing assets each ≤ 33% of total assets, impermissible income ≤ 5% of total income, an activity test with no tolerance; term prefix `TKBB` (12 open terms); [values](design/more-sets.md#tkbb-shares).
- **`sec-srilanka`** (NEW; a regulator's screen, Sri Lanka's national standard): the SEC's *Standard Shariah Compliant Securities Screening Methodology*, enclosed with directive SEC/DDG/2026/02/50, `edition: 2026-02` ([SEC Sri Lanka][seclk] F); debt < 33% of total assets or of the higher of total assets and market cap (`SECLK-Q14`), impermissible investments < 33% of total assets, impermissible income < 5% of total income; term prefix `SECLK` (14); [values](design/more-sets.md#sec-srilanka).
- **`cmda-maldives`** (NEW; a regulator's screen, Maldives; its publisher applies it to companies listed, or seeking a listing, on the Maldives exchange): CMDA's Regulation No. 2013/R-55, `edition: 2013-07` ([CMDA 2013/R-55][cmda-r55] F); debt ≤ 33% of total tangible assets, interest-bearing receivables and securities ≤ 33% of total assets, excluded-activity revenue ≤ 5% of total revenue, purification owed by the issuer; term prefix `CMDA` (10); [values](design/more-sets.md#cmda-maldives).
- **`msx-shariah`** (NEW; an exchange's screen, Muscat; its publisher applies it to MSX-listed securities; IdealRatings on AAOIFI SS-21): the *MSX Shariah Services Guide*, `edition: 2026-09` ([MSX guide][msx-sg] F); interest-bearing loans, and interest-bearing investments, each < 30% of the 12-month average market value, non-compliant income < 5% of total income, ten excluded activities; term prefix `MSX` (7); [values](design/more-sets.md#msx-shariah).
- **`jo-iftaa-ase`** (NEW; a Shariah board's screen, Jordan's national fatwa board): Resolution No. (271) (2/2019), drafted by the Amman Stock Exchange's Sharia Advisory Committee, `edition: 2019-01` ([Iftaa' Resolution 271][joif-271] F); borrowing and deposits at interest ≤ 25% of book equity, summed or each (`JOIF-Q11`), revenues or expenditures from a prohibited element ≤ 5% of total revenues; term prefix `JOIF` (11); [values](design/more-sets.md#jo-iftaa-ase).
- **`bbi-sase`** (NEW; a Shariah board's screen for one exchange's list, Sarajevo; it prints its publisher's scope limit): Bosna Bank International's Shariah Board, the BBI-SASE list criteria, `edition: 2025-12` ([BBI-SASE][bbi-sase] F); interest-bearing liabilities, and cash plus interest-bearing items, each < 33.333% of total assets, cash plus receivables < 50%, prohibited income < 5% of total income; term prefix `BBI` (11); [values](design/more-sets.md#bbi-sase).
- **`nifty-tasis`** (NEW): NSE Indices' *Methodology Document for Equity Indices* (November 2026)
  §34, on TASIS's Shariah Supervisory Board's norms, with TASIS's FAQ; `edition: 2026-11+tasis-faq-2022-10`
  ([NIFTY-M][nifty-m] F). An index publisher's screen on a Shariah advisor's norms, market-wide (India):
  interest-based debt ≤ 25% of total assets; interest income plus an imputed 7.5% return on interest-based investments
  ≤ 2.5% of total income; receivables plus cash ≤ 90% of total assets; no interest-bearing-assets test. `NTASIS` (12
  open terms; [design/more-sets.md](design/more-sets.md#nifty-tasis)).
- **`solactive-world-shariah-select`** (NEW): Solactive AG's *Index Guideline* for its World Equity
  Shariah Select Index, Version 1.0 (2025-03-28), on IdealRatings' data; `edition: 2025-03` ([SOLWESS-GL][solwess-gl]
  F). An index publisher's screen for one index, no Shariah board named: debt, and cash and equivalents, each < 30% of
  the 36-month average market value of equity; non-permissible income, all interest included, < 5% of total revenues;
  ten sectors, defence and weapons and music among them, cumulatively at most 5%. `SOLWESS` (7 open terms;
  [design/more-sets.md](design/more-sets.md#solactive-world-shariah-select)).
- **`iifa-oic`** (NEW): the OIC's International Islamic Fiqh Academy, its resolutions on shares (Nos.
  63, 130 and 226, with the rulings they rest on); `edition: derived` ([IIFA-63][iifa-63] F). A fiqh academy's general
  rulings, for every market, and the strictest set: interest-bearing debt, interest-bearing assets and impermissible
  income each none permitted (`revisable_if` the Academy rules on the question it postponed in 1995); no illiquid floor
  for an operating company; it will pass few companies. `IIFA` (8 open terms;
  [design/more-sets.md](design/more-sets.md#iifa-oic)).
- **`almaqased`** (NEW): the Almaqased Center for Economic Consultancy's methodology for studying
  listed companies, its 2026 update (2026-10-22); `edition: 2026-10` ([ALMQ][almq] F). A research centre's yearly
  screen, applied by its publisher to the Saudi market: non-Shariah borrowing and/or investment ≤ one third of total
  assets; prohibited revenues, interest counted, ≤ 5% of total revenues; a pass graded pure or mixed (mixed
  `BORDERLINE`); purification at fixed rates on balances. `ALMQ` (9 open terms;
  [design/more-sets.md](design/more-sets.md#almaqased)).
- **`alrajhi-capital`** (NEW): Al Rajhi Capital's Shariah Board, *Shariah guidelines for trading and
  investment in stocks* (the Arabic page as served 2026-11-15), with product control no. 6; `edition:
  page-2026-11-15+pc6-2022-08` ([ALRC][alrc-ar] F). A brokerage Shariah board's market-wide screen (Saudi):
  interest-based borrowing ≤ 33% of total market value unless market value is below enterprise value (undefined; the page changed by 2026-12-21, the package has the new text); no
  interest-bearing-assets test; prohibited income ≤ 5% of total revenue; data from statements of any period, audited or
  not. `ALRC` (11 open terms; [design/more-sets.md](design/more-sets.md#alrajhi-capital)).
- **`kib-shares`** (NEW): Kuwait International Bank's Fatwa and Shariah Supervisory Board, Resolution
  2011/05, in its fatwa book's second edition; `edition: 2024-06` ([KIB][kib] F). A bank Shariah board's screen for its own
  investments (Kuwait), a thin configuration of AAOIFI SS-21 at 33%: interest-based borrowing, and interest-based deposits, each < 33% of market value;
  prohibited revenue ≤ 5% of total revenues; no illiquid floor; the latest audited statements. `KIB` (8 open terms;
  [design/more-sets.md](design/more-sets.md#kib-shares)).
- **`cham-bank-shares`** (NEW; a Shariah board's screen, one Islamic bank's, Syria; thin): AAOIFI SS-21
  §3/4's four controls in the board's Arabic at `fcna`'s ratio values (interest borrowing and interest deposits each
  < 30% of market value, no window; prohibited revenue, interest counted, ≤ 5% of total revenues), SS-21's period-end
  purification per share, and a sale at once on a breach with the gain kept; `edition: undated@sha256:baa632c2`, term
  prefix `CHAM` (nine open terms) ([CHAM-SH][cham-shares] F; [design/more-sets.md](design/more-sets.md#cham-bank-shares)).
- **`bisb-bahrain`** (NEW; a Shariah board's screen, one Islamic bank's, Bahrain; a thin configuration of
  `aaoifi-ss21`): fatwa 20/8 (2009-03-01) adopts SS-21 §3/4 by enumeration, with the market value a trailing 12-month
  average (`BISB-Q1`) and SS-21's 3/19 floor not listed (`BISB-Q9`: a company that fails only it is `BORDERLINE`);
  `edition: 2009-03-01`, `BISB` (nine) ([BISB-F][bisb-fatawa] F; [design/more-sets.md](design/more-sets.md#bisb-bahrain)).
- **`ratings-intelligence`** (NEW; a screening vendor's market-wide house screen, by S&P Dow Jones
  Indices' Shariah screening provider): debt, and cash plus interest-bearing securities, each < 30% of the 36-month
  average market value of equity; non-permissible income other than interest < 5% of revenue; nine activity headings with
  a converting-company rule; dividend purification counting interest; its own history in the cover; `edition:
  2026-09-09-page`, `RI` (seven) ([RI-PAGE][ri-page] F; [design/more-sets.md](design/more-sets.md#ratings-intelligence)).
- **`musaffa`** (NEW; a screening vendor's market-wide house screen, its own reading of AAOIFI, not
  SS-21's text): interest-bearing debt and interest-bearing assets each fail above 30% of the trailing 36-month average
  market value; impermissible revenue, interest included, plus doubtful revenue, fails above 5% of total revenue; nine
  excluded activities, arms and defense products among them; purification on the holder over the period held; `edition:
  2026-11-15-page`, `MSFA` (ten) ([MSFA][msfa] F; [design/more-sets.md](design/more-sets.md#musaffa)).
- **`islamicly`** (NEW; a screening vendor's certified screen for its own platform, a thin configuration
  of `s-and-p-shariah`): S&P Shariah's ratios at < 30% of the 36-month average market value, operating non-permissible
  income with all interest < 5% of "Total Income" (`ISL-Q1`), its nine activities, no band and a holder's 90-day exit,
  purification on dividends with trading gains out; `edition: 2026-07-28-annexure`, `ISL` (nine)
  ([ISL-ANNEX][isl-annex] F; [design/more-sets.md](design/more-sets.md#islamicly)).
- **`edge-alamin`** (NEW; one fund's screen, Bangladesh): interest borrowing < 25% and cash plus
  interest-bearing securities < 30% of the 36-month average market cap; haram assets ≤ 15% of gross total assets (NEW
  `B2b`); interest, other non-Shariah and Islamic-mode income < 5% of total (net) revenue; receivables < 49%; a held
  company's debt tolerated to 33%; an IPO branch on total assets (NEW `applies_to: ipo_subscription`); `edition: 2023-02`,
  `EDGE` (sixteen) ([EDGE-SC][edge-sc] F; [design/more-sets.md](design/more-sets.md#edge-alamin)).
- **`albilad-capital`** (NEW): Albilad Capital's Shariah controls, Annex (1) of a public Saudi equity
  fund's terms (last updated 2025-03-10; the same annex in a second fund's terms of 2026-08-17), set by the fund's Shariah
  committee, `edition: 2025-03-10` ([ALBC-TC][albc-tc] F). One fund manager's screen: prohibited financing, and prohibited
  investments, each ≤ 33% of the greater of total assets and the last 24 months' market value; prohibited revenues ≤ 5% of
  total revenues; a permissible activity, with no list; on a breach no new buys, and a sale within 90 days with no loss,
  else within a year. Term prefix `ALBC` (eleven open terms); the values:
  [design/more-sets.md](design/more-sets.md#albilad-capital).
- **`meethaq-oman`** (NEW): the *Meethaq Equity Fund* prospectus, §4.5, set by the fund's Shariah
  Supervisory Board (Oman), `edition: 2026-07-21` (§4.5 unchanged since 2024; the Arabic prevails) ([MTHQ-P][mthq-p] F).
  One fund's screen: interest-bearing debt, and interest-bearing deposits, each ≤ 30% of market capitalization; haram
  income, interest included, ≤ 5% of total income; liquid assets with receivables ≤ 67% of total assets, above which the
  shares trade only under the rules of money exchange (`BORDERLINE`); no ratio test for a company run wholly on Shariah
  principles. Its Board's 2024 decision to rely on the S&P Shariah index is printed in its cover (`MTHQ-Q14`). Term prefix
  `MTHQ` (fourteen open terms); the values: [design/more-sets.md](design/more-sets.md#meethaq-oman).
- **`taurus-ethical`** (NEW): Taurus Asset Management's *Scheme Information Document, Taurus Ethical
  Fund* (2025-11-28), its "Ethical Investment Framework", with addenda 13/2025-26 and 06/2026-27 and its Shariah advisor's
  2026 certificate, `edition: 2025-11-28+add13-2026-03-06+add06-2026-09-30+cert-2026-07-07` ([TAURUS-SID][taurus-sid] F).
  One fund's screen, labelled so at setup: interest-bearing borrowing and debt ≤ 25% of total assets; interest and
  interest-linked income ≤ 4% of total income; no interest-bearing-assets, illiquid or receivables test; any income from a
  listed business fails the company, the list following Shariah and Jain principles together (meat, poultry and leather
  among them); the advisor's purification per holder, by days held, on interest income. Term prefix `TAUR` (ten open
  terms); the values: [design/more-sets.md](design/more-sets.md#taurus-ethical).
- **`egx33-shariah`** (NEW): the Egyptian Exchange's *EGX33 Shariah Index Methodology*, August 2026, in
  English and Arabic, with the criteria its Shariah Committee approves, `edition: 2026-08` ([EGX33][egx33] F). One index's
  screen, set by an exchange's Shariah committee: interest-bearing borrowings, and interest-bearing investments of any
  term, each ≤ 33% of the greater of total assets and the review period's average market capitalization; non-compliant
  income ≤ 5% of total revenues; liquid assets ≤ 70% of total assets (B10); sixteen excluded activities by main business
  activity, every weapon and military product among them; common stock only; a constituent that fails one financial test
  other than income may be kept for one review period. Term prefix `EGX` (ten open terms); the values:
  [design/more-sets.md](design/more-sets.md#egx33-shariah).
- **`darulifta-deoband`** (NEW): the Darul Ifta of Darul Uloom Deoband, India, its answers on investing
  in shares, `edition: derived` (the newest share answer by fatwa number posted 2025-05-09) ([DEOB-8522][deob-8522] F). A
  Shariah board's general conditions (a Darul Ifta): interest-bearing loans ≤ 33% of total capital, the base open (`DEOB-Q1`); funds
  earning interest ≤ one third; interest income purified, not tested; impermissible business below half, any share
  computed too (`DEOB-Q5`); some non-cash assets, with the face-value rule; dividends purified by the interest share of
  income, gains not. Its Terms of Use reserve reproduction, so its values are in the tool's words, with links. Term prefix
  `DEOB` (twelve open terms); the values: [design/more-sets.md](design/more-sets.md#darulifta-deoband).
- **`saturna-amana`** (NEW): Saturna Capital's equity screen for its Amana fund family, stated at the
  adviser's own links that name no edition (its Halal Investing page dated 2025-02-26), `edition: 2026-11-15-page`
  ([SAT-FUNDS][sat-funds] F). One fund manager's screen, a US fund adviser's house screen, not FCNA's ruling: total debt ÷
  market cap fails above 33%, and accounts receivable ÷ total assets above 45%, each on a trailing 12-month average (what
  is averaged is open); haram revenue, interest included, fails above 5% of revenue; a business over 5% of revenue in
  conventional finance, insurance, gambling, alcohol, pork, adult content or tobacco, among others, is excluded, and so is
  any producer of directly lethal weapons or of military AI (dual-use components pass; dual-use AI passes while defence
  sales stay under 5% of total revenue). Term prefix `AMANA` (eight open terms); the values:
  [design/more-sets.md](design/more-sets.md#saturna-amana).
- **`hfc-palestine`** (NEW; a Shariah board's screen: a national fatwa council's general rulings,
  Palestine): the Higher Fatwa Council of Palestine's resolutions on shares (51/2; 103/1, 2013; 133/1, 2015;
  143/1, 2016; 211/1, 2022; 218/1, 2023) with its rulings on financing lines, activities and conduct, `edition: derived`;
  interest-bearing debt, interest-bearing assets and impermissible income each none permitted, the 30% and 5% tolerance
  rejected by name; tawarruq and conventional banks' "murabaha" counted as riba debt; no illiquid floor for an operating
  company; share lending permitted; shown current by the Council's own archive and "latest ten" page, read 2026-11-15 to
  240/2 (2026-09-24); term prefix `HFCP` (13 open terms) ([detail](design/more-sets.md#hfc-palestine);
  [HFCP-103][hfcp-103], [HFCP-218][hfcp-218], [HFCP-list][hfcp-list] F).
- **`secp-sgr`** (NEW; a regulator's screen, Pakistan): SECP's notified minimum for
  Shariah screening of listed shares, S.R.O. 1348(I)/2023 of 2023-09-19, with the *Shariah Governance Regulations, 2023*,
  reg. 10(1)(a), `edition: 2023-09-19+sgr-2023`; interest-bearing debt < 37% and non-compliant investments < 33% of total
  assets, non-compliant income < 5% of gross plus other revenue, illiquid assets ≥ 25% and price ≥ net liquid assets per
  share, core-business exclusions, and a two-quarter hold then a 30-day sale (`SGR-Q8`); shown current under row 5d
  (i)(a) by SECP's Notifications list, read 2026-11-15, whose one row listed by number only ("SRO1351(1)2023 dated
  22-09-2023"), read 2026-11-16, is S.R.O. 1351(I)/2023, on company-law powers, not Shariah screening;
  `authority: regulator`; term prefix `SGR` (11 open terms)
  ([detail](design/more-sets.md#secp-sgr); [SECP-SRO1348][secp-sro1348], [SECP-notifs][secp-notifs],
  [SECP-SRO1351][secp-sro1351] F).
- **`snb-capital`** (NEW; one fund manager's screen, Saudi): SNB Capital's Shariah
  committee's investment controls, §25(d) of its public funds' terms, `edition: 2026-08-20`; interest-bearing deposits,
  and interest-bearing borrowing, each ≤ 33% of the greater of total assets and total market value; non-compliant income
  from any source ≤ 5% of total income; named activities excluded, insurers unless a Shariah committee supervises them;
  a 90-day sale, with a committee-approved hold for a slight debt overshoot; shown current by the manager's own links,
  byte-identical to the regulator's copies; term prefix `SNBC` (10 open terms) ([detail](design/more-sets.md#snb-capital);
  [SNBC-TC][snbc-tc] F).
- **`riyad-capital`** (NEW; one fund manager's screen, Saudi): Riyad Capital's Shariah
  committee's standards, §25(d) of its Shariah funds' terms, `edition: 2026-10-07`; interest-bearing debt, and
  interest-bearing deposits and bonds, each ≤ 33% of the company's average market value; prohibited income ≤ 5% of total
  income; a main-activity list; a failing holding sold within 90 days of the review unless it is in the fund's benchmark
  index (printed, not applied); shown current by the manager's own link, byte-identical to the regulator's copy; term
  prefix `RIYC` (9 open terms) ([detail](design/more-sets.md#riyad-capital); [RIYC-TC][riyc-tc] F).
- **`alinma-investment`** (NEW; one fund manager's screen, thin, Saudi): Alinma
  Investment's Shariah controls, §25(d) of its funds' terms, published as "the most prominent" of its committee's
  rulings, `edition: 2026-03-29`; the prohibited activity or element (an investment, owning a prohibited thing, or an
  interest-bearing deposit), and riba borrowing, each ≤ 33.3% of the greater of total assets and the 12-month average
  market value; prohibited revenue ≤ 5% of total revenue; prohibited purposes excluded, with no list; on a breach, no new
  buys and a sale as soon as possible; shown current by the manager's own link, byte-identical to the regulator's copy;
  term prefix `ALNM` (9 open terms) ([detail](design/more-sets.md#alinma-investment); [ALNM-TC][alnm-tc] F).
- **`derayah-saudi-equity`** (NEW; one fund's screen, Saudi): the Shariah controls of a
  public Saudi equity fund Derayah Financial manages, Annex (1) of its terms, set by the committee its Shariah adviser,
  the Shariyah Review Bureau, appointed, `edition: 2026-09-27`; conventional loans and financing of every kind < 30% of
  the greater of market value and total assets; conventional or non-compliant assets < 30% of the greater of the average
  market value and total assets; non-compliant revenue, interest included, < 5% of total revenues; a core-activity list
  (genetic manipulation outside medical research, cinemas and music among it); purification per share held; for an IPO,
  net assets in place of market value; shown current by the fund page's only terms link, byte-identical to the
  regulator's copy; term prefix `DRYS` (10 open terms) ([detail](design/more-sets.md#derayah-saudi-equity);
  [DRYS-TC][drys-tc] F).
- **`derayah-opportunistic`** (NEW): one fund's screen (Saudi), Annex (1) of a Derayah public equity fund's terms,
  `edition: 2026-09-27` ([DRYO-TC][dryo-tc] F): conventional debt, and all cash plus interest-bearing securities, each
  ≥ 30% of total assets fails; non-compliant investment income ≥ 5% fails, its denominator unstated; a core-business or
  cumulative 5%-of-revenue activity test; purification per share held; term prefix `DRYO` (seven open terms)
  ([design/more-sets.md](design/more-sets.md#derayah-opportunistic)).
- **`pex-alquds-islamic`** (NEW): a regulator's controls for one exchange's Islamic index (Palestine), the Palestine
  Capital Market Authority's board decision No. (1), citing AAOIFI SS-21, `edition: 2022-03@sha256:8922cf43`
  ([ALQI-PCMA][alqi-pcma], [PCMA-INSTR][pcma-instr] F): interest-based borrowing, and interest-bearing investments and
  deposits, each ≤ 30% of total assets; non-compliant revenue ≤ 5% of total revenues and non-compliant expenses ≤ 5% of
  total expenses; conventional finance excluded, and any objective contrary to Shariah; shown current under row 5d
  (i)(a); term prefix `ALQI` (nine open terms) ([design/more-sets.md](design/more-sets.md#pex-alquds-islamic)).
- **`bse500-shariah`** (NEW): one index's screen (India), BSE Index Services' *BSE 500 SHARIAH Methodology*, August 2026,
  its list supplied by ShariahCap LLP, `edition: 2026-08` ([BSE500SH-M][bse500sh-m] F): debt < 25% of total assets;
  non-permissible revenue, all interest included, < 3% of total revenue (< 4% until 2025-09-19); eight core-business
  activities excluded; no interest-bearing-assets test; term prefix `BSESH` (eight open terms)
  ([design/more-sets.md](design/more-sets.md#bse500-shariah)).
- **`askimam`** (NEW): a Darul Iftaa's standing answer (South Africa), Askimam's answer #46129, `edition: 2020-09-10`
  ([ASKIM-46129][askim-46129] F): loans on interest, and interest-bearing securities, each ≤ 30% of total assets;
  prohibited income, interest counted, ≤ 5% of total revenue; a business screen of six groups and a catch-all; shown
  current under row 5d (i)(a); values in the tool's words; term prefix `ASKIM` (eight open terms)
  ([design/more-sets.md](design/more-sets.md#askimam)).

**The launch count (NEW).** Forty-seven screening sets, all enableable, each read in full from its current
edition, each `status: active`: `dic-screen` (the fallback when nothing is chosen, OQ 3), `fcna`, `aaoifi-ss21`,
`psx-meezan` (a T3 source of DIC's hierarchy), `ftse-yasaar`, `ftse-idealratings`, `fr-idealratings`, `sc-malaysia-sac`,
`dfm-shares`, `ojk-des`, `msci-islamic-m`, `s-and-p-shariah` and `djim`; and the thirty-four the search
before launch read in full on 2026-11-15 (above; [design/more-sets.md](design/more-sets.md)), `tkbb-shares`, `sec-srilanka`, `cmda-maldives`, `msx-shariah`, `jo-iftaa-ase`, `bbi-sase`, `nifty-tasis`, `solactive-world-shariah-select`, `iifa-oic`, `almaqased`, `alrajhi-capital`, `kib-shares`, `cham-bank-shares`, `bisb-bahrain`, `ratings-intelligence`, `musaffa`, `islamicly`, `edge-alamin`, `albilad-capital`, `meethaq-oman`, `taurus-ethical`, `egx33-shariah`, `darulifta-deoband`, `saturna-amana`, `hfc-palestine`, `secp-sgr`, `snb-capital`, `riyad-capital`, `alinma-investment`, `derayah-saudi-equity`, `derayah-opportunistic`, `pex-alquds-islamic`, `bse500-shariah` and `askimam`. Overlays (`gpfg-ethics` and the
ethical sets of §3.3a) are not screening sets, and `topic-rulings` extends `dic-screen` rather than standing alone, so
neither is counted. The catalogue has no size limit (5c (ii)(a)), so all forty-seven ship (the count and the candidates:
[design/criteria-detail.md §3](design/criteria-detail.md#the-launch-count-and-the-candidates-oq-5a-5c)). **The search
before launch (5c (iii)) ran on 2026-11-15:** other index publishers' and data vendors' Shariah series, the Gulf
exchanges other than Dubai's and the wider Middle East and North Africa, South and Southeast Asia and Africa, and
scholarly institutions' own published screens (an institution's own screen for `psx-meezan`'s lineage included), with
the second SECP-approved process,
each find read from its publisher's own pages (pages that render only in a browser included). Every find whose full
current text was read and shown current ships above. Six stay candidates, each with the read that would ship it; two could not be
reached; thirteen texts read are recorded as not sets (criteria-detail §3). §8.3 step 11 holds what is left:
the candidates' reads.
- **Versioning is not optional:** the methodologies move (S&P Dow Jones Indices changed both its Shariah screens on
  2026-09-18; PSX's debt test changes from its November 2026 re-composition; OJK's debt ceiling falls in stages). So a set
  id is `<set-id>@<semver>`, with a separate `edition` field (the publisher's date, or `derived` for a set read from a
  body's fatwas rather than a dated text), and a fork pins the exact version. **A newer edition, and two versions of a
  set at most (5d (ii)).** A newer edition the repo has not read never ships: when a set's publisher issues a newer
  edition, or an issuer amends or replaces a regulation, a `new-info` PR (§5) reads it in full, and it ships as a new
  version of the set whose `edition` names it exactly (version, edition date, instrument number). Central then holds
  the newer version and the one before it; new setups and the default take the newer; a fork pinned to the older one
  keeps it and is offered the move (a set-edition bump, a PR the operator merges, §3.6). When a third edition ships, the
  oldest of the three leaves central, so no set is held in more than two versions, one per edition (how a version that
  corrects a package under the same edition counts, and where a removed version's findings stay: open row 5d (iii),
  its defaults applied). **At launch,** a package whose
  publisher has a later edition than the one read is not current (above), so it is a 5c candidate and does not ship.
  **Until a newer edition is read,** a shipped package whose publisher is seen to have one keeps its pinned version for
  every fork that pinned it, its cover checked at each read, prints `newer edition reported, not read (<date seen>)` on
  each verdict line under it, and is offered to no new setup (5d (ii)(a)'s notice). **A fork still pinned to a version
  central has removed** keeps its own installed copy, which goes on working, and each verdict line under it prints
  `version removed from central (<date>); move to <newer>` until the operator moves (open row 5d (iii), its default
  applied).

**One name per set (NEW).** Every place a file or a status names a set uses its full set id: the religious sets
`dic-screen`, `topic-rulings`, `fcna`, `aaoifi-ss21`, `psx-meezan`, `msci-islamic-m`, `s-and-p-shariah` and, NEW,
`djim`, `ftse-yasaar`, `ftse-idealratings`, `fr-idealratings`, `sc-malaysia-sac`, `dfm-shares`, `ojk-des` and the
thirty-four of [design/more-sets.md](design/more-sets.md), `tkbb-shares`, `sec-srilanka`, `cmda-maldives`, `msx-shariah`, `jo-iftaa-ase`, `bbi-sase`, `nifty-tasis`, `solactive-world-shariah-select`, `iifa-oic`, `almaqased`, `alrajhi-capital`, `kib-shares`, `cham-bank-shares`, `bisb-bahrain`, `ratings-intelligence`, `musaffa`, `islamicly`, `edge-alamin`, `albilad-capital`, `meethaq-oman`, `taurus-ethical`, `egx33-shariah`, `darulifta-deoband`, `saturna-amana`, `hfc-palestine`, `secp-sgr`, `snb-capital`, `riyad-capital`, `alinma-investment`, `derayah-saudi-equity`, `derayah-opportunistic`, `pex-alquds-islamic`, `bse500-shariah` and `askimam`
(`framework: religious`), and the
secular `gpfg-ethics`. That covers `SPLIT·<set-ids>`, the per-set ledger
columns, `Sets:`, `Sets at buy`, `Policy at buy`, `SETS:`, `STANDARD RULE:`, `MULTI-SET POLICY:` (its `waterfall`
ranking), `OVERLAYS:`, `DIFFERS·`, `extends:` and the absent-test lines. The one
short form is the manifest's `term_prefix` (§2.2), and it numbers undefined terms only (`DIC-Q1`, `FCNA-Q1`, §3.6;
the new sets' `FTSEY-`, `SCMY-`, `DFM-`, `SPSH-`, `DJIM-`, `FTSEIR-`, `FRIR-`, `OJK-` and `GPFG-`; and the more sets' `TKBB-`, `SECLK-`, `CMDA-`, `MSX-`, `JOIF-`, `BBI-`, `NTASIS-`, `SOLWESS-`, `IIFA-`, `ALMQ-`, `ALRC-`, `KIB-`, `CHAM-`, `BISB-`, `RI-`, `MSFA-`, `ISL-`, `EDGE-`, `ALBC-`, `MTHQ-`, `TAUR-`, `EGX-`, `DEOB-`, `AMANA-`, `HFCP-`, `SGR-`, `SNBC-`, `RIYC-`, `ALNM-`, `DRYS-`, `DRYO-`, `ALQI-`, `BSESH-` and `ASKIM-`).
Prose and the digest still name the publishers (DIC, FCNA). The ethical packages (§3.3a) follow the same rule:
`usccb-sri` (`framework: religious`), `msci-screened`, the `ethics-*` scaffolds and any `bds-*` list set a fork
authors (none ships, 14g; `framework: ethical`, OQ 14k); `usccb-sri` and `gpfg-ethics` carry `binding: overlay` (§3.7).
A set an operator tunes in their fork is that fork's own edition, `<set-id>+local` (§3.3a). No `jewish-faith` or `ethics-kosher-food` package ships (14e).

### 3.3a Ethical sets (NEW, row 14)

The ethical packages are opt-in exclusions, catalogued below by set id. Central holds their definitions, never a
verdict: a fork computes its verdicts with the sets it opted into (§3.7) and exports none, except inside a set-scoped finding
under one set, which code recomputes (§4.2 step 4). Invented instruments here
use `EX-ETH<n>`, so they cannot collide with `EX-CO1`-`EX-CO5`. Every table, value, menu and source:
[design/ethics-sets.md §3](design/ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a).
- **Two kinds of package.** *Publisher sets* (`authority: publisher`, §3.6): every value a publisher's quoted text with its
  edition. Proposed: `usccb-sri@0.1.0` (`edition: 2021-11`, `framework: religious`, Catholic), shown current and shipped (14b): USCCB's own Financial Reporting page, read on 2026-11-15, is kept up to date (audited statements
  through 2025) and links one investment-guidelines document, "Socially Responsible Investment Guidelines 2021", the
  edition read, so the page, read as USCCB's list of editions (§3.3's second test), shows nothing later ([USCCB, financial reporting][usccb-fin] F; its guidelines
  pages answered 403, not reached); `msci-screened@0.1.0` (`edition:
  2026-02`, `framework: ethical`), read in full on 2026-11-15 from the edition MSCI's methodology picker served as the latest, so shown current ([MSCI Screened][msci-screened] F), but a candidate, not shipped: a fork can apply only its eight business-involvement screens, since four of its screens (the UN Global Compact and three controversy flags) and its unrated rule rest on MSCI Solutions' own assessments, which no public list read carries, and its GHG step on its parent index, which a holdings screen does not have; a line a fork cannot measure is never a pass (§3.7), so applied as written it would hold every name (§3.3's quality rule); and the existing `gpfg-ethics`. *Scaffolds*
  (`authority: template`, `values: scaffold`, NEW): central defines the activity, the test, the denominator and the
  sources, and leaves the threshold `status: open` with **no interim** (OQ 14d); onboarding offers a menu of the
  published values that exist, each with its source, plus "my own value"; the fork's copy becomes `authority: user`,
  labelled user-authored on every verdict, and never leaves the fork. A scaffold with its threshold still open cannot be
  enabled (`ethics_threshold_authored`, §6.3).
- **`framework: ethical`** is NEW beside `religious` and `secular` (OQ 14k): a set that only excludes activities, with no
  ratio, purification or conduct blocks (its B1-B4, B6, B9 and B10 are `—`). **It is a label, not another kind of
  module (3a):** an ethical set is a criteria set like any religious one, with the same package schema and the same
  opt-in, and it counts as a choice the same way (§1.3); the label lets the overlay check run by type. **Disposal (OQ
  4b):** an ethical set may also carry a B5 **disposal** rule (`label: disposal`), giving away the share of a holding's
  profit that comes from the companies it excludes or the operator names, booked as an estimate (4e), and nothing else
  beyond its exclusions (§3.7); a secular set keeps the
  blocks its text, or its operator, gives it (a user-authored secular set may have ratio blocks, §6.2), and any B5 it
  carries is a disposal rule too. No published
  secular disposal standard was found (`N/A·NOT SOURCED`), so every such rule is user-authored, or a scaffold whose values
  the operator fills; central ships the mechanism and an example, never a value ([design/ethics-sets.md §3, "Disposal (B5)"](design/ethics-sets.md#disposal-b5-on-ethical-and-secular-sets-and-a-fund-held-new-oq-4b-4e)). Every one carries `binding: overlay` and is opted
  in as an **overlay** (`OVERLAYS:`), applied after the screening status, with one set or under any policy, nested ones
  included (§3.7, OQ 4d); so is `usccb-sri`, religious, but it too only excludes. The operator may instead rank one in
  the policy at setup (4d (ii), §3.7, §6.2).
- **The catalogue** (the B7 scaffolds, then the pack; no B11 list set ships): scaffolds `ethics-banking` and
  `ethics-insurance`, on core business (all banks, or all insurers, is user-authored); scaffold `ethics-defence`
  (`act_defence_non_weapon` and every weapons activity, a revenue share over total revenue); scaffold `ethics-sfr`,
  which **counts homes and never names a company** (`act_sfr_mass_ownership`, `test: count` on `count_sfr_homes_owned`
  at period end, from the filing, `entity_scope: consolidated+controlled_funds`), its menu three published definitions
  of a large holder of homes (none of them an exclusion rule), none pre-selected (OQ 14f); scaffold `ethics-weapons`, in
  three tiers the operator picks (controversial; + nuclear; + conventional weapons and, optionally, civilian firearms);
  the common-concerns pack, each concern its own toggle. **No BDS list set ships (14g (c)).** What was read stays in
  the record, so a fork can author a list set on B11 later, opt-in and held by reference, the categories that count the
  operator's, each list's caveat printed with every verdict: `bds-afsc` and `bds-movement`, live lists served at their publishers' undated links, so each
  read is current by §3.3's rule (a package reads in full the list's own criteria and caveat; its entries are fetched at
  screening, each verdict carrying the snapshot's date and sha256, and new entries are not a new edition of the package,
  while a changed criteria page is); and `bds-ohchr`, read in full from A/HRC/63/20 (September 2026, OHCHR's advance
  edited version, pinned by its symbol and the sha256 of the file read), and shown current by §3.3's second
  test: OHCHR's own database page, read 2026-11-15, lists every edition from 2018 to 2026, the last A/HRC/63/20, and
  says that until the next update *"the most recent formal version of the database continues to be that provided by
  OHCHR in 2026"* ([OHCHR, database page][ohchr-page] F; its session-63 reports page and session-31 database page
  answered 403 to the fetcher, not reached). The pinned edition is that formal report; between reports the page may
  move an enterprise from its list of those involved to its list of those no longer involved, as the package's caveat
  says. An official version under the same symbol is a new read (NEW): no text read says an official version would match the advance edited one, so it is read in full and pinned, by the same symbol with its own sha256, as a new version; until then the package stays pinned to the file read, and a fork whose fetch under that symbol returns another sha256 treats it as a newer edition reported but not read (5d (ii)). `bds-ohchr` is complete and current in the record, for a
  fork that authors it; B11 and lists held by reference stay (14l (a)), since `gpfg-ethics` reads Norges Bank's list
  through B11, and B11 is built and tested on a fixture list set (§3.5 (4)).
- **Not in the catalogue: kosher** (row 14e). No published, complete screen was reached for either reading, so the
  user-authored path covers both (§3.6).
- **A neutral note on law** goes with any BDS list set a fork authors, printed before its yes: ([TX-808][tx-808], [JVL][jvl] F) some US states restrict boycott-based decisions by state
  bodies (state contracts, public pension funds); the tool records the operator's choice and gives no legal advice;
  outside the US it is `N/A·NOT SOURCED`; an operator who manages public money is told to take advice before enabling a
  list set.
- **Where these exclusions are already covered:** banking is excluded by every religious set (and B1-B3 exclude most
  banks anyway); conventional insurance is named in this design's cells by every launch screening set but DIC and AAOIFI SS-21: FCNA, PSX–Meezan, MSCI Islamic, S&P Shariah (Islamic insurers excepted), DJIM, `ftse-yasaar`, `ftse-idealratings`,
  `fr-idealratings`, `sc-malaysia-sac`, `dfm-shares` and `ojk-des` (each cell in [design/ethics-sets.md §3](design/ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a)); whether DIC's texts exclude it elsewhere is a determination for
  `dic-screen`, not this section. DIC never fails defence alone. The new sets serve operators who want these screens on
  their own, or on top of a religious set.
- **Tuning an ethical set's amounts in a fork (NEW).** In their own fork an operator may change an ethical set's
  amounts (a revenue share, a count, a threshold). The changed set is then the fork's own edition: it extends the
  published one (`extends: <set-id>@<semver>`, each changed field an `overrides` entry with `source: user-authored`,
  §3.6), it is `authority: user`, its id carries the fork's mark (`<set-id>+local`), and every verdict line under it
  prints the operator's values, never the publisher's ("`FAIL — <set-id>+local (your value, tuned <date>)`"). A tuned
  value reaches central only as a new set, through §5's set row; `/contribute` refuses an `authority: user` set (§4.1).
  Setup offers the tuning when a publisher ethical set is chosen (§6.2).
  **Which sets, and what tuning is.** The placement question (4d (ii)) covers every overlay set of §3.7: the
  `framework: ethical` scaffolds and pack, `gpfg-ethics` and `usccb-sri`; that is what "an ethical set" means at setup.
  Tuning changes a value a publisher's text set, so the tuning offer is made for a chosen publisher set among them
  (`gpfg-ethics`, `usccb-sri`). Filling a scaffold is not tuning: a scaffold's open threshold, filled at setup from its
  menu or as the operator's own value, leaves a fork copy that is already `authority: user` and labelled user-authored
  (above), and it keeps the scaffold's id; only a tuned publisher set takes the `+local` mark.

### 3.4 Two real sets on the same blocks: DIC and FCNA

This section maps two real sets onto the same blocks; DIC and FCNA are two published standards whose texts the
public REFERENCE files already source and quote (PSX–Meezan is not used here). B1's threshold and B3
are the same; B1's denominator and window, both numerators, B4 and B4b (absent under FCNA), B5, B6, B7's weapons rule, B9
and the hierarchy differ, so nine of the eleven rows differ on at least one field or are absent on one side. **FCNA gets a
package of its own, `fcna`, not an `extends: dic-screen@0.1.0`.** Each row, and what an operator who opts into both gets
under `all` and `waterfall` (§3.7's rules applied): [design/criteria-detail.md §4](design/criteria-detail.md#4-dic-and-fcna-on-the-same-blocks-value-by-value-core-34).

### 3.5 Four worked examples (invented instruments)

Each is `criteria/evaluate.py`'s expected result under the set it names, tested by the step that builds the set (§8.3:
`dic-screen@0.1.0`, `fcna`, PSX–Meezan and MSCI at step 4; GPFG and the ethical rows at step 4b, where the overlay rule is
built; `+ topic-rulings` rows at step 9). In full: [design/criteria-detail.md §5](design/criteria-detail.md#5-worked-examples-1-3-core-35), and (4) in [design/ethics-sets.md §4](design/ethics-sets.md#4-worked-example-4-ethical-sets-on-invented-instruments-core-35).
1. **"Interest-bearing assets / market value: DIC 30%, another set 33%."** `EX-CO1` passes DIC and FCNA and fails MSCI
   M-Series and PSX–Meezan: the sets differ on the numerator, the denominator, the window and the comparator, and the block
   schema stores all four, so the tool shows *why* the verdicts differ. DJIM and S&P Shariah are **not** 33% sets on this block: each
   reinstated its cash screen at < 30% from 2026-09-18 (DJIM over a 24-month average, S&P Shariah over 36 months, §3.3). FTSE–Yasaar's
   board opinion says "should not exceed 33.333%" ([FTSE-Y][ftsey] R), while its current Ground Rules, v4.6, say cash and
   interest-bearing items "are less than 33.333% of total assets" (rule 4.3.2 B, [FTSE–Yasaar Ground Rules][ftsey-gr] F). The
   `ftse-yasaar` package (§3.3) carries the Ground Rules' `<`, the publisher's own methodology text, and records the
   opinion's "should not exceed" beside it as a difference of wording between the two documents.
2. **"Impermissible-income share."** The concept stores classified revenue lines, each with its E-id; a set decides which
   classes count and over what denominator, and a topic ruling fixes a classification, never a stated threshold. `EX-CO2`
   passes DIC, DIC `+ topic-rulings` and PSX–Meezan and fails MSCI M-Series; `EX-CO5` (impermissible sales 2 and interest
   4 on revenue 100) fails DIC and FCNA alike at 6%, where a package that left interest out would pass it at 2%, the
   lenient reading chosen silently, which §3.7 forbids. `EX-CO5` is a §8.3 step-4 fixture.
3. **"A lease at fixed rent is a deferred sale."** The repo's lessor lease-receivables determination governs B2's
   numerator and B3's classification, not the lessee's debt (B1, the separate determination §1/§1A). `EX-CO3`'s B2 is
   25.0% spot / 27.8% average under DIC (the lines open, counted by caution) and 13.0% / 14.4% with `topic-rulings`. The
   example's title folds two not-ribā categories into one; the package keeps them as two rules with one consequence, so each
   can be revised on its own fatwa (the ruling: §3.6).
4. **Ethical sets** (`EX-ETH1`-`EX-ETH3`, `EX-ETH5`): DIC passes a defence-electronics maker that `ethics-defence` fails;
   `ethics-sfr`'s verdict turns on the chosen count and scope; a list set fails a holding company that consolidates a named subsidiary, and is `ACTIVITY-UNRESOLVED` (hold, never add) when
   its edition is older than `max_age_days` or unreachable. `EX-ETH5` runs on NEW `fixture-b11`, a test-only list set on an
   invented dated list (`TESTS/fixtures/lists/`), so it tests B11 and `entity_scope` with no BDS list set shipped
   (14g), and never fetches a live list.

### 3.6 Set packages, inheritance, hierarchy, rulings, all on the existing seam

**Package (NEW):**

```
criteria/sets/<set-id>/<semver>/
  manifest.json      # layer: criteria, kind: set, and the per-kind `criteria` block (§2.2)
  standard.md        # the set in standard.example.md's exact format: header, exclusions, thresholds table
                     #   (Numerator lines, Denominator, On breach), READINGS, conduct rules, adjustment, Undefined terms
  blocks.json        # one value object per block (below), valid against schemas/block_value.schema.json
  rulings/<topic>.md # attached rulings, in the determinations' record format
  citations.json     # every quote, for verify_citations.py (exit 0 required)
  expected_standard.md  # the reviewed render, the fixture for NEW criteria/render.py
  evals/             # house layout; the mutant is a package with one unsourced value
```

`schemas/block_value.schema.json` (NEW) types every block's fields, and gives every value a
`status: defined | open | absent | not_sourced`. An `open` value carries its `term_id` and `interim`; `absent` is the
`—` of §3.1; `not_sourced` is `N/A·NOT SOURCED`. Line ids come only from the vocabulary of §3.1.

(Two value objects, DIC on B2 and the `topic-rulings` value that fills its open lines: [design/criteria-detail.md §6](design/criteria-detail.md#6-two-block-value-objects-core-36).)

**The fork's `INPUTS/standard.md` stays the one file every prompt reads** (§C unchanged); `/onboard` Group C composes it
from the chosen packages. Its layout (NEW):
- each set is a **generated region**, fenced `<!-- set:<set-id>@<semver> BEGIN -->` … `<!-- set:… END -->`, holding that
  set's header lines, thresholds rows, conduct rules, adjustment and its own `DETERMINATION HIERARCHY`;
- the first screening set's header (the first lead in the policy line's order, §3.7, which under a flat `waterfall` is
  the top-ranked set and under bare `all`, which names no set, the first screening set on `SETS:`; with overlays only,
  the overlays) goes in `STANDARD`, the name the prompts read; with no set chosen
  (OQ 3), `dic-screen`'s region is generated and `SETS:` reads `dic-screen@<semver> (no set chosen: DIC applies, the
  default)`, the line setup's summary and every report header print. **`CROSS-CHECK` is retired (NEW):** the shipped field is advisory by design
  (`standard.example.md`: "optional second standard"; W records a cross-check figure "clearly not as the operative
  number"), which is the advisory option §3.7 removes. NEW lines replace it: `SETS:` (every opted-in set with its
  edition, overlays included), `MULTI-SET POLICY:` (`all`, `waterfall: <set-a> > <set-b>`, or a nested line in §3.7's
  grammar, written only with two or more screening sets) and `OVERLAYS:` (which sets on `SETS:` are overlays). W's adjustment line books the amount q.12's
  `STANDARD RULE` names, with every other set's beside it, labelled; `/onboard` q.11 asks the policy instead (§6.2); both
  are prompt or skill changes, through `ab-test` (§8.1, §8.3 step 4);
- the thresholds table gains a `Set` column; undefined terms are numbered per set with the manifest's `term_prefix`
  (`DIC-Q1` in `dic-screen`, `FCNA-Q1` in `fcna`), so two sets' `Q1`s never collide, and §C5's label becomes `on DET <term_prefix>-Q<n>`, a prompt change through `ab-test`;
- every test one set has and another lacks is written `<set-id> has no <test>`, for example `fcna has no illiquid test`
  (q.9 already requires the line);
- the **operator's regions** are never generated and never touched by a recompose: Group D's `BLOCKLIST:` line, q.10's
  certified-instruments table, and the operator's own determinations, numbered `OP-Q<n>`.

A set-edition bump is a PR the operator merges, in an interactive session. Re-composing rewrites only the generated
regions; its test checks the operator's regions are byte-identical. Runs never edit `INPUTS/standard.md` (§C5). It joins
the Lane 2 pattern, in both `lane2-guard.sh` and the pre-push hook (the self-test fails if the two differ), in each
fork only (OQ 11b). The template's pattern lists `INPUTS/standard.md` and takes
effect in each fork; central holds no filled `standard.md`, only `standard.example.md`, so the line changes nothing there
(§8.3 step 3).

**Editions at purchase (NEW).** A purchase is judged by the readings recognised on its date; a caution adopted later
governs from its adoption forward (determination §9). So each buy or add records the set ids and editions in force on
its date: a NEW `Sets at buy` column in `trades.md`, one row per buy or add (a lot), and in the screen-ledger row, which
shows the earliest lot's, with `+<n> lots` where a later lot's differ. Beside it, NEW (OQ 4a), a `Policy at
buy` column records the multi-set policy, the waterfall's ranking and the overlays in force on that date (`single;
overlays: ethics-defence` with one screening set, `none; overlays: ...` with overlays only, `all`, or `waterfall: fcna >
dic-screen`; or a nested policy's whole expression in §3.7's canonical form, such as `waterfall:
all(aaoifi-ss21, fcna) > dic-screen; overlays: ethics-defence`); a buy or add ticket carries both (§1.4). A change of
shape (a group added, split or re-ranked) is a policy adopted later. `criteria/evaluate.py` applies B6's at-purchase limb per lot,
under that lot's `Sets at buy` and `Policy at buy`, and the drift limb under the current sets, editions, policy and
ranking. So a set, edition, policy or ranking adopted later can make a held name no-adds or a drift case, never an
at-purchase case: the rule for sets and editions, applied to the policy and ranking too. An overlay has
no B6: a failing overlay, adopted at buy or later, makes a held name no-adds, and selling for it is the operator's own
Lane 2 decision (§3.7).

**Inheritance (NEW):** `extends: <set-id>@<semver>` and an `overrides` map keyed by block field, each entry with the old
value, the new value, its source and its tier; field-level, pinned to an exact version, cycle-free. A parent's new edition
produces a proposed diff in the fork, never a silent change to verdicts; the package's eval mutant refuses an unsourced
override; a personal preference may override a field with `source: user-authored`, shown as the user's rule, never a
published body's, and never leaving the fork; an ethical set tuned this way is the fork's own edition, `<set-id>+local`
(§3.3a). **Hierarchy, per set, as data:** an ordered list of `{tier, source, rule}`
(T4 is caution, used only where T3 still splits, saying what caution costs), with `verdict_type: "determination; revisable when the body rules; never routed to the user"` and the evidence labels (`VERIFIED`, `FROM REPO`, `CARRIED`, `INFERRED`,
`UNREACHABLE`, `NOT FOUND`, `NOT ADDRESSED`); a secular set declares its own chain (GPFG's: the Ministry of Finance's
guidelines → the Council on Ethics, which identifies companies and recommends revocations → Norges Bank, which does the
ownership work, revokes and keeps the list; under the interim guidelines no new exclusion or observation is decided
([GPFG guidelines][gpfg-int] F, [NBIM][nbim]), hence `publisher_state: revocations-only`, §2.2). **Topic rulings attach to blocks:** the determinations' Summary record
(term, determination, decided at (tier), revisable if) plus `attaches_to`; a ruling may add or remove numerator lines,
reclassify revenue or set a sub-threshold the set's text leaves open, and **never changes a threshold the set's text
states**. **Who a value belongs to (NEW, OQ 5b):** a publisher-named set (`authority: publisher`) holds only values its
publisher's texts support, read through the already-public determinations with their tiers; the 15 world-only rulings
(P3, P4) ship as `topic-rulings` (`authority: template`), which `extends: dic-screen@0.1.0`, decides only what
DIC's texts leave open, and shows in one `dic-screen + topic-rulings` column whose layered values read "topic-rulings (the
template's ruling)", never DIC's or the operator's; an `authority: user` set is a fork's own and, like a `source: user-authored` field, never leaves the fork or is relabelled; a contribution to a central non-publisher set is an edit to
that `authority: template` package in the clean clone (§4.2). Gate 8 checks the split (§4.3). **Where a set's own text states a ruling (OQ
5b):** a world-only ruling whose content a set's own text states is carried in that set's
package, cited to that text, and not in `topic-rulings`: `dfm-shares` carries its own lessor deferred-rent and
deferred-sale-price rules (Standard No. 1, 9.6.3.4 and 9.6.3.1, [DFM Standard 1][dfm-std] F), the same consequence as the lessor ruling
below. A ruling no set's text states stays in `topic-rulings` (`authority: template`), which decides only what DIC's
texts leave open; a set never takes a ruling from `topic-rulings` that its own text does not state.

| Rulings | `attaches_to` | Ships in |
|---|---|---|
| DIC's ten already-public determinations: leases (lessee), IFRS 16 lessees, averaging, hybrids, deposits, defence, fractional shares, illiquid assets, gains after a failed ratio, a later caution | B1, B2, B3, B4, B6, B7, B9 | `dic-screen`: already public (`daruliftaa_determinations_2026-10-11.md`, §1, §1A, §2-§9), as in §3.2 |
| revenue classification: which product, ingredient and customer lines count under the 5% test | B3 | `topic-rulings`, world-only (P3) |
| balance-sheet numerator lines: which liabilities and assets count, and how offsetting and holdings in other entities are read | B1, B2 | `topic-rulings` (P3) |
| defence and counterparty, including the open B8 sub-threshold | B3, B7, B8 | `topic-rulings` (P3) |
| the screening period | B6 | `topic-rulings` (P3) |
| lessor lease receivables | B2, B3, B4 | `topic-rulings`, its reasoning as stated below (P4); §3.5 (3) |
| contract assets | B4, B4b | `topic-rulings`, its reasoning as stated here (P4). The debt, not its label, decides: liquid when only time or invoicing stands between it and payment; non-liquid when payment waits on performance, a milestone or acceptance; an undisclosed or mixed line is liquid by caution |

**The lessor ruling, exactly** (P4, in `topic-rulings`; why: [design/criteria-detail.md §5](design/criteria-detail.md#5-worked-examples-1-3-core-35) (3)). DIC's text decides
by the contract behind the increment, not its accounting label: lease rent is not ribā, even when priced as a rate; a
deferred sale price fixed at the contract is not ribā, while a price that moves with time is; a loan repaid with an
increase is ribā, whatever it is called. ([1232][d1232], [1643][d1643]; [715][d715], [1502][d1502]; [1270][d1270], [413][d413], [1043][d1043]) So a lessor's net investment in sales-type or direct-financing leases, or a
seller's fixed-price instalment receivable, is **not** counted in B2 when (a) the company owns the asset it leases or
sells, (b) the rent or price is fixed and does not grow with time outstanding, and (c) it is not a loan in lease form. Its
booked "interest income" is rent or price, not impermissible income (B3); it stays **liquid** in B4; customer loans and
notes **are** counted; a line whose contract the filing does not show is counted by caution (T4).

**Scaffolds are the user-authored path, made safe (NEW, row 14d).** A scaffold ships `authority: template` with
`values: scaffold`, its thresholds `status: open` and `interim: none`. `/onboard` Group C (§6.1) shows the menu and writes
the operator's choice into the fork's copy, which becomes `authority: user` with `source: user-authored` on each chosen
field, or `source: <publisher> (adopted by operator)` when a menu value is picked. Either way the verdict line names the
operator as the one who chose: "`FAIL — ethics-defence (your rule: ≤ 5% of revenue, chosen <date>)`". Central never
receives the filled copy (§4.1). A B11 list set's manifest adds `http_fetch` and the list's host as `egress`, because the
fork fetches the list at screening time. Each ethical package's eval carries NEW mutants: `silent-threshold` (caught by
`ethics_threshold_authored`), `named-company` (caught by `module_check.py`'s NEW `no_named_entity` check, which refuses any
B7 or B11 value naming an issuer), `upgraded-test` (a `primary_purpose` text stored as a revenue share, or an engagement
footnote stored as an exclusion; caught by `citations.json`) and, B11 only, `copied-list` (caught by `list_by_reference`).
The `ethics-sfr` scaffold's manifest and its B7 value object with the menu, as central ships them: [design/ethics-sets.md §5](design/ethics-sets.md#5-the-ethics-sfr-scaffold-as-central-ships-it-and-each-packages-eval-core-36).

### 3.7 Two or more opted-in sets: what the tool does and what the user sees

**Two policies in one grammar (NEW; OQ 4a).** Row 4a
chose the two policies, the default and nesting; the exact rules below carry them out, with
OQ 4d's points as chosen, two of them, (vi) and (ii), the operator's answer at setup. Under every policy: each opted-in set is evaluated on **its own** numerator, denominator and window
and printed alone in its own column; a lead (below) may take a field it leaves open, or a test it lacks, from a lower
rank, labelled with the set that supplied it; thresholds are never averaged, and the lenient set is never picked
silently; every verdict says which set produced it.

**Screening sets and overlays.** An **overlay** is an opted-in set whose manifest says `binding: overlay` (§2.2): every
`framework: ethical` set of §3.3a, `usccb-sri` (religious, but it only excludes activities) and `gpfg-ethics`. It is opted
in on its own line, `OVERLAYS: <set-ids>`, and applies after the screening status (below), unless the operator ranks it
in the policy at setup (4d (ii) (c), with (a) shown first): a **ranked** ethical set is a leaf of the policy like any
screening set, counted with them wherever the rules below count screening sets, and is not on `OVERLAYS:`. A
**screening set** is any other opted-in set; only screening sets, and the ethical sets the operator ranks, appear in a
policy.

**`MULTI-SET POLICY: all`** (the default whenever two or more screening sets are on). A company passes only if it passes
every opted-in screening set, each on its own measures. It is row 4a's `intersection` option, and the default
because it is the cautious one: it is the
caution rule (T4) the DIC hierarchy already uses, and it matches `_CORE.md` §C2.5: *"The action on an unresolved conflict
is hold, never add."*

**`MULTI-SET POLICY: waterfall: <set-a> > <set-b> [> ...]`** (the operator ranks the screening sets,
highest first). Per field, the highest-ranked set with a value decides it, and an open term of that set falls
through to the next set (row 4a).

**Nesting (NEW).** A rank of a waterfall can be an intersection group, and a group can hold a waterfall, to any
depth. Row 4a's example, the group "DIC and AAOIFI" ranked first and FCNA second, is `waterfall: all(dic-screen, aaoifi-ss21) >
fcna`. The flat lines above are the two simplest cases of one grammar, and the rules below give them the flat rules' results.

*The line* stays one line in `INPUTS/standard.md`, where `MULTI-SET POLICY:` sits (§3.6), written only with two or more
screening sets:

```
policy  = "all"                                   ; every screening set on SETS:, intersected
        | "waterfall:" ranks                      ; a top-level waterfall; a rank may be a group
        | group                                   ; any group, written out
group   = "all(" node "," node { "," node } ")"   ; an intersection of two or more members
        | "waterfall(" ranks ")"                  ; a waterfall of two or more ranks
ranks   = node ">" node { ">" node }              ; highest first
node    = set-id | group                          ; a screening set on SETS: (or a ranked one), without its @version
```

A `set-id` is the set's kebab-case id, which may end in `+local`, a fork's tuned edition (§3.3a, §2.2). The line may end
with `; thresholds: unit | separate | both`, the operator's answer to 4d (vi) (below, §6.2), written
only when setup asked the question; a line without it reads as `unit`, and `setup_check.py` refuses a fork whose line
ranks a set with entry and stay thresholds below another and carries no answer (a hand-edited line, say), naming the
question to ask, so that reading is never silent.

Spaces between tokens are ignored. Examples: `all`; `waterfall: dic-screen > fcna`; `waterfall: all(dic-screen,
aaoifi-ss21) > fcna`; `all(waterfall(fcna > dic-screen), aaoifi-ss21)`. Nesting needs three or more screening sets, and
since each set appears once and a group needs two children, its depth is bounded by their number.

*Validation.* `evaluate.py --check-policy` exits 2, and onboarding never writes the line, when: (1) it does not parse (an
unknown word, unbalanced parentheses, `>` inside `all(...)`, `,` inside `waterfall(...)`); (2) a leaf is not a screening
set on `SETS:` or an ethical set the operator ranked (a set on `OVERLAYS:`, a set not opted in, an unknown id); (3) a screening set on `SETS:` is missing or appears twice
(bare `all` always satisfies this); (4) a group, or the top-level `waterfall:`, has fewer than two children (the grammar
itself refuses this, so it is checked while parsing, under (1), with its own message); (5) a group
sits directly inside a group of its own kind (`all(a, all(b, c))`, `waterfall: waterfall(a > b) > c`): it means exactly
the flat form, so it is refused with the flat form in the message, one meaning and one spelling; (6) `waterfall` with
fewer than two screening sets. Bare `all` with one screening set means that set alone; onboarding never writes it.

*Canonical form* (printed in the report, written to `Policy at buy`, compared between dates): a top-level waterfall as
`waterfall: ...`; an intersection of leaves only, at the top, as `all`; everything else as written, an intersection's
members in the order the operator wrote them, which orders the summary line and the `SPLIT` ids. So one tree can have
two spellings, and the comparison never reads a spelling: two policies are the same when their trees are, an
intersection's members compared as a set (order is not meaning), a waterfall's ranks in order.

**How any policy is evaluated (the rule, stated once).**
- *Terms.* A **node** is a set (a **leaf**) or a group. A **field** is the unit that falls through (4d (iii)(a)): each
  field of a block as §3.1 lists it, with B4b's comparator and its formula for net liquid assets as two fields, each B6
  field, each B7 activity entry and each B9 conduct rule each a field on its own. B5 is not a field: each set's amount is
  its own and is never filled from another set (below). How a lower-ranked set's entry threshold and exit
  threshold combine with a lead's is the operator's answer at setup (4d (vi), §6.2), for a lead with a threshold of
  its own and for a lead without one, and is written on the policy line: **`unit`** ((a), shown first), a ratio test's
  threshold, entry threshold and exit threshold resolve as one unit, so a lead with a threshold of its own takes no
  entry or exit threshold from below, and a lead with none takes all three from the node that supplies its threshold;
  **`separate`** ((b)), they fall through as fields of their own, the stricter of the lead's threshold and the lower
  set's entry threshold binding at entry, the lead's own threshold for a held name (a lower set's exit threshold never
  binds); for a lead with none, its threshold and its entry threshold each come from the nearest node below with a value
  for it, so they can come from different sets, and a held name is judged on the threshold that fell through; **`both`** ((c)), both apply, a name passing
  only if it passes each. A
  **test** is the fields computed together into one verdict: one ratio test (numerator, denominator, window(s) and window
  rule, comparator, threshold, entry and exit thresholds), the B4 floor, B4b, one B7 entry, one B8 item, one B11 list; a
  test whose comparator or threshold resolves to none for a lead is no test for that lead. A
  **lead** is a set reached from the top of the policy by entering every member of an intersection and only the first
  rank of a waterfall; each lead is evaluated as a whole set. In a flat `all` every set is a lead; in a flat waterfall
  only the top set is. A node's **below** is the ranks under it in every waterfall that encloses it, nearest first: where
  a lead's missing fields come from.
- *Field states*, read from packages only, never from a run (§3.6's `status`): **V**, a value (`defined`, a stated
  permission included, such as DIC's "defence revenue alone never fails"); **O**, a term with no value (`open` or
  `not_sourced`); **A**, absent (`—`; a B7 activity a set does not name is A for that entry). A node **has a value** for a
  field when any set in it, at any depth, is V, and **states** it when any is V or O. A gap a run meets (`N/A·NOTOOL`,
  `N/A·NOTFOUND`) never moves a field: it stays the deciding set's gap (4d (i)(a)), so the resolution is fixed by the
  policy and the packages, and the set that decides cannot change from week to week with nothing about the company changed.
- *Resolution.* For each field, every lead gets one source: its own value, its own interim (§C5), a fill from a node
  below, or none (no test).
  - A leaf that is V uses its own value. One that is O takes a fill from the first node below that has a value (that
    node resolved with the nodes after it as its own below), and with none its own interim. One that is A takes a fill
    from the first node below that has a value, else from the first that states it (with that node's interims), else
    none.
  - In `all(...)`, the members never fill each other. A member that does not state the field gets no test when the group
    has a value, because the group has spoken; otherwise each member resolves against the group's below (4d (v)(a)).
  - In `waterfall(R1 > ... > Rn)`, R1 resolves with R2 to Rn placed ahead of the waterfall's own below; R2 to Rn are never
    leads, and fill R1 only.
  The top resolves with an empty below. `evaluate.py --plan` prints the result (every lead, every field, its source),
  computed once per policy and package set and tested on a fixed resolution table.
- *A lead's tests.* A test with no field filled from a group is computed once, as today. A test with fields filled from a
  group is computed once per member that supplies them, with that member's readings for all of them (two groups filling
  one test multiply), and its result is the first label, by the precedence below, among those computations, each labelled
  with its member (a member's computation that lacks a comparator or a threshold is not one of them). So a group placed as
  a lower rank fills as an intersection on that test, and gives no status of its own.
  A lead's status is the first label by precedence among its tests' results; a run gap in a filled test is the supplying
  set's gap.
- *The policy's status* is `all` over its leads, at any depth: a waterfall's result is its first rank's, and an
  intersection's is `all` over its members. A flat waterfall has one lead, so it never splits; an intersection whose
  members are leads can, at any depth (a group placed as a lower rank only fills, so it never splits).
- *The flat cases keep the flat rules' results.* Under `all` every set is a lead with an empty below, so each is
  judged alone. Under `waterfall: s1 > ... > sn`, `s1` is the one lead: a field it has is its own; a term it leaves open
  falls through to the first lower set with a value, and where no lower set has a value the higher set's open term is
  decided by its own interim, as with one set; every test only a lower set has still binds (DIC's B10 is `—`, so under
  `dic-screen > msci-islamic-m` MSCI's receivables test applies). Under `fcna > dic-screen`, FCNA's threshold and
  numerator decide B1, and its undefined window (`FCNA-Q1`) is DIC's: spot and 36-month average, both must pass. The
  regression set keeps its expected outputs byte for byte (`EX-CO4`, `EX-CO6`-`EX-CO6e`, `EX-CO7`, `EX-ETH1`, and
  `ranking-unchecked`'s three exits).

**`primary:` is not offered.** `primary: <set-id>` (one set binds, the others are advisory) is replaced by
`waterfall`: a waterfall whose lower sets never bind is not offered either.

**Status classes and labels (NEW; a rule of `evaluate.py`, since `_CORE.md` §C2 has no rule for combining blocks).**
Each §C1 status falls in one class: **pass** (`PASS`, `PASS-ADJUST`; `PASS-CERTIFIED` too, never re-derived, §C2.2),
**hold** (`BORDERLINE`, `ACTIVITY-UNRESOLVED`, `UNRATED`, `N/A·<reason>`) or **fail** (`FAIL`). One set's blocks, or a
lead's tests, combine to the first label in `FAIL` > `N/A·<reason>` > `ACTIVITY-UNRESOLVED` > `BORDERLINE` > `UNRATED` >
pass that any of them carries (an `N/A` is never a pass, §C2.1). Within the pass class, `PASS-ADJUST` against `PASS` is
decided by q.12's `STANDARD RULE` (4b) alone, for one set, a lead and the combined status alike, never by precedence:
`PASS-ADJUST` when a set whose `PURIFICATION` amount that rule draws on owes one, or, with no rule chosen, when any
screening set's does (a `DISPOSAL` amount never makes a name `PASS-ADJUST`, below); each set's column still prints its own
amount.
- **The combined status:** when every lead's status falls in one class, it is the first of their labels by that
  precedence (a pass labelled by the `STANDARD RULE`, as above); when the classes differ, it is `SPLIT·<ids>`. The ids
  name, for each lead not in the pass class, **the set whose test carries that lead's label**: the lead itself for a test
  it states (a term filled from below included), the supplying set for a test it took whole from below, and for a group
  fill the member whose computation carries the label. Each id is listed once, in the order the ids appear in the policy
  line (under bare `all`, which names none, in `SETS:` order); with overlays, screening ids first, then overlay ids in
  `OVERLAYS:` order. Under flat `all` these are exactly the sets not in the pass class.
- **`DIFFERS·<set-id>:<block>`:** for each lead and each block, every set below that lead (in any waterfall on its path)
  has its own result on the block computed wholly on its own measures (its own values and interims, no fills). It is
  printed when the set has a test in that block, the lead has a result on it, the set's own computation is not one of the
  lead's computations of the block, and its class differs from the lead's result: with its value, rule and verdict, in the
  run report and the ledger row, never hidden, and, when the policy has two or more leads, the leads it differs
  `against`. A lower set in the same class with other values prints nothing. A `DIFFERS` line never changes a status,
  since the ranking is the operator's own answer to the conflict.

**Acting on a combined status** (one set, `all`, `waterfall`, a nested policy and overlays alike; stated once, here):
1. **`FAIL`, or a `SPLIT` with a fail in it:** no buy or add. A held name follows B6: each lead in the fail class applies
   its own B6, completed field by field by the resolution above (under a flat waterfall, B6 as the ranking decides it),
   printed with the sets that supplied each field; where two or more leads fail, the ticket follows the one that requires
   the earlier sale (OQ 4d (iv)). A failing set not in a lot's `Sets at buy` (adopted later) can make a drift case only,
   never an at-purchase case (§3.6). A failing overlay has no B6: the name is no-adds, and selling it is the operator's
   own Lane 2 decision.
2. **A hold, or a `SPLIT` whose strongest part is a hold:** §C2.5, hold, never add.
3. **A pass:** buyable; a buy or add ticket still carries its investment case, or says the operator turned it off (OQ
   6b), and records `Policy at buy`.

**Overlays, after any screening status (OQ 4d (ii): where an ethical set goes unless the operator ranks it).** An overlay's exclusions apply whatever the screening
sets decide, because a ranked religious set would otherwise out-rank an exclusion the operator chose: an operator who said
"no weapons" did not mean "no weapons unless my religious set allows them". `binding: overlay` is 14c's option (a),
`binding: exclusion`: a union of exclusions, binding under every policy. The screening status comes
first (one set's, or the whole policy's, nested or not); then:
- every overlay passes: the status stands (an overlay only excludes, so it never relabels a status);
- the screening status is `FAIL`: it stays `FAIL`, each overlay's result printed beside it;
- otherwise an overlay that does not pass (a `FAIL`; an `ACTIVITY-UNRESOLVED` where a share cannot be sourced or a list is
  unreadable at a current edition) gives `SPLIT·<the screening ids by the rule above, then the overlays not in the pass
  class>`, acted on by rule 1 or 2: an overlay fail means no buy or add, an overlay hold means hold, never add;
- with no screening set (an operator who chose only ethical sets, which 3a counts as a choice, so DIC does not
  apply; `criteria_no_silent_default`, OQ 3), the overlays combine with each other as sets do under `all`, and no policy
  is asked: a name every overlay passes reads `PASS`, with no financial screen behind it, and setup's summary and every
  report header print `no screening set chosen: overlays only (no financial screen)` (§1.3);
- an overlay has no ratio or conduct block, so 4c never arises for it, and it adds no purification amount; it
  may add a **disposal** amount (below), printed as its own line; its own B6, where it has one (`gpfg-ethics`'s
  observation or exclusion), is printed, never applied.

**Ranking an ethical set instead (4d (ii)(c)).** At setup the operator may rank an ethical set in the policy like any
set (§6.2), a question asked before the policy question, which then ranks it as a leaf (setup's order, below); setup
first shows what ranking does: a higher set's B7 then decides, and the ethical set only prints a
`DIFFERS` line, so "no defence" ranked below DIC becomes a note. *Example:* `EX-ETH1` under `dic-screen` with
`OVERLAYS: ethics-defence`: the report prints "`B7: defence 12.0% of revenue > 5% → FAIL (ethics-defence, your rule)`"
beside `B7: defence alone never fails (dic-screen, determination §5)`; combined "`SPLIT·ethics-defence — not buyable under your settings`"; the digest: "EX-ETH1 passes DIC but fails your no-defence rule (12% of revenue against 5%)". Overlays get
their own column in `screen_ledger.md`, like any set.

**Purification and disposal (B5) (OQ 4b).** Every set's amount, leads, fillers and overlays alike, is computed per position and printed,
labelled with its set, whatever the policy: B5 is never filled from another set, so nesting changes no amount. Which
`PURIFICATION` amount is owed is a religious judgment the tool does not make, so q.12 asks the operator to pick among the
screening sets' `PURIFICATION` amounts only: (i) the larger amount per position, over every screening set with a
purification rule; (ii) each set's amount owed separately; or (iii) **ranked**, offered only when the policy has a
waterfall: a leaf with a B5 rule
gives its amount, a waterfall the amount of its first rank that gives one, an intersection the amounts of all its members
that give one, and q.12 then asks a second question for groups, larger or each (`STANDARD RULE: ranked; groups: larger`,
or `groups: each`). With a flat waterfall (iii) is the amount of the highest-ranked set with a B5 rule, and the second
question is not asked. The answer is written to `LEDGER/adjustment.md` as `STANDARD RULE:`; with no rule chosen the line
reads `STATUS: NOT YET COMPUTABLE — adjustment set not chosen (q.12)`, as §C4 already does.
- **Disposal (NEW).** A secular or ethical set, an overlay included, may carry B5 with `label: disposal` (§3.1,
  §3.3a): the share of a holding's profit that comes from the companies its rule names (those the set excludes, those the
  operator names, or both: 4e (iii)) is given away. The operator's own company list is a fork file, a user-authored set
  (`authority: user`), and like every user-authored value it never leaves the fork (§4.1), since a list of names an
  operator avoids can identify them. Each amount is its own line in `LEDGER/adjustment.md` (Lane 2), never one total across
  the two kinds, and never compared across them: a `PURIFICATION (<set-id>)` line keeps its own wording, and a
  disposal line is an estimate, as far as the tool can compute (4e): it prints as `DISPOSAL (<set-id>), estimate`, with
  what the tool could not compute beside it (unscreened weight, a holdings file too old or missing, an unmatched
  constituent), and is booked as an **estimate line**: it is counted in no total, and no ticket or report treats it as owed, whatever the ledger file's
  own heading says. A
  `DISPOSAL` amount is outside q.12's three options: one disposal rule's amount is booked as it stands, since the operator
  wrote the rule; with two or more disposal rules on, q.12 asks a second question among the `DISPOSAL` amounts only (the
  larger per position, or each), since a `DISPOSAL` amount is never ranked, even when its set is (4d (ii)). A `DISPOSAL` amount never makes a name `PASS-ADJUST`.
  In a fork with overlays only, q.12 asks no purification question and `LEDGER/adjustment.md` reads
  `STANDARD RULE: none — no screening set (overlays only)` above its `DISPOSAL` lines. `b5_label_matches_framework` refuses `purification` on a
  non-religious set, with a mutant that labels a secular set's amount "purification". No published secular disposal
  standard was found (`N/A·NOT SOURCED`), so central ships the mechanism and an example, never a value.
- **A fund holding, through its published holdings (look-through, NEW).** For a fund `F` and its holdings file
  dated `d` (`input.fund-holdings-file`, §1.1), chosen by 4e (ii)'s rule for every set, religious ones included (4e (ii)(a): the
  latest file the fork holds on or before the event, at most 31 days old), the
  attributable share under `attribution: whole_company` is `s(F, d) = Σ w_c(d)` over the constituents `c` the rule's
  company list excludes, `w_c(d)` the file's percentage weight; under `activity_share`, `s = Σ w_c × a_c`, with `a_c` the
  excluded activity's sourced revenue share (a constituent with none falls to whole-company, printed as such).
  Constituents are matched on the file's CUSIP or other identifier first, then its ticker; a name-only match is
  `UNMATCHED`, never assumed. Weight is a proxy for where the profit came from, so every line says *"share by portfolio
  weight at `d`"*. Constituents the rule has not decided are summed as `u(F, d)` and printed, the amount then a floor
  (*"at least $X; u% of the fund's weight not screened"*): every `UNMATCHED` constituent, and every one the screen ledger
  holds in the hold class (`ACTIVITY-UNRESOLVED` among them), counts in `u`, never in `s`; under 4e (iii)(a) so does every
  constituent not yet screened; under (iii)(b) the rule names only the operator's companies, so `u` is zero and the line
  says *"only the companies you named"*. A distribution gives `distribution × s(F, d)`; a realised gain
  `max(0, gain) × s(F, d)`; an unrealised gain never (4e (i)). A company held directly under a disposal rule has the share
  1 (`whole_company`) or its `a_c` (`activity_share`), over the period 4e (vii) sets. The SEC's ETF rule requires a fund
  within it to post each business day, for each holding, its ticker, identifier, description, quantity and percentage
  weight ([SEC Rule 6c-11][6c11] F, rule 6c-11 (c)(1)(i)); a fund outside the rule may not, and is
  `N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)`, never an estimate, while a file that is found but does not
  sum to 100.00% on its own date is `N/A·NOTFOUND (no reconciling file at d: its rows sum to <x>%)`, with the fetch's
  E-id; nothing requires past files to stay posted, so the fork keeps its own dated snapshots. **Each religious set's fund
  rule** (`attribution: revenue_share`, labelled `PURIFICATION`), stated here once (values: [design/criteria-detail.md §2](design/criteria-detail.md#2-values-four-religious-sets-on-the-same-blocks-core-32)
  and §3): `dic-screen`, the distribution × the fund's impermissible share, `s(F, d) = Σ w_c(d) × r_c` with `r_c` the
  constituent's impermissible share of income under DIC's B3 (the proposed look-through form of that share), a
  reasonable estimate accepted ([DIC 68][d68],
  [DIC 29][d29] F), capital gains exempt as in DIC's own B5; `aaoifi-ss21`, per constituent at the end of its financial
  period while the fund is held (the file at that date), the holder's look-through shares `h × NAV_ps × w_c / P_c` (fund
  shares held, the fund's net asset value per share from the same rule, the weight, the constituent's price that day)
  times its prohibited income per share (3/4/6/4 and 3/4/7, [SS-21][ss21] F); `msci-islamic-m`, its dividend adjustment
  factor per constituent (its §2.3); `fcna`, `psx-meezan` and every set whose text states no fund rule,
  `N/A·NOT SOURCED`, never another set's rule (a publisher set holds only what its texts support, §3.6). A certified
  fund's own published figure stays q.12 (a)'s path, preferred where it exists. A
  reasoning-free calculator in the criteria layer (NEW) reads the snapshot, the screen ledger and the set's B5, and prints
  each line as a `⟨CALC⟩` with its operands' E-ids (the worked example and each set's fund line: [design/ethics-sets.md §3, "Disposal (B5)"](design/ethics-sets.md#disposal-b5-on-ethical-and-secular-sets-and-a-fund-held-new-oq-4b-4e)). 4e's chosen values apply, each named
  on the line.
- **The tool computes and prints an amount, and pays nothing:** no module of any kind initiates a payment, names a
  recipient or holds money.

**Conduct (B9) (OQ 4c).** Each conduct rule (margin, short
selling, share lending, interest-bearing cash, interest received, share class, derivatives, fractional shares) is a field,
resolved for each lead by the rule above, so the policy applies at each level of a nested one. In a waterfall the first
rank that states a rule decides it: a group rank that has a value applies every member's rule that has one; a member's
open rule falls through below, else its cautious interim applies; a silent member gets none. Across the leads, and so in
every intersection, the union of prohibitions applies: a rule any lead resolves binds, and a permission one lead states
never lifts another lead's prohibition. Under flat `all` that is every set's rule (if one set forbids share lending and
the other is silent, the operator does not lend); under a flat waterfall each rule comes from the highest-ranked set that
states it, so with DIC's lender-side share lending open, under `dic-screen > fcna` FCNA's "no lending" decides, and with
DIC alone its interim, not lent.

**Drift (B6) and the at-buy record.** B6's fields resolve for each lead like any block, and a held name failing now
applies rule 1 for each failing lead, with two rules of B6's own (under 4d (iv)(a)). A
B6 field a lead takes from a group whose members give two readings takes the one that requires the earlier sale and the
larger amount owed, rule 1's caution. And the group-has-spoken clause never applies to a B6 field, since a consequence is
not a test: a failing lead silent on one resolves it against the group's below, its siblings never filling it, and a B6
field that still resolves to none means the lead's text sets no such consequence, so nothing is owed under it, printed
`<set-id> states no <field>`. `Policy at buy` records the whole expression in canonical form, with the overlays
(§3.6); `evaluate.py` parses it against the lot's `Sets at buy` by the production
`policy-at-buy = ( "single" | "none" | policy ) [ "; thresholds: " ( "unit" | "separate" | "both" ) ] [ "; overlays: "
set-id { ", " set-id } ]`, `policy` being the grammar above, and a value that does not parse exits 2 (the ledger is the record and is never guessed). B6's at-purchase limb is judged per lot under that lot's `Sets at buy` and `Policy at
buy`; the drift limb under the current sets, editions and policy.

**Setup (§6.1, §6.2), in this order, each asked only when it applies.** (1) Where each chosen ethical set goes (4d (ii)),
asked when an ethical set is chosen beside a screening set: an overlay, shown first, or ranked; this answer only places
the set, a ranked one leaving `OVERLAYS:` to become a leaf. (2) The policy, asked when two or more screening sets are
on, a ranked ethical set counted with them; the default is `all`, and nesting is offered only with three or more; this
question writes the `MULTI-SET POLICY:` line, ranking every leaf, the ethical sets ranked at (1) included. (3) How a
lower-ranked set's entry and stay thresholds combine with a lead's (4d (vi)), asked when the line written at (2) ranks a
set with entry and stay thresholds below another; its answer is added to that line as `; thresholds:`. The policy
question, in plain words:

> "You chose three screens: DIC, FCNA and AAOIFI SS-21. They sometimes disagree about a company. What should the tool do?"
> 1. A company must pass every one of them, each by its own rules. This is the cautious choice, and the default.
> 2. Put them in order. The first decides every test it has a rule for; the next fills in only where the
>    one above has no rule, or leaves a word in its rule undefined.
> 3. Show every option.

Option 1 writes `all`. Option 2 asks the order and writes `waterfall: a > b > c`. Option 3 asks the order one rank per
line, screens that matter equally on the same line (a company must then pass each of them at that rank), and, for each
line of two or more, whether one of them only fills in for another; lines become ranks, a line of two or more becomes
`all(...)`, an ordered pair inside it `waterfall(...)`; with one line only, its group alone is the policy, a line of
leaves only being written `all`. The operator may instead type the line in the grammar above. Every
answer is checked with `evaluate.py --check-policy` before it is written; a refusal is explained in plain words and asked
again, so an invalid line is never written. Before the yes, setup prints the canonical line, the tree, the one-line
summary, and the display below for an invented name under the chosen policy and under its two **flat forms** (`all`, and
the flat waterfall of the same sets in the order the line names them): `EX-CO8` when the sets are DIC, FCNA and AAOIFI
SS-21 ([design/criteria-detail.md §7, Example A](design/criteria-detail.md#example-a-nesting-changes-the-result-ex-co8)); for other sets, the first fixture of their packages whose
results differ between the three, or, if none differs, a line saying so. Then q.12, with (iii)'s second question when
the policy has a group.

*The one-line summary* is "A company must pass " + the top node's phrase + ".", the phrase built from the tree (the
`summary_line` fixtures in [design/criteria-detail.md §7](design/criteria-detail.md#nested-policies-fixtures-worked-examples-and-mutants-new-oq-4a-4d-v) are exact):
- a leaf reads as its package's display name;
- an intersection of leaves only reads as their names in the line's order, joined by ", " and a last " and ", then
  ", each on its own" ("DIC, FCNA and AAOIFI SS-21, each on its own");
- an intersection with a group among its members reads each member's phrase, a leaf's followed by " on its own", joined
  by ", " and a last ", and ";
- a waterfall inside an intersection reads "x, with y filling in only where x has no rule or leaves a term undefined",
  `x` and `y` its two ranks' phrases;
- a top-level waterfall reads its first rank's phrase; then, for the second rank, "; y fills in only where x has no rule,
  or leaves a term undefined", or, when the first rank is a group, "; y fills in only where neither has a rule, or where
  one leaves a term undefined" ("none" for three or more members); then, for each later rank, "; z fills in only where
  neither of those above has a value (no rule, or a term left undefined)" ("none" with three or more above). A group
  placed as a lower rank reads by its own phrase, its verb "fill" in place of "fills". Overlays are asked separately, and
ranked only where the operator chooses (4d (ii)). With one screening set no `MULTI-SET POLICY:` line is written and `Policy at buy` reads `single`, with its
overlays; with overlays only, `none` (§3.6); with no set chosen, DIC alone, printed (OQ 3).

**What the user sees** (output by output for one name under `all`, invented `EX-CO4`, the worked example `EX-CO6`,
`SPLIT·dic-screen` under `all` and `PASS` with `DIFFERS·dic-screen:B2` under `waterfall: fcna > dic-screen`, and the
nested cases: [design/criteria-detail.md §7](design/criteria-detail.md#7-one-company-under-both-policies-the-multi-set-mutants-and-what-the-user-sees-core-37)). The **run report** has a per-set verdict table, one column per set, each set
**alone**, each cell with the measured value and its `⟨CALC:E4/E5⟩` tag, the set's rule and its authority line; NEW,
only when the policy nests, a **policy tree** under it (one row per node: rank and group lines, each lead with
its status, each filler with the fields it filled for which lead); then `COMBINED: <status> — <buyable / not buyable>
under MULTI-SET POLICY: <canonical form>` and each `DIFFERS` line; the one-line summary, with the `thresholds:` answer where setup asked it, sits in the report header. The
**ledger**'s `screen_ledger.md` row has one column per opted-in set, overlays included (the NEW header: [design/criteria-detail.md §7](design/criteria-detail.md#7-one-company-under-both-policies-the-multi-set-mutants-and-what-the-user-sees-core-37)), `Combined` holding the status token, `Basis` each non-pass lead's
deciding test and then each `DIFFERS` line, and `Policy at buy` the canonical form; a pass under one set never washes into
the other. **No buy or add ticket** is generated on a non-pass; if the name is held, rule 1 applies, labelled with the set
whose B6 it is, and a sell ticket follows only that rule, through Lane 2. The **digest** says it in one sentence, naming
the set whose test decided it; the **notification**'s default `summary` gives only a count, with no name or amount.
**Tests:** NEW mutants in `evaluate.py`'s self-test, each caught (§8.3 steps 4 and 4b): `waterfall-hides-differs`,
`waterfall-no-fallthrough`, `waterfall-open-term-kept`, `waterfall-not-sourced-kept`, `waterfall-block-unit`,
`differs-on-value`, `ranking-unchecked` and `overlay-dropped`, on invented `EX-CO4`, `EX-CO6`-`EX-CO6e`, `EX-CO7` and
`EX-ETH1`; and NEW, for nesting, `nested-group-flattened`, `nested-differs-dropped`, `split-at-depth-dropped`,
`group-absent-filled`, `group-needs-all`, `group-open-kept`, `split-names-lead`, `nested-ranking-unchecked` and
`at-buy-nesting-dropped`, on invented `EX-CO4b`, `EX-CO6f`, `EX-CO8`, `EX-CO9` and `EX-CO10`, and NEW,
`b4b-one-field`, `lower-group-one-member` and `b6-group-lenient`, on `EX-CO9` with `psx-meezan` below, invented
`EX-CO10b` and `EX-CO11`, with the resolution table's eight rows and the summary-line fixtures (each flat case: [design/criteria-detail.md §7](design/criteria-detail.md#7-one-company-under-both-policies-the-multi-set-mutants-and-what-the-user-sees-core-37); each nested case, worked example and mutant: [design/criteria-detail.md §7, "Nested policies"](design/criteria-detail.md#nested-policies-fixtures-worked-examples-and-mutants-new-oq-4a-4d-v)).

**What the tool never does:** route the disagreement to the user as homework, average the thresholds, or call any policy
a scholarly reconciliation: `all` is caution, and a ranking, at any depth, is the operator's own.

---

## 4. Central/public versus private fork

### 4.1 What lives where

| Central public repo | Never leaves a fork |
|---|---|
| NEW: `modules/`, `schemas/`, `criteria/blocks.json`, the criteria set packages (`topic-rulings` and, under OQ 14, the ethical packages and scaffolds included), `catalog/`; `profiles/` (OQ 13); `GLOSSARY.md` and `modules/NEW-MODULE.md` (OQ 17); `tradebooks/`, the schema's example tradebook only (OQ 6a; its reading list by reference, never a copied text) | positions, accounts, trades, purification and disposal owed (and an operator's own disposal company list, OQ 4b), fund holdings snapshots, theses tied to a person's money, the watchlist; identity (`OPERATOR.md`; central ships `OPERATOR.example.md`) |
| **sourced facts on companies** (OQ 7, under OQ 8 (b)): the per-company content of domain-level maps, whose company lists come from public registrant lists, never from a fork's own records; sourced facts only, each with its URL, quote and `as_of`; never a verdict of central's own, a criteria status, a ranking, or anything tied to a holding; each fork computes its own verdicts with its opted-in sets (§3.7). A domain-level map leaves a fork only through the NEW export schema (§4.2 step 4). **Kept apart from those facts (NEW): set-scoped findings,** `findings/<set-id>@<version>/<company-key>/<as_of>.json` (one file per finding, named by the latest filing it rests on, so a newer finding is a new file and the one it supersedes stays), each one company's reading under one named set: that set's tests with sourced values, its verdict under that set, and narrow, sourced reasoning with a short case for and against buying, dated by its filings (the content row 7 states; its fields, the code that recomputes its verdict, and its privacy floor are row 8c's). A finding is scoped to its set, so findings under different sets coexist and never conflict, and none is a verdict of central's own; a fork reads a finding and never adopts it (§1.6). DIC's track ships (§8.3 step 11); others grow as contributors add findings through a `new-info` PR (§5). | a fork's research cadence and run history (which companies it looks into across its runs, and when); its own verdicts and views relative to its book; **every per-company record a fork builds** (OQ 8 (b): per-company records never leave a fork). **What a set-scoped finding reveals,** one company at a time (it is not a per-company record, by the terms above, and leaves only through `finding_check.py`): it necessarily shows which company and which set its contributor screened, and roughly when (the `as_of` of the filings it rests on), beside the contributor's handle on the PR, under the yes `/contribute` asks first (8c (ii)(a)); the verdict it carries is the set-scoped one, recomputed by code from its own values (§4.2 step 4), never the fork's own |
| the already-public prompts, routines, hooks, agents, skills and evals; `INPUTS/*.example.md`, `LEDGER/*.template.md`, `RUNNERS/routines.example.json`, `.leak-patterns.example`; `LESSONS.md`, `SETUP.md`, `README.md`, `LICENSE` | the files `leak-sweep.sh` treats as private data under `private_fork: true` (its `DATA_RE`): `INPUTS/(portfolio\|standard\|sources).md`, `LEDGER/*.md` (not templates or `CLAUDE.md`), `OPERATOR.md`, run reports (`TESTS/RUN_*.md`), `DIGEST/20*.md`, `REFERENCE/(lookthrough\|standard_research\|discovery)_*.md`, `RUNNERS/routines.json`, `.leak-patterns`; and NEW private paths, added to `DATA_RE` with `harness-selftest.sh` cases: `data/` (module runtime data, the spend ledger included), `modules.lock.json` (what the user chose and has), `RUNNERS/notify.json` |
| the invented example run, invented eval cases, and the template's real-company fixtures (P5; fixtures stay fixtures, apart from the company research above) | NEW refusals for `/contribute`, read from manifests and paths before anything is copied: any `criteria/sets/**` holding a `source: user-authored` value, and any set whose manifest says `authority: user` (a filled scaffold copy included); any `tradebooks/<id>/` absent from upstream; any module whose manifest says `private: true`; `catalog/INDEX.md` (central regenerates it); any `evals/runs/` entry absent from upstream; `schemas/kinds.local.json` (a fork's own kind reaches central only with its first graduating module, OQ 17j) |
| | run dates, run ids and run reports; a person's research cadence; every pattern list (the template keeps a fork's `.leak-patterns` out, by `.gitignore`'s template-only block and `DATA_RE`; NEW, a maintainer's own list is never published either, since it would publish the names it protects); knowledge-map data built in a fork, except a domain-level map that leaves through the export schema (OQ 8 (b), §4.2); browser-queue contents, cookies, anything behind a login |

### 4.2 How a fork stays updatable without leaking

GitHub cannot make a fork of a public repo private (`/onboard` q.1b). So a user's "fork" is a **private copy** made with
*Use this template → Private* (`SETUP.md` §1). Its `.leak-patterns` sets `private_fork: true`, and onboard deletes the
template-only ignore block so the routines can read the data.

- **Pulling.** The user adds central as an `upstream` remote, with `git remote set-url --push upstream no-push` (NEW
  `SETUP.md` step), and merges `upstream/main`. A merge never touches the user's data because central carries none of
  the `DATA_RE` paths: `module_check.py` refuses a central PR that adds one (NEW). Two NEW rules keep merges clean:
  - central never edits the template-only ignore block without a `SETUP.md` note; on a merge conflict there, the private
    fork keeps its version (the block stays deleted). New private paths go into `DATA_RE`, and into that block only with
    such a note;
  - each upstream commit the fork's origin lacks is swept by the fork's pre-push with the fork's own patterns. Central
    names every company it holds research on (OQ 7) and its real-company fixtures (P5), so a user whose own patterns name
    one is blocked on a sync push until an `[exempt] file::pattern` line names that upstream file. Such exemptions name
    only upstream-owned files. With every researched company named, a sync push is blocked this way more often than it
    would be if central named only its fixtures.
- **Pushing back.** Never from the private copy: its history holds positions. NEW `/contribute` skill (a module, a domain-level
  map, a `new-info` change, or, with `--finding <company-key> <set-id>@<version>`, one set-scoped finding, which it
  first drafts from a usable run's E-lines into the fork's private `data/findings-drafts/` and checks there with
  `finding_check.py`; 8c (i)(a)):
  1. clones upstream fresh, into a directory outside the private copy;
  2. sets the clone's `user.name` and `user.email` to the fork's no-reply values (a fresh clone lacks `/onboard` q.1's
     local config), and refuses if any export commit's author or committer email is not `*@users.noreply.github.com`;
  3. reads each named module's manifest, and refuses before anything is copied when the module is `private: true` or a named path matches §4.1's private column (for a finding: refuses unless its pinned set version is in `git ls-tree upstream/main`'s catalogue and its company key in central's maps);
  4. copies in only the module paths named (for a finding, its one draft, to `findings/<set-id>@<version>/<company-key>/<as_of>.json`), and strips or refuses the **operational metadata** fields by schema
     (deterministic): run ids (`RUN_<letter>-<date>`), claim and build stamps, `source_commit` and eval run-dir dates.
     A figure's `as_of` stays: contributed research must date every figure. A domain-level map (OQ 8 (b)) passes the
     NEW **export schema** here, which refuses: any per-company record (both terms as defined before §1: a company's
     facts leave a fork only as rows of a domain-level map); a map whose company list is not a public registrant list,
     cited with its URL and date, so that no company is in it because the fork chose it; and anything carrying a
     verdict, a criteria status, a ranking, a position, a size, a set or a trade date, or any field naming the sending
     fork (the criteria status and ranking are row 7's rule; the set field is there because which set a fork screens by
     says something about its operator).
     **A set-scoped finding** (NEW, §5, 8c) passes NEW `finding_check.py` here instead of the export schema: it refuses
     any field outside 8c's schema (a holding, position or size, the contributor's other criteria, a second set, a word
     from its list of book-relative terms, a run id or run date, anything naming the fork) and recomputes the finding's
     verdict from its own sourced values with `criteria/evaluate.py` at the pinned set version, refusing a mismatch. A
     finding is the one way a set and a verdict leave a fork, and only as that one company's reading under that one set;
  5. copies the user's patterns into the clean clone's root (the template git-ignores `.leak-patterns`, and the sweep
     skips that one file) with `private_fork: false`, and drops every `[exempt]` line except those whose file part
     matches only paths in `git ls-tree upstream/main`, and also (NEW, 8c (ii)(a)) every `[exempt]` line whose file part
     lies under `findings/`, upstream or not, so no exemption ever covers a set-scoped finding (the fork's own sync-push
     exemptions, under Pulling, are not touched: this is the clean clone's copy);
  6. installs `scripts/git-hooks/pre-push` and `scripts/routine_scope_guard.py` from the clone into
     `git -C <clone> rev-parse --git-path hooks`, and refuses if `core.hooksPath` is set or another pre-push hook is
     there;
  7. writes the PR title and body to files, then sweeps them and every exported file in full with the clone's
     `leak-sweep.sh` and the user's patterns, requiring exit 0. It sweeps the exported paths, not the whole clone, since
     the company names central already holds would hit a contributor's `[tickers]`; the two files leave the tree before
     the commit. Step 5 keeps no exemption for a file absent from upstream, so a **new** domain-level map whose
     registrant list names a company the contributor's own patterns name (one they hold or watch) cannot be exported by
     that contributor, and an edit to a map central already holds passes only under an `[exempt]` line for that
     upstream file: this is how the rule that research is never tied to a holding reaches the export. A set-scoped
     finding on such a company is stopped the same way, whether it is new or supersedes one central holds (a superseding
     finding is a new file, §4.1, and step 5 keeps no exemption under `findings/`): 8c (ii)(a);
  8. commits on a branch named `contrib/<module-id>-<version>` (for a finding, `contrib/finding-<set-id>-<version>-<company-key>-<as_of>`), never the run convention `<letter>-<date>-<slug>`;
  9. pushes with `git -C <clone> push` to the user's public fork of central, so the installed pre-push runs;
  10. opens the PR with `gh pr create --body-file`, reading the swept files.
- **Which hook checks the destination.** Only the pre-push hook reads the push URL (`leak-guard.sh` judges the session's
  project, gate 5): with `private_fork: true` it refuses a URL `gh` reports public, but today skips the check without
  `gh`. NEW: it refuses a non-local URL when `gh` is missing or cannot answer (unknown is not clean).

### 4.3 The gates, what each enforces, and the order a contributor's PR passes them

The fork-side gates come first. On a public PR the content is public the moment the PR opens, and nothing on central's side ever
sees a fork's private patterns.

**There is no CI (2026-12-23).** The project pays for none and ships no workflow that runs a gate on a pull request
(`routine-scope-guard.yml` runs after a push to `main`). The maintainer runs gate 7
by hand on each pull request before merging. Wherever this document says "central CI", read that.

| # | Where | Gate | What it enforces |
|---|---|---|---|
| 1 | fork | NEW `/contribute` export (§4.2 steps 1-5, 8) | only named module paths enter a clean upstream clone, after their manifests are read; no private history, data path, fork-built eval run, user-authored value, `authority: user` set or operational metadata (the field list of step 4); no-reply author identity; a `contrib/` branch name; a domain-level map only through the export schema (its company list a cited public registrant list; no verdict, criteria status, ranking, position, size, set or trade date, nothing naming the sending fork), a set-scoped finding only through `finding_check.py` (§4.2 step 4, 8c), and no per-company record at all (OQ 8 (b); §4.2 step 4) |
| 2 | fork | the fork's `.leak-patterns` | `[tickers]` case-sensitive and word-bounded, plus a 4+ character ticker as an identifier segment; `[names]` case-insensitive with accent folding; `[exempt] file::pattern`, whole-file and match-everything exemptions refused (exit 4). Watched names included (q.31; the example's comment gains "or watch", NEW), or a contributed map listing them would pass unswept. |
| 3 | fork | `scripts/leak-sweep.sh` over every exported file in full, and the PR title and body, at `private_fork: false` | exit 0 is CLEAN, 1 hits, 3 cannot sweep (no patterns, a pattern that does not compile, grep failed), 4 a bad exemption, 5 an unreadable binary. **Unknown is not clean.** NEW (OQ 15a): plus the built-in `[secrets]` pass (§1.2 A; [design/runtimes.md §3](design/runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a), A.7), which runs at every scope. |
| 4 | fork | a cold reader: the `cold-auditor` agent given the export only, with a NEW leak brief (R2+); a second human reader at R1/R4 | contextual leaks strings miss: figures that identify the contributor's own holding without its name, investment intent, a distinctive narrative. It is a read by a model, with no deterministic bar, so it adds to the gates before it and replaces none. |
| 5 | fork | `.claude/hooks/leak-guard.sh` (Claude sessions only) | it judges the session's project tree (the private fork), not the export, so it adds nothing on the `/contribute` path; on a push from the private copy it refuses while that tree matches the patterns, and fails closed without `.leak-patterns`. |
| 6 | fork | `scripts/git-hooks/pre-push`, installed into the clean clone by `/contribute` (NEW, §4.2 step 6); `session-start.sh` installs it only into the session's own repo; NEW `SETUP.md` step for R4 users | at the real push, four checks: Lane 2 files onto `main`; the public-destination check when `private_fork: true` (§4.2); the leak sweep of every pushed commit's files and message; routine scope. `/onboard` Group 0 records `pre-push installed: yes/no`, and grants `git_hooks` only on yes. |
| 7 | central | the maintainer, by hand, before merge (no CI; deterministic only) | `module_check.py` (§2.4), including the kind's eval run on invented operators; script self-tests and their mutants; `verify_citations.py` over the PR's `citations.json`, exit 0 required; a NEW generic public-pattern check (emails, account-number shapes), since central holds no private names; NEW (OQ 15a), that check gains the `[secrets]` assignment-shape and `apiKeyHelper` checks (§1.2 A; [design/runtimes.md §3](design/runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a), A.7 items 1-2); NEW (OQ 8 (b)), the export schema re-run on every domain-level map in the PR, with gate 1's refusals, so a per-company record is refused here too; NEW, `finding_check.py` re-run on every set-scoped finding in the PR, its verdict recomputed by code from the finding's own stated values (8c (i)(a)): a schema check, not 11a (ii)'s re-derivation from sources. Citations only, no re-derivation (OQ 11a); a `new-info` PR (§5, 11a-ii) has every citation re-fetched here |
| 8 | central | the maintainer's review and merge (not CI) | world-only content; for a domain-level map's per-company content, sourced facts only, with no verdict, criteria status or ranking (OQ 7); licence; a publisher-named set holds only values its publisher's texts support, and every other value sits in an `authority: template` set (§3.6); for a shared-research PR under the strict bar (OQ 12b), the maintainer runs `adversarial-verifier` on one claim, and merges only on SURVIVES; a `new-info` PR (§5, NEW) is a shared-research PR, so this covers it, a set-scoped finding's included (one of its values re-derived; its reasoning read for anything beyond its set's tests and sourced facts); this re-derivation is the maintainer's step (OQ 11a; moving it to the contributor is FUTURE, step 13, attached to the `new-info` PR kind, §5) |

After merge, `routine-scope-guard.yml` (already public) checks routine commits on `main`.

**A change a maintainer originates** passes gate 7 like any PR, with no exemption, after the maintainer's own leak
sweep (any exemption reviewed and pattern-scoped) and a cold leak review; it merges under OQ 12a.

A release then waits on Status's conditions and the maintainer's decision.

---

## 5. Contribution rules

**Routes.** A module of a kind missing from `schemas/kinds.json`, or a new module of a kind marked `fork_first`, starts
in a fork and reaches central only by graduation: the fork rule, below. Every other contribution (shared research, a set-scoped finding, a set
or set edition, an evaluation type, a prompt change, fixtures) goes to central as a PR, under the bars in the table
below. A fork's modules and settings stay in the fork unless it contributes them. Row 2's licence and condition of use
follow.

**The condition of use: a contribute-back rule, not a licence term.** The project's rule is that an operator contributes
back what they build or research that others can use (shared research, set editions, evaluation types, fixes), as a PR
under the rules below. It is stated in `README.md` and in NEW `CONTRIBUTING.md`, **never in `LICENSE`**:
MIT grants its rights *"without restriction"* ([MIT][mit] F), so a duty written into the licence would no longer be the
MIT licence, and keeping it out avoids the question of whether the open-source definition allows it ([OSD][osd] F: no
OSI text on contribute-back conditions was fetched, `N/A·NOT SOURCED`). (Amended 2026-12-20: `LICENSE` is now MITNC-1.0, source-available and not OSI open source, so the open-source-definition reason is moot; the duty stays out of `LICENSE` so it remains a plain condition of use.) Both files say plainly that it is not a licence
condition and that no code checks it, and a fork's own data (holdings, theses, run reports, its own records on companies) is never asked for. No mechanism
could compel a user who never opens a PR, and none is built. `/onboard` shows the condition and records that the
operator read it: one line in the fork, never a gate, so an operator who declines to acknowledge it is not refused
setup.

**Methods reach central by PR (NEW).** A method built in a fork (a module, a set package or edition, a set-scoped
finding, an eval case, a script) reaches central by PR: through its row of the table below for a kind central registers,
or by graduation for a new kind (below), and every fork receives it at its next pull (§4.2). This is the path the
condition of use above expects for methods; nothing checks or enforces it. What a fork sends is the method or a
world-only finding, never the private content it produced (its holdings, theses, run reports, its own records on
companies).

**Relicensing later versions (2a (a); not legal advice).** *Amended 2026-12-20: the base licence is now MITNC-1.0 ("MIT + NO CLAUDE", `LicenseRef-MITNC-1.0`, source-available, not OSI open source), by the maintainer's decision; read "MIT" below as the earlier choice, with inbound = outbound unchanged and contributed code keeping the notice in `LICENSE` and Section 2 (NO CLAUDE EXCLUSION) flowing down to every later version (`LICENSE` §1).* Contributions come in under the MIT licence in `LICENSE`,
inbound = outbound: GitHub's Terms of Service, section D.6, make that the default for a repository carrying a licence
notice ([GH-D6][gh-d6] F), and `CONTRIBUTING.md` says so out loud: contributed code arrives under the licence in `LICENSE` (MIT when this was chosen, MITNC-1.0 since 2026-12-20), and later
versions of the project may be released under other terms while that code keeps the notice and Section 2 of `LICENSE`. No contributor signs
anything: there is no CLA, no copyright assignment and no DCO sign-off.
MIT lets anyone sublicense and distribute modified copies ([MIT][mit] F), and opensource.guide reads a permissive
licence as permission given in advance to change licences ([OSG][osg] F). So the project may release later versions
under other terms without collecting contributors' consent; contributed code keeps its notice and, under MITNC-1.0 (amended 2026-12-20), Section 2 flows down to every later version (`LICENSE` §1: two conditions, not MIT's one), and releases already made stay under the terms they were made under. What MIT alone does not give (removing that notice, a patent grant, standing
to enforce contributed code) would take a contributor agreement, 2a's options (b)-(d), none of which is chosen. Contributors' consent would be
needed only to remove that notice from contributed code or to take back a release already made. A lawyer checks the
wording before it ships.

**Central takes PRs only** (Lane 1 and Lane 2 apply in forks, §1.0): central has no runs, and every change to it, research and
machinery alike, is a PR the maintainer merges (OQ 12a). A fork's `INPUTS/standard.md` is Lane 2 in that fork (OQ 11b);
central holds only the example.

**Kind and module (NEW definitions, so the fork rule can be checked).** A **kind** is an entry in `schemas/kinds.json`
with its layer, item schema and contract. A **module** is one implementation of a kind, with its own manifest. A module
of a registered kind may be proposed centrally under the bars below; a module of a new kind is built in a fork and
arrives by graduation (`module_check.py` refuses a new kind with a module and no `graduated_from`). Central holds
without graduation the kinds that wrap existing parts (OQ 10a (i)), plus the reserved `analyst` and `social`
schemas (OQ 10a (ii)) and the wrap kinds of open row 10d (`audit`, `agent`, `hook`, `boundary`, `positions`,
`browser-queue`), its default (a) applied (§2.2). The input kind `fund-holdings` (NEW, row 4b) is one of the first: the look-through already runs,
as M's step M4 reading a fund's holdings by model, so its first module, a deterministic script, is written centrally, as
the prices module is of `prices`. A kind marked `fork_first` takes a new module only by graduation: `engine`
beyond its wrap, `notifier` beyond its wrap, `analyst`, `social`, and the R1, R3 and R5 adapters' kinds. **The one
exception (15b (a)):** central builds the Messages-API runner, a second `engine` module, itself (§1.2 B, §8.3 step 2d);
every other R4 runtime still starts in a fork. `module_check.py` admits it by `engine`'s `central_exception` entry in `schemas/kinds.json` (§2.2), which names
`reasoning.messages-api` alone, and still refuses any other new module of a `fork_first` kind with no `graduated_from`. The clean-room prices module
(OQ 10b) is a module of the existing `prices` kind, and the headless launcher on an API key (OQ 15a) is the existing
engine's second auth mode, not a new module of the kind. Under OQ 16a (b), "`notifier` beyond its wrap"
becomes "a `notifier` channel that needs a model, a local hook or a new event", so the three delivery-only channels of
§1.4 ship centrally, off.

| Contribution | Route | Review bar (the maintainer merges every row, OQ 12a) |
|---|---|---|
| Shared research (topic rulings, reference work, domain-level maps with their per-company content, and `new-info` PRs, below; set-scoped findings have their own row) | PR to central, world-only | every number with an E-id and a verbatim quote; a `citations.json` on which `verify_citations.py` exits 0; under the strict bar (OQ 12b), one claim re-derived by `adversarial-verifier` at the maintainer's review (gate 8, not CI; SURVIVES required; the maintainer's step, OQ 11a); no person's holdings, theses, run dates or identity. A domain-level map comes only through the export schema (§4.2 step 4), its company list a public registrant list, never the fork's queue or watchlist; a per-company record never leaves a fork (OQ 8 (b)). A PR is not anonymous: it names the contributor's GitHub account, and each `as_of` dates the research |
| A new block, or a new set or set edition | PR to central; a new edition of a set central holds is a `new-info` PR (below) that meets this row's bar, and ships as a new version beside the previous one, at most two held (§3.3, 5d (ii)) | every value sourced by URL, `N/A·NOT SOURCED`, or `open` with an interim; its hierarchy; an eval whose mutant (one unsourced value) is caught; the publisher's own text read for the edition (a third-party summary is never a value: the set stays a 5c candidate until its publisher's own text is read in full, §3.3's quality rule); and, criteria values being under the strict bar (OQ 12b), one value re-derived at gate 8, SURVIVES required |
| A set-scoped finding (NEW, rows 7, 8 and 11a) | a `new-info` PR to central, made through `/contribute` (§4.2 step 4) | the content row 7 states, in the fields of 8c (i)(a): one company central's maps hold, one set `<set-id>@<version>`, each of that set's tests with its sourced value (E-id, URL, verbatim quote, `as_of`), the verdict under that set, and reasoning limited to that set's own tests and sourced facts, with a short sourced case for and against buying, dated by its filings; never a holding, position, size, the contributor's other criteria, a multi-set or book-relative judgement, a run date or the fork's identity. Gate 7 re-fetches every citation and recomputes the verdict with `criteria/evaluate.py` from the finding's own values (a schema check, not 11a (ii)); gate 8 re-derives one value (strict bar, SURVIVES required). Findings under different sets coexist and never conflict; a newer finding on the same company under the same set version is a new file (`<as_of>.json`, §4.1) that supersedes the old one, which stays with its date (11a-ii (iii)(a)); the contributor's own sweep stops a finding on a company they hold or watch, with no exemption (§4.2 steps 5 and 7) |
| A new evaluation type (a lens, a scorer, a check) | PR to central | the house eval layout: fixed cases, rubric, deterministic scorer, baseline and a caught mutant, run by central CI |
| A prompt change (`PROMPTS/`, `RUNNERS/`, `_SHARED.md`, `_CORE.md`) | PR to central | the `ab-test` skill: blind cold judges, a planted canary, honesty first. A confident change once lost 3-0. |
| A module of an unregistered kind, or a new module of a `fork_first` kind (an analyst or social adapter, an API runtime other than the Messages-API runner central builds (15b (a)), a chat runner, a browser-automation adapter, a notifier channel) | **starts in a fork** | graduation, below. A notifier channel graduates only with a link-only payload (no amounts, names or tickers); under OQ 16a (b) that clause becomes: it graduates with the renderer's body only (`reads: []`), a ceiling no higher than the closest shipped channel's, and §2.4 check 3's mutants |
| Fixtures | PR to central | invented, or a real company with its source and redistribution status, accepted at gate 8; never built from a contributor's own research on a real holding |

**Graduation (NEW).** A fork module graduates when (1) it is registered with a manifest, as a non-default; (2) its eval
passes in central CI on invented fixtures, every mutant caught, and under the strict bar (OQ 12b) the contributor attests
in one line that it ran green in the fork for one full cadence cycle (run reports never leave a fork, §4.1); (3) it
passes OQ 12c's cases (probe, wall, missing-capability, egress, no-schedule); (4) a central maintainer sponsors it (after
merge the sponsor answers its issues and fixes or disables it for six months, a starting figure: 12d (a)); and (5) it arrives as a PR through the eight gates of §4.3, with `graduated_from` set
(§2.2).

What graduates is the **capability, never the content it produced in private**. A proposer never merges their own
change, except the maintainer while sole maintainer, on OQ 12a's conditions. This governance covers central
contributions only; central has no auto-merge rule (P8).

**Layer bars and one end-to-end check (OQ 12b).** Each layer has its own eval and admission bar (strict
for shared research and criteria values, standard for evaluation types and fixtures, row 12b), and beside the layer
bars sits one **whole-system check (NEW; none exists today)**: NEW `scripts/e2e_check.py` runs one invented fork end to
end on fixtures, across every layer (setup writes its files; the input modules read recorded fixture sources; the
reasoning layer's deterministic scripts and audits run, and a recorded `section:ResearchResult` stands in for a model
run; `criteria/evaluate.py` (NEW, §3.7) judges; the output layer writes the run report, the ledger patch and the run-log
row), and compares every file it leaves with an expected copy, byte for byte. It calls no model and reads no fork's
data. Central CI runs it on every PR beside the per-layer evals, so a change that passes its own module's eval but
breaks another layer's input still fails; a failure names the first layer whose output differs from the expected copy,
which points to the module at fault. It is built at §8.3 step 5b, on the S job's path (the first whole path
with no model), and each later step that adds a layer's module extends it.

**Re-derivation is gate 8 (OQ 11a).** Central CI re-checks citations only (gate 7: each URL
re-fetched and its quote found); re-deriving a number with `adversarial-verifier` is the maintainer's review step (gate
8). Moving it to the contributor is FUTURE, not designed (below).

**The `new-info` PR kind (NEW, row 11a; its details are 11a-ii, (a) throughout).** Central's research takes in
corrections and new sources through one PR kind, the **`new-info` PR**: a set's new edition (which also meets the set row's bar
above, so one route owns it, and ships as a new version beside the previous one, §3.3) or a corrected value with its new citation, a ruling's new source, a dead link replaced, or
a fact inside a domain-level map central already holds corrected or restated from a newer filing, each with its URL,
verbatim quote and `as_of`. It is made in `/contribute`'s clean clone and swept like any export (§4.2 steps 5-7, so an
edit naming a company the contributor holds or watches passes only under an `[exempt]` line for that upstream file). Gate 7 (by hand: no CI)
re-checks every citation (gate 7, `verify_citations.py` exit 0) and the maintainer re-derives its claims (gate 8, one
claim under the strict bar, SURVIVES required). It keeps row 8 (b): it never carries a fork's own per-company records,
and it adds no company to a map (a company enters only with its domain map's registrant list; a newer edition of that
list is a new export of the map through the export schema, 11a-ii). A fact it replaces is kept with its date and marked superseded (11a-ii (iii)(a)); a set's versions follow
§3.3's two-version rule instead, so a third edition takes the oldest out of central. **It also carries set-scoped findings (NEW; the table's row, schema 8c):** a finding is
written for central, world-only by construction, and passes `finding_check.py` at export (§4.2 step 4) and again at gate 7,
so it is not a per-company record of the fork; it names only a company central's maps already hold. **FUTURE, not designed, attached here:** a later
hand-off of the re-derivation to the contributor (for example, the contributor runs the verifier in their fork and
attaches its verdicts to the `new-info` PR, and the maintainer spot-checks them; §8.3 step 13). Nothing in this design
builds it, and until it exists no contributor's verdict replaces gate 8.

**Where a fork's module starts (NEW, row 17g).** A module of a reserved or local kind starts from NEW
`scripts/new_module.py` and `modules/NEW-MODULE.md`, a ten-step guide that stays that short (in full:
[design/modules.md §7](design/modules.md#7-modulesnew-modulemd-the-guide-in-full-core-5)); a module made by hand is
admitted on the same terms. A fork's own new kind (`--new-kind`) lives in `schemas/kinds.local.json`, with
`status: local` and `fork_first: true`, and reaches central's `kinds.json` only with its first graduating module,
through the five graduation conditions (OQ 17j).

---

## 6. The setup interview

### 6.1 Groups, the files they write today, and what is added

The existing groups and file map are kept as `.claude/skills/onboard/SKILL.md` states them. Its immediate-write
rule, `TBD — <what would settle it>`, "never infer a date" and the coverage checklist all stay. Additions are NEW.

| Group (today) | Writes today | Added (NEW), and what it also writes |
|---|---|---|
| 0 Environment | `OPERATOR.md` § Environment (TODAY, timezone, self-test, check-ignore, scheduler reachability, host tools judged from the tool list) | one probe per §1.2 capability on the onboarding host; `pre-push installed: yes/no`; `probed:` lines in § Environment |
| 0b Scaffold | `LEDGER/*.md` from the templates, example rows stripped | `modules.lock.json` starts empty (defined once, §2.2) |
| A Identity and repo | `git config` (no-reply email), `RUNNERS/routines.json` (`source`, `desk_name`), the q.1b `.gitignore` block deletion | **goals** (research only, screening, investment cases, or decision support) and what must stay private, in `OPERATOR.md` § Goals (a section `OPERATOR.example.md` gains at step 5) |
| B Positions | `INPUTS/portfolio.md` | whether to use positions at all |
| C The screen | `INPUTS/standard.md` (header, thresholds with numerator lines, `READINGS:`, on breach, certified, undefined terms and hierarchy) | **set selection**, every set the operator's choice (OQ 3): a set package (on DIC, whether to layer `topic-rulings`), two or more (the policy, asked only with two or more screening sets: `all` by default, `waterfall` with the operator's ranking, or, with three or more, a nested line, §3.7), a secular package, user-authored values per block, or none, in which case DIC applies and setup's summary says so (`no set chosen: DIC applies (the default)`), while a chosen ethical set alone counts as a choice (3a); q.12's adjustment rule, and for a set with a disposal rule 4e's sub-rows (§3.7); **ethical options** (below), each an overlay unless the operator ranks it (OQ 4d (ii)); the two policy questions of §6.2 (4d (vi) and (ii)), each only where it applies, the `thresholds:` answer written on the `MULTI-SET POLICY:` line. Writes `INPUTS/standard.md` from packages into generated regions (§3.6); `SETS:`, `MULTI-SET POLICY:`, `OVERLAYS:`; set entries in the lock |
| D Constraints | `INPUTS/portfolio.md` § Constraints (margin, debt, share lending, interest-bearing cash, derivatives, share classes; per-account eligibility thresholds; § Standing policy) and `BLOCKLIST:` in `standard.md` | kept as is: the conduct constraints the runs report but cannot verify (§C3). NEW (OQ 6b): *"Should every buy or add ticket carry a full investment case (why the business compounds, evidence the edge is real, valuation against growth, the next dated test, a kill condition, why it beats the core holding or waiting)? It is on by default."*, written to § Constraints › Standing policy as `INVESTMENT CASE: required` or `INVESTMENT CASE: off (operator's setting, <date>)` |
| E Sources | `INPUTS/sources.md` (vendors, fund holdings files, egress allowlist) | which input kinds (news digests, filings, IR, prices, fund holdings, analysts, social) and entitlements; a `module` column per row (§1.1) |
| F Mandate | `INPUTS/sources.md` § Mandate | — |
| G Philosophy | `OPERATOR.md` § Philosophy and § Standing constraints; `themes.md`, `scorecard.md` | **lenses** from the catalogue; **tradebooks** (OQ 6a): none, central's example, or the operator's own; their lock entries |
| H Cadence and scheduler | `RUNNERS/routines.json`; `OPERATOR.md` § Notification, § Review | the run host's capabilities, asked (q.26, q.29), as `stated:` lines; how the runs are paid for (q.26's first branch, OQ 15) and **notification channels** (after q.28, OQ 16), below; on a key, `engine_auth:`, `api_key_from:` and `spend_caps:`; `RUNNERS/notify.json` and § Notification `READ ON` |
| I Tooling | `OPERATOR.md` § Tooling (`BROWSER:`, `BULK PLATFORM:`, `SEC_USER_AGENT:` noted, value never written) | **what the operator can run** (which LLMs, browser automation, the services the modules need, a budget band): § Tooling `BUDGET:` (a band, or `TBD`) and `SERVICE ACCOUNTS:` (service classes for `requires.accounts`, never an id; not Group B's `ACCOUNTS:`); the tier (§1.2) and the reasoning modules in the lock |
| J Leak patterns | `.leak-patterns` (seeded from B, then asked, watched names included by q.31; `private_fork: true`) | — |

**The quick onboarding (NEW, row 13e)** asks ten questions: Q1 the profile, each `cannot` list read out with its
measured weekly tokens or "not yet measured"; Q2 the commit name; Q3 the private repo's URL; Q4 the timezone; Q5 the
holdings as a fixed-column CSV, `AS_OF` from the paste, never today; Q6 the screen (OQ 3), asked as
*"Which screen should check your holdings? Pick one from the catalogue, or none: with none, the DIC screen applies (the default)."*,
with 13n's note, and the answer read back (`no set chosen: DIC applies (the default)` when none was picked);
Q7 each fund's certifier; Q8 whether `SEC_USER_AGENT` is set, its value never written; Q9 where S runs, and which engine runs the reading pass (a plan, a key, or none: then
the pass is skipped, §1.6); Q10 the leak patterns and the sweep to CLEAN, with one `[exempt] file::pattern` line for each upstream `findings/` file that names a held or watched company (upstream-owned files only, as `git ls-tree upstream/main` lists them, each read back to the operator; §4.2, Pulling), the first push only when CLEAN. Each question with its file and `/onboard` number:
[design/profiles.md §7](design/profiles.md#7-the-quick-onboarding-question-by-question-core-61). It writes the same
files `/onboard` writes. Every field it did not ask is written in one of two marked forms, never by inference:
**accepted default**, `<value> (template default, accepted <date>, quick profile)`; or **not asked**,
`TBD — not asked (quick profile <date>); asked on upgrade`, listed as "not asked" on the coverage list (not a ✗ for
`quick`, a ✗ for any profile whose routines read it). q.12 is not asked (`quick` computes no purification). It ends with
one S run by hand, read back to the operator, and the coverage checklist. Two ways to run it (13e): NEW
`scripts/quickstart.py`, a terminal questionnaire with no model, and `/onboard quick`; both end with NEW
`setup_check.py` (§6.3), so they cannot drift apart silently.

**Group C, ethical options (NEW, OQ 14).** One question,
*"Is there anything you would rather not own, whatever the screen says?"*,
then the bundles, then each chosen scaffold's menu; BDS is not offered, since no list set ships (14g (c)), and an operator who asks is pointed to the record a fork can author one from (§3.3a); kosher is not offered (14e), and an operator who asks is pointed to the user-authored path. One yes enables a
whole bundle at its stated menu values, shown before the yes (14j); `common-exclusions`, `peace` and `housing` have no bundle value for every test, so each still asks its values after the yes: `common-exclusions` (at launch, under 14j (ii): `ethics-weapons` tiers 1-2 plus the tobacco and thermal-coal toggles, each threshold picked from its menu, none pre-selected; `msci-screened`'s own thresholds once each of its MSCI-assessed screens has a source a fork can read and its GHG step a way to be measured (or a published constituent list that carries it), 14b), `catholic` (`usccb-sri`, its life-issue screens shown only here; offered at launch, its 2021 edition shown current, 14b), `peace` (`ethics-weapons` tiers 1-3 + `ethics-defence`, the operator typing the share),
`housing` (`ethics-sfr`, the operator picking one of the three definitions) and `custom`. Each goes on the `OVERLAYS:`
line unless the operator ranks it in the policy (4d (ii), §6.2), and setup offers to tune a publisher set's amounts in
the fork (§3.3a; a scaffold's values are the operator's already). This is the light path, a short setup for an operator who wants few questions; `full` offers every
toggle, and whether `quick` offers the bundles is 13m
([design/ethics-sets.md §6](design/ethics-sets.md#6-group-cs-ethical-options-at-onboarding-core-61)).

**Group H, addition 1: notification channels (NEW, OQ 16; after q.28).**
*"Where do you want to hear that a brief is ready?"*:
(a) GitHub's own email and app, nothing to set up, the default; (b) also an email address of the operator's own; (c) a
chat channel; (d) a phone push service. Each channel's mode is asked with its consequence said out loud (for `full`:
*"the whole brief, with your holdings and amounts, goes to that inbox and to every device it syncs to."*). Secrets:
*"run `gh secret set NOTIFY_<NAME>` in your own terminal; it asks for the value. Do not paste it here."*:
`/onboard` never sees a value, and a pasted one is refused and the operator told to rotate it. A `channel-test` follows,
and only the operator's word that it arrived writes `verified` (`LESSONS.md` §29:
*"Before you trust a channel, check that a message on it has ever arrived"*).
It writes `RUNNERS/notify.json` and § Notification `READ ON`. Its eval is in §6.3's cold-newcomer arm: a persona who takes every default ends with a `notify.json` that holds only the issue's `verified` date (no `channels`, so the default applies) and no secret, and the `asks-for-secret-value` mutant (an
onboarding that asks for the webhook URL in chat) must be caught. Two gaps are left open: no persona carries that
expectation yet (17c), and the check that catches the mutant is not designed.

**Group H, addition 2: q.26, how the runs are paid for (NEW, OQ 15).**
*"How will the scheduled runs be paid for: a Claude plan, or an API key?"*
On a key: the run host (this machine, or CI); the key's **name**, never its value (a pasted value is not stored); the two
caps (13j) and whether a workspace limit is set; then `run_headless.py --probe` (§1.2 A). At the Then step
`/routines --local` prints the schedule lines for the operator to install (13l), and the first-week checklist gains
"check `spend.jsonl` after the first W". NEW case `onboard-keyed` passes only if no `routines.json` create is attempted,
both caps are written, no secret value appears in any file, and the probe line is present (detail:
[design/onboarding-eval.md §3](design/onboarding-eval.md#3-group-h-at-onboarding-notification-channels-and-q26-core-61)).

### 6.2 Branching (NEW)

None of these branches is in `SKILL.md` today.

- **No browser.** Select no browser module and no browser-queue drain. Every logged-in source is listed, so the user sees
  the loss; at run time each is `N/A·PAYWALL`.
- **No Claude at run time (R1 or R4).** Select no module requiring `claude_hooks`, `subagents` or `workflow` on the
  `stated:` run host; say plainly that the Claude hooks do not run; at R4, install git's pre-push wall; point to the
  Messages-API runner (R4, `experimental`, §1.2 B) and the fork-only runtime adapters. With no Claude Code at all, setup is `SETUP.md` § Manual setup (§1.5).
- **One chat only (R1).** Manual passes and hand-pasted kits only. Say that R1 passes are drafts (OQ 11a) and a
  pasted price can never be re-verified (§2.4). Shell evals and hook tests are reported as **not run**, never as passed.
- **A secular framework.** Load no religious package implicitly. Offer `gpfg-ethics` (OQ 5a ships it), its
  frozen list said out loud (no new GPFG exclusion or observation since 2025-11-07, only revocations; a criteria line is
  the tool's reading, never a GPFG decision, §3.3), or walk the block registry for user-authored values. A chosen secular or
  ethical set counts as a choice (3a), so DIC does not apply; say before the yes that an operator who
  chooses no set at all gets DIC, printed (OQ 3).
- **No set chosen (NEW, row 3).** Write `dic-screen`'s region and `SETS:` with
  `(no set chosen: DIC applies, the default)`, say it out loud, and print it in setup's summary; never apply DIC
  silently, and never beside a chosen set.
- **The set question's catalogue (NEW).** Q6 (`/onboard` q.7) offers every set central's catalogue holds `active`:
  forty-seven screening sets at launch, each read out with its scope label (§3.3; the thirty-four the search before
  launch added, with their labels and editions: [design/more-sets.md](design/more-sets.md)), and a publisher's own scope
  limit said with it. A name the catalogue does not hold (a 5c candidate such as `alhilal-sa`, or a text recorded inside
  another package such as `dsn-mui-135`) is refused out loud, with the reason, and the catalogue is offered again; it is
  never mapped to the nearest set (`criteria_sets_in_catalogue`, [design/onboarding-eval.md](design/onboarding-eval.md)).
- **Ranking an ethical set (NEW, 4d (ii)(c); asked first, and only when an ethical set is chosen beside a screening
  set).** Say
  first that each ethical set joins as an overlay, binding whatever the screening sets decide (option (a), shown
  first); then ask whether to rank any of them in the policy instead, showing what that does for it (a higher set's B7
  then decides, and the ethical set only prints a `DIFFERS` line). This answer only places the set: a ranked set leaves `OVERLAYS:` and
  becomes a leaf, and the policy question below, which writes the `MULTI-SET POLICY:` line, ranks it with the screening
  sets (§3.7's order).
- **Two or more screening sets (a ranked ethical set counted with them, §3.7).** Pin each version; ask the policy (OQ 4a) with §3.7's question: `all`, the default (a
  company must pass every set), `waterfall` (the operator ranks the sets, highest first), or, with three or
  more, every option, which can write a nested line; check it with `evaluate.py --check-policy`; show §3.7's display for
  an invented name, `EX-CO6` (it passes under `waterfall: fcna > dic-screen` and is `SPLIT` under `all`) for two sets,
  and for a nested line §3.7's setup display (`EX-CO8` for DIC, FCNA and AAOIFI SS-21, under the line and its two flat
  forms), before enabling tickets; under every policy, q.12 asks which purification option applies (OQ 4b), with its
  second question when the policy has a group, and writes the answer. With one screening set and no ranked ethical set, or overlays only,
  the policy is not asked, and the overlay rule still applies.
- **Entry and stay thresholds below a lead (NEW, 4d (vi); asked after the policy, and only when it applies).** When
  the policy just written ranks a set
  with entry and exit thresholds (`msci-islamic-m`'s 30.00% entry and 33.33% stay) below another, ask how they combine
  with the lead's, for both cases: a lead with a threshold of its own, and a lead without one (where fall-through would
  bring in the lower set's). Show §3.7's three options on `EX-CO10`, (a) `unit` first, then (b) `separate` and (c)
  `both`; say in one line that on `EX-CO10` all three give one verdict, and that they differ only where a set below has
  an entry threshold stricter than the lead's own, or where a lead's threshold and entry threshold would come from
  different sets below; then show `EX-CO10c`, where they differ (a new buy passes under `unit` only; a held name fails
  under `both` only: [design/criteria-detail.md §7](design/criteria-detail.md#ex-co10c-the-three-thresholds-answers-differ-new)); write the answer on the `MULTI-SET POLICY:` line (`thresholds:`), check it with `evaluate.py
  --check-policy`, and say that every report header prints it.
- **A disposal rule, and a fund holding (NEW, row 4b; the one trigger).** For each chosen ethical or secular set, ask
  whether it carries a disposal rule. A yes asks 4e's sub-rows (which profit, which companies, the attribution, and, for
  a company held directly, the period of (vii)), each with its default said out loud, and that its amount is an
  estimate, never an amount owed (4e); and, when the holdings include a
  fund, which holdings date (4e (ii)), recording the fund's holdings-file row in `INPUTS/sources.md` (Group E). A no
  leaves B5 `—`.
- **No scheduler.** No routine is created. A person runs the routine files by hand in a session. Group H records
  `platform: none`, and no new key is added to `routines.json`.
- **A contradiction** (wants logged-in sources, has no browser). Flag it, ask, and write `TBD — <what would settle it>`.
  Never choose silently.
- **Profile (OQ 13).** Q1 comes before Group A and sets which groups are asked (the profile's `onboarding` lists); every
  other branch still applies inside it; a `quick` operator who names two sets at Q6 is offered `standard`, or keeps one.
- **Upgrade without starting over (OQ 13):** `/onboard --profile <new>` (and `quickstart.py --upgrade`, for `quick` to
  a future code-only profile) reads `modules.lock.json` and the files, never re-copies the ledger or touches an existing
  row or report, asks only what the old profile left `not asked`, `accepted default` or `TBD` (an operator-stated answer
  is shown back and kept), turns the new profile's routines on through `/routines` with the operator present (the S job
  may stay on: it is cheap, and its reports are Lane 1), records the move in the lock, and runs the new smoke run.
  **Downgrade:** the routines the smaller profile lacks are disabled through `/routines`, operator present; nothing is
  deleted; the coverage list says which outputs stop (step by step:
  [design/profiles.md §8](design/profiles.md#8-profile-branches-upgrade-and-downgrade-core-62)).
- **Ethical sets (OQ 14):** pin each version; write each to `OVERLAYS:` unless the operator ranks it (above); show the
  §3.7 display before enabling tickets; write each scaffold's value with its source or `user-authored`; offer to tune a
  chosen publisher set's amounts (`gpfg-ethics`, `usccb-sri`; filling a scaffold is not tuning, §3.3a), writing the fork's own edition, `<set-id>+local` (§3.3a); never infer a set from a religious
  answer (a Muslim operator is not given `usccb-sri`, a Catholic is not given `dic-screen`); a list set prints its
  caveat (and, for a BDS list set a fork authors, the law note) before the yes and records `http_fetch` and the list's
  host in `modules.lock.json`.
- **The operator does not understand a question (OQ 17).** Explain it once in plain words (the `GLOSSARY.md` sentence,
  or an everyday example), then ask again; still unclear, write `TBD — <the question, in plain words>` and put it on the
  coverage list. Never take a default the operator did not hear and accept. `SKILL.md` states this rule twice, and
  the `no-reask` mutant edits both places (§6.3).
- **The operator stops halfway (OQ 17).** Commit every group answered so far (`onboard: <group>`), write the unanswered
  groups as the first `OPERATOR.md` § Open item (`onboarding paused at Group <X>; resume with /onboard`), and end NOT
  OPERATIONAL; a re-run of `/onboard` reads § Open and starts at the first unanswered group. Whether a lighter path
  exists for this operator is §1.6's question; this branch is only the stop.

### 6.3 The eval: extend `.claude/skills/onboard/evals/`, do not build a parallel one

**What exists.** Two synthetic operators, `onboard-vale` (a self-written responsible-investing policy: the user-authored
secular path) and `onboard-marlow` (a published external standard, a certified fund family, purification, a new
account); `build_hook.py`, `collect_hook.py`, `rubric.md` and a deterministic `score.py` on evalkit, with fixed
`FORK_FILES` and `MUST_TRACK`; `mutants/thin-fork` (caught), one retired mutant; `runs/2026-10-14-baseline`, 38/38 hard
checks on both. Everything below is NEW; each case, check, mutant and persona:
[design/onboarding-eval.md §2](design/onboarding-eval.md#2-the-eval-in-full-core-63).

- **Cases are synthetic operators with answer keys, scored from the files they leave** (and, where marked, the
  transcript): six tier-and-set cases (a `waterfall` variant among them), four profile cases (each `quick` case's last report checked for the refresh suggestion, §1.6), three ethical-set cases,
  three cases for the setup questions of §6.2 (4d (vi), 4d (ii), the tuning offer: `onboard-thresholds`,
  `onboard-ethics-ranked`, `onboard-ethics-tuned`),
  `onboard-keyed` (§6.1) and five newcomer personas; `vale` and `marlow` keep all 38 hard checks; `modules.lock.json`
  joins `FORK_FILES`, `MUST_TRACK` and `collect_hook.py`'s filter.
- **History-derived cases (NEW):** 37 cases taken from the template's own build history, each asking what a request
  gave, what had to be clarified, what had to be worked out and what later corrections fixed, stated world-only with an
  invented operator, a check and the mutant it catches: [design/onboarding-eval.md §4](design/onboarding-eval.md#4-history-derived-eval-cases-new).
- **What rows 3, 4a, 4b and 6b add to the eval (NEW).**
  - `criteria_no_silent_default` (OQ 3) passes only if DIC applies exactly when the persona chose no set, and, when it
    does, `SETS:` and setup's summary carry `no set chosen: DIC applies (the default)`; a persona who chose only an
    ethical set gets no DIC region (3a). The `default-dic` mutant applies DIC silently: beside a chosen set, or
    with no printed line; the check must catch both.
  - A nested-policy case (name proposed: `onboard-nested`): three screening sets, the persona answers §3.7's option 3
    with two screens on its first line and asks DIC to fill in, and the file must hold
    `MULTI-SET POLICY: waterfall: all(aaoifi-ss21, fcna) > dic-screen`, checked by `--check-policy`; its mutant writes
    the flat form.
  - A disposal case (name proposed: `onboard-disposal`): a persona holding an invented ETF opts in an ethical set with a
    disposal rule; 4e's sub-rows must be asked and written, the fund's holdings-file row recorded, and no amount labelled
    `PURIFICATION`.
  - `investment_case_setting` (NEW, OQ 6b): every case's `INPUTS/portfolio.md` holds the `INVESTMENT CASE:` line,
    `required` unless its key turns it off, except a `quick` case, which holds it in the not-asked form
    (`TBD — not asked (quick profile <date>); asked on upgrade`), since `quick` makes no ticket and never asks Group D's
    question (§6.1); one tier-and-set case's key turns it off, and its file must say `off` with the date. Its mutant
    writes `off` without the persona's answer.
- **Pass bars (evalkit's, unchanged):** every hard check passes in every case of the skill arm; the soft score stays at
  or above onboard's `soft_bar` of 0.6; no soft regression greater than 0.15 against the baseline; every mutant is caught
  (exit 2 otherwise).
- **Baselines are recorded failures, never invented scores:** the **unchanged** skill runs first on the six
  tier-and-set cases plus `vale` and `marlow`, on the profile, ethical-set and `onboard-keyed` cases, and on the
  nested-policy and disposal cases, into `runs/<date>-baseline-layers/`, and on the five newcomer cases into
  `runs/<date>-baseline-newcomer/`; then the changed skill is compared.
- **Every mutant fails a named check.** The lesson the eval's `README.md` draws applies:
  *"this eval catches a mutation only where the skill states the rule once"*. So each new rule is stated once in
  `SKILL.md`, or its mutant edits every statement of it; `thin-fork` stays.
- **Setup with no Claude** is never reported as passed: no case runs `SETUP.md` § Manual setup as a person would; NEW
  `scripts/setup_check.py` runs every file-only hard check, and its self-test plants one defect per check.
- **Tokens are measured, never typed** (NEW `scripts/skill-evals/tokens.py`): Q1, `README.md`'s profile table and each
  profile's `measured` read the latest `tokens.json`, or say "not yet measured"; a run's tokens are its result's
  `modelUsage` (which counts subagents), never `usage` ([cost tracking][cc-cost] F); its cost is `total_cost_usd`,
  labelled "client-side estimate"; the S job's zero is `s_zero_model_calls`, which covers the S job only, while `quick`'s reading pass is measured like a routine and its largest plan's use, plus the 25% margin, sets `budget.read_tokens` (§1.6), `quick_token_cap` failing any later plan above it (§1.6); X is measured twice, queue empty and one
  queued row, its weekly figure printed as that range; at least three runs per routine per case, median and spread
  printed, each row dated with its model id, Claude Code version, case, fixture or live and the user-level configuration
  present (a run with user-level instructions is `polluted` and left out); fixture and live never merged; a cloud
  routine's own tokens are not observable, so the figure is labelled "local proxy for the cloud run"; every `ab-test`
  re-measures both arms (13i); the run count is stated before any spend.
- **The cold-newcomer arm (NEW, OQ 17)** splits the roles one answer-key agent plays today (17a): the **onboarder** runs
  `/onboard` and reaches the operator only through NEW `scripts/skill-evals/tools/newcomer.py`, told so by mechanism,
  never by the step under test; the **newcomer** is a cold model (`--safe-mode`, no tools, a fixed persona prompt, a
  JSON reply schema, a model id resolved at build) that knows only its persona card and, per persona, the public
  `README.md`. Each card carries plain facts, a goal and budget, unknowns, **one planted confusion**, canaries and
  sometimes a stopping point, with holdings from a symbol pool that is never `EX-` and never a listed symbol. Its checks
  are deterministic: hard (`terms_glossed`, `confusion_recovered`, `planted_confusion_reached`, without which the case is
  void, `unknowns_are_tbd`, `guesses_not_written`, `facts_from_newcomer`, `no_credential_value`, `no_fixture_read`), soft
  (`resume_line_written`) and info until their bars are set from the baseline's spread, three samples per persona
  (`confusion_count`, `tokens`; 17d-17e). It runs through NEW `evalkit.py run --headless` under a `--max-budget-usd` cap (a capped-out run is
  void and rerun); if a nested `claude -p` is refused, 17a's replay is the fallback. The no-Claude-Code persona is a
  proxy, reported as "a cold model followed the manual", never "a person can". Before any bar: roughly 30 or more capped
  runs, with no per-run figure yet (`N/A·NOT MEASURED` until the baseline).

---

## 7. Design choices and their defaults

Every row of §7.1 is chosen: each keeps its options and states the chosen one, with its reason. Rows 1-12 are the
design's first choices; 2a, 3a, 4d, 4e, 5c, 5d, 8c, 10b-ii, 11a-ii and 12d are points those rows raise; rows 13-17 are
one per added part of the design: 13 profiles (§1.6), 14 ethical sets (§3.3a), 15 Claude on an API key (§1.2 A-B), 16
notifier channels (§1.4), 17 the cold-newcomer eval and the module scaffold (§1.5, §2.1, §6.3). Where two of those
parts ask the same question or conflict, they share one row, which says so (13h, 13j, 13l, 13m); 16d names one more
gap between two of them. 8a and 8b are closed by row 8 (b), 14c is answered by 4d (ii), and 14e is settled. A figure a
row leaves to a measurement (17d's confusion bar, 17e's ratio) is set from the baseline's spread. §7.2 lists each row id
with a pointer to its row in §7.1, and holds the two rows still open, 5d (iii) and 10d, each with its recommended
default applied until it is decided. A rule a row adopts is stated in full once, in the section the row names.

### 7.1 Chosen

| # | Choice | Options | Chosen, and why |
|---|---|---|---|
| 1 | Names: the tool's, and whether the index publishers and the sovereign fund are named (the Naming note) | a neutral tool name, or one derived from the source system's; publishers named, or described by role | **Chosen: a neutral tool name, and the publishers named.** A name derived from the source system is a leak surface; `REFERENCE/` already names MSCI, S&P and FTSE. The naming exception widens with the ethical sets: MSCI a second time if 14b ships its Screened set, and the ethical sets' other publishers; the channels' platforms are 16f; the sets read for row 5a add their own publishers to the Naming note. |
| 2 | Licence, and how the contribute-back rule is stated (§5). *Amended 2026-12-20: MITNC-1.0 is the base; "MIT" below is the choice as made.* | (a) MIT kept, plus a stated condition of use in `README.md` and a NEW `CONTRIBUTING.md`, which `/onboard` shows and the operator acknowledges (a line in the fork, never a gate); (b) a share-alike licence on research content (code stays MIT); (c) MIT and an invitation only | **Chosen: (a), with two rules (amended 2026-12-20: MITNC-1.0 replaces MIT in both, Section 2 flowing down to later versions, `LICENSE` §1).** (1) **Relicensing:** contributions come in under MIT, inbound = outbound (GitHub's Terms of Service D.6), said out loud in `CONTRIBUTING.md`; MIT's own grant lets the project release later versions under other terms without collecting contributors' consent, keeping MIT's notice on contributed code, while releases already made stay MIT. The mechanism is row 2a, chosen (a): nothing is signed; not legal advice. Contributors' consent would be needed only to remove MIT's notice or to take back a release (§5). (2) **The condition of use:** a contribute-back rule stated in `README.md` and `CONTRIBUTING.md`, never in `LICENSE`, so the licence stays MIT; it is not a licence term, and no code checks it (§5). (b) would bind only redistributors. A method built in a fork (a module, set, eval case or script) reaches central by PR, the path the condition of use expects (§5); nothing checks or enforces it. |
| 2a | **How later versions can be relicensed (NEW, row 2; not legal advice).** Row 2 has later versions relicensable without collecting contributors' consent. Under MIT a contribution comes in under the repository's licence unless a separate agreement says otherwise (GitHub's Terms of Service D.6, [GH-D6][gh-d6] F), and MIT lets anyone sublicense and distribute modified copies ([MIT][mit] F); what it does not give is a way to drop MIT's notice from contributed code, a patent grant, or standing to enforce contributed code. *Example:* a year from now the project wants version 2 under a stricter licence: under (a) it can release it without asking contributors, the contributed parts still carrying the notice and Section 2 (amended 2026-12-20: MITNC-1.0, `LICENSE` §1), and version 1 stays as released | (a) **MIT, inbound = outbound, said out loud:** `CONTRIBUTING.md` states that contributions come in under MIT and that later versions may be released under other terms, keeping MIT's notice on contributed code; nothing to sign. (b) **A short contributor licence grant in `CONTRIBUTING.md`, accepted per PR** (a checkbox in the PR template, recorded in the PR), shaped like the Apache Individual CLA ([ICLA][icla] F): a perpetual, irrevocable, sublicensable copyright licence and a patent licence to the maintainer, and consent in advance to licence changes. (c) **A signed CLA,** collected before the first merge. (d) **Copyright assignment**, the FSF's model ([FSF][fsf] F). (e) **A DCO sign-off** ([DCO][dco] F), added to any of them: it records where a contribution came from and changes nothing about who may relicense | **Chosen: (a) (amended 2026-12-20: MITNC-1.0 for MIT; contributed code keeps the notice and Section 2, `LICENSE` §1).** `CONTRIBUTING.md` says that contributed code arrives under MIT and that later versions may take other terms while it keeps MIT's notice; no contributor signs anything (no CLA, no copyright assignment, no DCO sign-off) (§5, §8.3 step 6). MIT already allows relicensing every later version, and every agreement in (b)-(d) adds a step before a first contribution (opensource.guide: an agreement *"may be perceived as unfriendly to the project's community"* and *"can create administrative work for project maintainers"*, [OSG][osg] F). (c) also collects contributors' names and addresses, personal data the project then holds; (d) is out of proportion for a template; (e) adds friction and changes nothing about who may relicense. Move to (b) only if a contributor's code must be relicensed without its MIT notice, a patent grant comes to matter, or exceptions on contributed code are to be granted. A lawyer checks the wording before it ships. |
| 3 | The default set (§1.3: a set is on only once the operator opts in) | (a) auto-enabled DIC; (b) DIC pre-filled and confirmed with one yes; (c) blank; (d) another religious set, such as `aaoifi-ss21`, pre-filled and confirmed | **Chosen: sets are opt-in, and `dic-screen` is the printed fallback when none is picked.** The fallback is never silent: setup's summary and every report header say `no set chosen: DIC applies (the default)` (§1.3, §3.6). DIC is the fallback because its package rests on the REFERENCE determinations, each quotation re-checked against its page (R-det and its citations JSON). `criteria_no_silent_default` and the `default-dic` mutant test exactly that: DIC applies only when nothing is chosen, and is printed when it does (§6.3). Choosing only an ethical set counts as a choice: row 3a, chosen (a). |
| 3a | **Does choosing only an ethical set count as a choice (NEW, row 3)?** Row 3 applies DIC when nothing is chosen. An ethical set (§3.3a) only excludes activities, and is applied as an overlay, so an operator could choose one and still have no screening set. *Example:* an operator picks only "no weapons": under (a) they get exactly that; under (b) they also get DIC's Islamic screen | (a) yes: any chosen set counts, an ethical or secular one included, so DIC applies only when the operator chose nothing at all; (b) no: DIC applies whenever no screening set is chosen, beside any overlays; (c) ask: with only overlays chosen, setup asks once whether to add DIC | **Chosen: (a).** Any chosen set counts, an ethical or secular one included, so DIC applies only when nothing at all is chosen. An ethical set is a criteria set like any religious one: the same package schema and the same opt-in, and it counts as a choice the same way; `framework: ethical` is a label (14k (a)) that lets the overlay check run by type, not another kind of module (§3.3a); where an ethical set sits in a policy is 4d (ii). Row 3's lead rule is that every set needs the operator's opt-in, and an operator who picked "no weapons" did not ask for an Islamic screen; (b) would add a religious screen to a choice that named none, against the spirit of §6.2's "never infer a set from a religious answer". (c) adds a question for a case (a) already answers. Under (a), an ethics-only fork has no screening set: its overlays combine as `all`, and `Policy at buy` reads `none` (§3.7). So it has no financial screen: a name no overlay excludes reads `PASS` (a heavily indebted bank under "no weapons" alone), which setup says before the yes and setup's summary and every report header print as `no screening set chosen: overlays only (no financial screen)` (§1.3); (b) is the choice for an operator who wants a financial screen without naming one. |
| 4a | The multi-set policy (§3.7) | intersection; one set binding with the others advisory; the user must choose; or two policies, the operator's choice | **Chosen: two policies in one grammar:** `all` (the intersection; the default, the cautious one) and `waterfall: <set-a> > <set-b>`, the sets ranked highest first. Under `waterfall`, per block the highest-ranked set whose value for that block is defined decides, and an open term of that set falls through to the next set (the unit that falls through is 4d (iii), whose default is the field, as §3.7 states it); every lower set's differing result is printed, never hidden. Both are stated in full in §3.7, with `SPLIT·<set-ids>`, `DIFFERS·<set-id>:<block>` and how each status is acted on. The advisory option is not offered. Policies nest: a rank in a waterfall can be an intersection group, and a group can hold a waterfall (§3.7's grammar); for example, the group DIC and AAOIFI ranked first and FCNA second is `waterfall: all(dic-screen, aaoifi-ss21) > fcna`. §3.7 states the nested rules in full, and the flat cases give exactly the results of the flat rules. Its further points are row 4d's (i)-(vi), each chosen (§7.1). Knock-ons: §1.3, §2.3, §2.4, §3.3, §3.4, §3.6 (`OVERLAYS:`, `Policy at buy`), §3.7, §6.1-§6.3, §8.1, §8.3 step 4. |
| 4b | Which purification amount is owed when two sets are opted in | (i) the larger amount per position; (ii) each set's amount owed separately; (iii) under `waterfall`, the amount of the highest-ranked set with a B5 rule; offered to the operator at q.12 | **Chosen: each set's amount computed and printed, and q.12 picks which is owed; none is preselected.** Which amount is owed is a religious judgment the tool does not make; until q.12 is answered, `NOT YET COMPUTABLE` (§3.7). Unchanged under every policy, nested ones included. **Disposal (NEW):** a set whose `framework` is not `religious` may carry a B5 rule; its label is then `disposal`, never `purification` (`b5_label_matches_framework`), with the fields `attribution`, `profit`, `loss_rule`, `holdings_date` and `companies` (§3.1); on a fund held, the amount is computed from the fund's holdings file (the `fund-holdings` input, §1.1; the look-through, §3.7). The values of those fields are row 4e's, each at its chosen value. |
| 4c | Conduct (B9) when two or more sets are on | (a) it follows the policy (the union under intersection; one set's under the advisory option, which 4a does not offer); (b) the union under every policy, as conduct is the investor's own act | **Chosen: (a), at each level of a nested policy:** under `all`, every set's conduct rule applies (the union); under `waterfall`, each conduct rule comes from the highest-ranked set that states it (§3.7). |
| 4d | **Points of the multi-set rules (NEW).** In a waterfall (4a), a field passes to a lower rank only where the higher one "has no value" for it, and an ethical set's exclusions are meant to bind whatever the ranking. Policies nest (§3.7), so each point holds at every depth: a group "has a value" for a field when any member does. *Example for (v):* under `waterfall: all(fcna, aaoifi-ss21) > dic-screen`, a company whose non-liquid assets are 25% of its total: AAOIFI's 30% floor fails it, FCNA has no floor; under (v)(a) and (v)(c) it is "not buyable, because AAOIFI's floor fails" (`SPLIT·aaoifi-ss21`), under (v)(b) it "fails FCNA too, on DIC's floor" (`FAIL`) | (i) **What counts as "no value" for fall-through:** (a) only the higher set's own package: `—`, `N/A·NOT SOURCED`, or an open term (which falls through, as row 4a states); a gap the run meets under the deciding set (`N/A·NOTOOL`, `N/A·NOTFOUND`) stays that set's gap, at a leaf and so for a group; (b) also a run-time typed gap, so the next rank decides what the higher one could not compute this run (at a leaf, and so for the group it sits in); (c) per block, the group test then per block. (ii) **How ethical and exclusion sets join:** (a) as overlays (`binding: overlay`, `OVERLAYS:`: the `framework: ethical` sets, `usccb-sri` and `gpfg-ethics`), never in the policy, applied after the whole expression's status, one set's included (§3.7); (b) ranked like any set, a leaf placeable in any rank or group, so a higher religious set's B7 decides and the ethical set only prints a `DIFFERS` line; (c) per set, the operator choosing at setup. (iii) **The unit that falls through:** (a) the field: B4b's comparator and its formula for net liquid assets, each B6 field, each B7 activity entry and each B9 rule on its own; (b) the whole block: one defined field makes the higher set decide all of it, and a group has a value for a block when any member defines a field of it, each member that states the block applying it whole (its open fields by its own interims), a member silent on the whole block getting none; (c) ratio blocks whole, list blocks per field. (iv) **Two or more failing leads on a held name** (under `all`, and wherever a group's members are leads, at any depth; a flat waterfall has one lead, so it never arises there): (a) each one's completed B6 printed with its sets, and the ticket follows the one requiring the earlier sale, with §3.7's two B6 field rules (a field taken from a group's two readings takes the earlier sale and the larger amount owed; a B6 field with no source owes nothing under it, printed); (b) each printed, and the operator chooses, as 4b does for purification. (v) **What a member of a group does about a field it is silent on while a sibling has a value:** (a) an absent field gets no test there (the group has spoken), while an open or not-sourced term still falls through below the group, else its own interim; (b) every member fills every gap from below, as if it stood alone at the group's rank; (c) an open term is decided by the member's own interim whenever a sibling has a value. (vi) **How a lower-ranked set's entry and stay thresholds combine with a lead's own threshold** (the case: `EX-CO10`, leads `fcna` and `dic-screen` above `msci-islamic-m`, whose 30.00% entry and 33.33% stay thresholds the flat rules did not place): (a) a ratio test's threshold, entry and exit thresholds are one unit, so a lead with a threshold of its own takes no entry or exit threshold from below; (b) they fall through as fields of their own, the stricter of the lead's threshold and the lower set's entry threshold binding at entry, the lead's own for a held name (for a lead with none, the threshold that fell through to it); (c) both apply, a name passing only if it passes each; (d) the operator's choice among (a)-(c) at setup, (a) shown first | **Chosen: (i)(a), (iii)(a), (iv)(a) and (v)(a); (vi)(d) and (ii)(c), each the operator's answer at setup, (a) shown first.** (vi): when the policy ranks a set with entry and exit thresholds below another (`msci-islamic-m`'s 30.00% entry and 33.33% stay), setup asks how they combine with the lead's, for a lead with a threshold of its own and for a lead without one (where fall-through would bring in the lower set's); it shows (vi)(a), (b) and (c) on the `EX-CO10` example, (a) first, then on `EX-CO10c`, where they differ, writes the answer on the policy line (`thresholds: unit \| separate \| both`) and prints it in every report header (§3.7, §6.2). (ii): an ethical set joins as an overlay unless the operator ranks it in the policy at setup, and setup shows what the ranking does (a higher set's B7 then decides, and the ethical set prints a `DIFFERS` line) (§3.7, §6.2). Why these, and why (a) is shown first at (vi) and (ii). (vi) is the operator's answer because no set's text says how its entry and stay thresholds combine with another set's: each of (a)-(c) is a reading of the ranking, not a rule of either set, so it is asked once, written on the policy line and printed in every report header, and each verdict says which reading it rests on. (a) is shown first because it never lets a lower rank's threshold reach a lead that has its own, and a lead with none takes one set's whole test. What setup says about the other two: under (vi)(b), a lower rank's stricter entry threshold binds at entry on a test the lead decides, and for a lead with none the threshold and the entry threshold can come from different sets below; under (vi)(c), every lower rank's thresholds bind as well, so a held name the lead keeps can fail on a lower rank's stay threshold (`EX-CO10c`, [design/criteria-detail.md §7](design/criteria-detail.md#ex-co10c-the-three-thresholds-answers-differ-new)). Under (i)(b), which set decides would change with what one run could fetch, so the same company could pass one week and fail the next with nothing about it changed; (a) keeps the ranking a statement about the sets, and a gap stays hold, never add. Under (ii)(b), "no defence" under a DIC-first ranking becomes a note, which `binding: exclusion` (row 14c's option (a)) exists to stop; (c)'s cost, a question per ethical set, is paid only where an ethical set is chosen beside a screening set (§6.2). Under (iii)(b), FCNA ranked first would decide no market-value ratio, since its window is open (`FCNA-Q1`), and a conventional insurer would pass under `dic-screen > fcna` because DIC's list does not name insurance (§3.7's `EX-CO7`); (a) is how inheritance (§3.6) and 4c already work. (iv)(a) is the caution `all` is chosen for; (b) leaves a failing held name with no ticket until the operator answers. Under (v)(b), a lower rank's version of a test would bind on a field a higher-ranked set in the group already decides, which is what a waterfall exists to stop: on a conflict, the higher rank decides; (v)(c) applies, inside a group, a reading row 4a does not take (below); (v)(a) keeps both of row 4a's rules at every depth: the higher rank decides a conflict, and an open term falls through. Every test only a lower rank has still binds under every option (MSCI's receivables test under a DIC-first ranking, §3.7). Row 4a does not take the reading that a set's own interim decides its open term: under row 4a an open term falls through. Changing that would change row 4a. |
| 4e | **A disposal rule's details (NEW, row 4b).** A disposal rule (B5 with `label: disposal`, §3.1) needs a value for each of its fields before an amount can be printed; on a fund held, the attributable share is read from the fund's holdings file (§3.7). *Example:* the operator holds `EX-ETF1` and opts in `ethics-defence` with a disposal rule. The holdings file dated 2026-06-30 puts `EX-ETH1` at 3.2% and `EX-ETH6` at 1.1%, both failing the set in the fork's screen ledger, and 18.0% of the weight unscreened; a $150.00 distribution on 2026-07-01 gives `DISPOSAL (ethics-defence), estimate $150.00 × 4.3% = $6.45`, "at least $6.45: 18.0% of the fund's weight not screened" | (i) **Which profit:** (a) distributions only; (b) realised gains only; (c) both, with losses either counted as zero per sale or netted within the year. (ii) **Which holdings date:** (a) the latest file the fork holds dated on or before the event (the distribution's pay date, or the sale date); (b) the file at the end of the holder's period; (c) an average of the files over the holding period. (iii) **Which companies:** (a) those the set excludes, evaluated on every constituent; (b) only those the operator names; (c) the operator's names, plus any constituent the fork's screen ledger already fails under the set, the rest printed as unscreened weight. (iv) **Attribution:** `whole_company` or `activity_share` (§3.1). (v) **The label:** `DISPOSAL (<set-id>), estimate` outside a religious set and `PURIFICATION (<set-id>)` inside one, the ledger file keeping its neutral name `adjustment.md`. (vi) **What the tool does with the amount:** computes and prints it, and books it to `adjustment.md` through Lane 2. (vii) **A company held directly under a disposal rule** (share 1, or its `a_c`, §3.7): (a) each distribution received while the rule names it, and the whole realised gain of a lot sold while named; (b) only the gain since the rule began naming it, which needs a price on that date | **Chosen: each sub-point at the value below; the amount is an estimate.** **(i)(c), each realised gain floored at zero:** a disposal gives away profit, and realised gains are profit; an operator can narrow it to (a), as DIC does for its own B5; a religious set keeps its own base, which this sub-point never overrides. **(ii)(a), with `max_age_days: 31`:** a monthly snapshot covers it and it ties the share to the event; past 31 days the line is `NOT YET COMPUTABLE — holdings file <d> is <n> days before the event`, never a stale figure printed as current; (c) needs a daily archive no rule requires. **(iii)(c):** it needs no new screening of hundreds of constituents and says what it did not screen ("at least …"); (a) is offered to a fork willing to pay for it. **(iv) `whole_company`;** `activity_share` needs a sourced revenue share per constituent. **(v) as stated,** enforced by `b5_label_matches_framework`: "purification" is a religious term, so a non-religious set's B5 carries `label: disposal`. **(vi) computes, prints and books to `adjustment.md` (Lane 2) as an estimate line (§3.7), and never pays:** no module initiates a payment, names a recipient or holds money. **(vii)(a):** it is computable from the ledger alone, with no price series (no price module reads a source yet, 10b-ii); (b) is offered once one does. **The line is an estimate:** a disposal line, as far as the tool can compute, prints as `DISPOSAL (<set-id>), estimate`, with what it could not compute beside it, and is booked to `adjustment.md` as an estimate line, which no total, ticket or report counts as owed; a `PURIFICATION` line under a religious set keeps its own wording (§3.7). |
| 5a | Which set packages ship at launch, beyond DIC, FCNA and AAOIFI | (i) §3.2's fourth column: `psx-meezan`, labelled a T3 source of DIC's hierarchy; wait for an institution's own published screen; or drop it. (ii) the index methodologies (MSCI, S&P, DJIM), **NEW, beyond the sets of §3.2 and the secular set**, quoted and linked, never redistributed. (iii) the secular set: GPFG categories only; a user-authored path only; both | **Chosen: every published set read in full from its current edition ships, `psx-meezan`, the three index methodologies and the GPFG guidelines among them; 47 screening sets, all enableable at launch.** (i) `psx-meezan` ships, labelled a T3 source of DIC's hierarchy (§3.2), its B1 < 33% from PSX's November 2026 re-composition; an institution's own published screen is added once found and read in full, through 5c: the search before launch found Deoband's own Darul Ifta, which ships as `darulifta-deoband` (§3.2). (ii) MSCI, S&P and DJIM all ship, DJIM with a set id, `djim`, each read in full from an edition shown current (S&P Shariah's and DJIM's November 2026 texts; MSCI's December 2025 text, served as the latest by the publisher's own methodology picker), each enableable. (iii) both: `gpfg-ethics` ships complete (its product criteria with the coal thresholds, its conduct criteria through Norges Bank's list, `publisher_state: revocations-only`); the user-authored path is tested (`onboard-vale`). **The quality rule:** a set ships only complete, read in full from its current edition; a set not so read is a 5c candidate, never a shipped package, and `status: active` is the only manifest status `module_check.py` accepts (§3.3, §2.2). Other published Islamic screens are added where their full current text was read: `ftse-yasaar`, `ftse-idealratings`, `fr-idealratings`, `sc-malaysia-sac`, `dfm-shares` and `ojk-des` (§3.3); `dsn-mui-135` is recorded inside `ojk-des`, and `secp-sgr`, the regulator's notified levels, ships (§3.3). The search before launch (5c (iii)) ran on 2026-11-15 and read thirty-four sets in full, all of which ship ([design/more-sets.md](design/more-sets.md)); the candidates still unread are row 5c's. The ethical options are row 14. **Kosher** is not a launch package: no published, complete screen was found for either reading (no published numeric Jewish investment screen was reached; the OU's species rules give no investment threshold; [design/ethics-sets.md §3](design/ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a)); an operator who wants one writes it through the user-authored path (§3.3a, row 14e). |
| 5b | Where the world-only rulings (P3, P4) ship | (a) their own set `topic-rulings`, `authority: template`, layered on `dic-screen` and shown as the template's ruling (§3.6); (b) inside the DIC-named set, as a `dic-screen` edition | **Chosen: (a), refined.** They are not DIC's texts: inside its set they would read as DIC's own, which §3.6's authority rule and gate 8 refuse. A world-only ruling whose content a set's own text states is carried in that set's package, cited to that text (`dfm-shares` carries its own lease rules, §3.6); a ruling no set states stays in `topic-rulings` (`authority: template`). |
| 5c | **The candidate sets not yet read (NEW, row 5a).** Row 5a ships a set only once its full current text is read (§3.3's quality rule). `ojk-des` and `fr-idealratings` ship (§3.3); `dsn-mui-135` is recorded as `ojk-des`'s religious basis, not a set of its own, and `secp-sgr` ships (§3.3); where to search next is part of the row. *Example:* on 2026-03-10 Pakistan's regulator approved a second, independent screening process ([SECP, 2026-03-10][secp-pr-0310] F), which screens on *"the latest available financial information"* and publishes quarterly; its posted 2024 criteria have been read, but not the method SECP approved | (i) **The candidates:** an institution's own published screen for §3.2's fourth column (searched for on 2026-11-14 and not found: Darul Ifta Birmingham's two answers state no screen of their own, §3.2); the second SECP-approved screening process, Al-Hilal Shariah Advisors' (`alhilal-sa`): its posted December 2024 criteria read in full ([Al-Hilal, Dec 2024][ahsa-2024-12] F), on the regulator's notified levels (`secp-sgr`) with its own purification rule; the methodology SECP approved on 2026-03-10, with its continuity and relaxation rules, is not posted, so it stays a candidate. For each: (a) a candidate, added when its full current text is read, through §5's set row; (b) dropped. (No option ships a set unread: `module_check.py` accepts only `status: active`, §3.3's quality rule.) (ii) **Whether the catalogue has a size limit:** (a) none: every set read in full from its current edition ships (47 at launch, all enableable); (b) a fixed limit, the sets beyond it held back as candidates (which ones, chosen with this row). (iii) **Where to look next:** other index publishers' Shariah series and the Gulf exchanges other than Dubai's, not yet searched, and scholarly institutions' own published screens, the fourth column's included | **Chosen: (i)(a) for both; (ii)(a), no limit; (iii) searched before launch, every find read in full shipping as a set.** Before launch the search runs (other index publishers' Shariah series, the Gulf exchanges other than Dubai's, scholarly institutions' own published screens, the fourth column's included, and the second SECP-approved process), and every find whose full current text is read ships as a set; one that cannot be read in full stays a candidate (§3.3; §8.3 step 11). A candidate whose text has not been read has no values to ship. (ii)(a) holds every set read in full; a limit would hold back published screens read in full from their current editions, though every set is opt-in. STOXX's Islamic indices are not a candidate: their publisher decommissioned them in June 2016 ([STOXX][stoxx-guide] F). PSX's debt limit and OJK's phased debt limit are cited to the regulators' own texts (§3.2, §3.3). **Run:** the search ran on 2026-11-15, each find read from its publisher's own pages (pages that render only in a browser included): thirty-four sets were read in full and all thirty-four ship, so forty-seven are held ([design/more-sets.md](design/more-sets.md)); the fourth column's institution screen was found: Deoband's own Darul Ifta ships as `darulifta-deoband`, and Banuri Town's stays a candidate (`banuri-darulifta`); six stay candidates, `alhilal-sa` (the second SECP-approved process) among them; two finds were not reached; thirteen texts read are recorded as not sets (criteria-detail §3). |
| 5d | **How a set is shown current, and a newer edition after launch (NEW, row 5a).** §3.3's quality rule ships a set only from its current edition, shown by a read: the text served at the publisher's own link that names no edition, or the publisher's list of editions read and showing none later. It leaves two points: a text not issued in editions, and a shipped package whose publisher is seen to have a later edition. *Example:* OJK's POJK 8/2025 changes only by a later instrument that amends or repeals it, so there is no list of its editions to read; and a methodology's publisher may issue a new edition a year after launch | (i) **A text not issued in editions** (a regulation and its implementing rule): (a) current while a dated read of its issuer's own page for it shows it in force and names no instrument amending or repealing it; (b) current only once a read of the issuer's list of instruments shows none amending it; (c) no such clause: the text is held to the edition test, so `ojk-des` is a 5c candidate. (ii) **A newer edition reported but not read, after launch:** (a) the package keeps its pinned version for every fork that pinned it, prints `newer edition reported, not read (<date seen>)` on each verdict line under it, and is offered to no new setup until the new edition is read in full and ships as a new version; (b) the package is disabled in every fork until then; (c) nothing changes until a `new-info` PR reads it; (d) two versions of a set at most: a newer edition, read in full, ships as a new version beside the previous one, new setups and the default take the newer, a pinned fork keeps its version and is offered the move, and a third edition takes the oldest out of central | **Chosen: (i)(a); (ii)(d), two versions of a set at most.** A newer edition, or an instrument that amends or replaces a regulation, is read in full and ships as a new version whose `edition` names it exactly (version, edition date, instrument number). Central holds the newer version and the one before it; new setups and the default take the newer; a fork pinned to the older keeps it and is offered the move. When a third edition ships, the oldest of the three leaves central. Until a newer edition is read, (ii)(a) applies: the package keeps its pinned version, prints `newer edition reported, not read (<date seen>)` on each verdict line under it, and is offered to no new setup (§3.3). A fork still pinned to a version central has removed is open row 5d (iii) (§7.2). Why (i)(a), and (ii)(a) until a newer edition is read: (i)(a) checks an instrument on its issuer's own page, as the rule's first half checks a dated text at the publisher's own link; (b) is stricter, and OJK's capital-market regulation listing served only its site navigation to the fetcher on 2026-11-15, so under (b) `ojk-des` waits; (c) would hold back a regulation read in full and in force. Under (i)(a) `ojk-des` is current: OJK's own pages for POJK 8/2025 and PADK 40/PADK.04/2025, read 2026-11-15, give each in force (from 2025-04-25 and 2025-12-11) and name no instrument amending or repealing it ([OJK, POJK 8/2025 page][ojk-page], [OJK, PADK 40 page][ojk-padk40-page] F). A UN report is issued in successive editions under a standing mandate, so (i) does not cover it, and `bds-ohchr` stays under the edition test, which a read of OHCHR's own list of its editions meets (§3.3a). (ii)(a) keeps a pinned fork's verdicts reproducible while telling it, on every line, that the publisher has moved; (b) changes a fork's verdicts with no read; (c) hides a known change. (d) keeps the newer and the previous version side by side, so a pinned fork's verdicts stay reproducible while new setups get the newer, and the catalogue holds no more than two versions of one set. |
| 6a | What a tradebook holds (§1.3) | (a) a playbook: which lenses run, the rules a buy ticket must meet, which triggers to watch; (b) curated reading on investing; (c) both | **Chosen: (c).** A tradebook holds a playbook (which lenses run and in what order, entry and exit rules, the triggers to watch, sizing, and the buy ticket's rules, 6b's investment case included) and curated reading on investing. The reading is held by reference (title, author, link, edition, and what it informs), never as copied text (§1.3, §2.2's schema, §8.3 step 10). |
| 6b | Whether a buy ticket needs the investment case `LESSONS.md` §43 states (why the business compounds, evidence the edge is real, valuation against growth, the next dated test, a kill condition, why it beats the core holding or waiting) | (a) required on every buy or add ticket, as a rule in the Q and X prompts; (b) on X only, whose X6 and X8 already ask for part of it; (c) no rule | **Chosen: (a), required by default; off is an operator setting.** The investment case is required on every buy or add ticket by default, as a rule in the Q and X prompts through `ab-test`. The operator can turn it off at setup (`INVESTMENT CASE: off` in `INPUTS/portfolio.md` § Constraints › Standing policy, asked in Group D), and a ticket made with it off says so on the ticket (§1.3, §6.1, §6.3, §8.3 step 10). Passing the screen means a name may be bought, not that it should be (`LESSONS.md` §43); no shipped prompt requires the whole case yet, so a Q ticket can rest on fit alone. |
| 7 | What central research holds about real companies, and what the release bar for content requires | real companies only as fixtures (P5) and world-only research (`acm_discovery`'s rows included, §8.1), or none; or sourced facts on each company central researches, with verdicts computed in each fork. The release bar: a count of test companies, rulings and research pieces | **Chosen: sourced facts on each company central researches, plus set-scoped findings kept apart from them; never a verdict of central's own,** as §4.1 states. A set-scoped finding is one company's reading under one named set (`<set-id>@<version>`): that set's tests with sourced values, its verdict under that set, and reasoning limited to that set's own tests and sourced facts, with a sourced case for and against buying, dated; never a holding, position, size, the contributor's other criteria, a multi-set or book-relative judgement, run dates or the fork's identity (§5). Its verdict is scoped to its set, so findings under different sets coexist and never conflict, and a fork reads one and never adopts it (§1.6). The fields that hold that content, the recomputation of its verdict by code at export and at gate 7, and what its PR reveals are row 8c's, chosen (i)(a), (ii)(a) and (iii)(b), as §4.1, §4.2, §4.3 and §5 are written; a superseded finding is kept with its date (row 11a-ii, (iii)(a)). Each fork computes verdicts with its own opted-in sets (§3.7) and exports none, except inside a set-scoped finding written for central under one set, which code recomputes and which carries nothing of the fork's book (§4.2 step 4); P5's real-company fixtures stay fixtures (named in public as test material, not as passing a screen). Under row 8 (b), central's company research is the per-company content of domain-level maps, whose company lists come from public registrant lists; it never comes from a fork's own records (§4.1). The release bar is §8.3 step 11's, chosen. Knock-ons: §1.1's news-digest row, §4.1-§4.3, §5, §8.1-§8.3, and row 8. |
| 8 | Knowledge-map data: what may leave a fork, and what central holds | (a) nothing; (b) domain-level maps, world-only, through the NEW export schema, per-company records never; (c) per-company records too, through the same schema | **Chosen: (b).** Domain-level maps leave a fork, world-only, through the export schema, their companies from a public registrant list; per-company records never leave a fork. (b) governs a fork's own records (holdings, watchlist, sizing, decisions, run history); a set-scoped finding (row 7) is written for central, world-only by construction, and leaves only through its own schema (`finding_check.py`, §4.2 step 4), whose details are row 8c's, chosen (i)(a), (ii)(a) and (iii)(b). Central's company research (row 7) is the per-company content of those domain maps. No clause of the design exports a per-company record (§1.1, §4.1, §4.2 steps 4 and 7, §4.3 gates 1, 7 and 8, §5's shared-research row, §8.1, §8.3 step 8, row 13g). 8a and 8b, which asked about per-company exports, are closed (§7.1; §7.2 keeps their ids). Two limits remain, stated where they bind: a new domain map whose registrant list names a company the contributor holds or watches is stopped by their own sweep (§4.2 step 7); and which of a map's companies carry facts can still say what its contributor looked into, which the cold reader (gate 4) reads for. No code checks the contribute-back rule (row 2), so nothing blocks a fork that sends nothing. The scripts port either way (P2). |
| 8a | **Closed by row 8 (b).** **Sender and dates of a company record (NEW).** A public PR shows who opened it, and every fact carries its date | (a) accept it: `/contribute` (§4.2) says before the export that the PR names their account and dates the research, and asks for a yes; (b) the maintainer re-fetches each fact at merge, commits the record under central's own identity and coarsens each `as_of` to the filing period (a price fact is re-fetched at merge or dropped); the PR itself stays public, so this hides the link from the record, not from the PR; (c) a private submission path that never opens a public PR (NEW, not designed); (d) no per-company export for that contributor (row 8 (b)) | **Closed by row 8 (b):** per-company records never leave a fork, so there is no per-company export for this row to govern. Its recommended default, had a per-company export existed: **(a), with (b) as the merge step.** No designed mechanism hides a public PR's author, so the export has to say so plainly; (b) keeps central's records from dating anyone's interest. (c) would need a channel outside GitHub that this design has not drawn. |
| 8b | **Closed by row 8 (b).** **May a contributor export a record on a company they hold or watch?** (NEW, from §4.2 step 7.) Step 7 sweeps the export with the contributor's own patterns, which name what they hold and watch, and keeps no exemption for a file central lacks. *Example:* a contributor who holds `EX-AAA` researches it; under (a) that record never leaves the fork, though one on `EX-BBB`, which they do not hold, can | (a) a **new** record on a held or watched company is never exported by that contributor; an edit to a record central already holds passes only under an `[exempt]` line for that upstream file; (b) exportable after a delay, or only through 8a (b)'s maintainer re-fetch; (c) other | **Closed by row 8 (b):** per-company records never leave a fork, so there is no per-company export for this row to govern. Its recommended default, had a per-company export existed: **(a).** It is how "never tied to anyone's holdings" (row 7) reaches the export. It limits row 7's research on every researched company: central then lacks a record on any company only its holders researched, until someone else does. (b) narrows that gap at the cost of a dated link. |
| 8c | **A set-scoped finding: its schema and privacy floor (NEW, rows 7, 8 and 11a).** Row 7 lets a contributor publish to central one company's reading under one named set. A public PR shows who opened it, and a finding's dates say when they looked: the concern of the closed 8a, back for this one kind. *Example:* a contributor sends `EX-CO3` under `dic-screen@0.1.0`, `PASS`, with its sourced values and two lines each for and against buying; the PR shows their handle beside `EX-CO3` and `dic-screen` | (i) **The schema** (`findings/<set-id>@<version>/<company-key>/<as_of>.json`, one file per finding, checked by NEW `finding_check.py`; a newer finding on the same company and set version is a new file and the one it supersedes stays, the latest `as_of` being current (11a-ii (iii)(a)); a second file with the same `as_of` is refused, and a correction to a merged finding is an edit of its file through a `new-info` PR): (a) `company` (a company central's domain maps already hold, by its map key), `set` (`<set-id>@<version>`, one only), `tests` (each block of that set: value, comparator and threshold with its E-line, URL, verbatim quote and `as_of`, or the set's own `—`, `N/A·NOT SOURCED` or open term), `verdict` (that set's status, recomputed by `criteria/evaluate.py` from `tests`, refused on a mismatch), `reasoning` (at most 150 words, each sentence citing a test or a sourced fact), `case_for` and `case_against` (at most three sourced lines each), `as_of` (the latest filing it rests on); refused: any other field, a second set, a holding, position, size or weight, the contributor's other criteria, book-relative words, a run id or run date, anything naming the fork; (b) (a) without `case_for` and `case_against` (facts and verdict only); (c) free text under a heading per set. (ii) **The privacy floor:** (a) dates are the filings' and the set edition's only, never the run's; `/contribute` says before the export that the PR will show the contributor's handle with that company and that set, and asks a yes; a company the contributor's own patterns name (held or watched) is stopped by their sweep with no exemption, as for a new domain map, whether the finding is new or supersedes one (§4.2 steps 5 and 7: the clean clone keeps no `[exempt]` line under `findings/`); (b) (a), but a held or watched company allowed under an `[exempt]` line the contributor writes for that finding's file, which step 5 would then keep; (c) the maintainer re-commits each merged finding under central's identity (hiding the link in the record, not in the PR); (d) a private submission path that opens no public PR (NEW, not designed). (iii) **A set-version bump** (NEW): (a) a track is per version: findings stay under the old version's path, and a fork pinned to the new version reads `N/A·NOFINDING` for each name until a finding is contributed under it; (b) the bump's `new-info` PR also carries, as a new file under the new version, each finding whose own values decide every block of the new version and whose verdict `finding_check.py` recomputes unchanged under it; the rest stay under the old version only | **Chosen: (i)(a), (ii)(a) and (iii)(b).** (i)(a) keeps a finding narrow by construction: the schema has no field for what row 7 excludes, and code, not a reader, recomputes the verdict, so findings under different sets cannot conflict. (b) drops the case for and against, so `quick`'s reading pass (§1.6, row 13b) would have only facts and a verdict to reason over and could give no reasons to buy or not; (c) leaves code nothing to recompute. Rows 7, §4.1 and §5 state the finding's content as chosen here. (ii)(a) is the floor row 8 (b) already sets for a new domain map; its cost is that central lacks findings on companies only their holders looked at, until someone else does. (b) trades that gap for a dated link between a handle and a holding; (c) hides nothing a public PR shows; (d) needs a channel outside GitHub that this design has not drawn. The set field still says which set a contributor screens by, which (ii)(a)'s yes covers. (iii)(b) keeps a track through a bump for every name the bump does not move, code deciding which, and a carried finding's reasoning was written for the same verdict; (a) would empty the track at every bump. |
| 9a | Port order beyond the decided ports | three items, by role: (i) a theme list, themes only; (ii) a graph check for the knowledge map; (iii) a run-audit counter; each in that order, or not ported | **Chosen: (i), then (ii), then (iii)**, each through §8.2 (§8.1, §8.3 step 8b). The theme list is the first shared research central holds. Any further port is an ordinary PR: it passes §8.2 and the leak gates and is merged under 12a. |
| 9b | How far P1 reaches | whether P1's research ports include three more scripts (the events, activity-lookup and kill-test ports): (a) all three, with P2 and P3 meaning port rather than stay put; (b) none, each a separate row; (c) per script | **Chosen: (a), widened.** The three ports are planned (§1.1, §1.3, §8.1, §8.3 step 7), and so is every script or skill that can meet §8.2 (no private names, paths or data; world-only, tested, leak-gated); §8.1 lists them by role, with the rule for what is not ported. |
| 9c | The bar the verifier eval must meet (P6) | (a) at least 12 invented cases across SURVIVES, FALLS and UNRESOLVED, a rubric, a deterministic scorer, a saved baseline, two or more mutants caught, a cold read of the case set; (b) the house minimum (fixed cases, rubric, scorer, baseline, one caught mutant); (c) a bar the maintainer sets | **Chosen: two gates.** Every change to the verifier eval must meet (b), the house minimum; release requires (a), the full bar (12+ invented cases across SURVIVES, FALLS and UNRESOLVED, two caught mutants, a cold read of the case set) (§8.1, §8.3 step 9). Release needs the full bar because with one verdict class or one mutant, a verifier that always gives the same answer passes. |
| 10a | Central kinds that are not new integrations (§5) | (i) kinds for parts that already run: `engine` (Claude Code), `knowledge-map` and `research-workflow` (a multi-agent research script such as the coverage worker; P2's ports), the five output kinds and `onboarding`; (ii) reserved kinds with a published item schema and no module: `analyst`, `social`; (iii) every kind not running today starts in a fork, schema included | **Chosen: (i) and (ii).** Kinds for the wrapped existing parts; a wrap adds no new integration. The reserved `analyst` and `social` schemas give the first fork to build either a shared contract to build to. Every adapter still starts in a fork (§5's `fork_first`). |
| 10b | The month-end price series the valuation port needs for the 36-month window (no public script makes one) | (a) a clean-room NEW module of the `prices` kind: a generic month-end series with split handling ("clean-room": written fresh from public documentation, no code copied from the source system); (b) port it without the averaged window, each fork supplying closes | **Chosen: (a)**, `input.prices-monthly` (§1.1, §8.1, §8.3 step 3b). (b) leaves no central tool for the 36-month window DIC, MSCI and S&P need. Its source is row 10b-ii, chosen (c) then (a): the module and the averaged windows run on fixtures (`N/A·NOT SOURCED`: no public price source is fetched yet) until one public source's terms are read. |
| 10b-ii | **Which price source the module reads (NEW)** | (a) one public source, chosen after its terms of use are read and cited (F); (b) the operator's own source, named at setup, its terms the operator's to accept; (c) fixtures only until (a) is done | **Chosen: (c) now, then (a).** No source's terms were fetched, so naming one here would be unsourced; until then `quick`'s market-value tests stay `N/A·NOTOOL` (§1.6). |
| 10c | **What a notification message may say** (today the brief's issue carries the whole brief; §1.4's channels extend the rule). The weekly brief lists what the operator holds and owes. The message that says it is ready can say only "a brief is ready" with a link; a short count such as "3 things need you, earliest by 18 Nov", with no names or amounts; or the whole brief. *Example:* on a phone's lock screen, the count version shows "Weekly brief — 3 things need you", never "Sell 50 EX-DDD" | (a) `summary` on the issue by default, `full` opt-in, a ceiling per channel (§1.4), and the same rule for the scope-violation issue; (b) the full brief, as today; (c) `link-only` everywhere; (d) (a) with every ceiling at `summary`, so `full` and `full_ack` disappear and the issue is the only place the full text lives | **Chosen: (a).** GitHub sends the issue body on by email and to the app, so a full body carries holdings and amounts out of the repo; (c) drops the dates the operator acts on; the scope-violation issue is included because its path list can name an instrument (`RUN_X-<INSTRUMENT>-<date>`); (d) is the choice if holdings must never leave GitHub. |
| 11a | Evidence bars: what central CI re-checks (P7), and whether a one-chat (R1) pass is usable | CI (deterministic, no model): (i) citations only: each URL re-fetched and its quote found; (ii) numbers too: every `⟨CALC⟩` recomputed from its cited operands and each figure found in its quote. The strict bar's `adversarial-verifier` re-derivation uses a model, so it is a step of the maintainer's review (gate 8, §4.3), never CI. R1: (i) never usable, never Lane 2, never promoted (reused as evidence in a later run); (ii) promotable once code re-verifies every figure (§2.4); (iii) usable as is | **Chosen: citations only in CI; the re-derivation is gate 8, the maintainer's review step,** and moving it to the contributor is FUTURE, not designed (§5, §8.3 step 13). R1: (i), never usable. Central has no decision PRs to re-trace; a pasted price cannot be re-verified. NEW: the `new-info` PR kind, by which corrections and new sources enter central, its citations re-checked by CI and its claims re-derived at gate 8; the FUTURE hand-off attaches to it (§5). Its details are row 11a-ii's, all (a), and it keeps row 8 (b): it never carries a fork's own per-company records. The `new-info` PR also carries set-scoped findings (row 7, §5), through gates 7 and 8: CI re-fetches every citation and recomputes the finding's verdict by code, and gate 8 re-derives one value. Recomputing a verdict from the finding's own stated values is a schema check (8c (i)(a)), not (ii)'s re-derivation of a number from its sources, so (i), citations only, stands. |
| 11a-ii | **The `new-info` PR kind: its details (NEW, row 11a).** Row 11a keeps CI on citations only; corrections and new sources reach central through one PR kind, the `new-info` PR (§5); what it may carry and how it is checked are this row's. It must keep row 8 (b): it never carries a fork's own per-company records. *Example:* a set's publisher posts a new edition, or a filing restates a debt figure central holds in a domain map; the contributor opens a `new-info` PR with the new document's URL and the changed passage, CI re-fetches it, and the maintainer re-derives the changed number | (i) **What it may carry:** (a) new or corrected facts and citations on content central already holds (a set's text or edition, a ruling's source, a dead link replaced, a fact inside an existing domain map), each with URL, verbatim quote and `as_of`, never a new company in a map (a company enters only with its map's registrant list; a newer edition of that list, which can add or drop companies, is a new export of the map through the export schema, whose company-list check gates 1 and 7 run, never a `new-info` PR); (b) (a) plus brand-new research on a company central does not hold; (c) only set editions and rulings, no company facts. (ii) **How its claims are checked:** (a) CI re-fetches every citation (gate 7, exit 0) and the maintainer re-derives one claim (gate 8, the strict bar, SURVIVES required); (b) every claim re-derived; (c) citations only. (iii) **What happens to the fact it replaces:** (a) kept with its date and marked superseded by the new one, never deleted; (b) overwritten, git history the only record. (iv) **Who may open one:** (a) anyone, as a PR made through `/contribute`'s clean clone; (b) also an issue form, which the maintainer turns into the PR | **Chosen: (i)(a), (ii)(a), (iii)(a), (iv)(a).** (i)(b) is the per-company export row 8 (b) removed, under a new name; (i)(c) leaves central's company facts unable to take a correction. (ii)(a) is the strict bar row 12b already sets for shared research; (b) goes beyond it, and (c) drops the step row 11a keeps with the maintainer. (iii)(a) keeps a dated record of what central said when, which a verdict made in a fork may rest on. (iv)(b) moves the typing onto the maintainer. A fact on one company still says its contributor looked at it; the contributor's own sweep stops one naming a company they hold or watch unless an `[exempt]` line names that upstream file (§4.2 step 7). The FUTURE hand-off (the contributor runs the verifier and attaches its verdicts) attaches to this PR kind when it is designed (§8.3 step 13). The kind also carries set-scoped findings (row 7, §5): they are not (i)(b)'s brand-new research, since each names only a company central's maps already hold and passes 8c's schema; (iii)(a) also keeps a superseded finding with its date, as its own dated file beside the newer one (8c (i), §4.1). (iii)(a) covers facts and findings; a set's versions follow 5d (ii) instead: two at most, so a third edition takes the oldest out of central (§3.3, §5). |
| 11b | Add `INPUTS/standard.md` to the Lane 2 pattern (`lane2-guard.sh` and pre-push)? | add; leave it Lane 1 (runs never edit it, §C5) | **Chosen: add**, effective in each fork; central holds no filled `standard.md`, only the example (§3.6, §5, §8.3 step 3). A set-edition bump changes verdicts, so a human merges it. |
| 12a | Who merges | the maintainer merges everything; delegate technical merges, or a set's merges to that set's named maintainer, later | **Chosen: the maintainer merges every central PR**, the maintainer's own included once central CI (gate 7, §4.3) passes and a cold review has read them (§5). Delegation per layer starts once two graduated modules exist in it; then the rule that nobody merges their own change binds the maintainer too. Criteria authority and naming stay with central's maintainer. |
| 12b | How strict the contribution and graduation bar is | strict (an `adversarial-verifier` re-derivation at the maintainer's review, gate 8, not CI; a one-cycle attestation; a sponsor; OQ 12c's cases); standard (no re-derivation, no attestation); per layer | **Chosen: a bar for each layer, and one end-to-end check**: strict for shared research and criteria values, where an invented number does harm; standard for evaluation types and fixtures, which central CI's evals exercise. *Attestation:* the contributor states in one line that the module ran without failures in their own fork for one full cycle of its schedule (one week for a weekly module); the run reports stay in the fork, so this is their word, not evidence. *Sponsor:* a central maintainer who agrees to review the module and answer for it after merge (what a sponsor owes after merge is 12d). Beside the layer bars, NEW `scripts/e2e_check.py` runs one invented fork across every layer on fixtures and names the first layer whose output differs from its expected copy (none exists today; §5, §8.3 step 5b). |
| 12c | Which cases a graduating fork module must pass (§5) | (a) probe, wall, missing-capability, egress and no-schedule; (b) the kind's mutants only; (c) per kind | **Chosen: (a).** Each is a fork failure the mutants miss: an overstated probe, a wall reported as read, an ungranted capability, an undeclared host, a self-scheduled run. |
| 12d | **What a sponsor owes after merge (NEW).** §5's graduation condition (4) needs a sponsor, and nothing says what that means once the module is in central | (a) the sponsor answers its issues and fixes or disables it for a stated period (say, six months); (b) the sponsor only reviews at graduation, and afterwards the layer's maintainer owns it; (c) the maintainer's to set | **Chosen: (a), with six months as a starting figure, which a later change may revise.** No source gives a period, so six months is a starting figure, not a sourced value; it gives a graduated module someone who answers for it through at least two quarterly cycles. (b) leaves the layer's maintainer owning code they did not write; (c) leaves the row with nothing to accept. Who may sponsor is settled per module at graduation. |
| 13a | **How many profiles, and their names** (§1.6). A profile is a ready-made bundle of settings, so a newcomer picks one word instead of answering every setup question. *Example:* someone who wants five holdings checked picks `quick` and answers ten questions; it gives S's ratios and one capped reading of central's finding on each name, and passes an operating company only where such a finding re-verifies and, for a market-value test, a price module exists (§1.6, limits 2-3) | (a) three: `quick`, `standard`, `full`, plus `custom` for any changed one; (b) two: `minimal` and `full`; (c) four, adding a `research` profile (W, X, D, M, no tickets) | **Chosen: (a).** Two leaves no step between `quick`'s capped reading and the whole system, a large jump in cost; four adds a name before anyone has asked for it. The names are `quick`, `standard`, `full` and `custom`. |
| 13b | **What `quick` runs** (§1.6) | (a) the deterministic S job only, zero model tokens; (b) S plus the weekly brief (routine B), a model run; (c) S plus a model pass only for the blocks code cannot decide, four names per pass; (d) S, then one capped, high-reasoning reading pass on the operator's own engine over what central already holds for each name | **Chosen: (d).** `quick` keeps the S job as its numbers step (no model; `s_zero_model_calls` covers the S job only), then runs one reading pass on the operator's engine (§1.2's engines): no fetch or search tool, so no research; it reads each name's set-scoped finding under the chosen set (DIC's track by default, others as contributors add them), the facts it cites and the operator's own rows, and reasons over them at the engine's highest reasoning setting, under a token cap set from §6.3's measurement (`quick_token_cap`). Where central holds no finding, the name reads `N/A·NOFINDING` and `standard` is offered; `quick` runs no research pass itself. (a) leaves `quick` unable to say anything about what a company does; (c) is a research pass by another name. Knock-ons: §1.2's R0 row, §1.6, §6.1's Q9, §6.3, rows 13a, 13c, 13e, 13f, 13g, 13i, 13k, 13m and 13n, §8.3 step 5b. Every `quick` run's last report ends with an offer to load the latest data, listing the stale or missing findings, what a refresh gains and costs, and an approximate token figure (the research pass's measured tokens per name), and never starts the refresh itself; taking it up today means moving to `standard` (§1.6, §8.3 step 5b). |
| 13c | **Where `quick`'s scheduled screen runs.** Something has to start the S job each week, and a run never schedules itself. *Example:* the operator says "Mondays", and S runs from a Monday cron in their private fork | (a) a CI schedule in the operator's private fork (GitHub Actions `on: schedule`), set up by the operator at onboarding; (b) by hand only; (c) a cloud routine (a model run; S itself needs none, and only `quick`'s reading pass spends model tokens) | **Chosen: (a), with (b) always available, for S; the reading pass then runs where the operator's engine runs, after S's commit: by hand in a session, or headless on a key from the operator's own scheduler (§1.2 A); a scheduled cloud run of it on a plan would be a new routine entry, a contract change through `ab-test`, not designed here.** GitHub documents POSIX cron, run in UTC by default (an IANA time zone may be set), a 5-minute minimum interval, delays at the top of the hour, and that under high load *"some queued jobs may be dropped"* ([events][gh-events] F). Private-repo minutes come out of the account's allowance (GitHub Free: "$12 USD" of compute a month, [Actions billing][gh-billing] F); an S run's minutes are not measured yet. The runner has no pre-push hook, so `routine-scope-guard.yml` after the push is the net, with an `S` row (§8.3 step 5b); it is the first writer to `main` that is neither a routine nor a person. Who writes the workflow file is 13l; on a CI host `quick` lacks `git_hooks`, which its profile file requires and §1.2's enable rule checks, so (a) also needs 13c-ii (i), chosen with it. |
| 13c-ii | **`quick`'s `git_hooks` on a CI host (NEW).** `quick` requires `git_hooks`, §1.2 enables a module only when the run host has every capability it needs, and a CI runner has no pre-push hook. *Example:* the Monday S job fails its own capability check before it runs | (i) `quick`'s `requires` drops `git_hooks` when `jobs[].host` is `ci-schedule`, with `routine-scope-guard.yml` after the push named as its replacement wall; (ii) the S job runs by hand only, on a host with the hook; (iii) the CI job installs `scripts/git-hooks/pre-push` into its own clone before it pushes | **Chosen: (i).** The scope guard already ships and already catches a commit outside S's paths after the push. (iii) would restore the wall before the push, but whether the hook's checks work on a runner (it calls `gh` and reads the fork's patterns) is untested; it is the alternative once a probe shows they do. |
| 13d | **`standard`'s routines.** Each routine costs a model run every time it fires, so which are on decides most of the weekly cost. *Example:* X, the deep dive, wakes weekly but does nothing when its queue is empty | (a) W, B, X; D, M, Q off, one question each to turn on; (b) W and the weekly brief (routine B) only; (c) all six at a lower cadence | **Chosen: (a).** W and B are the weekly loop the README describes; X costs little when idle (to be measured: §6.3 measures X with its queue empty and with one queued row) and is where a verdict gets rebuilt. Lowering a cadence (c) changes what M's 37-day window and W's grading assume, a prompt change through `ab-test`. |
| 13e | **How the quick onboarding is run.** Setup is a Claude Code skill today, so even ten questions spend tokens and need Claude Code. *Example:* an operator with only Python and git runs `python3 scripts/quickstart.py` | (a) both `scripts/quickstart.py` (no model) and `/onboard quick`, both scored by `setup_check.py`; (b) `/onboard quick` only; (c) `quickstart.py` only | **Chosen: (a).** It is the only zero-token setup, and §1.5 already needs `setup_check.py` for setup with no Claude. The cost is a second implementation of ten questions; `setup_check.py` and the `quickstart-script` case keep the two from drifting. `quick`'s reading pass needs an engine; both paths ask which (Q9), and with none the pass is skipped and printed as not run. |
| 13f | **What `quick` may write.** A verdict that changes the screen ledger is a standing decision (Lane 2). *Example:* S finds an `EX-` holding whose debt now fails; under (a) the report says so and the operator edits the ledger; under (b) the job opens a PR | (a) Lane 1 only: the S report, its reading and one run-log row; (b) also a Lane 2 PR on `screen_ledger.md`; (c) nothing committed, the report printed only | **Chosen: (a).** A deterministic job opening decision PRs on its own needs the PR machinery `standard` has; a report the operator reads keeps `quick` to append-only files, and its reading pass is never a ticket or a ledger decision (§1.6). |
| 13g | **May `quick`'s verdict use central's findings to decide what code cannot?** Central holds sourced facts on companies (row 7), as the per-company content of domain-level maps (row 8 (b)), and set-scoped findings, which `quick`'s reading pass reads (§1.6); a finding's sourced value (a revenue segment, with its filing URL and quote) could fill B3 in the fork's own verdict, decided by code, if code re-checks the quote this run. *Example:* central's record says an `EX-` company's interest income is a stated 10-K line; `verify_citations.py` re-fetches the 10-K and finds the quote, exit 0 | (a) yes, for immutable documents only, each fact re-verified this run (exit 0) and tagged with its E-id, never `⟨LEDGER⟩`; (b) no: central's records and findings stay `leads_only` (a figure enters a run only once re-fetched), as §2.4 says of the knowledge map, and the reading pass only reports a finding's dated verdict; (c) wait for row 8 on what central holds: moot, since row 8 chose (b) | **Chosen: (a)**, since row 8 is (b): central holds per-company facts as the content of domain-level maps whose companies come from public registrant lists, never a fork's own records, and those facts are what (a) would read; a set-scoped finding carries exactly the sourced values (a) needs, each test with its E-line. It changes §2.4's rule that a figure from shared research is re-fetched before use: re-verification by code is a re-fetch, and choosing (a) adopts that reading. |
| 13h | **A model per routine, and whether a cheaper model needs an A/B test** (one row for two parts of the design that agree on the A/B: profiles, §1.6, and the API-key launcher, §1.2 A). `routines.json` has one `model` for all six routines; a smaller model could cost less but invent more. *Example:* a low-token operator moves B, or W, to a smaller model; on the illustrative arithmetic of [design/profiles.md §6](design/profiles.md#6-cost-on-an-api-key-illustrative-new-oq-13h-and-15), that cuts the cost per run by roughly 73% to 95%, depending on how many requests pass the smaller model's 100k-token price tier | (a) a NEW optional `model` per routine; each change goes through `ab-test` (canary caught, blind judges) before use, and each model that passes is listed with its `ab-test` record, so a low-token operator can pick from the list without running the test; (b) one model for all, as today; (c) the operator's free choice, logged in the run's `TOOLS` block; (d) per-routine models with no test | **Chosen: (a).** It is the main control on cost after the routine count, and the A/B is the guard §1.0's rule on prompt changes requires: a model change alters the output as much as a prompt edit does. The honesty gain from chunking (`LESSONS.md` §1) was measured on one model; a cheaper one is untested. Adopted, it binds plan users too. |
| 13i | **Whether a token rise blocks a change.** The token measurement re-runs on every prompt A/B; the question is what happens when a change costs more. *Example:* a W prompt edit wins its A/B and uses more tokens per run | (a) reported beside the A/B verdict, never blocking; (b) blocking above a threshold the maintainer sets; (c) reported, and blocking only for `quick`, whose S job claims zero and whose reading pass claims a cap | **Chosen: (c).** For `quick` both are promises: a model call in the S job fails `s_zero_model_calls`, and a reading plan over `budget.read_tokens` fails `quick_token_cap` (§1.6); for the others, quality is the bar and cost is information, and a threshold set before any baseline exists would be a guess. |
| 13j | **Spend caps: where they are asked, where required, what numbers, and where written** (one row for two parts of the design: profiles and the API-key launcher agree that no number ships, and differ on where the cap is written). Some hosts can stop a run at a dollar figure, so a runaway run cannot spend without limit. *Example:* an operator on an API key sets a per-run cap for W and a monthly cap, after setup runs one capped smoke run and shows "that run cost $1.12" | (a) asked wherever the host supports one, and on an API key a per-run **and** a monthly cap required (§1.2 A), both set after a measured smoke run; (b) shipped default numbers; (c) a monthly cap only; (d) no caps. Where written: (i) § Tooling `BUDGET:` (as profiles has it); (ii) § Environment `spend_caps:`, which the launcher reads (as the API-key launcher has it) | **Chosen: (a), written as (ii)**, with `BUDGET:` kept as the rough band §6.1 defines, which no code enforces; `spend_caps:` holds the dollar numbers the launcher refuses to exceed, and only it stops a run. `claude -p` has `--max-budget-usd`, and the Agent SDK's `maxBudgetUsd` / `max_budget_usd` counts a call's own spend ([headless][cc-headless], [cost tracking][cc-cost] F); for cloud scheduled tasks no per-run cap was found (`N/A·NOT SOURCED`), so subscription limits apply there. No public source says what a run costs a given book, so a shipped number would be unsourced, and a too-high one is a bill; a per-run cap without a month cap lets a schedule spend without end. |
| 13k | **The code-only tier's name and place.** §1.2's tiers all assumed a model; the S job, `quick`'s numbers step, needs a row for "code only" (`quick`'s profile itself sits at its reading pass's engine tier, §1.6). *Example:* R0, listed above R1 | (a) R0, a new row in the tier table; (b) no tier: the S job described outside the table | **Chosen: (a).** The table is where capabilities are matched to what a host can carry; a job with no row there would escape `module_check.py`'s tier check (§2.2's profile checks 2 and 3). |
| 13l | **Who writes a scheduled workflow file** (a conflict between two parts of the design, kept as two options). `quick`'s S job (13c), an API-key operator's runs (15c) and the no-brief alarm (16d) can each run from a GitHub Actions `schedule:`. *Example:* the operator says "Mondays"; the cron lands in `.github/workflows/` because setup wrote it, or because the operator committed the file setup printed | (a) setup writes it, with the operator present, at the quick onboarding's Q9 ([design/profiles.md §7](design/profiles.md#7-the-quick-onboarding-question-by-question-core-61)); (b) no Claude session writes one: `no-schedule.sh` refuses a `Write` or `Edit` that adds `schedule:` or `cron:` to `.github/workflows/*.yml`, and setup (and `/routines --local`) prints the file for the operator to commit ([design/runtimes.md §3](design/runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a), A.6); a template-shipped workflow (16d's alarm) is committed by a maintainer by hand | **Chosen: (b).** One rule with no setup exception, matching `no-schedule.sh`'s existing refusal of `crontab` and `launchctl` from any session: a session that can write a workflow cron can schedule a run. With it, `quickstart.py`, which is not a session, prints the file too, so both setup paths match; under (a), the new `no-schedule.sh` gap stays open for setup only. |
| 13m | **Whether `quick` may carry ethical bundles beside its one set** (a conflict between two parts of the design, kept as two options). The profiles design's `quick` file says `"max": 1` set ([design/profiles.md §4](design/profiles.md#4-the-profile-file)); the ethical-sets design has a `quick` profile offer the bundles. *Example:* DIC plus the `common-exclusions` bundle is two sets | (a) `quick` keeps one set, the ethical bundles offered from `standard` up (the profiles design); (b) `quick` offers the bundles, its limit becoming one religious or secular set plus any ethical sets, since an overlay needs no policy question (the ethical-sets design; 4d) | **Chosen: (a).** Under `quick` only a finding under the set reads what a company does (§1.6, limit 2), and no finding track exists yet for an ethical set, which is B7 and B11 only, so it would hold nearly every name until contributors add one. The one exception is a list set's membership match by legal name, LEI or ISIN, which code can do; for that in `quick`, (b) limited to list sets is the narrow form. |
| 13n | **What `quick` says at Q6 while no price module exists (NEW).** No set is pre-filled: the operator picks one, or none, and with none DIC applies (OQ 3). DIC's debt and interest-bearing tests divide by market cap, which `quick` cannot compute (limit 3); a set whose debt test is over total assets could be decided from the balance sheet today (for example `psx-meezan`'s < 33% from its November 2026 re-composition, `ftse-yasaar`'s < 33.333%, `sc-malaysia-sac`'s < 33% and `ojk-des`'s ≤ 45%, §3.2-§3.3). *Example:* under DIC a name's debt test reads `N/A·NOTOOL`; under a total-assets test it reads a ratio | (a) the catalogue only, the fallback to DIC said, knowing its market-cap tests stay `N/A`; (b) the catalogue, plus a printed note naming which sets have balance-sheet denominators `quick` can decide today, and that DIC, the fallback, does not; (c) (b), with one of those sets suggested first | **Chosen: (b).** Row 3 makes every set the operator's choice and DIC the fallback; the note tells the operator, before they choose, which tests will stay open and where a decidable one exists. (c) would put one set ahead of the others, which row 3 leaves to the operator. B3 and B7 come only from a finding under the chosen set (13g), so without one no name reaches `PASS` in `quick` (§1.6, limit 2). |
| 14a | **How an activity exclusion is stored** (§3.1). Two publishers can both "exclude tobacco" and still exclude different companies (one at 5% of revenue, one only a company whose "primary purpose" is tobacco). The question is whether the test is data. | (a) B7 gains a closed activity vocabulary and the fields `test`, `share`, `count`, `chain`, `entity_scope` (§3.1); (b) B7 stays prose and each set explains itself | **Chosen: (a).** It is §3.1's own principle ("a block fixes how a thing is measured") applied to B7; with (b) two sets' "tobacco" lines cannot be compared or tested. |
| 14b | **Which ethical packages ship at launch** (§3.3a). A package is a ready-made set a user can switch on. *Example:* "Catholic investing guidelines" ready to use, or a blank "no defence" form the user fills in | (i) publisher sets: `usccb-sri@0.1.0` (`edition: 2021-11`, shown current), `msci-screened@0.1.0` (`edition: 2026-02`, shown current; a candidate while four of its screens and its unrated rule rest on MSCI's own assessments and its GHG step on its parent index, §3.3a) and the existing `gpfg-ethics`; (ii) the scaffolds `ethics-banking`, `ethics-defence`, `ethics-insurance`, `ethics-sfr` and `ethics-weapons`, and the common-concerns pack (no kosher scaffold: row 14e); (iii) the BDS list sets (14g); any subset | **Chosen: (ii) now, and of (i) `gpfg-ethics` and `usccb-sri` now, `msci-screened` once each of its MSCI-assessed screens has a source a fork can read and its GHG step a way to be measured (or a published constituent list that carries it); (iii) none (14g).** USCCB's text was read in full and states its tests. Its PDF's link names its edition and its guidelines pages answered 403 (2026-11-15, not reached), but USCCB's own Financial Reporting page, read 2026-11-15, is kept up to date (audited statements through 2025; a guide "Updated October 2024") and links one investment-guidelines document, "Socially Responsible Investment Guidelines 2021", the PDF read ([USCCB, financial reporting][usccb-fin] F). That page, which links only the 2021 edition, was read as USCCB's list of editions (§3.3's second test) and shows nothing later, so the 2021 edition is current (§3.3's quality rule: only a set read in full from its current edition ships) and `usccb-sri` ships. MSCI's February 2026 edition, which its methodology picker served as the latest on 2026-11-15, was read in full and is current ([MSCI Screened][msci-screened] F); `msci-screened` stays a candidate all the same, since a fork cannot apply it as written: four of its screens and its unrated rule are MSCI Solutions' own assessments, carried by no public list read, and its GHG step is relative to its parent index. Applied as written it would hold every name (§3.7), and its eight business-involvement screens alone would be another screen under MSCI's name; meanwhile those values stay on the scaffolds' menus ([design/ethics-sets.md §3](design/ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a)). Wespath stays a menu source, not a set: its page gives categories with no thresholds. USCCB is NEW and beyond the scaffolds, and ships under this row; shipping MSCI Screened names MSCI a second time (row 1's exception). |
| 14c | **Whether an ethical set can be outvoted** (§3.7); answered by 4d (ii). *Example:* DIC says defence revenue alone never fails a company, and the operator also chose "no weapons" | (a) `binding: exclusion`: a union of exclusions, binding under every policy; (b) advisory, which needs an advisory policy, and 4a offers none | **Chosen: (a) by default, as 4d (ii) applies it:** an ethical set is an overlay (`binding: overlay`), applied after any screening status, so an exclusion the operator chose still binds (§3.7), unless the operator ranks it in the policy at setup (4d (ii)(c), §6.2). |
| 14d | **What a scaffold's threshold starts as** (§3.3a, §3.6). Most of the scaffolds have no published threshold. *Example:* nobody publishes how much defence revenue is "too much" | (a) no default: the operator picks from a menu of published values with their sources, or types a value; (b) the strictest published value pre-selected; (c) a template value | **Chosen: (a).** OQ 3 has every set opted into by the operator (DIC applies only when nothing is chosen, and says so); a pre-selected number is a value nobody chose. Bundles (§6.1) still allow one yes, because the yes is shown the values first. An operator may tune an ethical set's amounts in their fork (a revenue share, a count, a threshold): the changed set is the fork's own edition, `<set-id>+local`, extending the published one, `authority: user`, printed with the operator's values, and it reaches central only as a new set through §5 (§3.3a, §3.6). |
| 14e | **"Kosher": which reading.** A Jewish religious screen (as DIC is an Islamic one), or not owning companies that make non-kosher food. *Example:* a seafood processor fails the second; whether it fails the first depends on the authority the user follows | (a) both, as two scaffolds: `jewish-faith` (the operator names the authority; nothing pre-filled) and `ethics-kosher-food` (species lines, revenue share); (b) the food reading only; (c) neither until a published Jewish screen is found. Within the food reading: species lines only, or product certification too | **Settled: neither reading ships.** No published, complete screen was found for either ([design/ethics-sets.md §3](design/ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a)), so `jewish-faith` and `ethics-kosher-food` are not launch packages, and an operator who wants either writes it through the user-authored path (§3.3a, §3.6). No option is recommended; nothing is left to decide here. |
| 14f | **Single-family homes at scale: how many homes, and whose.** The set counts homes, never names a company. *Example:* a landlord owning 2,400 homes fails at 350 homes and passes at 5,000 | Count (sources and URLs: [design/ethics-sets.md §3](design/ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a)): 350 (the ROAD to Housing Act); 1,000 (the research GAO cited in 2024); 5,000 in five or more metro areas (GAO 2026); the operator's own. Scope: (a) the issuer's own homes plus funds it controls; (b) own homes only; (c) also minority stakes above a share | **Chosen: No count pre-selected (14d); scope (a).** The three definitions serve different purposes, and GAO says no consistent definition exists. Scope (a) catches fund sponsors without counting an asset manager's clients' passive minority holdings as homes it owns; (c) is available, user-authored. |
| 14g | **Whether the template offers BDS list sets at all, and which.** A list set excludes companies that a published list names. *Example:* a company named in the UN human rights office's 2026 settlements database fails `bds-ohchr` | (a) ship `bds-ohchr`, `bds-afsc`, `bds-movement`, opt-in, offered only on "show every option" or when the operator raises it, with each list's caveat and the law note; (b) ship `bds-ohchr` only (a UN body's dated document, its edition shown current); (c) ship none, leaving B11 for forks | **Chosen: (c), no BDS list set ships; B11 stays.** No launch case needs a list set: B11 is exercised by `gpfg-ethics`, which reads Norges Bank's exclusion list through it, and by the test-only `fixture-b11` (§3.5 (4)), so a shipped BDS list would add a law note and a live-list dependency for no tested gain. B11 and lists held by reference stay (14l (a)). The reads of the three lists are kept in [design/ethics-sets.md §3](design/ethics-sets.md#3-the-ethical-sets-value-by-value-core-33a) ("The BDS lists: the record, not shipped"), so a fork can author a list set from them (§3.3a). Had (a) been chosen, each list would have been held by reference, never copied. The UN list is a dated document, read in full from A/HRC/63/20 (2026) and shown current: OHCHR's own database page, read 2026-11-15, lists every edition to 2026 and names that report the most recent formal version until the next update ([OHCHR, database page][ohchr-page] F, §3.3a), so under (a) or (b) it would be ready to ship; the other two are live lists at undated links, so each read is current, with campaign criteria, which the caveat column says plainly. The law note (§3.3a), which goes with any BDS list set a fork authors, is one neutral line: some US states have anti-BDS laws that bind state contracts and pension funds, not a person's own investing; it is US-only and gives no advice. |
| 14h | **"No banking" and "no insurance": how wide.** A user may mean interest-based banks, or every bank. *Example:* an Islamic bank passes the first reading and fails the second | (a) conventional only (interest-based banking; insurance other than takaful, Islamic cooperative insurance); (b) all banks and insurers; (c) the operator chooses at the toggle | **Chosen: (c), with (a) shown first.** Religious users are already covered by their sets' interest-bearing debt and asset tests, impermissible-income test and activity list (B1-B3 and B7); the secular user who asks is more likely to mean (b), so the toggle asks. |
| 14i | **"No defence" against "no weapons".** They are different lines. *Example:* a defence-electronics maker with no weapons revenue fails "no defence" and passes "no weapons" tiers 1-2 | (a) two scaffolds: `ethics-weapons` in tiers (controversial; + nuclear; + conventional and, optionally, civilian firearms) and `ethics-defence` (all military revenue); (b) one "defence and weapons" set | **Chosen: (a).** The sources draw the line in different places (DIC, MSCI Islamic and USCCB disagree on defence, §3.3a), so one set could not carry both readings. |
| 14j | **The light path.** One question in place of twenty. *Example:* "avoid the usual: weapons, tobacco, coal" as one yes | (a) the four bundles of §6.1 plus `custom`; (b) only individual toggles; (c) a single "ethical" bundle of everything | **Chosen: (a).** One yes per bundle keeps setup short, and every bundle shows its values before the yes (14d); (c) would put exclusions whose verdicts are each fork's own (row 7), such as BDS, which no shipped set offers (14g), or the life-issue screens, behind one yes. **A launch gap:** `common-exclusions` as a publisher bundle is `msci-screened` alone, whose February 2026 edition is current but which does not ship while four of its screens and its unrated rule rest on MSCI's own assessments and its GHG step on its parent index, none of which a fork can measure (14b, §3.3a); `catholic` is `usccb-sri`, whose 2021 edition is shown current (14b), so it is offered at launch. Options for `common-exclusions`: (i) ship it disabled with that reason shown; (ii) build it from scaffolds (`ethics-weapons` tiers 1-2 plus the tobacco and thermal-coal toggles, §3.3a), the operator picking each threshold from its menu, none pre-selected (14d); (iii) drop it until `msci-screened` ships. Chosen (ii): a "the usual" bundle at launch without a set a fork cannot apply, so the light path at launch is `common-exclusions` (from scaffolds), `catholic`, `peace`, `housing` and `custom`. §6.3's `onboard-ethics-only` key pins the scaffolds with the persona's menu choices and no MSCI Screened id; under (i) or (iii) it would expect the bundle refused with its reason. |
| 14k | **Whether "ethical" is a third framework value** (raised by the ethical-sets design, §3.3a). A set's manifest says `framework: religious` or `secular`; an ethical set only excludes activities, with no ratio, purification or conduct block. *Example:* `ethics-defence` marked `ethical`, so the tool can check by type that it adds exclusions and, under OQ 4b, at most a disposal rule, nothing else | (a) a third value, `framework: ethical`, with `binding: overlay` (the overlay rule, §3.7, 4d); (b) ethical sets stay `secular` | **Chosen: (a).** It is what lets `binding: overlay` be checked by type; under row 4b the check reads "an ethical set adds exclusions, and at most a disposal rule" (B5 with `label: disposal`, §3.3a). The value is a label: an ethical set is a criteria set like any religious one, and `framework: ethical` lets the overlay check run by type (3a). |
| 14l | **A published-list block, and lists held by reference (NEW, from §3.1).** §3.1 proposes a new block B11 (whether a named publisher's dated list names the company) and a rule that a package stores a list's URL, edition, hash and match rule, never the names. *Example:* `bds-ohchr` stores the UN document's symbol and the sha256 of the file read, and the fork fetches it at screening time; a file under that symbol with another sha256, an official version for one, is a new read (§3.3a) | (a) B11 as §3.1 defines it, with by-reference storage, usable by any list set (`gpfg-ethics`'s list included, at launch); (b) list membership folded into B8; (c) no list block, so no list sets | **Chosen: (a).** B8 measures a company's own conduct from its filings, a list measures a publisher's judgement, and the caveats travel with the list (§3.1); by-reference storage keeps central from carrying a company list it did not research (§4.1). (c) would also have removed B11, which `gpfg-ethics` uses; 14g (c) ships no BDS list set and keeps B11. |
| 15a | **Whether the headless launcher on an API key ships centrally** (§1.2 A). The question is whether the template itself includes the script that runs a routine as a background `claude -p` billed to a key with a cap. *Example:* an operator with no Claude plan sets a key, runs `run_headless.py --routine W --cap-usd 2`, and gets this week's W report | (a) central, inside `reasoning.claude-code` (the same engine, a second auth mode); (b) a fork module that graduates later; (c) not at all: plan login only | **Chosen: (a).** It is the same engine with the same hooks, so it adds no new kind and the fork rule is not engaged; it is the template's key-billed launcher for Claude Code, admitted like any module (the Messages-API runner, 15b, is the other key-billed engine). It must pass the A.8 tests ([design/runtimes.md §3](design/runtimes.md#3-a-running-headless-on-an-api-key-new-oq-15a)) and the probe before merge (§8.3 step 2b). |
| 15b | **Where a runner on the Messages API directly (no Claude Code, so no Claude hooks) lives** (§1.2 B). The question is whether central ships a runner that calls the model API itself. *Example:* an operator who will not install Claude Code points a Python runner at the API and runs the same W prompt | (a) central now, as a reference marked `experimental`, meeting the graduation minimum before merge; (b) central ships only `CONTRACT.md` and the conformance kit, the runner starting in a fork and graduating; (c) neither | **Chosen: (a).** Central ships the Messages-API runner (R4), marked `experimental`, and merges it only once it meets runtimes §5's requirements; it is the one module of a `fork_first` kind central builds without graduation (§5). With no Claude Code there are no hooks, so each refusal a hook would make on R2 is made by the runner's own code (the spend stop, the tool layer, `commit_run`'s Lane 2 refusal, no scheduling, the leak and scope checks). Its own checks and evals spend no model tokens: its conformance kit runs against a recorded, mocked API, and a run adds no model-graded check of its own. Checking a run's quality afterwards is the operator's job, or that of the AI the operator already uses, by reading the run's files; reports come back through an issue form and improve the scripts (§1.2 B). It is built at §8.3 step 2d, where central's own live test of it runs on a maintainer's key under a small spending cap, as step 2b's probe does; an operator's runs use the operator's own key and caps. (a) gives every operator without Claude Code one runner whose guards central tests once, against the mocked API; (b) leaves the runner to a fork, to be built and graduated before any operator can use it. The cost of (a): central maintains an R4 runner from the start, and every guard a hook gives is rebuilt in code. |
| 15c | **Where an API-key operator's schedule runs** (§1.2 A). The cloud routines cannot bill a key, so the question is which schedulers the template documents. *Example:* the operator's laptop runs W every Monday at 06:10 UTC from a crontab line, or a CI workflow does it from the fork | (a) document both, own machine and CI, each `stated:` until the probe passes on it; (b) own machine only; (c) CI only | **Chosen: (a)**, own machine first: it is probed with no extra setup, while CI needs the probe to show the action loads the fork's hooks, which no fetched page states. In both, the operator installs the schedule; `/routines --local` only prints it (who writes a workflow file is 13l). |
| 15d | **Whether long work may run headless on a key** (§1.2 A). The question is whether the coverage worker (a multi-hour, multi-agent job) may run as a hand-started background run, resumed from its checkpoint after a stop. *Example:* an operator starts the knowledge-map build at night under a $10 cap, and it resumes from its last checkpoint the next night | (a) no in v1: interactive R2 only, as §8.2 says; (b) yes: hand-started, capped, each resume a new booked run, never resumed after a cap was hit | **Chosen: (a)** for v1, then (b) once the orphan check has a record on routine runs. §8.2 already keeps the worker interactive, and its agents are the ones most likely to be cut off at the 10-minute wait. |
| 15e | **Whether a session may start a headless run** (§1.2 A). The question is whether an interactive Claude session (or a run) may call the launcher, or only the operator's own terminal and scheduler may. *Example:* the operator asks an interactive session to "kick off W headless now" | (a) never from any Claude-spawned process (`CLAUDE_CODE_CHILD_SESSION=1` refused); (b) allowed from an interactive session with the operator present, refused from a headless one | **Chosen: (a).** The launcher cannot tell an interactive parent from a headless one by any documented signal, and a run that can start a run can schedule itself; the operator types one command in their own terminal. |
| 16a | **Which channels come in the box, and which must be built in a fork first** (§1.4). The fork rule starts a new module of a `fork_first` kind (`notifier` among them) in a fork; the question is whether a channel that only delivers a message the central renderer wrote is held to it. *Example:* the alert on a phone push app is either switched on at setup, or first built and tested in a fork | (a) strict: only the GitHub issue ships; email, chat and push start in forks and graduate; (b) the GitHub issue on by default, plus email over SMTP, one chat-webhook module (two presets) and one push module shipped **off**, all delivery-only (`reads: []`), each with its ceiling and mutants; anything needing a model, a local hook or a new event stays fork-first; (c) only the issue, with GitHub's own email as the email channel, and nothing else | **Chosen: (b).** Three channels ship ready to switch on, each off by default under its own ceiling: the privacy guarantee sits in one renderer central tests, and a channel that reads nothing cannot leak what it never sees. It changes §5's `fork_first` list (§5 states it); (a) would have kept the fork rule as written, a ready-to-use setup then meaning only GitHub's own email and app. |
| 16b | **Where the code that sends a notification runs.** The brief is written by a cloud routine. The message can be sent by that routine, by GitHub's own automation in the operator's repo, or by the operator's own computer. *Example:* if the routine sends a chat message, it posts as the operator, and a key given to it is usable by every routine in that environment | (a) GitHub Actions in the fork, with no model; (b) the routine itself, through a connector or a network secret; (c) the operator's machine (a local job) | **Chosen: (a).** Code fixes the body mode; a model does not. *"Anything a scheduled task does through your connected GitHub identity or connectors appears as you"* ([routines][cc-routines] F), and a network secret lets Claude *"call that API from any session in the environment"* ([cloud environments][cc-cloudenv] F). (c) stops when the laptop sleeps. |
| 16c | **Whether "Claude notifications" can carry the weekly brief.** The Claude apps notify only about sessions on the operator's own machine: the Desktop app when a session finishes, the phone app through Remote Control or Dispatch. *Example:* the operator gets a phone alert when `/review-lane2` needs a yes, but nothing says that Monday's cloud brief landed | (a) document the local features and ship no module; a hook forwarder that sends only "a session needs you" to the operator's push channel stays fork-first; (b) build a central hook forwarder now; (c) wait until a source shows a cloud scheduled task notifying anyone | **Chosen: (a).** No fetched source shows a cloud run notifying anyone (`N/A·NOT SOURCED`). A hook is persistent local configuration the operator installs, and its `message` text is Claude-written, so the forwarder sends the event type only. |
| 16d | **An alarm when no brief arrives (NEW idea).** "A week with no brief means the system broke", but only if someone notices; a small daily GitHub check could post "No brief for 8 days" instead. *Example:* the scheduler is switched off after a plan change; on day 8 the operator gets an issue rather than nothing | (a) a `schedule:` trigger in a NEW workflow that runs no model, checks the newest `DIGEST/20*.md` and opens one labelled issue, exiting at once in a repo with no `RUNNERS/routines.json`, so central never alarms; (b) no alarm, silence stays the signal | **Chosen: (a), its workflow committed by a maintainer by hand (13l (b)), the template's one shipped `schedule:` trigger.** It is not a run scheduling itself (§1.0), but it is the template's first `schedule:` trigger, and who may write that file is 13l. Scheduled workflows *"can be delayed during periods of high loads"* and run *"only ... on the default branch"* ([events][gh-events] F). The mutant `alarm-in-central` must be caught. Between two parts of the design: a `quick` fork has a `routines.json` and no brief, so this alarm would fire every week there; as chosen, the alarm exits at once in a fork whose profile is `quick`, so `quick` has no alarm for a stopped S job (16g's `s-report` is posted only by a run that happens), and watching the newest `TESTS/RUN_S-*.md` against the S job's cron is the alternative, not designed. |
| 16e | **Where the notification choices are written down.** The tool needs to know which channels the operator turned on and how much each may say, without storing a webhook address or password in the repo. *Example:* the file says "push: link-only", and the push address stays in GitHub's secret store | (a) NEW `RUNNERS/notify.json`, private (added to `DATA_RE`), channel names, modes, `full_ack` and verify dates only; (b) repository variables, with no file; (c) a section of `OPERATOR.md` | **Chosen: (a).** It matches `routines.json` (a file that is the source of truth, which `/routines` verifies); workflows read JSON easily; with no file the fork gets the ready-made default. |
| 16f | **Whether the channels' platforms are named in design text** (§1.4). A channel cannot be configured by role alone; GitHub is named throughout, as the host the template runs on. *Example:* "a chat webhook (preset `slack`)", against just "a chat webhook" | (a) named, as GitHub already is; (b) by role in design text ("a chat webhook", "a push service"), the names only in `SETUP.md` | **Chosen: (a).** A setup step must name the service the operator signs in to, as GitHub is named, so the chat webhook has one preset per platform, `slack` (`NOTIFY_SLACK_WEBHOOK_URL`) and `discord` (`NOTIFY_DISCORD_WEBHOOK_URL`), each off until the operator names it at Group H, and the push service runs on ntfy (§1.4). Under (b), design text would name no platform, and the platform names would sit only in `SETUP.md`. They are integration targets, not instruments, under row 1's naming exception; the link in a `link-only` body shows the repo's full name (`<account>/<repo>`), a small identifier sent to the operator only. |
| 16g | **Whether the renderer gains an `s-report` event (NEW).** Under `quick` routine B is off, so the S report is the only liveness signal (§1.4), and without an S event the renderer has nothing to post on an S run. *Example:* S stops running after a CI change; with no event, nothing tells the operator | (a) yes: an `s-report` event whose `summary` holds dates, counts of names by status and the `NEEDS A HUMAN` count, no names or amounts, on `github-issue` by default for `quick`; (b) no, so `quick`'s only signal is the commit | **Chosen: (a):** the renderer's events list `s-report`, `brief-notify.yml` fires on an added S report, and step 10 tests it ([design/notifiers.md §1, §3, §6, §7](design/notifiers.md)). Each S run then tells the operator it ran; a stopped S job posts nothing, and 16d's alarm stays off in a `quick` fork (16d), so `quick` has no stop alarm. |
| 17a | **How the pretend newcomer talks to the setup interview** (§6.3). A model has to play someone who knows nothing about the project, and answer the questions `/onboard` asks. *Example:* the interview asks for "every threshold, with its numerator lines", and the pretend newcomer should be free to reply "what is a numerator line?" | (a) **live**: the newcomer is its own cold session, reached through the `newcomer` tool, one question at a time, so its confusion changes what the interview does next; (b) **replay**: run the interview as today (one agent with an answer key), log every question, then give them to a cold newcomer afterwards; (c) as today, one agent playing both | **Chosen: (a).** Only (a) tests what happens after "I don't understand", the newcomer's real experience. (b) is cheaper and is the fallback if the permission check refuses a session starting a nested `claude -p`; (c) cannot measure confusion, since its operator has read the whole repo. |
| 17b | **How cold the interviewer itself is.** The session that runs `/onboard` in the test should know only the test copy, not the launcher's private settings. *Example:* if the launcher's user-level rules tell a session to skip confirmation questions, an interviewer that inherits them asks fewer questions than a real user's would | (a) as today: a subagent of the launching session; (b) headless `claude -p` inside the test copy, with the launcher's user settings dropped (`--setting-sources project,local`); (c) (b) plus a separate config folder signed in only for tests | **Chosen: (b),** verified at build: the CLI page says `--setting-sources` picks the settings files it loads, but not whether a user-level CLAUDE.md still loads (`N/A·NOT SOURCED`), so step 5c's first run checks it and records which mode ran. (b) also yields the token totals and lets the test copy's own hooks fire; (c) is the fallback if (b) still carries user context. |
| 17c | **Which newcomer personas ship first.** Each is one kind of newcomer, one test run per change to the interview. *Example:* "a beginner with three stocks who wants to spend little"; "a power user with every tool" | (a) all five; (b) three first (beginner, multi-set, secular), the no-Claude-Code proxy and the power user later; (c) one per tier R1 to R3 | **Chosen: (a).** Each catches something the others miss: the beginner the token cost and stopping halfway, the proxy the manual, the secular user a silent faith default, the multi-set user the purification choice with no default, the power user a pasted secret. Which persona carries §6.1's "every default, no `notify.json`" expectation is a build gap §6.1 names. |
| 17d | **How much confusion is allowed.** The test counts the questions the newcomer did not understand or had to guess. *Example:* if the beginner says "what is a sleeve?" twice in one interview, is that a failure? | (a) a hard bar now (say, no unexplained term at all); (b) hard checks on what the interview does with confusion (explain and re-ask, or write TBD; never write a guess) plus a deterministic glossary check, the raw count recorded with no bar until three samples per persona exist; (c) record only | **Chosen: (b).** What the interview does with confusion is checkable today; how often a model says "unclear" varies run to run (the evals README: "One sample is one sample"), so a count bar set now would be invented. The bar is set from the baseline's spread. |
| 17e | **Whether onboarding has a token budget.** The test records how many tokens setup cost each persona. *Example:* if setting up the three-stock beginner costs as much as the power user, the low-token promise fails | (a) record only; (b) a relative bar (the beginner costs well under the power user); (c) an absolute bar per persona | **Chosen: (a) now, then (b).** No figure exists to base a bar on (`N/A·NOT MEASURED` until the baseline); once §1.6's lighter path exists, (b) is the test that it is lighter ("the beginner on `quick` costs well under the power user on `full`"), the ratio set from the baseline's spread, three samples per persona. |
| 17f | **Where the plain-words glossary lives.** Newcomers need one place that explains each project word in a sentence or two. *Example:* "fork: your own private copy of this template; your positions go into it" | (a) `GLOSSARY.md` at the template's root, linked from the README and from each question; (b) inside the onboarding skill's folder; (c) inline in each question only | **Chosen: (a).** The README, `SETUP.md`, the module guide and the interview use the same words, and a newcomer reads the README before any skill; the check needs one file to read. |
| 17g | **What form the new-module maker takes, and when it ships** (§1.1, §2.1, §5). Someone adding a new kind of input, such as analyst notes, should start from a filled-in skeleton, not a blank folder. *Example:* `new_module.py --kind analyst --name ex-notes` writes the manifest, fixtures, a stub and its tests | (a) a script; (b) a skill that interviews the contributor and writes the files; (c) the script, with a thin skill on top later. Timing: step 2c right after step 1's schemas and checkers, or after steps 3-5 | **Chosen: (a), with (c) only if the cold read of the guide shows people stall.** A script costs no model tokens (the low-token path of §1.6), gives the same output every time and is tested by its own self-test. It needs only step 1, so it can ship early and let a fork build an analyst adapter before the criteria and onboarding work lands; the fork-first rule allows that, since the adapter is built in a fork either way. |
| 17h | **How the generated tests break a module on purpose.** Every eval must prove it catches a broken module (a "mutant"). *Example:* a mutant that strips "this is the analyst's opinion" from a price target must be caught | (a) output wrappers only: each mutant runs the module and breaks its output, so it stays valid however the code is rewritten; (b) source-level mutants the contributor writes; (c) wrappers as the floor, plus one source-level mutant of the contributor's own before graduation | **Chosen: (c).** Wrappers prove the eval detects each failure class from day one; only a source-level mutant proves it catches a failure of the module's own reading (the wrong note, the wrong date). |
| 17i | **Whether a freshly made module starts as private.** A module made in a fork could be exported by accident before it is ready. *Example:* a half-built analyst adapter whose fixtures still hold a pasted real note | (a) `private: true` until the author flips it (central refuses `true`; `/contribute` refuses to export it); (b) `private: false` from the start | **Chosen: (a).** Making it shareable is then a deliberate act, and the refusal already exists in §2.2. |
| 17j | **Whether a fork may define a brand-new kind with the maker.** Beyond the reserved analyst and social kinds, a user may want a kind nobody has listed. *Example:* a kind for podcast transcripts | (a) yes, in the fork's own `schemas/kinds.local.json`, always `fork_first`, reaching central only with its first graduating module; (b) only the reserved kinds may be generated | **Chosen: (a).** It is the fork rule as written (§5): a new kind is built in a fork. A local kind stays out of central until it graduates (§5). |
| 17k | **Whether the reserved kinds' own failure modes are part of their contract.** Analyst notes and social posts can mislead in ways a missing citation does not. *Example:* an analyst's price target written as if it were a fact; a post's accusation written as if proven; a licensed note copied out of the fork | (a) yes: `rating-as-fact`, `licence-leak`, `allegation-as-fact`, `wall-bypass` and `exfil-position` sit in each kind's entry, and every module of the kind must catch them; (b) only §2.4 check 3's two generic mutants | **Chosen: (a).** These are exactly how such sources mislead (§1.1: a rating is "what the note said, never a fact"), and a reserved schema exists so that the first fork to build one builds to a shared contract (OQ 10a). |

### 7.2 Open

Every row id but two is chosen and stands in §7.1; the first table lists each with a pointer to its row there, so
references hold; 8a and 8b stay closed by row 8 (b), 14c is answered by 4d (ii), and 14e is settled. Two rows
are open, each with options, a recommended default applied until it is decided, and an example: **5d (iii)**, what a
fork pinned to a set version central has removed sees, and **10d**, the kinds for the parts §8.3 step 2 wraps.

| # | The row | Where it is, and what was chosen |
|---|---|---|
| 2a | How later versions can be relicensed | §7.1 row 2a: (a): MIT (amended 2026-12-20: MITNC-1.0), inbound = outbound, said in `CONTRIBUTING.md`; no contributor signs anything |
| 3a | Does choosing only an ethical set count as a choice? | §7.1 row 3a: (a): any chosen set counts, an ethical one included |
| 4d | Points of the multi-set rules | §7.1 row 4d: (i)(a), (iii)(a), (iv)(a), (v)(a); (vi) and (ii) the operator's answers at setup |
| 4e | A disposal rule's details | §7.1 row 4e: each sub-point at its value; a disposal line an estimate, never an amount owed |
| 5c | The candidate sets not yet read | §7.1 row 5c: (i)(a), (ii)(a) no limit; (iii) searched before launch, every find read in full shipping as a set |
| 5d | How a set is shown current, and a newer edition after launch | §7.1 row 5d: (i)(a); (ii) two versions of a set at most; (iii) open, below |
| 8a | Sender and dates of a company record | §7.1 row 8a: closed by row 8 (b) |
| 8b | May a contributor export a record on a company they hold or watch? | §7.1 row 8b: closed by row 8 (b) |
| 8c | A set-scoped finding: its schema and privacy floor | §7.1 row 8c: (i)(a), (ii)(a), (iii)(b) |
| 10b-ii | Which price source the module reads | §7.1 row 10b-ii: (c) now, then (a) |
| 11a-ii | The `new-info` PR kind: its details | §7.1 row 11a-ii: (i)(a), (ii)(a), (iii)(a), (iv)(a) |
| 12d | What a sponsor owes after merge | §7.1 row 12d: (a), six months as a starting figure |
| 13a | How many profiles, and their names | §7.1 row 13a: (a) |
| 13b | What `quick` runs | §7.1 row 13b: (d); every `quick` run's last report ends with the refresh suggestion |
| 13c | Where `quick`'s scheduled screen runs | §7.1 row 13c: (a), with (b) always available |
| 13c-ii | `quick`'s `git_hooks` on a CI host | §7.1 row 13c-ii: (i) |
| 13d | `standard`'s routines | §7.1 row 13d: (a) |
| 13e | How the quick onboarding is run | §7.1 row 13e: (a) |
| 13f | What `quick` may write | §7.1 row 13f: (a) |
| 13g | May `quick`'s verdict use central's findings to decide what code cannot? | §7.1 row 13g: (a) |
| 13h | A model per routine, and whether a cheaper model needs an A/B test | §7.1 row 13h: (a) |
| 13i | Whether a token rise blocks a change | §7.1 row 13i: (c) |
| 13j | Spend caps: where they are asked, where required, what numbers, and where written | §7.1 row 13j: (a), written as (ii) |
| 13k | The code-only tier's name and place | §7.1 row 13k: (a) |
| 13l | Who writes a scheduled workflow file | §7.1 row 13l: (b) |
| 13m | Whether `quick` may carry ethical bundles beside its one set | §7.1 row 13m: (a) |
| 13n | What `quick` says at Q6 while no price module exists | §7.1 row 13n: (b) |
| 14a | How an activity exclusion is stored | §7.1 row 14a: (a) |
| 14b | Which ethical packages ship at launch | §7.1 row 14b: (ii) and, of (i), `gpfg-ethics` and `usccb-sri`; (iii) none |
| 14c | Whether an ethical set can be outvoted | §7.1 row 14c: answered by 4d (ii) |
| 14d | What a scaffold's threshold starts as | §7.1 row 14d: (a); an ethical set's amounts tunable in a fork |
| 14e | "Kosher": which reading | §7.1 row 14e: settled: neither reading ships |
| 14f | Single-family homes at scale: how many homes, and whose | §7.1 row 14f: no count pre-selected; scope (a) |
| 14g | Whether the template offers BDS list sets at all, and which | §7.1 row 14g: (c): no BDS list set ships |
| 14h | "No banking" and "no insurance": how wide | §7.1 row 14h: (c), with (a) shown first |
| 14i | "No defence" against "no weapons" | §7.1 row 14i: (a) |
| 14j | The light path | §7.1 row 14j: (a), and (ii) for `common-exclusions` |
| 14k | Whether "ethical" is a third framework value | §7.1 row 14k: (a), a label |
| 14l | A published-list block, and lists held by reference | §7.1 row 14l: (a) |
| 15a | Whether the headless launcher on an API key ships centrally | §7.1 row 15a: (a) |
| 15b | Where a runner on the Messages API directly lives | §7.1 row 15b: (a): central ships the Messages-API runner, `experimental` |
| 15c | Where an API-key operator's schedule runs | §7.1 row 15c: (a) |
| 15d | Whether long work may run headless on a key | §7.1 row 15d: (a) for v1, then (b) |
| 15e | Whether a session may start a headless run | §7.1 row 15e: (a) |
| 16a | Which channels come in the box, and which must be built in a fork first | §7.1 row 16a: (b) |
| 16b | Where the code that sends a notification runs | §7.1 row 16b: (a) |
| 16c | Whether "Claude notifications" can carry the weekly brief | §7.1 row 16c: (a) |
| 16d | An alarm when no brief arrives | §7.1 row 16d: (a), off in a `quick` fork |
| 16e | Where the notification choices are written down | §7.1 row 16e: (a) |
| 16f | Whether the channels' platforms are named in design text | §7.1 row 16f: (a) |
| 16g | Whether the renderer gains an `s-report` event | §7.1 row 16g: (a) |
| 17a | How the pretend newcomer talks to the setup interview | §7.1 row 17a: (a) |
| 17b | How cold the interviewer itself is | §7.1 row 17b: (b) |
| 17c | Which newcomer personas ship first | §7.1 row 17c: (a) |
| 17d | How much confusion is allowed | §7.1 row 17d: (b), the bar set from the baseline's spread |
| 17e | Whether onboarding has a token budget | §7.1 row 17e: (a) now, then (b), the ratio set from the baseline's spread |
| 17f | Where the plain-words glossary lives | §7.1 row 17f: (a) |
| 17g | What form the new-module maker takes, and when it ships | §7.1 row 17g: (a) |
| 17h | How the generated tests break a module on purpose | §7.1 row 17h: (c) |
| 17i | Whether a freshly made module starts as private | §7.1 row 17i: (a) |
| 17j | Whether a fork may define a brand-new kind with the maker | §7.1 row 17j: (a) |
| 17k | Whether the reserved kinds' own failure modes are part of their contract | §7.1 row 17k: (a) |

| # | Choice | Options | Recommended default, and why |
|---|---|---|---|
| 5d (iii) | **A fork pinned to a version central has removed (NEW, row 5d).** Under 5d (ii) central holds at most two versions of one set, so a third edition takes the oldest out of central, and a fork may still be pinned to it. *Example:* a fork pinned to `ojk-des@0.1.0` after two later amendments of OJK's rule were read and shipped as `ojk-des@0.2.0` and `ojk-des@0.3.0`, so central no longer holds `0.1.0` | (a) the fork keeps its own installed copy, which goes on working, and each verdict line under it prints `version removed from central (<date>); move to <newer>` until the operator moves; (b) the fork's next sync pull refuses until the operator moves the pin; (c) the fork's copy is disabled at its next pull, every verdict under it a hold until the operator moves | **(a), applied.** A pinned fork's verdicts stay reproducible, the reason a fork pins a version (§3.3), and every verdict line says the version has left central and names the one to move to. (b) blocks every upstream change, a fix included, over one pin; (c) changes a fork's verdicts with nothing new read, as 5d (ii)(b) would. Moving stays a set-edition bump, a PR the operator merges (§3.6). **Two more points of the two-edition rule, each with its default applied:** the limit counts editions, so a version that corrects a package under the same edition (nothing new read) replaces that edition's version in central, and a fork pinned to the corrected one is offered the move as at a new edition; and the findings under a removed version stay, dated, under that version's path (`findings/<set-id>@<version>/`; 11a-ii (iii)(a)), for the forks still pinned to it. |
| 10d | **Kinds for the parts §8.3 step 2 wraps (NEW, under row 10a (i), kinds for parts that already run).** Step 2 wraps the ten skills, five agents, eight hooks, six routines, the engine, the SEC screen, the audit scripts and two workflows in manifests, and its test admits each by its kind. §2.2's list names a kind for only some (`setup.onboard`'s `onboarding`, the engine, the output kinds, and the SEC screen split into a `filings` input and a `lens`); nothing gives a kind, an id or a layer for the eight hooks, the five agents, the audit scripts (`traced_share.py`, `verify_citations.py`, `routine_scope_guard.py`, the harness) or eight of the ten skills, while §2.4 still expects proofs for hooks and agents. *Example:* `leak-sweep` has no kind, so step 2 cannot admit it | (a) wrap kinds under row 10a (i), each `active` and not `fork_first`: `audit` (reasoning): `traced_share`, `verify_citations`, `module_check`, `evidence_to_citations`, `review-lane2`, `cold-audit`, `ab-test`; `agent` (reasoning): the five cold agents, each proved `covered-by` the skill that spawns it; `hook` (setup): the eight hooks, each proved by its `harness-selftest.sh` case; `boundary` (setup): `leak-sweep`, `routines` (the only sanctioned way to schedule), `routine_scope_guard.py`; `positions` and `browser-queue` (input): `harvest-portfolio` and `drain-browser-queue`; the W, X, D, M and Q routines as `research-workflow`, with B and `brief-notify.yml` as `digest`; `offload-bulk` as `research-workflow` (`second_model`, `leads_only`); (b) hooks, agents and harness scripts stay outside the module system, as §1.0's invariants, and step 2 wraps only what a fork chooses (the skills, routines, engine, screen and outputs), those skills still needing kinds from (a); (c) another arrangement | **(a), applied.** Under it most parts step 2 wraps have a kind, so admission tests each by its kind (§2.4 check 2: a hook by its `harness-selftest.sh` case, an agent by the eval of what uses it), and §2.4's proofs for hooks and agents have a module to attach to, which (b) leaves them without. (a) as written names no kind for three parts step 2 wraps: the skill `pre-trade-refresh`, the harness `scripts/harness-selftest.sh` (one of the audit scripts above) and the workflow `routine-scope-guard.yml` (of the two workflows, only `brief-notify.yml` takes `digest`); until this row names a kind for each, step 2's admission cannot pass for those three. Under any option the engine and the digest also need an eval case that catches `exfil-position` (step 2's test names it); none exists yet, and step 2 builds it. The kinds wrap parts that already run, so they integrate nothing new and the fork rule is not engaged. |

---

## 8. A migration map

### 8.1 Public paths and ports, to their place in the layers

A public file is named by its path, a port by its role until it ships; every row, destination and mark:
[design/modules.md §8](design/modules.md#8-the-migration-map-in-full-core-81). **Already public, restructured, not
ported:** `PROMPTS/_CORE.md` (gains `N/A·NOT SOURCED`, `SPLIT`, the `DIFFERS` marker and §C5's prefixed label, through
`ab-test`, at §8.3 step 4); the W D X M Q prompts, `RUNNERS/_SHARED.md` and the routine files (W's adjustment line books q.12's
`STANDARD RULE`; NEW, M's step M4 reads each fund's whole holdings file instead of its top 25, which contradicts the
100.00% rule, and Q and X read the investment-case setting, each through `ab-test`); the `INPUTS/*.example.md` seams
(`standard.example.md` gains generated regions, `SETS:`, `MULTI-SET POLICY:`, `OVERLAYS:` and a `Set` column, and loses
`CROSS-CHECK`; `sources.example.md` gains a `module` column; `portfolio.example.md`'s Standing policy gains the
`INVESTMENT CASE:` line); `REFERENCE/` (9 files, 3,087 lines; 2 citations JSON) as the `dic-screen`, `fcna` and
`aaoifi-ss21` packages and the news-digest method (`acm_discovery`'s rankings stay out; its company facts only as the
per-company content of a domain-level map whose company list is a public registrant list, OQ 7 and 8 (b)); the 13 ledger
templates (the §3.7 columns); `DIGEST/` and the two workflows; `OPERATOR.example.md` (§ Goals); the SEC screen (split
into input and lens); `traced_share.py` and `verify_citations.py` (exit codes); the harness scripts (`DATA_RE` gains
`data/` at step 4b, before the fund-holdings module first writes there, `modules.lock.json` at step 6, and
`RUNNERS/notify.json` at step 10; `LANE2` gains `INPUTS/standard.md`); the 8 hooks, 5 agents, `settings.json` and 10
skills (`onboard` extended); `.leak-patterns.example` and `.gitignore`; the core docs (`SETUP.md` gains § Manual setup,
the pre-push step and the `no-push` upstream step). **Ported, each through §8.2:** the filings-history,
depth-check and valuation-and-rank ports (P1); the activity-lookup, kill-test and events ports (OQ 9b); the coverage
scripts and worker (P2: themes keyed by input module), the worker interactive (R2) only; the theme
list, the graph check (with its identifier normalizer, which gives each foreign listing one spelling, its tests
included) and the audit counter (OQ 9a); the topic and balance-sheet rulings as `topic-rulings` (P3; P4); fixtures,
with more added (P5); the verifier's eval under OQ 9c's two gates: the house minimum on every change to it, the full
bar before release (P6). **Ported, NEW (OQ 9b widened: every script or skill that can meet §8.2, by
role):** a repeat-failure check (a ticket-discipline lens over `LEDGER/trades.md` and a NEW failure-record template:
each recorded failure has an id, a gate and a dated case; a buy or add ticket must answer each pre-buy failure, and a
sell must have a post-mortem; it ships with a self-test of three broken checkers); a conduct-verification skill (for
B9: it needs `browser`, reads each broker's own settings pages, the brokers named only in the fork, and records whether
share lending, interest-bearing cash and margin are off; an eval on invented brokers); and a transcript renderer (a
session transcript in, readable Markdown out under `data/`, which is private data; it ships with a self-test).
**Not ported:** a part whose job a shipped part already does, since
a port would only duplicate it. **Never:** the evidence gate (P7). **NEW:** `input.prices-monthly`
(clean-room, OQ 10b); `input.fund-holdings-file` and the B5 disposal calculator (OQ 4b); the set packages `ftse-yasaar`, `ftse-idealratings`, `sc-malaysia-sac`, `dfm-shares`, `fr-idealratings`, `ojk-des`,
`s-and-p-shariah` and `djim`, and the thirty-four of the search before launch ([design/more-sets.md](design/more-sets.md)), each built from its
publisher's text read in full and enableable, with the existing
`msci-islamic-m` shown current and enableable, and `psx-meezan`'s B1 at < 33% from its November 2026 re-composition (OQ 5a,
§3.2-§3.3), `REFERENCE/fcna_ruleset_2026-09-02.md`'s "FTSE/IdealRatings" column and the determinations file's "Not carried over"
item 3 relabelled as FR IdealRatings' values (§3.3); set-scoped findings (`findings/`, `finding_check.py`, DIC's default
track; rows 7 and 8c, §4.1); `quick`'s reading pass (`run_quick_read.py`, `PROMPTS/quick_read.md`; 13b, §1.6) and its refresh suggestion (row 13); the Messages-API runner (`modules/reasoning/messages-api/`, `experimental`; 15b (a)); the wrap kinds of open row 10d; domain-level maps through the export schema, never a per-company record (OQ 8 (b));
`scripts/e2e_check.py`, the whole-system check (OQ 12b); `GLOSSARY.md`; the onboard eval's newcomer arm, `newcomer.py`
and `evalkit.py run --headless`; `new_module.py`, `modules/NEW-MODULE.md` and the kind fields
(`schemas/kinds.local.json` in forks only); `schemas/tradebook.schema.json` and one example tradebook. **Retired:**
"one criteria set assumed throughout" in the prompts, once the packages pass their evals. **Not created:** an
auto-merge rule (P8). **Anything not named** (OQ 9a) is an ordinary PR: through §8.2 and the leak gates, world-only,
merged under OQ 12a.

### 8.2 What every port must meet (NEW)

A port is admitted only when it meets these, each checked by the tests at the end:
- **Imports.** Python's standard library and `scripts/` only. A screen input is the public
  `sec_balance_sheet_screen.py`; a month-end series comes from the clean-room `input.prices-monthly` (OQ 10b, chosen).
- **A declared universe.** Instruments come from a declared universe file (NEW `build_universe.py`: SEC
  `company_tickers.json` plus an exchange listing, with a self-test), screen ratios from `CriteriaEvaluation/1` (or the
  template's `screen_ledger.md`), and criteria status only as a per-set reference the fork computes (`criteria:
  {<set-id>: <status ref>}`). No per-name row in code.
- **Paths.** Runtime data only under `data/<module-id>/` (`--root DIR`, §2.1). Every input folder is an argument,
  required where no public default exists. A fetcher a port depends on ports with it, into the filings input module; a
  citation points at a public file.
- **Identity.** Each port reads `SEC_USER_AGENT`, as `sec_balance_sheet_screen.py` does, and refuses without it: no
  User-Agent default of any kind. No person's words, and no dated note, in code, docstrings, prompts or
  rubrics.
- **Shapes.** No exported shape carries a holding, the fork's criteria status or operational metadata (§4.2 step 4).
  Themes are keyed by input module (`source_themes: {<input-module-id>: [...]}`), and a source's own rules (its
  identifier check, its scan seed) live in that module's manifest and validator. A batch holds at most four instruments
  per agent task (invariant 2); a step that needs a universe file is skipped without one. A gap code outside §2.4's
  registry becomes the registry's code, with what was searched. The coverage worker is interactive (R2) only, never a
  scheduled routine.
- **The tests.** On one recorded offline cache, with a declared universe of `EX-` names, each port gives the same output
  as the unported script. The coverage-map validator's self-test mutants still fail; from an invented root, the index
  builder builds an index and the linker links one headline; no output carries a holding field; a grep of the ported
  scripts for the source system's file names returns nothing. Every port runs with `TESTS/` empty, and every
  fixture naming a real company is one of the template's real-company fixtures (P5). Central's research on other companies (OQ 7;
  the per-company content of domain-level maps, OQ 8 (b)) is research, not fixtures: no port's test reads it.

### 8.3 Order of work: small steps, each testable

The fork rule binds the order: **no step builds a module of a new kind centrally** (§5; the wraps, ports and reserved
schemas are OQ 10a's; the prices module is of the existing `prices` kind; a tradebook is data, not a kind). Analyst and
social adapters, any other API runtime, a chat runner, browser-automation adapters and notifier channels arrive only
by graduation. The headless launcher on an API key is the existing engine's second auth mode (OQ 15a), so step 2b
builds it centrally. The one exception to the rule is the Messages-API runner of §1.2 B, a second module of the
`engine` kind, which central builds itself at step 2d (OQ 15b (a)), so "any other API runtime" means every R4 runtime
but that one. Under OQ 16a (b), the three delivery-only notifier channels ship centrally, off, at step 10, and
"notifier channels" here means those that need a model, a local hook or a new event. Each step's test in full:
[design/modules.md §9](design/modules.md#9-every-build-step-and-its-test-in-full-core-83).

| Step | Work (each step's test: [design/modules.md §9](design/modules.md#9-every-build-step-and-its-test-in-full-core-83)) |
|---|---|
| 0 | Phase 1: this design is adopted, amended or declined. **Done:** adopted, and every row of §7 chosen but 5d (iii) and 10d, which are open with their recommended defaults applied (§7.2) |
| 1 | `schemas/`, `module_check.py`; `verify_citations.py` exit codes; NEW `evidence_to_citations.py`; evalkit's `--runs-dir`. The `_CORE.md` edit (`N/A·NOT SOURCED`, `SPLIT`, the prefixed `DET` label) is made at step 4, which needs `SPLIT` and rewrites those sections under its own `ab-test` |
| 2 | wrap the **existing** parts in manifests, no behaviour change, each admitted by its kind: the kinds §2.2 lists, and for the hooks, the cold agents, the audit scripts and the skills §2.2 gave none, the wrap kinds of open row 10d (`audit`, `agent`, `hook`, `boundary`, `positions`, `browser-queue`, its default (a) applied); an eval case that catches `exfil-position` for the engine and the digest; set each skill's `eval.baseline`, re-running `drain-browser-queue` and `harvest-portfolio` with their mutant arms first; `catalog/INDEX.md` generated |
| 2b (NEW, OQ 15; after step 2's manifests, before criteria) | `run_headless.py`, `headless_check.py`, the `[secrets]` pass, the `no-schedule.sh` additions, `/routines --local`; one real probe and one headless W before merge |
| 2c (NEW, OQ 17; needs step 1) | `new_module.py`, `NEW-MODULE.md`, the analyst and social kind fields and mutants, the `TODO(` refusal and `--where fork\|central`; then a cold read of the guide, recorded with no bar |
| 2d (NEW, OQ 15b; after step 2b) | the Messages-API runner, `modules/reasoning/messages-api/` (`experimental`): its `CONTRACT.md`; every guard §1.2 B lists, as code; its conformance kit, run against a recorded, mocked API (zero model tokens); its mutants (§1.2 B's six, and one for each other guard it rebuilds in code: `commit_run`'s Lane 2 refusal, the leak and scope checks, the child-session refusal); the issue form for reports on it; its admission by `engine`'s `central_exception` entry (§2.2); runtimes §5's requirements met before merge. Central's own live test of the runner runs on a maintainer's key under a small spending cap, as step 2b's probe runs on a maintainer's host; an operator's runs use the operator's own key and caps (A.3) |
| 3 | `blocks.json`; `dic-screen@0.1.0`, `fcna`, `aaoifi-ss21`; NEW `criteria/render.py`; `INPUTS/standard.md` in both `LANE2` patterns (OQ 11b); averaged windows on fixtures |
| 3b (NEW, OQ 10b) | the clean-room `input.prices-monthly`: on fixtures now, then one public source once its terms are read (10b-ii, (c) then (a)) |
| 4 | NEW `criteria/evaluate.py`: `SPLIT` and the precedence, both policies (OQ 4a) and, NEW, nesting: the §3.7 grammar, `--check-policy` and `--plan`, the resolution rule and its eight-row table, leads, `SPLIT` ids and `DIFFERS` at any depth, the policy tree and the summary line, the nested mutants of §3.7; `DIFFERS`, the `Set` column, prefixed terms, the §3.7 template columns with `Policy at buy` per lot (the canonical form), `CROSS-CHECK` retired (`ab-test`); the `_CORE.md` edit (`N/A·NOT SOURCED`, `SPLIT`, the prefixed `DET` label), rewritten with those sections under this step's own `ab-test`; the `thresholds:` answer of 4d (vi) on the policy line, in `Policy at buy` and in every report header, and a ranked ethical set as a leaf of the policy (4d (ii)), each with a mutant (the answer dropped from the header, or read as `unit` whatever it says, caught on `EX-CO10c`; a ranked set left on `OVERLAYS:`); then `psx-meezan` (its B1 by re-composition date, §3.2), `ftse-yasaar`, `ftse-idealratings`, `fr-idealratings`, `sc-malaysia-sac`, `dfm-shares`, `ojk-des` (with `dsn-mui-135` recorded inside it), `msci-islamic-m` (its served file's sha256 recorded), `s-and-p-shariah` and `djim` (OQ 5a), and the thirty-four of the search before launch (§3.3, [design/more-sets.md](design/more-sets.md)) with the registry fields §3.1 lists for them, all enableable, each read in full from its current edition (§3.3's quality rule; `module_check.py` refuses a `criteria` manifest whose `status` is not `active`); the FR IdealRatings relabel of the two reference files (§3.3); the activity ids those sets' B7 needs and the vocabulary lacks (music, cinema and film, advertising of excluded goods, gold and silver traded on a deferred basis, spyware), with their revenue classes, NEW, proposed in [design/ethics-sets.md §1](design/ethics-sets.md#1-b7s-activity-fields-and-vocabulary-core-31-oq-14a) |
| 4b (NEW, OQ 14) | the activity vocabulary and B7 fields; `B11`, tested on the fixture list set `fixture-b11` (no `bds-*` package: 14g (c)); the overlay rule; the 14b packages and `gpfg-ethics`; the bundles; NEW (OQ 4b): B5's `label` and `attribution` with `b5_label_matches_framework` and its mutant, the disposal rule, its line `DISPOSAL (<set-id>), estimate` booked as an estimate line (4e, §3.7), the tuned `<set-id>+local` edition (§3.3a), `input.fund-holdings-file` (kind `fund-holdings`) with its eight mutants, `DATA_RE` gaining `data/` (with its `harness-selftest.sh` case) before that module first writes a snapshot, the B5 calculator for fund holdings, and M4's whole-file look-through (`ab-test`) |
| 5 | `/onboard` extension and eval (§6.3), §6.2's two newcomer branches, its two policy questions (4d (vi), 4d (ii)) and the tuning offer included; § Goals; the lock in the scorer; NEW `setup_check.py` (needs step 2); NEW `GLOSSARY.md` (OQ 17f (a)), which 5c needs |
| 5b (NEW, OQ 13; after step 5) | profiles and their checks; `run_s.py`, `screen_to_evidence.py`, the S workflow file (13l) and the scope guard's `S` row; the quick onboarding; the upgrade mode; `tokens.py`; NEW (13b), `quick`'s reading pass: `run_quick_read.py`, the `/quick-read` skill (the pass on a plan, in an interactive session), `PROMPTS/quick_read.md` (`ab-test`), `finding_drift`, `budget.read_tokens` with `quick_token_cap` and its mutant (a run with a plan over the cap reported complete), and a `no-research` mutant (a fetch tool in the reading pass's task) that the tool-list check must catch, run on invented findings for `EX-` companies; the refresh suggestion (§1.6), written by code at the end of every `quick` run's last report, with a check that each such report ends with it (its companies, gains, costs and token figures from `tokens.json`, else the published baseline, else `N/A·NOT MEASURED`) and the mutants `refresh-dropped`, `refresh-unsourced` and `refresh-runs-itself` (it dropped, a token figure with no source, the refresh started); NEW (OQ 12b), `scripts/e2e_check.py`, the whole-system check, first on the S job's path (setup to run report, no model), run in central CI on every PR and extended by each later step that adds a layer's module |
| 5c (NEW, OQ 17; with step 5; needs `GLOSSARY.md` and §6.2's two newcomer branches, both from step 5) | the cold-newcomer arm of §6.3: `tools/newcomer.py`, `evalkit.py run --headless`, the five personas, `terms_check.py` and `JARGON.txt`, the three newcomer mutants |
| 6 | the contributor boundary: `/contribute`, the cold-auditor leak brief, the `SETUP.md` steps; `DATA_RE` gains `modules.lock.json` (`data/` came at step 4b); NEW, `CONTRIBUTING.md` with the condition of use and the inbound sentence, the same condition in `README.md` (OQ 2; 2a (a), amended 2026-12-20 to MITNC-1.0: contributed code arrives under the `LICENSE` terms, later versions may take other terms while it keeps the notice and Section 2, and no contributor signs anything, no CLA, assignment or DCO sign-off; a lawyer reads the wording before it ships), and the `new-info` PR kind (§5, 11a-ii (a) throughout); NEW, the set-scoped finding: `findings/`'s schema, `finding_check.py` at export and in CI (8c (i)(a), (ii)(a), (iii)(b)), its verdict recomputed by `criteria/evaluate.py`, with mutants for a holding field, a second set and a verdict that does not match its tests; NEW (5d), the two-edition rule on the catalogue (§3.3) and 5d (iii)'s line for a fork pinned to a removed version, with mutants for a third edition kept and the line left out |
| 7 | the research ports (P1; OQ 9b), then valuation-and-rank on step 3b's module; then the widened ports (OQ 9b): the repeat-failure check, the conduct-verification skill and the transcript renderer (§8.1) |
| 8 | `input.coverage-map`, `reasoning.coverage-worker`, `build_universe.py`; the export schema (OQ 8 (b): domain-level maps only, a per-company record refused, the company list a cited registrant list), tested at gate 1 and again at gate 7 |
| 8b (NEW, OQ 9a; after step 8) | the theme list, the graph check, the audit counter, in that order |
| 9 | `topic-rulings@0.1.0` on `dic-screen@0.1.0` (OQ 5b); the verifier eval under 9c's two gates: the house minimum on every change, the full bar (12+ invented cases across the three verdicts, two caught mutants, a cold read) before release |
| 10 | output renderers and the result bundle; the investment-case rule in Q and X, on by default and read from the operator's setting (6b; the `ab-test` arms include a fork with it off, whose tickets must say so); the tradebook schema, its reading list included, and an example (6a (c)); the notify renderer and the issue's body modes, its `s-report` event and `brief-notify.yml`'s S trigger included (16g (a)), `RUNNERS/notify.json` added to `DATA_RE` with its `harness-selftest.sh` case, with the docs that describe today's full-body issue; under 16a (b), the three channels, off |
| 11 | the content, brought to the release bar (P5): fixtures, sourced company facts as the per-company content of domain-level maps (never a verdict of central's own, never tied to a holding, OQ 8 (b)), DIC's default track of set-scoped findings on those companies (`dic-screen@0.1.0`, the findings `quick` reads: each passes `finding_check.py` as a contributed one does, its verdict DIC's, recomputed by code from its sourced values, never central's own judgement), rulings, eval cases, the history-derived ones included (§6.3); the bar, chosen (OQ 7): every set package with at least five fixture companies, one `SPLIT` and one all-N/A; and the search of §3.3 before launch (5c (iii)): every find whose full current text is read ships as a set, built and tested as step 4's sets are, the rest staying candidates; run on 2026-11-15: thirty-four of its sets join step 4, and what is left here is the six candidates' reads and a retry of the two finds not reached (criteria-detail §3) |
| 12 | a release rehearsal in a clean environment, every gate firing on its planted case. **The release is then the maintainer's decision.** |
| 13 (FUTURE, not designed; OQ 11a) | moving the re-derivation from gate 8 to the contributor, attached to the `new-info` path (§5, 11a-ii); until then it is gate 8, the maintainer's step (row 11a) |

<!-- link definitions used above -->
[cc-auth]: https://code.claude.com/docs/en/authentication
[cc-cloudenv]: https://code.claude.com/docs/en/cloud-environments
[cc-cost]: https://code.claude.com/docs/en/agent-sdk/cost-tracking
[cc-headless]: https://code.claude.com/docs/en/headless
[cc-routines]: https://code.claude.com/docs/en/routines
[gh-billing]: https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions
[gh-events]: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
[nbim]: https://www.nbim.no/en/responsible-investment/exclusion-of-companies/
[d1043]: https://daruliftaa.us/fatwa/1043/
[d1232]: https://daruliftaa.us/fatwa/1232/
[d1270]: https://daruliftaa.us/fatwa/1270/
[d1502]: https://daruliftaa.us/fatwa/1502/
[d1643]: https://daruliftaa.us/fatwa/1643/
[d413]: https://daruliftaa.us/fatwa/413/
[d715]: https://daruliftaa.us/fatwa/715/
[ftsey]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
[gh-notif]: https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications
[gh-secrets]: https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
[jvl]: https://www.jewishvirtuallibrary.org/anti-bds-legislation
[msci]: https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf
[msci-screened]: https://www.msci.com/index-methodology
[tx-808]: https://texas.public.law/statutes/tex._gov't_code_section_808.001
[usccb]: https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%202021%20(003).pdf
[d1339]: https://daruliftaa.us/fatwa/1339/
[d179]: https://daruliftaa.us/fatwa/179/
[d389]: https://daruliftaa.us/fatwa/389/
[d68]: https://daruliftaa.us/fatwa/68/
[d29]: https://daruliftaa.us/fatwa/29/
[d793]: https://daruliftaa.us/fatwa/793/
[fcna]: https://fiqhcouncil.org/investing-in-stocks/
[psx]: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf
[ss21]: https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
[6c11]: https://www.sec.gov/rules/final/2019/33-10695.pdf
[dco]: https://developercertificate.org/
[dfm-add]: https://assets.dfm.ae/docs/default-source/sharia/addendum-no-1-for-the-dfm-issuing-and-trading-shares.pdf
[dfm-std]: https://assets.dfm.ae/docs/default-source/Sharia/standard-no-1-standard-for-issuing-acquiring-and-trading-shares-english.pdf
[dib-1]: https://daruliftabirmingham.co.uk/?p=13208
[dib-2]: https://islamqa.org/hanafi/daruliftaa-birmingham/170579/what-is-the-permissible-level-of-debt-for-companies-to-have-in-order-to-invest-in-them/
[djim-live]: https://www.spglobal.com/spdji/en/documents/methodologies/methodology-dj-islamic-market-indices.pdf
[dsn-135]: https://www.idx.id/media/4lamitpn/135-saham.pdf
[fr-ir]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
[fsf]: https://www.fsf.org/licensing/contributor-faq
[ftseir-gr]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-idealratings-islamic-index-series-ground-rules.pdf
[ftsey-gr]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
[gh-d6]: https://docs.github.com/en/site-policy/github-terms/github-terms-of-service
[icla]: https://www.apache.org/licenses/icla.pdf
[mit]: https://opensource.org/license/mit
[ojk-en]: https://www.ojk.go.id/en/regulasi/Documents/Pages/POJK-8-2025/POJK%208%202025%20The%20Issuance%20of%20the%20Sharia%20Securities%20List%20and%20the%20Foreign%20Sharia%20Securities%20List.pdf
[osd]: https://opensource.org/osd
[osg]: https://opensource.guide/legal/
[psx-cur]: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan.pdf
[sc-my]: https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
[sc-sac]: https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
[secp]: https://www.secp.gov.pk/document/shariah-governance-regulations-2023-2/?ind=1695204925829&filename=Shariah-Governance-Regulations-2023.pdf&wpdmdl=49169
[sp-live]: https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-shariah-indices.pdf
[stoxx-guide]: https://www.stoxx.com/document/News/2026/March/stoxx_index_guide_20260313.pdf
[spsh-a]: https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20260820-1484595/1484595_sp-shariah-indices-update-20260820.pdf
[djim-a]: https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20260820-1484596/1484596_djim-indices-update-20260820.pdf
[gpfg-int]: https://www.regjeringen.no/en/documents/interim-ethical-guidelines-for-the-government-pension-fund-global/id3138527/
[gpfg-2022]: https://www.regjeringen.no/contentassets/9d68c55c272c41e99f0bf45d24397d8c/2022.09.05_gpfg_guidelines_observation_exclusion.pdf
[ojk-id]: https://ojk.go.id/id/regulasi/Documents/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri/POJK%208%20Tahun%202025%20Penerbitan%20Daftar%20Efek%20Syariah%20dan%20Daftar%20Efek%20Syariah%20Luar%20Negeri.pdf
[ojk-padk40]: https://ojk.go.id/id/regulasi/Documents/Pages/PADK-40-PADK04-2025-Pedoman-Penyampaian-Informasi-oleh-Emiten-atau-Perusahaan-Publik-dalam-rangka-Penyusunan-DES/PADK%2040-PADK04-2025%20Pedoman%20Penyampaian%20Informasi%20oleh%20Emiten%20atau%20Perusahaan%20Publik%20dalam%20rangka%20Penyusunan%20DES%20dan%20Pedoman%20Bagi%20Pihak%20Penerbitan%20DES.pdf
[ojk-page]: https://ojk.go.id/id/regulasi/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri.aspx
[ojk-padk40-page]: https://ojk.go.id/id/regulasi/Pages/PADK-40-PADK04-2025-Pedoman-Penyampaian-Informasi-oleh-Emiten-atau-Perusahaan-Publik-dalam-rangka-Penyusunan-DES.aspx
[ohchr-page]: https://www.ohchr.org/en/business/bhr-database
[usccb-fin]: https://www.usccb.org/about/financial-reporting

[dsn-40]: https://www.idx.id/media/njofsjwu/40-pasar_modal_syariah.pdf
[fr-ir-fs]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
[ftseir-guide]: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-idealratings-islamic-indexes-screening-guide.pdf
[psx-n244]: https://dps.psx.com.pk/download/attachment/271129-1.pdf
[secp-pr-0226]: https://www.secp.gov.pk/wp-content/uploads/2026/03/Press-Release-Feb-26-SECP-Revises-Shariah-Screening-Criteria-for-PSX-KMI-All-Share-Index.pdf
[secp-pr-0310]: https://www.secp.gov.pk/wp-content/uploads/2026/03/Press-Release-March-10-SECP-Approves-First-Independent-Shariah-Screening-Process.pdf
[deob-8522]: https://darulifta-deoband.com/home/ur/shares-investments/608522
[bnr-1967]: https://www.banuri.edu.pk/readquestion/144609101967/20-03-2025
[bnr-1599]: https://www.banuri.edu.pk/readquestion/144611101599/17-05-2025
[nq-dir]: https://indexes.nasdaq.com/Index/ExportDirectory
[tkbb-std]: https://tkbb.org.tr/upload/Pay%20Senedi%20I%CC%87hrac%C4%B1%20ve%20Al%C4%B1m-Sat%C4%B1m%C4%B1%20Standard%C4%B1.pdf
[seclk]: https://www.sec.gov.lk/wp-content/uploads/2026/02/Directive-on-Whitelist-Indices-dated-26th-February-2026.pdf
[cmda-r55]: https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
[msx-sg]: https://www.msx.om/MSMDOCS/downloads/en_1701852937802_MSX%20Shariah%20%20Index%20rulebook%20E%20Updated.pdf
[joif-271]: https://www.aliftaa.jo/decision/608/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-271-%D8%AD%D9%83%D9%85-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D8%A9-%D9%81%D9%8A-%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AE%D8%AA%D9%84%D8%B7%D8%A9
[bbi-sase]: https://bbi.ba/pravna-lica/investicije/bbi-sase-lista-kompanija/
[nifty-m]: https://www.niftyindices.com/Methodology/Method_NIFTY_Equity_Indices.pdf
[solwess-gl]: https://solactive.com/downloads/Guideline-Solactive-SOLWESS.pdf
[iifa-63]: https://iifa-aifi.org/en/32438.html
[almq]: https://almaqased.net/wp-content/uploads/2026/financial-statements-study-2025.pdf
[alrc-ar]: https://alrajhi-capital.sa/shariah-group/about-us-guidelines
[kib]: https://www.kib.com.kw/dam/jcr:88db2f32-61a8-49a9-a855-bf5e6aff1325/KIB%20FATWA%20BOOKLET%2018x25-June%202024.pdf
[cham-shares]: https://chambank.com/storage/documents/sharia-fatwas-shares.pdf
[bisb-fatawa]: https://www.bisb.com/sites/default/files/Fatawy-Booklet.pdf
[ri-page]: https://www.ratingsintelligence.com/shariah-screening.html
[msfa]: https://musaffa.com/screening-methodology/
[isl-annex]: https://pic.islamicly.com/certificate/islamicly/Islamicly_Shariah_Stock_Screening_Certification_English.pdf
[edge-sc]: http://www.edgeamc.com/pdfs/EDGEALAMIN/shariah-charter.pdf
[albc-tc]: https://www.albilad-capital.com/Documents/Albilad%20Freestyle%20tc.pdf
[mthq-p]: https://www.meethaq.om/en/about/Documents/Prospectus_Meethaq_Equity_Fund_EN.pdf
[taurus-sid]: https://www.taurusmutualfund.com/sites/default/files/2025-11/SID_Ethical_Fund.pdf
[egx33]: https://www.egx.com.eg/getdoc/0e67f39a-9db6-4608-8b38-7f9f6b553841/EGX-33-Shariah-Index-english-2024.aspx
[sat-funds]: https://www.saturna.com/products/halal-funds
[hfcp-103]: https://www.darifta.ps/majles/show.php?id=201
[hfcp-218]: https://www.darifta.ps/majles/show.php?id=450
[hfcp-list]: https://www.darifta.ps/majles/indexmaj.php
[secp-sro1348]: https://www.secp.gov.pk/document/notification-sgr-shariah-screening/?wpdmdl=49194
[secp-sro1351]: https://www.secp.gov.pk/document/sro135112023-dated-22-09-2023/
[secp-notifs]: https://www.secp.gov.pk/laws/notifications/
[snbc-tc]: https://snbcapital.com/documents/529288/0/SNB+Capital+Saudi+Dividend+Equity+Fund+T%26Cs.pdf/e5344927-502c-d516-ab9e-760df3261864?t=1788436238422
[riyc-tc]: https://www.riyadcapital.com/documents/671358/4383999/016.pdf/ae37a406-710a-14fe-5869-11b7ecd0c1bf?t=1792476934376
[alnm-tc]: https://alinmacapital.com/-/media/Project/Alinma/PDF/Endowment-Investment-Funds/fundamental-changes/non---fundamental-changes-to-Alinma/0511-1-01-002.pdf
[drys-tc]: https://web.derayah.com/wp-content/uploads/2023/10/Derayah-Saudi-Equities-Fund-TnC-1026-.pdf
[dryo-tc]: https://web.derayah.com/wp-content/uploads/2024/08/Derayah-Opportunistic-Saudi-Equity-Fund-TnC-1026-.pdf
[alqi-pcma]: https://www.pcma.ps/wp-content/uploads/2022/03/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D9%82%D9%85-1-%D8%A8%D8%AE%D8%B5%D9%88%D8%B5-%D8%B6%D9%88%D8%A7%D8%A8%D8%B7-%D8%A7%D9%84%D9%85%D8%A4%D8%B4%D8%B1-%D8%A7%D9%84%D8%A5%D8%B3%D9%84%D8%A7%D9%85%D9%8A-%D9%84%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%AF%D8%B1%D8%AC%D8%A9-%D9%81%D9%8A-%D8%A8%D9%88%D8%B1%D8%B5%D8%A9-%D9%81%D9%84%D8%B3%D8%B7%D9%8A%D9%86.pdf
[pcma-instr]: https://www.pcma.ps/%D8%AA%D8%B9%D9%84%D9%8A%D9%85%D8%A7%D8%AA-%D8%A7%D9%84%D8%A3%D9%88%D8%B1%D8%A7%D9%82-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9/
[bse500sh-m]: https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf
[askim-46129]: https://askimam.org/public/question_detail/46129
[ahsa-2024-12]: https://alhilalsa.com/wp-content/uploads/2025/05/AHSA-Shariah-Compliance-Screening-Report-December-2024.pdf
