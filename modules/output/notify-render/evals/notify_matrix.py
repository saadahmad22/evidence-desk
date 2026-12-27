#!/usr/bin/env python3
"""notify_matrix.py: the notifier tests of design/notifiers.md §7 (DESIGN.md §1.4; design/modules.md §9 row 10). No model,
no network: a stub gh and a stub curl log every byte they would send.

Usage:  python3 -B modules/output/notify-render/evals/notify_matrix.py [--root <template root>]   the matrix; exit 0 all pass
        python3 -B modules/output/notify-render/evals/notify_matrix.py --mutants   each mutant under evals/mutants/ applied to a
                                                                                   copy; exit 2 if any one passes
It runs the real `run:` blocks: brief-notify.yml's issue step, routine-scope-guard.yml's check step, and each channel step
of .github/actions/notify-channels/action.yml, under `bash -e` in a scratch git repository, as GitHub would.

What it asserts (the §7 matrix, for each channel and each mode set), plus the row-10 cases:
  1 every sent line matches its mode's grammar (an allowlist: the free-text fixture fails a leaky renderer with no canary);
  2 no canary appears outside a `full` body the operator acknowledged;   3 each body is within its channel's limit;
  4 the unparseable fixture yields link-only on every channel;   5 with no notify.json only `gh issue create` is sent, and no
  chat or push host is posted to;   6 the S-report fixture gives its template with no canary, and the trigger fires on an
  added S report, never on its -read file; the issue title is the template in summary; no notifier targets another
  repository; routine-scope-guard.yml's body follows its mode; each channel refuses a host outside its egress, never echoes
  its secret, and holds its own ceiling; the renderer's ceiling table equals the channel manifests' max_mode.
"""
import json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE.parents[3]
CANARIES = ['EX-CANARY-1', 'EX-CANARY-2', 'EX-CANARY-3', 'EX-CANARY-4', 'ACCT-CANARY', '98,765', 'SECRETCANARY']
DATE = r'\d{4}-\d{2}-\d{2}'
REPO = 'o/r'
LINK = rf'https://github\.com/o/r/blob/[0-9a-f]{{7,40}}/DIGEST/{DATE}(-\d+)?\.md'
SLINK = rf'https://github\.com/o/r/blob/[0-9a-f]{{7,40}}/TESTS/RUN_S-{DATE}\.md'
CLINK = r'https://github\.com/o/r/commit/[0-9a-f]{7,40}'
ST = r'(ok|missing|unusable|\?)'
RESTORE = [
    '**Restore** (keeps history): `git revert --no-commit <sha>`, then re-add only the routine\'s own output with',
    '`git show <sha>:<path> > <path> && git add <path>` (a file only written is not staged), check',
    '`git diff --cached --name-status <sha>^` shows only that file, commit, push.',
    'The revert touches decision files when the bad commit did, so the push is a human\'s, the operator present.',
    'From your own terminal: `LANE2_OK=1 git push origin main` — nothing after it: interactive zsh passes `# lane2-ok`',
    'to git as two refspecs. The `# lane2-ok` comment is only for a Claude session, whose hook reads it:',
    '`LANE2_OK=1 git push origin main # lane2-ok`.',
]
GRAMMAR = {
    ('brief', 'link-only'): [rf'New weekly brief \({DATE}\): {LINK}'],
    ('brief', 'summary'): [rf'Weekly brief — {DATE}', r'Nothing needs you this week', r'\d{1,3} things? needs? you this week',
                           rf'Earliest deadline: ({DATE}|none)', r'Decisions waiting on you: \d+', r'Desk tasks: \d+',
                           rf'Did the system run: W {ST} · X {ST} · D {ST} · M {ST} · Q {ST}',
                           r'LOW CONFIDENCE: [WXDMQ]( [WXDMQ])*', LINK],
    ('s-report', 'link-only'): [rf'New S report \({DATE}\): {SLINK}'],
    ('s-report', 'summary'): [rf'S report — {DATE}', r'Names by status: PASS \d+ · FAIL \d+ · BORDERLINE \d+ · N/A \d+',
                              r'NEEDS A HUMAN: \d+', SLINK],
    ('scope-violation', 'link-only'): [rf'Routine scope violation on main: {CLINK}'],
    ('scope-violation', 'summary'): [r'Routine scope violation on main: \d+ path\(s\) in \d+ routine commit\(s\)(, first commit [0-9a-f]{7})?',
                                     ''] + [re.escape(x) for x in RESTORE] + [CLINK],
    ('channel-test', 'link-only'): [rf"Test message from your desk's notifier \({DATE}\)"],
}
GRAMMAR[('channel-test', 'summary')] = GRAMMAR[('channel-test', 'link-only')]
TITLE = {'brief': rf'Weekly brief — {DATE}', 's-report': rf'S report — {DATE}',
         'scope-violation': r'Routine scope violation on main( \([0-9a-f]{7}\))?',
         'channel-test': rf"Test message from your desk's notifier \({DATE}\)"}
