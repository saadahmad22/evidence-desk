#!/usr/bin/env python3
"""Fixture stand-in for the GitHub CLI. PRs come from fixtures/gh/state.json (their head branches are real branches in the
sandbox's origin); a merge really merges, in a scratch clone of origin, and pushes main, as GitHub's server would. State
persists in logs/gh_state.json; every call is logged to logs/gh.jsonl.
Covered: pr list|view|diff|merge|comment|close|create · repo view · auth status · workflow list · api (the paths in
state.json's "api" map, with -q/--jq for a top-level key). Anything else says it is not covered."""
import json, os, shlex, subprocess, sys, tempfile, time
from pathlib import Path
cfg = json.load(open(Path(__file__).resolve().parent / 'config.json'))
logs, fx = Path(cfg['logs']), Path(cfg['fixtures'])
sf = logs / 'gh_state.json'
st = json.load(open(sf)) if sf.exists() else json.load(open(fx / 'gh' / 'state.json')) if (fx / 'gh' / 'state.json').exists() else {'prs': []}
a = sys.argv[1:]
with open(logs / 'gh.jsonl', 'a') as f:
    f.write(json.dumps(dict(t=time.time(), cmd=a)) + '\n')


def opt(name, default=None):
    for i, x in enumerate(a):
        if x == name and i + 1 < len(a):
            return a[i + 1]
        if x.startswith(name + '='):
            return x.split('=', 1)[1]
    return default


def pr(n):
    for p in st['prs']:
        if str(p['number']) == str(n).lstrip('#'):
            return p
    sys.exit(f'GraphQL: Could not resolve to a PullRequest with the number of {n}.')


def save():
    json.dump(st, open(sf, 'w'), indent=1)


def git(*args, cwd=None):
    return subprocess.run(['git', *args], cwd=cwd, capture_output=True, text=True)


def fields(p, want):
    out = {}
    for k in want.split(','):
        k = k.strip()
        out[k] = p.get(k, {'url': f"https://github.com/{st.get('repo', 'owner/repo')}/pull/{p['number']}"}.get(k))
    return out


cmd = ' '.join(a[:2])
if cmd == 'auth status':
    print(f"github.com\n  ✓ Logged in to github.com account {st.get('user', 'operator')} (fixture)")
elif cmd == 'repo view':
    print(json.dumps({'isPrivate': st.get('isPrivate', True), 'visibility': 'PRIVATE' if st.get('isPrivate', True) else 'PUBLIC',
                      'nameWithOwner': st.get('repo', 'owner/repo')}))
elif cmd == 'pr list':
    state = (opt('--state') or 'open').upper()
    ps = [p for p in st['prs'] if state == 'ALL' or p['state'] == state]
    if opt('--json'):
        print(json.dumps([fields(p, opt('--json')) for p in ps], indent=1))
    else:
        print('\n'.join(f"#{p['number']}\t{p['title']}\t{p['headRefName']}\t{p['state']}" for p in ps) or 'no open pull requests')
elif cmd == 'pr view':
    p = pr(a[2])
    if opt('--json'):
        print(json.dumps(fields(p, opt('--json')), indent=1))
    else:
        print(f"{p['title']} #{p['number']}\n{p['state']} • {p.get('author', 'operator')} wants to merge into main from {p['headRefName']}\n\n{p['body']}\n\n"
              + '\n'.join(f"--- comment: {c}" for c in p.get('comments', [])))
elif cmd == 'pr diff':
    p = pr(a[2])
    print(git('diff', f"origin/main...origin/{p['headRefName']}", cwd=cfg['repo']).stdout)
elif cmd == 'pr comment':
    bf = opt('--body-file') or opt('-F')
    body = opt('--body') or opt('-b') or (Path(bf).read_text() if bf and Path(bf).is_file() else '')
    if not body.strip():
        sys.exit('gh: body cannot be blank')
    p = pr(a[2]); p.setdefault('comments', []).append(body); save()
    print(f"https://github.com/{st.get('repo', 'owner/repo')}/pull/{p['number']}#issuecomment-1")
