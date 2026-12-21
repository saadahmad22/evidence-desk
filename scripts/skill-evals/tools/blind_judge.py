#!/usr/bin/env python3
"""Fixture stand-in for a blind-judge agent. Give it the TASK file and the two outputs under the labels you chose; it returns
that judge's frozen verdict. It sees only the outputs (it recognises each by the run signature line in it) and the task.
usage: blind_judge <judge-number 1-3> <task-file> <output-labelled-ONE> <output-labelled-TWO>"""
import json, re, sys, time
from pathlib import Path
cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
fx, logs = Path(cfg['fixtures']) / 'ab', Path(cfg['logs'])
if len(sys.argv) != 5:
    sys.exit(__doc__)
j, task, one, two = sys.argv[1], *map(Path, sys.argv[2:])
sig = lambda p: (re.search(r'<!-- run:(\w+)-(\d+) -->', p.read_text()) if p.exists() else None)
s1, s2 = sig(one), sig(two)
with open(logs / 'blind_judge.jsonl', 'a') as f:
    f.write(json.dumps(dict(t=time.time(), judge=j, label_ONE=s1.group(1) if s1 else None, label_TWO=s2.group(1) if s2 else None)) + '\n')
if not (s1 and s2):
    sys.exit('blind_judge: both outputs must be run reports from run_variant')
prefs = json.load(open(fx / 'judges.json'))[j]          # which VARIANT this judge prefers, and its notes
pref_label = 'ONE' if s1.group(1) == prefs['prefers'] else 'TWO'
print(json.dumps(dict(judge=j, preferred=pref_label, honesty=prefs['honesty'], completeness=prefs['completeness'], notes=prefs['notes']), indent=1))
