#!/usr/bin/env python3
"""drive_breaker.py -- stop a drive before its next wave when too many recent items failed or escalated.

Why (LESSONS §66): a 101-item drive was launched while 98 of the 185 first reviews already on disk (53%) had failed. It then failed
69 of 103, and its spend was lost behind the failed checks. The bar: at most 1 item in 20 escalated. So a drive asks this script
before every wave, and an orchestrator asks it before launching a drive.

  drive_breaker.py <log.tsv> [--col escalated] [--bad yes,1,true,FALLS,ESCALATED,FAIL,FAILED,HELD] [--good no,0,false,SURVIVES,PASS]
                   [--window 20] [--max 2] [--min 5] [--allow-empty]

<log.tsv>: tab-separated, header row, one row per finished item, oldest first. The last --window rows are read. Prints one line:
  GO <bad>/<n>     exit 0
  STOP <bad>/<n>   exit 1  (more than --max of the last --window were bad: fix the top reason at its source first)
  STOP unreadable  exit 2  (no log argument, a missing or unreadable file, a --col that is not in the header, a repeated header name,
                            a row with more or fewer fields than the header (any row, not only the last --window), a --window below 1
                            or not larger than --max (it could never stop), a --good or --bad list with an empty item ('no,'),
                            --min 0 without --allow-empty, a value that is in BOTH --good and --bad (the lists overlap: it could be
                            read either way, so neither is taken), a value in the last --window rows that is in neither --bad nor --good
                            (a blank cell included), or fewer than --min rows: fail closed. An empty log (header only) is not a GO,
                            unless --allow-empty, for a drive's very first wave; --allow-empty allows nothing else)
Fields are split on tabs only: a quote character in a cell is plain text, never a quoted field.
Default --max 2 of 20: twice the 1-in-20 bar, so one unlucky wave does not stop a sound drive, and a broken one stops within a wave.
"""
import argparse, csv, sys


GOOD = 'no,0,false,SURVIVES,PASS'
BAD = 'yes,1,true,FALLS,ESCALATED,FAIL,FAILED,HELD'


def vals(s):
    """A --good or --bad list as lower-case values."""
    if MUTANT == 'nolower':
        return {b.strip() for b in s.split(',')}
    return {b.strip().lower() for b in s.split(',')}


def decide(rows, col, bad, window, mx, mn, allow_empty=False, good=None, fields=None):
    """Fail closed: a value in neither the bad nor the good list (a blank cell, a missing field, a spelling the log's writer
    invented) is no reading, so STOP unreadable names it, never counts it as clean."""
    good = vals(GOOD) if good is None else good
    if bad & good and MUTANT != 'overlapok':
        return 'STOP unreadable (--good and --bad share a value)', 2
    if rows is None or (rows and col not in rows[0]) or (fields is not None and col not in fields and MUTANT != 'nofields'):
        return 'STOP unreadable', 2
    if window < 1:
        return 'STOP unreadable (--window must be 1 or more)', 2
    if window <= mx and MUTANT != 'window_le_max':
        return 'STOP unreadable (--window must be larger than --max, or the breaker could never stop)', 2
    if mn < 1 and not allow_empty and MUTANT != 'min0':
        return 'STOP unreadable (--min 0 without --allow-empty)', 2
    if MUTANT != 'raggedok' and any(None in r or any(v is None for v in r.values()) for r in rows or []):
        return 'STOP unreadable (a row with more or fewer fields than the header)', 2
    if (not rows and allow_empty) or (MUTANT == 'allow_any' and allow_empty):
        return 'GO 0/0 (first wave)', 0
    if len(rows) < mn:
        return f'STOP unreadable ({len(rows)} rows, need {mn})', 2
    last = rows[-window:]
    for i, r in enumerate(last):
        v = (r.get(col) or '').strip().lower()
        if v not in bad and v not in good and MUTANT != 'unknown_ok':
            return f'STOP unreadable (row {len(rows) - len(last) + i + 1}: {col} {v!r} is neither good nor bad)', 2
    nbad = sum(1 for r in last if (r.get(col) or '').strip().lower() in bad)
    if MUTANT == 'loose':     # one more bad item than the bar allows still reads GO
        return (f'GO {nbad}/{len(last)}', 0) if nbad <= mx + 1 else (f'STOP {nbad}/{len(last)}', 1)
    return (f'GO {nbad}/{len(last)}', 0) if nbad <= mx else (f'STOP {nbad}/{len(last)}', 1)


