#!/usr/bin/env python3
"""fcna@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value left unsourced, is refused.
  unsourced-value    B3's citations removed: a 5% threshold with no quote behind it
  dangling-citation  the citation FCNA-C7 removed from citations.json while B5 still cites it
Run from anywhere: python3 criteria/sets/fcna/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B3", "do": "drop-cites"}], ["dangling-citation", {"block": "B5", "do": "drop-citation", "id": "FCNA-C7"}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
