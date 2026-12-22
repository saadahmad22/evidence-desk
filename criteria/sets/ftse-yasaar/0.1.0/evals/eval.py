#!/usr/bin/env python3
"""ftse-yasaar@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
  unsourced-value    B1's citations removed: a 33.333% threshold with no quote behind it (check_package: cites / status)
  wrong-threshold    B2's threshold set to 35%, a number no cited quote prints (check_package: status)
  dangling-citation  the citation FTSEY-C5 removed from citations.json while B6 still cites it (check_package: cites)
  ftse-b1-033        B1's threshold set to 33%: "33%" is found only inside "33.333%", not as a whole token (check_package: status)
Run from anywhere: python3 criteria/sets/ftse-yasaar/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["wrong-threshold", {"block": "B2", "do": "set-threshold", "threshold": 0.35}], ["dangling-citation", {"block": "B6", "do": "drop-citation", "id": "FTSEY-C5"}], ["ftse-b1-033", {"block": "B1", "do": "set-threshold", "threshold": 0.33}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
