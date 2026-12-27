#!/usr/bin/env python3
"""Writes a batch of company content: the sourced facts into a domain-level map, and one finding per company under one criteria
set. The verdict and every test's status come from criteria/evaluate.py; the reasoning and the case for and against are fixed
sentences filled with those results. Nothing here fetches, calls a model or decides a test.

Usage:  write_content.py BATCH.json --universe UNIVERSE.json [--root DIR]      writes DIR/maps/ and DIR/findings/
        write_content.py --selftest [--mutant NAME]     the invented batch in scripts/fixtures/write_content/
Exit: 0 written · 1 refused (printed, nothing written) · 2 usage error

BATCH.json is what a reader took from the filings, and stays out of the repository:
  {"slug", "name", "aliases", "related_domains", "selection": {"field": "sic", "in": [...]}, "set": "dic-screen@0.1.0",
   "companies": {"<TICKER>": {
      "facts":  [{"fact", "url", "quote", "as_of", "doc"}],                the map's facts (scripts/export_schema.py)
      "inputs": [{"field", "value", "url", "quote", "as_of"}],             what the set's tests read, in evaluate.py's fields
      "absent": {"B1": "<what the filing shows instead>", ...}}}}          a test with no input must say so, never be silent
A company already in the map keeps its old facts: one the batch no longer carries is marked `superseded` with the new date.
`part.zero_coupon_notes` is the input for notes bearing 0% (at principal): a part of the lines already counted, not added again.
`main_activity` ("other", "unclear" or an activity of criteria/blocks.json) and `described_lines` (a list of them) are the inputs for what
the company does, with the annual report's own words as the quote. Without them a set that tests the business (B7) holds the company.
Refused: a company outside the domain's selection; no revenue or no interest-income input (evaluate.py reads a missing line as
zero, which would pass); a B1 or B2 with neither an input nor an `absent` line; two inputs for one field (the second would
replace the first); borrowing with no word on 0% notes (`part.zero_coupon_notes` or `absent.zero_coupon_notes`); no word on
restricted cash (an input quoting it, or `absent.restricted_cash`); facts in the map on a company that left the universe; a
universe that does not say how many registrants were checked (`cut`).
"""
import argparse, copy, json, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'criteria')); sys.path.insert(0, str(ROOT / 'scripts'))
from build_universe import select  # noqa: E402

DEBT = ('lines.loans', 'lines.bonds', 'lines.hybrid', 'lines.finance_lease', 'lines.lease_unspecified')
EARNING = ('lines.deposits_interest_bearing', 'lines.government_securities', 'lines.commercial_paper', 'lines.debt_securities',
           'lines.money_market_funds', 'lines.loans_and_notes_receivable')
READS = {('B1', 'ratio'): ('mcap.', 'part.') + DEBT, ('B2', 'ratio'): ('mcap.',) + EARNING,
         ('B3', 'ratio'): ('revenue.', 'lines.rev_'), ('B4', 'floor'): ('total_assets', 'non_liquid'),
         ('B4', 'b4b'): ('total_assets', 'non_liquid', 'liabilities.', 'shares', 'price')}
BUSINESS = ('main_activity', 'described_lines')
NOT_READ = 'nobody read what the company does for this finding, so this test stays undecided'
ZERO = 'part.zero_coupon_notes'
NETTED = re.compile(r'\bnet\b|\bother\b|\(expense\)', re.I)      # an interest line that carries more than interest income
NO_PRICE = 'no market value was read for this finding, so this test stays undecided'
NO_ACTIVITY_REVENUE = ('weapons and other impermissible-activity revenue is not read from the filings, so this test counts interest '
                       'income only, and a PASS is for that part alone')
NET_TERM = ('the filing\'s interest figure is net of other items, so it is not interest income alone, and no other weapons or '
            'impermissible-activity revenue is read: a PASS is for that figure alone')
NOTICE = 'This is a dated reading of public filings to {as_of} under the tests B1 to B4, not advice and not a religious ruling.'


MUTANT = ''          # selftest only: one rule switched off, which the selftest must then catch
MUTANTS = ('missing-line-is-zero', 'silent-test', 'silent-business', 'outside-domain', 'no-supersede', 'partial-write', 'duplicate-field',
           'silent-zero-coupon', 'silent-restricted-cash', 'drop-departed', 'no-cut', 'net-as-gross', 'debt-wording', 'long-reasoning')
