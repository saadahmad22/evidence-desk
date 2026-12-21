#!/usr/bin/env python3
"""/contribute's eval (deterministic, no model, about 20 s per arm).

Usage:  python3 score.py [--label <YYYY-MM-DD>-<what>] [--baseline runs/<dir>] [--runs-dir DIR]
Runs two arms on the fixed cases (cases.json):
  skill    scripts/contribute.py of this checkout;
  mutant   each mutants/<name>.json applied to a copy of the template's scripts (a find/replace that switches one gate off);
           it must fail at least one case (the fired check).
Writes <runs-dir>/<label>/<arm>/results.json and, with --baseline, compares: a case that passed in the baseline's skill arm and
fails now is a regression.
Exit:   0 every case passes, every mutant caught, no regression · 1 a case fails or a regression · 2 a mutant not caught
"""
import json, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL = HERE.parents[3]                     # the template root: evals -> contribute -> skills -> .claude -> root


def arm(root):
    r = subprocess.run([sys.executable, '-B', str(Path(root) / 'scripts/contribute.py'), '--selftest'],
                       capture_output=True, text=True, cwd=root)
    got = {}
    for line in r.stdout.splitlines():
        m = re.match(r'^  (ok |BAD) (.*)$', line)
        if m:
            label = m.group(2).split(': ')[0] if ': ' in m.group(2) else m.group(2)
            got[label] = m.group(1).strip() == 'ok'
    cases = json.loads((HERE / 'cases.json').read_text())['cases']
    return {c['id']: got.get(c['label'], False) for c in cases}


def main(argv):
    label, baseline, runs = None, None, HERE / 'runs'
    it = iter(argv)
    for a in it:
        if a == '--label': label = next(it)
        elif a == '--baseline': baseline = next(it)
        elif a == '--runs-dir': runs = Path(next(it))
    rc = 0
    res = {'skill': arm(TPL)}
    failed = [k for k, v in res['skill'].items() if not v]
    print(f"skill: {len(res['skill']) - len(failed)}/{len(res['skill'])} cases pass" + (f"; FAIL {', '.join(failed)}" if failed else ''))
    rc = 1 if failed else 0
    for mf in sorted((HERE / 'mutants').glob('*.json')):
        mu = json.loads(mf.read_text())
        with tempfile.TemporaryDirectory() as td:
            for p in ('scripts', 'criteria', 'schemas', 'LICENSE'):
                s = TPL / p
                (shutil.copytree(s, Path(td) / p, ignore=shutil.ignore_patterns('__pycache__')) if s.is_dir()
                 else shutil.copy(s, Path(td) / p))
            f = Path(td) / mu['file']
            src = f.read_text()
            if src.count(mu['find']) != 1:
                print(f"mutant {mf.stem}: its target is not in {mu['file']} exactly once: the mutant is stale"); return 2
            f.write_text(src.replace(mu['find'], mu['replace']))
            res[mf.stem] = arm(td)
        lost = [k for k, v in res[mf.stem].items() if not v]
        print(f"mutant {mf.stem}: {'caught on ' + ', '.join(lost) if lost else 'NOT CAUGHT'}")
        if not lost:
            rc = max(rc, 2)
    if baseline:
        b = json.loads((HERE / baseline / 'skill/results.json').read_text())
        reg = [k for k, v in b.items() if v and not res['skill'].get(k)]
        print(f"regression against {baseline}: {', '.join(reg) if reg else 'none'}")
        if reg:
            rc = max(rc, 1)
    if label:
        for name, r in res.items():
            d = Path(runs) / label / name
            d.mkdir(parents=True, exist_ok=True)
            (d / 'results.json').write_text(json.dumps(r, indent=1) + '\n')
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
