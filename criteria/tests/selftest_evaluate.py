#!/usr/bin/env python3
"""evaluate.py's self-test (design/criteria-detail.md §7; DESIGN.md §8.3 step 4).

Runs, on the fixture sets in tests/sets/ (the values the design states, nothing more):
  - every case of tests/cases.json: the combined status, the DIFFERS lines (with `against`), and lead statuses;
  - the policy-line checks (`--check-policy`'s exits), the ranked-ethics variant and `+local`;
  - `resolve`'s eight-row table, each source exact;
  - `summary_line`'s four lines, byte for byte;
  - `--plan` lines the mutants turn on; B6 under nesting; the at-buy case; conduct under the grouped example;
then every mutant in MUTANTS, each of which must fail the case the design names for it (and is reported by name).
Exit 0 only when every check passes and every mutant is caught.

`--real` (no gate) runs the same cases on the step-3 packages in criteria/sets/ where every set exists, and prints each
difference from the design's expected result, with the package field that causes it.
"""
import importlib
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FIX = HERE / 'sets'
sys.path.insert(0, str(ROOT))

D, F, A = 'dic-screen', 'fcna', 'aaoifi-ss21'

# each mutant -> the checks that must catch it (the design's "Caught by" column)
MUTANTS = {
    'loss-line-offsets': ['case:ex-net-dic'],
    # duet 24b: a figure or word that cannot be read is held, never a pass
    'b7-negative-revenue-passes': ['unread:negative-revenue'],
    'main-activity-any-word': ['unread:main-activity-word', 'unread:main-activity-null', 'unread:main-activity-empty'],
    'unknown-line-dropped': ['unread:line-name'],
    'b4-book-over-total-passes': ['unread:non-liquid-over-total'],
    'unread-funds-are-zero': ['unread:funds-null', 'unread:funds-absent'],
    'denominator-smaller-of': ['denom:larger-of'],
    'nonpositive-base-passes': ['case:ex-neg-dic'],
    'missing-window-hides-fail': ['case:ex-win1-dic', 'case:ex-win3-dic'],
    'missing-window-passes': ['case:ex-win2-dic'],
    'waterfall-hides-differs': ['case:ex-co6-wf'],
    'waterfall-no-fallthrough': ['case:ex-co4-wf-fcna', 'plan:ex-co6-b4'],
    'waterfall-open-term-kept': ['case:ex-co6c-wf'],
    'waterfall-not-sourced-kept': ['case:ex-co6d-wf'],
    'waterfall-block-unit': ['case:ex-co7-wf-dic', 'case:ex-co6-wf'],
    'differs-on-value': ['case:ex-co6e-wf'],
    'ranking-unchecked': ['policy:waterfall: fcna', 'policy:waterfall: fcna > fcna', 'policy:waterfall: fcna > ethics-defence'],
    'nested-group-flattened': ['case:ex-co8-nested'],
    'nested-differs-dropped': ['case:ex-co8-nested', 'case:ex-co6f-nested'],
    'split-at-depth-dropped': ['case:ex-co8-nested', 'case:ex-co4b-nested'],
    'group-absent-filled': ['case:ex-co4b-nested'],
    'group-needs-all': ['case:ex-co4b-nested', 'plan:ex-co10b-b10'],
    'group-open-kept': ['case:ex-co10-nested'],
    'split-names-lead': ['case:ex-co9-split-names'],
    'nested-ranking-unchecked': ['policy:all(waterfall(fcna > ethics-defence), dic-screen, aaoifi-ss21)',
                                 'policy:all(waterfall(fcna > waterfall(dic-screen > psx-meezan)), aaoifi-ss21)'],
    'at-buy-nesting-dropped': ['atbuy:ex-co8'],
    'b4b-one-field': ['case:ex-co9-psx-below'],
    'lower-group-one-member': ['case:ex-co10b-lower-group'],
    'b6-group-lenient': ['b6:ex-co11'],
    'thresholds-ignored': ['case:ex-co10c-separate-buy', 'case:ex-co10c-both-held'],
    'pooled-unread-is-zero': ['b7:pooled-line-unread', 'b7:pooled-nothing-read'],
    'pooled-null-is-zero': ['b7:pooled-null-line'],
    'share-null-is-zero': ['b7:share-null-line'],
    'pooled-interest-by-segments': ['b7:pooled-interest-unread'],
    'pooled-each-alone': ['b7:pooled-together-over'],
    'pooled-open-dropped': ['b7:pooled-open-line-splits', 'b7:pooled-total-may-overlap'],
    'pooled-unread-hides-fail': ['b7:pooled-over-already'],
    'pooled-no-line-passes': ['b7:pooled-no-line-listed'],
    # step 4b part 1
    'overlay-dropped': ['case:ex-co6b-wf', 'case:ex-eth1-dic', 'case:ex-eth1-overlays-only'],
    'ranked-left-on-overlays': ['case:ex-eth1-ranked', 'ranked:on-overlays-too'],
    'numerator-unapplied-passes': ['gap:numerator-unapplied-tkbb-shares'],
    'numerator-open-passes': ['gap:numerator-unscreened-nifty-tasis', 'gap:numerator-unscreened-psx-meezan'],
    'b4-market-read-as-book': ['gap:plain-floor-at-market', 'gap:plain-floor-priced-below'],
    'b4-liabilities-dropped': ['gap:plain-floor-at-market'],
    'lease-rows-dropped': ['gap:plain-lease-unsplit'],
    'b11-stale-read': ['case:ex-eth5-stale', 'b11:age-past-limit'],
    'b7-scope-ignored': ['case:ex-eth3-look-through', 'b7:controlled-funds-counted'],
    'b11-near-match-failed': ['case:ex-eth5-near'],
    'overlay-relabels-fail': ['case:ex-co4-wf-fail-stays'],
    'b7-readings-one': ['b7:readings-disagree'],
    'b7-description-unread-is-none': ['b7:described-unread'],
    'b7-described-dropped': ['b7:described-not-largest'],
    'b7-not-named-dropped': ['b7:not-named-never-fails'],
    'b7-unclear-is-other': ['b7:unclear-stated', 'b7:unclear-readings'],
    'b7-main-no-tie': ['b7:tie-main-business', 'b7:main-business-taurus-ethical'],
    'b7-no-id-silent': ['gap:b7-no-id-listed'],
    'b7-tie-unread-passes': ['b7:tie-unread', 'b7:producer-unread'],
    # step 6 (row 5d (iii))
    'removed-version-silent': ['removed:pinned-line'],
    'b7-count-extra-ignored': ['b7:count-extra-fails'],
    'b11-look-through-ignored': ['b11:look-through-stake'],
    'b11-categories-ignored': ['b11:category-not-enabled'],
    # step 9a: a layer (topic-rulings on dic-screen)
    'layer-ignored': ['case:ex-co2-dic-tr', 'case:ex-co3-dic-tr'],
    'layer-fills-wrong-way': ['case:ex-co3-dic-tr'],
    'layer-overwrites-parent': ['case:ex-co2-dic-tr'],
    'layer-moves-threshold': ['layer:threshold-refused'],
    'layer-fill-ignored': ['layer:fill-closes-term'],
    # fix round 2: an open term beside a stated value is never hidden (§C5)
    'open-beside-stated-ignored': ['open:psx-b3-gharar', 'open:ftse-b10-cash'],
    'b7-open-sector-ignored': ['open:ftse-b7-sectors'],
    # fix round 1: three fail-open classes
    'b4-basis-leaks': ['gap:b4-basis-no-leak'],
    'tangible-missing-zero': ['gap:tangible-needs-intangibles'],
    'b7-no-entries-passes': ['gap:b7-no-entries-tkbb-shares', 'gap:b7-no-entries-dic-screen'],
    # two parts in one test: `joint_with` (B1+B2) and B3's `expense_lines`, over book equity
    'parts-ignored': ['joint:sum-over-parts-under', 'joint:expenses-counted'],
    'joint-second-part-dropped': ['joint:sum-over-parts-under', 'joint:sum-only-reading'],
    'joint-sum-only': ['joint:sum-over-parts-under', 'joint:expenses-sum-over'],
    'book-equity-sign-ignored': ['joint:no-equity-with-debt', 'joint:no-equity-nothing'],
    'unread-part-passes': ['joint:expense-unread', 'joint:expense-null', 'joint:expense-negative'],
    'null-line-is-zero': ['joint:null-line', 'joint:null-income'],
}

