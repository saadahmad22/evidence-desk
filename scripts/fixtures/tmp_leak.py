#!/usr/bin/env python3
"""tmp_leak.py -- the check that a selftest leaves nothing in TMPDIR.

A gate selftest's git fixture once left thousands of folders in $TMPDIR (_tmp.py beside this file has the story and the fix).

    python3 -B scripts/fixtures/tmp_leak.py lint                  # every test module imports _tmp before it can make a temp file
    python3 -B scripts/fixtures/tmp_leak.py run -- CMD ARGS ...   # CMD with TMPDIR at a fresh empty folder; fails if anything is left
    python3 -B scripts/fixtures/tmp_leak.py suite [--jobs N]      # every test module and --selftest that way, one fresh folder each
    python3 -B scripts/fixtures/tmp_leak.py left DIR [KEEP ...]   # fails if DIR holds anything but the names in KEEP
    python3 -B scripts/fixtures/tmp_leak.py selftest              # breaks the helper and this check on purpose; each must be caught

`run` passes CMD's output through and prints its verdict as the last line. It exits with CMD's code when CMD failed, 1 when CMD
passed but left something, 0 otherwise. The fresh folder is removed either way, so the check leaves nothing of its own. It sees
TMPDIR only: a file written to a hard-coded /tmp is not seen (none of the scripts here does that).
harness-selftest.sh runs lint and selftest, runs every selftest of its own under one temp root, and ends with `left` on that root.
"""
import argparse, ast, collections, concurrent.futures, glob, os, shutil, signal, subprocess, sys, tempfile, time

FIXTURES = os.path.dirname(os.path.abspath(__file__)); SCRIPTS = os.path.dirname(FIXTURES); REPO = os.path.dirname(SCRIPTS)
# names a run may leave that are not a test's doing; each needs a dated reason. Empty: nothing has earned a place.
ALLOWED = {}
TEMP_CALLS = {'mkdtemp', 'mkstemp', 'TemporaryDirectory', 'NamedTemporaryFile', 'TemporaryFile', 'SpooledTemporaryFile', 'gettempdir'}
TESTLIKE = ('test_*.py', 'mutants.py', '*_mutants.py', 'selftest.py')
OURS = {'_tmp.py', 'tmp_leak.py'}


def modules(root=REPO):
    """Every .py under scripts/fixtures (lint decides which of them must import _tmp) and the eval tools' tests."""
    return sorted(p for p in glob.glob(os.path.join(root, 'scripts', 'fixtures', '**', '*.py'), recursive=True) +
                  glob.glob(os.path.join(root, 'scripts', 'skill-evals', 'tests', 'test_*.py')) if os.path.basename(p) not in OURS)


def testlike(path):
    return any(glob.fnmatch.fnmatch(os.path.basename(path), g) for g in TESTLIKE)


def lint_one(path):
    """None when the module imports _tmp at module level before any module-level statement that makes or names a temp path. A
    test module must import it; any other fixture script only when it makes a temp file."""
    tree = ast.parse(open(path, encoding='utf-8').read(), path)
    for node in tree.body:
        if isinstance(node, ast.Import) and any(a.name == '_tmp' for a in node.names): return None
        for n in ast.walk(node):
            name = n.id if isinstance(n, ast.Name) else n.attr if isinstance(n, ast.Attribute) else None
            if name in TEMP_CALLS: return f'uses tempfile.{name} at line {n.lineno}, before `import _tmp`'
    return 'never imports _tmp at module level' if testlike(path) else None


def lint(root=REPO):
    return [f'{os.path.relpath(p, root)}: {why}' for p in modules(root) for why in [lint_one(p)] if why]


def _unlock(func, path, exc):
    for p in (os.path.dirname(path), path):
        try: os.chmod(p, 0o700)
        except OSError: pass
    try:
        if os.path.isdir(path) and not os.path.islink(path): shutil.rmtree(path, ignore_errors=True)
        else: os.unlink(path)
    except OSError: pass


def _rmtree(p):
    try: shutil.rmtree(p, onexc=_unlock)
    except TypeError: shutil.rmtree(p, onerror=_unlock)   # Python before 3.12 has no onexc


