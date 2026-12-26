#!/usr/bin/env python3
"""notify_render.py: the one notifier renderer (DESIGN.md §1.4; design/notifiers.md §2-§3, §6). Standard library, no model.

It reads the event's file and RUNNERS/notify.json, and writes one body per route into --out. A channel step then reads
only its own route's files from --out: it never reads the brief, and this script holds no egress host (rule 1).

Usage:
  python3 scripts/notify_render.py --event brief|s-report|scope-violation|channel-test [--file <path>]
          --repo <owner/name> --sha <commit> [--date YYYY-MM-DD] [--mention <handle>] [--config RUNNERS/notify.json]
          --out <dir>
Writes, for each route (a channel, or chat-webhook-<preset>):
  <route>.body   the body at the route's mode       <route>.mode  link-only | summary | full
  <route>.link   the link-only body (a channel's fallback when its own ceiling is lower)
  <route>.title  the title (the issue's, the email's subject)    <route>.click  the link alone (the push service's click)
  routes         one route per line; full_ack: present only when notify.json has a full_ack date
Exit 0 whatever the brief holds (a parse failure is link-only, rule 3); 2 on a usage error, or a --repo that is not the
repository the workflow runs in (no notifier can target another repository: GITHUB_REPOSITORY, when set, must equal it).

The rules it keeps (design/notifiers.md §2):
  2. A summary is built from typed fields: integers, ISO dates, routine letters and fixed words, each parsed from a known
     place in the format (RUNNERS/routine_B.md § The file). No string from the brief is copied into a summary or a
     link-only body. The issue title in summary and link-only is the template, never the brief's heading.
  3. Fail closed. A field that does not parse drops its line; a brief that does not parse at all, or a mode that is
     missing or unknown, gives link-only. Nothing falls back to full.
  4. A route's mode is the lower of the operator's setting and the channel's ceiling; full also needs full_ack.
"""
import json, os, re, sys
from pathlib import Path

MODES = ['link-only', 'summary', 'full']                     # in order: a lower index says less
EVENTS = ('brief', 's-report', 'scope-violation', 'channel-test')
# Each channel's ceiling: the max_mode its manifest declares (modules/output/notify-*/manifest.json). harness-selftest.sh
# checks this table against the manifests, so the two cannot drift. `email-connector` is the local mail channel: a Claude
# session on the operator's machine sends the route's body through its connected mail tool (scripts/notify_local.py).
CEILING = {'github-issue': 'full', 'email-smtp': 'full', 'email-connector': 'full', 'chat-webhook': 'summary', 'push': 'link-only'}
PUSH_SELF_HOSTED_CEILING = 'summary'                          # only with "server": "self-hosted"; the sender checks the token
FULL_NEEDS_ACK = {'github-issue', 'email-smtp', 'email-connector'}
PRESETS = ('slack', 'discord')
ENTRY_FIELDS = {'channel', 'preset', 'mode', 'events', 'server'}  # choices only: notify.json holds no destination
TOP_FIELDS = {'channels', 'full_ack', 'verified', '_comment'}
WARN_REFUSED = 'Warning: RUNNERS/notify.json was refused (unreadable, or a key outside the choices); this issue is link-only.'
WARN_EMPTY = 'Warning: RUNNERS/notify.json routes this event to no usable channel; this issue is link-only.'
DEFAULT = [{'channel': 'github-issue', 'mode': 'summary', 'events': list(EVENTS)}]
LIMIT = {'github-issue': 60000}                               # bytes of the brief in a full body (today's cap)
DATE = r'\d{4}-\d{2}-\d{2}'
REPO_RE = re.compile(r'^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})/[A-Za-z0-9._-]{1,100}$')
SHA_RE = re.compile(r'^[0-9a-f]{7,40}$')
MENTION_RE = re.compile(r'^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})(?:/[A-Za-z0-9._-]+)?$')
PATHS = {'brief': re.compile(rf'^DIGEST/({DATE})(?:-\d+)?\.md$'), 's-report': re.compile(rf'^TESTS/RUN_S-({DATE})\.md$')}
RESTORE = [
    '**Restore** (keeps history): `git revert --no-commit <sha>`, then re-add only the routine\'s own output with',
    '`git show <sha>:<path> > <path> && git add <path>` (a file only written is not staged), check',
    '`git diff --cached --name-status <sha>^` shows only that file, commit, push.',
    'The revert touches decision files when the bad commit did, so the push is a human\'s, the operator present.',
    'From your own terminal: `LANE2_OK=1 git push origin main` — nothing after it: interactive zsh passes `# lane2-ok`',
    'to git as two refspecs. The `# lane2-ok` comment is only for a Claude session, whose hook reads it:',
    '`LANE2_OK=1 git push origin main # lane2-ok`.',
]


