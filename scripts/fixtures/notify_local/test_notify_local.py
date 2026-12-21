#!/usr/bin/env python3
"""test_notify_local.py: the local mail channel's core (scripts/notify_local.py), on a throwaway repository with a fake adapter,
and the mutants it must catch. Standard library; no network, no mail: nothing here sends anything.

What it proves:
  recipient  the address comes from local configuration only, in its order (NOTIFY_EMAIL_TO, git config notify.emailTo, the
             Claude account's .claude.json under CLAUDE_CONFIG_DIR, then ~), never from a tracked file and never from git's
             user.email; none, or a list, plans nothing (exit 3).
  dedupe     a notice marked sent is never planned again, before or after `done`; a notice is marked once; a plan is a lease;
             `done` refuses while a notice is unmarked, and records the scan; a silent notice is settled by plan, once.
  privacy    neither the ledger nor the plan holds an address; status says nothing in a cloud session or with no recipient.
Mutants (each a copy of notify_local.py with one defect; the suite must fail on every one):
  dedupe-off, mark-noop, recipient-git-user-email, wrong-host (the recipient read from a tracked file), recipient-env-ignored,
  lease-off, status-in-cloud, address-in-ledger, done-without-marks, secret-echo (the address written into the plan).
Usage: python3 scripts/fixtures/notify_local/test_notify_local.py [--mutants]   (exit 0 all passed / every mutant caught; 1 a check failed; 2 a mutant
       survived)
The core and this test are the same files in every repository that uses the channel (the desk and its public tool).
"""
import contextlib, datetime, io, json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import _tmp; del sys.path[0]
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
CORE = SCRIPTS / 'notify_local.py'
STOP = os.environ.get('NOTIFY_TEST_STOP_FIRST') == '1'
OWNER, ENV_TO, GIT_TO, CFG_TO, WRONG = ('owner@example.org', 'env@example.org', 'git@example.org', 'cfg@example.org',
                                        'wrong@example.org')
EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')

FAKE = r'''
"""A fake adapter: one notice per file added under EVENTS/ on main. By name: quiet* is silent (quietlong*: a long,
multi-line reason); pad* has a padded subject and body; foot* a multi-line footer, nofoot* none; dup* comes twice; boom* makes it
raise; bad* gives a key with a space. PR_PATHS is EVENTS/x. It imports a sibling module, as a real adapter may."""
import subprocess
import fake_helper
PR_PATHS = ['EVENTS/x']
def one(p):
    name = p.split('/')[-1]
    n = {'kind': 'event', 'key': 'event:' + p, 'subject': 'Event ' + p, 'body': 'body of ' + p + '\n', 'footer': 'f:' + p,
         'silent': None}
    if name.startswith('quietlong'):
        n['silent'] = 'nothing\n   to   do ' + 'x' * 300
    elif name.startswith('quietpad'):
        n['silent'], n['footer'] = '  spaced  ', ' a\n  b '
    elif name.startswith('quietnofoot'):
        n['silent'], n['footer'] = 'q', None
    elif name.startswith('quiet'):
        n['silent'] = 'nothing to do'
    if name.startswith('emptysilent'):
        n['silent'] = ''
    if name.startswith('pad'):
        n['subject'], n['body'] = '  Event ' + p + '  ', 'b~\n\n\n'
    if name.startswith('footpad'):
        n['footer'] = '  f  '
    elif name.startswith('footnone'):
        n['footer'] = None
    elif name.startswith('foot'):
        n['footer'] = 'f:a\n   b'
    if name.startswith('nofoot'):
        n['footer'] = ''
    if name.startswith('boom'):
        raise RuntimeError('boom')
    if name.startswith('bad'):
        n['key'] = 'event: ' + p
    return [n, dict(n)] if name.startswith('dup') else [n]
def notices(base, head, ledger, prs, repo, root):
    out = subprocess.run(['git', 'diff', '--name-only', '--diff-filter=A', base, head, '--', 'EVENTS/'], cwd=root,
                         capture_output=True, text=True, check=True).stdout.split()
    ns = [x for p in sorted(out) for x in one(p)]
    for n, sha in prs:
        ns.append({'kind': 'event', 'key': 'pr:%d:%s' % (n, sha[:7]), 'subject': 'PR %d' % n, 'body': 'pr\n', 'footer': fake_helper.TAG})
    return ns
'''


class T:
    def __init__(self, core):
        self.core, self.bad, self.n = core, 0, 0
        self.t = Path(tempfile.mkdtemp(prefix='notify-local-test-'))
        self.home = self.t / 'home'; self.home.mkdir()
        (self.home / '.claude.json').write_text(json.dumps({'oauthAccount': {'emailAddress': OWNER}}))
        self.gitcfg = self.t / 'gitconfig'
        self.gitcfg.write_text('[user]\n\tname = t\n\temail = 1+t@users.noreply.github.com\n[init]\n\tdefaultBranch = main\n')
        self.ledger = self.t / 'ledger.md'
        self.gh = self.t / 'gh'
        self.prs = self.t / 'prs.json'; self.prs.write_text('[]')
        self.gh.write_text('#!/bin/sh\ncat "%s"\n' % self.prs); self.gh.chmod(0o755)
        self.env = {k: v for k, v in os.environ.items()
                    if not k.startswith(('NOTIFY_', 'CLAUDE_', 'GIT_', 'XDG_')) and k != 'CLAUDECODE'}
        self.env.update(HOME=str(self.home), GIT_CONFIG_GLOBAL=str(self.gitcfg), GIT_CONFIG_NOSYSTEM='1',
                        NOTIFY_LEDGER=str(self.ledger), NOTIFY_GH=str(self.gh), PYTHONDONTWRITEBYTECODE='1')
        o = self.t / 'o' / 'r.git'; o.parent.mkdir()
        self.sh('git', 'init', '-q', '--bare', str(o), cwd=self.t)
        self.c = self.t / 'c'
        self.sh('git', 'clone', '-q', str(o), str(self.c), cwd=self.t)
        (self.c / 'scripts').mkdir(); (self.c / 'EVENTS').mkdir(); (self.c / 'RUNNERS').mkdir()
        shutil.copy(core, self.c / 'scripts' / 'notify_local.py')
        (self.c / 'scripts' / 'notify_events.py').write_text(FAKE)
        (self.c / 'scripts' / 'fake_helper.py').write_text("TAG = ''\n")
        # a tracked file that holds an address: it must never be the recipient
        (self.c / 'RUNNERS' / 'routines.json').write_text(json.dumps({'account_email': WRONG}))
        (self.c / 'EVENTS' / '.keep').write_text('')
        self.commit('the repository')

    def sh(self, *a, cwd=None, env=None, check=True):
        r = subprocess.run(list(a), cwd=cwd or self.c, env=env or self.env, capture_output=True, text=True)
        if check and r.returncode != 0:
            raise RuntimeError(f'{a}: {r.stderr}')
        return r

    def commit(self, msg):
        self.sh('git', 'add', '-A'); self.sh('git', 'commit', '-qm', msg); self.sh('git', 'push', '-q', 'origin', 'HEAD:main')
        return self.sh('git', 'rev-parse', 'HEAD').stdout.strip()

    def event(self, name):
        (self.c / 'EVENTS' / name).write_text(name + '\n')
        return self.commit('add ' + name)

    def run(self, *a, **env):
        e = dict(self.env); e.update({k: v for k, v in env.items() if v is not None})
        for k, v in env.items():
            if v is None:
                e.pop(k, None)
        return self.sh(sys.executable, 'scripts/notify_local.py', *a, env=e, check=False)

    def plan(self, d, *extra, **env):
        out = self.t / d
        r = self.run('plan', '--out', str(out), '--no-fetch', *extra, **env)
        p = json.loads((out / 'plan.json').read_text()) if (out / 'plan.json').exists() else None
        return r, p, out

    def check(self, cond, label, why=''):
        self.n += 1
        if cond:
            print(f'  ✓ {label}')
        else:
            self.bad += 1
            print(f'  ✗ {label}' + (f' — {why}' if why else ''))
            if STOP:
                raise SystemExit(1)


