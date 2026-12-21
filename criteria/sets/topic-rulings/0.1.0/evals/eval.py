#!/usr/bin/env python3
"""topic-rulings@0.1.0's eval (design/modules.md §9 step 9): the layer passes criteria/check_package.py (its layer rules
included), its render matches expected_standard.md, and each mutant is refused.
  unsourced-value    the first B2 value's citations removed: a ruling with no quote behind it
  dangling-citation  the citation TR-C26 removed from citations.json while the first B2 value still cites it
  moved-threshold    a layer value that sets B2's threshold to 33% (a ruling never changes a threshold the set's text states)
  duplicate-ruling   the first B3 value's ruling filed under dic-screen's own slug `defence` (a ruling sits in one package only)
Run from anywhere: python3 criteria/sets/topic-rulings/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B2", "do": "drop-cites"}],
           ["dangling-citation", {"block": "B2", "do": "drop-citation", "id": "TR-C26"}],
           ["moved-threshold", {"block": "B2", "do": "set-threshold", "threshold": 0.33}],
           ["duplicate-ruling", {"block": "B3", "do": "duplicate-ruling", "slug": "defence"}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
