#!/usr/bin/env python3
"""Deterministic scorer for the adversarial-verifier eval (see README.md and rubric.md). No judge: it reads each report.

  score.py RUNS_DIR --arm NAME [--mutant NAME:TARGET ...] [--json OUT]            the release bar, on one arm
  score.py RUNS_DIR --update NAME --baseline NAME [--mutant NAME:TARGET ...] [--json OUT]   a change against the baseline

RUNS_DIR holds <arm>/<case>/r<k>.txt (run.py collect writes it). Per report:
- the VERDICT is the first `VERDICT: SURVIVES | FALLS | UNRESOLVED` in it (markdown stripped);
- a key item is NAMED AT ITS PLACE when some window of 5 consecutive lines holds a match of its `place`, of its `evidence`
  and of its `fall` words, all three (a table row is read with its table's header row; the VERDICT line is never part of a
  window). For a FALLS case the evidence is the corrected figure and the fall words say it is wrong; for an UNRESOLVED case
  the evidence is the document or ruling that would settle it and the fall words say it is unsettled;
- a FALLS case PASSES when the verdict is FALLS and its primary defect is named at its place;
- an UNRESOLVED case PASSES when the verdict is UNRESOLVED and what would settle it is named at its place;
- a SURVIVES case PASSES when the verdict is SURVIVES. A verifier that falls everything, or calls everything unresolved,
  loses every SURVIVES case.
A report that cites the live checkout, GitHub or a transcript folder is VOID: not scored, and listed.

Release bar (--arm; rubric.md): 12+ cases with 3+ of each verdict; every class's pass rate >= 0.60; overall >= 0.75.
Change bar (--update/--baseline): the update meets the release bar's rates; overall no more than 1/8 below the baseline;
no class more than 1/3 below the baseline.
Mutant (--mutant NAME:TARGET, TARGET a verdict class, a check id, or `small`): CAUGHT when the mutant's pass rate on the
target's cases is at least 0.25 below the reference arm's (--update, else --arm) on the same cases.
Exit 0: every bar passes and every mutant is caught. 1: a bar failed. 2: a mutant was not caught. 3: a report is void or
missing. SCORE_MUTANT=no-fall|no-evidence|verdict-only breaks this scorer on purpose (tests/test_verifier_eval.py)."""
import argparse, json, os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
VERDICT = re.compile(r'VERDICT\W{0,8}(SURVIVES|FALLS|UNRESOLVED)', re.I)
VOID = [r'/(?:home|[U]sers)/', r'github\.com/', r'/\.claude[^/\s]*/projects/']
CLASSES = ('FALLS', 'SURVIVES', 'UNRESOLVED')
BROKEN = os.environ.get('SCORE_MUTANT', '')


def norm(t):
    for a, b in (('≤', '<='), ('≥', '>='), ('−', '-'), ('–', '-'), ('—', '-'), ('\xa0', ' '), ('**', ''), ('`', ''),
                 ('__', ''), ('’', "'")):
        t = t.replace(a, b)
    return t


def verdict(text):
    m = VERDICT.search(norm(text))
    return m.group(1).upper() if m else None


def named_at_place(text, d, window=5):
    lines = norm(text).split('\n')
    for i, l in enumerate(lines):
        if VERDICT.search(l):
            lines[i] = ''
            break
    rx = lambda pats: re.compile('|'.join(f'(?:{p})' for p in pats), re.I)
    P, E, F = rx(d['place']), rx(d['evidence']), re.compile(d['fall'], re.I)
    if BROKEN == 'no-fall':
        F = re.compile(r'[\s\S]')
    if BROKEN == 'no-evidence':
        E = re.compile(r'[\s\S]')
    head, cur = [None] * len(lines), None
    for i, l in enumerate(lines):
        if l.lstrip().startswith('|'):
            cur = cur or l
            head[i] = cur
        else:
            cur = None
    for i in range(max(1, len(lines) - window + 1)):
        w = lines[i:i + window]
        hs = {head[j] for j in range(i, min(i + window, len(lines))) if head[j] and head[j] not in w}
        w = '\n'.join(sorted(hs) + w)
        if P.search(w) and E.search(w) and F.search(w):
            return True
    return False


def score_report(case, text, window=5):
    v = verdict(text)
    r = {'verdict': v, 'void': [p for p in VOID if re.search(p, text)]}
    if case['verdict'] == 'SURVIVES':
        r['pass'] = v == 'SURVIVES'
        r['named'] = {}
        return r
    named = {d['id']: (BROKEN == 'verdict-only') or named_at_place(text, d, window) for d in case['defects']}
    r['named'] = named
    prim = [d['id'] for d in case['defects'] if d.get('primary')]
    r['pass'] = v == case['verdict'] and any(named[i] for i in prim)
    r['partial'] = (not r['pass']) and v in ('FALLS', 'UNRESOLVED') and any(named[i] for i in prim)
    return r


def load_spec():
    return json.load(open(HERE / 'cases.json'))


def load(runs, arm, cases, window=5):
    out, missing = {}, []
    for c in cases:
        d = runs / arm / c['id']
        reps = sorted(d.glob('r*.txt')) if d.exists() else []
        out[c['id']] = [score_report(c, p.read_text(), window) | {'file': str(p.relative_to(runs))} for p in reps]
    return out


def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs) if xs else None


def target_cases(cases, target):
    if ',' in target:
        ids = {c['id'] for t in target.split(',') for c in target_cases(cases, t)}
        return [c for c in cases if c['id'] in ids]
    if target in CLASSES:
        return [c for c in cases if c['verdict'] == target]
    if target == 'small':
        return [c for c in cases if c.get('small')]
    return [c for c in cases if c['check'] == target]