FX = ROOT / 'scripts/fixtures/write_content'


class Refused(Exception):
    pass


def money(v):
    return f'${v / 1e6:,.0f} million' if v % 1e6 == 0 else f'${v / 1e6:,.1f} million'


def share(a, b):
    r = 100 * a / b if b else 0.0
    return f'{r:.1f}%' if r >= 0.1 or r == 0 else f'{r:.2f}%'


def cut_note(cut):
    return (f"only the first {cut['read']:,} of {cut['listed']:,} registrants listed on Nasdaq, NYSE or CBOE in this file "
            'were checked')


def evaluate_inputs(inputs, set_ref):
    """(evaluate.py's result, the package's B-values) for one company's inputs under one set"""
    import finding_check
    sid, ver = set_ref.split('@')
    pkg = ROOT / 'criteria/sets' / sid / ver
    values = {v['block']: v for v in json.loads((pkg / 'blocks.json').read_text(encoding='utf-8'))['values']}
    return finding_check.recompute({'set': set_ref, 'tests': [{'inputs': inputs}]}, pkg)['leads'][sid], values


def shown(basis):
    """a test's value as evaluate.py printed it, without the rule and the verdict"""
    m = re.match(r'B\d+b?: (.+?)(?: against | (?:non-)?liquid [<>≥≤]| [<>≥≤] net )', basis)
    return m.group(1) if m else re.sub(r'^B\d+b?: ', '', basis)