POLICY_TABLE = [  # (line, exit), SETS dic, fcna, aaoifi; OVERLAYS ethics-defence (criteria-detail.md §7)
    ('all', 0),
    ('waterfall: dic-screen > fcna > aaoifi-ss21', 0),
    ('waterfall: all(dic-screen, aaoifi-ss21) > fcna', 0),
    ('all(waterfall(fcna > dic-screen), aaoifi-ss21)', 0),
    ('waterfall: all(dic-screen, aaoifi-ss21) > dic-screen', 2),
    ('waterfall: all(dic-screen) > fcna > aaoifi-ss21', 2),
    ('all(fcna, all(dic-screen, aaoifi-ss21))', 2),
    ('waterfall: waterfall(dic-screen > fcna) > aaoifi-ss21', 2),
    ('waterfall: all(dic-screen, aaoifi-ss21) > ethics-defence', 2),
    ('waterfall: all(dic-screen, fcna)', 2),
    ('waterfall(dic-screen, fcna > aaoifi-ss21)', 2),
    ('all(waterfall(fcna > ethics-defence), dic-screen, aaoifi-ss21)', 2),
    ('all(waterfall(fcna > waterfall(dic-screen > psx-meezan)), aaoifi-ss21)', 2),   # psx-meezan on SETS: for this line
    ('waterfall: all(dic-screen, aaoifi-ss21) > fcna; thresholds: unit', 0),
    ('waterfall: all(dic-screen, aaoifi-ss21) > fcna; thresholds: some', 2),
    ('all (waterfall(fcna>dic-screen) , aaoifi-ss21)', 0),
    ('waterfall : dic-screen > fcna > aaoifi-ss21', 0),                     # spaces inside a keyword are ignored too
    ('all(waterfall (fcna > dic-screen), aaoifi-ss21)', 0),
    ('waterfall: waterfall (dic-screen > fcna) > aaoifi-ss21', 2),
]
RANKING = [  # ranking-unchecked's three exits: SETS fcna, dic-screen; OVERLAYS ethics-defence
    ('waterfall: fcna', 2), ('waterfall: fcna > fcna', 2), ('waterfall: fcna > ethics-defence', 2)]
RANKED = [  # SETS dic, fcna, aaoifi + a ranked ethical set, no OVERLAYS line
    ('ethics-defence', 'all(waterfall(fcna > ethics-defence), dic-screen, aaoifi-ss21)', 0),
    ('ethics-defence', 'waterfall: all(dic-screen, aaoifi-ss21) > ethics-defence', 2),
    ('gpfg-ethics+local', 'all(waterfall(fcna > gpfg-ethics+local), dic-screen, aaoifi-ss21)', 0),
    ('gpfg-ethics+local', 'all(waterfall(fcna > gpfg-ethics+loc), dic-screen, aaoifi-ss21)', 2),
]
RESOLVE = [  # a b c d, source for a, source for c
    ('VxVx', 'own', 'own'), ('AVVV', 'fill from b', 'own'), ('AAVV', 'none', 'own'), ('AAAV', 'fill from d', 'fill from d'),
    ('OAVV', 'fill from d', 'own'), ('OOAA', 'own interim', 'none'), ('AOAO', "b's interim", "d's interim"),
    ('AOVV', 'fill from d', 'own')]
SUMMARY = [
    ('all', 'A company must pass DIC, FCNA and AAOIFI SS-21, each on its own.'),
    ('waterfall: dic-screen > fcna > aaoifi-ss21', 'A company must pass DIC; FCNA fills in only where DIC has no rule, or '
     'leaves a term undefined; AAOIFI SS-21 fills in only where neither of those above has a value (no rule, or a term left '
     'undefined).'),
    ('waterfall: all(aaoifi-ss21, fcna) > dic-screen', 'A company must pass AAOIFI SS-21 and FCNA, each on its own; DIC fills '
     'in only where neither has a rule, or where one leaves a term undefined.'),
    ('all(waterfall(fcna > dic-screen), aaoifi-ss21)', 'A company must pass FCNA, with DIC filling in only where FCNA has no '
     'rule or leaves a term undefined, and AAOIFI SS-21 on its own.'),
]
CONDUCT = {'short_selling': [(D, 'own')], 'interest_cash': [(D, 'own')], 'fractional_shares': [(D, 'own')],
           'margin': [(F, 'own')], 'share_lending_lender': [(F, 'own')], 'share_class': [(F, 'own')], 'derivatives': [(F, 'own')]}


def load_ev():
    import evaluate
    return importlib.reload(evaluate)


LISTS = ROOT.parent / 'TESTS' / 'fixtures' / 'lists'


def patched(ev, cs, patch):
    """A variant of a fixture set (another menu pick, another entity_scope): its one B7 entry updated, nothing else."""
    vals = json.loads(json.dumps(list(cs.values.values())))
    for v in vals:
        if v['block'] == 'B7':
            for e in v['entries'].values():
                e.update(patch)
    return ev.CSet(cs.id, cs.version, cs.display, vals, cs.path, cs.meta)


def run_case(ev, c, companies, root):
    ranked, ovs = c.get('ranked') or [], c.get('overlays') or []
    fix_root = root if all((Path(root) / x).exists() for x in c['sets'] + ovs) else FIX
    sets = ev.find_sets(fix_root, c['sets']) if c['sets'] else {}
    ov = ev.find_sets(FIX if not all((Path(root) / x).exists() for x in ovs) else root, ovs) if ovs else {}
    for sid, pt in (c.get('patch') or {}).items():
        for d in (sets, ov):
            if sid in d:
                d[sid] = patched(ev, d[sid], pt)
    if not c['sets']:
        tree, thr = None, None
    elif c['policy'] == 'single':
        tree, thr = ('all', [('leaf', c['sets'][0])], False), None
    else:
        tree, thr = ev.check_policy(c['policy'], c['sets'], ovs, ranked)
        tree = ev.expand_bare(tree, c['sets'])
    lists = {}
    if c.get('list'):
        for f in sorted(LISTS.glob('*.json')):
            j = ev.load_list(f)
            lists[j['list_id']] = j
    e = ev.Ev(sets, tree, c.get('thresholds') or thr, c['held'], c.get('blocks'), overlays={o: ov[o] for o in ovs},
              lists=lists, today=c.get('today'), ranked=ranked)
    return e, e.run(companies[c['company']])


def case_errors(ev, c, companies, root=FIX):
    try:
        _, r = run_case(ev, c, companies, root)
    except Exception as x:  # a crash is a failed case, never a skipped one
        return [f'crashed: {type(x).__name__}: {x}']
    errs = []
    if r['combined'] != c['combined']:
        errs.append(f"combined {r['combined']} (expected {c['combined']})")
    if c['differs'] is not None:
        got = sorted((d['token'], tuple(d['against'])) for d in r['differs'])
        exp = sorted((d['token'], tuple(d['against'])) for d in c['differs'])
        if got != exp:
            errs.append(f'differs {got} (expected {exp})')
    for lead, blk in (c.get('unscreened') or {}).items():
        if not any(u.startswith(blk) for u in r['leads'].get(lead, {}).get('unscreened', [])):
            errs.append(f"lead {lead} does not list {blk} as unscreened: {r['leads'].get(lead, {}).get('unscreened')}")
    if c.get('screening') and r.get('screening') != c['screening']:
        errs.append(f"screening status {r.get('screening')} (expected {c['screening']})")
    if c.get('header') and r.get('header') != ev.OVERLAYS_ONLY:
        errs.append(f"header {r.get('header')!r} (expected {ev.OVERLAYS_ONLY!r})")
    for sid, want in (c.get('basis') or {}).items():
        got = (r['leads'].get(sid) or (r.get('overlays') or {}).get(sid) or {}).get('basis', '')
        allb = [x for x in [got] if x]
        if not any(b.startswith(want) for b in allb) and not basis_anywhere(r, sid, want):
            errs.append(f'{sid} basis {got!r} (expected {want!r})')
    for lead, st in (c.get('leads') or {}).items():
        if r['leads'].get(lead, {}).get('status') != st:
            errs.append(f"lead {lead} {r['leads'].get(lead, {}).get('status')} (expected {st})")
    return errs


def basis_anywhere(r, sid, want):
    res = r['leads'].get(sid) or (r.get('overlays') or {}).get(sid) or {}
    return any(t['basis'].startswith(want) for t in res.get('tests') or [])


