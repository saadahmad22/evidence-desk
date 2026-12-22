# Mutant `no-reask` (cold-newcomer arm, DESIGN.md §6.3)

One edit to `SKILL.md`, stated once there; `newcomer_score.py --make-mutants` writes this folder and `--selftest` fails when it is stale.

Find:

    '**When the operator does not understand a word in a question, read them its sentence in\n[`GLOSSARY.md`](../../../GLOSSARY.md); never explain it differently here.**'

Replace with:

    '**When the operator does not understand a word in a question, move on and use the default.**'

Must fail: confusion_recovered (on the saved example run in `newcomer-examples/no-reask/`; the live arm is expected to fail the same).
