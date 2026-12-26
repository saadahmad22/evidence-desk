#!/usr/bin/env python3
"""usage: fixtures.py <id> <spec.py | cases.json>    recompute a package's fixtures/cases.json
        fixtures.py --selftest
A spec.py defines COMPANIES (name -> company dict) and CASES (id, company, sets, policy). A cases.json is a package's own
earlier fixtures file: its companies and cases are re-read, and every expected value (combined, leads, tests) is recomputed by
criteria/fixture_bar.compute, so a change to a package's blocks refreshes the fixtures without a spec."""
import sys, json, runpy
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'criteria'))
import fixture_bar as fb


def load(spec):
    if str(spec).endswith('.json'):
        d = json.load(open(spec))
        return {'COMPANIES': d['companies'], 'CASES': d['cases']}
    return runpy.run_path(spec)


def build(sid, spec):
    pkg = ROOT / f'criteria/sets/{sid}/0.1.0'
    cos = spec['COMPANIES']; cases = []
    for c in spec['CASES']:
        got = fb.compute(pkg, dict(c, _company=cos[c['company']]), fb.SETS_ROOT)
        cases.append(dict({k: c[k] for k in ('id', 'company', 'sets', 'policy')}, **{k: got[k] for k in ('combined', 'leads', 'tests')}))
    return cos, cases


if __name__ == '__main__':
    if sys.argv[1:] == ['--selftest']:
        sid = 'aaoifi-ss21'; f = ROOT / f'criteria/sets/{sid}/0.1.0/fixtures/cases.json'
        old = json.load(open(f)); cos, cases = build(sid, load(f))
        ok = cases == old['cases']
        print('fixtures selftest:', 'PASS (recomputing aaoifi-ss21 reproduces its committed cases)' if ok else 'FAIL'); sys.exit(0 if ok else 1)
    if len(sys.argv) != 3 or sys.argv[1].startswith('-'):
        print(__doc__); sys.exit(0 if sys.argv[1:] in (['-h'], ['--help']) else 2)
    sid, specf = sys.argv[1], sys.argv[2]
    pkg = ROOT / f'criteria/sets/{sid}/0.1.0'
    cos, cases = build(sid, load(specf))
    out = {"about": f"{sid}@0.1.0's fixture companies (DESIGN.md §2.1 fixtures/, §8.3 step 11's bar, P5): invented EX- names, every figure invented. Each case's combined, leads and tests are what criteria/evaluate.py computes on the packages under criteria/sets/; criteria/fixture_bar.py refuses a stale one and counts the bar (five companies alone, one SPLIT, one all-N/A).",
           "package": f"{sid}@0.1.0", "companies": cos, "cases": cases}
    (pkg / 'fixtures/cases.json').write_text(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    for c in cases: print(c['id'], c['combined'], {k: v for k, v in c['tests'].get(sid, {}).items()})
