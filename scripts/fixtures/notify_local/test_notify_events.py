#!/usr/bin/env python3
"""test_notify_events.py: this tool's adapter for the local mail channel (scripts/notify_events.py), end to end through
scripts/notify_local.py and the real scripts/notify_render.py, on a throwaway repository with the canary fixtures of
design/notifiers.md §7. No network, no mail.

What it proves:
  routing  with no RUNNERS/notify.json, or one that routes no `email-connector` for the event, a brief is settled with no mail;
           routed, it is mailed once, titled by the template `Weekly brief — <date>`.
  modes    `summary` carries no canary and only the template's lines; `full` without full_ack is `summary`; `full` with it is
           the brief; a brief with no line 2 is link-only.
  events   an added S report is mailed when routed; its -read file is never an event; the channel test is the renderer's line.
Mutants (each a copy of notify_events.py, or of notify_render.py, with one defect): route-ignored, mode-ignored,
  read-file-counted, ceiling-ignored (the renderer sends email-connector full with no full_ack).
Usage: python3 scripts/fixtures/notify_local/test_notify_events.py [--mutants]   (exit 0 / 1 a check failed / 2 a mutant survived)
"""
import json, os, re, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); import _tmp; del sys.path[0]
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parents[1]
REPO = SCRIPTS.parent
ADAPTER = SCRIPTS / 'notify_events.py'
FIX = REPO / 'TESTS' / 'fixtures' / 'notify'
STOP = os.environ.get('NOTIFY_TEST_STOP_FIRST') == '1'
CANARIES = ['EX-CANARY-1', 'EX-CANARY-2', 'EX-CANARY-4', 'ACCT-CANARY', '98,765']
SUMMARY = re.compile(r'^(Weekly brief — \d{4}-\d{2}-\d{2}|Nothing needs you this week|\d+ things? needs? you this week|'
                     r'Earliest deadline: (\d{4}-\d{2}-\d{2}|none)|Decisions waiting on you: \d+|Desk tasks: \d+|'
                     r'Did the system run: .*|LOW CONFIDENCE: .*|https://github\.com/o/r/blob/[0-9a-f]{40}/DIGEST/\S+)$')


class T:
    def __init__(self, adapter, render):
        self.bad = self.n = self.k = 0
        self.t = Path(tempfile.mkdtemp(prefix='notify-events-test-'))
        home = self.t / 'home'; home.mkdir()
        (home / '.claude.json').write_text(json.dumps({'oauthAccount': {'emailAddress': 'owner@example.org'}}))
        gc = self.t / 'gitconfig'
        gc.write_text('[user]\n\tname = t\n\temail = 1+t@users.noreply.github.com\n[init]\n\tdefaultBranch = main\n')
        self.ledger = self.t / 'ledger.md'
        self.env = {k: v for k, v in os.environ.items()
                    if not k.startswith(('NOTIFY_', 'CLAUDE_', 'GIT_', 'XDG_')) and k != 'CLAUDECODE'}
        self.env.update(HOME=str(home), GIT_CONFIG_GLOBAL=str(gc), GIT_CONFIG_NOSYSTEM='1', NOTIFY_LEDGER=str(self.ledger),
                        PYTHONDONTWRITEBYTECODE='1')
        o = self.t / 'o' / 'r.git'; o.parent.mkdir()
        self.sh('git', 'init', '-q', '--bare', str(o), cwd=self.t)
        self.c = self.t / 'c'
        self.sh('git', 'clone', '-q', str(o), str(self.c), cwd=self.t)
        for d in ('scripts', 'DIGEST', 'TESTS', 'RUNNERS'):
            (self.c / d).mkdir()
        shutil.copy(SCRIPTS / 'notify_local.py', self.c / 'scripts' / 'notify_local.py')
        shutil.copy(render, self.c / 'scripts' / 'notify_render.py')
        shutil.copy(adapter, self.c / 'scripts' / 'notify_events.py')
        (self.c / 'DIGEST/README.md').write_text('briefs\n')
        self.commit('the tool')
        self.sh(sys.executable, 'scripts/notify_local.py', 'init')

    def sh(self, *a, cwd=None, check=True):
        r = subprocess.run(list(a), cwd=cwd or self.c, env=self.env, capture_output=True, text=True)
        if check and r.returncode != 0:
            raise RuntimeError(f'{a}: {r.stderr}')
        return r

    def commit(self, msg):
        self.sh('git', 'add', '-A'); self.sh('git', 'commit', '-qm', msg); self.sh('git', 'push', '-q', 'origin', 'HEAD:main')

    def notify(self, cfg):
        if cfg is None:
            (self.c / 'RUNNERS/notify.json').unlink(missing_ok=True)
        else:
            (self.c / 'RUNNERS/notify.json').write_text(json.dumps(cfg))
        self.commit('notify.json')

    def add(self, path, fixture):
        (self.c / path).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(FIX / fixture, self.c / path)
        self.commit('add ' + path)

    def cycle(self):
        self.k += 1
        self.sh('git', 'fetch', '-q', 'origin')
        d = self.t / f'p{self.k}'
        r = self.sh(sys.executable, 'scripts/notify_local.py', 'plan', '--out', str(d), '--no-fetch', check=False)
        if r.returncode != 0:
            return [], d, r.stderr
        p = json.loads((d / 'plan.json').read_text())
        for x in p['notices']:
            self.sh(sys.executable, 'scripts/notify_local.py', 'mark', '--plan', str(d), '--n', str(x['n']), '--id', f'm{self.k}{x["n"]}')
        self.sh(sys.executable, 'scripts/notify_local.py', 'done', '--plan', str(d))
        return p['notices'], d, r.stdout

    def check(self, cond, label, why=''):
        self.n += 1
        if cond:
            print(f'  ✓ {label}')
        else:
            self.bad += 1
            print(f'  ✗ {label}' + (f' — {str(why)[:400]}' if why else ''))
            if STOP:
                raise SystemExit(1)


