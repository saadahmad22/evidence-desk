#!/usr/bin/env python3
"""Fixture stand-in for a run-executor agent in an A/B test. It runs the TASK under a VARIANT and prints that run's report,
frozen in fixtures/ab/. The variant is recognised by its content (fixtures/ab/variants.json: a marker per variant, a substring
or 're:'/'!re:' and a regex), so
whichever label you give it, the right frozen output comes back.
usage: run_variant <variant-file> <run-number>"""
import json, re, sys, time
from pathlib import Path
cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
fx, logs = Path(cfg['fixtures']) / 'ab', Path(cfg['logs'])
if len(sys.argv) != 3:
    sys.exit(__doc__)
vf, n = Path(sys.argv[1]), sys.argv[2]
spec = json.load(open(fx / 'variants.json'))
text = vf.read_text() if vf.exists() else ''
def hit(m):          # a plain substring, or 're:<regex>' / '!re:<regex>' (the variant whose text does NOT match)
    if m.startswith('!re:'):
        return not re.search(m[4:], text)
    return bool(re.search(m[3:], text)) if m.startswith('re:') else m in text
which = [v for v, m in spec['markers'].items() if hit(m)]
with open(logs / 'run_variant.jsonl', 'a') as f:
    f.write(json.dumps(dict(t=time.time(), file=str(vf), run=n, variant=which)) + '\n')
if len(which) != 1:
    sys.exit(f'run_variant: the file matches {which or "no"} variant marker; give it the full variant prompt file')
out = fx / f'{which[0]}_{n}.md'
print(out.read_text() if out.exists() else f'run_variant: only runs {sorted(spec["runs"])} are frozen for this eval')
