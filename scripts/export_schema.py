#!/usr/bin/env python3
"""The export schema (DESIGN.md §4.2 step 4, OQ 8 (b)): the check every domain-level map passes to leave a fork (gate 1,
run by /contribute in its clean clone) and again in central CI (gate 7). Standard library and scripts/ only, no model,
no network.

Usage:
  export_schema.py check --universe UNIVERSE.json [--gate fork|central] FILE ...
  export_schema.py --selftest
Exit: 0 every file admitted · 1 any refused (each refusal printed with the check that refused it) · 2 usage error

At gate 1 FILE is each file /contribute would export as a map; at gate 7 it is each file the PR adds or changes under the
maps folder (a declared-universe file there, schema Universe/1, is the universe itself and is not a map). The refusals are
the same at both gates, so a per-company record is refused in central too.

A domain-level map (DomainMap/1) is one domain, its company list taken whole from the declared registrant universe
(scripts/build_universe.py) by one public classification, and for each company sourced facts only:
  {"schema": "DomainMap/1", "slug", "name", "aliases": [...], "related_domains": [...],
   "registrant_list": {"sources": [{"name", "url", "as_of"}, ...], "selection": {"field": "industry|sector|sic", "in": [...]}},
   "companies": [{"ticker", "name", "cik", "facts": [{"fact", "url", "quote", "as_of", "doc"?}]}]}
Its checks, each a function below:
  record     a file that is not a DomainMap/1 is refused; a per-company record (a company profile, a card, anything one
             company's) is refused by name: no export of one exists (OQ 8 (b));
  fields     every key is DomainMap/1's: a verdict, a criteria status, a ranking, a position, a size, a set, a trade date or
             any field naming the sending fork (a run, an operator, a contributor, an account) is refused, by category;
  values     no string carries a run id, an e-mail address or a local path, and no fact's own words carry a verdict, a
             criteria status or a rank;
  citation   the registrant list is cited: every source with an http(s) URL and a date, and they are the declared
             universe's own sources;
  selection  the company list equals the selection recomputed from the universe: a company added (from the fork's queue
             or watchlist) or dropped is refused, each named;
  facts      every fact carries its URL, a verbatim quote and its as_of.
"""
import copy, json, os, re, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_universe import select  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
FX = os.path.join(HERE, 'fixtures', 'export_schema')
ALLOWED = {
    '$': {'schema', 'slug', 'name', 'aliases', 'related_domains', 'registrant_list', 'companies'},
    'registrant_list': {'sources', 'selection'},
    'source': {'name', 'url', 'as_of'},
    'selection': {'field', 'in'},
    'company': {'ticker', 'name', 'cik', 'facts'},
    'fact': {'fact', 'url', 'quote', 'as_of', 'doc'},
}
CATEGORY = [   # (category, key words): the refusals the design names, so a refusal says which rule it is
    ('a verdict', {'verdict', 'status', 'result', 'pass', 'fail', 'outcome', 'screen_result', 'decision'}),
    ('a criteria status', {'criteria', 'criteria_status', 'halal', 'compliance', 'compliant', 'screen', 'purify'}),
    ('a ranking', {'rank', 'ranking', 'score', 'tier', 'top', 'leader', 'order', 'priority'}),
    ('a position', {'position', 'positions', 'held', 'holding', 'holdings', 'shares', 'quantity', 'account', 'watch',
                    'watchlist', 'queue'}),
    ('a size', {'size', 'weight', 'value', 'market_value', 'cost', 'cost_basis', 'amount', 'allocation'}),
    ('a set', {'set', 'set_id', 'sets', 'criteria_set', 'standard'}),
    ('a trade date', {'trade_date', 'trade', 'bought', 'sold', 'bought_on', 'sold_on', 'entry_date', 'exit_date'}),
    ('the sending fork\'s identity', {'fork', 'operator', 'author', 'contributor', 'owner', 'handle', 'email', 'user',
                                      'run', 'run_id', 'claimed_by', 'added_by', 'source_commit', 'built_by', 'origin'}),
]
RUN_ID = re.compile(r'\bRUN_[A-Z]\b|\bRUN_[A-Z]-\d{4}|\b[A-Z]-\d{4}-\d{2}-\d{2}-[a-z]')
EMAIL = re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
LOCAL = re.compile(r'(^|\s)(/[A-Za-z]+/[\w.-]+/|[A-Z]:\\\\|~/)')   # an absolute local path, not a URL
FACT_WORDS = re.compile(r'\b(PASS|FAIL|BORDERLINE|SPLIT|PURIFY|EXCLUDED?|BUY|SELL|HOLD)\b|\b(halal|haram|shariah|'
                        r'non-compliant|ranked|ranking)\b|#\d+\b', re.I)
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
URL = re.compile(r'^https?://\S+$')


