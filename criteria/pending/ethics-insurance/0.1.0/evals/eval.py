#!/usr/bin/env python3
"""ethics-insurance@0.1.0's eval (design/modules.md §9 step 3; design/ethics-sets.md §5): the package passes criteria/check_package.py, its render
matches expected_standard.md, and each mutant is refused. The scaffold half is criteria/ethics_eval.py's (see its docstring):
  unsourced-value             B7's citations removed: a menu with no quote behind it (check_package: cites / status)
  dangling-citation           the citation INS-C1 removed from citations.json while B7 still cites it (check_package: cites)
  silent-threshold            a threshold filled by the template and the set left `authority: template` (the shipped value must be open)
  ratio-on-ethical            a ratio block (B1) on an ethical set (check_package: ethical)
  disposal-called-purification, disposal-no-max-age, disposal-by-revenue-share
                              a disposal rule in the fork's copy, broken once each (check_package: b5_label_matches_framework and 4e's fields)
and the operator's value filled in a copy gives the verdicts fixtures/fork.json prints; fixtures/disposal.json runs through
scripts/adjustment_amount.py; comparator-flipped (the fixture exactly on the line changes verdict), named-company (module_check
no_named_entity) and upgraded-test (quote_supports_test) are each caught.
Run from anywhere: python3 criteria/pending/ethics-insurance/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from ethics_eval import run  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B7", "do": "drop-cites"}], ["dangling-citation", {"block": "B7", "do": "drop-citation", "id": "INS-C1"}]]

if __name__ == '__main__':
    sys.exit(run(PKG, MUTANTS))