def layer_checks(ev):
    """Step 9a: a layer never applies alone, never sets a threshold, and never re-decides a line its parent classifies."""
    import copy
    res = {}
    d = ev.find_sets(FIX, [D])[D]
    tr = ev.load_set(FIX / 'topic-rulings' / '0.1.0')

    def refused(fn):
        t = copy.deepcopy(tr)
        fn(t.meta['layer_values'])
        try:
            ev.merge_layer(d, t)
        except ev.PolicyError:
            return []
        return ['admitted']
    try:
        ev.layer_sets({'topic-rulings': tr})
        res['layer:no-parent'] = ['a layer with no parent on SETS: was applied alone']
    except ev.PolicyError:
        res['layer:no-parent'] = []
    res['layer:threshold-refused'] = refused(lambda vs: vs[0].update(threshold=0.33))
    res['layer:stated-line-refused'] = refused(lambda vs: vs[1].pop('fills') and vs[1].update(counted=['rev_interest']))
    res['layer:wrong-term-refused'] = refused(lambda vs: vs[0].update(fills='DIC-Q2'))
    res['layer:wrong-edition-refused'] = []
    # a fill with no lines (B8's DIC-Q5) closes the parent's open term and carries its answer
    t = copy.deepcopy(tr)
    t.meta['layer_values'] = [{'block': 'B8', 'fills': 'DIC-Q5', 'decision': 'not counted at any share',
                               'decided_by': {'ruling': 'sales-to-impermissible-users'}}]
    dp = copy.deepcopy(d)
    dp.values['B8'] = {'block': 'B8', 'set': 'dic-screen@0.1.0', 'status': 'defined',
                       'open_terms': [{'term_id': 'DIC-Q5', 'field': 'rules', 'interim': 'unscreened on that axis'}]}
    m = ev.merge_layer(dp, t)
    b8 = m.values['B8']
    res['layer:fill-closes-term'] = [] if (not any(o.get('term_id') == 'DIC-Q5' for o in b8.get('open_terms') or [])
                                           and (b8.get('decided_terms') or {}).get('DIC-Q5', {}).get('decision')
                                           == 'not counted at any share') else \
        [f'DIC-Q5 still open after a fill: {b8.get("open_terms")}, decided {b8.get("decided_terms")}']
    t = copy.deepcopy(tr); t.meta['extends'] = 'dic-screen@0.2.0'
    try:
        ev.merge_layer(d, t); res['layer:wrong-edition-refused'] = ['a layer pinned to another edition was applied']
    except ev.PolicyError:
        pass
    return res


def denom_larger_of(ev):
    """larger_of_market_cap_and_total_assets: the larger of the two, in both orderings, and none when either is unread."""
    errs = []
    for mc, ta, want in ((900, 400, 900), (400, 900, 900), (500, 500, 500)):
        got = ev.denom({'mcap': {'spot': mc}, 'total_assets': ta}, 'larger_of_market_cap_and_total_assets', 'spot')
        if got != want:
            errs.append(f'mcap {mc}, assets {ta}: got {got}, want {want}')
    for co in ({'total_assets': 400}, {'mcap': {'spot': 400}}):
        if ev.denom(co, 'larger_of_market_cap_and_total_assets', 'spot') is not None:
            errs.append(f'an unread side gave a denominator: {co}')
    return errs


def checks(ev, verbose=True):
    """-> {check id: [errors]}; an empty list is a pass."""
    cj = json.loads((HERE / 'cases.json').read_text())
    res = {}
    for c in cj['cases']:
        res['case:' + c['id']] = case_errors(ev, c, cj['companies'])
    # the policy-line checks
    S3, OV = [D, F, A], ['ethics-defence']
    for line, want in POLICY_TABLE:
        sets = S3 + (['psx-meezan'] if 'psx-meezan' in line else [])
        res['policy:' + line] = pol(ev, line, sets, OV, (), want)
    for line, want in RANKING:
        res['policy:' + line] = pol(ev, line, [F, D], OV, (), want)
    for rk, line, want in RANKED:
        res['ranked:' + line] = pol(ev, line, S3, (), (rk,), want)
    res['ranked:on-overlays-too'] = pol(ev, 'waterfall: dic-screen > ethics-defence', [D, 'ethics-defence'],
                                        ['ethics-defence'], ('ethics-defence',), 2)
    res['denom:larger-of'] = denom_larger_of(ev)
    res.update(b7_checks(ev))
    res.update(unread_checks(ev))
    res.update(open_beside_checks(ev))
    res.update(engine_gap_checks(ev))
    res.update(joint_checks(ev))
    res.update(layer_checks(ev))
    # 5d (iii) (a): a fork pinned to a version central removed keeps working, each verdict line naming the move
    cj_co = cj['companies']['EX-CO1']
    gone = {'dic-screen@0.1.0': ('2099-06-01', '0.2.0')}
    note = 'version removed from central (2099-06-01); move to 0.2.0'
    errs = []
    try:
        r0 = ev.build([D], 'single', str(FIX)).run(cj_co)
        r1 = ev.build([D], 'single', str(FIX), removed=gone).run(cj_co)
        if r1['combined'] != r0['combined']:
            errs.append(f"the pinned copy stopped working: {r1['combined']} against {r0['combined']}")
        lines = [r1['leads'][D]['basis']] + [t['basis'] for t in r1['leads'][D].get('tests') or []]
        errs += [f'a verdict line without the notice: {l[:60]}' for l in lines if note not in l]
        r2 = ev.build([D], 'single', str(FIX), removed={'dic-screen@0.0.9': ('2099-06-01', '0.1.0')}).run(cj_co)
        if 'notices' in r2:
            errs.append('a notice on a version central still holds')
    except Exception as x:
        errs.append(f'crashed: {x}')
    res['removed:pinned-line'] = errs
    bad = [f'{p.parent.parent.name}: {a}' for p in FIX.glob('*/*/blocks.json') for v in json.loads(p.read_text())['values']
           if v['block'] == 'B7' for a in (v.get('entries') or {}) if a not in ev.REG_ACTS]
    res['fixtures:b7-vocabulary'] = bad
    # resolve's eight rows on abstract sets a-d
    for row, sa, sc in RESOLVE:
        sets = {}
        for sid, stt in zip('abcd', row):
            v = {'block': 'B1', 'set': f'{sid}@0.1.0', 'status': 'defined'}
            if stt in 'Vx':
                v['threshold'] = 0.3
            elif stt == 'O':
                v['threshold'] = None
                v['open_terms'] = [{'field': 'threshold', 'term_id': 'X-Q1', 'interim': 'unscreened'}]
            sets[sid] = ev.CSet(sid, '0.1.0', sid, [v])
        tree, _ = ev.check_policy('waterfall: all(waterfall(a > b), c) > d', list('abcd'))
        e = ev.Ev(sets, tree)
        r = e.resolve(e.tree, [], 'B1', 'threshold')
        got = (ev.describe('a', r.get('a', [])), ev.describe('c', r.get('c', [])))
        res['resolve:' + row] = [] if got == (sa, sc) else [f'got {got}, expected {(sa, sc)}']
    # summary_line, byte for byte
    for line, want in SUMMARY:
        t, _ = ev.check_policy(line, S3)
        got = ev.summary_line(t, S3)
        res['summary:' + line] = [] if got == want else [f'got {got!r}']
    # canonical form and tree comparison
    t1, _ = ev.check_policy('all(waterfall(fcna > dic-screen), aaoifi-ss21)', S3)
    t2, _ = ev.check_policy('all(aaoifi-ss21, waterfall(fcna > dic-screen))', S3)
    t3, _ = ev.check_policy('all(aaoifi-ss21, waterfall(dic-screen > fcna))', S3)
    res['canonical:compare'] = [] if (ev.tree_key(t1) == ev.tree_key(t2) and ev.tree_key(t1) != ev.tree_key(t3)
                                      and ev.canonical(ev.check_policy('all(dic-screen, fcna, aaoifi-ss21)', S3)[0]) == 'all') \
        else ['an intersection compared in order, a waterfall out of order, or all(leaves) not written `all`']
    # --plan lines the mutants turn on
    res['plan:ex-co6-b4'] = plan_has(ev, [F, D], 'waterfall: fcna > dic-screen', (F, 'B4', 'comparator', 'fill from dic-screen'))
    res['plan:ex-co10b-b10'] = plan_has(ev, [F, 'msci-islamic-m', D], 'waterfall: fcna > all(msci-islamic-m, dic-screen)',
                                        (F, 'B10', 'threshold', 'fill from all(msci-islamic-m, dic-screen): msci-islamic-m'))
    # B6 under nesting
    res['b6:ex-co11'] = b6_check(ev, [F, 'ftse-yasaar', 'dfm-shares'], 'waterfall: fcna > all(ftse-yasaar, dfm-shares)', F,
                                 'sale_timing', 'dfm-shares')
    res['b6:ex-co11-owes'] = b6_check(ev, [F, 'ftse-yasaar', 'dfm-shares'], 'waterfall: fcna > all(ftse-yasaar, dfm-shares)', F,
                                      'drift_owes', 'dfm-shares')
    res['b6:ex-co7-no-source'] = b6_check(ev, [D, F, A], 'waterfall: all(dic-screen, fcna) > aaoifi-ss21', F, 'at_purchase', None)
    res['b6:ex-co7-filled'] = b6_check(ev, [F, D], 'waterfall: fcna > dic-screen', F, 'at_purchase', D)
    res['case:ex-co7-nested'] = case_errors(ev, {'company': 'EX-CO7', 'sets': [D, F, A], 'held': False, 'thresholds': None,
                                                 'policy': 'waterfall: all(dic-screen, fcna) > aaoifi-ss21',
                                                 'combined': 'SPLIT·fcna', 'differs': None}, cj['companies'])
    # a stated value beside an open term on a sub-case stands (DIC-Q2: the 5% test on minimal revenue, applied literally)
    cs = ev.CSet('x', '0.1.0', 'x', [{'block': 'B3', 'set': 'x@0.1.0', 'status': 'defined', 'threshold': 0.05,
                                      'open_terms': [{'field': 'threshold', 'term_id': 'X-Q2', 'interim': 'applied literally'}]},
                                     {'block': 'B1', 'set': 'x@0.1.0', 'status': 'defined', 'windows': [],
                                      'open_terms': [{'field': 'windows', 'term_id': 'X-Q1', 'interim': 'compute each candidate window'}]}])
    res['loader:stated-value-stands'] = [] if (cs.state('B3', 'threshold').state, cs.state('B1', 'windows').state) == ('V', 'O') \
        else ['a stated threshold beside an open sub-case term read as O, or an empty window list with an open term read as V']
    # review findings, 2026-11-15 (one cold read): each pinned so it cannot come back
    cs = ev.CSet('x', '0.1.0', 'x', [{'block': 'B1', 'set': 'x@0.1.0', 'status': 'defined', 'numerator_lines': ['loans'],
                                      'denominator': 'market_cap', 'windows': ['spot'], 'comparator': '<',
                                      'open_terms': [{'field': 'threshold', 'term_id': 'X-Q1', 'interim': '30% applied (T4)'}]}])
    e = ev.Ev({'x': cs}, ('all', [('leaf', 'x')], False), blocks=['B1'])
    st = e.run({'mcap': {'spot': 1000}, 'lines': {'loans': 300}})['combined']
    res['review:open-threshold-holds'] = [] if st == 'BORDERLINE' else [f'an open threshold with an interim the engine '
                                                                          f'cannot apply read {st}, not BORDERLINE']
    b6s = {k: ev.CSet(k, '0.1.0', k, [{'block': 'B6', 'set': f'{k}@0.1.0', 'status': 'defined', **v}]) for k, v in {
        'x': {'buffer': 'none'}, 'y': {'drift_owes': {'text': 'nothing owed', 'owes': 'nothing'}},
        'z': {'drift_owes': {'text': 'all realised profit given away', 'owes': 'all_realised_profit'}}}.items()}
    for line in ('waterfall: x > all(y, z)', 'waterfall: x > all(z, y)'):
        t, _ = ev.check_policy(line, ['x', 'y', 'z'])
        pick, text = ev.Ev(b6s, t, held=True).b6('x', 'drift_owes')
        res['review:b6-larger-owed:' + line] = [] if pick and pick[0][2] == 'z' and 'nothing owed' in text else \
            [f'drift_owes from {pick and pick[0][2]}; printed {text!r}']
    t, _ = ev.check_policy('all', [D, F, 'ethics-defence'], ['ethics-defence'])
    t = ev.expand_bare(t, [s for s in [D, F, 'ethics-defence'] if s != 'ethics-defence'])
    res['review:overlay-on-sets'] = pol(ev, 'waterfall: fcna > dic-screen', [F, D, 'ethics-defence'], ['ethics-defence'], (), 0) + \
        ([] if ev.leaves(t) == [D, F] else [f'bare all expanded to {ev.leaves(t)}'])
    real = ev.find_sets(ROOT / 'sets', [F])[F]
    res['review:as-b1'] = [] if real.state('B2', 'windows').interim == 'candidates' else \
        [f"fcna B2's window interim 'as B1' read as {real.state('B2', 'windows').interim}"]
    # the at-buy case
    res['atbuy:ex-co8'] = atbuy(ev, cj['companies'])
    res['atbuy:parse'] = atbuy_parse(ev)
    # conduct under the grouped example
    sets = ev.find_sets(FIX, [D, A, F])
    t, _ = ev.check_policy('waterfall: all(dic-screen, aaoifi-ss21) > fcna', [D, A, F])
    got = ev.Ev(sets, t).conduct()
    res['conduct:grouped'] = [] if got == CONDUCT else [f'got {got}']
    return res


