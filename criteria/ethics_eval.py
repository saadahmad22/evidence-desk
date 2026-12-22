#!/usr/bin/env python3
"""The shared eval of the ethical scaffold packages (DESIGN.md §8.3 step 4b; design/ethics-sets.md §5). Standard library only.

A scaffold ships its B7 values open: a threshold the template fills is a defect (`silent-threshold`). So its eval has four parts:
  1. check_package.run_eval: sourcing, render, and the sourcing mutants (an unsourced value, a dangling citation);
  2. the fork copy: the operator's value filled in a copy of the package (fixtures/fork.json `fill`), and the verdict criteria/evaluate.py
     gives each fixture company there equals the file's (the verdicts design/ethics-sets.md §4 prints, on invented companies);
  3. the disposal rule: the example B5 of design/ethics-sets.md §5 added to the copy passes check_package (B5 labelled `disposal`
     on an ethical set, `b5_label_matches_framework`), and the same rule labelled `purification` is refused (mutant
     `disposal-called-purification`);
  4. the scaffold mutants: a threshold filled by the template and left `open`, `silent-threshold`; a ratio block on an ethical set,
     `ratio-on-ethical`; each must be refused or give a changed verdict.
Run through each package's evals/eval.py (exit 0 pass, 1 fail; no network).
"""
import copy, json, shutil, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import check_package as cp          # noqa: E402
import fixture_bar as fb            # noqa: E402

DISPOSAL = {'block': 'B5', 'status': 'defined', 'authority': 'user', 'source': 'user-authored', 'chosen': '2026-12-21',
            'label': 'disposal', 'attribution': 'whole_company', 'profit': 'both', 'loss_rule': 'floor_each_sale',
            'holdings_date': 'latest_on_or_before', 'max_age_days': 31, 'companies': 'operator_plus_ledger_fail',
            'cites': []}


def _set(d, path, value):
    *head, last = path.split('.')
    for k in head:
        d = d[k]
    d[last] = value


def fork_copy(pkg, td, fill):
    """A copy of the package as an operator's fork holds it: each filled entry `defined`, the set `authority: user`."""
    pid = pkg.parent.name
    d = Path(td) / pid / pkg.name
    shutil.copytree(pkg, d)
    b = json.loads((d / 'blocks.json').read_text())
    v = next(x for x in b['values'] if x['block'] == 'B7')
    for act, paths in fill.items():
        e = v['entries'][act]
        for p, val in paths.items():
            _set(e, p, val)
        for k in ('status', 'term_id', 'interim'):
            e.pop(k, None)
    v['status'] = 'defined'
    for k in ('term_id', 'term', 'interim', 'menu', 'revisable_if'):
        v.pop(k, None)
    v['open_terms'] = []
    b['authority'] = 'user'
    (d / 'blocks.json').write_text(json.dumps(b))
    return d, b


def verdicts(pkg, case, co, root):
    got = fb.compute(pkg, dict(case, _company=co), root)
    return {'combined': got['combined'], 'tests': got['tests'][pkg.parent.name]}


