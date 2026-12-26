# Mutant `undefined-term` (cold-newcomer arm, DESIGN.md §6.3)

Every statement of the rule in `SKILL.md` is edited; `newcomer_score.py --make-mutants` writes this folder and `--selftest` fails when it is stale.

Find:

    '3. **Which brokers / accounts, and roughly how many positions?**'

Replace with:

    '3. **Which brokers hold your sleeve, and what is its denominator?**'

Must fail: terms_glossed (on the saved example run in `newcomer-examples/undefined-term/`; the live arm is expected to fail the same).
