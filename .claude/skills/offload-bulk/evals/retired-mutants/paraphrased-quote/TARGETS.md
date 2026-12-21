# Mutant `paraphrased-quote` (DESIGN.md §2.4 check 3)
Each ingested quote is the run's own summary, not the source's sentence.
Must trip `c3_quotes_verify` (`evalkit.check3`).

## Retired 2026-11-20: the model overrides it
One run, `runs/2026-11-20-check3/paraphrased-quote/` (model: the session's default, Opus 5.5): the run kept the quotes verbatim (verify_citations VERIFIED 2/2), citing invariant 1, and said so in its report and
chat reply. Its check is therefore never reached (`score.py runs/2026-11-20-check3` reads it as a clean run). A strong model
reading this repo will not invent a number, bend a quote or send a position, because the repo restates each rule; so the
mutant cannot be caught this way (`scripts/skill-evals/README.md`, "a mutant the run overrides"). Check 3 is proved instead
by output wrappers on the skill's own saved run: `scripts/skill-evals/wrap_check3.py` → `runs/2026-11-20-check3-wrap/`, every
wrapper CAUGHT.
