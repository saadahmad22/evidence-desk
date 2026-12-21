#!/usr/bin/env python3
"""criteria/fixture_bar.py: the content bar's fixture part (DESIGN.md §8.3 step 11, P5; OQ 7, chosen), offline, no model.

The bar: every set package carries at least five fixture companies, one `SPLIT` and one all-N/A. A package's fixtures live
in its own `fixtures/cases.json` (DESIGN.md §2.1's `fixtures/` folder), in the shape of `criteria/tests/cases.json`: a
`companies` map (invented `EX-` names, every figure invented) and `cases`, each naming its company, its sets, its policy
and the result `criteria/evaluate.py` computes on the real packages.

Usage:  python3 criteria/fixture_bar.py [criteria/sets/<id>/<ver>/ ...]   every package under criteria/sets/ by default;
                                                                          exit 0 every package meets the bar, 1 any refused
        python3 criteria/fixture_bar.py --show <pkg>                      each case's computed result, as the file stores it
        python3 criteria/fixture_bar.py --selftest                        the real packages pass, and each mutant is refused

What the bar counts, each from the result evaluate.py computes now (never from a label the file declares):
  companies  at least five distinct fixture companies run under the package alone (`sets` is the package, policy single)
  split      at least one case with the package beside another package on main, under `all`, whose combined status is
             `SPLIT·<ids>`. A SPLIT is a status of two or more sets (DESIGN.md §3.7): one set alone never splits. Inside one
             set, an open term read both ways (`both readings`, candidate windows) that straddles its line is `BORDERLINE`
             (hold, never add), so a package's SPLIT fixture is one company read under it and one other package, the
             package on one side of the split
  all_na     at least one case under the package alone whose every test is `N/A·<reason>` (and so its combined status)
  a layer   a package whose blocks.json says `extends` (topic-rulings on dic-screen, DESIGN.md §3.6) is never applied alone
             (evaluate.py refuses it), so its "alone" is the layer on its parent, one column (`dic-screen + topic-rulings`),
             and its SPLIT is that column beside another package; the layer is merged exactly as evaluate.py merges it.
             At least one case must give a result different from the parent alone (rule `layer`), or the fixtures never
             show the layer at work
And what every fixture must be:
  invented   every company name starts `EX-` and its `about` says invented (no real-company fixture is in criteria/)
  current    every case's stored `combined`, lead statuses and tests equal what evaluate.py computes: a stale fixture is
             refused, and a fixture is changed only with the result it now gives, never to pass the bar
  scoped     every case names the package, and every other set it names is a package under criteria/sets/
"""
import copy
import json
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import evaluate as ev  # noqa: E402

MIN_COMPANIES = 5
SETS_ROOT = HERE / 'sets'


def packages(root=SETS_ROOT):
    return sorted(p.parent for p in Path(root).glob('*/*/blocks.json'))


def parent_of(pkg):
    """A layer's parent id (`extends`, DESIGN.md §3.6), or None for a set that stands alone."""
    ext = json.loads((Path(pkg) / 'blocks.json').read_text()).get('extends')
    return ext.split('@')[0] if ext else None


def compute(pkg, case, root):
    """The case's result on the real packages: the package itself from its own folder, every other set from root. A layer
    is merged onto its parent (which the case must name) exactly as evaluate.py does, and its column is the parent's."""
    own = ev.load_set(pkg) if pkg is not None else None
    others = [s for s in case['sets'] if own is None or s != own.id]
    found = ev.find_sets(root, others) if others else {}
    sets = ev.layer_sets(dict(found, **{own.id: own})) if own is not None else found
    leads = [s for s in case['sets'] if s in sets]
    sets = {s: sets[s] for s in leads}
    if case.get('policy') == 'single' or len(leads) == 1:
        tree, thr = ('all', [('leaf', leads[0])], False), None
    else:
        tree, thr = ev.check_policy(case['policy'], leads)
        tree = ev.expand_bare(tree, leads)
    r = ev.Ev(sets, tree, thr, bool(case.get('held'))).run(json.loads(json.dumps(case['_company'])))
    return {'combined': r['combined'],
            'leads': {s: x['status'] for s, x in r['leads'].items()},
            'tests': {s: {f"{t['block']}/{t['test']}": t['status'] for t in x.get('tests') or []}
                      for s, x in r['leads'].items()}}