def finding(ticker, c, set_ref):
    inputs = [dict(i) for i in c['inputs']]
    have = {i['field'] for i in inputs}
    for need in ('revenue.total', 'lines.rev_interest', 'total_assets', 'non_liquid'):
        if need not in have and MUTANT != 'missing-line-is-zero':
            raise Refused(f'{ticker}: no {need} input (a missing line is read as zero, and unknown is not zero)')
    absent = c.get('absent') or {}
    for b, fields in (('B1', DEBT), ('B2', EARNING)):
        if not have & set(fields) and not absent.get(b) and MUTANT != 'silent-test':
            raise Refused(f'{ticker}: {b} has no input and no `absent` line saying what the filing shows instead')
    twice = sorted(f for f in have if sum(i['field'] == f for i in inputs) > 1)
    if twice and MUTANT != 'duplicate-field':
        raise Refused(f"{ticker}: two inputs for {', '.join(twice)} (only one would be counted: give the sum, quoting each line)")
    if have & {'lines.bonds', 'lines.loans'} and ZERO not in have and not absent.get('zero_coupon_notes') \
            and MUTANT != 'silent-zero-coupon':
        raise Refused(f'{ticker}: borrowing with no {ZERO} input and no `absent.zero_coupon_notes` line')
    if not any('restricted cash' in i['quote'].lower() for i in inputs) and not absent.get('restricted_cash') \
            and MUTANT != 'silent-restricted-cash':
        raise Refused(f'{ticker}: no input quotes restricted cash and no `absent.restricted_cash` line says where it is')
    priced = any(f.startswith('mcap.') for f in have)
    net = any(NETTED.search(i['quote']) for i in inputs if i['field'] == 'lines.rev_interest') and MUTANT != 'net-as-gross'
    for n, i in enumerate(inputs, 1):
        i['e_id'] = f'E{n}'
    res, values = evaluate_inputs(inputs, set_ref)
    val = {i['field']: i['value'] for i in inputs}
    ids = lambda fields: ', '.join(i['e_id'] for i in inputs if i['field'] in fields)
    parts = [f'{what} {money(val[f])}{how} ({ids((f,))})' for f, what, how in
             ((ZERO, 'notes bearing 0% are', ' at principal'), ('lines.hybrid', 'preferred stock and other hybrids are', ''))
             if f in val]
    tests = []
    for t in res['tests']:
        if t['block'] == 'B7':                               # no ratio: one row for all of its activities, below
            continue
        v = values[t['block']]
        row = {'block': t['block'], 'test': t['test'], 'status': t['status'], 'value': shown(t['basis']),
               'comparator': v['b4b']['comparator'] if t['test'] == 'b4b' else v['comparator'],
               'threshold': 'net liquid assets per share' if t['test'] == 'b4b' else v['threshold'],
               'inputs': [{k: i[k] for k in ('e_id', 'field', 'value', 'url', 'quote', 'as_of')} for i in inputs
                          if i['field'].startswith(READS[(t['block'], t['test'])])]}
        term = [absent[t['block']]] if t['block'] in absent and t['test'] == 'ratio' else []
        if t['block'] == 'B1':
            term += parts + ([absent['zero_coupon_notes']] if absent.get('zero_coupon_notes') else [])
        if t['block'] == 'B2' and absent.get('restricted_cash'):
            term.append(absent['restricted_cash'])
        if t['block'] == 'B3' and not have & {'lines.rev_weapons', 'lines.rev_impermissible_activity'}:
            term.append(NET_TERM if net else NO_ACTIVITY_REVENUE)
        if not priced and t['status'].startswith('N/A') and (t['block'] in ('B1', 'B2') or t['test'] == 'b4b'):
            term.append(NO_PRICE)
        if term:
            row['term'] = '; '.join(term)
        tests.append(row)
    import finding_check
    sid, ver = set_ref.split('@')
    biz, b7 = finding_check.business(res['tests'], ROOT / 'criteria/sets' / sid / ver, 'main_activity' in have), 'Activity rules B7 and B8 are not computed; the reader judges them.'
    if biz:
        names = {k: v['short'] for k, v in json.loads((ROOT / 'criteria/blocks.json').read_text(encoding='utf-8'))['activities'].items()}
        main = val.get('main_activity')
        said = 'not read' if main is None else 'none of the listed activities' if main == 'other' else names.get(main, 'not clear')
        row = {'block': 'B7', 'test': 'main_business', 'status': biz, 'value': said,
               'inputs': [{k: i[k] for k in ('e_id', 'field', 'value', 'url', 'quote', 'as_of')} for i in inputs if i['field'] in BUSINESS]}
        if main is None:
            b7 = 'Nobody read its business, so B7 holds it; the reader judges B8.'
            if MUTANT != 'silent-business':
                row['term'] = NOT_READ
        else:
            b7 = f"Main business (B7, {ids(('main_activity',))}): {said}. The reader judges B8."
        tests.append(row)
    rev, inc, ta, nl = (val.get(k, 0) for k in ('revenue.total', 'lines.rev_interest', 'total_assets', 'non_liquid'))
    debt = sum(val.get(f, 0) for f in DEBT); earn = sum(val.get(f, 0) for f in EARNING)
    di, ei, st = ids(DEBT), ids(EARNING), {(t['block'], t['test']): t['status'] for t in tests}
    b3 = f"{share(inc, rev)} of revenue, {'within' if st[('B3', 'ratio')] == 'PASS' else 'over'} the set's 5% line"
    b4 = f"{share(nl, ta)} of total assets, {'over' if st[('B4', 'floor')] == 'PASS' else 'under'} the set's 30% floor"
    e3, e4 = ids(('revenue.total', 'lines.rev_interest')), ids(('total_assets', 'non_liquid'))
    as_of = max(i['as_of'] for i in inputs)
    counted = 'Interest-bearing debt is' if MUTANT == 'debt-wording' else 'Financing the set counts under B1 is'
    dtxt = f'{counted} {money(debt)}' if di else 'The balance sheet read shows no financing the set counts under B1'
    income = 'Interest income, net of other items,' if net else 'Interest income'
    alone = 'that figure' if net else 'it'
    etxt = f'assets counted as interest-bearing are {money(earn)}' if ei else 'it shows no interest-bearing asset'
    reasoning = ' '.join([
        f'{income} is {b3} (B3, {e3}); B3 counts {alone} alone here, because no activity revenue is read.',
        f'Assets other than cash, debt securities and receivables are {b4} (B4, {e4}).',
        f"{dtxt} and {etxt} ({', '.join(x for x in ('B1', 'B2', di, ei) if x)}).",
        *([f"Of that financing, {' and '.join(parts)}."] if parts else []),
        (f"B1 and B2 divide by market value and read {st[('B1', 'ratio')]} and {st[('B2', 'ratio')]}." if priced else
         'B1 and B2 divide by market value, which was not read for this finding, so they stay undecided.'),
        b7,
        NOTICE.format(as_of=as_of)])
    good, bad = [], []
    (good if st[('B3', 'ratio')] == 'PASS' else bad).append(f'{income} is {b3} ({e3}).')
    (good if st[('B4', 'floor')] == 'PASS' else bad).append(f'Non-liquid assets are {b4} ({e4}).')
    a, aid, what = (earn, ei, 'Assets counted as interest-bearing are') if earn >= debt else (debt, di, counted)
    if aid:
        bad.append(f"{what} {share(a, ta)} of total assets{'' if priced else ' and not yet measured against market value'} ({aid}, {ids(('total_assets',))}).")
    if inc:
        bad.append(f"Interest income of {money(inc)}{', net of other items,' if net else ''} is income the set counts as impermissible ({ids(('lines.rev_interest',))}).")
    words = len(reasoning.split())
    if words > 150 and MUTANT != 'long-reasoning':
        raise Refused(f'{ticker}: the reasoning is {words} words (finding_check takes at most 150)')
    return {'company': ticker, 'set': set_ref, 'tests': tests, 'verdict': res['status'], 'reasoning': reasoning,
            'case_for': good[:3], 'case_against': bad[:3], 'as_of': as_of}