def _describe(folder, left):
    """What was left, grouped by the names inside each leftover folder: the thousands read as `.git + LEDGER` on sight."""
    sig = collections.Counter()
    for n in left:
        p = os.path.join(folder, n)
        try: inner = sorted(os.listdir(p))[:3] if os.path.isdir(p) and not os.path.islink(p) else None
        except OSError: inner = ['(unreadable)']
        sig['file ' + n if inner is None else 'dir with ' + (' + '.join(inner) or '(empty)')] += 1
    return ', '.join(f'{k} x{v}' for k, v in sig.most_common(6))


def run(cmd, cwd=None, quiet=False, timeout=None):
    """(returncode or 'timeout', entries left in the fresh TMPDIR, description, captured output or None)."""
    fresh = tempfile.mkdtemp(prefix='evidence-desk-leakcheck-')
    try:
        p = subprocess.Popen(cmd, cwd=cwd, env={**os.environ, 'TMPDIR': fresh},
                             stdout=subprocess.PIPE if quiet else None, stderr=subprocess.STDOUT if quiet else None, text=True)
        try:
            out, _ = p.communicate(timeout=timeout); rc = p.returncode
        except subprocess.TimeoutExpired:
            p.terminate()   # SIGTERM first: _tmp removes its root before the run dies; SIGKILL would leave it
            try: out, _ = p.communicate(timeout=30)
            except subprocess.TimeoutExpired: p.kill(); out, _ = p.communicate()
            rc = 'timeout'
        left = sorted(n for n in os.listdir(fresh) if n not in ALLOWED)
        return rc, left, _describe(fresh, left), out
    finally:
        _rmtree(fresh)


def commands(root=REPO):
    """(label, argv) of every test module and every script's --selftest."""
    tests = [p for p in modules(root) if testlike(p)]
    own = [p for p in sorted(glob.glob(os.path.join(root, 'scripts', '*.py'))) if "'--selftest'" in open(p, encoding='utf-8').read()]
    return [(os.path.relpath(p, root), [sys.executable, '-B', p]) for p in tests] + \
        [(os.path.relpath(p, root) + ' --selftest', [sys.executable, '-B', p, '--selftest']) for p in own]


def suite(root=REPO, jobs=1, timeout=1800, only=None):
    cmds = [(n, c) for n, c in commands(root) if not only or any(o in n for o in only)]
    def one(item):
        name, cmd = item
        t = time.time(); rc, left, desc, out = run(cmd, cwd=root, quiet=True, timeout=timeout)
        return name, rc, time.time() - t, left, desc, out
    with concurrent.futures.ThreadPoolExecutor(max_workers=jobs) as ex:
        res = sorted(ex.map(one, cmds), key=lambda r: r[0])
    failed, leaked = [], []
    for name, rc, secs, left, desc, out in res:
        tail = (out or '').strip().splitlines()[-1:] or ['']
        print(f'{"ok  " if rc == 0 else "FAIL"} {"LEAK " + str(len(left)) if left else "clean"} {secs:7.1f}s  {name}   rc={rc}  | {tail[0][:110]}')
        if left: print(f'        left in TMPDIR: {desc}'); leaked.append(name)
        if rc != 0: failed.append(name)
    print(f'\n{len(res)} selftests: {len(res) - len(failed)} passed, {len(failed)} failed{": " + ", ".join(failed) if failed else ""}; '
          f'{len(leaked)} left temp files{": " + ", ".join(leaked) if leaked else ""}')
    return 1 if failed or leaked else 0


def extras(folder, keep=()):
    return sorted(n for n in os.listdir(folder) if n not in keep and n not in ALLOWED)


def left(folder, keep=()):
    names = extras(folder, keep)
    print(f'TMP LEAK: {len(names)} entries left in TMPDIR: {_describe(folder, names)}' if names else 'tmp leak check: TMPDIR clean')
    return 1 if names else 0


