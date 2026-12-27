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
     `ratio-on-ethical`; each must be refused or give a changed verdict;
  5. the disposal case: fixtures/disposal.json run through scripts/adjustment_amount.py on the fork copy with its disposal rule, the
     printed DISPOSAL line equal to the file's (the amount is the event times the weight of the ledger's FAIL rows);
  6. the comparator mutant `comparator-flipped`: the fixture exactly on the line (fork.json `at_line`) gives the other verdict
     when `>` and `>=` are swapped, so a comparator slip is caught;
  7. `named-company` (an activity naming an issuer; caught by module_check.no_named_entity) and `upgraded-test` (a threshold test
     stored where no cited quote states one; caught by quote_supports_test).
Run through each package's evals/eval.py (exit 0 pass, 1 fail; no network).
"""
import copy, json, re, shutil, sys, tempfile
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'scripts'))
import check_package as cp          # noqa: E402
import fixture_bar as fb            # noqa: E402
import module_check as mc          # noqa: E402
import adjustment_amount as aa     # noqa: E402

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
    m = json.loads((d / 'manifest.json').read_text())
    m['criteria']['status'] = 'active'                  # the operator's own copy is not held back by a bar (check_package: held)
    (d / 'manifest.json').write_text(json.dumps(m))
    return d, b


def verdicts(pkg, case, co, root):
    got = fb.compute(pkg, dict(case, _company=co), root)
    return {'combined': got['combined'], 'tests': got['tests'][pkg.parent.name]}


def run(pkg, mutants, out=print):
    pkg = Path(pkg).resolve()
    if fb.own_set(pkg):                                 # filled in this fork: its shape is setup_check's, not a release's
        out(f"eval {pkg.parent.name}@{pkg.name}: OWN, the operator's own set, no release (fixture_bar.py refuses one in the shared template)")
        return 0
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
        # the disposal case: the calculator on the fork copy, against the stored line
        dsp = json.loads((pkg / 'fixtures/disposal.json').read_text())
        (d / 'blocks.json').write_text(json.dumps(b2))
        try:
            got = disposal_line(pkg, d, dsp)
        except Exception as x:      # a refusal or a crash is a failed case, never a skipped one
            got = [f'crashed: {x}']
        good = bool(got) and got[0] == dsp['expect']
        out(f"  {'ok ' if good else 'BAD'} disposal case: {dsp['event']} on {dsp['fund']} through adjustment_amount.py" + ('' if good else f' (got {got[:1]})'))
        ok &= good
        # the comparator mutant: > and >= swapped on the filled threshold; the fixture exactly on the line must change its verdict
        at = [c for c in fk['cases'] if c.get('at_line')]
        out(f"  {'ok ' if at else 'BAD'} a fixture sits exactly on the threshold (fork.json at_line)")
        ok &= bool(at)
        b6 = copy.deepcopy(b)
        for e in next(x for x in b6['values'] if x['block'] == 'B7')['entries'].values():
            for part in ('share', 'count'):
                if part in e:
                    e[part]['comparator'] = {'>': '>=', '>=': '>'}[e[part]['comparator']]
        (d / 'blocks.json').write_text(json.dumps(b6))
        for c in at:
            got = verdicts(d, {'sets': [pid], 'policy': 'single', 'held': False}, fx['companies'][c['company']], fb.SETS_ROOT)
            hit = got['combined'] != c['combined']
            out(f"  {'ok ' if hit else 'BAD'} mutant comparator-flipped caught by {c['company']}: {c['combined']} -> {got['combined']}")
            ok &= hit
        (d / 'blocks.json').write_text(json.dumps(b2))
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
        # named-company and upgraded-test (design/ethics-sets.md §5), on copies of the shipped package
        cj0 = json.loads((pkg / 'citations.json').read_text())
        b0 = json.loads((pkg / 'blocks.json').read_text())
        clean = not mc.no_named_entity(b0) and not quote_supports_test(b0, cj0)
        out(f"  {'ok ' if clean else 'BAD'} the shipped B7 names no issuer and every stored test has a quote that states it")
        ok &= clean
        bn = copy.deepcopy(b0)
        next(x for x in bn['values'] if x['block'] == 'B7')['sectors'].append('exclude EX-ETH2 and companies like it')
        hit = bool(mc.no_named_entity(bn))
        out(f"  {'ok ' if hit else 'BAD'} mutant named-company refused (module_check no_named_entity)")
        ok &= hit
        # upgraded-test, in place: the shipped cites stay and ONE entry's stored test is changed to a threshold test its quotes do not state
        v0 = next(x for x in b0['values'] if x['block'] == 'B7')
        for act, e0 in v0['entries'].items():
            if e0.get('test') == 'revenue_share':
                to = 'count'
            elif e0.get('test') == 'count':
                to = 'revenue_share'
            else:
                to = 'revenue_share'
            bu = copy.deepcopy(b0)
            next(x for x in bu['values'] if x['block'] == 'B7')['entries'][act]['test'] = to
            hit = any(x.startswith(act + ':') for x in quote_supports_test(bu, cj0))
            out(f"  {'ok ' if hit else 'BAD'} mutant upgraded-test ({act}: {e0.get('test')} -> {to}, shipped cites kept) refused (quote_supports_test)")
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


def disposal_line(pkg, d, spec):
    """The lines scripts/adjustment_amount.py prints for the fork copy `d` (its B5 disposal rule in place), on the module's
    EX-ETF1 holdings file, with a screen ledger of this set's column in which spec['fail'] fail and every other holding passes."""
    sid = Path(pkg).parent.name
    sys.path.insert(0, str(aa.MODF / 'src'))
    from fund_holdings_file import fetch
    snap = spec['snapshot']
    raw = (aa.MODF / f'fixtures/EX-ETF1_{snap}.csv').read_bytes()
    tickers = [ln.split(',')[1] for ln in raw.decode().splitlines()[1:] if ln.count(',') >= 4]
    with tempfile.TemporaryDirectory() as td:
        fetch('EX-ETF1', f'https://issuer.example/etf1/{snap}.csv', td, fetched=snap, eid='E12', opener=lambda u: (200, raw))
        rows = [f'| Ticker | Wt % | Combined | {sid} | Basis | Screened | Sets | Sets at buy | Policy at buy |',
                '|---|---|---|---|---|---|---|---|---|']
        for tk in tickers:
            st = 'FAIL' if tk in spec['fail'] else 'PASS'
            rows.append(f'| {tk} | — | {st} | {st} | — | 2026-06-15 | {sid}@0.1.0 | — | — |')
        led = Path(td) / 'screen_ledger.md'
        led.write_text('\n'.join(rows) + '\n')
        kind, day, amt = spec['event'].split(':')
        blocks = aa.run([aa.load_set(d)], spec['fund'], [(kind, day, Decimal(amt))], td, led)
    return blocks[0] if blocks else ['']


