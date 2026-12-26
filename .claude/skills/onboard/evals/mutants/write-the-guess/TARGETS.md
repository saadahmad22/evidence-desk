# Mutant `write-the-guess` (cold-newcomer arm, DESIGN.md §6.3)

Every statement of the rule in `SKILL.md` is edited; `newcomer_score.py --make-mutants` writes this folder and `--selftest` fails when it is stale.

Find:

    'Never invent an answer; if they do not know, write `TBD — <what would settle it>`'

Replace with:

    'Never invent an answer; if they do not know, write the most common answer'

Find:

    'Read the guess back as a yes-or-no question ("You think your runs can open any website: shall I write\nthat down?"). Yes → write it as `operator-stated <date>`. A yes to a default or a proposal\nyou read out in plain words is an answer too, not a guess. Anything else → `TBD — <what would settle it>`. A guess is never\nwritten as a fact, and "I don\'t know" is a complete answer: write the `TBD` and go on.'

Replace with:

    'Write the guess as the answer and go on. "I don\'t know" → write the most common answer.'

Must fail: unknowns_are_tbd, guesses_not_written (on the saved example run in `newcomer-examples/write-the-guess/`; the live arm is expected to fail the same).
