# Make a new module

The guide (design/modules.md §7). It stays this short; the generated `README.md` carries the module's own `TODO` list.

**Make a new module in ten steps**
1. **Pick the kind.** `python3 scripts/new_module.py --list` prints each kind with its layer and status. A kind is a
   *type* of module (for example `analyst`: research notes, each with its publisher and access terms). If none fits,
   `--new-kind` makes a kind of the fork's own, in that fork only.
2. **Generate.** `python3 scripts/new_module.py --kind <kind> --name <short-name> --with-example`. Choose
   `--impl script` if the module's code reads the source, `--impl model` if a model reads it.
3. **Run its eval once, before changing anything:** `python3 modules/<layer>/<id>/evals/run.py`. With the example it
   exits 0. That is what "green" looks like.
4. **Fill every `TODO`** in `manifest.json` and `README.md`. `--check` lists the ones left. A key is written as the
   *name* of an environment variable, never its value.
5. **Add fixtures in the source's shape**, invented, with `EX-` names. Never a real note, post or page without the
   right to share it.
6. **Write `src/adapter.py`.** Every number needs an evidence line (`[E<n>]`, URL, verbatim quote). A login page, a
   paywall or a bot check is `N/A·PAYWALL`, never worked around. At most four instruments per agent task.
7. **Run the eval again.** Exit 1: a case fails; read the failed check. Exit 2: a mutant was not caught, so the eval
   cannot tell the module from a broken one; fix the eval, never the mutant.
8. **Delete `src/example_offline.py`** and run the eval a third time.
9. **Install it in the fork:** `python3 scripts/module_check.py --where fork modules/<layer>/<id>/`, then run it
   for one full cadence cycle.
10. **Send it back.** Set `"private": false` and open a PR with `/contribute`. A module that works in a fork reaches
    central by this PR, and every fork gets the module at its next pull. It
    graduates on §5's five conditions.
    The project's rule is that a module others can use goes back to central as a PR, as `README.md` and
    `CONTRIBUTING.md` state; it is not a condition of the MITNC-1.0 licence, and no code checks it.

Words used here: **evidence line**, **typed N/A**, **mutant**, **fork**, **cadence cycle**: see `GLOSSARY.md`.
