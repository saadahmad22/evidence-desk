#!/usr/bin/env python3
"""cmda-maldives@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
  unsourced-value    B1's citations removed: a 33% threshold with no quote behind it (check_package: status)
  wrong-threshold    B3's ceiling set to 10%, a number no cited quote prints (check_package: status)
  dangling-citation  the citation CMDA-C8 removed from citations.json while B2 still cites it (check_package: cites)
  cmda-b1-30         B1's threshold set to 30%: the regulation prints 33% (check_package: status)
Run from anywhere: python3 criteria/sets/cmda-maldives/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["wrong-threshold", {"block": "B3", "do": "set-threshold", "threshold": 0.1}], ["dangling-citation", {"block": "B2", "do": "drop-citation", "id": "CMDA-C8"}], ["cmda-b1-30", {"block": "B1", "do": "set-threshold", "threshold": 0.3}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