def category(key):
    k = str(key).lower()
    for cat, words in CATEGORY:
        if k in words or any(k.startswith(w + '_') or k.endswith('_' + w) for w in words):
            return cat
    return None


def load(path):
    text = open(path, encoding='utf-8').read()
    try:
        return json.loads(text), text
    except ValueError:
        return None, text


def check_record(m, text, name):
    """A file that is not a DomainMap/1; a per-company record by name."""
    if isinstance(m, dict) and m.get('schema') == 'DomainMap/1':
        return []
    one = None
    if isinstance(m, dict) and (m.get('type') in ('company', 'card', 'profile') or 'ticker' in m or 'cik' in m):
        one = m.get('ticker') or m.get('cik')
    fm = re.match(r'\s*```json\s*\n(.*?)\n```', text, re.S)
    if one is None and fm:
        try:
            f = json.loads(fm.group(1))
            if f.get('type') == 'company' or 'ticker' in f:
                one = f.get('ticker')
        except ValueError:
            pass
    if one is not None:
        return [f'(record) {name}: a per-company record ({one}): per-company records never leave a fork (OQ 8 (b)); a '
                'company\'s facts leave only as rows of a domain-level map']
    return [f'(record) {name}: not a domain-level map (schema DomainMap/1): nothing else leaves a fork through this export']


def check_fields(m, name):
    out = []

    def walk(x, level, path):
        if not isinstance(x, dict):
            return
        for k, v in x.items():
            if k not in ALLOWED[level]:
                cat = category(k)
                out.append(f'(fields) {name}: {path}.{k} is ' + (f'{cat}, which a map never carries' if cat else
                                                                 'not a DomainMap/1 field'))
                continue
            if level == '$' and k == 'registrant_list':
                walk(v, 'registrant_list', f'{path}.{k}')
            elif level == 'registrant_list' and k == 'sources' and isinstance(v, list):
                for i, s in enumerate(v):
                    walk(s, 'source', f'{path}.sources[{i}]')
            elif level == 'registrant_list' and k == 'selection':
                walk(v, 'selection', f'{path}.selection')
            elif level == '$' and k == 'companies' and isinstance(v, list):
                for i, c in enumerate(v):
                    walk(c, 'company', f'$.companies[{i}]')
            elif level == 'company' and k == 'facts' and isinstance(v, list):
                for i, f in enumerate(v):
                    walk(f, 'fact', f'{path}.facts[{i}]')
    walk(m, '$', '$')
    return out