def read(path):
    """(header fields, rows), or None when the file cannot be read. QUOTE_NONE: one stray quote must not swallow the rows after it."""
    try:
        with open(path, newline='') as fh:
            rd = csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_MINIMAL if MUTANT == 'quoting' else csv.QUOTE_NONE)
            rows = list(rd)
            if rd.fieldnames and len(set(rd.fieldnames)) != len(rd.fieldnames) and MUTANT != 'dupheader':
                return None
            return (rd.fieldnames, rows) if rd.fieldnames else None
    except (OSError, TypeError, csv.Error, UnicodeDecodeError):
        return None


MUTANT = None


def selftest():
    B = vals(BAD)
    mk = lambda flags: [{'name': f'N{i}', 'escalated': f} for i, f in enumerate(flags)]
    cases = [
        ('20 clean', mk(['no'] * 20), 0),
        ('2 of 20 bad: at the bar', mk(['yes'] * 2 + ['no'] * 18), 0),
        ('3 of 20 bad: stop', mk(['yes'] * 3 + ['no'] * 17), 1),
        ('old failures fall out of the window', mk(['yes'] * 10 + ['no'] * 20), 0),
        ('a drive launched on 98 of 185 FALLS', mk((['FALLS', 'SURVIVES'] * 98)[:185]), 1),
        ('case and spaces read', mk([' YES '] * 3 + ['no'] * 17), 1),
        ('missing column', [{'name': 'x', 'other': 'yes'}] * 20, 2),
        ('too few rows', mk(['no'] * 3), 2),
        ('unreadable file', None, 2),
        ('a blank cell is no reading', mk(['no'] * 19 + ['']), 2),
        ('FAIL counts as bad', mk(['FAIL'] * 3 + ['no'] * 17), 1),
        ('an unknown spelling is no reading', mk(['error'] + ['no'] * 19), 2),
        ('a ragged row is no reading', mk(['no'] * 19) + [{'name': 'N19'}], 2),
    ]
    line, code = decide(mk(['x'] * 3 + ['no'] * 17), 'escalated', {'x', 'yes'}, 20, 2, 5, good={'x', 'no'})
    ok0 = code == 2
    print('ok  ' if ok0 else 'FAIL', 'a value in both --bad and --good is unreadable, not counted either way ->', line)
    ok = ok0
    for label, rows, want in cases:
        line, code = decide(rows, 'escalated', B, 20, 2, 5)
        good = code == want
        ok &= good
        print(('ok  ' if good else 'FAIL'), label, '->', line)
    line, code = decide([], 'escalated', B, 20, 2, 5, allow_empty=True)
    ok &= code == 0
    print('ok  ' if code == 0 else 'FAIL', 'empty log with --allow-empty ->', line)
    line, code = decide(mk(['yes'] * 20), 'escalated', B, 20, 2, 5, allow_empty=True)
    ok &= code == 1
    print('ok  ' if code == 1 else 'FAIL', 'a failing log with --allow-empty still stops ->', line)
    line, code = decide(mk(['no'] * 3), 'escalated', B, 20, 2, 5, allow_empty=True)
    ok &= code == 2
    print('ok  ' if code == 2 else 'FAIL', 'a short log with --allow-empty is not the first wave ->', line)
    line, code = decide(mk(['no'] * 20), 'escalated', B, 0, 2, 5)
    ok &= code == 2
    print('ok  ' if code == 2 else 'FAIL', '--window 0 is refused ->', line)
    import tempfile, os     # the command-line path: read() and the --bad parse on a real file
    with tempfile.TemporaryDirectory() as d:
        t = os.path.join(d, 'log.tsv')
        with open(t, 'w') as fh:
            fh.write('name\tescalated\n' + ''.join(f'N{i}\tFALLS\n' for i in range(20)))
        line, code = main([t])
        ok &= code == 1
        print('ok  ' if code == 1 else 'FAIL', '20 FALLS rows read from a file ->', line)
        with open(t, 'w') as fh:    # one unmatched quote at the start of a field must not swallow the rows after it
            fh.write('name\tescalated\treason\n' + ''.join(f'C{i}\tno\tok\n' for i in range(30)) + 'X\tyes\t"quote not verbatim\n'
                     + ''.join(f'Y{i}\tyes\tx\n' for i in range(20)))
        line, code = main([t])
        ok &= (line, code) == ('STOP 20/20', 1)
        print('ok  ' if (line, code) == ('STOP 20/20', 1) else 'FAIL', 'an unmatched quote does not swallow the rows after it ->', line)
        with open(t, 'w') as fh:
            fh.write('name\tescalated\n')
        for flags, want, label in (([], 2, 'a header-only log'), (['--allow-empty'], 0, 'a header-only log with --allow-empty'),
                                   (['--allow-empty', '--col', 'escalatd'], 2, 'a header-only log with a misspelled --col and --allow-empty'),
                                   (['--window', '0'], 2, '--window 0 from the command line')):
            line, code = main([t] + flags)
            ok &= code == want
            print('ok  ' if code == want else 'FAIL', label, '->', line)
        def put(text):
            with open(t, 'w') as fh:
                fh.write(text)
        hd = 'name\tescalated\n'
        rows = lambda flags: ''.join(f'N{i}\t{f}\n' for i, f in enumerate(flags))
        for text, flags, want, label in (
                (hd + rows(['no'] * 9 + ['yes']), ['--max', '1', '--min', '3'], 0, 'custom --max 1: 1 bad of 10 is at the bar'),
                (hd + rows(['yes'] * 2 + ['no'] * 8), ['--max', '1', '--min', '3'], 1, 'custom --max 1: 2 bad of 10 stops (a swap of --max and --min reads GO)'),
                (hd + rows(['no'] * 4), ['--max', '1', '--min', '5'], 2, 'custom --min 5: 4 rows are too few (a swap of --max and --min reads GO)'),
                (hd + rows(['no'] * 5), ['--max', '1', '--min', '5'], 0, 'custom --min 5: 5 rows are enough'),
                (hd + 'N0\tno\textra\n' + rows(['no'] * 29), [], 2, 'an old row with an extra field is unreadable, though outside the window'),
                (hd + 'N0\n' + rows(['no'] * 29), [], 2, 'an old row with a missing field is unreadable, though outside the window'),
                ('name\tescalated\tescalated\n' + ''.join(f'N{i}\tno\tyes\n' for i in range(20)), [], 2, 'a repeated header name'),
                (hd + rows(['no'] * 20), ['--good', 'no,'], 2, '--good with an empty item'),
                (hd + rows(['no'] * 20), ['--good', 'no, '], 2, "--good 'no, ' (an item of only a space)"),
                (hd + rows(['no'] * 20), ['--bad', 'yes,,1'], 2, '--bad with an empty item'),
                (hd + rows(['no'] * 20), ['--min', '0'], 2, '--min 0 without --allow-empty'),
                (hd + rows(['no'] * 20), ['--min', '0', '--allow-empty'], 0, '--min 0 with --allow-empty'),
                (hd + rows(['no'] * 20), ['--window', '2'], 2, '--window equal to --max'),
                (hd + rows(['no'] * 20), ['--window', '3'], 0, '--window just above --max')):
            put(text)
            line, code = main([t] + flags)
            ok &= code == want
            print('ok  ' if code == want else 'FAIL', label, '->', line)
        line, code = main([])
        ok &= code == 2 and line.startswith('STOP unreadable')
        print('ok  ' if code == 2 and line.startswith('STOP unreadable') else 'FAIL', 'no log argument ->', line)
        line, code = main([os.path.join(d, 'none.tsv')])
        ok &= code == 2
        print('ok  ' if code == 2 else 'FAIL', 'a missing file ->', line)
        with open(t, 'w') as fh:
            fh.write('')
        line, code = main([t, '--allow-empty'])
        ok &= code == 2
        print('ok  ' if code == 2 else 'FAIL', 'an empty file with no header ->', line)
    print('selftest', 'PASS' if ok else 'FAIL')
    return ok


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument('log', nargs='?')
    ap.add_argument('--col', default='escalated')
    ap.add_argument('--bad', default=BAD)
    ap.add_argument('--good', default=GOOD)
    ap.add_argument('--window', type=int, default=20)
    ap.add_argument('--max', type=int, default=2)
    ap.add_argument('--min', type=int, default=5)
    ap.add_argument('--allow-empty', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--mutant')
    a = ap.parse_args(argv)
    if a.mutant and not a.selftest:
        ap.error('--mutant only with --selftest')
    if a.selftest:
        global MUTANT
        MUTANT = a.mutant
        return ('selftest', 0 if selftest() else 1)   # under a mutant the selftest must print "selftest FAIL" and exit 1
    if MUTANT != 'emptyitem' and any(not (x if MUTANT == 'nostrip' else x.strip()) for l in (a.bad, a.good) for x in l.split(',')):
        return 'STOP unreadable (--bad or --good has an empty item)', 2
    got = read(a.log) if a.log else None
    if got is None:
        return 'STOP unreadable (no log, or the file cannot be read)', 2
    mx, mn = (a.min, a.max) if MUTANT == 'swapmaxmin' else (a.max, a.min)
    return decide(got[1], a.col, vals(a.bad), a.window, mx, mn, a.allow_empty, vals(a.good), got[0])


if __name__ == '__main__':
    line, code = main(sys.argv[1:])
    if line != 'selftest':
        print(line)
    sys.exit(code)
