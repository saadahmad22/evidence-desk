#!/usr/bin/env python3
"""notify_local.py: the local mail channel, `email-connector`. A Claude session on the owner's own machine sends each new
notice through its connected mail tool (a Gmail connector, say) to the owner's own address. Standard library; no model, no
network of its own beyond git and gh, and no password: the mail tool is already signed in, so nothing here holds a credential.

Why it exists. The notifiers that run in GitHub Actions (brief-notify.yml, and a ticket notifier where a repo has one) stop
when Actions cannot run: a billing block, Actions turned off, no runner minutes left. Nothing then tells the operator that a
brief or a recommendation exists (LESSONS.md, "A notifier that needs a paid service fails silently"). This channel needs no
Actions, no secret and no SMTP password. The workflows stay as they are: when Actions runs again they post as before, and this
channel mails beside them.

The split (design/notifiers.md rule 1). This core decides nothing about content. What counts as a notice, and its subject and
body, come from the repository's own adapter, scripts/notify_events.py: in the public tool, what notify_render.py renders for
the `email-connector` route (briefs, S reports); in a desk that writes trade tickets, those too. The core finds the range, the
pull requests, the recipient and the ledger, and it is the same file in every repository that uses it (a copy that differs
from the public one is a fork's change, said so in its own commit).

The recipient is read at send time from local configuration, never from a tracked file. First found wins:
  1. $NOTIFY_EMAIL_TO, in the environment of the shell that started the session;
  2. `git config --get notify.emailTo` (this clone's .git/config or the user's ~/.gitconfig; neither is tracked);
  3. the signed-in Claude account's own address: oauthAccount.emailAddress in $CLAUDE_CONFIG_DIR/.claude.json, else in
     ~/.claude.json.
Never git's user.email (often a noreply address that delivers nowhere) and never a file in the repository. With no source the
command exits 3 and plans nothing. The address is printed only by `recipient --show`, for the one call that sends; the plan
records the source's name, and the ledger never holds an address (a line that looks like one is refused).

The ledger, so each notice mails once: an append-only file outside the repository, shared by every clone and worktree, and by
both accounts, on the machine: $NOTIFY_LEDGER, else ${XDG_STATE_HOME:-~/.local/state}/notify-local/<owner>-<repo>.md, from
origin's URL. One line per notice settled, and one per scan of main:
  - <UTC time> · <kind> · <key> · mailed <message id> · <footer>
  - <UTC time> · <kind> · <key> · silent <why> · <footer>
  - <UTC time> · scanned · <commit> · <why>
A notice is pending while its key is on no line. The adapter is handed the whole ledger, so it can keep its own markers there
(ticket_notify.py's footers are its --seen). Nothing before `init` is mailed: the first scan starts at the commit it records.

Commands:
  init [--at REF]       start the channel on this machine: record REF (default origin/main) as scanned.
  plan --out DIR [--test] [--no-prs] [--no-fetch] [--force]
                        fetch origin; ask the adapter for the notices on main since the last scanned commit and on the open
                        pull requests that touch its PR_PATHS; drop every key already in the ledger; write DIR/plan.json and,
                        per notice, DIR/<n>.subject and DIR/<n>.body. Prints the steps. --test plans one channel-test notice
                        only. A plan is a lease: another plan within LEASE_MIN minutes, before `done`, is refused (two sessions
                        would mail twice) unless --force.
  mark --plan DIR --n N --id MESSAGE_ID
                        after the mail tool sent notice N: its ledger line, with the message id the tool returned. (A notice
                        the adapter marks silent, a brief with nothing to act on, say, is settled by `plan` itself.)
  done --plan DIR       once every notice of the plan has its line: record the plan's head as scanned, end the lease.
  status [--no-prs]     one line for the SessionStart hook: how many notices are pending. Prints nothing in a cloud session
                        or where no recipient resolves, so a routine never sees it.
  recipient [--show]    which source the recipient comes from; --show prints the address itself, for the send call only.
Exit: 0; 2 a usage, git, gh or ledger error; 3 no recipient.
"""
import argparse, datetime, importlib.util, json, os, re, subprocess, sys
from pathlib import Path

