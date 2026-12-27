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
             An ethical set (blocks.json `framework: ethical`) may carry no ratio test, and only a ratio test has an `N/A` result:
             under it an activity nobody read is held (`ACTIVITY-UNRESOLVED`: hold, never add). So for an ethical set, and for no
             other, the case is one whose every test is held AND whose company has nothing read at all (its record holds only
             its name, its main business and `about`): a hold on an open threshold, the evidence read, is not that case
             A published set that only excludes activities and joins as an overlay (`usccb-sri`: `framework: religious`,
             `binding: overlay`, no ratio block) has no `N/A` test either, so it is read the same way (`exclusions_only`)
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


HOLD = 'ACTIVITY-UNRESOLVED'
NOTHING_READ = {'about', 'main_activity', 'name'}


RATIO_BLOCKS = {'B1', 'B2', 'B3', 'B4', 'B10'}


def exclusions_only(blocks):
    """A set with no ratio test to read `N/A`: an ethical one, or an overlay whose ratio blocks are all written absent."""
    absent = {v.get('block') for v in blocks.get('values') or [] if v.get('status') == 'absent'}
    return blocks.get('framework') == 'ethical' or (blocks.get('binding') == 'overlay' and RATIO_BLOCKS <= absent)


def bar_kind(blocks):
    """The framework `all_unread` reads: `ethical` for every set that only excludes."""
    return 'ethical' if exclusions_only(blocks) else blocks.get('framework')


def all_unread(framework, co, tests, combined):
    """Is this case the one with every test unread? Every test `N/A`; for an ethical set, every test held on a company with
    nothing read (the docstring's all_na). A PASS is never it, whatever the framework."""
    if not tests:
        return False
    if all(t.startswith('N/A') for t in tests) and combined.startswith('N/A'):
        return True
    return framework == 'ethical' and not set(co) - NOTHING_READ and all(t == HOLD for t in tests) and combined == HOLD


def own_set(pkg):
    """The operator's own set (`authority: user`: a scaffold filled in this fork, or a tuned edition). It is no release, never
    leaves the fork (DESIGN.md §3.3a) and gives the operator's verdicts, not the ones the shipped fixtures print."""
    return json.loads((Path(pkg) / 'blocks.json').read_text()).get('authority') == 'user'


def packages(root=SETS_ROOT):
    """The packages held to the bar: every one but the operator's own."""
    return sorted(p.parent for p in Path(root).glob('*/*/blocks.json') if not own_set(p.parent))


def own_sets(root=SETS_ROOT):
    return sorted(p.parent for p in Path(root).glob('*/*/blocks.json') if own_set(p.parent))


def shared_template(root=SETS_ROOT):
    """Is this the shared template (or a public copy of it), whose .gitignore still has the template-only block? Setup removes
    that block from a private copy. Here an operator's own set would be published, and would dodge the bar: refused."""
    g = Path(root).resolve().parents[1] / '.gitignore'
    return g.is_file() and '# --- template-only ignores ---' in g.read_text()


def report_own(root=SETS_ROOT):
    """One line per own set; returns how many are refused."""
    own, shared = own_sets(root), shared_template(root)
    for p in own:
        print(f"{'REFUSED' if shared else 'OWN'} {p.parent.name}@{p.name}: " +
              ('an operator\'s own set (authority: user) in the shared template' if shared else "the operator's own set, no release: the bar is not for it"))
    return len(own) if shared else 0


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
    blocks = json.loads((pkg / 'blocks.json').read_text())
    sid, framework = blocks['set'].split('@')[0], bar_kind(blocks)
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
            if all_unread(framework, cos[c['company']], tests, got['combined']):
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
        r('all_na', f'{sid}: no case under it alone computes every test N/A' + (
            ', or holds every test on a company with nothing read' if framework == 'ethical' else ''))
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
    must = {c['company'] for c in fx['cases'] if _unread(fx, c)}
    kept = list(must) + [x for x in dict.fromkeys(alone) if x not in must]
    kept = set(kept[:keep])
    fx['cases'] = [c for c in fx['cases'] if not _single(fx, c) or c['company'] in kept]


def _single(fx, c):
    """The case runs the package alone: the set itself, or a layer on its parent (fx['_unit'], set by the self-test)."""
    return sorted(c['sets']) == sorted(fx['_unit'])


def _unread(fx, c):
    return _single(fx, c) and all_unread(fx['_framework'], fx['companies'][c['company']], list(next(iter(c['tests'].values())).values()),
                                         c['combined'])


