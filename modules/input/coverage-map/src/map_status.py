#!/usr/bin/env python3
"""map_status.py --root DIR --table FILE [--status fail|pass|unknown] [--no-themeless] | --selftest [--mutant NAME]

The theme graphs with each company's screening status, joined by ticker from a table at read time. Nothing is written into
a map. --table is a tab-separated file with `ticker`, `status`, `kind`, `reason` (lines starting `#` are its notice and are
printed first). A company stays a node whatever its status, with its reason; one the table does not hold reads
`not in the table`; of the companies in the table and in no theme, those with a status other than unknown are listed and the
rest counted. --status filters both lists (`--status unknown` lists those rows). A row marked stale says so.
"""
import argparse, csv, json, os, sys, tempfile
from pathlib import Path

MUTANT = os.environ.get('MAPSTATUS_MUTANT', '')


def load(path):
    lines = Path(path).read_text(encoding='utf-8').splitlines()
    rows = csv.DictReader([l for l in lines if not l.startswith('#')], delimiter='\t', quoting=csv.QUOTE_NONE)
    return [l for l in lines if l.startswith('#')], {r['ticker'].upper(): r for r in rows}


def line(ticker, status, r):
    return (f"- {ticker}: {status}" + (f" ({r['kind']})" if r and r['kind'] else '') +
            (f": {r['reason']}" if r and r['reason'] else '') +
            (' [stale]' if r and r.get('stale') == 'yes' and MUTANT != 'stale-unmarked' else ''))


def render(root, table, status=None, themeless=True):
    notice, by = load(table)
    out, placed = list(notice), set()
    for f in sorted((Path(root) / 'graphs').glob('*.json')):
        g = json.loads(f.read_text(encoding='utf-8'))
        out.append(f"\n## {g.get('theme', f.stem)} {g.get('title', '')}".rstrip())
        for layer in g.get('layers', []):
            out.append(f"### {layer.get('name', layer.get('id'))}")
            for c in layer.get('companies', []):
                tk = c['ticker'].upper()
                placed.add(tk)
                r = by.get(tk)
                st = r['status'] if r else 'not in the table'
                if MUTANT == 'fail-dropped' and st == 'fail':
                    continue
                if status and st != status:
                    continue
                out.append(line(tk, st, r))
    rest = [r for k, r in sorted(by.items()) if k not in placed and (not status or r['status'] == status)]
    if themeless and MUTANT != 'themeless-dropped':
        shown = [r for r in rest if status or r['status'] != 'unknown' or MUTANT == 'all-listed']
        out.append(f'\n## In the table, in no theme: {len(rest)}' +
                   (f' ({len(rest) - len(shown)} more lines with status unknown: --status unknown)' if len(shown) < len(rest) else ''))
        out += [line(r['ticker'], r['status'], r) for r in shown]
    return '\n'.join(out)


def selftest():
    fails = []
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / 'graphs').mkdir()
        g = {'theme': 'T1', 'title': 'Invented', 'layers': [{'id': 'T1.a', 'name': 'Layer A', 'companies': [
            {'ticker': 'EX-AAA'}, {'ticker': 'EX-BBB'}, {'ticker': 'EX-NEW'}]}]}
        p = Path(d) / 'graphs' / 'T1.json'
        p.write_text(json.dumps(g))
        before = p.read_bytes()
        t = Path(d) / 't.tsv'
        t.write_text('# notice\nticker\tstatus\tkind\treason\tstale\nEX-AAA\tpass\t\tall within\tno\n'
                     'EX-BBB\tfail\tdebt\tdebt 61%\tyes\nEX-YYY\tfail\tcash\tcash 40%\tno\nEX-ZZZ\tunknown\tnot_read\tnot read\tno\n')
        for what, ok in (
                ('a failed company stays a node, with its reason', '- EX-BBB: fail (debt): debt 61%' in render(d, t)),
                ('one the table lacks says so', '- EX-NEW: not in the table' in render(d, t)),
                ('in no theme: a reading is listed, the unknown ones counted',
                 'in no theme: 2 (1 more' in render(d, t) and '- EX-YYY: fail' in render(d, t) and 'EX-ZZZ' not in render(d, t)),
                ('the unknown ones on request', '- EX-ZZZ: unknown' in render(d, t, 'unknown')),
                ('a stale row says so', 'debt 61% [stale]' in render(d, t) and 'all within [stale]' not in render(d, t)),
                ('the filter', 'EX-AAA' not in render(d, t, 'fail') and 'EX-BBB' in render(d, t, 'fail')),
                ('the notice', render(d, t).startswith('# notice')),
                ('the map is not written', p.read_bytes() == before)):
            if not ok:
                fails.append(what)
    if fails:
        for f in fails:
            print(' ', f)
        print(f'selftest FAIL ({len(fails)})')
        return 1
    print('selftest ok: status joined at read time, filter, failures and themeless companies listed')
    return 0


def main(argv):
    global MUTANT
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--root')
    ap.add_argument('--table')
    ap.add_argument('--status', choices=['fail', 'pass', 'unknown'])
    ap.add_argument('--no-themeless', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--mutant', default='')
    a = ap.parse_args(argv)
    if a.selftest:
        MUTANT = a.mutant or MUTANT
        return selftest()
    if not a.root or not a.table:
        ap.print_help()
        return 2
    print(render(a.root, a.table, a.status, not a.no_themeless))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
