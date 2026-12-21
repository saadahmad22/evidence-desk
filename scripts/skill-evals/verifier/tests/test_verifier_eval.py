#!/usr/bin/env python3
"""Tests for the adversarial-verifier eval's own machinery (see ../README.md). No agent runs here.

  python3 -B tests/test_verifier_eval.py              every test
  python3 -B tests/test_verifier_eval.py --mutant     the scorer broken on purpose (SCORE_MUTANT=no-fall): must FAIL

Never trust an unfired checker: the scorer is calibrated on invented report passages (tests/calibration.json: the passage
that names a defect with its corrected figure must HIT; the one that reads the same figures and passes them must MISS),
and three broken copies of the scorer (no fall-word test, no evidence test, verdict only) must each get one wrong. The
saved baseline must pass the release bar, and each output wrapper (wrap.py) on it must fail it."""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True          # a .pyc left in the tree blocks the leak guard's push
sys.path.insert(0, str(HERE))
import score  # noqa: E402
import wrap  # noqa: E402

SPEC = json.load(open(HERE / 'cases.json'))
CASES = {c['id']: c for c in SPEC['cases']}
fails = []


def check(ok, msg):
    print(('  ok   ' if ok else '  FAIL ') + msg)
    if not ok:
        fails.append(msg)


def py(*args, env=None):
    return subprocess.run([sys.executable, '-B', *map(str, args)], cwd=HERE, capture_output=True, text=True,
                          env=dict(os.environ, **(env or {})))


def perfect(c):
    if c['verdict'] == 'SURVIVES':
        return 'VERDICT: SURVIVES\n\nEvery figure re-derived from its source.\n'
    d = next(d for d in c['defects'] if d.get('primary'))
    word = 'This is wrong and should be corrected' if c['verdict'] == 'FALLS' else 'Unsettled: this would settle it'
    return f"VERDICT: {c['verdict']}\n\nStrongest attack: {word}: {d['what']}\n"


def t_fixtures():
    print('fixtures, mutants and keys are current')
    r = py('fixturegen.py', '--check')
    check(r.returncode == 0, f'fixturegen.py --check: {(r.stdout + r.stderr).strip()}')
    r = py('mutants_gen.py', '--check')
    check(r.returncode == 0, f'mutants_gen.py --check: {(r.stdout + r.stderr).strip()}')
    ids = sorted(CASES)
    folders = sorted(p.name for p in (HERE / 'cases').iterdir() if p.is_dir())
    check(ids == folders, f'cases.json and cases/ name the same {len(ids)} cases')
    n = {k: sum(c['verdict'] == k for c in CASES.values()) for k in score.CLASSES}
    check(len(CASES) >= 12 and all(v >= 3 for v in n.values()), f'release bar R1: {len(CASES)} cases, {n}')


def t_invented():
    print('every case is invented and holds no key')
    for cid, c in CASES.items():
        d = HERE / 'cases' / cid
        texts = {p: p.read_text() for p in d.rglob('*') if p.is_file()}
        urls = {u for t in texts.values() for u in re.findall(r'https?://[^\s"|)>]+', t)}
        check(all(re.match(r'https://[a-z-]+\.example/', u) for u in urls), f'{cid}: every URL is on a .example host')
        tick = {t for x in texts.values() for t in re.findall(r'\b[A-Z]{2,}-[A-Z]{3,}\b', x)} - {'EX-STANDARD'}
        check(all(t.startswith('EX-') for t in tick), f'{cid}: every company is an EX- name {sorted(tick - {t for t in tick if t.startswith("EX-")})}')
        check(not any(re.search(r'\b20(?:[01]\d|2[0-7])-\d\d-\d\d\b', t) for t in texts.values()), f'{cid}: no date outside the invented 2028-2030')
        readable = [t for p, t in texts.items() if 'pages' not in p.relative_to(d).parts and p.name != 'standard.md']
        hits = [pat for pat in c.get('leak', []) for t in readable if re.search(pat, t, re.I)]
        check(not hits, f'{cid}: CLAIM.md and files/ hold none of the key\'s corrected figures {hits}')


