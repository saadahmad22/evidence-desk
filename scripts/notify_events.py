#!/usr/bin/env python3
"""notify_events.py (this tool's adapter): what the local mail channel, scripts/notify_local.py, mails. Standard library.

The events are notify_render.py's own: a new weekly brief (DIGEST/<date>.md) and a new S report (TESTS/RUN_S-<date>.md, never
its -read file), each added on main. For each, notify_render.py renders the `email-connector` route from RUNNERS/notify.json,
as it stood at the scanned commit, at that route's mode (`summary` by default; `full` only with full_ack), and the route's
title and body are the mail's subject and body, verbatim. So the mail obeys the same five rules as every other channel
(design/notifiers.md §2): a summary holds only typed fields, a brief that does not parse is link-only, nothing falls back to
full. An event notify.json does not route to `email-connector` is settled with no mail, and its ledger line says so.
No pull requests are read (PR_PATHS is empty): briefs and S reports land on main.
A fork that writes other notices (trade tickets, say) replaces this file with its own; the core does not change.
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path

PR_PATHS = []
PATHS = {'brief': re.compile(r'^DIGEST/(\d{4}-\d{2}-\d{2})(?:-\d+)?\.md$'), 's-report': re.compile(r'^TESTS/RUN_S-(\d{4}-\d{2}-\d{2})\.md$')}
ROUTE = 'email-connector'


def git(root, *a, ok=False):
    r = subprocess.run(['git', *a], capture_output=True, text=True, cwd=root)
    if r.returncode != 0:
        if ok:
            return None
        raise RuntimeError(f'git {" ".join(a[:3])} failed: {r.stderr.strip()[:200]}')
    return r.stdout


def render(root, head, event, path, repo, date):
    """(mode, title, body) of the email-connector route, or None when notify.json routes this event elsewhere."""
    with tempfile.TemporaryDirectory(prefix='notify-events-') as t:
        tp = Path(t)
        (tp / path).parent.mkdir(parents=True, exist_ok=True)
        (tp / path).write_text(git(root, 'show', f'{head}:{path}'), encoding='utf-8')
        cfg = git(root, 'show', f'{head}:RUNNERS/notify.json', ok=True)
        if cfg is not None:
            (tp / 'RUNNERS').mkdir(exist_ok=True)
            (tp / 'RUNNERS/notify.json').write_text(cfg, encoding='utf-8')
        out = tp / 'out'
        r = subprocess.run([sys.executable, str(Path(root) / 'scripts' / 'notify_render.py'), '--event', event, '--file', path,
                            '--repo', repo, '--sha', head, '--date', date, '--config', 'RUNNERS/notify.json', '--out', str(out)],
                           capture_output=True, text=True, cwd=t, env={k: v for k, v in os.environ.items() if k != 'GITHUB_REPOSITORY'})
        if r.returncode != 0:
            raise RuntimeError(f'notify_render.py failed ({r.returncode}): {r.stderr.strip()[:200]}')
        if ROUTE not in (out / 'routes').read_text().split():
            return None
        return ((out / f'{ROUTE}.mode').read_text().strip(), (out / f'{ROUTE}.title').read_text().strip(),
                (out / f'{ROUTE}.body').read_text(encoding='utf-8'))


def notices(base, head, ledger, prs, repo, root):
    added = git(root, 'diff', '--name-only', '--diff-filter=A', base, head, '--', 'DIGEST/', 'TESTS/')
    ns = []
    for path in sorted(added.splitlines()):
        event = next((e for e, rx in PATHS.items() if rx.match(path)), None)
        if event is None:
            continue
        date = PATHS[event].match(path).group(1)
        got = render(root, head, event, path, repo, date)
        blob = (git(root, 'rev-parse', f'{head}:{path}') or '').strip()[:12]
        if got is None:
            ns.append({'kind': event, 'key': f'{event}:{path}', 'footer': f'blob:{blob}', 'subject': f'{event} {date}',
                       'body': '-', 'silent': f'RUNNERS/notify.json routes no {ROUTE} for {event}'})
            continue
        mode, title, body = got
        ns.append({'kind': event, 'key': f'{event}:{path}', 'footer': f'blob:{blob} mode:{mode}', 'subject': title, 'body': body})
    return ns


def test_notice(day):
    line = f"Test message from your desk's notifier ({day})"   # notify_render.py's channel-test body, word for word
    return {'kind': 'channel-test', 'key': f'channel-test:{day}', 'footer': '', 'subject': line, 'body': line + '\n'}