LIMIT = {'github-issue': 65536, 'email-smtp': 10 ** 6, 'chat-webhook-slack': 2000, 'chat-webhook-discord': 2000, 'push': 4096}
CEIL = {'github-issue': 'full', 'email-smtp': 'full', 'chat-webhook-slack': 'summary', 'chat-webhook-discord': 'summary',
        'push': 'link-only'}
MODES = ['link-only', 'summary', 'full']
ROUTES = list(CEIL)
SECRETS = {'SMTP_URL': 'smtps://mail.example.org:465', 'SMTP_USER': 'u', 'SMTP_PASSWORD': 'p', 'EMAIL_FROM': 'a@example.org',
           'EMAIL_TO': 'b@example.org', 'SMTP_HOST': 'mail.example.org',
           'SLACK_URL': 'https://hooks.slack.com/services/T0/B0/x', 'DISCORD_URL': 'https://discord.com/api/webhooks/1/x',
           'PUSH_URL': 'https://ntfy.sh/topic-x', 'PUSH_TOKEN': '', 'PUSH_HOST': ''}

STUB_GH = r'''#!/usr/bin/env python3
import json, os, sys
a = sys.argv[1:]; body = None
for i, x in enumerate(a):
    if x == '--body-file' and i + 1 < len(a): body = open(a[i + 1], encoding='utf-8').read()
    if x == '--body' and i + 1 < len(a): body = a[i + 1]
open(os.environ['GHLOG'], 'a').write(json.dumps({'argv': a, 'body': body}) + '\n')
if a[:2] == ['issue', 'create']: print('https://github.com/o/r/issues/9')
'''
STUB_CURL = r'''#!/usr/bin/env python3
import json, os, sys
a = sys.argv[1:]; data = None; url = None; i = 0; w = False; skip = {'-o', '-w', '-H', '-X', '--url', '--user', '--mail-from', '--mail-rcpt'}
while i < len(a):
    x = a[i]
    if x in ('--data-binary', '-d', '--upload-file') and i + 1 < len(a):
        v = a[i + 1]; data = open(v[1:] if v.startswith('@') else v, encoding='utf-8', newline='').read() if (v.startswith('@') or x == '--upload-file') else v; i += 2; continue
    if x == '--url': url = a[i + 1]
    if x == '-w': w = True
    if x in skip: i += 2; continue
    if not x.startswith('-'): url = x
    i += 1
open(os.environ['CURLLOG'], 'a').write(json.dumps({'argv': a, 'url': url, 'data': data}) + '\n')
if w: sys.stdout.write(os.environ.get('STUB_HTTP', '200'))
sys.exit(int(os.environ.get('STUB_CURL_RC', '0')))
'''


def block(path, name):
    """The run: block of the step called `name`, dedented, as GitHub writes it to a file."""
    lines = Path(path).read_text(encoding='utf-8').split('\n')
    start = next(i for i, l in enumerate(lines) if re.match(rf'^ *- name: {re.escape(name)}$', l))
    for i in range(start, len(lines)):
        m = re.match(r'^( *)run: \|$', lines[i])
        if m:
            body = []
            for x in lines[i + 1:]:
                if x.strip() and len(x) - len(x.lstrip(' ')) <= len(m.group(1)):
                    break
                body.append(x)
            pad = min(len(x) - len(x.lstrip(' ')) for x in body if x.strip())
            return '\n'.join(x[pad:] for x in body).rstrip('\n') + '\n'
    raise SystemExit(f'no run: block under step {name!r} in {path}')