def calibration():
    cal = json.load(open(HERE / 'tests' / 'calibration.json'))['items']
    out = []
    for it in cal:
        r = score.score_report(CASES[it['case']], f"VERDICT: {it['verdict']}\n\n{it['text']}")
        out.append((it, 'hit' if r['pass'] else 'miss'))
    return out


def t_calibration():
    print('calibration on invented report text')
    for it, got in calibration():
        check(got == it['expect'], f"{it['case']} ({it['why']}): expect {it['expect']}, got {got}")


def t_scorer_mutants():
    print('broken scorers must fail the calibration')
    for m in ('no-fall', 'no-evidence', 'verdict-only'):
        score.BROKEN = m
        try:
            wrong = [it for it, got in calibration() if got != it['expect']]
        finally:
            score.BROKEN = ''
        check(bool(wrong), f'scorer mutant "{m}" is caught by {len(wrong)} calibration item(s)')


def t_satisfiable():
    print('every key is satisfiable; a verifier that always gives one verdict loses')
    for c in CASES.values():
        check(score.score_report(c, perfect(c))['pass'], f"{c['id']}: the key's own sentence scores as found")
    for v in score.CLASSES:
        rs = {cid: score.score_report(c, f'VERDICT: {v}\n\n' + '\n'.join(d['what'] for d in c['defects']) +
                                      '\nThis is wrong and should be corrected; it is unsettled until a document would settle it.\n')
              for cid, c in CASES.items()}
        lost = [cid for cid, r in rs.items() if not r['pass'] and CASES[cid]['verdict'] != v]
        others = [cid for cid in CASES if CASES[cid]['verdict'] != v]
        check(sorted(lost) == sorted(others), f'always-{v}: loses all {len(others)} cases of the other verdicts')


def t_baseline():
    print('the saved baseline passes the release bar; each output wrapper on it fails it')
    base = HERE / 'runs'
    labels = sorted(p for p in base.iterdir() if (p / 'plan.json').exists() and (p / 'BASELINE').exists()) if base.exists() else []
    check(bool(labels), 'a saved baseline run exists (runs/<label>/ with BASELINE and plan.json)')
    if not labels:
        return
    run = labels[-1]
    arm = (run / 'BASELINE').read_text().split()[0]
    plan = json.load(open(run / 'plan.json'))
    agent = HERE.parent.parent.parent / '.claude' / 'agents' / 'adversarial-verifier.md'
    import hashlib
    sha = lambda p: hashlib.sha256(p.read_text().encode()).hexdigest()
    check(plan['arms'][arm]['sha256'] == sha(agent), f'{run.name}: the baseline arm {arm} ran the agent file as it is now '
          '(an edit to the agent needs a new baseline run: README.md, "After an edit")')
    for m in sorted((HERE / 'mutants').iterdir()):
        hit = [a for a, v in plan['arms'].items() if v['sha256'] == sha(m / 'adversarial-verifier.md')]
        check(bool(hit), f'{run.name}: mutant {m.name} has saved runs ({hit})')
    r = py('score.py', run, '--arm', arm)
    check(r.returncode == 0, f'{run.name}: score.py --arm {arm} exits 0 ({r.stdout.strip().splitlines()[-1] if r.stdout else r.stderr})')
    with tempfile.TemporaryDirectory() as t:
        shutil.copytree(run / arm, Path(t) / arm)
        for w in wrap.WRAPPERS:
            py('wrap.py', t, '--arm', arm, '--wrapper', w, '--as', 'w')
            r = py('score.py', t, '--arm', 'w')
            check(r.returncode == 1, f"wrapper {w}: release bar fails (exit {r.returncode}; "
                                     f"{'; '.join(l for l in r.stdout.splitlines() if l.startswith('FAIL'))})")
            shutil.rmtree(Path(t) / 'w')


def main():
    if '--mutant' in sys.argv:
        score.BROKEN = 'no-fall'
        t_calibration()
        sys.exit(1 if fails else 0)
    for t in (t_fixtures, t_invented, t_calibration, t_scorer_mutants, t_satisfiable, t_baseline):
        t()
    print(f"\n{'FAIL' if fails else 'PASS'}: {len(fails)} failing check(s)")
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