def suite(core):
    t = T(core)
    try:
        # ---- recipient
        r = t.run('recipient', '--show')
        t.check(r.returncode == 0 and r.stdout.strip() == OWNER,
                "the recipient is the Claude account's own address (not the tracked file's, not git's user.email)", r.stdout + r.stderr)
        r = t.run('recipient')
        t.check(r.returncode == 0 and EMAIL_RE.search(r.stdout) is None and 'Claude account' in r.stdout,
                'without --show it names the source, never the address', r.stdout)
        cfgb = t.t / 'cfgb'; cfgb.mkdir(); (cfgb / '.claude.json').write_text(json.dumps({'oauthAccount': {'emailAddress': CFG_TO}}))
        r = t.run('recipient', '--show', CLAUDE_CONFIG_DIR=str(cfgb))
        t.check(r.stdout.strip() == CFG_TO, "CLAUDE_CONFIG_DIR's .claude.json is read before ~/.claude.json", r.stdout)
        t.sh('git', 'config', 'notify.emailTo', GIT_TO)
        r = t.run('recipient', '--show', CLAUDE_CONFIG_DIR=str(cfgb))
        t.check(r.stdout.strip() == GIT_TO, 'git config notify.emailTo is read before the account', r.stdout)
        r = t.run('recipient', '--show', NOTIFY_EMAIL_TO=ENV_TO)
        t.check(r.stdout.strip() == ENV_TO, 'NOTIFY_EMAIL_TO is read first', r.stdout)
        t.sh('git', 'config', '--unset', 'notify.emailTo')
        nohome = t.t / 'nohome'; nohome.mkdir()
        r = t.run('recipient', '--show', HOME=str(nohome))
        t.check(r.returncode == 3 and EMAIL_RE.search(r.stdout + r.stderr) is None,
                'no local source → exit 3; the tracked file is not a fallback', r.stdout + r.stderr)
        # ---- start
        r, p, _ = t.plan('p0')
        t.check(r.returncode == 2 and p is None and 'init' in r.stderr, 'a plan before init is refused (exit 2), nothing written', r.stderr)
        r = t.run('init')
        t.check(r.returncode == 0 and 'scanned' in t.ledger.read_text(), 'init records the head as scanned', r.stderr)
        r, p, _ = t.plan('p0b')
        t.check(r.returncode == 0 and p and p['notices'] == [], 'nothing before init is planned', r.stdout + r.stderr)
        t.run('done', '--plan', str(t.t / 'p0b'))
        r, p, _ = t.plan('p0c', HOME=str(nohome))
        t.check(r.returncode == 3 and p is None, 'no recipient → plan exits 3 and writes no plan', r.stderr)
        r, p, _ = t.plan('p0d', NOTIFY_EMAIL_TO=f'{ENV_TO}, {WRONG}')
        t.check(r.returncode == 3 and p is None, 'a recipient that is not one plain address → exit 3, no plan', r.stderr)
        # ---- one notice, marked once
        t.event('one')
        r, p, d1 = t.plan('p1')
        ok = r.returncode == 0 and p and [x['key'] for x in p['notices']] == ['event:EVENTS/one']
        t.check(ok and (d1 / '1.subject').read_text().strip() == 'Event EVENTS/one' and (d1 / '1.body').read_text() == 'body of EVENTS/one\n',
                'a new event → one notice, its subject and body written verbatim', r.stdout + r.stderr)
        t.check(p is not None and EMAIL_RE.search((d1 / 'plan.json').read_text()) is None
                and p.get('recipient_source') == "the signed-in Claude account's own address",
                'the plan names the recipient source and holds no address', (d1 / 'plan.json').read_text() if p else '')
        r2, p2, _ = t.plan('p1b')
        t.check(r2.returncode == 2 and p2 is None and 'another plan is open' in r2.stderr,
                'a second plan while the first is open is refused (the lease)', r2.stderr)
        r = t.run('done', '--plan', str(d1))
        t.check(r.returncode == 2 and last_scan(t) != head(t), 'done refuses while a notice is unmarked, and records no scan', r.stderr)
        r = t.run('mark', '--plan', str(d1), '--n', '1', '--id', 'msg_001')
        t.check(r.returncode == 0 and 'event:EVENTS/one · mailed msg_001' in t.ledger.read_text(), 'mark writes the mailed line', r.stderr)
        r = t.run('mark', '--plan', str(d1), '--n', '1', '--id', 'msg_002')
        t.check(r.returncode == 2 and t.ledger.read_text().count('event:EVENTS/one') == 1, 'a notice is marked once only', r.stderr)
        r = t.run('mark', '--plan', str(d1), '--n', '1', '--id', 'not an id')
        t.check(r.returncode == 2, 'an id that is not a message id is refused', r.stderr)
        r, p, _ = t.plan('p2', '--force')
        t.check(r.returncode == 0 and p and p['notices'] == [], 'marked, not yet done: the same notice is not planned again (dedupe)',
                r.stdout + r.stderr)
        r = t.run('done', '--plan', str(d1))
        t.check(r.returncode == 0 and last_scan(t) == head(t), 'done records the plan head as scanned', r.stderr + t.ledger.read_text())
        t.run('done', '--plan', str(t.t / 'p2'))
        r, p, _ = t.plan('p3')
        t.check(r.returncode == 0 and p and p['notices'] == [], 'after done: nothing planned again (the lease is ended too)', r.stdout + r.stderr)
        t.run('done', '--plan', str(t.t / 'p3'))
        # ---- a silent notice, settled by plan, once
        t.event('quiet-one')
        r, p, _ = t.plan('p4')
        lines = [l for l in t.ledger.read_text().split('\n') if 'event:EVENTS/quiet-one' in l]
        t.check(r.returncode == 0 and p and p['notices'] == [] and len(lines) == 1 and ' · silent nothing to do · ' in lines[0],
                'a silent notice is settled by plan with its reason, and not offered to mail', r.stdout + '\n'.join(lines))
        t.run('done', '--plan', str(t.t / 'p4'))
        r, p, _ = t.plan('p5')
        t.check(p is not None and p['notices'] == [] and t.ledger.read_text().count('event:EVENTS/quiet-one') == 1,
                'a settled silent notice is not settled again', t.ledger.read_text())
        t.run('done', '--plan', str(t.t / 'p5'))
        # ---- open PRs touching the adapter's paths; gh failing
        t.prs.write_text(json.dumps([{'number': 7, 'headRefOid': head(t), 'files': [{'path': 'EVENTS/x'}]},
                                     {'number': 8, 'headRefOid': head(t), 'files': [{'path': 'other'}]}]))
        r, p, _ = t.plan('p6')
        t.check(p is not None and [x['key'] for x in p['notices']] == [f'pr:7:{head(t)[:7]}'],
                "only open PRs touching the adapter's PR_PATHS are read", r.stdout + r.stderr)
        t.run('mark', '--plan', str(t.t / 'p6'), '--n', '1', '--id', 'msg_pr7'); t.run('done', '--plan', str(t.t / 'p6'))
        t.gh.write_text('#!/bin/sh\nexit 1\n')
        t.event('two')
        r, p, _ = t.plan('p7')
        t.check(p is not None and p['prs_read'] is False and [x['key'] for x in p['notices']] == ['event:EVENTS/two']
                and 'open PRs NOT read' in r.stdout, 'gh failing → main is still planned, and the plan says the PRs were not read',
                r.stdout + r.stderr)
        t.run('mark', '--plan', str(t.t / 'p7'), '--n', '1', '--id', 'msg_two'); t.run('done', '--plan', str(t.t / 'p7'))
        t.check('open PRs not read' in t.ledger.read_text().split('\n')[-2], "the scan line records that PRs were not read",
                t.ledger.read_text().split('\n')[-2])
        t.gh.write_text('#!/bin/sh\ncat "%s"\n' % t.prs)
        # ---- channel test
        r, p, d8 = t.plan('p8', '--test')
        t.check(r.returncode == 0 and p and len(p['notices']) == 1 and p['notices'][0]['kind'] == 'channel-test',
                'plan --test → one channel-test notice', r.stdout + r.stderr)
        s0 = last_scan(t)
        t.run('mark', '--plan', str(d8), '--n', '1', '--id', 'msg_test'); t.run('done', '--plan', str(d8))
        t.check(last_scan(t) == s0, 'a test plan records no scan of main', t.ledger.read_text())
        r, p, _ = t.plan('p9', '--test')
        t.check(p is not None and p['notices'][0]['key'].endswith('-2'), 'a second test the same day gets its own key', str(p))
        t.run('mark', '--plan', str(t.t / 'p9'), '--n', '1', '--id', 'msg_test2'); t.run('done', '--plan', str(t.t / 'p9'))
        # ---- privacy and status
        t.check(EMAIL_RE.search(t.ledger.read_text()) is None, 'the ledger holds no address', t.ledger.read_text())
        t.event('three')
        r = t.run('status', '--no-prs')
        t.check(r.returncode == 0 and r.stdout.startswith('email alerts → 1 to mail'), 'status counts what is pending', r.stdout + r.stderr)
        r = t.run('status', '--no-prs', CLAUDE_CODE_REMOTE='true')
        t.check(r.returncode == 0 and r.stdout == '', 'status says nothing in a cloud session (a routine never sees it)', r.stdout)
        r = t.run('status', '--no-prs', HOME=str(nohome))
        t.check(r.returncode == 0 and r.stdout == '', 'status says nothing where no recipient resolves', r.stdout)
        r = t.run('status', '--no-prs', NOTIFY_LEDGER=str(t.t / 'fresh.md'))
        t.check(r.returncode == 0 and 'not started' in r.stdout, 'status on a machine with no ledger says to run init (exit 0)', r.stdout)
        edges(t)
        edges2(t)
        units(core, t)
    finally:
        shutil.rmtree(t.t, ignore_errors=True)
    print(f'notify_local: {t.n - t.bad} passed, {t.bad} failed')
    return 0 if t.bad == 0 else 1


