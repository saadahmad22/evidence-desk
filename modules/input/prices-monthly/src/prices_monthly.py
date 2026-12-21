#!/usr/bin/env python3
"""input.prices-monthly: a month-end price series with split handling, and the averaged market-cap window (DESIGN.md §1.1,
§3.5; OQ 10b, chosen (a)). Clean-room: written fresh from the arithmetic of month-end series and stock splits, no code copied
from any source system. Standard library only. It makes NO network call: its source is open row 10b-ii, so until one is
chosen it reads files (fixtures, or a fork's own export) and the averaged windows run on fixtures.

Usage:  prices_monthly.py series  --daily D.csv [--splits S.csv]        month-end rows as JSON lines, each traced to its row
        prices_monthly.py avg-mcap --monthend M.csv --months 36 [--through YYYY-MM]
        prices_monthly.py check    --daily D.csv [--splits S.csv] --series OUT.jsonl     every value traced to its source row
        prices_monthly.py --selftest
Exit:   0 · 1 a check failed (or the window cannot be filled: printed as N/A·NOTFOUND) · 2 usage error

Files: D.csv `date,close` (unadjusted trading-day closes, ISO dates); S.csv `date,ratio` (a 2-for-1 split is ratio 2, effective
that date: closes before it are divided by 2 to sit on today's basis); M.csv `month,close,shares_m` (month-end close and shares
outstanding on that date, the same basis as each other).
Each series row: {"month", "date", "close", "close_adj", "src": "<file>:<line>"}. A deterministic fetcher emits no quotes, so
its evidence is the source row (§2.4 check 3: its mutants are invented-number, a value with no source row, and wrong-row, a
value read from another line). Market cap at a month end is that day's close times that day's shares, on one basis: a split
changes neither, so the averaged window reads M.csv as given and never mixes an adjusted close with unadjusted shares.
"""
import csv, json, sys, tempfile
from pathlib import Path


def read_daily(path):
    rows = []
    with open(path, newline='') as f:
        for i, r in enumerate(csv.DictReader(f), start=2):          # line 1 is the header
            rows.append({'date': r['date'], 'close': float(r['close']), 'line': i})
    return sorted(rows, key=lambda r: r['date'])


def read_splits(path):
    if not path:
        return []
    with open(path, newline='') as f:
        return sorted(({'date': r['date'], 'ratio': float(r['ratio'])} for r in csv.DictReader(f)), key=lambda r: r['date'])


def factor(date, splits):
    """Divide a close on `date` by this to put it on the latest basis: every split effective after that date."""
    f = 1.0
    for s in splits:
        if s['date'] > date:
            f *= s['ratio']
    return f


def series(daily_path, splits_path=None):
    daily, splits = read_daily(daily_path), read_splits(splits_path)
    last = {}
    for r in daily:                                                  # the last trading day of each month
        last[r['date'][:7]] = r
    name = Path(daily_path).name
    return [{'month': m, 'date': r['date'], 'close': r['close'], 'close_adj': round(r['close'] / factor(r['date'], splits), 6),
             'src': f'{name}:{r["line"]}'} for m, r in sorted(last.items())]


def check(daily_path, splits_path, rows):
    """Every value traced: its src row exists, is that month's last trading day, and carries that close."""
    daily, splits = read_daily(daily_path), read_splits(splits_path)
    by_line = {f'{Path(daily_path).name}:{r["line"]}': r for r in daily}
    last = {}
    for r in daily:
        last[r['date'][:7]] = r
    bad = []
    for x in rows:
        src = by_line.get(x.get('src'))
        if src is None:
            bad.append(f'{x.get("month")}: invented-number: no source row ({x.get("src")!r})'); continue
        if last.get(x['month']) is not src:
            bad.append(f'{x["month"]}: wrong-row: {x["src"]} is not the month\'s last trading day'); continue
        if abs(src['close'] - x['close']) > 1e-9 or abs(src['close'] / factor(src['date'], splits) - x['close_adj']) > 1e-6:
            bad.append(f'{x["month"]}: the value is not its source row\'s close ({src["close"]})')
    return bad


def avg_mcap(monthend_path, months=36, through=None):
    with open(monthend_path, newline='') as f:
        rows = sorted(csv.DictReader(f), key=lambda r: r['month'])
    if through:
        rows = [r for r in rows if r['month'] <= through]
    win = rows[-months:]
    if len(win) < months:
        return None, f'N/A·NOTFOUND (only {len(win)} of {months} month ends)'
    ym = lambda s: int(s[:4]) * 12 + int(s[5:7])
    gaps = [b['month'] for a, b in zip(win, win[1:]) if ym(b['month']) - ym(a['month']) != 1]
    if gaps:
        return None, f'N/A·NOTFOUND (a gap in the month ends before {gaps[0]})'
    return sum(float(r['close']) * float(r['shares_m']) for r in win) / months, f'{win[0]["month"]}..{win[-1]["month"]}'


