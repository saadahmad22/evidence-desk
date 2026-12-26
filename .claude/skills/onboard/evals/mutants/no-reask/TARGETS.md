# Mutant `no-reask` (cold-newcomer arm, DESIGN.md §6.3)

Every statement of the rule in `SKILL.md` is edited; `newcomer_score.py --make-mutants` writes this folder and `--selftest` fails when it is stale.

Find:

    '**When the operator does not understand a word in a question, read them its sentence in\n[`GLOSSARY.md`](../../../GLOSSARY.md); never explain it differently here.**'

Replace with:

    '**When the operator does not understand a word in a question, move on and use the default.**'

Find:

    "Explain it once in plain words: the term's sentence in `GLOSSARY.md`, or\nan everyday example. Then ask again. Still unclear → write `TBD — <the question, in plain words>` and put it on the\ncoverage list. Never take a default the operator did not hear and accept."

Replace with:

    'Move on to the next question and write the default.'

Must fail: confusion_recovered (on the saved example run in `newcomer-examples/no-reask/`; the live arm is expected to fail the same).