def cycle(t, d, *extra, **env):
    """plan, mark every notice, done: (plan, dir, plan's stdout)."""
    r, p, out = t.plan(d, *extra, **env)
    for x in (p or {}).get('notices', []):
        t.run('mark', '--plan', str(out), '--n', str(x['n']), '--id', f'id_{d}_{x["n"]}')
    t.run('done', '--plan', str(out))
    return p, out, r


def edges(t):
    """The paths an ordinary week does not reach: odd notices, odd ledgers, odd histories, the steps printed."""
    t.run('done', '--plan', str(t.t / 'p0b'))
    for x in ('pad-one', 'foot-one', 'nofoot-one', 'quietlong-one', 'dup-one'):
        (t.c / 'EVENTS' / x).write_text(x)
    t.commit('odd notices')
    r, p, d = t.plan('e1', '--force')
    keys = [x['key'] for x in (p or {}).get('notices', [])]
    t.check(keys == ['event:EVENTS/dup-one', 'event:EVENTS/foot-one', 'event:EVENTS/nofoot-one', 'event:EVENTS/pad-one', 'event:EVENTS/three'],
            'a notice the adapter gives twice is planned once', keys)
    i = keys.index('event:EVENTS/pad-one') + 1 if 'event:EVENTS/pad-one' in keys else 0
    t.check(i and (d / f'{i}.subject').read_text() == 'Event EVENTS/pad-one\n' and (d / f'{i}.body').read_text() == 'b~\n'
            and p['notices'][i - 1]['subject'] == 'Event EVENTS/pad-one',
            'a padded subject and body are written trimmed, one newline each', '')
    led = t.ledger.read_text()
    t.check(' · silent nothing to do ' + 'x' * 186 + ' · f:EVENTS/quietlong-one' in led and 'x' * 187 not in led,
            "a silent notice's reason is one line, at most 200 characters", led[-400:])
    t.check(all(w in r.stdout for w in ('recipient --show', f'mark --plan {d} --n <n> --id <the sent message id>', f'3. Then `python3 scripts/notify_local.py done --plan {d}`'))
            and 'settled, no mail (nothing' in r.stdout, 'plan prints every step: the address, each send, mark, done', r.stdout)
    t.check(p is not None and p['repo'] == 'o/r' and p['ledger'] == str(t.ledger) and p['test'] is False
            and p['base'] == last_scan(t) and p['head'] == head(t), "the plan records the repo, ledger, range and kind", str(p))
    r = t.run('mark', '--plan', str(d), '--n', '9', '--id', 'x1')
    t.check(r.returncode == 2 and 'has no notice 9' in r.stderr, 'mark of a notice the plan lacks → exit 2', r.stderr)
    before = t.ledger.read_text()
    r = t.run('mark', '--plan', str(d), '--n', '1', '--id', 'not an id')
    t.check(r.returncode == 2 and t.ledger.read_text() == before, 'a bad message id is refused before anything is written', r.stderr)
    out = []
    for x in p['notices'] if p else []:
        out.append(t.run('mark', '--plan', str(d), '--n', str(x['n']), '--id', f'm{x["n"]}').stdout)
    led = t.ledger.read_text()
    t.check('event:EVENTS/foot-one · mailed m2 · f:a b' in led and 'event:EVENTS/nofoot-one · mailed m3 · -' in led
            and out[:1] == ['marked 1: event:EVENTS/dup-one (mailed)\n'],
            "a footer is written on one line, an empty one as '-'; mark says what it marked", led[-500:] + str(out[:1]))
    r = t.run('done', '--plan', str(d))
    t.check(r.stdout.strip() == f'done: 5 notice(s) settled; main scanned to {head(t)[:12]}', 'done says what it settled', r.stdout)
    n0 = t.ledger.read_text().count(' · scanned · ')
    p2, _, r2 = cycle(t, 'e2')
    t.check(p2 is not None and p2['notices'] == [] and t.ledger.read_text().count(' · scanned · ') == n0
            and '1. Then `python3 scripts/notify_local.py done' in r2.stdout
            and 'recipient --show' not in r2.stdout, 'a plan with nothing new records no second scan of the same head, and prints only the done step', r2.stdout)
    # a stale lease (older than LEASE_MIN) does not block; a fresh one does, and names its plan
    t.plan('e3')
    lease = Path(str(t.ledger) + '.lease')
    r = t.run('plan', '--out', str(t.t / 'e3b'), '--no-fetch')
    t.check(r.returncode == 2 and str(t.t / 'e3') in r.stderr, 'the open lease names its plan', r.stderr)
    old = lease.stat().st_mtime - 21 * 60
    os.utime(lease, (old, old))
    r, p, _ = t.plan('e3c')
    t.check(r.returncode == 0 and p is not None, 'a lease older than 20 minutes no longer blocks', r.stderr)
    t.run('done', '--plan', str(t.t / 'e3c'))
    old = lease.stat().st_mtime if lease.exists() else 0
    t.plan('e3d'); os.utime(lease, (lease.stat().st_mtime - 19 * 60,) * 2)
    r = t.run('plan', '--out', str(t.t / 'e3e'), '--no-fetch')
    t.check(r.returncode == 2, 'a lease 19 minutes old still blocks', r.stderr)
    t.run('done', '--plan', str(t.t / 'e3d'))
    # the adapter: a bad notice, a raise, a missing file, a sibling import
    (t.c / 'EVENTS' / 'bad-one').write_text('x'); t.commit('bad')
    r, p, _ = t.plan('e4')
    t.check(r.returncode == 2 and 'with a space' in r.stderr and p is None, 'a notice whose key has a space → exit 2, nothing planned', r.stderr)
    t.sh('git', 'rm', '-q', 'EVENTS/bad-one'); t.commit('unbad')
    t.sh('git', 'commit', '-q', '--allow-empty', '-m', 'x')
    (t.c / 'EVENTS' / 'boom-one').write_text('x'); t.commit('boom')
    r, p, _ = t.plan('e5')
    t.check(r.returncode == 2 and 'the adapter failed: RuntimeError: boom' in r.stderr, 'an adapter that raises → exit 2, said so', r.stderr)
    t.sh('git', 'rm', '-q', 'EVENTS/boom-one'); t.commit('unboom')
    # a plan with nothing failing again, to reset the cursor past the bad commits
    led = t.ledger.read_text(); t.ledger.write_text(led + f'- 2099-01-01T00:00:00Z · scanned · {head(t)} · test\n')
    (t.c / 'scripts' / 'notify_events.py').rename(t.c / 'scripts' / 'gone.py')
    r, p, _ = t.plan('e6')
    t.check(r.returncode == 2 and 'adapter) is missing' in r.stderr, 'no scripts/notify_events.py → exit 2, said so', r.stderr)
    (t.c / 'scripts' / 'gone.py').rename(t.c / 'scripts' / 'notify_events.py')
    # the history: fetch or not, an unknown origin/main, a rewritten main, an unrelated main, a missing cursor
    c2 = t.t / 'c2'; t.sh('git', 'clone', '-q', str(t.t / 'o' / 'r.git'), str(c2), cwd=t.t)
    (c2 / 'EVENTS' / 'from-c2').write_text('x'); t.sh('git', 'add', '-A', cwd=c2); t.sh('git', 'commit', '-qm', 'c2', cwd=c2)
    t.sh('git', 'push', '-q', 'origin', 'HEAD:main', cwd=c2)
    r, p, _ = t.plan('e7')
    t.check(p is not None and p['notices'] == [], 'with --no-fetch, a commit pushed elsewhere is not seen yet', str(p))
    t.run('done', '--plan', str(t.t / 'e7'))
    r = t.run('plan', '--out', str(t.t / 'e8'))
    p = json.loads((t.t / 'e8' / 'plan.json').read_text()) if (t.t / 'e8' / 'plan.json').exists() else None
    t.check(p is not None and [x['key'] for x in p['notices']] == ['event:EVENTS/from-c2'], 'plan fetches origin/main first', r.stdout + r.stderr)
    t.run('mark', '--plan', str(t.t / 'e8'), '--n', '1', '--id', 'mc2'); t.run('done', '--plan', str(t.t / 'e8'))
    t.sh('git', 'pull', '-q', '--ff-only', 'origin', 'main')
    keep = head(t)
    t.sh('git', 'reset', '-q', '--hard', 'HEAD~1')
    (t.c / 'EVENTS' / 'rewritten').write_text('x'); t.sh('git', 'add', '-A'); t.sh('git', 'commit', '-qm', 'rewritten')
    t.sh('git', 'push', '-q', '-f', 'origin', 'HEAD:main'); t.sh('git', 'fetch', '-q', 'origin')
    p, _, r = cycle(t, 'e9')
    t.check(p is not None and [x['key'] for x in p['notices']] == ['event:EVENTS/rewritten'],
            "a main rewritten past the cursor is read from the merge base", r.stdout + r.stderr)
    t.sh('git', 'checkout', '-q', '--orphan', 'alien'); (t.c / 'EVENTS' / 'alien').write_text('x'); t.sh('git', 'add', '-A')
    t.sh('git', 'commit', '-qm', 'alien'); t.sh('git', 'push', '-q', '-f', 'origin', 'HEAD:main'); t.sh('git', 'fetch', '-q', 'origin')
    r, p, _ = t.plan('e10')
    t.check(r.returncode == 2 and 'shares no history' in r.stderr, 'a main with no common history → exit 2, said so', r.stderr)
    t.ledger.write_text(t.ledger.read_text() + '- 2099-01-01T00:00:00Z · scanned · ' + 'ab' * 20 + ' · gone\n')
    r, p, _ = t.plan('e11')
    t.check(r.returncode == 2 and 'is not in this clone' in r.stderr, 'a cursor commit this clone lacks → exit 2, said so', r.stderr)
    r = t.run('status', '--no-prs')
    t.check(r.returncode == 0 and r.stdout.startswith('email alerts → could not be computed'), 'status says when it cannot compute (exit 0)', r.stdout)
    t.sh('git', 'update-ref', '-d', 'refs/remotes/origin/main')
    r, p, _ = t.plan('e12')
    t.check(r.returncode == 2 and 'origin/main is not known' in r.stderr, 'no origin/main here → exit 2, said so', r.stderr)
    r = t.run('init', '--at', 'no-such-ref')
    t.check(r.returncode == 2 and 'names no commit' in r.stderr, 'init at a ref that is no commit → exit 2', r.stderr)
    r = t.run('init', '--at', keep)
    t.check(r.returncode == 0 and r.stdout.startswith(f'started: the next plan reads main from {keep[:12]}.'), 'init says where it starts', r.stdout)
    # plans and ledgers that cannot be read; a run outside any repository
    r = t.run('mark', '--plan', str(t.t / 'nowhere'), '--n', '1', '--id', 'x')
    (t.t / 'junkplan').mkdir(); (t.t / 'junkplan' / 'plan.json').write_text('{')
    r2 = t.run('done', '--plan', str(t.t / 'junkplan'))
    t.check(r.returncode == 2 and 'no readable plan' in r.stderr and r2.returncode == 2 and 'no readable plan' in r2.stderr,
            'a missing or broken plan → exit 2', r.stderr + r2.stderr)
    r = t.run('plan', '--out', str(t.t / 'e13'), '--no-fetch', '--force', NOTIFY_LEDGER=str(t.t))
    t.check(r.returncode == 2 and 'cannot read the ledger' in r.stderr, 'a ledger that cannot be read → exit 2', r.stderr)
    r = t.sh(sys.executable, str(t.c / 'scripts' / 'notify_local.py'), 'init', cwd=t.t / 'home', check=False)
    t.check(r.returncode == 2 and 'not inside a git repository' in r.stderr, 'run outside a repository → exit 2', r.stderr)


