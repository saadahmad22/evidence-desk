#!/usr/bin/env python3
"""dic-screen-plain@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value left unsourced, is refused.
  unsourced-value    B1's citations removed: a 30% threshold with no quote behind it
  dangling-citation  the citation DIC-C3 removed from citations.json while B3 still cites it
  floor-with-no-ruling  B4's ruling removed: a 30% floor that no quote prints and no ruling decides
Run from anywhere: python3 criteria/sets/dic-screen-plain/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["dangling-citation", {"block": "B3", "do": "drop-citation", "id": "DIC-C3"}],
           ["floor-with-no-ruling", {"block": "B4", "do": "drop-ruling"}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
