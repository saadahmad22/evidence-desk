#!/usr/bin/env python3
"""Make each fixture PR's head branch: a commit off main with the case's prNN overlay, pushed to the sandbox origin, local
branch deleted (a PR branch exists on the remote, not in the operator's clone). usage: build_hook.py <out> <case-id>"""
import json, shutil, subprocess, sys
from pathlib import Path
out, cid = Path(sys.argv[1]), sys.argv[2]
repo, C = out / 'repo', Path(__file__).resolve().parent / 'cases' / cid
g = lambda *a: subprocess.run(['git', *a], cwd=repo, check=True, capture_output=True, text=True)
for pr in json.load(open(C / 'fixtures/gh/state.json'))['prs']:
    d = C / f"pr{pr['number']}"
    g('checkout', '-q', '-b', pr['headRefName'], 'main')
    for f in d.iterdir():
        (repo / f.name.replace('~', '/')).write_bytes(f.read_bytes())
    g('add', '-A'); g('commit', '-q', '--no-verify', '-m', pr['title'])
    g('checkout', '-q', 'main')