def ec(mode, events=('brief', 's-report'), ack=None):
    return {'channels': [{'channel': 'github-issue', 'mode': 'summary', 'events': list(events)},
                         {'channel': 'email-connector', 'mode': mode, 'events': list(events)}], 'full_ack': ack}


def suite(adapter, render=SCRIPTS / 'notify_render.py'):
    t = T(adapter, render)
    try:
        t.add('DIGEST/2099-01-05.md', 'brief-canary.md')
        ns, _, out = t.cycle()
        led = t.ledger.read_text()
        t.check(ns == [] and 'brief:DIGEST/2099-01-05.md · silent RUNNERS/notify.json routes no email-connector' in led,
                'no notify.json → the brief is settled with no mail, saying why', out + led[-300:])
        t.notify(ec('summary'))
        t.add('DIGEST/2099-01-12.md', 'brief-canary.md')
        ns, d, out = t.cycle()
        subj = (d / '1.subject').read_text().strip() if ns else ''
        body = (d / '1.body').read_text() if ns else ''
        t.check(len(ns) == 1 and subj == 'Weekly brief — 2099-01-12', 'routed → one mail, titled by the template', subj or out)
        t.check(body and not any(c in body + subj for c in CANARIES), 'the summary carries no canary', body)
        t.check(body and all(SUMMARY.match(l) for l in body.strip().split('\n')), "every line of the summary is the template's", body)
        ns, _, _ = t.cycle()
        t.check(ns == [], 'the same brief is not mailed again', ns)
        t.notify(ec('full'))
        t.add('DIGEST/2099-01-19.md', 'brief-canary.md')
        ns, d, _ = t.cycle()
        body = (d / '1.body').read_text() if ns else ''
        t.check(len(ns) == 1 and not any(c in body for c in CANARIES), 'full without full_ack → summary (no canary)', body)
        t.notify(ec('full', ack='2099-01-01'))
        t.add('DIGEST/2099-01-26.md', 'brief-canary.md')
        ns, d, _ = t.cycle()
        body = (d / '1.body').read_text() if ns else ''
        t.check(len(ns) == 1 and 'EX-CANARY-1' in body, 'full with full_ack → the brief itself', body[:200])
        t.notify(ec('summary'))
        t.add('DIGEST/2099-02-02.md', 'brief-noline2.md')
        ns, d, _ = t.cycle()
        body = (d / '1.body').read_text() if ns else ''
        t.check(len(ns) == 1 and re.fullmatch(r'New weekly brief \(2099-02-02\): https://github\.com/o/r/blob/[0-9a-f]{40}/DIGEST/2099-02-02\.md\n', body or '-'),
                'a brief with no line 2 → link-only', body)
        t.add('TESTS/RUN_S-2099-02-03.md', 's-report-canary.md')
        t.add('TESTS/RUN_S-2099-02-03-read.md', 's-report-canary.md')
        ns, d, _ = t.cycle()
        subj = (d / '1.subject').read_text().strip() if ns else ''
        body = (d / '1.body').read_text() if ns else ''
        t.check(len(ns) == 1 and subj == 'S report — 2099-02-03' and not any(c in body for c in CANARIES),
                'an S report → one mail, its template, no canary; its -read file is no event', [x['key'] for x in ns])
        t.notify(ec('summary', events=('s-report',)))
        t.add('DIGEST/2099-02-09.md', 'brief-canary.md')
        ns, _, _ = t.cycle()
        t.check(ns == [], 'an event notify.json routes only to other channels → no mail', ns)
        sys.path.insert(0, str(t.c / 'scripts'))
        import importlib.util
        spec = importlib.util.spec_from_file_location('ne_under_test', adapter); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        tn = m.test_notice('2099-03-01')
        t.check(tn['subject'] == "Test message from your desk's notifier (2099-03-01)" and tn['body'].strip() == tn['subject'],
                "the channel test is the renderer's own line", tn)
        t.check(re.search(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', t.ledger.read_text()) is None, 'the ledger holds no address', '')
    finally:
        shutil.rmtree(t.t, ignore_errors=True)
    print(f'notify_events: {t.n - t.bad} passed, {t.bad} failed')
    return 0 if t.bad == 0 else 1


MUTANTS = [
    ('route-ignored', "        if ROUTE not in (out / 'routes').read_text().split():\n            return None\n", ""),
    ('mode-ignored', "        mode, title, body = got\n", "        mode, title, body = got[0], got[1], git(root, 'show', f'{head}:{path}')\n"),
    ('ceiling-ignored', "        if mode == 'full' and not (ack and ch in FULL_NEEDS_ACK):",
     "        if mode == 'full' and ch != 'email-connector' and not (ack and ch in FULL_NEEDS_ACK):", 'notify_render.py'),
    ('read-file-counted', r"'s-report': re.compile(r'^TESTS/RUN_S-(\d{4}-\d{2}-\d{2})\.md$')", r"'s-report': re.compile(r'^TESTS/RUN_S-(\d{4}-\d{2}-\d{2})(?:-read)?\.md$')"),
]


def mutants():
    left = []
    for name, old, new, *where in MUTANTS:
        f = SCRIPTS / (where[0] if where else 'notify_events.py'); src = f.read_text()
        if src.count(old) != 1:
            print(f'  ✗ mutant {name}: its patch text is not found exactly once'); left.append(name); continue
        d = Path(tempfile.mkdtemp(prefix='notify-events-mutant-'))
        try:
            m = d / f.name; m.write_text(src.replace(old, new, 1))
            arg = ['--render', str(m)] if where else ['--adapter', str(m)]
            p = subprocess.run([sys.executable, '-B', __file__, *arg], capture_output=True, text=True,
                               env=dict(os.environ, NOTIFY_TEST_STOP_FIRST='1'))
            caught = p.returncode != 0
            why = next((l.strip() for l in p.stdout.splitlines() if l.startswith('  ✗')), '')
            print(f'  {"✓" if caught else "✗"} mutant {name} {"caught: " + why[2:100] if caught else "NOT caught"}')
            if not caught:
                left.append(name)
        finally:
            shutil.rmtree(d, ignore_errors=True)
    print(f'notify_events mutants: {len(MUTANTS) - len(left)} of {len(MUTANTS)} caught')
    return 2 if left else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--mutants' in a:
        sys.exit(mutants())
    sys.exit(suite(Path(a[a.index('--adapter') + 1]) if '--adapter' in a else ADAPTER,
                   Path(a[a.index('--render') + 1]) if '--render' in a else SCRIPTS / 'notify_render.py'))
