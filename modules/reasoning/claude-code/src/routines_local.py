#!/usr/bin/env python3
"""`/routines --local` (design/runtimes.md §3 A.6): PRINT the schedule lines for an api-key operator to install on their own
run host. It never installs them: the schedule is the operator's act, never a run's (no-schedule.sh blocks the installing
commands from any session, and settings.json denies the scheduling tools).

Usage:  python3 routines_local.py [--root <fork>] [--format cron|systemd|actions|all]
        python3 routines_local.py --selftest
Exit:   0 printed · 2 usage error or no routines.json

For each routine in RUNNERS/routines.json it prints a line that starts run_headless.py --routine <L> --cap-usd <per_run_usd>
(OPERATOR.md spend_caps). The routine crons are UTC:
  cron     a CRON_TZ=UTC block (cronie and most Linux crons read it; macOS cron does not: convert to local time there);
  systemd  a .timer with OnCalendar=... UTC and its .service, for each routine;
  actions  a GitHub Actions `on:` block. Unverified until the probe passes on that runner (A.6: whether the action loads
           project hooks and passes claude_args to a print-mode run); scheduled workflows run only from the default branch.
Until OPERATOR.md carries a `probed:run-host claude_hooks api-key` line, every block is headed NOT PROBED: a host whose
probe failed, or never ran, runs no routine.
Standard library only; it reads two files and prints. It starts no process.
"""
import json, re, sys, tempfile
from pathlib import Path

LAUNCHER = 'modules/reasoning/claude-code/src/run_headless.py'
DOW = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']


def on_calendar(cron):
    """A five-field cron (UTC) as a systemd OnCalendar value, or None when it needs converting by hand."""
    f = cron.split()
    if len(f) != 5 or not all(re.fullmatch(r'[\d,*-]+', x) for x in f):
        return None
    mi, hr, dom, mon, dow = f
    if not (mi.isdigit() and hr.isdigit()):
        return None
    days = ''
    if dow != '*':
        try:
            parts = []
            for p in dow.split(','):
                a, _, b = p.partition('-')
                parts.append(DOW[int(a) % 7] + (f'..{DOW[int(b) % 7]}' if b else ''))
            days = ','.join(parts) + ' '
        except (ValueError, IndexError):
            return None
    return f'{days}*-{mon if mon != "*" else "*"}-{dom if dom != "*" else "*"} {int(hr):02d}:{int(mi):02d}:00 UTC'


def render(root, fmt='all'):
    root = Path(root)
    rj = root / 'RUNNERS/routines.json'
    if not rj.exists():
        return None
    d = json.loads(rj.read_text())
    op = (root / 'OPERATOR.md').read_text(errors='replace') if (root / 'OPERATOR.md').exists() else ''
    cap = dict(re.findall(r'(\w+)=(\S+)', next((l for l in op.splitlines() if l.strip().startswith('spend_caps:')), ''))).get('per_run_usd')
    probed = re.search(r'probed:run-host claude_hooks api-key \S+ \d{4}-\d{2}-\d{2}', op)
    out = ['# PRINTED ONLY: nothing here was installed. Install these yourself, on the host you probed.']
    if not probed:
        out.append('# NOT PROBED: OPERATOR.md has no "probed:run-host claude_hooks api-key" line. Run run_headless.py --probe '
                   'on this host first; until it passes, install none of these: a host whose probe failed runs no routine.')
    if not cap:
        out.append('# NO CAP: OPERATOR.md spend_caps has no per_run_usd; run_headless.py refuses every run until it does.')
    cap = cap or '<per_run_usd>'
    rs = d.get('routines', [])
    cmd = lambda L: f'cd {root.resolve()} && python3 {LAUNCHER} --routine {L} --cap-usd {cap}'
    if fmt in ('cron', 'all'):
        out += ['', '# ---- cron (add with your crontab editor). The routines\' crons are UTC:', 'CRON_TZ=UTC']
        out += [f'{r["cron"]}  {cmd(r["letter"])} >> data/reasoning.claude-code/cron.log 2>&1   # {r.get("cadence", "")}'
                for r in rs]
    if fmt in ('systemd', 'all'):
        out += ['', '# ---- systemd user units (~/.config/systemd/user/), one timer and one service per routine']
        for r in rs:
            L, oc = r['letter'], on_calendar(r['cron'])
            out += [f'# desk-{L}.timer', '[Timer]', f'OnCalendar={oc}' if oc else f'# OnCalendar: convert "{r["cron"]}" (UTC) by hand',
                    'Persistent=false', '[Install]', 'WantedBy=timers.target',
                    f'# desk-{L}.service', '[Service]', 'Type=oneshot', f'ExecStart=/bin/sh -c "{cmd(L)}"', '']
    if fmt in ('actions', 'all'):
        out += ['', '# ---- GitHub Actions: UNVERIFIED until the probe passes on that runner; runs only from the default branch.',
                '# The workflow file is yours to commit (a session is refused a workflow write that adds a schedule).',
                'on:', '  schedule:'] + [f'    - cron: "{r["cron"]}"   # {r["letter"]}' for r in rs]
    return '\n'.join(out)