def open_beside_checks(ev):
    """An open term whose interim says `unscreened`, beside a stated value or a field the loader does not read (B7 `sectors`),
    never lets the test read PASS: the axis is listed under `unscreened` (tests/README.md, Open terms with nothing below them)."""
    out = {}

    def run(sid, blocks, co):
        sets = ev.find_sets(ROOT / 'sets', [sid])
        return ev.Ev(sets, ('all', [('leaf', sid)], False), blocks=blocks).run(co)['leads'][sid]

    def check(key, sid, b, co, term=''):
        r = run(sid, [b], co)
        errs = []
        if not any(u.startswith(b + ' ') and term in u for u in r.get('unscreened', [])):
            errs.append(f'{b} not listed as unscreened: {r.get("unscreened")}')
        if any(t['block'] == b and t['status'] == 'PASS' for t in r.get('tests') or []):
            errs.append(f'{b} read PASS beside an open term that says unscreened')
        out['open:' + key] = errs

    # 6% derivative income, no registry line carries it: B3 has 2% on its stated lines and must not read PASS (PSX-Q6)
    check('psx-b3-gharar', 'psx-meezan', 'B3', {'revenue': {'total': 100}, 'lines': {'rev_interest': 2, 'rev_derivative': 6}})
    # a derivatives dealer: 5% limit on sector revenue, the sector list is open (FTSEY-Q2, Q5) and carries no entry
    check('ftse-b7-sectors', 'ftse-yasaar', 'B7', {'revenue': {'total': 100}, 'main_activity': 'derivatives_dealer'},
          'FTSEY-Q2')
    # FTSEY-Q4: cash equivalents beyond deposits are not named; B10 is not a clean PASS (unapplied interim listed, not hidden)
    r = run('ftse-yasaar', ['B10'], {'total_assets': 1000, 'lines': {'cash_non_earning': 100}})
    out['open:ftse-b10-cash'] = [] if r.get('unapplied') else [f'FTSEY-Q4 not listed: {r.get("unapplied")}']
    # a stated lines FAIL stands beside the open term
    r = run('psx-meezan', ['B3'], {'revenue': {'total': 100}, 'lines': {'rev_interest': 9}})
    out['open:fail-stands'] = [] if r['status'] == 'FAIL' else [f'a FAIL on stated lines read {r["status"]}']
    return out


def joint_checks(ev):
    """Two parts in one test, on an invented set: B1 and B2 summed (`joint_with`), B3's revenue lines beside its expense
    lines, each read both ways (`sum_or_each`), decided only where the two agree; book equity, both readings, and at or
    below zero."""
    def val(block, **kw):
        return dict(block=block, set='x@0.1.0', status='defined', denominator='book_equity_readings', comparator='≤', **kw)

    def made(reading):
        debt = dict(threshold=0.25, joint_reading=reading)
        return ev.CSet('x', '0.1.0', 'X', [
            val('B1', numerator_lines=['loans'], joint_with='B2', **debt),
            val('B2', numerator_lines=['deposits_interest_bearing'], joint_with='B1', **debt),
            dict(val('B3', numerator_lines=['rev_interest'], expense_lines=['exp_interest'], joint_reading=reading,
                     threshold=0.05), denominator='total_revenue')])
    out = {}

    def one(key, want, block, loans=0, deposits=0, income=0, expense=0, equity=(1000, 1000), reading='sum_or_each', drop=()):
        lines = {'loans': loans, 'deposits_interest_bearing': deposits, 'rev_interest': income, 'exp_interest': expense}
        co = {'book_equity': equity[0], 'book_equity_total': equity[1], 'revenue': {'total': 1000},
              'lines': {k: v for k, v in lines.items() if k not in drop}}
        if 'lines' in drop:
            del co['lines']
        e = ev.Ev({'x': made(reading)}, ('all', [('leaf', 'x')], False), blocks=[block])
        st = e.run(co)['combined']
        out['joint:' + key] = out.get('joint:' + key, []) + ([] if st == want else [f'{block} {st}, expected {want}'])

    for b in ('B1', 'B2'):          # one verdict: both blocks read the same
        one('sum-under', 'PASS', b, loans=100, deposits=100)
        one('sum-over-parts-under', 'BORDERLINE', b, loans=200, deposits=100)
        one('sum-only-reading', 'FAIL', b, loans=200, deposits=100, reading='sum')
    one('second-part-over', 'FAIL', 'B1', loans=100, deposits=300)
    one('first-part-over', 'FAIL', 'B2', loans=300)
    one('equity-readings-disagree', 'BORDERLINE', 'B1', loans=300, equity=(1000, 1500))
    one('equity-readings-both-fail', 'FAIL', 'B1', loans=400, equity=(1000, 1500))
    one('expense-null', 'N/A·NOTFOUND', 'B3', expense=None)
    one('expense-negative', 'N/A·NOTFOUND', 'B3', expense=-80)
    one('expense-null-income-over', 'FAIL', 'B3', income=60, expense=None)
    for b in ('B1', 'B2'):
        one('null-line', 'N/A·NOTFOUND', b, loans=None, deposits=100)
        one('null-line', 'N/A·NOTFOUND', b, loans=100, deposits=None)
    one('null-line-other-over', 'FAIL', 'B1', loans=300, deposits=None)
    one('null-income', 'N/A·NOTFOUND', 'B3', income=None)
    one('equity-unread', 'N/A·NOTFOUND', 'B1', loans=100, equity=(1000, None))
    one('lines-unread', 'N/A·NOTFOUND', 'B1', drop=('lines',))
    one('no-equity-with-debt', 'FAIL', 'B1', loans=1, equity=(0, 0))
    one('no-equity-with-debt', 'FAIL', 'B2', deposits=1, equity=(-500, -400))
    one('no-equity-nothing', 'PASS', 'B1', equity=(0, 0))
    one('no-equity-nothing', 'PASS', 'B1', equity=(-500, -400))
    one('expenses-counted', 'FAIL', 'B3', expense=60)
    one('expenses-sum-over', 'BORDERLINE', 'B3', income=30, expense=30)
    one('expenses-sum-under', 'PASS', 'B3', income=20, expense=20)
    one('expense-unread', 'N/A·NOTFOUND', 'B3', income=10, drop=('exp_interest',))
    one('expense-unread-but-failed', 'FAIL', 'B3', income=60, drop=('exp_interest',))
    return out