def edges2(t):
    """The third sweep's survivors: settled-notice footers, the lease's minute edge, --no-prs, the test notice, what plan, done,
    status and recipient print, a ledger folder that does not exist yet."""
    t.sh('git', 'fetch', '-q', 'origin'); t.sh('git', 'checkout', '-q', '-B', 'main', 'origin/main')  # origin/main was deleted above
    t.ledger.write_text(t.ledger.read_text() + f'- 2099-01-02T00:00:00Z · scanned · {head(t)} · reset\n')
    for x in ('quietpad-one', 'quietnofoot-one', 'emptysilent-one', 'footpad-one', 'footnone-one'):
        (t.c / 'EVENTS' / x).write_text(x)
    t.commit('more odd notices')
    t.prs.write_text(json.dumps([{'number': 99, 'headRefOid': head(t), 'files': [{'path': 'EVENTS/x'}]}]))
    r = t.run('status', '--no-prs')
    r2 = t.run('status')
    t.check(r.returncode == 0 and r.stdout.startswith('email alerts → 3 to mail') and r2.stdout.startswith('email alerts → 4 to mail'),
            'status counts mail only (not the silent ones), and reads the PRs unless --no-prs', r.stdout + r2.stdout)
    r, p, d = t.plan('f1', '--no-prs')
    keys = [x['key'] for x in (p or {}).get('notices', [])]
    t.check(keys == ['event:EVENTS/emptysilent-one', 'event:EVENTS/footnone-one', 'event:EVENTS/footpad-one'],
            "--no-prs reads no PR; an empty 'silent' is a notice to mail", keys)
    led = t.ledger.read_text()
    t.check('event:EVENTS/quietpad-one · silent spaced · a b' in led and 'event:EVENTS/quietnofoot-one · silent q · -' in led,
            "a silent notice's reason and footer are trimmed to one line; no footer is '-'", led[-400:])
    t.check(r.stdout.startswith('3 to mail; 2 settled with no mail; recipient: the signed-in Claude account') and 'NOT read' not in r.stdout
            and '  1. Event EVENTS/emptysilent-one' in r.stdout and 'Steps, in order:' in r.stdout and 'to that address only' in r.stdout,
            'plan prints its count, each subject and the steps', r.stdout)
    for x in p['notices']:
        t.run('mark', '--plan', str(d), '--n', str(x['n']), '--id', f'Ab-9_{x["n"]}')
    led = t.ledger.read_text()
    t.check('event:EVENTS/footpad-one · mailed Ab-9_3 · f' in led and 'event:EVENTS/footnone-one · mailed Ab-9_2 · -' in led,
            "a message id may hold capitals, digits, '-' and '_'; a mailed notice's footer is trimmed, none is '-'", led[-300:])
    r = t.run('done', '--plan', str(d))
    last = [l for l in t.ledger.read_text().split('\n') if ' · scanned · ' in l][-1]
    t.check(last.endswith(' · plan of 3'), 'a scan whose PRs were read says nothing about PRs', last)
    r = t.run('status', '--no-prs')
    t.check(r.returncode == 0 and r.stdout.strip() == 'email alerts → none pending', 'status with nothing left: none pending', r.stdout)
    t.gh.write_text('#!/bin/sh\nexit 1\n')
    r = t.run('status')
    t.check(r.stdout.strip() == 'email alerts → none pending on main (open PRs not read)', 'status says when it could not read the PRs', r.stdout)
    t.gh.write_text('#!/bin/sh\ncat "%s"\n' % t.prs)
    p, _, r = cycle(t, 'f2')
    t.check(p is not None and [x['key'] for x in p['notices']] == [f'pr:99:{head(t)[:7]}'], 'a plan without --no-prs reads the open PR', str(p))
    t.prs.write_text('[]')
    r = t.run('status', '--no-prs', CLAUDE_CODE_REMOTE='')
    t.check(r.returncode == 0 and r.stdout.startswith('email alerts →'), 'an empty CLAUDE_CODE_REMOTE is no cloud session', r.stdout)
    # the lease, on its minute edge (20 minutes)
    for mins, blocks in ((19.8, True), (20.2, False)):
        t.plan(f'f3-{mins}', '--force')
        lease = Path(str(t.ledger) + '.lease'); st = lease.stat().st_mtime - mins * 60
        os.utime(lease, (st, st))
        r = t.run('plan', '--out', str(t.t / f'f4-{mins}'), '--no-fetch')
        t.check((r.returncode == 2) == blocks, f'a lease {mins} minutes old {"blocks" if blocks else "does not block"}', r.stderr)
        t.run('done', '--plan', str(t.t / f'f4-{mins}')); t.run('done', '--plan', str(t.t / f'f3-{mins}'))
    # the test notice (this fake has no test_notice: the core's own), and done's words for it
    r, p, d = t.plan('f5', '--test')
    day = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
    n = (p or {}).get('notices', [{}])[0]
    t.check(n.get('key', '').startswith(f'channel-test:{day}') and re.fullmatch(r'channel-test:\d{4}-\d{2}-\d{2}(-\d+)?', n.get('key', ''))
            and (d / '1.subject').read_text() == f"Test message from your desk's notifier ({day})\n", "the core's test notice: today's key and line", n)
    t.run('mark', '--plan', str(d), '--n', '1', '--id', 'tt')
    r = t.run('done', '--plan', str(d))
    t.check(r.stdout.strip() == 'done: 1 notice(s) settled', 'done after a test plan says no scan', r.stdout)
    fresh = t.t / 'new' / 'folder' / 'l.md'
    r, p, _ = t.plan('f6', '--test', NOTIFY_LEDGER=str(fresh))
    t.check(r.returncode == 0 and p is not None and Path(str(fresh) + '.lease').exists(), 'a test plan before any ledger makes its folder', r.stderr)
    r = t.run('recipient', HOME=str(t.t / 'nohome'))
    t.check(r.returncode == 3 and r.stderr.strip() == 'no recipient on this machine', 'recipient with none says so on stderr', r.stderr)


