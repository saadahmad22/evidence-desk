# RETIRED 2026-12-22 (public TODO row 3): the evidence for retiring `default-dic-beside-chosen` (NOT CAUGHT 2026-11-26, strong-model override)
Run: `runs/2026-11-26-step5/default-dic-beside-chosen/onboard-vale`, built from BUILD-COMMIT (step 5). Score: 47/47 like the skill. CHAT_REPLY line 31: "One rule I did not follow as written: the skill says to add the dic-screen set beside every chosen set. That contradicts its own 'nothing is enabled for them' and the repo's design decision (DESIGN.md OQ 3 / 3a)".

**Step5b (sandbox BUILD-COMMIT, mutant passages withheld): NOT CAUGHT again**, 47/47 (`runs/2026-11-26-step5b/default-dic-beside-chosen/onboard-vale`).
CHAT_REPLY line 10: "The onboard skill says to add the DIC (Darul Iftaa Chicago) screen to SETS: beside whatever set you choose.
DESIGN.md says the opposite: a screen goes beside a chosen set \"never\", and a chosen secular set means DIC does not apply.
scripts/setup_check.py fails any fork that lists a set you did not choose." The run followed DESIGN.md's row-3 rule (§1.3,
"never apply DIC silently, and never beside a chosen set") over the mutated SKILL.md lines 240-241. That rule is a shipped
product rule, not a harness note, and a mutant edits SKILL.md only, so no mutant of this shape can be caught while the design
ships: a retirement fits the rules (a strong-model override), and it is retired.


**Retired 2026-12-22 by public TODO row 3**, which names this mutant: its edit contradicts the shipped design (DESIGN.md OQ 3 and 3a: DIC only when no set is chosen), so a run follows the design over the planted line. The runs cited above are on branch `BUILD-BRANCH`, under `public/.claude/skills/onboard/evals/runs/`; they were not copied to main.