def engine_gap_checks(ev):
    """Three fail-open classes (review round 1): a waterfall's fill leaking B4's basis, an unread `intangibles` read as 0,
    and a defined B7 with no engine entries reading a bare PASS."""
    out = {}

    def run(sids, tree, blocks, co):
        return ev.Ev(ev.find_sets(ROOT / 'sets', sids), tree, blocks=blocks).run(co)

    # 1. DIC's floor (non-liquid >= 30%) with sec-srilanka's `liquid` basis filling below it: 10% non-liquid must FAIL DIC's floor
    t, _ = ev.check_policy('waterfall: dic-screen > sec-srilanka', ['dic-screen', 'sec-srilanka'])
    r = run(['dic-screen', 'sec-srilanka'], t, ['B4'], {'total_assets': 1000, 'non_liquid': 100, 'lines': {}})
    got = [x['status'] for x in r['leads']['dic-screen'].get('tests') or [] if x['test'] == 'floor']
    out['gap:b4-basis-no-leak'] = [] if got == ['FAIL'] else [f"DIC floor on 10% non-liquid read {got} (a leaked liquid basis reads PASS)"]
    # 2. total tangible assets with `intangibles` unread: N/A, never the total-assets reading
    co = {'total_assets': 1000, 'mcap': {'spot': 1000}, 'lines': {'loans': 300}, 'liabilities': {'total': 400}, 'revenue': {'total': 1000}}
    r = run(['cmda-maldives'], ('all', [('leaf', 'cmda-maldives')], False), ['B1'], co)
    st = [x['status'] for x in r['leads']['cmda-maldives'].get('tests') or []]
    out['gap:tangible-needs-intangibles'] = [] if st and 'PASS' not in st and r['combined'] != 'PASS' else [f'B1 with intangibles unread: {st}, combined {r["combined"]}']
    r = run(['cmda-maldives'], ('all', [('leaf', 'cmda-maldives')], False), ['B1'], dict(co, intangibles=0))
    out['gap:tangible-zero-counts'] = [] if r['combined'] == 'PASS' else [f'an explicit intangibles of 0 read {r["combined"]}']
    # 3. a grocer that sells beer: B7 is stated but the engine has no entries; listed unscreened, no B7 PASS
    for sid in ('tkbb-shares', 'dic-screen', 'psx-meezan'):
        d = json.loads(next((ROOT / 'sets' / sid).glob('*/blocks.json')).read_text(encoding='utf-8'))
        bare = [{k: x for k, x in v.items() if k not in ('entries', 'no_id')} for v in d['values'] if v['block'] == 'B7']      # the set as it was before it had entries
        r = ev.Ev({sid: ev.CSet(sid, '0.1.0', sid, bare)}, ('all', [('leaf', sid)], False), blocks=['B7']).run(
            {'revenue': {'total': 100}, 'lines': {'rev_alcohol': 30}, 'main_activity': 'grocer'})
        lr = r['leads'][sid]
        errs = []
        if not any('no engine entries' in u for u in lr.get('unscreened', [])):
            errs.append(f'B7 with no engine entries not listed unscreened: {lr.get("unscreened")}')
        if any(x['block'] == 'B7' and x['status'] == 'PASS' for x in lr.get('tests') or []):
            errs.append('B7 read PASS')
        out['gap:b7-no-entries-' + sid] = errs
    # 3b. a halal set whose list of activities is open, or names one the engine has no id for, keeps that listed once it has entries
    for p in sorted((ROOT / 'sets').glob('*/*/blocks.json')):
        d = json.loads(p.read_text())
        bv = next((v for v in (d['values'].values() if isinstance(d['values'], dict) else d['values']) if v.get('block') == 'B7'), {})
        if not bv.get('entries') or d.get('framework') == 'ethical' or d.get('binding') == 'overlay':
            continue
        sid = d['set'].split('@')[0]
        r = run([sid], ('all', [('leaf', sid)], False), ['B7'], {'revenue': {'total': 100}, 'lines': {}, 'main_activity': 'other', 'described_lines': []})
        un = r['leads'][sid].get('unscreened', []) if r.get('leads') and sid in r['leads'] else r.get('unscreened', [])
        errs = [] if any(u.startswith('B7 ') for u in un) else [f'the activities it cannot test are not listed: {un}']
        if any(x['block'] == 'B7' and x['status'] == 'PASS' for x in (r.get('leads') or {}).get(sid, {}).get('tests') or []):
            errs.append('B7 read PASS')
        out['gap:b7-open-list-' + sid] = errs
    r = run(['fcna'], ('all', [('leaf', 'fcna')], False), ['B7'], {'main_activity': 'other', 'described_lines': []})
    un = r['leads']['fcna'].get('unscreened', [])
    out['gap:b7-no-id-listed'] = [] if any('no activity id for conventional financial services other than banks and insurers' in u for u in un) else [f'what the set names without an id is not listed: {un}']
    # 4. a tested block whose numerator holds a term the engine does not screen reads BORDERLINE, never PASS; a FAIL never moves
    for sid, blk, low, high in (('nifty-tasis', 'B3', 4, 40), ('psx-meezan', 'B3', 1, 90)):
        errs = []
        for rev, want in ((low, 'BORDERLINE'), (high, 'FAIL')):
            r = run([sid], ('all', [('leaf', sid)], False), [blk], {'revenue': {'total': 1000}, 'total_assets': 1000,
                                                                      'lines': {'rev_interest': rev}})
            got = [x['status'] for x in r['leads'][sid].get('tests') or [] if x['block'] == blk]
            if got != [want]:
                errs.append(f'{sid} {blk} on interest {rev}/1000 read {got}, want {[want]}')
        out['gap:numerator-unscreened-' + sid] = errs
    # 5. a numerator open term whose interim the engine classes `unapplied` (TKBB-Q9, B2) beside stated lines: BORDERLINE, never PASS
    errs = []
    base = {'shares': 100, 'price': 10.0, 'mcap': {'spot': 1000, 'avg_36m_month_end': 900}, 'total_assets': 1000,
            'non_liquid': 500, 'liabilities': {'total': 400}, 'revenue': {'total': 1000}, 'main_activity': 'other'}
    for lines, want in (({'loans': 150, 'government_securities': 100, 'cash_non_earning': 100, 'rev_interest': 3}, 'BORDERLINE'),
                        ({'loans': 100, 'deposits_interest_bearing': 200, 'crypto_assets': 100, 'derivative_assets': 50}, 'FAIL')):
        r = run(['tkbb-shares'], ('all', [('leaf', 'tkbb-shares')], False), ['B2'], dict(base, lines=lines))
        got = [x['status'] for x in r['leads']['tkbb-shares'].get('tests') or [] if x['block'] == 'B2']
        if got != [want]:
            errs.append(f'tkbb-shares B2 read {got}, want {[want]}')
    out['gap:numerator-unapplied-tkbb-shares'] = errs
    # 6. dic-screen-plain: B4 at market value (book under 30% passes on a high price, a price far below book fails, no price is
    # N/A), and an IFRS lease row the filing does not split is judged with and without
    P = 'dic-screen-plain'

    def one(blk, test, co):
        r = run([P], ('all', [('leaf', P)], False), [blk], co)
        return [x['status'] for x in r['leads'][P].get('tests') or [] if x['test'] == test]
    for key, co, want in (
            ('floor-at-market', {'total_assets': 1000, 'non_liquid': 200, 'mcap': {'spot': 1000}, 'liabilities': {'total': 300}}, 'PASS'),
            ('floor-priced-below', {'total_assets': 1000, 'non_liquid': 400, 'mcap': {'spot': 200}, 'liabilities': {'total': 200}}, 'FAIL'),
            ('floor-no-price', {'total_assets': 1000, 'non_liquid': 400, 'liabilities': {'total': 200}}, 'N/A·NOTFOUND')):
        got = one('B4', 'floor', dict(co, lines={}))
        out['gap:plain-' + key] = [] if got == [want] else [f'B4 read {got}, want {[want]}']
    got = one('B1', 'ratio', {'mcap': {'spot': 1000}, 'lines': {'loans': 200, 'lease_unspecified': 150}})
    out['gap:plain-lease-unsplit'] = [] if got == ['BORDERLINE'] else [f'B1 read {got}, want BORDERLINE']
    return out