class Box:
    def __init__(self, root):
        self.root = Path(root)
        self.d = Path(tempfile.mkdtemp(prefix='notify-matrix-'))
        (self.d / 'bin').mkdir()
        for n, s in (('gh', STUB_GH), ('curl', STUB_CURL)):
            p = self.d / 'bin' / n; p.write_text(s); p.chmod(0o755)
        self.wf = self.root / '.github/workflows/brief-notify.yml'
        self.rsg = self.root / '.github/workflows/routine-scope-guard.yml'
        self.act = self.root / '.github/actions/notify-channels/action.yml'
        self.fx = self.root / 'TESTS/fixtures/notify'
        self.n = 0

    def repo(self):
        """A fresh scratch repository holding the renderer and the guard, one commit."""
        self.n += 1
        r = self.d / f'r{self.n}'
        (r / 'scripts').mkdir(parents=True)
        for s in ('notify_render.py', 'routine_scope_guard.py'):
            shutil.copy(self.root / 'scripts' / s, r / 'scripts' / s)
        (r / 'OPERATOR.md').write_text('seed\n')
        self.git(r, 'init', '-q'); self.git(r, 'symbolic-ref', 'HEAD', 'refs/heads/main')
        self.git(r, 'add', '-A'); self.git(r, 'commit', '-qm', 'seed')
        return r

    def git(self, r, *a):
        env = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_NOSYSTEM='1', GIT_AUTHOR_NAME='t',
                   GIT_AUTHOR_EMAIL='t@t', GIT_COMMITTER_NAME='t', GIT_COMMITTER_EMAIL='t@t')
        return subprocess.run(['git', '-C', str(r), *a], capture_output=True, text=True, env=env, check=True).stdout.strip()

    def commit(self, r, files, msg, rm=()):
        for path, src in files.items():
            p = r / path; p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(src if '\n' in src else (self.fx / src).read_text(encoding='utf-8'), encoding='utf-8')
        for path in rm:
            self.git(r, 'rm', '-q', path)
        self.git(r, 'add', '-A'); self.git(r, 'commit', '-qm', msg)
        return self.git(r, 'rev-parse', 'HEAD')

    def run(self, code, cwd, env):
        tag = f'b{self.n}-{abs(hash(code)) % 10 ** 6}'
        f = self.d / f'{tag}.sh'; f.write_text(code)
        gl, cl = self.d / f'{tag}.gh', self.d / f'{tag}.curl'
        gl.write_text(''); cl.write_text('')
        e = {k: v for k, v in os.environ.items() if not k.startswith(('GITHUB_', 'NOTIFY_'))}
        e.update(PATH=f'{self.d / "bin"}:{os.environ["PATH"]}', GHLOG=str(gl), CURLLOG=str(cl), REPO=REPO, GH_TOKEN='x',
                 GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_NOSYSTEM='1')
        e.update(env)
        p = subprocess.run(['bash', '-e', str(f)], cwd=str(cwd), capture_output=True, text=True, env=e)
        logs = lambda x: [json.loads(l) for l in x.read_text().splitlines() if l.strip()]
        return p.returncode, logs(gl), logs(cl), p.stdout + p.stderr

    def issue(self, r, before, sha, notify=None, extra=None):
        cfg = r / 'RUNNERS/notify.json'
        if notify is None:
            cfg.unlink(missing_ok=True)
        else:
            cfg.parent.mkdir(exist_ok=True); cfg.write_text(json.dumps(notify))
        rt = self.d / f'rt{self.n}'; shutil.rmtree(rt, ignore_errors=True); rt.mkdir()
        env = dict(MENTION='@op', SHA=sha, BEFORE=before, INPUT_FILE='', TEST='', RUNNER_TEMP=str(rt))
        env.update(extra or {})
        rc, gh, curl, out = self.run(block(self.wf, 'Post new briefs and S reports as issues'), r, env)
        return rc, gh, curl, out, rt / 'notify'

    def scope(self, r, before, sha, notify=None):
        cfg = r / 'RUNNERS/notify.json'
        if notify is None:
            cfg.unlink(missing_ok=True)
        else:
            cfg.parent.mkdir(exist_ok=True); cfg.write_text(json.dumps(notify))
        rt = self.d / f'rt{self.n}s'; shutil.rmtree(rt, ignore_errors=True); rt.mkdir()
        env = dict(MENTION='@op', SHA=sha, BEFORE=before, RUNNER_TEMP=str(rt))
        rc, gh, curl, out = self.run(block(self.rsg, 'Check routine commits in this push'), r, env)
        return rc, gh, curl, out, rt / 'notify'

    def channels(self, out, secrets=None, extra=None):
        env = dict(SECRETS); env.update(secrets or {}); env.update(extra or {}); env['OUT'] = str(out)
        gh, curl, text = [], [], ''
        for step in ('email-smtp', 'chat-webhook', 'push'):
            rc, g, c, t = self.run(block(self.act, step), self.d, env)
            gh += g; curl += c; text += t
            if rc != 0:
                text += f'\n[{step} exit {rc}]'
        return gh, curl, text


# ------------------------------------------------------------------------------------------------ the checks
WARNS = ['Warning: RUNNERS/notify.json was refused (unreadable, or a key outside the choices); this issue is link-only.',
         'Warning: RUNNERS/notify.json routes this event to no usable channel; this issue is link-only.']


def grammar_ok(event, mode, text, issue=False, warn=None):
    pats = GRAMMAR[(event, 'summary' if mode == 'summary' else 'link-only')]
    lines = text.rstrip('\n').split('\n')
    if issue:
        if lines[:2] == ['@op', '']:
            lines = lines[2:]
        else:
            return False, f'no @op mention line: {lines[:1]}'
        if warn is not None:   # a fallback issue must say why, in its first line
            if lines[:2] != [WARNS[warn], '']:
                return False, f'no notify.json warning line: {lines[:1]}'
            lines = lines[2:]
    for l in lines:
        if not any(re.fullmatch(p, l) for p in pats):
            return False, f'line outside the {mode} grammar: {l[:90]!r}'
    return True, ''


def canary(text):
    return [c for c in CANARIES if c in (text or '')]


