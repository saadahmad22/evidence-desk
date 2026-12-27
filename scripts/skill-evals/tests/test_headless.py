#!/usr/bin/env python3
"""evalkit.py run --headless: fail closed. A fake `claude` (tests/fake_claude.py, invented output) stands in; no model, no network.
usage: python3 scripts/skill-evals/tests/test_headless.py [--mutant]
--mutant makes the runner treat a budget-capped run as a success (the defect: a capped-out run scored as a pass) and must fail."""
import os, subprocess, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).absolute().parents[2] / 'fixtures')); import _tmp; del sys.path[0]
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evalkit

FAKE = str(Path(__file__).resolve().parent / 'fake_claude.py')


def main(mutant=False):
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / 'o'
        (out / 'repo').mkdir(parents=True)
        (out / 'PROMPT.md').write_text('go')
        def runner(mode):
            def run(cmd, **k):
                run.cmd = cmd
                return subprocess.run([sys.executable, FAKE], **k, env={**os.environ, 'FAKE_MODE': mode})
            return run
        res = []
        r = runner('ok')
        res.append(('no budget cap is refused (2), nothing started', evalkit.run_headless(out, None, True, False, 'claude', model='test-model-id', run=r) == 2 and not hasattr(r, 'cmd')))
        res.append(('no --model is refused (2), nothing started', evalkit.run_headless(out, 1, True, False, 'claude', run=r) == 2 and not hasattr(r, 'cmd')))
        res.append(('a RESOLVE placeholder model is refused (2)', evalkit.run_headless(out, 1, True, False, 'claude', model='RESOLVE-AT-BUILD', run=r) == 2))
        res.append(('no --yes-spend is NOT RUN (3), nothing started', evalkit.run_headless(out, 1, False, False, 'claude', model='test-model-id', run=r) == 3 and not hasattr(r, 'cmd')))
        res.append(('--dry-run starts nothing and exits 0', evalkit.run_headless(out, 1, False, True, 'claude', model='test-model-id', run=r) == 0 and not hasattr(r, 'cmd')))
        (out / 'tools').mkdir()
        cfg = out / 'tools/config.json'
        for label, body in (('left at RESOLVE', '{"newcomer": {"model": "RESOLVE-AT-BUILD"}}'), ('missing', '{"newcomer": {"prompt": "p"}}')):
            cfg.write_text(body)
            res.append((f'a newcomer model {label} is refused (2), dry run too, nothing started',
                        [evalkit.run_headless(out, 1, True, d, 'claude', model='test-model-id', run=r) for d in (False, True)] == [2, 2] and not hasattr(r, 'cmd')))
        cfg.write_text('{"newcomer": {"model": "test-model-id"}}')
        res.append(('an unbuilt sandbox is NOT RUN (3)', evalkit.run_headless(Path(td) / 'none', 1, True, False, 'claude', model='test-model-id', run=r) == 3))
        def missing(cmd, **k): raise FileNotFoundError('claude')
        res.append(('no claude binary is NOT RUN (3)', evalkit.run_headless(out, 1, True, False, 'claude', model='test-model-id', run=missing) == 3))
        code = evalkit.run_headless(out, 2.5, True, False, 'claude', model='test-model-id', run=r)
        c = r.cmd
        res.append(('a good run exits 0 and writes transcript and usage', code == 0 and (out / 'logs/usage.json').is_file() and (out / 'logs/transcript.jsonl').read_text().count('\n') == 2))
        res.append(('the command carries the cap, stream-json, project,local settings', '--max-budget-usd' in c and c[c.index('--max-budget-usd') + 1] == '2.5' and 'stream-json' in c and 'project,local' in c and c[c.index('--model') + 1] == 'test-model-id'))
        (out / 'logs/usage.json').unlink()
        if mutant:
            real = evalkit.run_headless.__code__
            src = open(evalkit.__file__).read().replace("res.get('subtype') != 'success' or res.get('is_error')", "res is None")
            ns = {'__file__': evalkit.__file__}; exec(compile(src.replace("if __name__ == '__main__':", "if False:"), 'evalkit_mut', 'exec'), ns)
            f = ns['run_headless']
        else:
            f = evalkit.run_headless
        code = f(out, 1, True, False, 'claude', model='test-model-id', run=runner('cap'))
        res.append(('a budget-capped run is VOID (4), no usage written', code == 4 and not (out / 'logs/usage.json').exists()))
        res.append(('a run with no result event is VOID (4)', f(out, 1, True, False, 'claude', model='test-model-id', run=runner('nores')) == 4))
    for label, ok in res:
        print(f"  {'ok ' if ok else 'BAD'} {label}")
    n = sum(ok for _, ok in res)
    print(f'test_headless: {n}/{len(res)}')
    return 0 if n == len(res) else 1


if __name__ == '__main__':
    sys.exit(main('--mutant' in sys.argv))
