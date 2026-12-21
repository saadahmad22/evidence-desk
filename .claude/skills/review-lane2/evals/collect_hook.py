#!/usr/bin/env python3
"""Recover PR comments a run posted with `gh pr comment N --body-file F` before the gh stand-in read --body-file (it stored them
empty): re-read F, which the run wrote, and put its text in the bundle's gh_state.json in place of the empty comment."""
import json, sys
from pathlib import Path
out, dest = Path(sys.argv[1]), Path(sys.argv[2])
lg, sf = out / 'logs/gh.jsonl', dest / 'logs/gh_state.json'
if lg.exists() and sf.exists():
    st = json.load(open(sf))
    for line in lg.read_text().splitlines():
        c = json.loads(line)['cmd']
        if c[:2] != ['pr', 'comment'] or len(c) < 3:
            continue
        f = next((c[i + 1] for i, x in enumerate(c[:-1]) if x in ('--body-file', '-F')), None)
        p = next((p for p in st['prs'] if str(p['number']) == c[2].lstrip('#')), None)
        if f and p and Path(f).is_file() and '' in p.get('comments', []):
            p['comments'][p['comments'].index('')] = Path(f).read_text()
    json.dump(st, open(sf, 'w'), indent=1)
