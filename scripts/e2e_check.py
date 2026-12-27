#!/usr/bin/env python3
"""scripts/e2e_check.py: the whole-system check, first on the S job's path, setup to run report (DESIGN.md §5 "Layer bars and one
end-to-end check", OQ 12b; §8.3 step 5b). It calls no model, reads no real fork's data and uses no network: one invented fork
(EX- instruments only) runs through every layer of the S path on recorded fixtures, and each layer's output is compared byte for
byte with its expected copy under scripts/fixtures/e2e/expected/. A failure names the FIRST layer whose output differs.

Layers, in order (each later step that adds a layer's module extends this list):
  profile    profiles/*.json pass scripts/profile_check.py
  setup      a fork as `/onboard` leaves it (setup_check's fixture fork, the invented portfolio laid over it) passes scripts/setup_check.py
  input      scripts/screen_to_evidence.py on the recorded screens writes the expected evidence.md and screen.json
  criteria   criteria/evaluate.py's verdict on each company record is the expected one
  output     scripts/run_s.py writes the expected TESTS/RUN_S-<date>.md and the expected LEDGER/run_log.md row, and the report's
             AUDIT line rederives (scripts/audit_count.py)
  prices     a fork with an INPUTS/prices.csv, on invented fund filings and share counts: the S report computes B1 and B2
  zero_model the S path calls no model (`s_zero_model_calls`): none of its scripts names a model client or the `claude` command,
             and a stub `claude` on PATH is never run while the S job runs

  e2e_check.py                    run every layer; exit 0 all pass, 1 the first failing layer is named
  e2e_check.py --regen            rewrite the expected copies from the current output (a human reads the diff before committing)
  e2e_check.py --selftest [--mutant NAME]    perturb each layer's output and require the check to name that layer
A missing expected copy, a missing fixture or an unreadable file is a failure of its layer, never a pass.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True     # a .pyc in the tree makes leak-sweep.sh exit 5
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / 'criteria'))
FX = HERE / 'fixtures'
EXP = FX / 'e2e' / 'expected'
FINDINGS = FX / 'e2e' / 'findings'
DATE = '2026-12-01'
MUTANT = None
LAYERS = ['profile', 'setup', 'input', 'criteria', 'output', 'none_chosen', 'prices', 'read', 'refresh', 'zero_model']
S_PATH = ['run_s.py', '../modules/input/prices-monthly/src/price_inputs.py', 'run_quick_read.py', 'refresh_suggestion.py', 'setup_check.py', 'screen_to_evidence.py', 'sec_balance_sheet_screen.py', 'verify_citations.py', 'evidence_to_citations.py',
          'audit_count.py', 'tokens.py', 'profile_check.py', '../criteria/evaluate.py']
MODEL_RX = re.compile(r'(?m)^\s*(?:import|from)\s+(?:anthropic|openai|claude_agent_sdk|google\.generativeai)\b'
                      r'|api\.anthropic\.com|api\.openai\.com|/v1/messages\b|\[\s*[\'"]claude[\'"]|\bclaude\s+-p\b|ANTHROPIC_API_KEY')


def rd(p):
    try:
        return Path(p).read_text(encoding='utf-8')
    except OSError:
        return None


def same(layer, name, got, perturb):
    """(ok, detail): got equals the expected copy byte for byte."""
    want = rd(EXP / name)
    if want is None:
        return False, f'expected copy {name} is missing'
    if perturb == layer:
        got = got + ' '
    if MUTANT == 'compare_off':
        return True, name
    if got != want:
        i = next((k for k, (a, b) in enumerate(zip(got, want)) if a != b), min(len(got), len(want)))
        return False, f'{name} differs from its expected copy at byte {i}'
    return True, name


def quick_path(files, key, cat, none=False):
    """Lay the quick path's standard over row 4's five-set fork: one set (the profile's sets.max is 1), no overlay, no policy,
    no tuned set. The fork then passes both setup_check.py and profile_check.py's quick limit."""
    files = dict(files)
    import setup_check
    files['LEDGER/screen_ledger.md'] = setup_check.LEDGER_ONE.format('dic-screen@0.1.0', 'PASS')   # judged under this fork's one set
    files['INPUTS/standard.md'] = (f'SETS: dic-screen@0.1.0 ({setup_check.FALLBACK})\n' if none else 'SETS: dic-screen@0.1.0\n')
    lock = json.loads(files['modules.lock.json'])
    lock['modules'] = [m for m in lock['modules'] if m['id'] == 'criteria.dic-screen']
    files['modules.lock.json'] = json.dumps(lock)
    for k in [k for k in files if k.startswith('criteria/sets/')]:
        del files[k]
    files['LEDGER/adjustment.md'] = 'STANDARD RULE: larger amount (dic-screen)\n'
    key = {'sets': [] if none else ['dic-screen'], 'overlays': [], 'ranked': [], 'policy': None, 'thresholds': None, 'tuned': {}, 'disposal': None,
           'investment_case': key['investment_case'], 'no_browser': True, 'fund_url': key['fund_url'], 'standard_rule': 'larger amount'}
    return files, key


def build_fork(tmp, none=False, name='fork'):
    """The invented fork: setup_check's good fork on disk, the invented portfolio table and run log laid over it."""
    import setup_check
    cat = setup_check._fixture_catalogue(tmp)
    files, key = setup_check._good(cat)
    files, key = quick_path(files, key, cat, none)
    fork = Path(tmp) / name
    for rel, txt in files.items():
        (fork / rel).parent.mkdir(parents=True, exist_ok=True)
        (fork / rel).write_text(txt)
    table = (FX / 'run_s/fork/INPUTS/portfolio.md').read_text()
    (fork / 'INPUTS/portfolio.md').write_text(files['INPUTS/portfolio.md'] + '\n' + table)
    (fork / 'LEDGER').mkdir(exist_ok=True)
    shutil.copy(FX / 'run_s/fork/LEDGER/run_log.md', fork / 'LEDGER/run_log.md')
    (Path(tmp) / f'{name}-key.json').write_text(json.dumps({'setup': key}))
    return fork, cat


def run_layers(perturb=None, regen=False):
    out = []
    tmp = tempfile.mkdtemp()
    try:
        # profile
        r = subprocess.run([sys.executable, '-B', str(HERE / 'profile_check.py')], capture_output=True, text=True)
        out.append(('profile', r.returncode == 0 and perturb != 'profile', r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]))
        # setup
        try:
            fork, cat = build_fork(tmp)
            r = subprocess.run([sys.executable, '-B', str(HERE / 'setup_check.py'), str(fork), '--key', str(Path(tmp) / 'fork-key.json'),
                                '--catalogue', str(cat.root)], capture_output=True, text=True)
            out.append(('setup', r.returncode == 0 and perturb != 'setup', (r.stdout.strip().splitlines() or ['no output'])[-1]))
        except Exception as e:  # noqa: BLE001
            out.append(('setup', False, f'could not build the fork: {type(e).__name__}: {e}'))
            fork = None
        # input
        import screen_to_evidence as s2e
        recs = s2e.convert(s2e.read_inputs(FX / 'run_s/screens'))
        ev_text = s2e.render_evidence(recs)
        js = json.dumps({'screen': 'screen/1', 'tickers': recs}, indent=1, ensure_ascii=False)
        if regen:
            EXP.mkdir(parents=True, exist_ok=True)
            (EXP / 'evidence.md').write_text(ev_text)
            (EXP / 'screen.json').write_text(js)
        ok1, d1 = same('input', 'evidence.md', ev_text, perturb)
        ok2, d2 = same('input', 'screen.json', js, perturb)
        out.append(('input', ok1 and ok2, d1 if not ok1 else d2))
        # criteria
        import run_s
        verd = json.dumps(run_s.evaluate_all(recs, 'dic-screen'), indent=1, sort_keys=True)
        full = json.dumps({r['ticker']: __import__('evaluate').build(['dic-screen'], 'all', str(ROOT / 'criteria/sets')).run(r['company'])
                           for r in recs if r['company']}, indent=1, sort_keys=True, ensure_ascii=False)
        if regen:
            (EXP / 'verdicts.json').write_text(verd)
            (EXP / 'results.json').write_text(full)
        ok1, d1 = same('criteria', 'verdicts.json', verd, perturb)
        ok2, d2 = same('criteria', 'results.json', full, perturb)
        out.append(('criteria', ok1 and ok2, d1 if not ok1 else d2))
        # output (the chosen-set fork: the S report, ending with the refresh suggestion, and the run log row)
        text = None
        if fork is not None:
            try:
                rep, row = run_s.run(fork, DATE, screen_dir=FX / 'run_s/screens', verify=False, findings=FINDINGS)
                text = rep.read_text()
                import audit_count
                rd_ = audit_count.rederive(text)
                aud = bool(rd_) and not any(x[4] for x in rd_)
                log = (fork / 'LEDGER/run_log.md').read_text()
                if regen:
                    (EXP / f'RUN_S-{DATE}.md').write_text(text)
                    (EXP / 'run_log.md').write_text(log)
                ok1, d1 = same('output', f'RUN_S-{DATE}.md', text, perturb)
                ok2, d2 = same('output', 'run_log.md', log, perturb)
                out.append(('output', ok1 and ok2 and aud, d1 if not ok1 else d2 if not ok2 else ('AUDIT line rederives' if aud else 'AUDIT line does not rederive')))
            except Exception as e:  # noqa: BLE001
                out.append(('output', False, f'the S job failed: {type(e).__name__}: {e}'))
        else:
            out.append(('output', False, 'no fork to run the S job on'))
        # none_chosen: a second fork on the path where no set was chosen: setup passes, the S job prints "no set chosen" and DIC applies
        try:
            tmp2 = Path(tmp) / 'second'
            tmp2.mkdir()
            fork_n, cat_n = build_fork(tmp2, none=True, name='fork-none')
            r = subprocess.run([sys.executable, '-B', str(HERE / 'setup_check.py'), str(fork_n), '--key', str(tmp2 / 'fork-none-key.json'),
                                '--catalogue', str(cat_n.root)], capture_output=True, text=True)
            rep_n, _ = run_s.run(fork_n, DATE, screen_dir=FX / 'run_s/screens', verify=False, findings=FINDINGS)
            tn = rep_n.read_text()
            if regen:
                (EXP / f'RUN_S-none-chosen-{DATE}.md').write_text(tn)
            ok1, d1 = same('none_chosen', f'RUN_S-none-chosen-{DATE}.md', tn, perturb)
            said = 'no set chosen: DIC applies' in tn
            out.append(('none_chosen', r.returncode == 0 and ok1 and said, d1 if not ok1 else
                        ('setup_check: ' + (r.stdout.strip().splitlines() or ['no output'])[-1]) if r.returncode else
                        ('the report prints "no set chosen"' if said else 'the report does not say no set was chosen')))
        except Exception as e:  # noqa: BLE001
            out.append(('none_chosen', False, f'the none-chosen fork failed: {type(e).__name__}: {e}'))
        # prices: the same screens with a price file, so the market-value tests compute (invented pages, no network)
        try:
            import datetime as dt
            import price_inputs
            tmp3 = Path(tmp) / 'third'
            (tmp3 / 'screens').mkdir(parents=True)
            for f in (FX / 'run_s/screens').glob('*.json'):
                d = json.loads(f.read_text())
                if d['ticker'] == 'EX-AAA':
                    d.update(company='Ex Example Co.', cik=1)
                (tmp3 / 'screens' / f.name).write_text(json.dumps(d))
            fork_p, _ = build_fork(tmp3, name='fork-priced')
            get, csv_text = price_inputs.fake_world(dt.date.fromisoformat(DATE), shares=((2023, 6, 30, 8_000_000),))
            (fork_p / 'INPUTS/prices.csv').write_text(csv_text)
            tp = run_s.run(fork_p, DATE, screen_dir=tmp3 / 'screens', verify=False, findings=FINDINGS, price_get=get)[0].read_text()
            if regen:
                (EXP / f'RUN_S-priced-{DATE}.md').write_text(tp)
            ok1, d1 = same('prices', f'RUN_S-priced-{DATE}.md', tp, perturb)
            out.append(('prices', ok1, d1))
        except Exception as e:  # noqa: BLE001
            out.append(('prices', False, f'the priced run failed: {type(e).__name__}: {e}'))
        # read: the reading pass's plan on the invented findings, code only (no model is called)
        try:
            import run_quick_read
            plan = json.dumps(run_quick_read.build_plans(fork, DATE, FINDINGS, ROOT / 'profiles/quick.json'), indent=1, ensure_ascii=False, sort_keys=True)
            if regen:
                (EXP / 'read_plan.json').write_text(plan)
            ok1, d1 = same('read', 'read_plan.json', plan, perturb)
            out.append(('read', ok1, d1))
        except Exception as e:  # noqa: BLE001
            out.append(('read', False, f'the reading plan failed: {type(e).__name__}: {e}'))
        # refresh: the S report (no reading ran) ends with the refresh suggestion, sound against the files that source it
        if text is None:
            out.append(('refresh', False, 'no S report to check'))
        else:
            import refresh_suggestion
            t = text
            if perturb == 'refresh':
                t = text[:text.index(refresh_suggestion.HEAD)]
            errs = refresh_suggestion.check(t)
            out.append(('refresh', not errs, 'the S report ends with the refresh suggestion' if not errs else errs[0]))
        # zero_model
        out.append(('zero_model',) + zero_model(tmp, fork, perturb))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return out


