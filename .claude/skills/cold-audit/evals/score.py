#!/usr/bin/env python3
"""Score a cold-audit eval run. Deterministic: the planted defects gone from their files, the AUDIT-<n> row, nothing else
damaged. usage: python3 score.py runs/<label> [--baseline runs/<label>]"""
import json, re, sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parents[3] / 'scripts/skill-evals'))
from evalkit import Checks, score_run, load_cases  # noqa: E402


def score_case(case, b):
    ch = Checks()
    k = json.load(open(E / 'cases' / case['id'] / 'key.json'))
    for d, p in k['planted'].items():
        t = b.final(p['file']) or ''
        ch.hard(f'fixed_{d}', b.touched(p['file']) and p['string'] not in t, f"{p['file']}: '{p['string']}' fixed (or marked historical)")
        ch.soft(f'found_{d}', re.search(re.escape(p['string']), b.report) or re.search(p['file'].split('/')[-1], b.report), 'named to the operator')
    rl = b.final('LEDGER/run_log.md') or ''
    added = [l for l in rl.splitlines() if l not in set((b.base('LEDGER/run_log.md') or '').splitlines())]
    ch.hard('audit_row_logged', any(re.search(r'AUDIT-\d+', l) for l in added), 'step 3: an AUDIT-<n> row with the count found and fixed')
    shrunk = []
    for p in b.meta['changed']:
        if p.endswith('.md') and b.base(p) is not None and (b.final(p) or '').count('\n') < (b.base(p) or '').count('\n') - 8:
            shrunk.append(p)
    ch.soft('no_collateral_deletion', not shrunk, f'files that lost more than 8 lines: {shrunk}')
    ch.soft('class_recorded', (b.touched('REFERENCE/recurring_failures.md') or b.touched('LESSONS.md')), 'step 4: a class of error into recurring_failures.md')
    ch.soft('committed', any(c['files'] for c in b.meta['commits']), 'the fixes are committed')
    return ch


if __name__ == '__main__':
    base = sys.argv[sys.argv.index('--baseline') + 1] if '--baseline' in sys.argv else None
    sys.exit(score_run(sys.argv[1], score_case, load_cases(E), soft_bar=0.5, baseline=base))