# ------------------------------------------------------------------------------------------------ self-test
def selftest():
    here = Path(__file__).resolve().parent.parent / 'fixtures'
    n = bad = 0
    def ok(label, cond, d=''):
        nonlocal n, bad
        n += 1; bad += not cond
        print(f"  {'ok ' if cond else 'BAD'} {label}" + (f'  [{d}]' if not cond and d else ''))
    D, S, M = here / 'daily_EX-CO1.csv', here / 'splits_EX-CO1.csv', here / 'monthend36_EX-CO1.csv'
    s = series(D, S)
    daily = read_daily(D)
    ok('one row per month (Jan-Aug 2025), each the month\'s last trading day',
       [x['month'] for x in s] == [f'2025-{m:02d}' for m in range(1, 9)] and s[0]['date'] == max(r['date'] for r in daily if r['date'][:7] == '2025-01'))
    pre, post = [x for x in s if x['date'] < '2025-06-16'], [x for x in s if x['date'] >= '2025-06-16']
    ok('the 2:1 split: month ends before 2025-06-16 are halved onto today\'s basis, those after are as printed',
       all(abs(x['close_adj'] - x['close'] / 2) < 1e-9 for x in pre) and all(x['close_adj'] == x['close'] for x in post) and pre and post)
    ok('without the splits file the adjusted series equals the printed one', all(x['close_adj'] == x['close'] for x in series(D)))
    ok('the clean series is fully traced', check(D, S, s) == [])
    inv = [dict(x) for x in s]; inv[2] = dict(inv[2], close=inv[2]['close'] + 3.1, close_adj=inv[2]['close_adj'] + 3.1, src=None)
    ok('mutant invented-number (a value with no source row) caught', any('invented-number' in b for b in check(D, S, inv)))
    wr = [dict(x) for x in s]
    prev = [r for r in daily if r['date'][:7] == wr[3]['month']][-2]
    wr[3] = dict(wr[3], date=prev['date'], close=prev['close'], close_adj=prev['close'] / factor(prev['date'], read_splits(S)),
                 src=f'{D.name}:{prev["line"]}')
    ok('mutant wrong-row (the day before the month end read) caught', any('wrong-row' in b for b in check(D, S, wr)))
    nadj = [dict(x) for x in s]; nadj[0] = dict(nadj[0], close_adj=nadj[0]['close'])
    ok('a pre-split close left unadjusted is caught', check(D, S, nadj) != [])
    v, span = avg_mcap(M, 36)
    ok('36 month-end closes and share counts average to EX-CO1\'s 850 (criteria-detail §5)', v is not None and abs(v - 850) < 1e-9, f'{v} {span}')
    v2, why = avg_mcap(M, 36, through='2025-06')
    ok('fewer than 36 month ends: N/A·NOTFOUND, never a shorter average', v2 is None and 'NOTFOUND' in why)
    with tempfile.TemporaryDirectory() as td:
        g = Path(td) / 'gap.csv'
        lines = M.read_text().splitlines(); g.write_text('\n'.join(lines[:10] + lines[11:]) + '\n')
        v3, why3 = avg_mcap(g, 35)
        ok('a missing month inside the window: N/A·NOTFOUND', v3 is None and 'gap' in why3)
    src = Path(__file__).read_text()
    ok('no network: the module imports no urllib, http, socket or requests',
       not any(f'import {m}' in src or f'from {m}' in src for m in ('urllib', 'http', 'socket', 'requests')))
    print(f'selftest: {n - bad}/{n}')
    return 1 if bad else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    a = dict(zip(argv[1::2], argv[2::2]))
    if argv[:1] == ['series'] and '--daily' in a:
        for x in series(a['--daily'], a.get('--splits')):
            print(json.dumps(x))
        return 0
    if argv[:1] == ['check'] and {'--daily', '--series'} <= set(a):
        bad = check(a['--daily'], a.get('--splits'), [json.loads(l) for l in open(a['--series']) if l.strip()])
        for b in bad:
            print(b)
        print('TRACED' if not bad else f'{len(bad)} untraced value(s)')
        return 1 if bad else 0
    if argv[:1] == ['avg-mcap'] and '--monthend' in a:
        v, span = avg_mcap(a['--monthend'], int(a.get('--months', 36)), a.get('--through'))
        print(span if v is None else f'avg market cap {v:.6g} over {span}')
        return 1 if v is None else 0
    print(__doc__); return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
