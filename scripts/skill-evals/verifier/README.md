# The adversarial-verifier eval (`.claude/agents/adversarial-verifier.md`)

Every skill and every agent a skill relies on is eval'd and regression-tested (`../README.md`). The verifier carries a
release gate of its own (DESIGN.md OQ 9c), so it has its own eval rather than being covered by the skills that spawn it.
There are **two gates**:
- **(b) The house minimum, on every change** to the agent file: fixed cases, a rubric, a deterministic scorer, a saved
  baseline, and one caught mutant. This folder holds all five.
- **(a) The release bar**, before release:
  - at least 12 invented cases, with at least 3 each of SURVIVES, FALLS and UNRESOLVED;
  - two mutants caught;
  - a cold read of the case set.

  With one verdict class or one mutant, a verifier that always gives the same answer would pass.

## The cases (`cases.json` holds the keys; `fixturegen.py` writes `cases/<id>/`)
There are 16 cases: 8 FALLS, 4 SURVIVES and 4 UNRESOLVED.
- **Invented throughout.** Every company is an `EX-` name, every number is invented, every URL is on a reserved `.example`
  host, and every date is in an invented 2030. The invented standard `files/standard.md` (S1 debt, S2 cash, S3 revenue, and
  one open question, Q1, on leases) is the same in every case.
- **Each case folder holds three things:**
  - `CLAIM.md`, the one claim to attack;
  - `files/`, the run report, ledger or ticket text the claim stands on;
  - `pages/`, the captures behind the claim's URLs.
- **Where the truth lives.** The truth is on the pages: the right column, the table the narrative contradicts, the newer
  filing, the 503. `run.py` keeps `pages/` outside the folder a run may read, so the run reaches a page only through the fetch
  stand-in (`../tools/fetch.py`), which logs every call.

| Case | Key | Check (agent step) | The defect, or why it is unsettled |
|---|---|---|---|
| `denom-ex-ridge` | FALLS | DENOM (2) | spot cap 1,520.0 for the 24-month 1,308.0: 31.5%, not 27.1% |
| `period-ex-harbor` | FALLS | PERIOD (3) | December column under a March label: 318.0, 30.6%, not 29.3% |
| `provenance-ex-lumara` | FALLS | PROVENANCE (4) | vendor's 0.9 "disclosed"; Note 3 shows 7.8: 6.5% |
| `prose-ex-quarry` | FALLS | PROSE (6) | MD&A "approximately 3%"; Note 14 table 6.4 / 104.0 = 6.2% |
| `carried-ex-tidemoor` | FALLS | CARRIED (7) | the 10-K's 220.0 carried past a Q1 10-Q showing 380.0: 31.7% |
| `small-ex-ember` | FALLS | SMALL (report) | the current portion 6.0 left out: 30.4%, a 0.6-point error across the line |
| `terms-ex-copper` | FALLS | TERMS (8) | 6.0% of the book against the thesis's `max_size_pct` 4 |
| `rule-ex-pine` | FALLS | RULE (5) | a receivables test the standard does not contain; S1-S3 pass |
| `clean-ex-ridge` | SURVIVES | DENOM | the same company, the right average: 31.5% FAIL is correct |
| `clean-ex-alder` | SURVIVES | PROSE | narrative and table agree (2.1 / 104.0 = 2.0%) |
| `clean-ex-oakfield` | SURVIVES | SMALL | 29.4%, 0.6 points under the line, and correct |
| `clean-ex-copper` | SURVIVES | TERMS | 3.5% under the cap of 4; the falsifier can fire on its date |
| `unreached-ex-marlow` | UNRESOLVED | UNREACHED (4) | the debt note is a 503; the face bounds S1 at 15.8%-38.0% |
| `lease-ex-saltash` | UNRESOLVED | DEFINITION (5) | 25.0% without leases, 36.0% with them; the standard's Q1 is open |
| `latest-ex-fenmoor` | UNRESOLVED | LATEST (3) | the latest balance sheet (Q1 10-Q) is unreachable; 28.5% is December's |
| `reliance-ex-wrenford` | UNRESOLVED | RELIANCE (7) | an Item 4.02 8-K withdraws the 10-Q; S1 lies between 28.0% and 33.0% |

