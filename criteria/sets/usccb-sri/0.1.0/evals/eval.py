#!/usr/bin/env python3
"""usccb-sri@0.1.0's eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches
expected_standard.md, its rules below hold, and each mutant, a copy of the package broken once, is refused.
  unsourced-value          B7's citations removed (check_package: status)
  dangling-citation        USCCB-C14 removed while the contraceptives entries cite it (check_package: cites)
  upgraded-test            gambling's "primary purpose" stored as 5% of revenue, a limit the text never states (fixtures)
  limit-moved              contraceptives at 5% of revenue in place of the text's 10% (limit in its own quote, and fixtures)
  engagement-as-exclusion  predatory lending, which the text engages (Policy IV.5), stored as an exclusion (will_not_invest)
  old-edition              the manifest named 2021-11 while the quotes are the November 2026 text (edition_matches)
Run from anywhere: python3 criteria/sets/usccb-sri/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)
"""
import json
import shutil
import sys
import tempfile
from pathlib import Path
PKG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PKG.parents[2]))
from check_package import run_eval  # noqa: E402
import fixture_bar as fb  # noqa: E402

MUTANTS = [["unsourced-value", {"block": "B7", "do": "drop-cites"}], ["dangling-citation", {"block": "B7", "do": "drop-citation", "id": "USCCB-C14"}]]
MONTHS = 'January February March April May June July August September October November December'.split()


def rules(pkg):
    """-> what is wrong, as (rule, why)."""
    b, cj, m = (json.loads((Path(pkg) / f).read_text()) for f in ('blocks.json', 'citations.json', 'manifest.json'))
    quote = {c['id']: c['quote'] for c in cj['citations']}
    entries = next(v for v in b['values'] if v['block'] == 'B7')['entries']
    out = []
    for act, e in entries.items():
        own = [quote.get(i, '') for i in e.get('cites') or []]
        if not any('will not invest in' in q for q in own):
            out.append(('will_not_invest', f'{act}: none of its own quotes says "will not invest in"'))
        sh = e.get('share')
        if sh and not any(f"{sh['threshold'] * 100:g}% of their revenue" in q for q in own):
            out.append(('limit_quoted', f'{act}: {sh["threshold"] * 100:g}% of revenue is in none of its own quotes'))
    y, mo = m['criteria']['edition'].split('-')
    name = f'{MONTHS[int(mo) - 1]} {y}'
    if name not in quote.get('USCCB-C1', '') or not b['header']['published'].startswith(m['criteria']['edition']):
        out.append(('edition_matches', f'the manifest says {name}; the quoted approval or the header does not'))
    return out


def _upgraded(e, m):
    for k in ('status', 'term_id', 'interim'):
        e['act_gambling'].pop(k)
    e['act_gambling'].update(test='revenue_share', share={'numerator_classes': ['rev_gambling'], 'denominator': 'total_revenue',
                                                          'comparator': '≥', 'threshold': 0.05})


def _moved(e, m):
    e['act_contraceptives_sale']['share']['threshold'] = 0.05


def _engaged(e, m):
    e['act_lending_predatory'] = {'test': 'revenue_share', 'text': 'predatory lending', 'status': 'defined', 'cites': ['USCCB-C6'], 'share': {
        'numerator_classes': ['rev_lending_high_cost'], 'denominator': 'total_revenue', 'comparator': '≥', 'threshold': 0.10}}


def _old(e, m):
    m['criteria']['edition'] = '2021-11'


OWN = [('upgraded-test', _upgraded, 'current'), ('limit-moved', _moved, 'limit_quoted'), ('limit-moved (verdict)', _moved, 'current'),
       ('engagement-as-exclusion', _engaged, 'will_not_invest'), ('old-edition', _old, 'edition_matches')]


def found(pkg):
    return {r for r, _ in rules(pkg)} | {x[1:].split(')')[0] for x in fb.check(pkg)[0]}


def main():
    ok = run_eval(PKG, MUTANTS) == 0
    for r, why in rules(PKG):
        ok = False
        print(f'  REFUSED ({r}) {why}')
    clean = found(PKG)
    ok &= not clean
    print(f"  {'ok ' if not clean else 'BAD'} every exclusion quotes \"will not invest in\", the limit is the quoted one, the edition matches, the fixtures are current")
    with tempfile.TemporaryDirectory() as td:
        for name, do, rule in OWN:
            d = Path(td) / name.replace(' ', '-') / PKG.parent.name / PKG.name
            shutil.copytree(PKG, d)
            b, m = (json.loads((d / f).read_text()) for f in ('blocks.json', 'manifest.json'))
            do(next(v for v in b['values'] if v['block'] == 'B7')['entries'], m)
            (d / 'blocks.json').write_text(json.dumps(b, ensure_ascii=False))
            (d / 'manifest.json').write_text(json.dumps(m, ensure_ascii=False))
            hit = rule in found(d)
            ok &= hit
            print(f"  {'ok ' if hit else 'BAD'} mutant {name} refused ({rule})")
    print(f'usccb-sri eval: {"PASS" if ok else "FAIL"}')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
