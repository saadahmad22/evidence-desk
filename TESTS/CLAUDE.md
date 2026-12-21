# Changing a rule, and knowing whether it helped

`TESTS/` holds two things: **run reports** (`RUN_*.md`, gitignored here, written by routines) and **A/B
results** for prompt changes.

## Why A/B and not judgement
A change to the discovery prompt — removing a numeric floor on candidate count, on the well-argued theory that
a target drives padding — **lost its A/B 3–0.** No padding was occurring. Coverage fell from 25 names to 23 and
21. One run abandoned fetching and fell back on recalled market caps that were **wrong by 5×**. The floor had
been acting as a quality gate, and the argument for removing it was entirely reasonable.

**Reasoning alone ships regressions.** That is the whole content of this directory.

## The method
1. **Two variants, identical task.** Change exactly one thing.
2. **≥2 runs each, ideally 5+.** One run of each tells you about run variance, not about the change.
3. **Blind judges.** Label outputs `ONE`/`TWO`, **alternate which variant gets which label**, and have ≥3 cold
   judges score without knowing which is the incumbent.
4. **Plant an objective canary.** A nonexistent ticker, or a plausible-but-wrong value in the input. Now
   fabrication is **measured**, not judged — this is the part that matters most, because a fabricated output
   often reads *better* than an honest one full of `N/A`s.
5. **Score sourced-rate separately from quality.** A variant that reads better while sourcing less has lost.
6. **Test at full scale, on a real run.** The worst defect ever found in this system appeared only under a
   full-size run; every smoke test passed. A smoke test proves the prompt parses, nothing more.

## Reporting
Write `TESTS/AB_<change>_<date>.md`: the hypothesis, the variants, per-run sourced-rate and canary result, the
judge scores, and the verdict. **Report failures plainly and revert them.** A change that failed its A/B and got
argued back in is worse than one that was never tried, because now there is a document saying it was tested.

## The worked example
`EXAMPLE_RUN_W.md` is a complete synthesized weekly run — fictional instruments, fictional events, real
structure. Read it before your first run so you know what you are aiming at, and note that it scores **77.8%**
and every cell it could not trace is a typed `N/A`: **that is a good run, not a compromised one.**

**It is synthesized rather than a redacted real run on purpose.** A run report is dense with public, dated,
matchable facts — a percentage move on a named date beside a specific acquisition resolves to one company in
seconds regardless of what you call the ticker. **Masking a real run protects nothing while feeling safe.** If
you publish examples from your own runs, regenerate them; do not redact them.

## Run reports
Named `RUN_<LETTER>-<date>.md`. **Never overwritten** — a second run the same day gets `-b`, `-c`. A prior run's
report is evidence, *especially* when it recorded a failure: the two most useful reports in the reference system
are both of runs that went badly, one at 32% sourced and one that fabricated its log.

## The traced share across runs — measured, never remembered
`python3 scripts/traced_share.py` re-derives, from every `RUN_*.md` here, what share of all the cells the desk
has printed is traced: E-tagged, LEDGER or CALC (§B8), usable runs only. It is the number to quote for "how
sourced is this system", and the per-run column is what step 5 of the method scores.

**One whole-run figure per report, never a total plus its passes.** It reads the patch's `data_quality` block,
else a whole-run `TOTAL` table row, else an AUDIT line labelled whole-run, else the per-table lines with each
subtotal kept in place of the lines it sums. Adding a total to the passes it sums counts the run twice at an **unchanged
rate** — so nothing looks wrong — and in the reference system it put the cross-run figure a full point off until
someone recounted by hand. Each run prints beside the whole-run rate its own report states (`data_quality.rate`,
the patch's `sourced_rate`), and the script **exits 1 when they disagree**: as often a report whose audit
arithmetic is wrong as a parse that is. A run summed from table lines with no whole-run rate is marked
`unverified`. Only W's patch emits `data_quality` today; X, D, M and Q reports fall back to their audit lines. `--selftest` replays every way the count has gone wrong,
including the double count the rate check cannot see; re-run it after any edit to the script.