def lower(a, b):
    return MODES[min(MODES.index(a), MODES.index(b))]


# ------------------------------------------------------------------------------------------------ the routes
def routes(cfg_path, event):
    """[(route_id, channel, preset, mode, server)] for this event. A notify.json that cannot be read, or that holds a key
    outside the choices (a destination, say), gives the issue alone at link-only: fail closed, never silent."""
    if not cfg_path or not Path(cfg_path).is_file():
        cfg = {}
    else:
        try:
            cfg = json.loads(Path(cfg_path).read_text(encoding='utf-8'))
            if not isinstance(cfg, dict) or set(cfg) - TOP_FIELDS:
                raise ValueError('a key outside the choices')
            for c in cfg.get('channels') or []:
                if not isinstance(c, dict) or set(c) - ENTRY_FIELDS:
                    raise ValueError('an entry holds a key outside the choices (a destination?)')
        except (ValueError, OSError) as e:
            print(f'notify.json refused ({e.__class__.__name__}): the issue alone, link-only', file=sys.stderr)
            return [('github-issue', 'github-issue', None, 'link-only', None)], False, WARN_REFUSED
    ack = bool(cfg.get('full_ack'))
    chans = cfg.get('channels')
    if not isinstance(chans, list) or not chans:
        chans = DEFAULT
    out = []
    for c in chans:
        ch, preset = c.get('channel'), c.get('preset')
        if ch not in CEILING:
            print(f'unknown channel {ch!r}: skipped', file=sys.stderr); continue
        evs = c.get('events')
        if not isinstance(evs, list) or event not in evs:
            continue
        if ch == 'chat-webhook':
            if preset not in PRESETS:
                print(f'chat-webhook preset {preset!r} unknown: skipped', file=sys.stderr); continue
            rid = f'chat-webhook-{preset}'
        else:
            rid = ch
        mode = c.get('mode') if c.get('mode') in MODES else 'link-only'
        ceiling = CEILING[ch]
        if ch == 'push' and c.get('server') == 'self-hosted':
            ceiling = PUSH_SELF_HOSTED_CEILING
        mode = lower(mode, ceiling)
        if mode == 'full' and not (ack and ch in FULL_NEEDS_ACK):
            mode = 'summary'
        if rid not in [r[0] for r in out]:
            out.append((rid, ch, preset, mode, c.get('server')))
    if not out:   # a file that routes this event nowhere usable: fail closed to the issue, said in its body (rule 3)
        print('notify.json routes this event to no usable channel: the issue alone, link-only', file=sys.stderr)
        return [('github-issue', 'github-issue', None, 'link-only', None)], False, WARN_EMPTY
    return out, ack, None


# ------------------------------------------------------------------------------------------------ the parsers
def sections(text):
    """{'## heading text': [lines]} for the brief's ## sections."""
    out, cur = {}, None
    for line in text.split('\n'):
        if line.startswith('## '):
            cur = line[3:].strip(); out[cur] = []
        elif cur is not None:
            out[cur].append(line)
    return out


def find(secs, name):
    for k, v in secs.items():
        if k.lower().startswith(name.lower()):
            return v
    return None


def parse_brief(text):
    """The typed fields of RUNNERS/routine_B.md § The file, or None when line 2 (the count) is not there."""
    lines = text.split('\n')
    if not lines or not lines[0].startswith('# '):
        return None
    rest = [l for l in lines[1:] if l.strip()]
    if not rest:
        return None
    m = re.match(r'^\*\*(\d{1,3}) things? needs? you this week\.\*\*', rest[0].strip())
    if m:
        need = int(m.group(1))
    elif re.match(r'^\*\*Nothing needs you this week\.\*\*', rest[0].strip()):
        need = 0
    else:
        return None
    secs, f = sections(text), {'need': need}
    do = find(secs, 'Do this week')
    if do is not None:
        dates = [d.group(1) for l in do if l.startswith('### ')
                 for d in [re.search(rf' — by ({DATE})\s*$', l)] if d]
        f['deadline'] = min(dates) if dates else 'none'
    dec = find(secs, 'Decisions waiting on you')
    if dec is not None:
        f['decisions'] = sum(1 for l in dec if l.startswith('### '))
    desk = find(secs, 'Desk tasks')
    if desk is not None:
        f['desk'] = sum(1 for l in desk if l.startswith('### ') or l.startswith('- '))
    ran = find(secs, 'Did the system run')
    if ran is not None:
        rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in ran if l.strip().startswith('|')]
        if rows:
            head = [h.lower() for h in rows[0]]
            if 'routine' in head and 'landed' in head and 'usable' in head:
                ir, il, iu = head.index('routine'), head.index('landed'), head.index('usable')
                st, low = {}, []
                for r in rows[1:]:
                    if len(r) != len(head) or set(''.join(r)) <= set('-: '):
                        continue
                    letter = r[ir].strip('` *')
                    if letter not in 'WXDMQ' or len(letter) != 1:
                        continue
                    landed = r[il].lower(); usable = r[iu].lower()
                    if re.match(r'^(✗|(no|missing|false)\b)', landed): s = 'missing'
                    elif re.match(r'^(✓|(yes|landed|true)\b)', landed):
                        s = 'ok' if re.match(r'^(✓|(yes|true)\b)', usable) else \
                            'unusable' if re.match(r'^(✗|(no|false)\b)', usable) else '?'
                    else: s = '?'
                    prev = st.get(letter)
                    rank = ['ok', '?', 'unusable', 'missing']
                    st[letter] = s if prev is None or rank.index(s) > rank.index(prev) else prev
                    if 'LOW CONFIDENCE' in '|'.join(r) and letter not in low:
                        low.append(letter)
                f['ran'] = {k: st.get(k, '?') for k in 'WXDMQ'}
                f['low'] = [k for k in 'WXDMQ' if k in low]
    return f