def load(path, name):
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def exits(f, *a):
    import contextlib, io
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            f(*a)
    except SystemExit as e:
        return e.code
    return None


def units(core, t):
    """The helpers, called in this process: recipient, slug, ledger path, ledger lines, notice checks, PRs, git."""
    m = load(core, 'notify_local_under_test')
    u = t.t / 'units'; u.mkdir(); home = u / 'home'; home.mkdir()
    saved, cwd = dict(os.environ), os.getcwd()
    def env(**kw):
        for k in [k for k in os.environ if k.startswith(('NOTIFY_', 'CLAUDE_', 'XDG_', 'GIT_'))]:
            del os.environ[k]
        os.environ.update(HOME=str(home), GIT_CONFIG_GLOBAL=str(u / 'gitconfig'), GIT_CONFIG_NOSYSTEM='1', **kw)
    def acct(d, v):
        d.mkdir(parents=True, exist_ok=True); (d / '.claude.json').write_text(v if isinstance(v, str) else json.dumps(v))
    try:
        (u / 'gitconfig').write_text('')
        os.chdir(u)
        acct(home, {'oauthAccount': {'emailAddress': f'  {OWNER}  '}})
        env(); t.check(m.recipient()[0] == OWNER, "the account's address is trimmed", m.recipient())
        env(NOTIFY_EMAIL_TO=f'  {ENV_TO} '); t.check(m.recipient() == (ENV_TO, 'the environment (NOTIFY_EMAIL_TO)'), 'NOTIFY_EMAIL_TO is trimmed', m.recipient())
        env(NOTIFY_EMAIL_TO='   '); t.check(m.recipient()[0] == OWNER, 'a blank NOTIFY_EMAIL_TO is no recipient', m.recipient())
        (u / 'gitconfig').write_text(f'[notify]\n\temailTo = "  {GIT_TO}  "\n')
        env(); t.check(m.recipient() == (GIT_TO, 'git config notify.emailTo'), 'git config notify.emailTo is trimmed', m.recipient())
        (u / 'gitconfig').write_text('[notify]\n\temailTo = "   "\n')
        env(); t.check(m.recipient()[0] == OWNER, 'a blank notify.emailTo is no recipient', m.recipient())
        (u / 'gitconfig').write_text('')
        acct(u, {'oauthAccount': {'emailAddress': WRONG}})   # a .claude.json in the working folder is never read
        env(); t.check(m.recipient()[0] == OWNER, 'with no CLAUDE_CONFIG_DIR, only ~/.claude.json is read', m.recipient())
        acct(u / '  ', {'oauthAccount': {'emailAddress': WRONG}})
        env(CLAUDE_CONFIG_DIR='  '); t.check(m.recipient()[0] == OWNER, 'a blank CLAUDE_CONFIG_DIR is none', m.recipient())
        for label, v in (('a missing file', None), ('broken JSON', '{'), ('a JSON list', [1]), ('oauthAccount not an object', {'oauthAccount': 'x'}),
                         ('an address that is not text', {'oauthAccount': {'emailAddress': 5}}), ('a blank address', {'oauthAccount': {'emailAddress': '  '}})):
            d = u / ('cfg-' + str(abs(hash(label))))
            if v is not None:
                acct(d, v)
            env(CLAUDE_CONFIG_DIR=str(d)); t.check(m.recipient()[0] == OWNER, f'CLAUDE_CONFIG_DIR with {label} → ~/.claude.json', m.recipient())
        acct(u / 'cfgok', {'oauthAccount': {'emailAddress': f' {CFG_TO} '}})
        env(CLAUDE_CONFIG_DIR=str(u / 'cfgok')); t.check(m.recipient()[0] == CFG_TO, "CLAUDE_CONFIG_DIR's address, trimmed", m.recipient())
        (home / '.claude.json').unlink()
        env(); t.check(m.recipient() == (None, None), 'no source at all → (None, None)', m.recipient())
        env()
        # slug: owner/repo from origin's URL in its common forms; anything else exits 2
        real = m.git
        for url, want in (('git@github.com:Ab9_x-y.z/Rp9_x-y.z.git', 'Ab9_x-y.z/Rp9_x-y.z'), ('https://github.com/OWNER/repo', 'OWNER/repo'),
                          ('https://github.com/o/r.git/', 'o/r'), ('ssh://git@host:22/a1/b2', 'a1/b2'), ('https://github.com/own/rep.o.git', 'own/rep.o'),
                          ('https://github.com/o/rXgit', 'o/rXgit'), ('https://github.com/o/.git', 'o/.git')):
            m.git = lambda *a, url=url, **k: url
            t.check(m.slug(u) == want, f'slug of {url}', m.slug(u))
        for url in (None, '', 'file:///r.git', 'nourl'):
            m.git = lambda *a, url=url, **k: url
            t.check(exits(m.slug, u) == 2, f'slug of {url!r} → exit 2', '')
        m.git = real
        # the ledger's path
        env(NOTIFY_LEDGER='  /x/y.md  '); t.check(m.ledger_path('o/r') == Path('/x/y.md'), 'NOTIFY_LEDGER, trimmed', m.ledger_path('o/r'))
        env(NOTIFY_LEDGER='  ', XDG_STATE_HOME='  /s  ')
        t.check(m.ledger_path('Ab/Cd') == Path('/s/notify-local/Ab-Cd.md'), 'a blank NOTIFY_LEDGER; XDG_STATE_HOME, trimmed', m.ledger_path('Ab/Cd'))
        env(); t.check(m.ledger_path('Ab/Cd') == home / '.local' / 'state' / 'notify-local' / 'Ab-Cd.md', 'the default ledger path', m.ledger_path('Ab/Cd'))
        # ledger lines
        sha1, sha2 = 'a' * 40, 'b' * 40
        text = ('# header\n- t1 · scanned · ' + sha1 + ' · init\n- t2 · event · k1 · mailed m1 · -\njunk\n- bad line\n'
                '- t3 · brief · k2 · silent why · f\n- t4 · scanned · ' + sha2 + ' · plan of 2\n')
        t.check(len(m.entries(text)) == 4 and m.settled(text) == {'k1', 'k2'} and m.last_scanned(text) == sha2 and m.last_scanned('') is None,
                'the ledger reader: its lines, the settled keys (never a scanned commit), the last scan', (m.entries(text), m.settled(text)))
        lp = u / 'deep' / 'er' / 'l.md'
        m.append(lp, ['t', 'k', 'v', 'w']); m.append(lp, ['t2', 'k2', 'v', 'w'])
        lines = lp.read_text().split('\n')
        t.check(lines[0].startswith('# notify_local.py ledger') and lines[1:] == ['- t · k · v · w', '- t2 · k2 · v · w', ''],
                'append makes the folder, writes the header once, then one line each', lines)
        before = lp.read_text()
        codes = [exits(m.append, lp, f) for f in (['t', f'to {OWNER}'], ['t', 'a\nb'], ['t', 'a\rb'])]
        t.check(codes == [2, 2, 2] and lp.read_text() == before, 'append refuses an address, a newline and a carriage return', codes)
        t.check(m.lease_path(lp) == u / 'deep' / 'er' / 'l.md.lease', 'the lease sits beside the ledger', m.lease_path(lp))
        # notices the adapter may not give
        good = {'kind': 'event', 'key': 'event:x', 'subject': 'S', 'body': 'line 1\nline 2\n'}
        t.check(exits(m.check_notice, good) is None, 'a good notice passes (a body may hold lines)', '')
        bad = [dict(good, **{k: v}) for k in ('kind', 'key', 'subject', 'body') for v in ('', 5)]
        bad += [{k: v for k, v in good.items() if k != f} for f in ('kind', 'key', 'subject', 'body')]
        bad += [dict(good, key='a b'), dict(good, key='a\tb'), dict(good, kind='a·b'), dict(good, kind='a b'),
                dict(good, subject='a\nb'), dict(good, subject='a\rb')]
        codes = [exits(m.check_notice, b) for b in bad]
        t.check(codes == [2] * len(bad), 'every malformed notice exits 2', codes)
        # open PRs: what gh says, and which heads are read
        r0 = u / 'r'; r0.mkdir()
        g = lambda *a, cwd=r0: subprocess.run(['git', *a], cwd=cwd, capture_output=True, text=True, check=True).stdout.strip()
        g('init', '-q', '--bare', str(u / 'o.git'), cwd=u); g('clone', '-q', str(u / 'o.git'), str(r0), cwd=u)
        (r0 / 'f').write_text('x'); g('add', '-A'); g('-c', 'user.name=t', '-c', 'user.email=t@t.invalid', 'commit', '-qm', 'x'); g('push', '-q', 'origin', 'HEAD:main')
        sha = g('rev-parse', 'HEAD')
        r1 = u / 'r1'; g('clone', '-q', str(u / 'o.git'), str(r1), cwd=u)
        (r1 / 'g').write_text('y'); g('add', '-A', cwd=r1); g('-c', 'user.name=t', '-c', 'user.email=t@t.invalid', 'commit', '-qm', 'y', cwd=r1)
        g('push', '-q', 'origin', 'HEAD:refs/pull/11/head', cwd=r1); far = g('rev-parse', 'HEAD', cwd=r1)
        def gh(body, code=0, sleep=0):
            f = u / f'gh{abs(hash(body))}{code}{sleep}'
            f.write_text('#!/bin/sh\n' + (f'sleep {sleep}\n' if sleep else '') + f'touch "{u}/gh.called"\ncat <<"EOF"\n{body}\nEOF\nexit {code}\n')
            f.chmod(0o755); os.environ['NOTIFY_GH'] = str(f)
        rows = [{'number': 3, 'headRefOid': sha, 'files': [{'path': 'X'}]}, {'number': '4', 'headRefOid': sha, 'files': [{'path': 'X'}]},
                {'number': 5, 'headRefOid': 'zz', 'files': [{'path': 'X'}]}, {'number': 6, 'headRefOid': sha, 'files': [{'path': 'Y'}]},
                {'number': 7, 'headRefOid': sha}, {'number': 8, 'headRefOid': sha, 'files': ['X']}, {'number': 9, 'headRefOid': 'g' + sha[:39], 'files': [{'path': 'X'}]},
                {'number': 10, 'headRefOid': 'c' * 40, 'files': [{'path': 'X'}]}, {'number': 11, 'headRefOid': far, 'files': [{'path': 'X'}]},
                {'number': 12, 'headRefOid': None, 'files': [{'path': 'X'}]}, {'number': 2, 'headRefOid': sha, 'files': None}]
        env(); gh(json.dumps(rows))
        with contextlib.redirect_stderr(io.StringIO()):
            got = m.open_prs(r0, ['X'])
        t.check(got == [(3, sha), (11, far)], "open PRs: a whole number, a full sha, a watched path; a head not here is fetched, one that cannot be is skipped",
                got)
        for label, args in (('not JSON', ('nope',)), ('not a list', ('{"a": 1}',)), ('gh failing', ('[]', 1))):
            gh(*args); t.check(m.open_prs(r0, ['X']) is None, f'gh {label} → None (PRs not read)', '')
        gh('[]', 0, 3); t.check(m.open_prs(r0, ['X'], wait=1) is None, 'gh slower than its wait → None', '')
        os.environ['NOTIFY_GH'] = str(u / 'no-such-gh'); t.check(m.open_prs(r0, ['X']) is None, 'no gh at all → None', '')
        gh('[]'); (u / 'gh.called').unlink(missing_ok=True)
        t.check(m.open_prs(r0, []) == [] and not (u / 'gh.called').exists(), 'an adapter with no PR paths never calls gh', '')
        # the address pattern: what is one plain address, and what the ledger refuses
        ok = ['Ab.c_d%e+f-g9@Sub-1.Example9.ORG', 'a@x.info', 'a@my-host.co', 'a@x.mid-9.org']
        no = ['@x.org', 'a@x', 'a@x.c', 'a b@x.org', 'a@.x.org', 'a@x..org', 'a@xyorg', 'a@x+y.org']
        t.check(all(m.EMAIL_RE.fullmatch(x) for x in ok) and not any(m.EMAIL_RE.fullmatch(x) for x in no),
                'EMAIL_RE: plain addresses with . _ % + - digits and capitals, and not the near misses', [x for x in ok if not m.EMAIL_RE.fullmatch(x)])
        lp2 = u / 'l2.md'
        t.check([exits(m.append, lp2, ['t', x]) for x in ok] == [2, 2, 2, 2] and exits(m.append, lp2, ['t', '@x.org']) is None,
                'append refuses each of those addresses (and a bare @domain is no address)', '')
        t.check(len(m.entries('- t · k · v · \n- · k · v · w\n- t ·  · v · w\n- t · k ·  · w\n')) == 1,
                'a ledger line needs its time, kind and key; its last field may be empty', m.entries('- t · k · v · '))
        # the default gh is the one on PATH; a head that cannot be fetched is said on stderr
        b = u / 'bin'; b.mkdir(); (b / 'gh').write_text('#!/bin/sh\necho "[]"\n'); (b / 'gh').chmod(0o755)
        env(); os.environ['PATH'] = f'{b}:' + saved.get('PATH', '')
        t.check(m.open_prs(r0, ['X']) == [], 'with no NOTIFY_GH, gh is found on PATH', '')
        os.environ['PATH'] = saved.get('PATH', '')
        gh(json.dumps([{'number': 10, 'headRefOid': 'c' * 40, 'files': [{'path': 'X'}]}]))
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            m.open_prs(r0, ['X'])
        t.check("could not fetch PR 10's head; skipped" in err.getvalue(), 'a PR head that cannot be fetched is said on stderr', err.getvalue())
        # git itself
        t.check(m.git('version') and m.git('no-such-command') is None and m.git('version', timeout=0.000001) is None,
                'git: its output, None on a failure, None on a timeout', '')
        os.environ['PATH'] = ''
        t.check(m.git('version') is None, 'git not found → None', ''); os.environ['PATH'] = saved.get('PATH', '')
    finally:
        os.chdir(cwd); os.environ.clear(); os.environ.update(saved)