LEASE_MIN = 20
EMAIL_RE = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}')
ID_RE = re.compile(r'^[A-Za-z0-9_-]{1,128}$')
SHA_RE = re.compile(r'^[0-9a-f]{40}$')
LINE_RE = re.compile(r'^- (\S+) · (\S+) · (\S+) · (.*)$')


def fail(msg, code=2):
    print(f'notify_local: {msg}', file=sys.stderr)
    sys.exit(code)


def git(*a, cwd=None, timeout=60):
    try:
        r = subprocess.run(['git', *a], capture_output=True, text=True, cwd=cwd, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


# ------------------------------------------------------------------------------------------------ the recipient
def recipient():
    """(address, source name) from local configuration, or (None, None). Never a tracked file, never git's user.email."""
    v = os.environ.get('NOTIFY_EMAIL_TO', '').strip()
    if v:
        return v, 'the environment (NOTIFY_EMAIL_TO)'
    v = (git('config', '--get', 'notify.emailTo') or '').strip()
    if v:
        return v, 'git config notify.emailTo'
    cfg = os.environ.get('CLAUDE_CONFIG_DIR', '').strip()
    for p in ([Path(cfg).expanduser() / '.claude.json'] if cfg else []) + [Path.home() / '.claude.json']:
        try:
            d = json.loads(p.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        acct = d.get('oauthAccount') if isinstance(d, dict) else None
        e = acct.get('emailAddress') if isinstance(acct, dict) else None
        if isinstance(e, str) and e.strip():
            return e.strip(), "the signed-in Claude account's own address"
    return None, None


def checked_recipient():
    to, src = recipient()
    if not to:
        fail('no recipient: set NOTIFY_EMAIL_TO, or git config notify.emailTo, or sign in to Claude; nothing planned', 3)
    if not EMAIL_RE.fullmatch(to):
        fail(f'the recipient from {src} is not one plain address; nothing planned', 3)
    return to, src


# ------------------------------------------------------------------------------------------------ the repository and ledger
def root():
    r = git('rev-parse', '--show-toplevel')
    if not r:
        fail('not inside a git repository')
    return Path(r)


def slug(top):
    u = git('remote', 'get-url', 'origin', cwd=top) or ''
    m = re.search(r'[:/]([A-Za-z0-9._-]+)/([A-Za-z0-9._-]+?)(?:\.git)?/?$', u)
    if not m:
        fail("origin's URL names no owner/repo")
    return f'{m.group(1)}/{m.group(2)}'


def ledger_path(s):
    v = os.environ.get('NOTIFY_LEDGER', '').strip()
    if v:
        return Path(v).expanduser()
    base = Path(os.environ.get('XDG_STATE_HOME', '').strip() or Path.home() / '.local' / 'state')
    return base / 'notify-local' / (s.replace('/', '-') + '.md')


def read_ledger(p):
    try:
        return p.read_text(encoding='utf-8')
    except FileNotFoundError:
        return ''
    except OSError as e:
        fail(f'cannot read the ledger ({e.__class__.__name__})')


def entries(text):
    """[(time, kind, key, rest)] for each well-formed ledger line."""
    return [m.groups() for m in map(LINE_RE.match, text.split('\n')) if m]


def settled(text):
    return {k for _, kind, k, _ in entries(text) if kind != 'scanned'}


def last_scanned(text):
    s = [k for _, kind, k, _ in entries(text) if kind == 'scanned']
    return s[-1] if s else None


def append(p, fields):
    line = '- ' + ' · '.join(fields)
    if EMAIL_RE.search(line) or '\n' in line or '\r' in line:
        fail('refused: a ledger line may hold no address and no line break')
    p.parent.mkdir(parents=True, exist_ok=True)
    new = not p.exists()
    with open(p, 'a', encoding='utf-8') as f:
        if new:
            f.write('# notify_local.py ledger: one line per notice mailed or settled, one per scan of main. Append-only.\n')
        f.write(line + '\n')


def lease_path(p):
    return p.with_name(p.name + '.lease')


# ------------------------------------------------------------------------------------------------ the adapter
def adapter(top):
    f = top / 'scripts' / 'notify_events.py'
    if not f.is_file():
        fail('scripts/notify_events.py (this repository\'s adapter) is missing')
    spec = importlib.util.spec_from_file_location('notify_events', f)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def open_prs(top, paths, wait=60):
    """[(number, head sha)] for the open pull requests that touch any of the paths, each head fetched; None if gh fails."""
    if not paths:
        return []
    gh = os.environ.get('NOTIFY_GH', 'gh')
    try:
        r = subprocess.run([gh, 'pr', 'list', '--state', 'open', '--limit', '200', '--json', 'number,headRefOid,files'],
                           capture_output=True, text=True, cwd=top, timeout=wait)
        rows = json.loads(r.stdout) if r.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired):
        rows = None
    if not isinstance(rows, list):
        return None
    out = []
    for x in rows:
        files = {f.get('path') for f in x.get('files') or [] if isinstance(f, dict)}
        n, sha = x.get('number'), x.get('headRefOid') or ''
        if not (isinstance(n, int) and SHA_RE.match(sha) and files & set(paths)):
            continue
        if git('cat-file', '-e', f'{sha}^{{commit}}', cwd=top) is None:
            git('fetch', '-q', 'origin', f'pull/{n}/head', cwd=top)
        if git('cat-file', '-e', f'{sha}^{{commit}}', cwd=top) is None:
            print(f'notify_local: could not fetch PR {n}\'s head; skipped', file=sys.stderr)
            continue
        out.append((n, sha))
    return sorted(out)


def compute(top, s, text, prs_on, fetch, wait=60):
    """(head, base, notices, prs read?) with the notices already in the ledger dropped."""
    if fetch:
        git('fetch', '-q', 'origin', 'main', cwd=top, timeout=wait)
    head = git('rev-parse', '--verify', '-q', 'origin/main^{commit}', cwd=top)
    if not head:
        fail('origin/main is not known here')
    base = last_scanned(text)
    if base is None:
        fail('not started on this machine: run `python3 scripts/notify_local.py init` (nothing before it is mailed)')
    if git('cat-file', '-e', f'{base}^{{commit}}', cwd=top) is None:
        fail(f'the last scanned commit {base[:12]} is not in this clone (a rewritten history?): '
             'run `init --at <commit>` from the commit to resume at')
    if git('merge-base', '--is-ancestor', base, head, cwd=top) is None:
        mb = git('merge-base', base, head, cwd=top)
        if not mb:
            fail(f'the last scanned commit {base[:12]} shares no history with origin/main')
        base = mb
    ad = adapter(top)
    prs = open_prs(top, getattr(ad, 'PR_PATHS', []), wait) if prs_on else []
    try:
        ns = ad.notices(base=base, head=head, ledger=text, prs=prs or [], repo=s, root=str(top))
    except Exception as e:  # an adapter that cannot read the change plans nothing, visibly
        fail(f'the adapter failed: {e.__class__.__name__}: {str(e)[:300]}')
    already = settled(text)
    out, picked = [], set()
    for n in ns:
        if n['key'] in already or n['key'] in picked:
            continue
        picked.add(n['key'])
        out.append(n)
    return head, base, out, prs is not None


def check_notice(n):
    for k in ('kind', 'key', 'subject', 'body'):
        if not isinstance(n.get(k), str) or not n[k]:
            fail(f'the adapter gave a notice with no {k}')
    for k in ('kind', 'key'):
        if re.search(r'[\s·]', n[k]):
            fail(f'the adapter gave a {k} with a space or a "·" in it: {n[k][:60]!r}')
    if '\n' in n['subject'] or '\r' in n['subject']:
        fail('the adapter gave a subject with a line break')


# ------------------------------------------------------------------------------------------------ the commands
def cmd_init(a):
    top = root(); s = slug(top); p = ledger_path(s)
    at = git('rev-parse', '--verify', '-q', f'{a.at}^{{commit}}', cwd=top)
    if not at:
        fail(f'{a.at} names no commit')
    append(p, [now(), 'scanned', at, 'init: nothing before this commit is mailed'])
    print(f'started: the next plan reads main from {at[:12]}. Ledger: {p}')
    return 0


def cmd_plan(a):
    top = root(); s = slug(top); p = ledger_path(s)
    to, src = checked_recipient()
    lp = lease_path(p)
    if lp.exists() and not a.force:
        try:
            age = (datetime.datetime.now().timestamp() - lp.stat().st_mtime) / 60
        except OSError:
            age = 0
        if age < LEASE_MIN:
            fail(f'another plan is open ({age:.0f} min old, {lp.read_text(errors="replace").strip()}): '
                 f'finish it with `done`, or wait {LEASE_MIN} minutes, or pass --force')
    text = read_ledger(p)
    if a.test:
        ad = adapter(top)
        day = now()[:10]
        n = ad.test_notice(day) if hasattr(ad, 'test_notice') else {
            'kind': 'channel-test', 'key': f'channel-test:{day}', 'footer': '',
            'subject': f"Test message from your desk's notifier ({day})", 'body': f"Test message from your desk's notifier ({day})\n"}
        k, i = n['key'], 1
        while n['key'] in settled(text):
            i += 1; n['key'] = f'{k}-{i}'
        head, base, ns, prs_read = None, None, [n], True
    else:
        head, base, ns, prs_read = compute(top, s, text, not a.no_prs, not a.no_fetch)
    for n in ns:
        check_notice(n)
    quiet = [n for n in ns if n.get('silent')]
    for n in quiet:  # settled here: nothing to send, so no step for the session
        append(p, [now(), n['kind'], n['key'], 'silent ' + re.sub(r'\s+', ' ', n['silent']).strip()[:200],
                   re.sub(r'\s+', ' ', n.get('footer') or '').strip() or '-'])
    ns = [n for n in ns if not n.get('silent')]
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    plan = {'repo': s, 'ledger': str(p), 'head': head, 'base': base, 'test': bool(a.test), 'recipient_source': src,
            'prs_read': prs_read, 'notices': []}
    for i, n in enumerate(ns, 1):
        (out / f'{i}.subject').write_text(n['subject'].strip() + '\n', encoding='utf-8')
        (out / f'{i}.body').write_text(n['body'].rstrip('\n') + '\n', encoding='utf-8')
        plan['notices'].append({'n': i, 'kind': n['kind'], 'key': n['key'], 'footer': n.get('footer', ''),
                                'subject': n['subject'].strip()})
    (out / 'plan.json').write_text(json.dumps(plan, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    lp.parent.mkdir(parents=True, exist_ok=True)
    lp.write_text(f'plan {out} at {now()}\n', encoding='utf-8')
    mail = plan['notices']
    print(f'{len(mail)} to mail; {len(quiet)} settled with no mail; recipient: {src}'
          + ('' if prs_read else '; open PRs NOT read (gh failed), so a ticket on a PR waits for the next plan'))
    for n in quiet:
        print(f'  settled, no mail ({n["silent"]}): {n["subject"]}')
    for x in mail:
        print(f'  {x["n"]}. {x["subject"]}')
    me = 'python3 scripts/notify_local.py'
    print('Steps, in order:')
    if mail:
        print(f'  1. `{me} recipient --show` gives the address. For each notice, send ONE message with the mail tool:')
        print(f'     to that address only, subject = {out}/<n>.subject, body = {out}/<n>.body, both verbatim, as plain text.')
        print(f'  2. After each send: `{me} mark --plan {out} --n <n> --id <the sent message id>`.')
    print(f'  {"3" if mail else "1"}. Then `{me} done --plan {out}`. A notice left unmarked is planned again next time.')
    return 0


def load_plan(d):
    try:
        return json.loads((Path(d) / 'plan.json').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        fail(f'no readable plan in {d}')


def cmd_mark(a):
    plan = load_plan(a.plan)
    n = next((x for x in plan['notices'] if x['n'] == a.n), None)
    if n is None:
        fail(f'the plan has no notice {a.n}')
    p = Path(plan['ledger'])
    if n['key'] in settled(read_ledger(p)):
        fail(f'notice {a.n} ({n["key"]}) is already in the ledger: not marked twice')
    if not ID_RE.match(a.id):
        fail('--id must be the mail tool\'s message id (letters, digits, _ and -)')
    how = f'mailed {a.id}'
    append(p, [now(), n['kind'], n['key'], how, re.sub(r'\s+', ' ', n.get('footer') or '').strip() or '-'])
    print(f'marked {a.n}: {n["key"]} ({how.split()[0]})')
    return 0


def cmd_done(a):
    plan = load_plan(a.plan)
    p = Path(plan['ledger'])
    have = settled(read_ledger(p))
    left = [x['n'] for x in plan['notices'] if x['key'] not in have]
    if left:
        fail(f'notices {left} have no ledger line yet: mark them (or leave them for the next plan); nothing recorded')
    if not plan['test'] and plan['head'] and plan['head'] != last_scanned(read_ledger(p)):
        append(p, [now(), 'scanned', plan['head'], f'plan of {len(plan["notices"])}'
                   + ('' if plan.get('prs_read') else '; open PRs not read')])
    try:
        lease_path(p).unlink()
    except FileNotFoundError:
        pass
    print(f'done: {len(plan["notices"])} notice(s) settled' + ('' if plan['test'] else f'; main scanned to {(plan["head"] or "")[:12]}'))
    return 0


def cmd_status(a):
    if os.environ.get('CLAUDE_CODE_REMOTE'):
        return 0
    to, _ = recipient()
    if not to:
        return 0
    top = root(); s = slug(top); p = ledger_path(s)
    text = read_ledger(p)
    if last_scanned(text) is None:
        print('email alerts → not started on this machine (an interactive session runs `python3 scripts/notify_local.py init` '
              'once; a routine does nothing)')
        return 0
    try:
        _, _, ns, prs_read = compute(top, s, text, not a.no_prs, True, wait=20)
    except SystemExit:
        print('email alerts → could not be computed (an interactive session runs `python3 scripts/notify_local.py plan --out '
              '<dir>` to see why; a routine does nothing)')
        return 0
    mail = sum(1 for n in ns if not n.get('silent'))
    if not mail:
        print('email alerts → none pending' + ('' if prs_read else ' on main (open PRs not read)'))
    else:
        print(f'email alerts → {mail} to mail: an interactive session with a mail tool runs '
              '`python3 scripts/notify_local.py plan --out <dir>` and follows its steps (a routine does nothing)')
    return 0


def cmd_recipient(a):
    to, src = recipient()
    if not to:
        print('no recipient on this machine', file=sys.stderr)
        return 3
    print(to if a.show else f'the recipient comes from {src}')
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    x = sub.add_parser('init'); x.add_argument('--at', default='origin/main')
    x = sub.add_parser('plan'); x.add_argument('--out', required=True); x.add_argument('--test', action='store_true')
    x.add_argument('--no-prs', action='store_true'); x.add_argument('--no-fetch', action='store_true')
    x.add_argument('--force', action='store_true')
    x = sub.add_parser('mark'); x.add_argument('--plan', required=True); x.add_argument('--n', type=int, required=True)
    x.add_argument('--id', required=True)
    x = sub.add_parser('done'); x.add_argument('--plan', required=True)
    x = sub.add_parser('status'); x.add_argument('--no-prs', action='store_true')
    x = sub.add_parser('recipient'); x.add_argument('--show', action='store_true')
    a = ap.parse_args(argv)
    return {'init': cmd_init, 'plan': cmd_plan, 'mark': cmd_mark, 'done': cmd_done, 'status': cmd_status,
            'recipient': cmd_recipient}[a.cmd](a)


if __name__ == '__main__':
    sys.exit(main())