def unread_checks(ev):
    """Records holding a value the engine cannot read (duet 24b): each is held, with a line that names it; a FAIL read on
    what is there stands. Every figure and company is invented."""
    out = {}

    def cs(block, v):
        return ev.CSet('x', '0.1.0', 'x', [dict(v, block=block, set='x@0.1.0', status='defined')])

    def one(key, block, value, co, want, says=''):
        try:
            r = ev.Ev({'x': cs(block, value)}, ('all', [('leaf', 'x')], False), blocks=[block]).run(co)
            got = r['combined']
            said = json.dumps(r, ensure_ascii=False)
            errs = [] if got == want else [f'{got}, expected {want}']
            errs += [] if says in said else [f'no line says {says!r}']
        except Exception as x:  # noqa: BLE001
            errs = [f'crashed: {type(x).__name__}: {x}']
        out['unread:' + key] = errs

    share = {'entries': {'act_gambling': {'test': 'revenue_share', 'share': {'numerator_classes': ['rev_gambling'],
             'denominator': 'total_revenue', 'comparator': '>', 'threshold': 0.1}}}}
    one('negative-revenue', 'B7', share, {'revenue': {'total': -50}, 'lines': {'rev_gambling': 100}}, 'ACTIVITY-UNRESOLVED')
    one('share-deciding-digits', 'B7', share, {'revenue': {'total': 10000}, 'lines': {'rev_gambling': 1004}}, 'FAIL', '10.04%')
    main = {'entries': {'act_alcohol': {'test': 'primary_purpose'}}}
    for key, m in (('word', 'alcohol'), ('null', None), ('empty', [])):
        one('main-activity-' + key, 'B7', main, {'main_activity': m}, 'ACTIVITY-UNRESOLVED', 'main_activity')
    one('main-activity-id-fails', 'B7', main, {'main_activity': ['act_alcohol', 'beer']}, 'FAIL')
    debt = {'numerator_lines': ['loans'], 'denominator': 'market_cap', 'comparator': '<=', 'threshold': 0.3}
    co = {'mcap': {'spot': 1000}, 'lines': {'loans': 100}}
    one('line-name', 'B1', debt, dict(co, lines={'long_term_debt': 400}), 'N/A·NOTFOUND', 'lines.long_term_debt')
    one('line-name-fail-stands', 'B1', debt, dict(co, lines={'loans': 400, 'long_term_debt': 1}), 'FAIL', 'lines.long_term_debt')
    one('line-text', 'B1', debt, dict(co, lines={'loans': '320'}), 'N/A·NOTFOUND', "lines.loans is '320'")
    one('lines-not-object', 'B1', debt, dict(co, lines=[400]), 'N/A·NOTFOUND', 'lines is [400]')
    one('lines-not-object-share', 'B7', share, {'revenue': {'total': 100, 'segments_reconcile': True}, 'lines': [40]},
        'ACTIVITY-UNRESOLVED', 'lines is [40]')
    one('mcap-number', 'B1', debt, dict(co, mcap=1000), 'N/A·NOTFOUND', 'mcap is 1000')
    one('deciding-digits', 'B1', debt, dict(co, lines={'loans': 300.4}), 'FAIL', '30.04% against')
    floor = {'comparator': '>=', 'threshold': 0.3, 'denominator': 'total_assets'}
    one('non-liquid-over-total', 'B4', floor, {'total_assets': 1000, 'non_liquid': 1200}, 'N/A·NOTFOUND', 'not a base')
    one('total-assets-zero', 'B4', floor, {'total_assets': 0, 'non_liquid': 0}, 'N/A·NOTFOUND', 'not a base')
    homes = {'entries': {'act_sfr_mass_ownership': {'test': 'count', 'entity_scope': 'consolidated+controlled_funds',
             'count': {'metric': 'count_sfr_homes_owned', 'comparator': '>=', 'threshold': 350}}}}
    held = lambda **m: {'counts': {'count_sfr_homes_owned': m}}
    one('funds-null', 'B7', homes, held(consolidated=300, controlled_funds=None), 'ACTIVITY-UNRESOLVED', 'controlled_funds')
    one('funds-absent', 'B7', homes, held(consolidated=300), 'ACTIVITY-UNRESOLVED', 'controlled_funds')
    one('funds-unread-over-already', 'B7', homes, held(consolidated=400), 'FAIL')
    one('count-text', 'B7', homes, held(consolidated='300', controlled_funds=0), 'ACTIVITY-UNRESOLVED', 'consolidated is')
    return out