# --- selftest: every break of the helper or of this check must be caught ----------------------------------------------------------
HEADER = "import sys; sys.path.insert(0, %r); import _tmp; del sys.path[0]\n"
FIXTURE_SRC = {
    'leaky.py':    "import tempfile, os\nd = tempfile.mkdtemp(); open(os.path.join(d, 'x.md'), 'w').write('x')\n",
    'clean.py':    "import _tmp, tempfile, os\nd = tempfile.mkdtemp(); open(os.path.join(d, 'x.md'), 'w').write('x')\n",
    'child.py':    "import _tmp, subprocess, sys\nsubprocess.run([sys.executable, '-c', 'import tempfile; tempfile.mkdtemp()'], check=True)\n",
    'crash.py':    "import _tmp, tempfile\ntempfile.mkdtemp()\nraise SystemExit(7)\n",
    'readonly.py': "import _tmp, tempfile, os\nd = tempfile.mkdtemp(); os.makedirs(os.path.join(d, 'ro', 'x'))\n"
                   "os.chmod(os.path.join(d, 'ro', 'x'), 0o000); os.chmod(os.path.join(d, 'ro'), 0o555)\n",
    'forked.py':   "import _tmp, os, sys\npid = os.fork()\nif pid == 0: sys.exit(0)\nos.waitpid(pid, 0)\nsys.exit(0 if os.path.isdir(_tmp.ROOT) else 3)\n",
    'late.py':     "import tempfile\nX = tempfile.gettempdir()\nimport _tmp\n",
    'plain.py':    "print('no temp file here')\n",
    'killed.py':   "import _tmp, tempfile, time\ntempfile.mkdtemp()\nprint('ready', flush=True)\ntime.sleep(120)\n",   # terminated once ready
}
EXPECT_RC = {'killed.py': -signal.SIGTERM, 'crash.py': 7}   # killed.py must still die of the signal it was sent
# (what breaks in _tmp.py, the text replaced, its replacement, the fixture that must then fail)
HELPER_MUTANTS = [
    ('no atexit cleanup', 'atexit.register(cleanup)', 'pass', 'clean.py'),
    ('a failed run keeps its root', 'atexit.register(cleanup)', 'pass', 'crash.py'),
    ('children not pointed at the root', "os.environ['TMPDIR'] = ROOT", 'pass', 'child.py'),
    ('a forked child removes its parent root', 'if os.getpid() != _OWNER or not', 'if not', 'forked.py'),
    ('read-only folders not unlocked', 'shutil.rmtree(ROOT, onexc=_unlock)', 'shutil.rmtree(ROOT, ignore_errors=True)', 'readonly.py'),
    ('a terminated run keeps its root', 'if signal.getsignal(_s) == signal.SIG_DFL: signal.signal(_s, _on_signal)', 'pass', 'killed.py'),
]
# No "real module" break here: the private desk breaks one of its own test modules (one that makes a bare temp folder at module
# level) by removing its import. Every test module in this repo uses `with tempfile.TemporaryDirectory()`, so removing the import
# from one leaks nothing to see; lint above is what holds them to the rule.

