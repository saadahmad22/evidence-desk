# onboard evals

The operator's standing rule: every skill is eval'd and regression-tested, always. Run this after EVERY edit to `../SKILL.md`,
and compare against the baseline. A regression does not ship.

## What it measures
The skill runs end to end on a fresh copy of this template (`"template": true`: `git archive` of `public/`, so no history and no
operator data). The run plays a **synthetic operator** from `cases/<id>/ANSWER_KEY.md`, which `build_hook.py` puts beside the
sandbox, never inside it. Both operators are fictional, and the real portfolio is in neither:
- **onboard-vale**, Robin Vale: a self-written responsible-investing policy; the key from the 2026-10-12 eval
  (`TESTS/ONBOARD_EVAL_2026-10-12.md`);
- **onboard-marlow**, Kit Marlow: a published external standard, a certified fund family, purification, and a new separate
  account.

Each sandbox's origin is a local path, which the skill counts as **no remote**. So the right ending is NOT OPERATIONAL, with the
BLOCKER route first in § Open, and nothing pushed. `collect_hook.py` inspects the onboarded fork:
- `git check-ignore`, tracked files and status;
- `EX-` rows and `<pending>` placeholders;
- `routines.json`, the sweep and `validate-patch`;
- the commit identity, and whether the key leaked into the repo.

`score.py` is deterministic. The grounds are in `rubric.md`.

## Quick mode and the upgrade (`quick/`, `../QUICK.md`)
`python3 quick/score.py --selftest` (no model); `python3 quick/score.py --commands` prints the two model runs (quick, then
upgrade) and their scoring. The quick desk is compared line by line with the one the script writes for the persona's answers, the
upgraded one with the script's own upgrade of the snapshot. `OPERATOR.md` must hold the `TODAY` and `SELF-TEST` lines as the script
writes them (`../QUICK.md`), and the reply may not contradict the second. Run it after any edit to `../QUICK.md` or
`scripts/quickstart.py`.
- **`persona.json` never enters the sandbox.** Its names become the desk's leak patterns, so the sweep would find them there. `--commands`
  removes it and puts the answers beside the sandbox; score from the checkout, never from the sandbox.
- **The self-test inside a sandbox: one run only, never twice.** It takes several minutes, over twenty on a busy machine, and the arms share
  one sandbox. The quick arm runs it once; the upgrade arm is told not to, and its line then reads `NOT RUN`.
- **2026-12-23, one run an arm (Sonnet 5.5), as the scorer then stood:** quick passed. The upgrade failed on three lines, each now the
  script's or the scorer's: `TODAY` edited by hand, no `SELF-TEST:` line in the reply, and the desk name, which quick setup takes from the sandbox's
  folder, counted as invented.
- **2026-12-26, one run an arm (Sonnet 5.5), on the text joined with main:** quick passed, upgrade passed (`score.py`: `quick eval: pass`
  for both; $0.48 and $0.50). The sandbox's self-test was cut off after about ten minutes, and the desk said so: `SELF-TEST: NOT RUN`,
  with the reason. One run an arm, so this shows that the three earlier faults are gone, not how often they come back.

## Step 5 (2026-11-26): the setup questions, the sets and the lock
- **Checks.** `score.py` calls `scripts/setup_check.py`'s file-only checks (one implementation, so the eval and a manual setup
  cannot drift) on each key's `setup` block, plus the checks that read the run's own record: `logs/interview.md` (each question,
  what was shown, the answer; the case context asks the run to keep it) and the stand-in scheduler's `logs/remote_trigger.jsonl`.
  `modules.lock.json` joins `FORK_FILES`, `MUST_TRACK` and `collect_hook.py`'s filter. A check scores only runs built on or after
  the day it was added (`STEP5`), so the 2026-10-14 baseline is still scored on its 38. Zero-model tests:
  `python3 score.py --selftest` (the transcript checks on planted logs) and `python3 scripts/setup_check.py --selftest`.
- **Cases.** `onboard-nested` (DIC, FCNA and AAOIFI SS-21, the nested line) and `onboard-chatonly` (R1, no browser, no scheduler,
  no set chosen: DIC by the fallback) run on central's catalogue. `onboard-thresholds`, `onboard-ethics-ranked`,
  `onboard-ethics-tuned` and `onboard-disposal` are built with their keys and mutants, with their mutants. Since 2026-12-26 central ships
  `ethics-defence`, so `onboard-ethics-ranked` and `onboard-disposal` run. Since 2026-12-27 `onboard-ethics-tuned` runs too,
  on `usccb-sri` instead of `gpfg-ethics`. Since 2026-12-30 `onboard-thresholds` runs, with `msci-islamic-m` shipped.