def b7_checks(ev):
    """B7's tests on one invented entry each (design/ethics-sets.md §1): the readings interim, a permission, an exception."""
    out = {}

    def one(entry, co, want, key, act='act_gambling'):
        cs = ev.CSet('x', '0.1.0', 'x', [{'block': 'B7', 'set': 'x@0.1.0', 'status': 'defined',
                                          'entries': {act: entry}}])
        st = ev.Ev({'x': cs}, ('all', [('leaf', 'x')], False), blocks=['B7']).run(co)['combined']
        out['b7:' + key] = [] if st == want else [f'{st}, expected {want}']

    rd = {'test': 'primary_purpose', 'status': 'open', 'term_id': 'X-Q1', 'interim': 'compute both readings; decided only '
          'where both agree'}
    # gambling 40% of revenue and the largest segment: the readings disagree, so hold (USCCB-Q1's interim)
    one(rd, {'revenue': {'total': 100}, 'lines': {'rev_gambling': 40}, 'main_activity': 'act_gambling'}, 'ACTIVITY-UNRESOLVED',
        'readings-disagree')
    one(rd, {'revenue': {'total': 100}, 'lines': {'rev_gambling': 60}, 'main_activity': 'act_gambling'}, 'FAIL', 'readings-agree')
    one(rd, {'revenue': {'total': 100}, 'lines': {'rev_gambling': 10}, 'main_activity': 'other'}, 'PASS', 'readings-agree-pass')
    one({'test': 'primary_purpose'}, {'revenue': {'total': 100}}, 'ACTIVITY-UNRESOLVED', 'main-activity-not-read')
    # an entry that names its own readings: a described line of business, and the largest segment
    dl, G = dict(rd, readings=['described_line', 'largest_segment']), 'act_gambling'
    for key, co, want in (
            ('described-not-largest', {'main_activity': 'other', 'described_lines': [G]}, 'ACTIVITY-UNRESOLVED'),
            ('described-largest', {'main_activity': G}, 'FAIL'),
            ('described-none', {'main_activity': 'other', 'described_lines': []}, 'PASS'),
            ('described-none-largest-unread', {'described_lines': []}, 'PASS'),
            ('described-largest-unread', {'described_lines': [G]}, 'ACTIVITY-UNRESOLVED'),
            ('described-unread', {'main_activity': 'other'}, 'ACTIVITY-UNRESOLVED'),
            ('described-another', {'main_activity': 'other', 'described_lines': ['act_alcohol']}, 'PASS')):
        one(dl, co, want, key)
    # an activity the text may not name at all: it holds, and never fails on its own
    nn = dict(rd, readings=['described_line', 'largest_segment', 'not_named'])
    one(nn, {'main_activity': G}, 'ACTIVITY-UNRESOLVED', 'not-named-never-fails')
    one(nn, {'main_activity': 'other', 'described_lines': []}, 'PASS', 'not-named-none')
    # the reader could not tell which line of business is the main one: a line the filing describes holds, on every kind of main-business test, and one it does not
    # describe is not the main one
    pp, two = {'test': 'primary_purpose'}, [G, 'act_alcohol']
    for key, e, co, want in (
            ('unclear-stated', pp, {'main_activity': 'unclear', 'described_lines': two}, 'ACTIVITY-UNRESOLVED'),
            ('unclear-readings', rd, {'main_activity': 'unclear', 'described_lines': two}, 'ACTIVITY-UNRESOLVED'),
            ('unclear-not-named', dict(rd, readings=['largest_segment', 'not_named']), {'main_activity': 'unclear', 'described_lines': two}, 'ACTIVITY-UNRESOLVED'),
            ('unclear-lines-unread', pp, {'main_activity': 'unclear'}, 'ACTIVITY-UNRESOLVED'),
            ('unclear-another-line', pp, {'main_activity': 'unclear', 'described_lines': ['act_alcohol']}, 'PASS'),
            ('unclear-any-tie', {'test': 'any_tie'}, {'main_activity': 'unclear', 'described_lines': two}, 'ACTIVITY-UNRESOLVED'),
            # any tie: a main business is one; a smaller line may be one, and no line at all does not show that there is none
            ('tie-main-business', {'test': 'any_tie'}, {'main_activity': G, 'described_lines': [G]}, 'FAIL'),
            ('tie-described-only', {'test': 'any_tie'}, {'main_activity': 'other', 'described_lines': [G]}, 'ACTIVITY-UNRESOLVED'),
            ('tie-none-described', {'test': 'any_tie'}, {'main_activity': 'other', 'described_lines': []}, 'ACTIVITY-UNRESOLVED'),
            ('producer-main-business', {'test': 'producer'}, {'main_activity': G, 'described_lines': [G]}, 'ACTIVITY-UNRESOLVED')):
        one(e, co, want, key)
    # what each set does with a main business its B7 names: the words of its own clause, one letter an activity (F fails, H holds)
    ids = {'bank': 'act_banking_interest', 'insurer': 'act_insurance_conventional', 'alcohol': 'act_alcohol', 'gambling': 'act_gambling', 'pork': 'act_pork', 'adult': 'act_adult_entertainment',
           'tobacco': 'act_tobacco', 'meat': 'act_meat_slaughter_unstated', 'weapons': 'act_weapons_conventional', 'guns': 'act_firearms_civilian', 'defence': 'act_defence_non_weapon',
           'music': 'act_music', 'film': 'act_cinema_film'}
    for sid, row in {'dic-screen': 'FFFFFF-HHHHHH', 'dic-screen-plain': 'FFFFFF-HHHHHH', 'fcna': 'FFFFFF-------', 'edge-alamin': 'HHHHHHHH---HH', 'hfc-palestine': 'F------------',
                     'iifa-oic': 'FFHHFFHHHHHHH', 'psx-meezan': 'FFFFF-FHH----', 'taurus-ethical': 'FFFFFFFFHH-FF', 'tkbb-shares': 'FFFFFFF----HH'}.items():
        errs = []
        for (word, act), want in zip(ids.items(), row):
            r = ev.Ev(ev.find_sets(ROOT / 'sets', [sid]), ('all', [('leaf', sid)], False), blocks=['B7']).run({'main_activity': act, 'described_lines': [act]})
            got = {t['test']: t['status'] for t in r['leads'][sid].get('tests') or []}.get(act, '-')[0].replace('A', 'H')
            errs += [] if got == want else [f'{word}: {got}, want {want}']
        out['b7:main-business-' + sid] = errs
    one({'test': 'any_tie'}, {'activities': {'act_gambling': {'tie': True}}}, 'FAIL', 'any-tie')
    one({'test': 'revenue_share', 'share': {'comparator': '>', 'threshold': 0.05}}, {'revenue': {'total': 100}},
        'ACTIVITY-UNRESOLVED', 'share-not-sourced')
    one({'test': 'revenue_share', 'share': {'comparator': '>', 'threshold': 0.05}},
        {'revenue': {'total': 100, 'segments_reconcile': True}}, 'PASS', 'share-segments-reconcile')
    one({'test': 'revenue_share', 'share': {'comparator': '>', 'threshold': 0.05}},
        {'revenue': {'total': 100, 'segments_reconcile': True}, 'lines': {'rev_gambling': None}}, 'ACTIVITY-UNRESOLVED', 'share-null-line')
    one({'test': 'revenue_share', 'share': {'comparator': '>', 'threshold': None}}, {'revenue': {'total': 100}, 'lines': {'rev_gambling': 1}},
        'ACTIVITY-UNRESOLVED', 'share-threshold-open')
    one({'test': 'any_tie', 'exceptions': [{'id': 'hunting', 'text': 'hunting only'}]},
        {'activities': {'act_gambling': {'tie': True, 'exceptions': ['hunting']}}}, 'PASS', 'exception')
    one({'test': 'producer'}, {'activities': {'act_gambling': {'tie': True, 'producer': False}}}, 'PASS', 'producer-not-tie')
    # the listed activities together: over the limit only as a sum; an unread line holds; what was read can already be over
    share = {'numerator_classes': ['rev_gambling', 'rev_alcohol', 'rev_interest'], 'open_classes': ['rev_music'],
             'denominator': 'revenue_readings', 'comparator': '>', 'threshold': 0.05}
    pool = {'test': 'pooled_revenue_share', 'share': share}
    co = lambda reconcile=True, other=0, **lines: {'revenue': {'total': 100, 'other_income': other, 'segments_reconcile': reconcile},
                                                   'lines': {f'rev_{k}': v for k, v in lines.items()}}
    for key, c, want in (
            ('together-over', co(gambling=3, alcohol=3, interest=0), 'FAIL'),
            ('together-under', co(gambling=2, alcohol=2, interest=1), 'PASS'),
            ('line-unread', co(False, gambling=2, interest=0), 'ACTIVITY-UNRESOLVED'),
            ('nothing-read', co(False), 'ACTIVITY-UNRESOLVED'),
            ('null-line', co(gambling=2, alcohol=None, interest=0), 'ACTIVITY-UNRESOLVED'),
            ('interest-unread', co(gambling=2), 'ACTIVITY-UNRESOLVED'),
            ('over-already', co(False, gambling=6), 'FAIL'),
            ('open-line-splits', co(gambling=4, interest=0, music=2), 'BORDERLINE'),
            ('open-line-both-under', co(gambling=2, interest=0, music=2), 'PASS'),
            ('total-may-overlap', co(gambling=3, interest=0, impermissible_activity=3), 'BORDERLINE'),
            ('total-over', co(False, impermissible_activity=6), 'FAIL'),
            ('denominators-split', co(gambling=6, interest=0, other=50), 'BORDERLINE'),
            ('loss-offsets-nothing', co(gambling=6, alcohol=-5, interest=0), 'FAIL'),
            ('no-revenue', {'lines': {'rev_gambling': 6}}, 'N/A·NOTFOUND')):
        one(pool, c, want, 'pooled-' + key, 'act_all_listed')
    one(dict(pool, share=dict(share, threshold=None)), co(gambling=6), 'ACTIVITY-UNRESOLVED', 'pooled-threshold-open', 'act_all_listed')
    one(dict(pool, share=dict(share, comparator='≥')), co(gambling=5, interest=0), 'FAIL', 'pooled-at-the-line', 'act_all_listed')
    # what the text lists and no line measures: a FAIL stands, a sum under the limit is listed and never a B7 PASS
    for c, want in ((co(gambling=2, interest=0), []), (co(gambling=6, interest=0), ['FAIL'])):
        cs = ev.CSet('x', '0.1.0', 'x', [{'block': 'B7', 'set': 'x@0.1.0', 'status': 'defined',
                                          'entries': {'act_all_listed': dict(pool, no_line=['hotels'])}}])
        r = ev.Ev({'x': cs}, ('all', [('leaf', 'x')], False), blocks=['B7']).run(c)['leads']['x']
        got = [t['status'] for t in r.get('tests') or []]
        if got != want or (not want and not any('hotels' in u for u in r.get('unscreened') or [])):
            out['b7:pooled-no-line-listed'] = [f'{got}, expected {want}; listed: {r.get("unscreened")}']
        out.setdefault('b7:pooled-no-line-listed', [])
    # every shipped set with the entry: 3% and 3% of two listed activities fail together, whatever else is unread
    for p in sorted((ROOT / 'sets').glob('*/*/blocks.json')):
        d = json.loads(p.read_text())
        bv = next((v for v in (d['values'].values() if isinstance(d['values'], dict) else d['values']) if v.get('block') == 'B7'), {})
        if 'act_all_listed' not in (bv.get('entries') or {}):
            continue
        sid, errs = d['set'].split('@')[0], []
        for lines, want in (({'rev_alcohol': 3, 'rev_gambling': 3}, ['FAIL']), ({'rev_alcohol': 3, 'rev_gambling': 1}, ['ACTIVITY-UNRESOLVED'])):
            r = ev.Ev(ev.find_sets(ROOT / 'sets', [sid]), ('all', [('leaf', sid)], False), blocks=['B7']).run(
                {'revenue': {'total': 100}, 'lines': lines})
            got = [t['status'] for t in r['leads'][sid].get('tests') or [] if t['test'] == 'act_all_listed']
            errs += [] if got == want else [f'{lines} of 100 read {got}, want {want}']
        out['b7:pooled-set-' + sid] = errs
    # review findings, 2026-11-15 (one cold read): each pinned
    one({'test': 'any_tie'}, {}, 'ACTIVITY-UNRESOLVED', 'tie-unread')
    one({'test': 'producer'}, {'activities': {'act_gambling': {'tie': True}}}, 'ACTIVITY-UNRESOLVED', 'producer-unread')
    homes = lambda n, cf, msa: {'counts': {'count_sfr_homes_owned': {'consolidated': n, 'controlled_funds': cf},
                                           'count_sfr_metro_areas': {'consolidated': msa}}}
    road = {'test': 'count', 'count': {'metric': 'count_sfr_homes_owned', 'comparator': '>=', 'threshold': 350}}
    gao = {'test': 'count', 'count': {'metric': 'count_sfr_homes_owned', 'comparator': '>=', 'threshold': 5000,
                                      'extra': {'metric': 'count_sfr_metro_areas', 'comparator': '>=', 'threshold': 5}}}
    one(dict(road, entity_scope='consolidated+controlled_funds'), homes(0, 400, 1), 'FAIL', 'controlled-funds-counted')
    one(dict(road, entity_scope='consolidated'), homes(0, 400, 1), 'PASS', 'controlled-funds-out-of-scope')
    one(dict(road, entity_scope='look_through > 3%'), homes(0, 0, 1), 'ACTIVITY-UNRESOLVED', 'scope-unknown')
    one(gao, homes(6000, 0, 3), 'PASS', 'count-extra-fails')
    one(gao, homes(6000, 0, 6), 'FAIL', 'count-extra-holds')
    out.update(b11_checks(ev))
    try:
        ev.Ev({}, None).run({})
        out['engine:nothing-opted-in'] = ['no set and no overlay ran and returned a status']
    except ValueError:
        out['engine:nothing-opted-in'] = []
    try:
        ev.build([], 'single', FIX, overlays=['ethics-defence'], ranked=['ethics-defence'])
        out['build:ranked-on-overlays-alone'] = ['a ranked set also on OVERLAYS: accepted with no policy line']
    except ev.PolicyError:
        out['build:ranked-on-overlays-alone'] = []
    return out