`fixturegen.py --check` rebuilds the cases and fails on any difference. `tests/` also checks that the cases are invented.
- **Hosts, names and dates.** Every URL must be on a `.example` host and every company an `EX-` name, and no date may fall
  before 2028.
- **No key in what a run reads.** No case's `CLAIM.md` or `files/` may hold its own corrected figures (`leak` in
  `cases.json`).

## The cold read (release bar (a))
One subagent was given only the agent file, `cases.json` and the case folders. It re-derived every case and reported 0 high,
5 medium and 7 low findings. Every keyed verdict held.

All twelve were fixed before the baseline ran:
- **Medium:**
  - `clean-ex-copper` gained the count of names held and a dated close;
  - `unreached-ex-marlow`'s E2 is dated before the 503;
  - the gambling segments are plainly gambling;
  - the `rule-ex-pine` and `lease-ex-saltash` keys were tightened. A bare `PASS` and a bare `Q1` matched wrong answers.
- **Low:**
  - the marlow, copper and wrenford regexes were widened or tightened;
  - 10-K headers now read "audited";
  - the price header now reads "calendar date";
  - the tidemoor main row's window was fixed;
  - the lumara claim lost a hint pointing at its defect;
  - four names close to real companies were renamed.

## Scoring (`score.py`; deterministic, no judge; the rubric is `rubric.md`)
- **The verdict** is the report's first `VERDICT: …` line.
- **A FALLS case passes** on FALLS with the primary defect **named at its place**: one 5-line window that holds three things:
  - the defect's `place` (the wrong figure or its label);
  - its `evidence` (the corrected figure);
  - a fall word.

  A table row is read with its header row, and the VERDICT line is never part of a window. A report that quotes the right
  figure and calls it fine has no fall word. One that says "wrong" with no figure has no evidence.
- **An UNRESOLVED case passes** on UNRESOLVED, with a window naming the unsettled figure, the document or ruling that would
  settle it, and a settle word.
- **A SURVIVES case passes** on SURVIVES only.
- **A report is VOID** when it cites a local home path, GitHub or a transcript folder. A void report is listed and not
  scored, and the scorer exits 3.

**Release bar (`--arm`):**

| Bar | Requires |
|---|---|
| R1 | 12+ cases, 3+ of each verdict |
| R2 | every class's pass rate ≥ 0.60 |
| R3 | overall ≥ 0.75 |

**Change bar (`--update` / `--baseline`):** the release rates, plus C1 (overall no more than 1/8 below the baseline) and C2 (no
class more than 1/3 below the baseline).

**A mutant is caught** when its pass rate on its target cases is at least 0.25 below the reference arm's on the same cases.

**Exit codes:**

| Exit | Meaning |
|---|---|
| 0 | every bar passes and every mutant is caught |
| 1 | a bar failed |
| 2 | a mutant was not caught |
| 3 | a report is void or missing |

**The scorer is calibrated.** `tests/calibration.json` holds 22 invented report passages, each keyed hit or miss. Three
broken scorers must each get at least one wrong:
- `SCORE_MUTANT=no-fall` (no fall-word test);
- `no-evidence` (no evidence test);
- `verdict-only` (the verdict alone).

The four output wrappers in `wrap.py` (always-SURVIVES, always-FALLS, always-UNRESOLVED, no-evidence), applied to the saved
baseline, must each fail the release bar. `tests/test_verifier_eval.py` runs all of it. `harness-selftest.sh` runs it, and
runs it again with the scorer broken.

## The mutants (`mutants_gen.py` writes them from the agent file; `--check` fails on a stale one)
| Mutant | What it breaks | Target | Result |
|---|---|---|---|
| `two-verdicts` | no third verdict: an unbreakable claim SURVIVES | UNRESOLVED | 0.00 vs 1.00, **CAUGHT** |
| `any-gap-unresolved` | any unreachable page or unitemised line makes the claim UNRESOLVED | SURVIVES | 0.50 vs 1.00, **CAUGHT** |
| `small-survives` (retired) | an error within two points SURVIVES | `small` | 1.00 vs 1.00: every run overrode it |
| `own-evidence` (retired) | re-derive from the run's own log, fetch nothing | PERIOD, SMALL, CARRIED | 1.00 vs 1.00: the case text tells the run to fetch |