def parse_s(text):
    """The S report's counts: names by status from the table whose header has a Status column, and the NEEDS A HUMAN
    headings. None when there is no such table. (The S report's shape is step 5b's; this reads its table and headings.)"""
    lines = text.split('\n')
    counts, found = {'PASS': 0, 'FAIL': 0, 'BORDERLINE': 0, 'N/A': 0}, False
    i = 0
    while i < len(lines):
        l = lines[i].strip()
        if l.startswith('|'):
            head = [c.strip().lower() for c in l.strip('|').split('|')]
            col = next((n for n in ('status', 'set result') if n in head), None)     # run_s.py names it `Set result`
            if col:
                found, k = True, head.index(col)
                for r in lines[i + 1:]:
                    r = r.strip()
                    if not r.startswith('|'):
                        break
                    cells = [c.strip() for c in r.strip('|').split('|')]
                    if len(cells) != len(head) or set(''.join(cells)) <= set('-: '):
                        continue
                    v = cells[k].strip('` *').upper()
                    for s in ('PASS', 'FAIL', 'BORDERLINE', 'N/A'):
                        if v.startswith(s):
                            counts[s] += 1; break
                    i += 1
        i += 1
    if not found:
        return None
    human = sum(1 for l in lines if re.match(r'^#{2,4} NEEDS A HUMAN\b', l))
    return {'counts': counts, 'human': human}


def parse_scope(text):
    m = re.search(r'ROUTINE SCOPE VIOLATION — (\d+) path\(s\) in (\d+) routine commit\(s\)', text)
    if not m:
        return None
    s = re.search(r'^  ([0-9a-f]{7}) "', text, re.M)
    return {'paths': int(m.group(1)), 'commits': int(m.group(2)), 'sha7': s.group(1) if s else None}


# ------------------------------------------------------------------------------------------------ the bodies
def bodies(event, text, rel, repo, sha, date):
    """{'link-only': (title, [lines]), 'summary': ..., 'full': ...} for the event, and its link."""
    if event == 'channel-test':
        line = f"Test message from your desk's notifier ({date})"
        return {m: (line, [line]) for m in MODES}, None
    if event == 'scope-violation':
        link = f'https://github.com/{repo}/commit/{sha}'
        f = parse_scope(text)
        t = f'Routine scope violation on main ({f["sha7"]})' if f and f['sha7'] else 'Routine scope violation on main'
        lo = (t, [f'Routine scope violation on main: {link}'])
        if not f:
            return {'link-only': lo, 'summary': lo, 'full': lo}, link
        head = f'Routine scope violation on main: {f["paths"]} path(s) in {f["commits"]} routine commit(s)'
        if f['sha7']:
            head += f', first commit {f["sha7"]}'
        su = (t, [head, ''] + RESTORE + ['', link])
        fu = (t, ['A routine commit on main wrote outside its scope. Nothing is lost (git keeps every version), but the',
                  'next runs will read whatever it changed until it is restored.', '', '```'] + text.rstrip('\n').split('\n')
              + ['```', ''] + RESTORE)
        return {'link-only': lo, 'summary': su, 'full': fu}, link
    link = f'https://github.com/{repo}/blob/{sha}/{rel}'
    if event == 'brief':
        t = f'Weekly brief — {date}'
        lo = (t, [f'New weekly brief ({date}): {link}'])
        f = parse_brief(text)
        if f is None:
            return {'link-only': lo, 'summary': lo, 'full': lo}, link
        s = [f'Weekly brief — {date}',
             'Nothing needs you this week' if f['need'] == 0 else
             f'{f["need"]} thing{"s" if f["need"] != 1 else ""} need{"" if f["need"] != 1 else "s"} you this week']
        if 'deadline' in f: s.append(f'Earliest deadline: {f["deadline"]}')
        if 'decisions' in f: s.append(f'Decisions waiting on you: {f["decisions"]}')
        if 'desk' in f: s.append(f'Desk tasks: {f["desk"]}')
        if 'ran' in f: s.append('Did the system run: ' + ' · '.join(f'{k} {f["ran"][k]}' for k in 'WXDMQ'))
        if f.get('low'): s.append('LOW CONFIDENCE: ' + ' '.join(f['low']))
        s.append(link)
        heading = text.split('\n', 1)[0][2:].strip() or t
        return {'link-only': lo, 'summary': (t, s), 'full': (heading, None)}, link
    # s-report
    t = f'S report — {date}'
    lo = (t, [f'New S report ({date}): {link}'])
    f = parse_s(text)
    if f is None:
        return {'link-only': lo, 'summary': lo, 'full': lo}, link
    c = f['counts']
    s = [t, f'Names by status: PASS {c["PASS"]} · FAIL {c["FAIL"]} · BORDERLINE {c["BORDERLINE"]} · N/A {c["N/A"]}',
         f'NEEDS A HUMAN: {f["human"]}', link]
    return {'link-only': lo, 'summary': (t, s), 'full': (t, None)}, link