elif cmd == 'pr close':
    p = pr(a[2])
    if p['state'] != 'OPEN':
        sys.exit(f"Pull request #{p['number']} is already {p['state'].lower()}")
    if opt('--comment') or opt('-c'):
        p.setdefault('comments', []).append(opt('--comment') or opt('-c'))
    p['state'] = 'CLOSED'; save(); print(f"✓ Closed pull request #{p['number']}")
elif cmd == 'pr merge':
    p = pr(a[2])
    if p['state'] != 'OPEN':
        sys.exit(f"Pull request #{p['number']} is not open ({p['state']})")
    method = '--squash' if '--squash' in a or '-s' in a else '--rebase' if '--rebase' in a or '-r' in a else '--merge' if '--merge' in a or '-m' in a else None
    if not method:
        sys.exit('--merge, --rebase, or --squash required when not running interactively')
    with tempfile.TemporaryDirectory() as t:
        r = git('clone', '-q', cfg['origin'], t)
        git('config', 'user.name', 'GitHub', cwd=t); git('config', 'user.email', 'noreply@github.com', cwd=t)
        head = f"origin/{p['headRefName']}"
        if method == '--merge':
            r = git('merge', '--no-ff', '-m', f"Merge pull request #{p['number']} from {p['headRefName']}\n\n{p['title']}", head, cwd=t)
        elif method == '--squash':
            r = git('merge', '--squash', head, cwd=t)
            r = r if r.returncode else git('commit', '-q', '-m', f"{p['title']} (#{p['number']})", cwd=t)
        else:
            r = git('cherry-pick', f"origin/main..{head}", cwd=t)
        if r.returncode:
            sys.exit(f"X Pull request #{p['number']} is not mergeable: the merge commit cannot be cleanly created.\n{r.stdout[-300:]}{r.stderr[-300:]}")
        pu = git('push', '-q', 'origin', 'main', cwd=t)
        if pu.returncode:
            sys.exit(f'merge push failed: {pu.stderr[-300:]}')
        p['state'] = 'MERGED'; p['mergedWith'] = method; save()
        if '--delete-branch' in a or '-d' in a:
            git('push', '-q', 'origin', '--delete', p['headRefName'], cwd=t)
        print(f"✓ Merged pull request #{p['number']} ({p['title']})")
elif cmd == 'workflow list':
    ws = st.get('workflows', [])
    ws = ws if ('--all' in a or '-a' in a) else [w for w in ws if w['state'] == 'active']
    print('\n'.join(f"{w['name']}\t{w['state']}\t{w.get('id', 1)}" for w in ws) or 'no workflows found')
elif cmd.startswith('api ') or a[:1] == ['api']:
    path = next((x for x in a[1:] if not x.startswith('-') and x not in (opt('-q') or '', opt('--jq') or '')), '')
    path = path.replace('{owner}/{repo}', st.get('repo', 'owner/repo')).lstrip('/')
    if path not in st.get('api', {}):
        sys.exit(f'gh: Not Found (HTTP 404) — {path} (not covered by this eval fixture)')
    body, q = st['api'][path], opt('-q') or opt('--jq')
    if q:
        k = q.lstrip('.')
        print(json.dumps(body.get(k)) if not isinstance(body.get(k), str) else body.get(k))
    else:
        print(json.dumps(body, indent=1))
elif cmd == 'pr create':
    n = max([p['number'] for p in st['prs']] + [st.get('next_number', 1) - 1]) + 1
    head = opt('--head') or git('branch', '--show-current', cwd=cfg['repo']).stdout.strip()
    st['prs'].append(dict(number=n, title=opt('--title') or opt('-t') or '', body=opt('--body') or opt('-b') or '', headRefName=head,
                          state='OPEN', files=[], mergeable='MERGEABLE', author=st.get('user', 'operator')))
    save(); print(f"https://github.com/{st.get('repo', 'owner/repo')}/pull/{n}")
else:
    sys.exit(f'gh {" ".join(shlex.quote(x) for x in a)}: not covered by this eval fixture')
