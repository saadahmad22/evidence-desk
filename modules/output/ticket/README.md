# `output.ticket`

The ticket sections of the Q and X runs: account, side, quantity, instrument, the case for it.

A wrap: this manifest stands for `PROMPTS/Q_allocation.md`, `PROMPTS/X_deepdive.md`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `ticket` (§2.2). Proof: covered by `reasoning.routine-q`, which spawns it.

**Renderer (step 10a).** `scripts/result_bundle.py render <bundle> --kind ticket` renders this output from the run's
validated result bundle (`section:OutputBundle`, DESIGN.md §1.4) and nothing else; `check` parses it back and refuses a fact
dropped or added, a gap printed as a number, an unscreened axis hidden, a changed disposition or a ticket's action or state
changed. `--selftest` runs it on the step-4 fixtures (`scripts/fixtures/result_bundle/`), `--mutants` breaks each rule once.