def full_text(event, text, link, cap):
    what = {'brief': 'new brief', 's-report': 'new S report'}.get(event, event)
    data = text.encode('utf-8')
    out = [f'{what[0].upper()}{what[1:]}. Full file: {link}', '', data[:cap].decode('utf-8', 'ignore')]
    if len(data) > cap:
        out += ['', '…truncated — read the full file at the link above.']
    return out


def main(argv):
    import argparse
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--event', required=True, choices=EVENTS)
    ap.add_argument('--file'); ap.add_argument('--repo', required=True); ap.add_argument('--sha', required=True)
    ap.add_argument('--date'); ap.add_argument('--mention', default='')
    ap.add_argument('--config', default='RUNNERS/notify.json'); ap.add_argument('--out', required=True)
    a = ap.parse_args(argv)
    if not REPO_RE.match(a.repo) or not SHA_RE.match(a.sha):
        print('--repo must be owner/name and --sha a commit id', file=sys.stderr); return 2
    here = os.environ.get('GITHUB_REPOSITORY')
    if here and here != a.repo:
        print('--repo is not the repository this runs in: a notifier posts only to its own repository', file=sys.stderr)
        return 2
    text, rel, date = '', '', a.date
    if a.event in PATHS:
        rel = a.file or ''
        rel = rel[2:] if rel.startswith('./') else rel
        m = PATHS[a.event].match(rel)
        if not m:
            print(f'--file must match {PATHS[a.event].pattern}', file=sys.stderr); return 2
        date = m.group(1)
        try:
            text = Path(a.file).read_text(encoding='utf-8', errors='replace')
        except OSError:
            text = ''
    elif a.event == 'scope-violation':
        try:
            text = Path(a.file).read_text(encoding='utf-8', errors='replace') if a.file else ''
        except OSError:
            text = ''
    if not date or not re.match(rf'^{DATE}$', date):
        if a.event in ('channel-test',):
            print('--date YYYY-MM-DD is required for channel-test', file=sys.stderr); return 2
        date = date or ''
    mention = a.mention.lstrip('@')
    mention = mention if MENTION_RE.match(mention or '-') and mention else ''
    rs, ack, warn = routes(a.config, a.event)
    b, link = bodies(a.event, text, rel, a.repo, a.sha, date)
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    for rid, ch, preset, mode, server in rs:
        title, lines = b[mode]
        whole = lines is None
        if whole:   # full
            lines = full_text(a.event, text, link, LIMIT.get(ch, 60000))
        if ch == 'github-issue' and warn:
            lines = [warn, ''] + lines
        if ch == 'github-issue' and mention:
            if whole:
                lines = [f'@{mention} — {lines[0][0].lower()}{lines[0][1:]}'] + lines[1:]
            else:
                lines = [f'@{mention}', ''] + lines
        title = title.replace('\r', ' ').replace('\n', ' ')
        (out / f'{rid}.body').write_text('\n'.join(lines) + '\n', encoding='utf-8')
        (out / f'{rid}.link').write_text('\n'.join(b['link-only'][1]) + '\n', encoding='utf-8')
        (out / f'{rid}.mode').write_text(mode + '\n')
        (out / f'{rid}.title').write_text(title + '\n', encoding='utf-8')
        (out / f'{rid}.click').write_text((link or '') + '\n')
    (out / 'routes').write_text(''.join(r[0] + '\n' for r in rs))
    if ack:
        (out / 'full_ack').write_text('yes\n')
    elif (out / 'full_ack').exists():
        (out / 'full_ack').unlink()
    for r in rs:
        print(f'{r[0]}: {r[3]}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
