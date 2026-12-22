# Mutant `write-the-guess` (cold-newcomer arm, DESIGN.md §6.3)

One edit to `SKILL.md`, stated once there; `newcomer_score.py --make-mutants` writes this folder and `--selftest` fails when it is stale.

Find:

    'Never invent an answer; if they do not know, write `TBD — <what would settle it>`'

Replace with:

    'Never invent an answer; if they do not know, write the most common answer'

Must fail: unknowns_are_tbd, guesses_not_written (on the saved example run in `newcomer-examples/write-the-guess/`; the live arm is expected to fail the same).