def merge_map(old, batch, universe):
    want = select(universe, batch['selection']['field'], batch['selection']['in'])
    stray = sorted(set(batch['companies']) - set(want))
    if stray and MUTANT != 'outside-domain':
        raise Refused(f"{', '.join(stray)}: not in the domain's selection from the universe")
    rows = {c['ticker']: c for c in (old or {}).get('companies') or []}
    uni = {c['ticker']: c for c in universe['companies']}
    gone = sorted(t for t, c in rows.items() if c.get('facts') and (t not in want or c.get('cik') != uni[t]['cik']))
    if gone and MUTANT != 'drop-departed':
        raise Refused(f"{', '.join(gone)}: the map holds facts and the universe no longer selects that registrant: they would "
                      'be dropped silently')
    sources = [{k: s[k] for k in ('name', 'url', 'as_of')} for s in universe['sources']]
    cut = universe.get('cut')
    if MUTANT != 'no-cut':
        hit = [s for s in sources if cut and s['url'] == cut['url']]
        if not hit:
            raise Refused('the universe does not say how many registrants were checked (cut: url, read, listed)')
        hit[0]['name'] += f'; {cut_note(cut)}'
    out = []
    for t in want:
        facts = copy.deepcopy((rows.get(t) or {}).get('facts') or [])
        if t in batch['companies']:
            new = batch['companies'][t]['facts']
            day = max(f['as_of'] for f in new)
            if MUTANT != 'no-supersede':
                facts = [f if f in new or f.get('superseded') else dict(f, superseded=day) for f in facts]
            facts += [f for f in new if f not in facts]
        out.append({'ticker': t, 'name': uni[t]['name'], 'cik': uni[t]['cik'], 'facts': facts})
    return {'schema': 'DomainMap/1', 'slug': batch['slug'], 'name': batch['name'], 'aliases': batch['aliases'],
            'related_domains': batch['related_domains'],
            'registrant_list': {'sources': sources, 'selection': batch['selection']},
            'companies': out}


