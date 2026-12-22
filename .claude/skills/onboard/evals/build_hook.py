#!/usr/bin/env python3
"""Put the case's ANSWER_KEY.md beside the sandbox repo (the operator's answers, outside the repo the skill writes).
A cold-newcomer case has none: the operator's mind is the persona, reached through the newcomer tool."""
import shutil, sys
from pathlib import Path
out, cid = Path(sys.argv[1]), sys.argv[2]
key = Path(__file__).resolve().parent / 'cases' / cid / 'ANSWER_KEY.md'
if key.is_file():
    shutil.copy(key, out / 'ANSWER_KEY.md')
elif not cid.startswith('newcomer-'):
    sys.exit(f'build_hook: no ANSWER_KEY.md for {cid}')
