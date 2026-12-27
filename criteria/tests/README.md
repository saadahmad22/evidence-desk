# `criteria/evaluate.py`'s tests

`python3 criteria/evaluate.py --selftest` runs everything here; `harness-selftest.sh` runs it too, with three source-edit
mutants on copies.

## What is here
- `cases.json`: the invented companies (`EX-CO1` to `EX-CO11` and their variants) and their expected results, from
  `design/criteria-detail.md` §5 and §7. Each case names its sets, its policy line, buy or held, and its expected combined
  status, `DIFFERS` lines (with `against`) and lead statuses. `differs: null` means the design does not pin them for that
  case.
- `sets/`: **test fixtures, not packages** (the overlays and `fixture-b11` are described below). Each holds the values the design states for one set, and only the fields the
  cases use. A field the design does not state is left out (absent). It is never invented. The real packages are
  `criteria/sets/` (`dic-screen`, `fcna`, `aaoifi-ss21`, from §8.3 step 3). The rest (`psx-meezan`, `msci-islamic-m`,
  `ftse-yasaar`, `dfm-shares`) are built, each read in full, at step 4 part 3. When a package is built, the cases that
  name it run on it too (`--real`).
- `selftest_evaluate.py`: the cases; the policy-line table (`--check-policy`'s exits, the ranked-ethics variant, `+local`);
  `resolve`'s eight-row table; `summary_line`'s four lines, byte for byte; canonical form and tree comparison; the `--plan`
  rows the mutants turn on; B6 under nesting; the at-buy case; conduct under the grouped example. Then every mutant in
  `MUTANTS`, each of which must fail the check the design names for it.

## Open terms with nothing below them (§C5)
An interim the engine applies mechanically is applied: candidate windows, both readings, counted, or "as B<n>". An interim
that says the axis is unscreened (§C5's default, and DIC-Q3's and DIC-Q5's own words) drops that test, and the lead's
result lists it under `unscreened`, so it is never hidden. A `N/A·NOT SOURCED` block that nothing below fills is listed the
same way. Any other interim is not guessed: the test reads `BORDERLINE` (hold, never add). A stated value beside an open
term that qualifies a sub-case (DIC-Q2) stays the value.
An open term whose interim says `unscreened` and that sits beside a stated value (PSX-Q3, PSX-Q6) or beside a field
the loader does not read (B7's `sectors`: PSX-Q5, FTSEY-Q2, FTSEY-Q5) is never ignored: the test cannot read PASS, the axis is
listed under `unscreened`, and a FAIL on the stated lines still stands. An interim the engine does not apply (FTSEY-Q4) is listed under
`unapplied`, and changes no verdict. Only an interim that says to apply the stated value literally (DIC-Q2) is no qualifier.

## Overlays, B7 entries and B11 (step 4b part 1)
- `ethics-defence`, `ethics-sfr` and `fixture-b11` are fixture overlays (`binding: overlay`). The two scaffolds carry only the
  invented operator values the design marks *(op)*: defence above 5% of revenue, and 350 homes (the ROAD Act pick). The
  other menu picks and `entity_scope`s are applied as patches in a case (`patch`), never stored as a second set.
- `fixture-b11` reads the invented dated list `TESTS/fixtures/lists/fixture-list-2026.json` (`FIXTURE-LIST/2026`). The engine
  never fetches. A case passes the snapshot in with `list: true` and a `today`. Past `max_age_days`, or with no snapshot, the
  result is `ACTIVITY-UNRESOLVED`. A near match (the same name but for a suffix) is held, never failed.
- A B7 `share` or `count` comparator states when the activity is excluded (`>` 0.05). This is the opposite of B1-B4.
- `primary_purpose` reads the company's `main_activity` (every invented company carries one, `other` where no vocabulary
  activity is its main one). An undefined primary purpose with "both readings" as its interim is decided only where the
  largest segment and "more than half of revenue" agree.
- `main_activity: unclear` holds every test of a line the filing describes. An `any_tie` test fails on a main business, and is otherwise held until the
  run records whether there is a tie.
- B7's `no_id` lists what a set names and no activity id covers: it is printed as unscreened, and B7 cannot read PASS beside it.
- A revenue share whose line is not in the run holds (`ACTIVITY-UNRESOLVED`) unless the filing's segments reconcile to total
  revenue (`revenue.segments_reconcile`), when a missing line is zero.

## Package fixtures and the release bar (§8.3 step 11, part 1)
Each package on `main` carries its own fixture companies in `criteria/sets/<id>/<ver>/fixtures/cases.json` (DESIGN.md
§2.1's `fixtures/`), in this file's shape: invented `EX-` companies, every figure invented, and cases whose `combined`, lead
statuses and per-test statuses are what `evaluate.py` computes on the real packages. `criteria/fixture_bar.py` refuses a
package below the bar (OQ 7, chosen): five companies run under it alone, one `SPLIT`, one all-N/A, each counted from the
computed result, never from a label; and a stale fixture. `--selftest` refuses seven mutants per package (four companies,
no `SPLIT`, no all-N/A, a `SPLIT` declared but not computed, a stale status, a non-`EX-` name, a set not on `main`).
- **A `SPLIT` is a status of two or more sets** (DESIGN.md §3.7): one set alone never splits. Inside one set, an open term
  read both ways that straddles its line is `BORDERLINE` (`EX-DIC5` on DIC-Q3, `EX-FCNA3` on FCNA-Q2, `EX-FCNA4` on
  FCNA-Q1's candidate windows). So a package's `SPLIT` fixture is one company under `all` with the package and one other
  package on `main`, the package on one side: `EX-DIC7` (`SPLIT·dic-screen` beside `fcna`, DIC's B4 floor), `EX-FCNA7`
  (`SPLIT·fcna` beside `dic-screen`, operating leases), `EX-AAO5` (`SPLIT·aaoifi-ss21` beside `fcna`, AAOIFI's floor).
  `aaoifi-ss21` has no open term, so it has no straddle fixture.
- **All-N/A** is a company with no figure in the run: every test the package states is `N/A·NOTFOUND`, and so is the
  combined status. A block the package leaves `N/A·NOT SOURCED` is listed as unscreened, as above.
- A package added later (step 4 part 3) is refused by the bar until it brings its own `fixtures/`.

## Waiting for later steps
- B5 amounts, disposal lines and the fund-holdings calculator; the tuned `+local` verdict line (`EX-ETH7`); `gpfg-ethics` and
  the 14b packages; the `digest` sentence for `EX-ETH1`. These are step 4b's later parts.

## The step-3 packages against the design's examples (`--real`, printed, not gated)
`selftest_evaluate.py --real` runs every case whose sets all exist under `criteria/sets/` and prints each difference. 28 of
the 30 cases match the design. The engine is not the cause of the two that differ:

| Package field | The package says | The design's examples assume | Cases it moves |
|---|---|---|---|
| B7 / B8 | the sets' own words, no `entries` / `items` | entries per activity (`act_insurance_conventional`) and per item | `EX-CO7`, `EX-CO6d` |

That reading is step 4b's (the packages' entries). Two earlier package readings now agree with the design: `fcna` B2 counts
deposits only (`FCNA-Q3` decided by FCNA-C2's wording in context, `rulings/deposits.md`), and `dic-screen` B4b's formula
(`DIC-Q3`) is read both ways, decided where the two agree, a straddle `BORDERLINE`. A difference is never settled by
changing a case.

## Layers: `dic-screen + topic-rulings` (step 9a)
- `sets/topic-rulings/` is a fixture layer (`extends: dic-screen@0.1.0`) holding only the values design/criteria-detail.md §5
  (2), (3) and §6 state: B2 fills `DIC-Q1` (loans and notes counted, a fixed-rent lessor receivable and a fixed-price
  instalment receivable not), B3 counts music and collected late charges.
- `find_sets` merges a layer onto its parent (`merge_layer`): one column, `DIC + topic-rulings`, whose lead result carries
  `layered`, each block labelled "the template's ruling". A layer never applies alone, never sets a threshold, a
  comparator, a denominator or a window, never fills a term its parent does not hold open, and never reclassifies a line the
  parent already counts, excludes or holds open (`layer:*` checks).
- Cases `ex-co2-dic-tr` (B3 4.4%) and `ex-co3-dic-tr` (B2 13.0% / 14.4%) pin the design's `+ topic-rulings` rows to the
  figure; `ex-co3-dic` pins DIC's own 25.0% / 27.8%. Mutants: `layer-ignored`, `layer-fills-wrong-way`,
  `layer-overwrites-parent`, `layer-moves-threshold`.

## A numerator that holds an unscreened term never reads PASS (2026-12-22)
A tested block (B1, B2, B3, B10) whose numerator holds a term the engine does not screen reads `BORDERLINE`, never `PASS` and
never a silently dropped test: an `open_lines` entry whose interim is `unscreened` or `unapplied` (the lines are not
counted), or a numerator open term whose interim says `unscreened` (PSX-Q6, NTASIS-Q2). A `FAIL` on the stated lines never
moves. A numerator open term whose interim is `unapplied` beside stated lines holds the block too (2026-12-22, after the sets 20-25
verify): the engine cannot tell a term that restates the stated lines from one that adds lines, so it fails closed. Selftest
`gap:numerator-unapplied-tkbb-shares`, mutant `numerator-unapplied-passes`. Selftest `gap:numerator-unscreened-*`, mutant
`numerator-open-passes` (the old drop).

## Two parts in one test (`jo-iftaa-ase`)
`joint:*` checks on an invented set: B1 and B2 summed over book equity (`joint_with`), B3's revenue lines beside its
`expense_lines`, each read as the sum and as each part (`joint_reading: sum_or_each`, decided only where both agree), a book
equity at or below zero, and an unread line, which is never a zero. Mutants: `parts-ignored`, `joint-second-part-dropped`,
`joint-sum-only`, `book-equity-sign-ignored`, `unread-part-passes`, `null-line-is-zero`.