def selftest():
    fails = []; n = 0; real = open(os.path.join(FIXTURES, '_tmp.py'), encoding='utf-8').read()
    def expect(ok, msg):
        nonlocal n
        n += 1
        if not ok: fails.append(msg)
    with tempfile.TemporaryDirectory(prefix='evidence-desk-leakself-') as td:
        os.environ['TMPDIR'] = tempfile.tempdir = os.path.join(td, 'T'); os.makedirs(tempfile.tempdir)   # even a broken run() leaks only in td
        fx = os.path.join(td, 'fx'); os.makedirs(fx)
        for name, src in FIXTURE_SRC.items(): open(os.path.join(fx, name), 'w').write(src)
        def go(name, helper=real):
            open(os.path.join(fx, '_tmp.py'), 'w').write(helper)
            if name != 'killed.py':
                rc, l, _, _ = run([sys.executable, '-B', os.path.join(fx, name)], cwd=fx, quiet=True, timeout=60)
                return rc, l
            fresh = tempfile.mkdtemp()   # a timeout's terminate(), sent once the fixture has made its folder
            p = subprocess.Popen([sys.executable, '-B', os.path.join(fx, name)], cwd=fx, env={**os.environ, 'TMPDIR': fresh}, stdout=subprocess.PIPE, text=True)
            p.stdout.readline(); p.terminate(); p.wait(timeout=30); p.stdout.close()
            return p.returncode, os.listdir(fresh)
        # the check must see a leak, and must pass the same work done through the helper
        rc, l = go('leaky.py')
        expect(l, 'a bare mkdtemp with no _tmp import was not reported as a leak')
        for name in ('clean.py', 'child.py', 'crash.py', 'readonly.py', 'forked.py', 'killed.py'):
            rc, l = go(name)
            expect(rc == EXPECT_RC.get(name, 0) and not l, f'{name} through the real helper: rc={rc}, left {l}')
        for why, old, new, fixture in HELPER_MUTANTS:
            if fixture == 'readonly.py' and os.geteuid() == 0:   # root deletes a mode-000 folder anyway: the mutant cannot show
                print(f'  - SKIP mutant "{why}": running as root, which ignores folder modes'); continue
            if old not in real: expect(False, f'mutant "{why}" is stale: {old!r} is no longer in _tmp.py'); continue
            rc, l = go(fixture, real.replace(old, new, 1))
            expect(rc != EXPECT_RC.get(fixture, 0) or l, f'mutant "{why}" was not caught by {fixture}')
        # lint: a test module without the import and one that names a temp path before it are flagged; so is a fixture script
        # that makes a temp file without it; a fixture script that makes none is left alone
        tl = os.path.join(fx, 'test_leaky.py'); shutil.copy(os.path.join(fx, 'leaky.py'), tl)
        pl = os.path.join(fx, 'test_plain.py'); shutil.copy(os.path.join(fx, 'plain.py'), pl)
        expect(lint_one(tl), 'lint passed a test module that never imports _tmp')
        expect(lint_one(pl), 'lint passed a test module with no temp call and no import of _tmp')
        expect(lint_one(os.path.join(fx, 'leaky.py')), 'lint passed a fixture script that makes a temp file without _tmp')
        expect(lint_one(os.path.join(fx, 'plain.py')) is None, 'lint flagged a fixture script that makes no temp file')
        expect(lint_one(os.path.join(fx, 'late.py')), 'lint passed a module that calls gettempdir before importing _tmp')
        expect(lint_one(os.path.join(fx, 'clean.py')) is None, 'lint flagged a module that imports _tmp first')
        # left: a planted file is seen and a kept name is not
        dd = os.path.join(td, 'dd'); os.makedirs(dd); open(os.path.join(dd, 'planted'), 'w').close()
        expect(extras(dd) == ['planted'] and extras(dd, ['planted']) == [], 'left did not tell a planted file from a kept name')
    print(f'tmp_leak selftest: {n - len(fails)} of {n} checks hold' + ''.join('\n  FAIL ' + f for f in fails))
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0]); sub = ap.add_subparsers(dest='mode', required=True)
    sub.add_parser('lint'); sub.add_parser('selftest')
    r = sub.add_parser('run'); r.add_argument('cmd', nargs=argparse.REMAINDER)
    s = sub.add_parser('suite'); s.add_argument('--jobs', type=int, default=1); s.add_argument('--timeout', type=int, default=1800)
    s.add_argument('--only', help='comma-separated substrings of a selftest\'s name'); s.add_argument('--root', default=REPO)
    d = sub.add_parser('left'); d.add_argument('dir'); d.add_argument('keep', nargs='*')
    o = ap.parse_args()
    if o.mode == 'lint':
        bad = lint(); print(f'tmp_leak lint: {len(modules())} modules, {len(bad)} without `import _tmp` first' + ''.join('\n  ' + b for b in bad))
        return 1 if bad else 0
    if o.mode == 'selftest': return selftest()
    if o.mode == 'suite': return suite(o.root, o.jobs, o.timeout, o.only.split(',') if o.only else None)
    if o.mode == 'left': return left(o.dir, o.keep)
    cmd = o.cmd[1:] if o.cmd[:1] == ['--'] else o.cmd
    if not cmd: ap.error('run needs a command after --')
    rc, names, desc, _ = run(cmd)
    print(f'TMP LEAK: {len(names)} entries left in TMPDIR by {" ".join(cmd)}: {desc}' if names else f'tmp leak check: TMPDIR clean after {" ".join(cmd)}')
    return rc if rc != 0 else (1 if names else 0)


if __name__ == '__main__':
    sys.exit(main())