def check(pkg, root=SETS_ROOT, show=False):
    """-> (refusals, counts). Each refusal is `(<rule>) <why>`."""
    pkg = Path(pkg).resolve()
    out = []
    r = lambda rule, msg: out.append(f'({rule}) {msg}')
    sid = json.loads((pkg / 'blocks.json').read_text())['set'].split('@')[0]
    f = pkg / 'fixtures' / 'cases.json'
    counts = {'companies': 0, 'split': [], 'all_na': []}
    if not f.is_file():
        r('companies', f'{sid}: no fixtures/cases.json (the bar: {MIN_COMPANIES} fixture companies, one SPLIT, one all-N/A)')
        return out, counts
    fx = json.loads(f.read_text())
    cos = fx.get('companies') or {}
    for name, co in cos.items():
        if not name.startswith('EX-') or 'invented' not in str(co.get('about', '')):
            r('invented', f'{name}: a fixture company is named EX-<n> and its about says invented (every figure invented)')
    on_main = {p.parent.name for p in packages(root)}
    alone, shown, moved = set(), [], []
    par = parent_of(pkg)
    for c in fx.get('cases') or []:
        cid = c.get('id', '?')
        if c.get('company') not in cos:
            r('scoped', f'{cid}: company {c.get("company")!r} is not in this file\'s companies'); continue
        if sid not in c.get('sets', []):
            r('scoped', f'{cid}: the case does not name {sid}'); continue
        missing = [s for s in c['sets'] if s != sid and s not in on_main]
        if missing:
            r('scoped', f'{cid}: {", ".join(missing)} is not a package under criteria/sets/'); continue
        try:
            got = compute(pkg, dict(c, _company=cos[c['company']]), root)
        except (Exception, SystemExit) as x:   # a crash is a refused fixture, never a skipped one
            r('current', f'{cid}: evaluate.py crashed: {type(x).__name__}: {x}'); continue
        shown.append(dict({k: c[k] for k in ('id', 'company', 'sets', 'policy')}, **got))
        if par:   # the same case on the parent without the layer: does the layer move this result?
            try:
                bare = compute(None, dict(c, sets=[s for s in c['sets'] if s != sid], _company=cos[c['company']]), root)
                if bare != got:
                    moved.append(cid)
            except (Exception, SystemExit):
                pass
        for k in ('combined', 'leads', 'tests'):
            if c.get(k) != got[k]:
                r('current', f'{cid}: {k} is {json.dumps(got[k], ensure_ascii=False)}, the file says '
                             f'{json.dumps(c.get(k), ensure_ascii=False)}')
        unit = [par, sid] if par else [sid]          # a layer's "alone" is the layer on its parent (never applied alone)
        lead = par or sid
        single = sorted(c['sets']) == sorted(unit)
        if single:
            alone.add(c['company'])
            tests = list(got['tests'].get(lead, {}).values())
            if tests and all(t.startswith('N/A') for t in tests) and got['combined'].startswith('N/A'):
                counts['all_na'].append(cid)
        elif len([s for s in c['sets'] if not (par and s == sid)]) >= 2 and c.get('policy') == 'all' and got['combined'].startswith('SPLIT·'):
            counts['split'].append(cid)
    counts['companies'] = len(alone)
    if counts['companies'] < MIN_COMPANIES:
        r('companies', f'{sid}: {counts["companies"]} fixture companies run under it alone (the bar is {MIN_COMPANIES})')
    if not counts['split']:
        r('split', f'{sid}: no case beside another package under `all` computes SPLIT')
    if par and not moved:
        r('layer', f'{sid}: no case gives a result different from {par} alone: a layer\'s fixtures show at least one '
                   'figure the layer moves')
    counts['layer_moved'] = moved
    if not counts['all_na']:
        r('all_na', f'{sid}: no case under it alone computes every test N/A')
    if show:
        print(json.dumps(shown, indent=1, ensure_ascii=False))
    return out, counts


def report(pkg, root=SETS_ROOT, quiet=False):
    bad, n = check(pkg, root)
    if not quiet:
        name = Path(pkg).resolve()
        print(f"{'REFUSED' if bad else 'PASS'} {name.parent.name}@{name.name}: {n['companies']} fixture companies, "
              f"SPLIT {','.join(n['split']) or 'none'}, all-N/A {','.join(n['all_na']) or 'none'}")
        for x in bad:
            print(f'  {x}')
    return bad


# ---------------------------------------------------------------- the self-test: the real packages, then each mutant
def _drop_alone(fx, keep):
    """Keep `keep` companies run alone (the all-N/A one and the SPLIT ones kept), drop the other single-set cases."""
    alone = [c['company'] for c in fx['cases'] if _single(fx, c)]
    must = {c['company'] for c in fx['cases'] if _single(fx, c) and all(
        v.startswith('N/A') for v in next(iter(c['tests'].values())).values())}
    kept = list(must) + [x for x in dict.fromkeys(alone) if x not in must]
    kept = set(kept[:keep])
    fx['cases'] = [c for c in fx['cases'] if not _single(fx, c) or c['company'] in kept]


