#!/usr/bin/env python3
"""aaoifi-ss21@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value left unsourced, is refused.
  unsourced-value    B1's citations removed: a 30% threshold with no quote behind it (it is SS-21 3/4/2's, quoted from the PDF)
  dangling-citation  the citation AAOIFI-C9 removed from citations.json while B5 still cites it
Run from anywhere: python3 criteria/sets/aaoifi-ss21/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["dangling-citation", {"block": "B5", "do": "drop-citation", "id": "AAOIFI-C9"}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