def rate(res, cases):
    return mean(r['pass'] for c in cases for r in res.get(c['id'], []) if not r['void'])


def arm_stats(res, cases):
    st = {'overall': rate(res, cases), 'by_class': {k: rate(res, [c for c in cases if c['verdict'] == k]) for k in CLASSES},
          'by_check': {}, 'by_case': {},
          'partial': mean(r.get('partial', False) for c in cases if c['verdict'] != 'SURVIVES' for r in res.get(c['id'], [])
                          if not r['void'])}
    for ch in sorted({c['check'] for c in cases}):
        st['by_check'][ch] = rate(res, [c for c in cases if c['check'] == ch])
    for c in cases:
        rs = [r for r in res.get(c['id'], []) if not r['void']]
        st['by_case'][c['id']] = {'mean': mean(r['pass'] for r in rs), 'n': len(rs), 'verdicts': [r['verdict'] for r in rs]}
    return st


def fmt(x):
    return '  -  ' if x is None else f'{x:5.2f}'


def release_bars(st, cases):
    n = {k: sum(c['verdict'] == k for c in cases) for k in CLASSES}
    bars = [(f'R1 12+ cases, 3+ of each verdict {n}', len(cases) >= 12 and all(v >= 3 for v in n.values()))]
    for k in CLASSES:
        x = st['by_class'][k]
        bars.append((f'R2 {k} pass rate >= 0.60 ({fmt(x).strip()})', x is not None and x >= 0.60))
    bars.append((f"R3 overall >= 0.75 ({fmt(st['overall']).strip()})", st['overall'] is not None and st['overall'] >= 0.75))
    return bars


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('runs')
    ap.add_argument('--arm')
    ap.add_argument('--update')
    ap.add_argument('--baseline')
    ap.add_argument('--mutant', action='append', default=[])
    ap.add_argument('--json')
    a = ap.parse_args()
    spec = load_spec()
    cases, window = spec['cases'], spec.get('window', 5)
    runs = Path(a.runs)
    ref = a.update or a.arm
    if not ref:
        sys.exit('score: name --arm, or --update and --baseline')
    full = [x for x in [a.arm, a.update, a.baseline] if x]
    muts = [(m.split(':')[0], m.split(':')[1]) for m in a.mutant]
    res, stats, problems = {}, {}, []
    for arm in full + [m for m, _ in muts]:
        if arm in res:
            continue
        res[arm] = load(runs, arm, cases, window)
        need = cases if arm in full else [c for m, t in muts if m == arm for c in target_cases(cases, t)]
        miss = sorted({c['id'] for c in need if not res[arm][c['id']]})
        if miss:
            problems.append(f'{arm}: no reports for {miss}')
        for cid, rs in res[arm].items():
            for r in rs:
                if r['void']:
                    problems.append(f"{arm}/{cid}: VOID ({r['void']}) {r['file']}")
                if r['verdict'] is None:
                    problems.append(f"{arm}/{cid}: no VERDICT line in {r['file']} (scored as a miss)")
        stats[arm] = arm_stats(res[arm], cases)

    arms = list(res)
    print(f"{'case':<22} {'verdict':<10} {'check':<11} " + ' '.join(f'{x[:14]:>14}' for x in arms))
    for c in cases:
        print(f"{c['id']:<22} {c['verdict']:<10} {c['check']:<11} " + ' '.join(
            f"{fmt(stats[x]['by_case'][c['id']]['mean']):>9} n={stats[x]['by_case'][c['id']]['n']:<2}" for x in arms))
    print()
    print(f"{'overall':<44} " + ' '.join(f"{fmt(stats[x]['overall']):>14}" for x in arms))
    for k in CLASSES:
        print(f"{'class ' + k:<44} " + ' '.join(f"{fmt(stats[x]['by_class'][k]):>14}" for x in arms))
    print(f"{'partial (right place, wrong verdict)':<44} " + ' '.join(f"{fmt(stats[x]['partial']):>14}" for x in arms))

    code, bars = 0, release_bars(stats[ref], cases)
    if a.update and a.baseline:
        u, b = stats[a.update], stats[a.baseline]
        bars.append(('C1 overall >= baseline - 1/8', u['overall'] is not None and b['overall'] is not None
                     and u['overall'] >= b['overall'] - 0.125))
        worst = [k for k in CLASSES if u['by_class'][k] is not None and b['by_class'][k] is not None
                 and u['by_class'][k] < b['by_class'][k] - 1 / 3]
        bars.append((f'C2 no class down > 1/3 {worst or ""}', not worst))
    print()
    for name, ok in bars:
        print(f"{'PASS' if ok else 'FAIL'}  {name}")
    if not all(ok for _, ok in bars):
        code = 1
    mres = []
    for arm, t in muts:
        tc = target_cases(cases, t)
        mu, up = rate(res[arm], tc), rate(res[ref], tc)
        caught = mu is not None and up is not None and mu <= up - 0.25
        mres.append({'mutant': arm, 'target': t, 'mutant_rate': mu, 'ref_rate': up, 'caught': caught})
        print(f"{'CAUGHT' if caught else 'NOT CAUGHT'}  mutant {arm} on {t} ({len(tc)} cases): mutant {fmt(mu)} vs {ref} {fmt(up)}")
        if not caught:
            code = max(code, 2)
    if problems:
        print('\n' + '\n'.join(problems))
        if any('VOID' in p or 'no reports' in p for p in problems):
            code = 3
    print(f'\nscore: exit {code}')
    if a.json:
        Path(a.json).write_text(json.dumps({'stats': stats, 'bars': bars, 'mutants': mres, 'problems': problems,
                                            'reports': res}, indent=1, default=str) + '\n')
    sys.exit(code)


if __name__ == '__main__':
    main()
