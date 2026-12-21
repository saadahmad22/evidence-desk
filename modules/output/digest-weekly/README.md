# `output.digest-weekly`

Routine B: the weekly brief in DIGEST/, what needs the operator this week and why.

A wrap: this manifest stands for `RUNNERS/routine_B.md`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `digest` (§2.2). Proof: `python3 -B scripts/run_mutants.py --selftest --case digest`.

**Renderer (step 10a).** `scripts/result_bundle.py render <bundle> --kind digest` renders this output from the run's
validated result bundle (`section:OutputBundle`, DESIGN.md §1.4) and nothing else; `check` parses it back and refuses a fact
dropped or added, a gap printed as a number, an unscreened axis hidden, a changed disposition or a ticket's action or state
changed. `--selftest` runs it on the step-4 fixtures (`scripts/fixtures/result_bundle/`), `--mutants` breaks each rule once.