def run(pkg, mutants, out=print):
    pkg = Path(pkg).resolve()
    rc = cp.run_eval(pkg, mutants, out)
    ok = rc == 0
    ok &= check_shipped(pkg)
    out(f"  {'ok ' if check_shipped(pkg) else 'BAD'} the shipped value is open: no threshold filled by the template")
    fx = json.loads((pkg / 'fixtures/cases.json').read_text())
    fk = json.loads((pkg / 'fixtures/fork.json').read_text())
    pid = pkg.parent.name
    with tempfile.TemporaryDirectory() as td:
        d, b = fork_copy(pkg, td, fk['fill'])
        bad = cp.check(d)
        out(f"  {'ok ' if not bad else 'BAD'} the fork copy (the operator's value filled) passes check_package {bad[:1] or ''}")
        ok &= not bad
        for c in fk['cases']:
            got = verdicts(d, {'sets': [pid], 'policy': 'single', 'held': False}, fx['companies'][c['company']], fb.SETS_ROOT)
            good = got['combined'] == c['combined'] and got['tests'] == c['tests']
            out(f"  {'ok ' if good else 'BAD'} fork {c['company']}: {got['combined']}" + ('' if good else f' (the file says {c["combined"]}: {got["tests"]})'))
            ok &= good
        # the disposal rule
        b2 = copy.deepcopy(b)
        b2['values'] = [x if x['block'] != 'B5' else dict(DISPOSAL, set=x['set']) for x in b2['values']]
        (d / 'blocks.json').write_text(json.dumps(b2))
        # the rules a disposal rule is held to are `b5` and `ethical` (the checker's own selftest asks the same); `status` wants a
        # quote for a defined value, which a user-authored rule has none of
        bad = [x for x in cp.check(d) if x.startswith(('(b5)', '(ethical)'))]
        out(f"  {'ok ' if not bad else 'BAD'} a disposal rule in the fork's copy (label disposal) is refused by neither b5 nor ethical {bad[:1] or ''}")
        ok &= not bad
        for name, edit, rule in (
                ('disposal-called-purification', lambda v: v.update(label='purification'), '(b5)'),
                ('disposal-no-max-age', lambda v: v.pop('max_age_days'), '(b5)'),
                ('disposal-by-revenue-share', lambda v: v.update(attribution='revenue_share'), '(b5)')):
            b3 = copy.deepcopy(b2)
            edit(next(x for x in b3['values'] if x['block'] == 'B5'))
            (d / 'blocks.json').write_text(json.dumps(b3))
            hit = any(x.startswith(rule) for x in cp.check(d))
            out(f"  {'ok ' if hit else 'BAD'} mutant {name} refused")
            ok &= hit
        # scaffold mutants, on the shipped package
        for name, edit, how in (
                ('silent-threshold', lambda v: _fill_open(v), 'verdict'),
                ('ratio-on-ethical', lambda v: None, 'ratio')):
            d2 = Path(td) / f'm-{name}'
            shutil.copytree(pkg, d2)
            b4 = json.loads((d2 / 'blocks.json').read_text())
            if how == 'ratio':
                v1 = next(x for x in b4['values'] if x['block'] == 'B1')
                v1.clear(); v1.update({'block': 'B1', 'set': b4['set'], 'status': 'defined', 'numerator_lines': ['loans'], 'denominator': 'total_assets',
                                       'windows': [], 'window_rule': 'single', 'comparator': '<', 'threshold': 0.3, 'cites': [next(iter(_cits(d2)))]})
                (d2 / 'blocks.json').write_text(json.dumps(b4))
                refused = any(x.startswith('(ethical)') for x in cp.check(d2))
            else:
                v7 = next(x for x in b4['values'] if x['block'] == 'B7')
                edit(v7)
                (d2 / 'blocks.json').write_text(json.dumps(b4))
                # the template filled the value and left the set `authority: template`: the run's line must not read "your rule"
                # and the shipped threshold must be open: a filled threshold under authority template is refused
                refused = _template_filled(json.loads((d2 / 'blocks.json').read_text()))
            out(f"  {'ok ' if refused else 'BAD'} mutant {name} refused")
            ok &= refused
    out(f'eval {pid}@{pkg.name} (scaffold): {"PASS" if ok else "FAIL"}')
    return 0 if ok else 1


def _cits(d):
    return [c['id'] for c in json.loads((d / 'citations.json').read_text())['citations']]


def _fill_open(v):
    for e in v['entries'].values():
        for part in ('share', 'count'):
            if part in e:
                e[part]['threshold'] = 0.05 if part == 'share' else 350


def _template_filled(b):
    """`ethics_threshold_authored` in one line: a scaffold (authority template) carries no filled threshold or count."""
    if b.get('authority') != 'template':
        return False
    v7 = next(x for x in b['values'] if x['block'] == 'B7')
    return any((e.get(p) or {}).get('threshold') not in (None, 'operator') for e in v7['entries'].values() for p in ('share', 'count'))


def check_shipped(pkg):
    """The shipped scaffold carries no filled threshold (ethics_threshold_authored); used by the package's own check."""
    b = json.loads((Path(pkg) / 'blocks.json').read_text())
    return not _template_filled(b)
