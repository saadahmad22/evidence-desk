#!/usr/bin/env python3
"""scripts/fixed_numbers_check.py: REFERENCE/fixed_numbers.md against the files it names. Every row's words (third column) must
stand in every file of the row (fourth column), so a number changed in a prompt cannot leave the table behind.

usage: fixed_numbers_check.py [root]    exit 0 all rows hold, 1 a row does not, or the table has no rows
       fixed_numbers_check.py --selftest
"""
import re
import sys
import tempfile
from pathlib import Path

TABLE = 'REFERENCE/fixed_numbers.md'


def check(root):
    root, bad, n = Path(root), [], 0
    for i, ln in enumerate((root / TABLE).read_text(encoding='utf-8').splitlines(), 1):
        c = [x.strip() for x in re.split(r'(?<!\\)\|', ln)][1:-1]
        if not ln.startswith('|') or not c or c[0] == 'Number' or set(''.join(c)) <= set('-: '):
            continue
        n += 1
        words = c[2].strip('`').replace('\\|', '|') if len(c) == 5 else ''
        files = re.findall(r'`([^`]+)`', c[3]) if len(c) == 5 else []
        if not words or not files or not c[4]:
            bad.append(f'{TABLE}:{i}: a row needs five cells, with words, a file and a reason')
        for f in files:
            p = root / f
            if not p.is_file() or words not in re.sub(r'\s+', ' ', p.read_text(encoding='utf-8')):
                bad.append(f'{TABLE}:{i}: {f} does not hold `{words}`')
    return n, bad if n else [f'{TABLE}: no rows']


def selftest():
    good = '| Number | What | Words | Files | Reason |\n|---|---|---|---|---|\n| 5% | x | `>\\|5%\\| move` | `a.md`, `b.md` | habit |\n'
    cases = [('the words stand in both files, once across a line break', good, '>|5%|\nmove', 0),
             ('the number changed in one file', good, '>|6%| move', 1), ('a file is gone', good.replace('b.md', 'c.md'), '>|5%| move', 1),
             ('a row with no reason', good.replace(' habit |', ' |'), '>|5%| move', 1), ('an empty table', good.split('| 5%')[0], '', 1)]
    ok = 0
    for what, table, b, want in cases:
        with tempfile.TemporaryDirectory() as d:
            (Path(d) / 'REFERENCE').mkdir()
            (Path(d) / TABLE).write_text(table, encoding='utf-8')
            (Path(d) / 'a.md').write_text('a >|5%| move', encoding='utf-8')
            (Path(d) / 'b.md').write_text(b, encoding='utf-8')
            hit = len(check(d)[1]) == want
        ok += hit
        print(f"  {'ok  ' if hit else 'FAIL'} {what}")
    print(f'fixed_numbers_check selftest: {ok}/{len(cases)}')
    return 0 if ok == len(cases) else 1


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    rows, problems = check(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent)
    print('\n'.join(problems + [f'fixed_numbers_check: {rows} rows, {len(problems)} problems']))
    sys.exit(1 if problems else 0)