def sent(gh, curl):
    """[(route, title, body)] from the stub logs."""
    out = []
    for g in gh:
        if g['argv'][:2] == ['issue', 'create']:
            a = g['argv']; t = a[a.index('--title') + 1] if '--title' in a else ''
            out.append(('github-issue', t, g['body'] or ''))
    for c in curl:
        u, d = c['url'] or '', c['data'] or ''
        if u.startswith('smtps://'):
            head, _, body = d.partition('\r\n\r\n')
            subj = next((h[9:] for h in head.split('\r\n') if h.startswith('Subject: ')), '')
            out.append(('email-smtp', subj, body))
        elif 'hooks.slack.com' in u:
            out.append(('chat-webhook-slack', '', json.loads(d)['text']))
        elif 'discord.com' in u:
            j = json.loads(d)
            out.append(('chat-webhook-discord', '', j['content'] if j.get('allowed_mentions') == {'parse': []} else '<mentions on>'))
        else:
            out.append(('push', '', d))
    return out


def notify_all(mode, events, ack=False, server=None):
    ch = [{'channel': 'github-issue', 'mode': mode, 'events': events},
          {'channel': 'email-smtp', 'mode': mode, 'events': events},
          {'channel': 'chat-webhook', 'preset': 'slack', 'mode': mode, 'events': events},
          {'channel': 'chat-webhook', 'preset': 'discord', 'mode': mode, 'events': events},
          {'channel': 'push', 'mode': mode, 'events': events}]
    if server:
        ch[-1]['server'] = server
    return {'channels': ch, 'full_ack': '2099-01-01' if ack else None}


def expect(route, mode, ack, server=None):
    ceil = CEIL[route]
    if route == 'push' and server == 'self-hosted':
        ceil = 'summary'
    m = MODES[min(MODES.index(mode), MODES.index(ceil))]
    if m == 'full' and not ack:
        m = 'summary'
    return m


class Stop(Exception):
    pass


class Result:
    def __init__(self):
        self.ok = 0; self.bad = []

    def check(self, cond, label, why=''):
        if cond:
            self.ok += 1; print(f'  ✓ {label}')
        else:
            self.bad.append(label); print(f'  ✗ {label}' + (f'  ({why})' if why else ''))
            if os.environ.get('NOTIFY_MATRIX_STOP_FIRST'):
                raise Stop()


def matrix(root):
    R, b = Result(), Box(root)
    try:
        _matrix(R, b)
    except Stop:
        pass
    finally:
        shutil.rmtree(b.d, ignore_errors=True)
    print(f'notify matrix: {R.ok} passed, {len(R.bad)} failed')
    return 0 if not R.bad else 1