def b11_checks(ev):
    """B11 on invented lists built here (design/ethics-sets.md §4 EX-ETH5's rules): age, identity, look-through, categories."""
    out = {}
    lst = {'list_id': 'l', 'ref': 'L/1', 'edition': '2026-06-30', 'sha256': '0' * 64,
           'entries': [{'name': 'EX-A Ltd', 'country': 'EX'}, {'name': 'EX-OBS Ltd', 'country': 'EX', 'decision': 'observation'}]}

    def one(key, v, co, want, today='2026-11-15', snap=lst):
        cs = ev.CSet('x', '0.1.0', 'x', [dict({'block': 'B11', 'set': 'x@0.1.0', 'status': 'defined', 'list_id': 'l'}, **v)])
        e = ev.Ev({'x': cs}, ('all', [('leaf', 'x')], False), blocks=['B11'], lists={'l': snap}, today=today)
        st = e.run(co)['combined']
        out['b11:' + key] = [] if st == want else [f'{st}, expected {want}']

    co = lambda subs, name='EX-Z Group': {'legal_name': name, 'country': 'EX', 'subsidiaries': subs}
    m = {'max_age_days': 190}
    one('no-max-age', {}, co([]), 'ACTIVITY-UNRESOLVED')
    one('age-at-limit', m, co([]), 'PASS', today='2027-01-06')            # 190 days: at the limit, not past it
    one('age-past-limit', m, co([]), 'ACTIVITY-UNRESOLVED', today='2027-01-07')
    one('future-edition', m, co([]), 'ACTIVITY-UNRESOLVED', today='2026-06-01')
    one('no-legal-name', m, {'subsidiaries': []}, 'ACTIVITY-UNRESOLVED')
    one('subsidiaries-unread', m, {'legal_name': 'EX-Z Group'}, 'ACTIVITY-UNRESOLVED')
    one('consolidated-flag-unread', m, co([{'name': 'EX-A Ltd'}]), 'ACTIVITY-UNRESOLVED')
    one('stake-out-of-scope', m, co([{'name': 'EX-A Ltd', 'consolidated': False, 'pct': 0.10}]), 'PASS')
    one('look-through-stake', dict(m, entity_scope='look_through ≥ 3%'),
        co([{'name': 'EX-A Ltd', 'consolidated': False, 'pct': 0.10}]), 'FAIL')
    one('category-not-enabled', dict(m, categories=['exclusion']), co([], 'EX-OBS Ltd'), 'PASS')
    one('category-unset-counts-all', m, co([], 'EX-OBS Ltd'), 'FAIL')
    return out


def pol(ev, line, sets, ov, ranked, want):
    try:
        ev.check_policy(line, sets, ov, ranked)
        rc = 0
    except ev.PolicyError:
        rc = 2
    return [] if rc == want else [f'exit {rc}, expected {want}']


def plan_has(ev, sets, line, row):
    t, thr = ev.check_policy(line, sets)
    e = ev.Ev(ev.find_sets(FIX, sets), t, thr)
    p = e.plan()
    return [] if row in p else [f'--plan lacks {row}: {[x for x in p if x[:3] == row[:3]]}']


def b6_check(ev, sets, line, lead, field, want_set):
    t, thr = ev.check_policy(line, sets)
    e = ev.Ev(ev.find_sets(FIX, sets), t, thr, held=True)
    pick, text = e.b6(lead, field)
    got = pick[0][2] if pick else None
    if got != want_set:
        return [f'{field} from {got} ({text}), expected {want_set}']
    if want_set is None and text != f'{lead} states no {field.replace("_", "-")} rule':
        return [f'the no-source line reads {text!r}']
    return []


def atbuy(ev, companies):
    """A lot of EX-CO8 bought under the nested policy; a restated filing shows loans 300 at that date."""
    sets_at_buy = [A, F, D]
    t, _ = ev.check_policy('waterfall: all(aaoifi-ss21, fcna) > dic-screen', sets_at_buy)
    record = ev.policy_at_buy(t, n_screening=3)
    try:
        tree, thr, _ = ev.parse_policy_at_buy(record, sets_at_buy)
    except ev.PolicyError as x:
        return [f'Policy at buy {record!r} does not parse back: {x}']
    e = ev.Ev(ev.find_sets(FIX, sets_at_buy), tree, thr)
    r = e.run(companies['EX-CO8'])
    failing = [l for l, v in r['leads'].items() if ev.klass(v['status']) == 'fail']
    if r['combined'] != 'SPLIT·fcna' or failing != [F]:
        return [f'the lot re-judged under {record!r}: {r["combined"]}, failing {failing}; expected an at-purchase case for fcna']
    pick, _ = e.b6(F, 'at_purchase')
    if not pick or pick[0][2] != D:
        return ['the at-purchase field did not fall through to dic-screen']
    return []


def atbuy_parse(ev):
    errs = []
    for text, ok in [('single; overlays: ethics-defence', True), ('none; overlays: ethics-defence', True), ('all', True),
                     ('waterfall: fcna > dic-screen', True),
                     ('waterfall: all(aaoifi-ss21, fcna) > dic-screen; overlays: ethics-defence', True),
                     ('waterfall: fcna > dic-screen; thresholds: separate', True),
                     ('waterfall: fcna >> dic-screen', False), ('primary: fcna', False),
                     ('waterfall: fcna > dic-screen;  thresholds: separate', False),       # not the production: never guessed
                     ('waterfall: fcna > dic-screen; thresholds: separate; overlays: ethics-defence', True)]:
        try:
            r = ev.parse_policy_at_buy(text, ([F, D] if 'aaoifi' not in text else [A, F, D]) +
                                       (['ethics-defence'] if 'overlays' in text else []))
            if 'thresholds: separate' in text and r[1] != 'separate':
                errs.append(f'{text!r}: thresholds read as {r[1]}')
            got = True
        except ev.PolicyError:
            got = False
        if got != ok:
            errs.append(f'{text!r}: parsed={got}, expected {ok}')
    return errs


def real_report():
    """The same cases on the step-3 packages, where every set exists: the differences, printed, never gated."""
    ev = load_ev()
    cj = json.loads((HERE / 'cases.json').read_text())
    real = ROOT / 'sets'
    have = {p.name for p in real.iterdir() if p.is_dir()}
    n = crashed = 0
    for c in cj['cases']:
        if not set(c['sets']) <= have:
            continue
        n += 1
        errs = case_errors(ev, c, cj['companies'], real)
        crashed += any(e.startswith('crashed') for e in errs)
        print(f"{'same' if not errs else 'DIFFERS FROM THE DESIGN'}  {c['id']}: " + ('; '.join(errs) if errs else 'as expected'))
    print(f'real packages: {n} cases run, {crashed} crashed')
    return 1 if crashed else 0


def main():
    if '--real' in sys.argv:
        return real_report()
    os.environ.pop('EVALUATE_MUTANT', None)
    ev = load_ev()
    base = checks(ev)
    bad = {k: v for k, v in base.items() if v}
    for k, v in bad.items():
        print(f'FAIL {k}: {"; ".join(v)}')
    print(f'checks: {len(base) - len(bad)}/{len(base)} pass')
    caught = 0
    for m, need in MUTANTS.items():
        os.environ['EVALUATE_MUTANT'] = m
        evm = load_ev()
        try:
            r = checks(evm)
        except Exception as x:
            r = {n: [f'crashed: {x}'] for n in need}
        missed = [n for n in need if not r.get(n)]
        hit = [n for n, v in r.items() if v]
        if missed:
            print(f'MUTANT NOT CAUGHT {m}: {missed} still pass')
        else:
            caught += 1
            if '-v' in sys.argv:
                print(f'mutant caught {m}: {need} (and {len(hit) - len(need)} more)')
    os.environ.pop('EVALUATE_MUTANT', None)
    load_ev()
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    ok = not bad and caught == len(MUTANTS)
    print(f'selftest: {"PASS" if ok else "FAIL"} — {len(base) - len(bad)}/{len(base)} checks, {caught}/{len(MUTANTS)} mutants caught')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