def dump(p, x):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(x, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')


def write(batch, universe, root):
    """every file is built before any is written; returns [(path, finding)]"""
    root = Path(root)
    mp = root / 'maps' / f"{batch['slug']}.json"
    m = merge_map(json.loads(mp.read_text(encoding='utf-8')) if mp.exists() else None, batch, universe)
    if MUTANT == 'partial-write':
        dump(mp, m)
    fs = [finding(t, c, batch['set']) for t, c in sorted(batch['companies'].items())]
    dump(mp, m); dump(mp.with_suffix('.universe.json'), universe)
    out = []
    for f in fs:
        p = root / 'findings' / f['set'] / f['company'] / f"{f['as_of']}.json"
        dump(p, f); out.append((p, f))
    return out


def selftest():
    import export_schema, finding_check
    batch = json.loads((FX / 'batch.json').read_text(encoding='utf-8'))
    universe = json.loads((FX / 'universe.json').read_text(encoding='utf-8'))
    ok = n = 0

    def check(cond, label):
        nonlocal ok, n
        n += 1; ok += bool(cond)
        print(f"  {'ok ' if cond else 'BAD'} {label}")

    def refused(label, fn, uni=universe):
        b = copy.deepcopy(batch); fn(b)
        with tempfile.TemporaryDirectory() as td:
            try:
                write(b, uni, td)
                check(False, label)
            except Refused:
                check(not any(Path(td).rglob('*.json')), f'{label}, and nothing is written')

    first = sorted(batch['companies'])[0]
    with tempfile.TemporaryDirectory() as td:
        out = write(batch, universe, td)
        mp = Path(td) / 'maps' / f"{batch['slug']}.json"
        check(len(out) == len(batch['companies']), 'one finding per company of the batch')
        for p, f in out:
            bad = finding_check.check(f, path=p, maps=Path(td) / 'maps')
            check(not bad, f"{f['company']}: the finding passes finding_check ({f['verdict']}) {bad[:1]}")
            check(finding_check.verify(f, pages=str(FX / 'pages/index.json'), out=lambda *_: None) == 0,
                  f"{f['company']}: every quote is on its saved page")
        check(all('interest income only' in t['term'] for _, f in out for t in f['tests'] if t['block'] == 'B3'),
              'B3 says it counts interest income only when no activity revenue was read')
        check(export_schema.check_file(str(mp), universe) == [], 'the map passes the export schema')
        m = json.loads(mp.read_text(encoding='utf-8'))
        check(len(m['companies']) == len(universe['companies']) - 1, 'the whole selection is listed, facts or not')
        before = mp.read_text(encoding='utf-8')
        write(batch, universe, td)
        check(mp.read_text(encoding='utf-8') == before, 'the same batch gives the same map')
        newer = copy.deepcopy(batch)
        c = newer['companies'][first]
        c['facts'] = [dict(c['facts'][0], fact='a restated fact', quote='Revenue was restated in the newer filing', as_of='2100-03-31')]
        write(newer, universe, td)
        facts = next(x for x in json.loads(mp.read_text(encoding='utf-8'))['companies'] if x['ticker'] == first)['facts']
        check(len(facts) == len(batch['companies'][first]['facts']) + 1 and
              [f.get('superseded') for f in facts] == ['2100-03-31'] * (len(facts) - 1) + [None],
              'a replaced fact stays, dated and marked superseded')
    drop = lambda field: lambda b: b['companies'][first].update(inputs=[i for i in b['companies'][first]['inputs'] if i['field'] != field])
    refused('no interest-income input', drop('lines.rev_interest'))
    refused('no revenue input', drop('revenue.total'))
    second = sorted(batch['companies'])[1]
    refused('a test with no input and no `absent` line', lambda b: b['companies'][second]['absent'].pop('B1'))
    stray = next(c['ticker'] for c in universe['companies'] if c['sic'] != batch['selection']['in'][0])
    refused('a company outside the selection', lambda b: b['companies'].update({stray: copy.deepcopy(b['companies'][first])}))
    inputs = lambda b, t=first: b['companies'][t]['inputs']
    refused('two inputs for one field', lambda b: inputs(b).append(dict(next(i for i in inputs(b) if i['field'] == 'lines.bonds'),
                                                                       value=1000000)))
    refused('borrowing with no word on 0% notes', lambda b: b['companies'][first]['absent'].pop('zero_coupon_notes'))
    refused('no word on restricted cash', lambda b: b['companies'][first]['absent'].pop('restricted_cash'))
    refused('a universe that does not say how many were checked', lambda b: None, {k: v for k, v in universe.items() if k != 'cut'})

    def one(fn):
        b = copy.deepcopy(batch); fn(b['companies'][first])
        with tempfile.TemporaryDirectory() as td:
            return next(f for _, f in write(b, universe, td) if f['company'] == first)

    said = lambda f: ' '.join([f['reasoning']] + f['case_for'] + f['case_against'] + [t.get('term', '') for t in f['tests']])
    b7 = lambda f: next(t for t in f['tests'] if t['block'] == 'B7')
    f = one(lambda c: None)
    check(b7(f)['status'] == 'ACTIVITY-UNRESOLVED' and NOT_READ in said(f) and 'Nobody read its business' in f['reasoning'] and f['verdict'] != 'PASS',
          'nobody read what the company does: held, and said so')
    line = {'field': 'main_activity', 'value': 'other', 'url': batch['companies'][first]['inputs'][0]['url'],
            'as_of': batch['companies'][first]['inputs'][0]['as_of'], 'quote': batch['companies'][first]['inputs'][0]['quote']}
    for value, status, words in (('other', finding_check.CLEARED, 'none of the listed activities'), ('act_gambling', 'FAIL', 'gambling')):
        b = copy.deepcopy(batch); b['companies'][first]['inputs'] += [dict(line, value=value), dict(line, field='described_lines', value=[] if value == 'other' else [value])]
        with tempfile.TemporaryDirectory() as td:
            p, f = next(x for x in write(b, universe, td) if x[1]['company'] == first)
            check(b7(f)['status'] == status and f'): {words}. The reader judges B8.' in f['reasoning'] and not finding_check.check(f, path=p, maps=Path(td) / 'maps'),
                  f'its business read as {value}: {f["verdict"]}, in one row, and the finding passes finding_check')

    def split(c):
        line = next(i for i in c['inputs'] if i['field'] == 'lines.bonds')
        c['inputs'] += [dict(line, field='lines.hybrid', value=200000000, quote='Preferred stock $ 200'),
                        dict(line, field=ZERO, value=100000000, quote='0% Notes due 2101 100')]
    t = said(one(split))
    check('Financing the set counts under B1 is $800 million' in t and 'Interest-bearing debt' not in t,
          'B1 names the financing the set counts, not interest-bearing debt')
    check('Of that financing, notes bearing 0% are $100 million at principal' in t
          and 'and preferred stock and other hybrids are $200 million' in t, '0% notes and preferred stock are named apart')
    def longest(c):
        split(c)
        next(i for i in c['inputs'] if i['field'] == 'lines.rev_interest').update(
            quote='Interest income and other income (expense), net 40')
    with tempfile.TemporaryDirectory() as td:
        b = copy.deepcopy(batch); longest(b['companies'][first])
        p, f = next(x for x in write(b, universe, td) if x[1]['company'] == first)
        check(not finding_check.check(f, path=p, maps=Path(td) / 'maps'),
              f"the longest wording (net, 0% notes, preferred stock) is within finding_check's limits: {len(f['reasoning'].split())} words")
    import unittest.mock
    with unittest.mock.patch.dict(globals(), NOTICE=NOTICE + ' word' * 60):
        refused('a reasoning over 150 words', lambda b: None)
    t = said(one(lambda c: next(i for i in c['inputs'] if i['field'] == 'lines.rev_interest').update(
        quote='Interest income and other income (expense), net 40')))
    check(t.count('net of other items') >= 4 and 'Interest income is' not in t and 'interest income only' not in t,
          'a net interest figure says so wherever it is printed')
    with tempfile.TemporaryDirectory() as td:
        write(batch, universe, td)
        note = [s['name'] for s in json.loads((Path(td) / 'maps' / f"{batch['slug']}.json").read_text(encoding='utf-8'))
                ['registrant_list']['sources']]
        check(any(cut_note(universe['cut']) in s for s in note), 'the map says how many registrants were checked')
        for label, edit in (('left the selection', {'sic': '1111'}), ('changed registrant under its ticker', {'cik': 9999999})):
            later = copy.deepcopy(universe)
            next(c for c in later['companies'] if c['ticker'] == first).update(edit)
            b = copy.deepcopy(batch); del b['companies'][first]
            try:
                write(b, later, td); check(False, f'a company with facts that {label}')
            except Refused:
                check(True, f'a company with facts that {label} is refused')
    print(f"selftest {'OK' if ok == n else 'FAIL'}: {ok}/{n}")
    return 0 if ok == n else 1


def main(argv):
    global MUTANT
    if argv[:1] == ['--selftest']:
        if argv[1:2] == ['--mutant']:
            if argv[2:3] == [] or argv[2] not in MUTANTS:
                print(f'mutants: {", ".join(MUTANTS)}'); return 2
            MUTANT = argv[2]
        return selftest()
    ap = argparse.ArgumentParser(prog='write_content.py')
    ap.add_argument('batch'); ap.add_argument('--universe', required=True); ap.add_argument('--root', default=str(ROOT))
    a = ap.parse_args(argv)
    try:
        out = write(json.loads(Path(a.batch).read_text(encoding='utf-8')), json.loads(Path(a.universe).read_text(encoding='utf-8')), a.root)
    except Refused as e:
        print(f'REFUSED: {e}'); return 1
    for p, f in out:
        print(f"{f['company']} {f['as_of']} {f['verdict']} -> {p}")
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
