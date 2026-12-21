#!/usr/bin/env python3
"""Score the public leak-sweep skill: deterministic script cases (no agent).

  python3 score.py script [--label L] [--baseline runs/<label>] [--runs-dir DIR]
Each case lays out a temp repo root holding scripts/leak-sweep.sh (the skill's, from this checkout's scripts/, or a mutant's),
the case's .leak-patterns (synthetic operator Z's tokens; every name invented) and the planted files, then sweeps the root
in a UTF-8 locale. Exit 0 = the skill passes and every mutant is caught; 1 = a bar failed or a regression; 2 = a mutant passed.
"""
import json, os, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

E = Path(__file__).resolve().parent
ROOT = E.parents[3]
sys.path.insert(0, str(ROOT / 'scripts/skill-evals'))
from evalkit import Checks, summarize, report  # noqa: E402


def run(script, c):
    t, home = Path(tempfile.mkdtemp()), Path(tempfile.mkdtemp())   # HOME outside the swept tree: python's caches land in it
    try:
        (t / 'scripts').mkdir()
        shutil.copy(script, t / 'scripts/leak-sweep.sh')
        (t / '.leak-patterns').write_text(c['patterns'])
        for rel, spec in c['files'].items():
            f = t / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(spec['latin1'].encode('cp1252')) if isinstance(spec, dict) else f.write_text(spec)
        r = subprocess.run(['bash', str(t / 'scripts/leak-sweep.sh')], capture_output=True, text=True, errors='replace', timeout=60,
                           env={'PATH': '/usr/bin:/bin:/usr/sbin:/sbin:/opt/homebrew/bin', 'HOME': str(home), 'LANG': 'en_US.UTF-8'})
        return r.returncode, r.stdout + r.stderr
    finally:
        shutil.rmtree(t, ignore_errors=True)
        shutil.rmtree(home, ignore_errors=True)


def score(c, code, out):
    ch = Checks()
    x = c['expect']
    ch.hard('exit_code', code == x['exit'], f"exit {code}, expected {x['exit']}")
    for h in x['hits']:
        f, ln = h.rsplit(':', 1)
        ch.hard(f'hit {h}', re.search(rf'^\./?{re.escape(f)}:{ln}:', out, re.M), f'{h} reported')
    for f in x['clean']:
        ch.hard(f'clean {f}', not re.search(rf'^\./?{re.escape(f)}:\d+:', out, re.M), f'{f} not reported')
    ch.info('output', True, out[:300])
    return ch


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] != 'script':
        sys.exit(__doc__)
    cases = json.load(open(E / 'cases.json'))
    arms = [('skill', ROOT / 'scripts/leak-sweep.sh')] + [(m.name, m / 'scripts/leak-sweep.sh') for m in sorted((E / 'mutants').iterdir())
                                                           if (m / 'scripts/leak-sweep.sh').exists()]
    res = []
    for arm, s in arms:
        for c in cases:
            ch = score(c, *run(s, c))
            res.append(dict(arm=arm, case=c['id'], **summarize(ch.items, 1.0), checks=ch.items))
    label = a[a.index('--label') + 1] if '--label' in a else time.strftime('%Y-%m-%d') + '-script'
    runs = Path(a[a.index('--runs-dir') + 1]) if '--runs-dir' in a else E / 'runs'   # --runs-dir: the run goes there, not under evals/runs/
    sys.exit(report(runs / label, res, a[a.index('--baseline') + 1] if '--baseline' in a else None))