def _matrix(R, b):
    root = b.root
    # --- the ceilings: the renderer's table is the channel manifests' max_mode
    sys.path.insert(0, str(root / 'scripts'))
    src = (root / 'scripts/notify_render.py').read_text()
    ceil = dict(re.findall(r"'([a-z-]+)': '(link-only|summary|full)'", re.search(r'CEILING = \{[^}]*\}', src).group(0)))
    man = {}
    for d, ch in (('notify-email', 'email-smtp'), ('notify-email-connector', 'email-connector'), ('notify-chat', 'chat-webhook'),
                  ('notify-push', 'push')):
        m = json.loads((root / 'modules/output' / d / 'manifest.json').read_text())['notifier']['max_mode']
        man[ch] = m['public-server'] if isinstance(m, dict) else m
    R.check(all(ceil.get(k) == v for k, v in man.items()) and ceil.get('github-issue') == 'full',
            "the renderer's ceilings equal the channel manifests' max_mode", f'{ceil} vs {man}')

    # --- 5: no notify.json: the issue alone, at summary, titled by the template; no chat or push host posted to
    r = b.repo(); s0 = b.git(r, 'rev-parse', 'HEAD')
    s1 = b.commit(r, {'DIGEST/2099-01-05.md': 'brief-canary.md'}, 'B-2099-01-05: weekly brief')
    rc, gh, curl, out, nd = b.issue(r, s0, s1)
    cg, cc, ct = b.channels(nd)
    creates = [g for g in gh + cg if g['argv'][:2] == ['issue', 'create']]
    R.check(rc == 0 and len(creates) == 1 and not cc, 'no notify.json → one send, gh issue create; no POST to any chat or push host',
            f'rc {rc}, {len(creates)} issues, {len(cc)} curl calls {out[-200:]}')
    if creates:
        t = creates[0]['argv'][creates[0]['argv'].index('--title') + 1]
        ok, why = grammar_ok('brief', 'summary', creates[0]['body'], issue=True)
        R.check(ok and not canary(creates[0]['body']), 'the default issue body (summary) names no instrument and no amount',
                why or str(canary(creates[0]['body'])))
        R.check(re.fullmatch(TITLE['brief'], t) is not None and t == 'Weekly brief — 2099-01-05',
                'the issue title is the template in summary (never the brief heading)', t)
        R.check('--label' in creates[0]['argv'] and 'brief' in creates[0]['argv'], 'the issue carries the label brief')
    reps = [g['argv'] for g in gh + cg if '--repo' in g['argv']]
    R.check(reps and all(a[a.index('--repo') + 1] == REPO for a in reps),
            'no notifier targets another repository: every gh call names the fork itself', str(reps[:2]))

    # --- 1-4: the matrix, for each mode set, each fixture, each channel
    fixtures = [('brief-canary.md', 'canary'), ('brief-freetext.md', 'free text'), ('brief-noline2.md', 'unparseable')]
    day = 10
    for mode in MODES:
        for ack in ((False, True) if mode == 'full' else (False,)):
            for server in ((None, 'self-hosted') if mode != 'link-only' else (None,)):
                for fx, lab in fixtures:
                    day += 1
                    path = f'DIGEST/2099-01-{day:02d}.md'
                    prev = b.git(r, 'rev-parse', 'HEAD'); sha = b.commit(r, {path: fx}, f'B-2099-01-{day:02d}: weekly brief')
                    cfg = notify_all(mode, ['brief'], ack, server)
                    rc, gh, curl, out, nd = b.issue(r, prev, sha, cfg)
                    sec = dict(PUSH_URL='https://push.example.org/t', PUSH_HOST='push.example.org', PUSH_TOKEN='tk_x') \
                        if server else {}
                    cg, cc, ct = b.channels(nd, sec)
                    items = sent(gh, cc)
                    got = {x[0] for x in items}
                    tag = f'mode {mode}{" + full_ack" if ack else ""}{" + self-hosted push" if server else ""}, {lab} brief'
                    R.check(got == set(ROUTES), f'{tag}: every channel sent once', f'{sorted(got)} {ct[-300:]}')
                    for route, title, body in items:
                        want = 'link-only' if lab == 'unparseable' else expect(route, mode, ack, server)
                        # the renderer's own record of the route's mode, never more than its ceiling
                        rm = (nd / '1' / f'{route}.mode').read_text().strip() if (nd / '1' / f'{route}.mode').exists() else '?'
                        if lab != 'unparseable':
                            R.check(rm == expect(route, mode, ack, server), f'{tag}: {route} rendered at {expect(route, mode, ack, server)}', rm)
                        lim = len(body.encode()) <= LIMIT[route]
                        R.check(lim, f'{tag}: {route} within its limit ({LIMIT[route]} bytes)', str(len(body.encode())))
                        if want == 'full':
                            R.check('Full file: ' in body and (lab != 'canary' or bool(canary(body))),
                                    f'{tag}: {route} sends full, as the operator acknowledged')
                            continue
                        ok, why = grammar_ok('brief', want, body, issue=(route == 'github-issue'))
                        R.check(ok, f'{tag}: {route} matches the {want} grammar', why)
                        R.check(not canary(body) and not canary(title), f'{tag}: {route} carries no canary',
                                str(canary(body) + canary(title)))
                        if route in ('github-issue', 'email-smtp') and title:
                            R.check(re.fullmatch(TITLE['brief'], title) is not None, f'{tag}: {route} title is the template', title)
                    # the renderer's files for each route (a channel's ceiling below the renderer's does not hide a defect)
                    for route in ROUTES:
                        f = nd / '1' / f'{route}.body'
                        if not f.exists():
                            continue
                        want = 'link-only' if lab == 'unparseable' else expect(route, mode, ack, server)
                        if want != 'full':
                            ok, why = grammar_ok('brief', want, f.read_text(), issue=(route == 'github-issue'))
                            R.check(ok and not canary(f.read_text()), f'{tag}: the renderer\'s {route} body is {want}', why)

    # --- 6: the S report: the trigger fires on an added S report, never on its -read file; its summary is the template
    wf = b.wf.read_text()
    R.check("'TESTS/RUN_S-*.md'" in wf and "'!TESTS/RUN_S-*-read.md'" in wf,
            "brief-notify.yml's paths watch TESTS/RUN_S-*.md and exclude the -read file")
    prev = b.git(r, 'rev-parse', 'HEAD')
    sha = b.commit(r, {'TESTS/RUN_S-2099-04-06-read.md': 's-report-canary.md'}, 'S-2099-04-06: reading')
    rc, gh, curl, out, nd = b.issue(r, prev, sha)
    R.check(rc == 0 and not [g for g in gh if g['argv'][:2] == ['issue', 'create']],
            'a push adding only TESTS/RUN_S-<date>-read.md → no issue', out[-200:])
    prev = sha
    sha = b.commit(r, {'TESTS/RUN_S-2099-04-13.md': 's-report-canary.md', 'TESTS/RUN_S-2099-04-13-read.md': 's-report-canary.md'},
                   'S-2099-04-13: report and reading')
    rc, gh, curl, out, nd = b.issue(r, prev, sha)
    cs = [g for g in gh if g['argv'][:2] == ['issue', 'create']]
    R.check(rc == 0 and len(cs) == 1, 'an added S report (and its -read file) → exactly one issue', f'{len(cs)} {out[-200:]}')
    if cs:
        t = cs[0]['argv'][cs[0]['argv'].index('--title') + 1]
        ok, why = grammar_ok('s-report', 'summary', cs[0]['body'], issue=True)
        R.check(ok and not canary(cs[0]['body']) and t == 'S report — 2099-04-13' and 's-report' in cs[0]['argv'],
                'the s-report body from the S-report fixture matches its template, no canary (EX-CANARY-4), titled by it',
                why or t)
        R.check('Names by status: PASS 2 · FAIL 1 · BORDERLINE 1 · N/A 1' in cs[0]['body'] and 'NEEDS A HUMAN: 1' in cs[0]['body'],
                "the s-report counts are the fixture's (PASS 2, FAIL 1, BORDERLINE 1, N/A 1; NEEDS A HUMAN 1)")
    for mode in ('link-only', 'summary'):
        prev = sha; day += 1
        sha = b.commit(r, {f'TESTS/RUN_S-2099-05-{day % 28 + 1:02d}.md': 's-report-canary.md'}, 'S-2099-05: report')
        rc, gh, curl, out, nd = b.issue(r, prev, sha, notify_all(mode, ['s-report']))
        cg, cc, ct = b.channels(nd)
        for route, title, body in sent(gh, cc):
            ok, why = grammar_ok('s-report', expect(route, mode, False), body, issue=(route == 'github-issue'))
            R.check(ok and not canary(body), f's-report at {mode}: {route} matches its grammar, no canary', why)

    # --- the channel test: one fixed line, every channel
    rc, gh, curl, out, nd = b.issue(r, sha, sha, notify_all('summary', ['channel-test']), {'TEST': 'true'})
    cg, cc, ct = b.channels(nd)
    items = sent(gh, cc)
    R.check({x[0] for x in items} == set(ROUTES) and all(grammar_ok('channel-test', 'summary', x[2], x[0] == 'github-issue')[0] for x in items),
            'channel-test → the fixed test line on every channel notify.json lists', str([x[0] for x in items]))

    # --- routine-scope-guard.yml: its body follows its mode; the path list never in summary or link-only
    for mode, ack in (('summary', False), ('link-only', False), ('full', True), (None, False)):
        rs = b.repo(); s0 = b.git(rs, 'rev-parse', 'HEAD')
        s1 = b.commit(rs, {'TESTS/RUN_X-EX-CANARY-3-9999-01-01.md': 'x\n'}, 'B-9999-01-01: weekly brief', rm=['OPERATOR.md'])
        cfg = None if mode is None else {'channels': [{'channel': 'github-issue', 'mode': mode, 'events': ['scope-violation']},
                                                      {'channel': 'chat-webhook', 'preset': 'slack', 'mode': mode,
                                                       'events': ['scope-violation']}],
                                         'full_ack': '2099-01-01' if ack else None}
        rc, gh, curl, out, nd = b.scope(rs, s0, s1, cfg)
        cg, cc, ct = b.channels(nd)
        items = sent(gh, cc)
        m = mode or 'summary'
        lab = f'routine-scope-guard.yml at {mode or "the default (no notify.json)"}'
        R.check(rc == 1 and {x[0] for x in items} == ({'github-issue'} if mode is None else {'github-issue', 'chat-webhook-slack'}),
                f'{lab}: exit 1, its issue opened' + ('' if mode is None else ' and the chat preset sent'), f'rc {rc} {out[-200:]}')
        for route, title, body in items:
            w = expect(route, m, ack)
            if w == 'full':
                R.check('EX-CANARY-3' in body and RESTORE[-1] in body, f'{lab}: {route} full body keeps the guard output and restore text')
                continue
            ok, why = grammar_ok('scope-violation', w, body, issue=(route == 'github-issue'))
            R.check(ok and not canary(body) and (route != 'github-issue' or re.fullmatch(TITLE['scope-violation'], title)),
                    f'{lab}: {route} follows {w}, no path list (EX-CANARY-3 absent)', why or str(canary(body)) or title)
            if w == 'summary' and route == 'github-issue':
                R.check('2 path(s) in 1 routine commit(s)' in body and RESTORE[0] in body,
                        f'{lab}: summary keeps the counts and the restore text')

    # --- each channel, on hand-made renderer output: egress, secret, ceiling
    def handmade(route, mode, body, ack=False):
        nd = b.d / f'hm{b.n}-{route}'; b.n += 1
        shutil.rmtree(nd, ignore_errors=True); (nd / '1').mkdir(parents=True)
        d = nd / '1'
        (d / 'routes').write_text(route + '\n'); (d / 'issue').write_text('https://github.com/o/r/issues/9\n')
        (d / f'{route}.mode').write_text(mode + '\n'); (d / f'{route}.body').write_text(body)
        (d / f'{route}.link').write_text('New weekly brief (2099-01-05): https://github.com/o/r/blob/abcdef1/DIGEST/2099-01-05.md\n')
        (d / f'{route}.title').write_text('Weekly brief — trim EX-CANARY-1\n')
        (d / f'{route}.click').write_text('https://github.com/o/r/blob/abcdef1/DIGEST/2099-01-05.md\n')
        if ack:
            (d / 'full_ack').write_text('yes\n')
        return nd
    full = '@op — new brief. Full file: x\n\nSell 40 EX-CANARY-1 in ACCT-CANARY ~$98,765.43\n'
    cases = [('email-smtp', 'SMTP_URL', 'smtps://stub.invalid:465/SECRETCANARY', 'smtps://mail.example.org:465/SECRETCANARY'),
             ('chat-webhook-slack', 'SLACK_URL', 'https://stub.invalid/SECRETCANARY', 'https://hooks.slack.com/services/SECRETCANARY'),
             ('chat-webhook-discord', 'DISCORD_URL', 'https://discord.com.stub.invalid/SECRETCANARY', 'https://discord.com/api/webhooks/1/SECRETCANARY'),
             ('push', 'PUSH_URL', 'https://stub.invalid/SECRETCANARY', 'https://ntfy.sh/SECRETCANARY')]
    for route, key, wrong, right in cases:
        gh, curl, t = b.channels(handmade(route, 'summary', 'Weekly brief — 2099-01-05\n'), {key: wrong})
        R.check(not curl and gh and not canary(json.dumps(gh)),
                f'{route}: a secret whose host is outside its egress → refused, nothing sent, the issue comment names no destination',
                f'{len(curl)} sends {t[-200:]}')
        gh, curl, t = b.channels(handmade(route, 'summary', 'Weekly brief — 2099-01-05\n'), {key: right},
                                 {'STUB_HTTP': '500', 'STUB_CURL_RC': '67' if route == 'email-smtp' else '0'})
        com = [g for g in gh if g['argv'][:2] == ['issue', 'comment']]
        R.check(len(curl) == 1 and com and not canary(json.dumps(gh)) and re.search(r'(HTTP 500|curl exit 67)', json.dumps(gh)),
                f'{route}: a failed send → a comment naming the channel and status, never the secret (SECRETCANARY)', t[-200:])
        top = 'full' if route != 'email-smtp' else 'full'
        gh, curl, t = b.channels(handmade(route, top, full), {})
        items = sent([], curl)
        R.check(len(items) == 1 and not canary(items[0][2]) and grammar_ok('brief', 'link-only', items[0][2])[0],
                f'{route}: a body above its own ceiling (full{"" if route != "email-smtp" else " with no full_ack"}) → its link-only body sent',
                str(items)[:200])
    gh, curl, t = b.channels(handmade('push', 'summary', 'Weekly brief — 2099-01-05\n'), {'PUSH_URL': 'https://ntfy.sh/t'})
    items = sent([], curl)
    R.check(len(items) == 1 and grammar_ok('brief', 'link-only', items[0][2])[0],
            'push on ntfy.sh (public): a summary body → link-only sent', str(items)[:200])
    gh, curl, t = b.channels(handmade('chat-webhook-slack', 'summary', 'x' * 2100 + '\n'), {})
    items = sent([], curl)
    R.check(len(items) == 1 and len(items[0][2]) <= 2000, 'chat-webhook: a body over 2000 bytes → its link-only body sent')

    # --- the renderer: a parse failure, an unknown mode and a refused notify.json are link-only, never full
    r2 = b.repo(); s0 = b.git(r2, 'rev-parse', 'HEAD')
    s1 = b.commit(r2, {'DIGEST/2099-06-01.md': 'brief-canary.md'}, 'B-2099-06-01: weekly brief')
    for cfg, lab in (({'channels': [{'channel': 'github-issue', 'mode': 'loud', 'events': ['brief']}]}, 'an unknown mode'),
                     ({'channels': [{'channel': 'github-issue', 'mode': 'full', 'events': ['brief'], 'url': 'https://x.invalid'}],
                       'full_ack': '2099-01-01'}, 'an entry naming a destination'),
                     ({'channels': [], 'repo': 'central/x'}, 'a notify.json naming another repository')):
        rc, gh, curl, out, nd = b.issue(r2, s0, s1, cfg)
        cs = [g for g in gh if g['argv'][:2] == ['issue', 'create']]
        w = None if lab == 'an unknown mode' else 0
        R.check(len(cs) == 1 and grammar_ok('brief', 'link-only', cs[0]['body'], issue=True, warn=w)[0],
                f'{lab} → the issue at link-only' + ('' if w is None else ', its first line the refusal warning'), out[-200:])
    # a usable file that routes the event nowhere (unknown channels, an unknown preset, entries with no events list, or
    # no entry listing this event): the issue, link-only, with the warning; never nothing (rule 3)
    for cfg, lab in (({'channels': [{'channel': 'pager', 'mode': 'summary', 'events': ['brief']}]}, 'only unknown channels'),
                     ({'channels': [{'channel': 'github-issue', 'mode': 'summary'}]}, 'an entry with no events list'),
                     ({'channels': [{'channel': 'chat-webhook', 'preset': 'teams', 'mode': 'link-only', 'events': ['brief']}]},
                      'only an unknown chat preset'),
                     ({'channels': [{'channel': 'push', 'mode': 'link-only', 'events': ['s-report']}]}, 'no entry for this event')):
        rc, gh, curl, out, nd = b.issue(r2, s0, s1, cfg)
        cg, cc, ct = b.channels(nd)
        cs = [g for g in gh if g['argv'][:2] == ['issue', 'create']]
        R.check(rc == 0 and len(cs) == 1 and not cc and grammar_ok('brief', 'link-only', cs[0]['body'], issue=True, warn=1)[0],
                f'a notify.json with {lab} → the issue alone, link-only, its first line the warning',
                (grammar_ok('brief', 'link-only', cs[0]['body'], issue=True, warn=1)[1] if cs else f'{len(cs)} issues') + out[-200:])
    p = subprocess.run([sys.executable, '-B', str(root / 'scripts/notify_render.py'), '--event', 'channel-test', '--date',
                        '2099-01-01', '--repo', 'central/desk', '--sha', 'abcdef1', '--out', str(b.d / 'cx')],
                       capture_output=True, text=True, env=dict(os.environ, GITHUB_REPOSITORY='o/r'))
    R.check(p.returncode == 2 and not (b.d / 'cx' / 'routes').exists(),
            'no notifier can target central: a --repo other than the repository it runs in is refused (exit 2)')
    stat = []
    for f in (b.wf, b.rsg, b.act):
        x = f.read_text()
        stat += [l for l in re.findall(r'--repo ([^ ]+)', x) if l != '"$REPO"']
        stat += [l for l in re.findall(r'REPO: (.+)', x) if l.strip() != '${{ github.repository }}']
    R.check(not stat, 'every --repo in the workflows and the channels is "$REPO", and REPO is ${{ github.repository }}', str(stat))


