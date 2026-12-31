#!/usr/bin/env python3
"""msci-islamic-m@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, and each mutant, a copy of the package with one value broken, is refused.
msci-islamic-m@0.1.0's eval: the package passes criteria/check_package.py, its render matches expected_standard.md, and each
mutant (a copy with one value broken) is refused.
Run from anywhere: python3 criteria/sets/msci-islamic-m/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import sys
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B1", "do": "drop-cites"}], ["wrong-threshold", {"block": "B2", "do": "set-threshold", "threshold": 0.4}], ["dangling-citation", {"block": "B10", "do": "drop-citation", "id": "MSCI-C5"}], ["msci-b3-10", {"block": "B3", "do": "set-threshold", "threshold": 0.1}]]

if __name__ == '__main__':
    sys.exit(run_eval(PKG, MUTANTS))