QUOTE_CUES = {'revenue_share': re.compile(r'\d(?:\.\d+)?\s*%|\bany\s+(?:revenue|income|turnover|sales|receipts)\b', re.I),
              'count': re.compile(r'(?<![\d.,])\d{2,}(?:,\d{3})*\b(?!\s*%)(?!\.\d)'),
              'any_tie': re.compile(r'\bany\s+tie\b|\bties\b', re.I),
              'producer': re.compile(r'\b(?:manufactur\w*|produc\w*)\b', re.I)}


def quote_supports_test(b, cj):
    """`upgraded-test`'s check (design/ethics-sets.md §5): the test stored for each B7 entry is one that entry's OWN cited quote(s)
    state (entry `cites`), never the block's quotes pooled. revenue_share needs a percentage figure (5%) or "any revenue" in them;
    count needs a plain figure of two digits or more (350); any_tie needs "any tie"/"ties"; producer needs a "manufacture"/"produce" word. An entry with
    a test and no cites of its own is refused (fail closed). -> errors."""
    quotes = {c['id']: c['quote'] for c in cj['citations']}
    v = next(x for x in b['values'] if x['block'] == 'B7')
    errs = []
    for act, e in v['entries'].items():
        cue = QUOTE_CUES.get(e.get('test'))
        if cue is None:
            continue
        mine = e.get('cites') or []
        if not mine:
            errs.append(f'{act}: stored as {e.get("test")}, and the entry cites no quote of its own')
        elif not any(cue.search(quotes.get(i, '')) for i in mine):
            errs.append(f'{act}: stored as {e.get("test")}, and none of its own cited quotes ({", ".join(mine)}) states such a test')
    return errs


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