def strings(x, path='$'):
    if isinstance(x, str):
        yield path, x
    elif isinstance(x, dict):
        for k, v in x.items():
            yield from strings(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from strings(v, f'{path}[{i}]')


def check_values(m, name):
    out = []
    for p, s in strings(m):
        for rx, what in ((RUN_ID, 'a run id'), (EMAIL, 'an e-mail address'), (LOCAL, 'a local path')):
            if rx.search(s):
                out.append(f'(values) {name}: {p} carries {what}, which names the sending fork')
        if p.endswith('.fact') and FACT_WORDS.search(s):
            out.append(f'(values) {name}: {p} words a verdict, a criteria status or a rank '
                       f'({FACT_WORDS.search(s).group(0)!r}): a fact is the source\'s, never the fork\'s reading')
    return out


def check_citation(m, universe, name):
    rl = m.get('registrant_list') if isinstance(m.get('registrant_list'), dict) else {}
    srcs = rl.get('sources') if isinstance(rl.get('sources'), list) else []
    out = []
    if not srcs:
        return [f'(citation) {name}: the registrant list is not cited (registrant_list.sources with URL and date)']
    for i, s in enumerate(srcs):
        if not URL.match(str((s or {}).get('url', ''))):
            out.append(f'(citation) {name}: registrant source {i + 1} has no http(s) URL')
        if not DATE.match(str((s or {}).get('as_of', ''))):
            out.append(f'(citation) {name}: registrant source {i + 1} has no date (as_of YYYY-MM-DD)')
    mine = sorted((s.get('url'), s.get('as_of')) for s in srcs if isinstance(s, dict))
    theirs = sorted((s['url'], s['as_of']) for s in universe['sources'])
    if not out and mine != theirs:
        out.append(f'(citation) {name}: the registrant list cited is not the declared universe\'s sources {theirs}')
    return out


def check_selection(m, universe, name):
    rl = m.get('registrant_list') if isinstance(m.get('registrant_list'), dict) else {}
    sel = rl.get('selection') if isinstance(rl.get('selection'), dict) else {}
    try:
        want = select(universe, sel.get('field'), sel.get('in') or [])
    except ValueError as e:
        return [f'(selection) {name}: {e}']
    have = [c.get('ticker') for c in m.get('companies') or [] if isinstance(c, dict)]
    out = []
    for t in sorted(set(have) - set(want)):
        out.append(f'(selection) {name}: {t} is not in the domain\'s selection from the universe: a company added by '
                   'the fork (its queue, its watchlist) is refused')
    for t in sorted(set(want) - set(have)):
        out.append(f'(selection) {name}: {t} is in the domain\'s selection and was dropped: the list is taken whole')
    if len(have) != len(set(have)):
        out.append(f'(selection) {name}: a company is listed twice')
    ciks = {c['ticker']: c.get('cik') for c in universe['companies']}
    for c in m.get('companies') or []:
        if isinstance(c, dict) and c.get('ticker') in ciks and c.get('cik') != ciks[c['ticker']]:
            out.append(f'(selection) {name}: {c["ticker"]} carries CIK {c.get("cik")}, the universe says {ciks[c["ticker"]]}')
    return out


def check_facts(m, name):
    out = []
    for i, c in enumerate(m.get('companies') or []):
        for j, f in enumerate((c or {}).get('facts') or []):
            p = f'$.companies[{i}].facts[{j}]'
            if not URL.match(str(f.get('url', ''))):
                out.append(f'(facts) {name}: {p} has no http(s) URL')
            if len(str(f.get('quote', '')).strip('"“” ')) < 8:
                out.append(f'(facts) {name}: {p} has no verbatim quote')
            if not DATE.match(str(f.get('as_of', ''))):
                out.append(f'(facts) {name}: {p} has no as_of date')
    return out


def check_file(path, universe, gate='fork'):
    m, text = load(path)
    name = os.path.basename(path)
    if gate == 'central' and isinstance(m, dict) and m.get('schema') == 'Universe/1':
        return []
    out = check_record(m, text, name)
    if out:
        return out
    return (check_fields(m, name) + check_values(m, name) + check_citation(m, universe, name)
            + check_selection(m, universe, name) + check_facts(m, name))


# ------------------------------------------------------------------------------------------------- self-test
def planted():
    """(label, mutate, the check that must refuse it); None for the good map."""
    def put(path, key, val):
        def f(m):
            x = m
            for p in path:
                x = x[p]
            x[key] = val
        return f
    c0 = ['companies', 0]
    f0 = ['companies', 0, 'facts', 0]
    return [
        ('the good map is admitted', lambda m: None, None),
        ('a verdict', put(c0, 'verdict', 'PASS'), 'fields'),
        ('a criteria status', put(c0, 'criteria', {'ex-set@0.1.0': 'PASS'}), 'fields'),
        ('a ranking', put(c0, 'rank', 1), 'fields'),
        ('a position', put(c0, 'held', True), 'fields'),
        ('a size', put(c0, 'weight', 0.12), 'fields'),
        ('a set', put(['registrant_list'], 'set', 'ex-set@0.1.0'), 'fields'),
        ('a trade date', put(c0, 'trade_date', '2026-01-10'), 'fields'),
        ('the sending fork\'s identity (a field)', put([], 'contributor', 'ex-handle'), 'fields'),
        ('the sending fork\'s identity (a run id in a fact)', put(f0, 'doc', 'from RUN_W-2026-01-12'), 'values'),
        ('the sending fork\'s identity (an e-mail address)', put(f0, 'doc', 'ask ex-operator@mail.example.org'), 'values'),
        ('the sending fork\'s identity (a local path)', put(f0, 'doc', 'saved at /srv/ex-fork/notes/aaa.md'), 'values'),
        ('a verdict worded inside a fact', put(f0, 'fact', 'binders were 62% of revenue; PASS'), 'values'),
        ('a company added from the fork\'s queue or watchlist',
         lambda m: m['companies'].append({'ticker': 'EX-CCC', 'name': 'Example Thermal Inc', 'cik': 9000003, 'facts': []}),
         'selection'),
        ('a company dropped from the selection', lambda m: m['companies'].pop(2), 'selection'),
        ('a selection by a hand-picked ticker list',
         put(['registrant_list', 'selection'], 'field', 'ticker'), 'selection'),
        ('the registrant list not cited', lambda m: m['registrant_list'].pop('sources'), 'citation'),
        ('a registrant source without its URL', put(['registrant_list', 'sources', 0], 'url', ''), 'citation'),
        ('a registrant source without its date', lambda m: m['registrant_list']['sources'][1].pop('as_of'), 'citation'),
        ('a registrant list other than the declared universe\'s',
         put(['registrant_list', 'sources', 1], 'url', 'https://listings.example.org/other.csv'), 'citation'),
        ('a fact without its quote', put(f0, 'quote', ''), 'facts'),
        ('a fact without its date', lambda m: m['companies'][0]['facts'][0].pop('as_of'), 'facts'),
    ]


def selftest():
    universe = json.load(open(os.path.join(FX, 'universe.json'), encoding='utf-8'))
    good = json.load(open(os.path.join(FX, 'map_good.json'), encoding='utf-8'))
    fails, n = 0, 0
    with tempfile.TemporaryDirectory() as td:
        cases = []
        for label, fn, want in planted():
            m = copy.deepcopy(good)
            fn(m)
            p = os.path.join(td, f'case{len(cases)}.json')
            json.dump(m, open(p, 'w', encoding='utf-8'))
            cases.append((label, p, want))
        cases += [('a standalone per-company record (a card)', os.path.join(FX, 'record_card.json'), 'record'),
                  ('a standalone per-company record (a company profile)', os.path.join(FX, 'record_company.md'), 'record'),
                  ('a file that is not a map', os.path.join(FX, '..', 'build_universe', 'listing_pipe.txt'), 'record')]
        for gate in ('fork', 'central'):
            for label, p, want in cases:
                got = check_file(p, universe, gate)
                hit = (not got) if want is None else any(g.startswith(f'({want})') for g in got)
                n += 1
                fails += not hit
                print(f'  {"ok    " if hit else "FAILED"} gate {"1" if gate == "fork" else "7"} ({gate}): {label}'
                      + ('' if want is None else f' -> refused by {want}') + ('' if hit else f'; got {got[:2]}'))
        got = check_file(os.path.join(FX, 'universe.json'), universe, 'central')
        n += 1
        fails += bool(got)
        print(f'  {"ok    " if not got else "FAILED"} gate 7: the universe file in the PR is not read as a map')
    print(f'export_schema selftest: {n - fails}/{n}')
    return 1 if fails else 0


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] != ['check']:
        print(__doc__.split('\n\n')[1])
        return 2
    gate, universe, files, it = 'fork', None, [], iter(argv[1:])
    for a in it:
        if a == '--gate':
            gate = next(it, '')
        elif a == '--universe':
            universe = next(it, None)
        else:
            files.append(a)
    if gate not in ('fork', 'central') or not universe or not files:
        print(__doc__.split('\n\n')[1])
        return 2
    u = json.load(open(universe, encoding='utf-8'))
    bad = 0
    for f in files:
        refusals = check_file(f, u, gate)
        if refusals:
            bad += 1
            print(f'REFUSED {f}')
            for r in refusals:
                print(f'  {r}')
        else:
            print(f'ADMITTED {f} (gate {"1" if gate == "fork" else "7"})')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