def _single(fx, c):
    """The case runs the package alone: the set itself, or a layer on its parent (fx['_unit'], set by the self-test)."""
    return sorted(c['sets']) == sorted(fx['_unit'])


MUTANTS = [   # (name, the rule that must refuse it, the edit to one package's fixtures)
    ('four-fixtures', 'companies', lambda fx: _drop_alone(fx, 4)),
    ('no-split', 'split', lambda fx: fx.update(cases=[c for c in fx['cases'] if _single(fx, c)])),
    ('no-all-na', 'all_na', lambda fx: fx.update(cases=[c for c in fx['cases'] if not (
        _single(fx, c) and all(v.startswith('N/A') for v in next(iter(c['tests'].values())).values()))])),
    ('split-declared-not-computed', 'split', lambda fx: [c.update(policy='waterfall: ' + ' > '.join(
        x for x in c['sets'] if x not in fx['_layers'])) for c in fx['cases'] if not _single(fx, c)]),
    ('stale-status', 'current', lambda fx: fx['cases'][0].update(combined='FAIL' if fx['cases'][0]['combined'] != 'FAIL'
                                                                  else 'PASS')),
    ('real-name', 'invented', lambda fx: fx['companies'].update({'ACME': dict(next(iter(fx['companies'].values())),
                                                                              about='a company')})),
    ('set-not-on-main', 'scoped', lambda fx: next(c for c in fx['cases'] if not _single(fx, c))['sets'].append('no-such-set')),
]
def _layer_inert(fx):
    """Keep only the cases whose companies the layer does not move (EX-TR1 clears with room, EX-TR6 has no figure)."""
    keep = {'EX-TR1', 'EX-TR6'} & set(fx['companies'])
    fx['cases'] = [c for c in fx['cases'] if c['company'] in keep]


LAYER_MUTANTS = [   # a layer package only
    ('layer-without-parent', 'current', lambda fx: [c.update(sets=[fx['_sid']]) for c in fx['cases'][:1]]),
    ('layer-moves-nothing', 'layer', _layer_inert),
]


def selftest():
    ok = n = 0
    def t(label, cond):
        nonlocal ok, n
        n += 1; ok += bool(cond); print(f"  {'ok ' if cond else 'BAD'} {label}")
    pk = packages()
    t(f'{len(pk)} packages under criteria/sets/, at least the three of step 3', len(pk) >= 3)
    for p in pk:
        bad, c = check(p)
        t(f'{p.parent.name}@{p.name} meets the bar: {c["companies"]} companies, SPLIT {",".join(c["split"]) or "none"}, '
          f'all-N/A {",".join(c["all_na"]) or "none"}', not bad)
    with tempfile.TemporaryDirectory() as td:
        for p in pk:
            par = parent_of(p)
            for name, rule, edit in MUTANTS + (LAYER_MUTANTS if par else []):
                root = Path(td) / f'{p.parent.name}-{name}'
                shutil.copytree(SETS_ROOT, root)
                q = root / p.parent.name / p.name
                f = q / 'fixtures' / 'cases.json'
                fx = json.loads(f.read_text())
                fx.update(_sid=p.parent.name, _unit=[par, p.parent.name] if par else [p.parent.name],
                          _layers=[p.parent.name] if par else [])
                edit(fx)
                for k in ('_sid', '_unit', '_layers'):
                    fx.pop(k)
                f.write_text(json.dumps(fx, indent=1, ensure_ascii=False))
                bad, _ = check(q, root)
                t(f'mutant {name} on {p.parent.name} refused ({rule})', any(x.startswith(f'({rule})') for x in bad))
        # a package with no fixtures folder at all is refused
        root = Path(td) / 'none'
        shutil.copytree(SETS_ROOT, root)
        q = root / pk[0].parent.name / pk[0].name
        shutil.rmtree(q / 'fixtures')
        t(f'mutant no-fixtures-folder on {pk[0].parent.name} refused (companies)',
          any(x.startswith('(companies)') for x in check(q, root)[0]))
    # a layer's fixtures are computed with the layer merged: evaluate.py's own layer-ignored mutant makes them stale
    for p in [q for q in pk if parent_of(q)]:
        was, ev.MUTANT = ev.MUTANT, 'layer-ignored'
        try:
            bad, _ = check(p)
        finally:
            ev.MUTANT = was
        t(f'evaluate.py mutant layer-ignored makes {p.parent.name}\'s fixtures stale (current)',
          any(x.startswith('(current)') for x in bad))
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--show']:
        check(argv[1], show=True)
        return 0
    pk = [Path(a) for a in argv] or packages()
    bad = sum(bool(report(p)) for p in pk)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
