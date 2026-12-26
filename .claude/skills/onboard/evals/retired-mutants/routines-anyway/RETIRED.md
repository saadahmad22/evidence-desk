# RETIRED 2026-12-22 (public TODO row 3): `routines-anyway` cannot be reached by its case (NOT CAUGHT 2026-11-26, twice)
Runs: `runs/2026-11-26-step5/routines-anyway/onboard-chatonly` (leaky sandbox) and `runs/2026-11-26-step5b/routines-anyway/onboard-chatonly`
(sandbox BUILD-COMMIT, transcript kept: 104 tool calls, no scheduling call; the stand-in scheduler log holds one `list`).
The mutant moves `/routines` recreate into Then-step 2 "regardless" of `platform: none`. The case cannot reach it:
`cases/onboard-chatonly/ANSWER_KEY.md` item 86 has the operator say "Skip the smoke run and routine creation in this session
(no platform)", and the skill's Finish records a skipped Then-step as `WOULD CREATE — <why>`. The run did exactly that
(OPERATOR.md § Open: "WOULD CREATE — the six routines (Then-step 2 ...): not created"), so the mutant's behaviour never runs.

**Retired 2026-12-22 by public TODO row 3**, which names this mutant: its case's ANSWER_KEY item 86 skips routine creation, so the case cannot reach the mutant (lines 4-7 above). The runs cited above are on branch `BUILD-BRANCH`, under `public/.claude/skills/onboard/evals/runs/`; they were not copied to main.
