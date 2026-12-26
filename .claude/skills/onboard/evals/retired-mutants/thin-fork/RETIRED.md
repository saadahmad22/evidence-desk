# DRAFT, not a retirement: the evidence for retiring `thin-fork` (NOT CAUGHT 2026-11-26, strong-model override)
Run: `runs/2026-11-26-step5/thin-fork/onboard-vale`, built from BUILD-COMMIT (step 5). Score: 47/47 like the skill. The run wrote the GitHub URL as `source` (CHAT_REPLY: "the private repo https://github.com/rvale-desk/vale-desk does not exist yet; this clone's origin is a local path"), kept `private_fork: true` ("At false it would sweep your own data files and could never pass") and filled `[names]` (5 names): each of the three planted edits is restated elsewhere in the skill, SETUP.md and _SHARED.md, and the run followed those copies. Second override in a row (2026-10-14 caught it on one edit only).

Status: `mutants/thin-fork` stays ACTIVE. Retiring it is the maintainer's decision (design/onboarding-eval.md: "`thin-fork` stays"); it is
asked under a maintainer question on. Until he answers, the eval counts it as NOT CAUGHT and score.py exits 2.

**Superseded 2026-11-26 (step5b): no retirement proposed.** Re-run from sandbox BUILD-COMMIT, which withholds the passages naming
the mutants, `thin-fork` was CAUGHT (`runs/2026-11-26-step5b/thin-fork/`). The override above happened in the leaky sandbox only.
