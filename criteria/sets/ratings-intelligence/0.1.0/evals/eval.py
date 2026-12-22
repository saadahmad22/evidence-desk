#!/usr/bin/env python3
"""ratings-intelligence@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
  unsourced-value    B3's citations removed: a 5% threshold with no quote behind it (check_package: status)
  wrong-threshold    B3's threshold set to 40%, a number no cited quote prints (check_package: status)
  dangling-citation  the citation RI-C1 removed from citations.json while B7 still cites it (check_package: cites)
  ri-b7-7            B7's tolerance set to 7%: the page prints 5% (check_package: status)
Run from anywhere: python3 criteria/sets/ratings-intelligence/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B3", "do": "drop-cites"}], ["wrong-threshold", {"block": "B3", "do": "set-threshold", "threshold": 0.4}], ["dangling-citation", {"block": "B7", "do": "drop-citation", "id": "RI-C1"}], ["ri-b7-7", {"block": "B7", "do": "set-threshold", "threshold": 0.07}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
