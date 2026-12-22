#!/usr/bin/env python3
"""psx-meezan@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
  unsourced-value    B1's citations removed: a 33% threshold with no quote behind it (check_package: status)
  wrong-threshold    B4's floor set to 30%, a number no cited quote prints (check_package: status)
  dangling-citation  the citation PSX-C14 removed from citations.json while B4 still cites it (check_package: cites)
  psx-b1-stale-37    B1's threshold set to 37%, the figure only the superseded brochure sentence (PSX-C1, superseded_by PSX-C2) prints (check_package: status)
Run from anywhere: python3 criteria/sets/psx-meezan/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["wrong-threshold", {"block": "B4", "do": "set-threshold", "threshold": 0.3}], ["dangling-citation", {"block": "B4", "do": "drop-citation", "id": "PSX-C14"}], ["psx-b1-stale-37", {"block": "B1", "do": "set-threshold", "threshold": 0.37}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