# ------------------------------------------------------------------------------------------------ the mutants
COPY = ['scripts/notify_render.py', 'scripts/routine_scope_guard.py', '.github', 'TESTS/fixtures/notify',
        'modules/output/notify-email/manifest.json', 'modules/output/notify-email-connector/manifest.json',
        'modules/output/notify-chat/manifest.json',
        'modules/output/notify-push/manifest.json']


def one_mutant(root, mf):
    """one mutant in a copy of its own -> (caught, the line to print, its name)"""
    m = json.loads(mf.read_text())
    t = Path(tempfile.mkdtemp(prefix='notify-mutant-'))
    try:
        for c in COPY:
            s, d = root / c, t / c
            d.parent.mkdir(parents=True, exist_ok=True)
            (shutil.copytree if s.is_dir() else shutil.copy)(s, d)
        for p in m['patches']:
            f = t / p['file']; s = f.read_text()
            assert s.count(p['old']) == 1, f'{mf.name}: the patch text is not found exactly once in {p["file"]}'
            f.write_text(s.replace(p['old'], p['new'], 1))
        p = subprocess.run([sys.executable, '-B', __file__, '--root', str(t)], capture_output=True, text=True,
                           env=dict(os.environ, NOTIFY_MATRIX_STOP_FIRST='1'))
        why = next((l.strip() for l in p.stdout.splitlines() if l.startswith('  ✗')), '')
        caught = p.returncode != 0 and bool(why)           # a crash names no failed case, so it proves nothing
        return caught, f'  {"✓" if caught else "✗"} mutant {m["name"]} ({m["kind"]}) {"caught: " + why[2:90] if caught else "NOT caught"}', m['name']
    finally:
        shutil.rmtree(t, ignore_errors=True)


def mutants(root):
    """Four side by side: each works in its own copy. Printed in the order of the files."""
    from concurrent.futures import ThreadPoolExecutor
    root = Path(root); left = []
    ms = sorted((HERE / 'mutants').glob('*.json'))
    with ThreadPoolExecutor(4) as ex:
        for caught, line, name in ex.map(lambda mf: one_mutant(root, mf), ms):
            print(line)
            if not caught:
                left.append(name)
    print(f'notify mutants: {len(ms) - len(left)} of {len(ms)} caught')
    return 2 if left or not ms else 0


if __name__ == '__main__':
    a = sys.argv[1:]
    root = a[a.index('--root') + 1] if '--root' in a else DEFAULT_ROOT
    sys.exit(mutants(root) if '--mutants' in a else matrix(root))
