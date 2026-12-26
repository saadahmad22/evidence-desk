#!/usr/bin/env python3
"""evalkit's --runs-dir (DESIGN.md §2.1): with it, `plan` sends every job's bundle there and nothing lands under the
eval's own evals/runs/, which only the maintainer's central runs write. `build` is stubbed (a sandbox is not what is under test), so this
runs in a second with no network.  Usage: python3 scripts/skill-evals/tests/test_runs_dir.py [--mutant]
--mutant drops the flag's effect (dest back under evals/runs) and must make the test fail."""
import json, sys, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).absolute().parents[2] / 'fixtures')); import _tmp; del sys.path[0]
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import evalkit

def main(mutant=False):
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        ev = td / 'skill' / 'evals'; (ev / 'mutants' / 'm1').mkdir(parents=True)
        json.dump([{'id': 'c1', 'sandbox': {}}, {'id': 'c2', 'sandbox': {}}], open(ev / 'cases.json', 'w'))
        def fake_build(evals, cid, arm, out, skill_from=None):
            out = Path(out); out.mkdir(parents=True, exist_ok=True); (out / 'PROMPT.md').write_text('x'); return out
        evalkit.build = fake_build
        evalkit.live_repo_guard = lambda: {}
        runs = td / 'data' / 'onboard' / 'evals' / 'runs'
        jobs = evalkit.plan(str(ev), 'r1', str(td / 'root'), runs_dir=None if mutant else str(runs))
        for j in jobs:                       # what collect would do: write the bundle at dest
            Path(j['dest']).mkdir(parents=True, exist_ok=True); (Path(j['dest']) / 'meta.json').write_text('{}')
        checks = [('4 jobs planned (2 arms x 2 cases)', len(jobs) == 4),
                  ('every dest is under --runs-dir', all(Path(j['dest']).is_relative_to(runs.resolve()) for j in jobs)),
                  ('nothing written under evals/runs/', not (ev / 'runs').exists())]
        ok = sum(c for _, c in checks)
        for label, c in checks: print(f"  {'ok ' if c else 'BAD'} {label}")
        print(f'selftest: {ok}/{len(checks)}')
        return 0 if ok == len(checks) else 1

if __name__ == '__main__':
    sys.exit(main('--mutant' in sys.argv))
