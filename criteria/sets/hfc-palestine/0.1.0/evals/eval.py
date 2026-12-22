#!/usr/bin/env python3
"""hfc-palestine@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
  unsourced-value    B1's citations removed: a zero-tolerance debt rule with no quote behind it (check_package: status)
  unsourced-deposits B2's citations removed: a zero-tolerance deposit rule with no quote behind it (check_package: status)
  dangling-citation  the citation HFCP-C1 removed from citations.json while B2 still cites it (check_package: cites)
  unsourced-income   B3's citations removed: a zero-tolerance income rule with no quote behind it (check_package: status)
Run from anywhere: python3 criteria/sets/hfc-palestine/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["unsourced-deposits", {"block": "B2", "do": "drop-cites"}], ["dangling-citation", {"block": "B2", "do": "drop-citation", "id": "HFCP-C1"}], ["unsourced-income", {"block": "B3", "do": "drop-cites"}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