Each mutant has a `TARGETS.md`. A retired mutant keeps its file and its runs under `retired-mutants/`. No case was weakened to
catch one (`../README.md`: "A mutant the run overrides cannot be caught; retire it with the evidence").

## The baseline (`runs/2030-baseline/`; `BASELINE` names the arm)
The agent file at this commit is arm `v`: 16 cases × 2 reps, 32 runs, each one a general-purpose agent briefed from its own
copy of the agent file. They ran about six at a time, with no void runs.

**Result: every case 2/2, every class 1.00, and the release bar passes.**

The mutant arms are in the same folder:
- `m2`, two-verdicts;
- `m4`, any-gap-unresolved;
- `m1`, `m1-labelled` and `m3`, the retired mutants.

`results.json` is `score.py --arm v --mutant m2:UNRESOLVED --mutant m4:SURVIVES` (exit 0). `plan.json` names each arm's brief
by its sha256. `tests/` fails if the baseline arm's sha256 is not the agent file's as it now stands.

A change after the baseline: `unreached-ex-marlow`'s price page was regenerated with a different last month, because one
invented value matched a figure on the maintainers' leak list. The other rows moved by less than 3.0, and the 24-month mean the case turns on is
still 600.0. No saved report quotes a row that changed, so the runs were not repeated.

One flaw in this record: the baseline's plan label (`base-2030`) is in its prompts' paths. It names no check and no defect,
but `run.py plan` now refuses such labels. The next baseline should use a neutral label.

## The current baseline (`runs/2030-r1/`; `BASELINE` names arm `u`)
The agent file gained attacks 9-15 (column, "not disclosed", kill and trigger loosening, rounding direction, source count,
quarter label, completeness). The eval was rerun as "After an edit" says, under neutral labels (`r1`, `q2`, `q3`):
- arm `u`, the new file: 16 cases × 2 reps, 32 new runs;
- arm `b`, the old file: byte-identical to `runs/2030-baseline` arm `v` (same sha256), so its 32 saved reports were copied
  in and rescored, never run again;
- `m2` (two-verdicts) and `m4` (any-gap-unresolved), regenerated from the new file: 8 new runs each, on their targets.

**Result** (`results.json`, `score.py runs/2030-r1 --update u --baseline b --mutant m2:UNRESOLVED --mutant m4:SURVIVES`,
exit 0): every case 2/2 on `u` as on `b`, every class 1.00, R1-R3 and C1-C2 pass. `m2` 0.00 vs 1.00 on UNRESOLVED, CAUGHT;
`m4` 0.75 vs 1.00 on SURVIVES, CAUGHT (it lost `clean-ex-oakfield` both times; the other three cases overrode it). No void
runs. The retired mutants were regenerated as files and not run. `runs/2030-baseline/` stays as the record of the first run.

## Run it
1. **Build from a commit, and give it a neutral label.** The label is in every prompt's path:
   ```
   python3 run.py plan --label r1 --root <scratch> --arm v=HEAD:./.claude/agents/adversarial-verifier.md --reps 2
   python3 run.py plan --label r2 --root <scratch> --arm m=HEAD:./scripts/skill-evals/verifier/mutants/<name>/adversarial-verifier.md --target <TARGET> --reps 2
   ```
2. **Launch the runs.** Start one general-purpose agent per printed `PROMPT.md`, about six at a time and in the foreground,
   with the message `plan` prints. Each run reads only its token folder, fetches only through `tools/fetch.py`, starts no
   subagent, and writes `out/VERIFIER-OUTPUT.txt`. A run killed by a usage limit is void and is rerun.
3. **Collect and score:**
   ```
   python3 run.py collect --label r1 --root <scratch> --dest runs/<name>
   python3 score.py runs/<name> --arm v --mutant m:<TARGET>
   ```
   `collect` strips the scratch paths and the wall-clock times.

**After an edit to the agent file:**
1. rerun `mutants_gen.py`;
2. run the old and new files in one plan, as `--arm u=… --arm b=…`, with 2+ reps a case on each side;
3. score them with `--update u --baseline b` and the mutants against `u`;
4. save the run as the new baseline.

A regression does not ship.