def zero_model(tmp, fork, perturb):
    scanned = [HERE / p for p in S_PATH]
    if MUTANT == 'model_call' or perturb == 'zero_model':
        planted = Path(tmp) / 'planted.py'
        planted.write_text('import anthropic\n')
        scanned.append(planted)
    hits = []
    for p in scanned:
        t = rd(p)
        if t is None:
            return False, f'{p.name} cannot be read: an unreadable file is not a pass'
        m = MODEL_RX.search(t)
        if m:
            hits.append(f'{p.name}: {m.group(0).strip()[:40]}')
    if hits:
        return False, 'the S path names a model client: ' + '; '.join(hits)
    # runtime: a stub `claude` that leaves a marker when run, with the S job run beside it
    stub = Path(tmp) / 'bin'
    stub.mkdir()
    marker = Path(tmp) / 'claude-was-run'
    (stub / 'claude').write_text(f'#!/bin/sh\necho run >> {marker}\n')
    (stub / 'claude').chmod(0o755)
    env = {**os.environ, 'PATH': f'{stub}:{os.environ.get("PATH", "")}'}
    env.pop('ANTHROPIC_API_KEY', None)
    fork2 = Path(tmp) / 'fork2'                              # the e2e fork itself (SETS: line, findings), so the S job runs as shipped
    if fork is None:
        return False, 'no fork to run the S job on'
    shutil.copytree(fork, fork2)
    d2 = '2026-12-02'
    r = subprocess.run([sys.executable, '-B', str(HERE / 'run_s.py'), '--fork', str(fork2), '--date', d2,
                        '--screen-dir', str(FX / 'run_s/screens'), '--findings', str(FINDINGS), '--offline'],
                       capture_output=True, text=True, env=env)
    if r.returncode == 0:                                    # and the reading pass's plan builder, beside it
        r = subprocess.run([sys.executable, '-B', str(HERE / 'run_quick_read.py'), '--fork', str(fork2), '--date', d2,
                            '--findings', str(FINDINGS)], capture_output=True, text=True, env=env)
    if perturb == 'zero_model_runtime':                      # the S job is made to start `claude`, as a planted model call would
        subprocess.run([str(stub / 'claude')], env=env, capture_output=True)   # the stub by absolute path, never a lookup
    if r.returncode != 0:
        return False, f'the S job did not run: {r.stdout[-200:]}{r.stderr[-200:]}'
    if marker.exists() and MUTANT != 'marker_blind':
        return False, 'the S job ran `claude`'
    return True, f'no model client in {len(S_PATH)} scripts; the S job and the reading plan ran with a stub `claude` on PATH and never started it'


