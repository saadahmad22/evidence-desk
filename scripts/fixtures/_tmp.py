"""_tmp.py -- one temp folder per test run, removed when the run ends.

    # in every test module and mutant runner, right after its first imports (the path differs by depth; tmp_leak.py lint checks it):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import _tmp; del sys.path[0]

Every tempfile call in the process then lands under one evidence-desk-tests-* folder, and so does every child the process starts,
because TMPDIR points there too: a mutant's selftest, git, mktemp in a hook. atexit removes the folder. A test that already runs
under a root (a child of a mutant runner) makes its own root inside its parent's, so the parent sweeps whatever a killed child
left. The path entry goes straight back out: this folder holds folders named like the scripts (sec_screen/).

Why: in the reference system a gate selftest built its git fixture with a bare tempfile.mkdtemp() and never removed it, and every
mutant of the gate ran that selftest again. The machine's $TMPDIR was found holding over nine thousand of those folders, each a
git repo and a LEDGER folder. tmp_leak.py beside this file is the check: it fails when a run leaves anything in a fresh TMPDIR,
or a test module does not import this first (LESSONS.md, "A selftest that cleans up after nobody").

A run ended by SIGTERM or SIGHUP (a tool's timeout, a closed terminal) removes its folder before it dies. What it cannot clean: a
run killed with SIGKILL or ended by os._exit leaves its one folder, and SIGTERM does not unwind `with` blocks, so a mutant mirror
that has to sit inside the repo stays after one. A forked child never removes its parent's folder (the owner pid is checked).
"""
import atexit, os, shutil, signal, tempfile

ROOT = tempfile.mkdtemp(prefix='evidence-desk-tests-')
tempfile.tempdir = ROOT; os.environ['TMPDIR'] = ROOT
_OWNER = os.getpid()


def _unlock(func, path, exc):
    """rmtree's onexc: a test that made a folder read-only and failed before undoing it."""
    for p in (os.path.dirname(path), path):
        try: os.chmod(p, 0o700)
        except OSError: pass
    try:
        if os.path.isdir(path) and not os.path.islink(path): shutil.rmtree(path, ignore_errors=True)
        else: os.unlink(path)
    except OSError: pass


def cleanup():
    if os.getpid() != _OWNER or not os.path.isdir(ROOT): return
    try: shutil.rmtree(ROOT, onexc=_unlock)
    except TypeError: shutil.rmtree(ROOT, onerror=_unlock)   # Python before 3.12 has no onexc


def _on_signal(signum, frame):
    """SIGTERM / SIGHUP (a runner's timeout, a closed terminal) skip atexit: remove the root, then die of the same signal."""
    cleanup(); signal.signal(signum, signal.SIG_DFL); os.kill(os.getpid(), signum)


atexit.register(cleanup)
for _s in (signal.SIGTERM, signal.SIGHUP):
    try:
        if signal.getsignal(_s) == signal.SIG_DFL: signal.signal(_s, _on_signal)   # a handler someone set, or nohup's SIG_IGN, stays
    except ValueError: pass   # imported off the main thread: atexit still covers a normal exit