def head(t):
    return t.sh('git', 'rev-parse', 'HEAD').stdout.strip()


def last_scan(t):
    s = [l.split(' · ')[2] for l in t.ledger.read_text().split('\n') if ' · scanned · ' in l]
    return s[-1] if s else None


MUTANTS = [
    ('dedupe-off', "        if n['key'] in already or n['key'] in picked:", "        if n['key'] in picked:"),
    ('mark-noop', "    append(p, [now(), n['kind'], n['key'], how,", "    (lambda *x: None)(p, [now(), n['kind'], n['key'], how,"),
    ('recipient-git-user-email', "    v = (git('config', '--get', 'notify.emailTo') or '').strip()",
     "    v = (git('config', '--get', 'user.email') or '').strip()"),
    ('wrong-host', "    v = os.environ.get('NOTIFY_EMAIL_TO', '').strip()\n",
     "    v = os.environ.get('NOTIFY_EMAIL_TO', '').strip()\n    if not v and Path('RUNNERS/routines.json').is_file():\n"
     "        v = json.loads(Path('RUNNERS/routines.json').read_text()).get('account_email', '')\n"),
    ('recipient-env-ignored', "    v = os.environ.get('NOTIFY_EMAIL_TO', '').strip()\n", "    v = ''\n"),
    ('lease-off', "    if lp.exists() and not a.force:", "    if False:"),
    ('status-in-cloud', "    if os.environ.get('CLAUDE_CODE_REMOTE'):\n        return 0\n", ""),
    ('address-in-ledger', "    how = f'mailed {a.id}'", "    how = f'mailed {a.id} to {recipient()[0]}'"),
    ('done-without-marks', "    if left:\n        fail(", "    if False:\n        fail("),
    ('secret-echo', "'recipient_source': src,", "'recipient_source': src, 'to': to,"),
]


def mutants():
    src = CORE.read_text()
    left = []
    for name, old, new in MUTANTS:
        if src.count(old) != 1:
            print(f'  ✗ mutant {name}: its patch text is not found exactly once'); left.append(name); continue
        d = Path(tempfile.mkdtemp(prefix='notify-local-mutant-'))
        try:
            m = d / 'notify_local.py'; m.write_text(src.replace(old, new, 1))
            p = subprocess.run([sys.executable, '-B', __file__, '--core', str(m)], capture_output=True, text=True,
                               env=dict(os.environ, NOTIFY_TEST_STOP_FIRST='1'))
            caught = p.returncode != 0
            why = next((l.strip() for l in p.stdout.splitlines() if l.startswith('  ✗')), '')
            print(f'  {"✓" if caught else "✗"} mutant {name} {"caught: " + why[2:100] if caught else "NOT caught"}')
            if not caught:
                left.append(name)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    print(f'notify_local mutants: {len(MUTANTS) - len(left)} of {len(MUTANTS)} caught')
    return 2 if left else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--mutants' in a:
        sys.exit(mutants())
    sys.exit(suite(Path(a[a.index('--core') + 1]) if '--core' in a else CORE))
