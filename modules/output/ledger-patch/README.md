# `output.ledger-patch`

The ledger templates a run patches: last_run, signals, scorecard, theses, trades and the queues.

A wrap: this manifest stands for `LEDGER/`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `ledger-patch` (§2.2). Proof: covered by `reasoning.routine-w`, which spawns it.

**Renderer (step 10a).** `scripts/result_bundle.py render <bundle> --kind ledger-patch` renders this output from the run's
validated result bundle (`section:OutputBundle`, DESIGN.md §1.4) and nothing else; `check` parses it back and refuses a fact
dropped or added, a gap printed as a number, an unscreened axis hidden, a changed disposition or a ticket's action or state
changed. `--selftest` runs it on the step-4 fixtures (`scripts/fixtures/result_bundle/`), `--mutants` breaks each rule once.