MUTANTS = [   # (name, the rule that must refuse it, the edit to one package's fixtures)
    ('four-fixtures', 'companies', lambda fx: _drop_alone(fx, 4)),
    ('no-split', 'split', lambda fx: fx.update(cases=[c for c in fx['cases'] if _single(fx, c)])),
    ('no-all-na', 'all_na', lambda fx: fx.update(cases=[c for c in fx['cases'] if not _unread(fx, c)])),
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


def _sandbox(root, p):
    """A sets folder with its own copy of package p, to be edited, and every other set linked: -> the copy."""
    root.mkdir()
    for d in SETS_ROOT.iterdir():
        if d.name != p.parent.name:
            (root / d.name).symlink_to(d)
    shutil.copytree(p.parent, root / p.parent.name)
    return root / p.parent.name / p.name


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
    with tempfile.TemporaryDirectory() as td:                # the operator's own set, in a private copy and in the shared template
        import contextlib
        import io
        for ign, marked, want in (('', True, 0), ('# --- template-only ignores ---\n', True, 1), ('# --- template-only ignores ---\n', False, 0)):
            root = Path(tempfile.mkdtemp(dir=td)) / 'criteria/sets'
            d = root / 'eth-x/0.1.0'
            d.mkdir(parents=True)
            (d / 'blocks.json').write_text(json.dumps({'authority': 'user' if marked else 'template'}))
            (root.parents[1] / '.gitignore').write_text(ign)
            with contextlib.redirect_stdout(io.StringIO()) as o:
                n_bad = report_own(root)
            t(f"{'an own set' if marked else 'no own set'} in {'the shared template' if ign else 'a private copy'}: {n_bad} refused",
              n_bad == want and (packages(root) == []) == marked and ('OWN' in o.getvalue()) == (marked and not ign))
    with tempfile.TemporaryDirectory() as td:
        # One copy of the sets for every fault: a fault changes one cases.json, and its own bytes go back before the next one.
        root = Path(td) / 'sets'
        shutil.copytree(SETS_ROOT, root)
        for p in pk:
            par = parent_of(p)
            q = root / p.parent.name / p.name
            f = q / 'fixtures' / 'cases.json'
            shipped = f.read_bytes()
            for name, rule, edit in MUTANTS + (LAYER_MUTANTS if par else []):
                fx = json.loads(shipped)
                fx.update(_framework=bar_kind(json.loads((q / 'blocks.json').read_text())), _sid=p.parent.name, _unit=[par, p.parent.name] if par else [p.parent.name],
                          _layers=[p.parent.name] if par else [])
                edit(fx)
                for k in ('_framework', '_sid', '_unit', '_layers'):
                    fx.pop(k)
                f.write_text(json.dumps(fx, indent=1, ensure_ascii=False))
                bad, _ = check(q, root)
                f.write_bytes(shipped)
                t(f'mutant {name} on {p.parent.name} refused ({rule})', any(x.startswith(f'({rule})') for x in bad))
        # a package with no fixtures folder at all is refused
        root = Path(td) / 'none'
        q = _sandbox(root, pk[0])
        shutil.rmtree(q / 'fixtures')
        t(f'mutant no-fixtures-folder on {pk[0].parent.name} refused (companies)',
          any(x.startswith('(companies)') for x in check(q, root)[0]))
        # the ethical sets' all-unread case: a hold on everything, nothing read. It is theirs alone, and it is never a PASS
        eth = [p for p in pk if exclusions_only(json.loads((p / 'blocks.json').read_text()))]
        t(f'{len(eth)} sets that only exclude under criteria/sets/, at least one to try the exception on', bool(eth))
        for p in eth:
            root = Path(td) / f'{p.parent.name}-as-religious'
            q = _sandbox(root, p)
            b = json.loads((q / 'blocks.json').read_text())
            (q / 'blocks.json').write_text(json.dumps(dict(b, framework='religious', binding='screen')))
            t(f'{p.parent.name} called a religious screen: a hold on every test no longer counts (all_na)',
              any(x.startswith('(all_na)') for x in check(q, root)[0]))
            fx = json.loads((p / 'fixtures/cases.json').read_text())
            fx.update(_framework='ethical', _unit=[p.parent.name])
            co = [c['company'] for c in fx['cases'] if _unread(fx, c)]
            t(f'{p.parent.name}: a company with figures read, held on an open threshold, is not its all-unread case',
              len(co) == 1 and not set(fx['companies'][co[0]]) - NOTHING_READ)
            # the engine broken so that the company nobody read reads PASS, the file re-stored to match it: still refused
            was = ev.Ev.compute
            ev.Ev.compute = lambda self, *a, **k: ('PASS', 'planted') if was(self, *a, **k) else None
            try:
                f = q / 'fixtures/cases.json'
                (q / 'blocks.json').write_text(json.dumps(b))
                fy = json.loads(f.read_text())
                for c in fy['cases']:
                    c.update(compute(q, dict(c, _company=fy['companies'][c['company']]), root))
                f.write_text(json.dumps(fy, ensure_ascii=False))
                bad = check(q, root)[0]
            finally:
                ev.Ev.compute = was
            t(f'{p.parent.name}: a company nobody read that reads PASS is refused (all_na), nothing else in the way',
              any(x.startswith('(all_na)') for x in bad) and not any(x.startswith('(current)') for x in bad))
        rel = {'about': 'invented', 'main_activity': 'other'}
        t('a hold on every test under a religious set, or with no framework named, is not the all-unread case',
          not all_unread('religious', rel, [HOLD], HOLD) and not all_unread(None, rel, [HOLD], HOLD) and all_unread('ethical', rel, [HOLD], HOLD))
        gone = [{'block': x, 'status': 'absent'} for x in sorted(RATIO_BLOCKS)]
        t('only an overlay with every ratio block absent is read as an ethical set is',
          exclusions_only({'framework': 'religious', 'binding': 'overlay', 'values': gone})
          and not exclusions_only({'framework': 'religious', 'values': gone})
          and not exclusions_only({'framework': 'religious', 'binding': 'overlay', 'values': gone[1:]})
          and not exclusions_only({'framework': 'religious', 'binding': 'overlay', 'values': gone[1:] + [{'block': 'B1', 'status': 'defined'}]}))
        t('one test held and one passed, or no test at all, is not the all-unread case',
          not all_unread('ethical', rel, [HOLD, 'PASS'], HOLD) and not all_unread('ethical', rel, [], 'PASS'))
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
    bad = sum(bool(report(p)) for p in pk) + (0 if argv else report_own())
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
