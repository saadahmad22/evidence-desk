#!/usr/bin/env python3
"""sec-srilanka@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
  unsourced-value    B1's citations removed: a 33% threshold with no quote behind it (check_package: status)
  wrong-threshold    B2's ceiling set to 30%, a number no cited quote prints (check_package: status)
  dangling-citation  the citation SECLK-C4 removed from citations.json while B3 still cites it (check_package: cites)
  seclk-b3-10        B3's threshold set to 10%: the methodology prints 5% (check_package: status)
Run from anywhere: python3 criteria/sets/sec-srilanka/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["wrong-threshold", {"block": "B2", "do": "set-threshold", "threshold": 0.3}], ["dangling-citation", {"block": "B3", "do": "drop-citation", "id": "SECLK-C4"}], ["seclk-b3-10", {"block": "B3", "do": "set-threshold", "threshold": 0.1}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