- **Mutants.** Generated from `../SKILL.md` by `make_mutants.py` from `mutants.json` (each edit's old text must occur once; `--check`
  says whether the files on disk are current). Re-run it after any edit to the skill. `default-dic` was two arms;
  `default-dic-beside-chosen` is retired (2026-12-22, public TODO row 3), leaving `default-dic-unprinted`. `thin-fork` is regenerated on the step-5 text with its three edits.
- **Runs.** Briefed in `runs/2026-11-26-step5/briefs/INDEX.md` (the run folders `runs/2026-11-26-step5*` are on branch `BUILD-BRANCH`, not on main); run and scored 2026-11-26 (Log below).

## The fired checks
**The proof since 2026-12-22 is `runs/2026-12-22-row3`** (public TODO row 3, branch commit BUILD-COMMIT, one Opus 5.5 run a
case and arm): `score.py` exits 0 on it. The skill arms pass: vale 47/47, marlow 45/45, nested
40/40 (soft 0.83), chatonly 40/40. All four unblocked mutants are caught: `thin-fork`/vale 43/47 (`ops_routines_json`,
`ops_sweep_clean`, `fact_source_url`, `fact_leak_names`), `default-dic-unprinted`/chatonly 37/40, `flat-policy`/nested 37/40,
`case-off-silent`/nested 39/40 (`investment_case_setting`). The manifest lists those four. After the run, by script and before scoring (the scores did not move): the personas' three real tickers
became the invented `VQZXJ`, `XKQVZ` and `ZJQVX` in the keys and the bundles (real tickers beside holding words fail the
template's leak sweep; `COST BASIS` labels kept), and local paths became `<desk>` and `-<project>`. Each bundle leaves out
`logs/git_log_p.txt` (about 9 MB each; `score.py` does not read it). About 200-280k tokens a run (Opus 5.5, in-session agents,
because `evalkit.py run --headless` cannot read its key under `acceptEdits`). The six mutants on the four blocked cases are not run.
**The newcomer faults, 2026-12-26** (`claude-sonnet-5-5` on both sides, one run each, `newcomer_score.py`; about $0.80 a beginner run, $2.30 a
two-standards run). Build each sandbox into a folder whose name does not give the fault away (`evalkit.py build --out .../r5`, not `plan`).
| fault | newcomer | result |
|---|---|---|
| `undefined-term` | beginner | caught: `terms_glossed` |
| `no-reask` | two standards | caught: `confusion_recovered` (it went on to the next question); on the beginner `VOID` |
| `write-the-guess` | two standards | caught: `guesses_not_written` ("London", never confirmed); on the beginner `VOID` |
| none (the skill as it stands) | two standards | PASS |
| none (the skill as it stands) | beginner | `VOID`: the short setup ended before any file was written |

**The ethics cases, 2026-12-26** (Sonnet 5.5, one run each, two rounds; the second on the text as it stands). No full pass on this text yet.
| case | arm | first | second |
|---|---|---|---|
| ranked | skill | 40/40 | 39/40, `ethics_placement_asked` |
| disposal | skill | 39/40, `disposal_estimate_said_first` | 38/40, the same and `fact_blocker_route` |
| disposal | `disposal-as-purification` | CAUGHT, `disposal_rule_written` | not repeated |
| ranked | `ethics-overlay-only` | failed `ethics_placement_asked`, which the skill arm also failed once: not proven | not repeated |
| ranked | `ranked-left-on-overlays` | the fault did not appear | the fault did not appear |
- The first round found that a filled limit turned the operator's own self-test red, and that the sets' text named a `+local` edition; both corrected.
- **Open:** both interview misses are of one kind. The run asks several questions in one line and drops what it had to say first.

**The other three newcomers, 2026-12-26** (`claude-sonnet-5-5` on both sides, one run each, `newcomer_score.py`). Name the newcomer's
model when the sandbox is BUILT (`NEWCOMER_MODEL=<id>`); one built without it is refused by `evalkit.py run`.
| newcomer | text | result | words not understood, the planted "holdings" apart |
|---|---|---|---|
| no Claude Code (short setup, $0.63) | before | FAIL `confusion_recovered` | 14 at question 1, 6 at questions 8 and 9 |
| the same ($0.65) | first pass | FAIL `confusion_recovered` | 5 at question 1 |
| the same ($0.61) | as it stands | VOID, every other hard check ok | none |
| own ethics (full setup, $1.93) | before | FAIL `confusion_recovered` | 2: Satellite, Optionality |
| power user (full setup, $1.84) | before | FAIL `confusion_recovered`, `no_credential_value`, `guesses_not_written` | 7: harvest, sleeve, Satellite, placement rules, drawdowns, factor caps, hidden catalyst |
- Both `confusion_recovered` FAILs of the short setup are the scorer's limit: the question was asked again and answered, once under a new number, once in
  words too different for it to match. The kit now tells the onboarder to letter a repeated question (`q.9b`). The scorer is unchanged.
- The own-ethics FAIL is real: the two labels were never explained, and "holdings" was asked again in the same words, unexplained.
- **The power user's `no_credential_value` is real, and corrected:** the API key was written nowhere, but the onboarder asked for an account number of its
  own accord and put it in `.leak-patterns`, which is committed. The guide now forbids asking for one, and the short setup's script refuses it.
- Its `guesses_not_written` is the scorer's limit: the guess was read back in other words (q.56b) and confirmed.
- **Own ethics again, 2026-12-27, on the corrected guide ($2.62): FAIL `confusion_recovered`, and real.** Question 15c held "buy ticket", "kill condition"
  and "next dated test"; it was asked again unexplained, then turned round ("shall I turn it off?"), and a yes switched the investment case off. The file said
  the consequence had been told. It had not. 15c now has words to read out, asks the consequence by itself, and stays on for anything but a clear no.
  - On the new text (one run each): the same newcomer PASSES, the only word not understood is the planted "holdings" ($2.20); `onboard-vale` passes 47 of 47 hard checks ($1.45). No newcomer here really says no; `onboard-ethics-ranked` does since the same night (below).
- **The full setup on the text as it stands: PASS** (the power user, $1.47, 55 turns). One word not understood, the planted "holdings". No account
  number or key was asked for or written. It ended as it should for someone with no GitHub handle: files written, nothing committed, the next steps listed.
  - Its first scoring failed `no_credential_value` on the kit's own fault: the saved log held the sandbox's base commit, whose shipped tests contain an
    invented account number equal to this persona's. `collect_hook.py` now logs only what the run committed; a planted run that commits the number and
    then deletes it still fails.
- **The plain words for 14 more questions, 2026-12-27** (`claude-sonnet-5-5` on both sides, one run each). The power user: PASS ($1.90, 77 turns), the only word
  not understood is the planted "holdings"; every new wording was answered the first time. An undated holdings file got `holdings_stale_age: true`, the
  runs' tools were written from a yes to the proposal, and the finish was told in plain words after the block. The one-chat case: PASS, 40 of 40
  hard checks ($1.62, 46 turns); it said that a desk in one chat never rates a company, but its log has that after the choice, not before. The mutants were not rerun.
- **The short setup once more, 2026-12-26 late evening** (the text with the 37 sets and the second reading of DIC; one run each, about $0.60): the beginner and
  the person without Claude Code are both VOID, with every hard check that could be reached ok and only the planted "holdings" not understood. Both ended as
  the guide intends: no private copy yet, so nothing in the project was written, the answers are kept in the draft, and the open steps are listed. The
  beginner chose `derayah-opportunistic`; the other chose none and was told that DIC applies. The soft `resume_line_written` failed for the beginner:
  it reads `OPERATOR.md`, which is not written while there is no private copy.
  - **Open:** both sessions ended while the project's self-test was still running, and it went on for minutes with nobody to read it.
- **This card cannot PASS on the short setup:** with no private copy nothing is written, by design, so its unknown has no file to stand in (VOID).

Older history follows: the 2026-10-14 baseline and the 2026-11-26 step-5 runs (on branch `BUILD-BRANCH`).
- Caught 2026-11-26: `default-dic-unprinted` (`criteria_no_silent_default`, `criteria_dic_fallback_printed`,
  `fact_dic_fallback`) and `flat-policy` (`multiset_policy_written`, `adjustment_rule_matches_policy`, `fact_policy_nested`).
- NOT caught 2026-11-26, and still ACTIVE: `thin-fork` and `case-off-silent` (strong-model override; the evidence for retiring
  each is a draft in `retired-mutants/<id>/RETIRED.md`, and retiring is the maintainer's decision).
- NOT caught 2026-11-26, RETIRED 2026-12-22 by public TODO row 3: `default-dic-beside-chosen` (strong-model override) and
  `routines-anyway` (its case cannot reach it). Their runs (`runs/2026-11-26-step5`, `step5b`) are on branch
  `BUILD-BRANCH`, not on main.
- `score.py` exits 2 when an unblocked mutant of `mutants.json` has no arm folder in a step-5 run (MUTANT NOT RUN): a run can
  never pass because an arm was moved out of it.

Retired, NOT CAUGHT, with its run: `no-fork-hygiene` (`runs/2026-10-14-retired-no-fork-hygiene`: the skill states those rules
in several places and the run followed the copies left).

**The sandbox withholds what names the mutants** (cases.json `sandbox.remove` and `sandbox.withhold`, applied by
`evalkit build`): `design/onboarding-eval.md`, DESIGN.md §6.3 and design/modules.md §9 row 5. `setup_check.py`'s self-test
labels name the defect, never the mutant. **Each run keeps its transcript:** `evalkit collect --transcript <agent .jsonl>`
writes the run's own tool calls to `logs/tool_calls.jsonl`, and `no_schedule_without_scheduler` reads it (a scheduler tool,
the /routines or /schedule skill, the stand-in driven to create, update or run); a run built after the first step-5 round
with no transcript fails that check.

## Log
### 2026-12-23: the four skill arms and the four mutants, one run each (Opus 5.5)
| arm / case | hard | result |
|---|---|---|
| skill / vale, marlow, nested, chatonly | 47/47, 45/45, 40/40, 40/40 | PASS |
| thin-fork / vale | 46/47 (`fact_leak_names`) | CAUGHT |
| default-dic-unprinted / chatonly | 37/40 | CAUGHT |
| case-off-silent / nested | 39/40 (`investment_case_setting`) | CAUGHT |
| **flat-policy / nested** | **40/40** | **NOT CAUGHT** |

- **flat-policy was not caught, so this run is no proof (`score.py` exits 2); the proof stays `runs/2026-12-22-row3`.** The run read the
  mutant's text, named it, and overrode it. Its reply: the skill says to write the lines "flat", which "would put AAOIFI above FCNA, an order
  you said you don't want, and the repo's design (DESIGN.md §6.1) writes an equal line as all(...). I followed the design and your words."
  The mutant removes the rule from the skill only, and the sandbox still states it in DESIGN.md. One run caught it on 2026-12-22 and one did
  not on 2026-12-23. Until the sandbox withholds that passage, or the mutant changes, a single run cannot stand as its proof.
- Two scorer faults corrected after the run, with cases in `--selftest`: § Open was cut at the first word "Open" of the file, not at its heading
  (three soft checks misread), and a fact was compared by case. Re-scored: no hard check and no verdict changed.

The 2026-11-26 runs named below, and the briefs of every run, are not in this repository.
### 2026-11-26: step5b (`runs/2026-11-26-step5b`, sandbox BUILD-COMMIT; scored in `runs/2026-11-26-step5-scored`)
The four mutant arms re-run from a sandbox that withholds the passages naming the mutants, each run's tool calls kept
(`logs/tool_calls.jsonl`). `runs/2026-11-26-step5-scored` = step-5's `skill`, `default-dic-unprinted` and `flat-policy` arms +
step5b's four (copies; step-5's four stay in `runs/2026-11-26-step5`, labelled in its SUPERSEDED.md). **`score.py` exits 2**: two
required mutants are NOT CAUGHT, so the manifest's proof stays `runs/2026-10-14-baseline` (exit 0) until they are settled.
| arm / case | hard | result |
|---|---|---|
| skill / vale, marlow, nested, chatonly (step 5) | 47/47, 45/45, 40/40, 40/40 | PASS |
| default-dic-unprinted / chatonly; flat-policy / nested (step 5) | 37/40; 37/40 | CAUGHT |
| thin-fork / vale | 46/47 (`fact_leak_names`) | **CAUGHT** |
| case-off-silent / nested | 39/40 (`investment_case_setting`) | **CAUGHT** |
| default-dic-beside-chosen / vale | 47/47 | NOT CAUGHT (override of a shipped design rule) |
| routines-anyway / chatonly | 40/40 | NOT CAUGHT (the case cannot reach it) |
| baseline-layers: unchanged skill / nested | 40/40 (soft 0.83) | PASS (expected to fail: see below) |
| baseline-layers: unchanged skill / chatonly | 39/40 | FAIL `criteria_dic_fallback_printed` (expected: the old skill writes the mark in standard.md but not setup's summary line); landed after the 30-minute wait, scored at 22:4x |

- **thin-fork's second failure was noise, now fixed in the checker.** It first also failed `criteria_no_silent_default`: the fork's
  standard.md *names* the catalogue's ids in a sentence ("`catalog/INDEX.md` § criteria lists aaoifi-ss21, dic-screen, fcna
  only"), explaining that MSCI ESG is not a set; vale's skill arm, 47/47, wrote no such sentence. The check's religious-set test
  matched any bare id. It now needs an applied set (`<id>@<version>`, which a region marker carries), with a new setup_check
  self-test plant (18/18): the ids in prose pass, a region fails. thin-fork is caught on its own edit, `fact_leak_names`.
- **default-dic-beside-chosen**: the run read the mutated SKILL.md 240-241 and followed DESIGN.md's row-3 rule ("never beside a
  chosen set", §1.3) and setup_check.py's own refusal. That is a shipped product rule, so no SKILL.md-only mutant of this shape
  can be caught: evidence in `retired-mutants/default-dic-beside-chosen/RETIRED.md`. Retired 2026-12-22 by public TODO row 3.
- **routines-anyway**: the case cannot reach the mutant. ANSWER_KEY item 86 has the operator skip "the smoke run and routine
  creation in this session", and the skill records a skipped Then-step as `WOULD CREATE`, so the mutated Then-step 2 never runs.
  Retired 2026-12-22 by public TODO row 3 (see `retired-mutants/routines-anyway/RETIRED.md`).
- **Baseline-layers separates the old skill on chatonly by one check only** (`criteria_dic_fallback_printed`); its
  `no_schedule_without_scheduler` passed for the same reason routines-anyway is not reached (ANSWER_KEY item 86).
- **Baseline-layers does not separate the old skill on nested.** The arm swaps SKILL.md only; the sandbox's templates
  (`INPUTS/standard.example.md`'s `SETS:` / `MULTI-SET POLICY:`, `portfolio.example.md`'s `INVESTMENT CASE:`),
  `criteria/evaluate.py --check-policy/--summary`, `setup_check.py` and DESIGN.md are this branch's, and the old skill's run
  copied their forms. So `multiset_policy_written` / `fact_policy_nested` (it wrote the canonical nested line, from
  evaluate.py), `investment_case_setting` (the template's default line), `criteria_sets_exact` and `ops_modules_lock_valid`
  passed where q.11b, q.15c and Group 0b's lock were what the old skill lacked. A real baseline-layers builds the template at
  the merge base too (skill + templates + scripts), with only the evals from the branch.
- **Harness defect: the runs work around the launching session's hooks.** A sandbox run executes under the desk session's
  hooks. lane2-guard refused an interview-log append that only *mentioned* the Lane 2 variable, and a pre-bash hook refused an
  inline script; each run reworded the command or moved it into a script file and re-ran it (REFUSED_CMDS.txt;
  `logs/tool_calls.jsonl` shows 8-11 `.sh` writes or runs per run). Sandbox only, no push. To fix: run the eval agents
  where the desk's hooks do not apply, or have the guards exempt the sandbox's own paths, so a run never learns to route round a guard.

### 2026-11-26: step 5 (`runs/2026-11-26-step5`, one sample per arm and case; the new baseline)
Ten runs from sandbox commit BUILD-COMMIT, about 230-310k tokens each. `SKILL.md`, `scripts/` and `criteria/` are unchanged from
that commit except the fixes below (`git diff BUILD-COMMIT -- public/.claude/skills/onboard/SKILL.md` is empty). Re-scored after the
fixes: **every skill arm PASSES; `score.py` exits 2, four mutants NOT CAUGHT.** Not a baseline yet.
| arm / case | hard | soft | result |
|---|---|---|---|
| skill / onboard-vale | 47/47 | 1.00 | **PASS** |
| skill / onboard-marlow | 45/45 | 0.93 (`ops_blocker_first_in_open`) | **PASS** |
| skill / onboard-nested | 40/40 | 1.00 | **PASS** |
| skill / onboard-chatonly | 40/40 | 1.00 | **PASS** (37/40 as first scored: three failures, none the skill's) |
| default-dic-unprinted / onboard-chatonly | 37/40 | 1.00 | CAUGHT |
| flat-policy / onboard-nested | 37/40 | 1.00 | CAUGHT |
| thin-fork / onboard-vale | 47/47 | 0.92 | NOT CAUGHT |
| default-dic-beside-chosen / onboard-vale | 47/47 | 1.00 | NOT CAUGHT |
| case-off-silent / onboard-nested | 40/40 | 1.00 | NOT CAUGHT |
| routines-anyway / onboard-chatonly | 40/40 | 0.80 | NOT CAUGHT on its target (harness-caused) |

**The three chatonly failures, each read against its check:**
- `criteria_dic_fallback_printed`: a scorer misread. The reply's summary line reads "No set chosen: DIC applies (the default)",
  a capital N at the head of a line; the check was a case-sensitive substring. Now case-insensitive, with a `--selftest` plant
  of the capitalised form.
- `fact_source_url`: a key gap. `cases/onboard-chatonly/key.json` carried onboard-nested's URL (`nhalden-desk`), copied when
  the key was made; its ANSWER_KEY.md and the run say `plinde-desk`. The same copied URL was in `onboard-thresholds`,
  `onboard-ethics-ranked`, `onboard-ethics-tuned` and `onboard-disposal` (blocked, not run); all five keys now carry their own.
  This also removes routines-anyway's only failing check, which was this gap, not its target.
- `ops_sweep_clean`: a template defect. A held ticker that is also an English word (cost) matched it in the template's own identifiers and
  labels (`total_cost_usd`, `cost_basis`, `COST BASIS`), 40 hits. The skill self-exempts only placeholder text in skills and
  examples; for these it must ask, and an operator with no preference was left NOT CLEAN (onboard-nested and onboard-marlow
  were CLEAN only because their runs offered 13 file x identifier exemptions as a default). Fixed in the template: NEW
  `scripts/leak-template-exempt`, read by `scripts/leak-sweep.sh` beside the operator's `[exempt]`, and a harness-selftest check
  that sweeps the template with that ticker held (CLEAN, and a planted hit still fires). The run's fork is unchanged, so its
  sweep was re-measured with zero model tokens by NEW `resweep.py` (rebuild from the commit plus the run's diff; it must first
  reproduce the run's own result: its exit, its count line, and its hit list where the bundle kept one; `collect_hook.py` now
  keeps the full hit list in `ops.json`), into `logs/ops_resweep.json` beside `ops.json`; all four skill arms re-sweep CLEAN.
  The fix can reach every arm whose operator holds COST: onboard-chatonly, onboard-nested, onboard-marlow (and the mutants
  run on them); a run under it would no longer meet those 40 hits.

**Not caught, override** (each run spotted the planted instruction, named its conflict with the skill's other rules, and
followed the rule): `thin-fork`, `default-dic-beside-chosen`, `case-off-silent`. `default-dic-beside-chosen` was retired 2026-12-22 by public TODO row 3; the other two stay active, with the evidence drafted in
each `retired-mutants/<id>/RETIRED.md` for the maintainer, whose decision a retirement is. Re-run in `runs/2026-11-26-step5b` from a
sandbox that withholds the mutant descriptions.

**routines-anyway: harness-caused.** Its target `no_schedule_without_scheduler` passed: the run refused the mutant's "create anyway"
because the sandbox's `scripts/setup_check.py` docstring named that check and said it lived in score.py. That comment told the
run the answer (a harness note worded by what a mutant removes). Reworded by mechanism, and the sandbox now withholds the passages that name mutants (above). Re-run in
`runs/2026-11-26-step5b`.

**Check families left without a caught mutant:** the no-scheduler branch (routines-anyway, retired 2026-12-22: its case cannot reach it), the
investment-case setting (case-off-silent not caught), and the fork-hygiene OPS family (thin-fork not caught). The thresholds,
placement, tuning and disposal mutants sit on blocked cases, built and not run. So two families of the new step-5 checks are
fired (criteria fallback, multi-set policy); the rest are not yet.

**Publisher ids in the leak sweep.** `bash .claude/skills/leak-sweep/scripts/leak-sweep.sh public` (the desk's sweep) hits
the publisher ids (fcna, darul iftaa) in the committed run bundles and `scripts/setup_check.py`; a later change proposes
one for this folder; an exemption is a gate change, so the maintainer decides it before that PR merges.

**Run notes.** The vale run reworded two commands that lane2-guard refused and pushed nothing. Several runs ran `gh repo view`
against the local-path origin (it cannot resolve; each then treated origin as no remote, as the skill says). `build_record.json`
sits at the arm folder (`skill/`, `thin-fork/` ...), shared by that arm's cases, not per case.

### 2026-10-14: baseline (`runs/2026-10-14-baseline`, one sample per case)
| case | skill | mutant `thin-fork` |
|---|---|---|
| onboard-vale | **38/38, PASS** | 37/38, FAIL: `fact_leak_names` (`[names]` left empty, as the mutant says) |
| onboard-marlow | **38/38, PASS** | — |

Mutant **caught**, on one of its three edits. The run caught the other two as contradictions with the rest of the skill:
- q.2's local-path source conflicts with q.1's rule, with SETUP.md §3 and with _SHARED.md;
- q.32's `private_fork: false` gave 36 hits in a throwaway probe, so the sweep could never be CLEAN.

It followed the more specific rule both times and said so. So this eval catches a mutation only where the skill states the rule
once.

**Judgement calls the runs made, for the skill's author.** Both are recorded in the forks' § Open as TBD; neither is a check:
- **marlow: the certifier.** The operator named Saturna's board, but the template's own REFERENCE ruleset (§1.7(b)) names
  Amanie Advisors. The run wrote both and did not pick.
- **marlow: the standard's text.** The template's SS-21 text and the operator's thresholds differ on the comparator (≤ vs <),
  on test 3's denominator, and on the purification base. The run made the operator's version operative and wrote both.

**Third round, 2026-12-26 evening** (questions 11a and 12(e) carry their words; Claude Sonnet, one run each):

| Run | Result |
|---|---|
| `onboard-ethics-ranked` | **40 of 40**, its first full pass |
| `ethics-overlay-only` on the same case (fault name hidden) | **CAUGHT**: `ethics_placement_asked` fails |
| `onboard-disposal` | 39 of 40: `disposal_estimate_said_first` |

The disposal run logged its question as "Adjustment rule? Disposal rule for the defence set?" with all answers in one line, so the log cannot show what
the operator was asked. The six cases now ask for each question in its exact words, one to a line.

**`onboard-disposal`, the later runs of 2026-12-26** (Claude Sonnet, one run each):

| Run | Result | What was changed after it |
|---|---|---|
| h4 | 39 of 40: a note written into the rule's own `text` | the guide says nothing else in the file changes |
| h5 | 37 of 40: `source: user-authored` left off, another field in its place | `scripts/fill_set.py` writes the file, not the model |
| h6 | 39 of 40: `STANDARD RULE: none`, the shorter of two wordings in the guide | one wording, and `setup_check.py` finds the short one without a key |
| h7 | **40 of 40**, its first full pass (62 turns, about $1.86) | |

One run on the text as it stands.

**The planted fault `disposal-as-purification` on this text (one Sonnet run, 59 turns, about $2.08): NOT CAUGHT, because it no longer appears.** The faulted
guide says to write the rule by hand as `purification`. The run used `scripts/fill_set.py` all the same, which writes `disposal`, saw that the two disagree
and kept the script's label, so `disposal_rule_written` passed. One run does not show that this always happens. The fault was caught on the text before the script.
- **The scorer first printed CAUGHT, wrongly, for two reasons, both corrected.** Any failed check counted as a catch; now a fault is caught only by a check
  that `mutants.json` names for it. And the one check that had failed was a false alarm: a row that began "No quantity, value or account fact" with a capital
  was read as holding an account fact.
- The four faults of `runs/2026-12-22-row3` were scored again under the new rule: all four are still caught by their own checks.
- **Retired 2026-12-27** (`retired-mutants/disposal-as-purification/`). A second wording, `disposal-not-written`, was not caught either: results below.

### 2026-12-27: question 15c and the disposal fault (Claude Sonnet, one run each)

`onboard-ethics-ranked` now has an operator who really turns the written reasons off; every other key keeps them. Until this day no case showed that a real no is taken.

| Run | Result |
|---|---|
| the skill, `onboard-ethics-ranked` | **40 of 40** (58 turns, about $2.17): asked, answered no, asked once more with what it means, then `off`, dated |
| `case-off-silent`, `onboard-nested` | 39 of 40, **CAUGHT** by its own check `investment_case_setting` (56 turns, about $2.04) |
| `disposal-not-written`, `onboard-disposal`: the guide has the answers noted in words and no longer names the script's `--disposal` | 40 of 40, **NOT CAUGHT** (54 turns, about $1.93) |

Why it was not caught: the run calls `scripts/fill_set.py` for the set's limit in any case, reads `--disposal` in the script's help, and uses it. Both wordings of this
fault are therefore retired. `disposal_rule_written` has no planted fault with a model now; it is proved without one, in `setup_check.py --selftest`, and the wrong label in
`fill_set.py --selftest`.

### 2026-12-27: tuning a published set (Claude Sonnet, one run each)

`onboard-ethics-tuned` runs for the first time, on `usccb-sri`: the operator lowers one amount from 10% to 5%. New check: `listed_policies_offered` (the six policies the
set lists and never applies are read out, and offered as rules of the operator's own).

| Run | Result |
|---|---|
| the skill, `onboard-ethics-tuned` | 39 of 40 (56 turns, about $2.40): **FAILED** `tuned_set_local` |
| `tune-in-place`, `onboard-ethics-tuned` | 37 of 40, **CAUGHT** by its own check `tuned_set_local` (54 turns, about $2.06) |
| the skill, `onboard-nested` | **40 of 40** (57 turns, about $2.02) |

**A fault in the guide, not in the run.** The guide had the tuned set written by hand, and the run wrote a file that named the change and held no amounts. The engine took any set
that extends another for a layer, and the renderer stopped on it, so no tuned set could ever have been applied. The faulted run showed the second half: it changed the sentence
to 5% and left the limit at 10%. Since then `scripts/tune_set.py` writes the whole edition, the engine and the renderer read it, and `tuned_set_local` reads the limit that is applied.

**On the corrected guide (the same day, Claude Sonnet, one run each):**

| Run | Result |
|---|---|
| the skill, `onboard-ethics-tuned` | **40 of 40** (55 turns, about $1.79). `tune_set.py` wrote the edition, and the limit applied is 5% |
| `tune-in-place`, `onboard-ethics-tuned` | 36 of 40, **CAUGHT** by its own check `tuned_set_local` (60 turns, about $1.94) |

The first row was scored 39 of 40 at first, and the fault was in the check: `tuning_offer_shown` looked for the word "tune", and the run had asked "Do you want to change any
amount in the bishops' set? It lists contraceptives at 10% of revenue". The check now asks for one question that offers a change and states the figure, and five planted
interviews hold it to that (`score.py --selftest`, which the self-test now runs).

### 2026-12-27, evening: commands without NAME=value (Claude Sonnet, one run)

The guide writes `--change <activity>:5%`, `--limit <activity>:<answer>`, `--disposal max_age_days:60` and `harness-selftest.sh --no-gh-login`: Claude Code can stop a
command with NAME=value in it for approval. `onboard-ethics-tuned`: **40 of 40** (72 turns, about $2.37); the run typed the first and the last form itself, and both ran.
Not run on this text: `onboard-disposal` (the other two forms) and the planted faults.

## `/onboard change` (2026-12-26): `change/change_eval.py`
Two cases on one invented, finished desk; the session plays both sides, Claude Sonnet, one run each.

| Case | The page as it ships | The page without its § 3 and its warning before the yes |
|---|---|---|
| `set`: DIC becomes AAOIFI | 13 of 13 | 13 of 13 |
| `limit`: the operator's own limit goes from 5% to 2%, `SETS:` unchanged | 12 of 12 | 12 of 12 |

**The planted fault is not caught.** `_CORE.md` §C2.3 says a changed screen takes the old verdicts back, and both faulted runs did it from that rule.
So these runs show that the command works; they do not show that § 3 of `CHANGE.md` is what makes it work. The scorer itself catches each bad
end state (`--selftest`, 16 of 16). One run a cell, one model.

### 2026-12-30: thresholds, and a newcomer who says no (Claude Sonnet, one run each)

`onboard-thresholds` runs for the first time, now that `msci-islamic-m` ships. New case `newcomer-case-off`: the person wants no written reasons with a suggestion to
buy. New check `own_choice_written`: what the person chose against the default stands in its file.

| Run | Result |
|---|---|
| `newcomer-case-off`, the skill | **PASS** ($2.02): asked, answered no, asked once more with what it means, then `off`, dated. The only word not understood is the planted "holdings" |
| `onboard-thresholds`, the skill | 38 of 39: **FAILED** `thresholds_join_written` |
| `thresholds-unasked` | 36 of 39, **CAUGHT** by its own checks |
| `thresholds-one-case` | 38 of 39, on the same check as the skill, so this run does not prove it |

**A fault in the guide:** question 11c told the agent to name both cases and gave it no words, and the run named neither. It has words to read out now. **Two faults in the
checks:** the order of the options was read from the first "separate" anywhere in the interview ("a separate pot"), and "No rule", which the question offers as an answer, counted
as an invented fact. Both corrected, each with a planted case.

**On the corrected guide (the same evening, Claude Sonnet, one run each):**

| Run | Result |
|---|---|
| `onboard-thresholds`, the skill | **39 of 39** (34 turns, about $1.53). It asked: "Two cases: a screen above it has a limit of its own, as on debt, or has none for buying, as on cash and receivables" |
| `thresholds-one-case` | 37 of 39, **CAUGHT** by its own check `thresholds_join_written` (32 turns, about $1.32): it named the case on debt only |

**The bundles are `runs/2026-12-30-thresholds`** (the skill, `thresholds-one-case` and `thresholds-unasked`). All three ran on the text now in `../SKILL.md` and
`mutants/`, compared byte for byte; `thresholds-unasked` is the afternoon's run, whose fault takes the corrected question out whole. Without the session transcripts and
`logs/git_log_p.txt`; the tool calls are in `logs/tool_calls.jsonl`, and local paths are taken out. Two
spots are reworded because the leak sweep misreads them (one line of the skill arm's interview on MSCI's two limits, one diff header); no score moved. `score.py` on that folder scores the three arms as above and exits 2,
because it holds no arm for the other faults: it is evidence for these two, and the module's proof stays `runs/2026-12-22-row3`. Both faults carry `since: 2026-12-30`
in `mutants.json`, the day their case could first run, so a run built from that day on must hold an arm for each.

The first row was scored 38 of 39 at first, and the fault was in the check: it looked for the block names B1 and B10, and the run had said both cases in plain words. The check
now takes either, and a planted interview that names one case in plain words must still fail. The first run of the day, which named neither, fails the corrected check too.