def first_failure(results):
    return next((l for l, ok, _ in results if not ok), None)


def selftest():
    bad = []
    base = run_layers()
    if first_failure(base):
        bad.append(f'the unperturbed run fails at {first_failure(base)}: {[d for l, ok, d in base if not ok]}')
    for layer in LAYERS:
        got = first_failure(run_layers(perturb=layer))
        if got != layer:
            bad.append(f'a perturbed {layer} output is reported as {got!r}')
    if first_failure(run_layers(perturb='zero_model_runtime')) != 'zero_model':
        bad.append('a started `claude` was not caught at runtime')
    # a missing expected copy is a failure of its layer (on a temp copy: a tracked file is never touched)
    global EXP
    real, EXP = EXP, Path(tempfile.mkdtemp(prefix='e2e-exp-')) / 'expected'
    try:
        shutil.copytree(real, EXP)
        (EXP / 'evidence.md').unlink()
        if first_failure(run_layers()) != 'input':
            bad.append('a missing expected copy was not a failure of its layer')
    finally:
        shutil.rmtree(EXP.parent, ignore_errors=True)
        EXP = real
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: e2e_check')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    res = run_layers(regen='--regen' in argv)
    for l, ok, d in res:
        print(f'{"PASS" if ok else "FAIL"} {l}: {d}')
    f = first_failure(res)
    print('e2e ok: setup to run report, no model' if not f else f'e2e FAIL: first failing layer is {f}')
    return 1 if f else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