def selftest():
    n = bad = 0
    def ok(label, cond):
        nonlocal n, bad
        n += 1; bad += not cond
        print(f"  {'ok ' if cond else 'BAD'} {label}")
    with tempfile.TemporaryDirectory() as td:
        r = Path(td); (r / 'RUNNERS').mkdir()
        (r / 'RUNNERS/routines.json').write_text(json.dumps({"routines": [
            {"letter": "W", "cron": "17 12 * * 1", "cadence": "Mondays 12:17 UTC"},
            {"letter": "M", "cron": "41 13 1,16 * *", "cadence": "1st and 16th"},
            {"letter": "Q", "cron": "*/30 * * * *", "cadence": "odd"}]}))
        (r / 'OPERATOR.md').write_text('spend_caps: per_run_usd=0.8 month_usd=9 ledger=x\n')
        t = render(r)
        ok('a cron line per routine, under CRON_TZ=UTC, starting the launcher with the per-run cap',
           'CRON_TZ=UTC' in t and '17 12 * * 1  cd ' in t and '--routine W --cap-usd 0.8' in t and '--routine M' in t)
        ok('NOT PROBED heads the output when OPERATOR.md has no probed line', '# NOT PROBED' in t)
        ok('systemd: Mondays 12:17 UTC → OnCalendar=Mon *-*-* 12:17:00 UTC', 'OnCalendar=Mon *-*-* 12:17:00 UTC' in t)
        ok('systemd: the 1st and 16th → OnCalendar=*-*-1,16 13:41:00 UTC', 'OnCalendar=*-*-1,16 13:41:00 UTC' in t)
        ok('systemd: a step cron is left to convert by hand, never guessed', '# OnCalendar: convert "*/30 * * * *"' in t)
        ok('actions: marked UNVERIFIED, the crons as given', 'UNVERIFIED' in t and '- cron: "17 12 * * 1"   # W' in t)
        (r / 'OPERATOR.md').write_text('spend_caps: per_run_usd=0.8 month_usd=9 ledger=x\nprobed:run-host claude_hooks api-key 2.1.400 2026-01-05\n')
        ok('the probed line lifts NOT PROBED', '# NOT PROBED' not in render(r))
        (r / 'OPERATOR.md').write_text('')
        ok('no per-run cap: NO CAP said, a placeholder printed', '# NO CAP' in render(r) and '--cap-usd <per_run_usd>' in render(r))
    src = Path(__file__).read_text()
    ok('it starts no process (no subprocess, os.system or exec in this file)',
       not re.search(r'^\s*(import subprocess|from subprocess)|os\.system\(|os\.exec', src, re.M))
    print(f'selftest: {n - bad}/{n}')
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    a = dict(zip(argv[::2], argv[1::2]))
    if set(a) - {'--root', '--format'} or a.get('--format', 'all') not in ('cron', 'systemd', 'actions', 'all'):
        print(__doc__); return 2
    t = render(a.get('--root', '.'), a.get('--format', 'all'))
    if t is None:
        print('no RUNNERS/routines.json: /routines writes it at setup'); return 2
    print(t)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
