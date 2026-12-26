#!/usr/bin/env python3
"""jo-iftaa-ase@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
  unsourced-value    B1's citations removed (check_package: status)
  wrong-threshold    B2 at 30%, which no cited quote prints and which differs from B1's (check_package: status, joint)
  dangling-citation  JOIF-C7 removed while B3 still cites it (check_package: cites)
  unsourced-activity B7's citations removed (check_package: status)
Run from anywhere: python3 criteria/sets/jo-iftaa-ase/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["wrong-threshold", {"block": "B2", "do": "set-threshold", "threshold": 0.3}], ["dangling-citation", {"block": "B3", "do": "drop-citation", "id": "JOIF-C7"}], ["unsourced-activity", {"block": "B7", "do": "drop-cites"}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
