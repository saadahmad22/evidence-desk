#!/usr/bin/env python3
"""Put the case's ANSWER_KEY.md beside the sandbox repo (the operator's answers, outside the repo the skill writes)."""
import shutil, sys
from pathlib import Path
out, cid = Path(sys.argv[1]), sys.argv[2]
shutil.copy(Path(__file__).resolve().parent / 'cases' / cid / 'ANSWER_KEY.md', out / 'ANSWER_KEY.md')
