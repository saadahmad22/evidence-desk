#!/usr/bin/env python3
"""input.coverage-map: validate knowledge-map files against the module's README schema. Standard library only, no model.

  map_validate.py --root DIR [FILE ...]   default: every file under DIR/domains, DIR/companies, DIR/cards, DIR/scans
  map_validate.py --root DIR --queue      also check DIR/work_queue.json
  map_validate.py --selftest              a good file passes and every mutant fails (proves the checker fires)
Exit: 0 every file passes · 1 any failure (each printed) · 2 usage error

DIR is the map's runtime root, `data/input.coverage-map/` in a fork (DESIGN.md §2.1, §8.2): it is an argument, never a
path written here. Everything under it stays in the fork; only a domain-level map leaves, through the export schema
(scripts/export_schema.py).

The checks: front matter and body sections by type; every figure sourced (`[E<n>]`, CALC, a typed N/A or a third-party
estimate label); every cited E-id in the evidence log, each row with an http(s) URL, a short verbatim quote and a date;
a figure cited to an evidence row must appear in that row's quote (the wrong-row check); themes keyed by input module
(`source_themes: {<input-module-id>: [...]}`); a per-set criteria reference only (`criteria: {<set-id>: <ref>}`); no
holding field anywhere (`held`, a quantity, a cost); no open-question marker; a card batch holds at most four instruments.
"""
import copy, glob, json, os, re, sys

TIERS = {'core', 'partial', 'peripheral'}
DOMAIN_FIELDS = {'type', 'slug', 'name', 'parent', 'source_themes', 'aliases', 'companies', 'related_domains', 'as_of', 'run',
               'verified'}
COMPANY_FIELDS = {'type', 'ticker', 'name', 'listing', 'country', 'aliases', 'domains', 'competitors', 'criteria', 'as_of',
                'run', 'verified'}
DOMAIN_SECTIONS = ['What it is', 'Value chain', 'Market', 'Players and position', 'Competitive dynamics',
                   'What news moves it', 'Criteria notes', 'Gaps', 'Evidence']
COMPANY_SECTIONS = ['Business mix', 'Position by domain', 'Competitors', 'Key numbers', 'What news moves it', 'Gaps',
                    'Evidence']
CARD_FIELDS = {'type', 'ticker', 'name', 'exchange', 'industry', 'what_it_does', 'segments', 'domains', 'competitors_named',
             'key_numbers', 'criteria', 'evidence', 'as_of', 'run', 'verified'}
HOLDING_FIELDS = {'held', 'holding', 'holdings', 'shares_held', 'quantity', 'cost', 'cost_basis', 'market_value', 'account',
                'weight_in_book', 'position_size'}
MODULE_ID = re.compile(r'^(input|reasoning)\.[a-z0-9][a-z0-9-]*$')
SET_REF = re.compile(r'^[a-z0-9][a-z0-9-]*@\d+\.\d+\.\d+$')
CARD_CAP = 4                                                     # instruments per agent task (invariant 2)
BANNED = re.compile(r'\bTBD\b|\bTODO\b|\bto check\b|open question|\?\?|to be confirmed|\bTBC\b', re.I)
FIGURE = re.compile(r'(\d[\d,.]*\s?%|[$€£¥]\s?\d|\d[\d,.]*\s?(?:bn|billion|million|mn|m\b|k\b|B\b|M\b)|\bUS\$\s?\d|'
                    r'\b[A-Z]{3}\s?\d)')
SOURCED = re.compile(r'\[E\d+\]|CALC|N/A·|THIRD-PARTY EST')
EVID = re.compile(r'^\|?\s*(E\d+)\s*\|\s*(\S+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*(?:loaded\s*)?(\d{4}-\d{2}-\d{2})\s*\|?\s*$')
GAP_CODES = {'NOTOOL', 'NOCOVER', 'NOTFOUND', 'CONFLICT', 'PAYWALL', 'NOFILING'}   # §2.4's registry, as a run meets it
GAP = re.compile(r'N/A·([A-Z]+)')
CITED_FIGURE = re.compile(r'(?P<fig>' + FIGURE.pattern + r')[^\[\n|]{0,40}?(?P<ids>(?:\[E\d+\]\s*)+)')


def parse(text):
    m = re.match(r'\s*```json\s*\n(.*?)\n```\s*\n', text, re.S)
    if not m:
        raise ValueError('no ```json front-matter block at the top')
    return json.loads(m.group(1)), text[m.end():]


def sections(body):
    out, cur = {}, None
    for line in body.splitlines():
        h = re.match(r'^##\s+(.+?)\s*$', line)
        if h:
            cur = h.group(1).strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return out


def digits(fig):
    m = re.search(r'\d[\d,]*(?:\.\d+)?', fig)
    return m.group(0).replace(',', '').rstrip('.') if m else ''


def holding_fields(x, path='$'):
    """Every key in a holding's vocabulary, at any depth: a map file never carries one."""
    out = []
    if isinstance(x, dict):
        for k, v in x.items():
            if str(k).lower() in HOLDING_FIELDS:
                out.append(f'{path}.{k}')
            out += holding_fields(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            out += holding_fields(v, f'{path}[{i}]')
    return out


def gap_codes(text, name):
    return [f'{name}: N/A·{c} is not a registry gap code ({", ".join(sorted(GAP_CODES))}): write the registry\'s code '
            'with what was searched' for c in sorted(set(GAP.findall(text)) - GAP_CODES)]


def check_common(fm, name):
    errs = [f'{name}: a holding field ({p}) is refused: the map never says what anyone holds' for p in holding_fields(fm)]
    if 'source_themes' in fm:
        st = fm['source_themes']
        if not isinstance(st, dict) or not all(MODULE_ID.match(str(k)) and isinstance(v, list) for k, v in st.items()):
            errs.append(f'{name}: source_themes must be {{<input-module-id>: [themes]}}, keyed by the input module')
    if 'criteria' in fm:
        cr = fm['criteria']
        if not isinstance(cr, dict) or not all(SET_REF.match(str(k)) and isinstance(v, str) for k, v in cr.items()):
            errs.append(f'{name}: criteria must be {{<set-id>@<version>: <status ref>}}, a per-set reference only')
    return errs


def traced(text, ev_quotes, name):
    """The wrong-row check: a figure cited to E<n> must appear in E<n>'s quote."""
    errs = []
    for line in text.splitlines():
        if EVID.match(line.strip()):
            continue
        for m in CITED_FIGURE.finditer(line):
            d = digits(line[m.start('fig'):m.end('fig') + 12].split('[')[0])
            ids = re.findall(r'E\d+', m.group('ids'))
            qs = [ev_quotes[i].replace(',', '') for i in ids if i in ev_quotes]
            if d and qs and not any(re.search(r'(?<![\d.])' + re.escape(d) + r'(?![\d])', q) for q in qs):
                errs.append(f'{name}: {m.group("fig").strip()!r} is cited to {" ".join(ids)}, whose quote does not hold it')
    return errs


def check_text(text, name='<text>'):
    errs = []
    try:
        fm, body = parse(text)
    except Exception as e:
        return [f'{name}: front matter: {e}']
    typ = fm.get('type')
    if typ not in ('domain', 'company'):
        return [f'{name}: type must be domain or company']
    keys, secs = (DOMAIN_FIELDS, DOMAIN_SECTIONS) if typ == 'domain' else (COMPANY_FIELDS, COMPANY_SECTIONS)
    missing = keys - set(fm)
    if missing:
        errs.append(f'{name}: front matter missing {sorted(missing)}')
    errs += check_common(fm, name)
    if not isinstance(fm.get('verified'), bool):
        errs.append(f'{name}: verified must be true or false')
    if not isinstance(fm.get('aliases', None), list) or not fm.get('aliases'):
        errs.append(f'{name}: aliases must be a non-empty list (they drive news linking)')
    links = fm.get('companies' if typ == 'domain' else 'domains') or []
    if not links:
        errs.append(f'{name}: {"companies" if typ == "domain" else "domains"} is empty')
    for i, c in enumerate(links):
        if c.get('tier') not in TIERS:
            errs.append(f'{name}: link {i} tier {c.get("tier")!r} not in {sorted(TIERS)}')
        for k in ('position', 'exposure'):
            v = str(c.get(k, ''))
            if FIGURE.search(v) and not SOURCED.search(v):
                errs.append(f'{name}: link {i} {k} has a figure with no [E#]/CALC/N/A: {v[:80]!r}')
    sec = sections(body)
    for s in secs:
        if s not in sec:
            errs.append(f'{name}: missing section "## {s}"')
    ev, quotes = {}, {}
    for line in sec.get('Evidence', []):
        if not line.strip() or set(line.strip()) <= set('|-: ') or line.lower().startswith('| e-id') \
                or line.lower().startswith('| id'):
            continue
        m = EVID.match(line.strip())
        if m:
            eid, url, quote, doc, date = m.groups()
            if not url.startswith('http'):
                errs.append(f'{name}: {eid} url is not http(s)')
            if len(quote.strip('"“” ')) < 8:
                errs.append(f'{name}: {eid} quote is empty or too short')
            if len(quote.split()) > 60:
                errs.append(f'{name}: {eid} quote longer than 60 words')
            ev[eid], quotes[eid] = url, quote
        elif re.match(r'^\|?\s*E\d+', line.strip()):
            errs.append(f'{name}: evidence row does not parse (E | url | "quote" | doc, page | YYYY-MM-DD): {line[:90]!r}')
    if not ev:
        errs.append(f'{name}: Evidence log is empty')
    cited = set(re.findall(r'\[(E\d+)\]', text))
    for e in sorted(cited - set(ev), key=lambda x: int(x[1:])):
        errs.append(f'{name}: {e} is cited but not in the Evidence log')
    for s, lines in sec.items():
        if s in ('Evidence', 'Gaps'):
            continue
        for line in lines:
            if FIGURE.search(line) and not SOURCED.search(line):
                errs.append(f'{name}: [{s}] figure with no [E#]/CALC/N/A/THIRD-PARTY EST: {line.strip()[:100]!r}')
    errs += traced(json.dumps(fm, ensure_ascii=False) + '\n' + body, quotes, name)
    errs += gap_codes(text, name)
    if BANNED.search(text):
        errs.append(f'{name}: contains an open-question marker ({BANNED.search(text).group(0)!r}); type the gap instead')
    if typ == 'domain':
        stem = os.path.splitext(os.path.basename(name))[0]
        if name != '<text>' and fm.get('slug') != stem:
            errs.append(f'{name}: slug {fm.get("slug")!r} does not match file name {stem!r}')
    return errs


def check_card(card, name='<card>'):
    errs = []
    missing = CARD_FIELDS - set(card)
    if missing:
        errs.append(f'{name}: card missing {sorted(missing)}')
    errs += check_common(card, name)
    ev = {}
    for e in card.get('evidence', []):
        eid = e.get('e')
        if not eid or not re.fullmatch(r'E\d+', str(eid)):
            errs.append(f'{name}: evidence entry without an E-id: {str(e)[:60]}')
            continue
        if not str(e.get('url', '')).startswith('http'):
            errs.append(f'{name}: {eid} url is not http(s)')
        q = str(e.get('quote', '')).strip('"“” ')
        if len(q) < 8:
            errs.append(f'{name}: {eid} quote is empty or too short')
        if len(q.split()) > 60:
            errs.append(f'{name}: {eid} quote longer than 60 words')
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(e.get('loaded', ''))):
            errs.append(f'{name}: {eid} loaded date missing')
        ev[eid] = e
    if not ev:
        errs.append(f'{name}: no evidence')
    txt = json.dumps({k: v for k, v in card.items() if k != 'evidence'}, ensure_ascii=False)
    for eid in set(re.findall(r'\b(E\d+)\b', txt)) - set(ev):
        errs.append(f'{name}: {eid} referenced but not in evidence')
    wid = str(card.get('what_it_does', ''))
    if not SOURCED.search(wid) and not re.search(r'\bE\d+\b', wid):
        errs.append(f'{name}: what_it_does has no [E#]')
    quotes = {k: str(v.get('quote', '')).replace(',', '') for k, v in ev.items()}

    def in_quote(v, e):
        d = digits(str(v))
        return not d or not e or e not in quotes or re.search(r'(?<![\d.])' + re.escape(d) + r'(?![\d])', quotes[e])
    for i, sg in enumerate(card.get('segments', [])):
        for k in ('revenue', 'pct'):
            v = sg.get(k)
            if v not in (None, '') and not str(v).startswith('N/A') and not sg.get('e') and not SOURCED.search(str(v)):
                errs.append(f'{name}: segment {i} {k} has no evidence id')
            elif v not in (None, '') and not in_quote(v, sg.get('e')):
                errs.append(f'{name}: segment {i} {k} {v!r} is cited to {sg.get("e")}, whose quote does not hold it')
    if not card.get('domains'):
        errs.append(f'{name}: domains is empty (place it in at least one domain, tier peripheral if indirect)')
    for i, d in enumerate(card.get('domains', [])):
        if d.get('tier') not in TIERS:
            errs.append(f'{name}: domain {i} tier {d.get("tier")!r} not in {sorted(TIERS)}')
        if not d.get('slug'):
            errs.append(f'{name}: domain {i} has no slug')
        if not (d.get('e') or SOURCED.search(str(d.get('why', '')))):
            errs.append(f'{name}: domain {i} tier has no evidence (why needs [E#] or e)')
    for k, v in (card.get('key_numbers') or {}).items():
        if isinstance(v, dict):
            val = v.get('value')
            if val not in (None, '') and not str(val).startswith('N/A') and not (v.get('e') or SOURCED.search(str(val))):
                errs.append(f'{name}: key_numbers.{k} has no evidence id')
            elif val not in (None, '') and not str(val).startswith('N/A') and not in_quote(val, v.get('e')):
                errs.append(f'{name}: key_numbers.{k} {val!r} is cited to {v.get("e")}, whose quote does not hold it')
        elif v not in (None, '') and not str(v).startswith('N/A') and not SOURCED.search(str(v)):
            errs.append(f'{name}: key_numbers.{k} has no evidence id')
    if not isinstance(card.get('verified'), bool):
        errs.append(f'{name}: verified must be true or false')
    errs += gap_codes(txt, name)
    if BANNED.search(txt):
        errs.append(f'{name}: contains an open-question marker; type the gap instead')
    return errs


def check_scan(text, name='<scan>', id_pattern=None):
    """A theme scan of one input module for one period. The source's identifier rule (id_pattern) is that module's."""
    errs = []
    try:
        fm, body = parse(text)
    except Exception as e:
        return [f'{name}: front matter: {e}']
    for k in ('type', 'module', 'period', 'items_total', 'clusters', 'as_of', 'run'):
        if k not in fm:
            errs.append(f'{name}: scan front matter missing {k}')
    if 'module' in fm and not MODULE_ID.match(str(fm['module'])):
        errs.append(f'{name}: module {fm.get("module")!r} is not an input module id')
    errs += check_common(fm, name)
    for i, c in enumerate(fm.get('clusters', [])):
        if not c.get('ids'):
            errs.append(f'{name}: cluster {i} has no item ids (the evidence for a cluster is its items)')
        elif id_pattern and not all(re.fullmatch(id_pattern, str(x)) for x in c['ids']):
            errs.append(f'{name}: cluster {i} holds an id that fails its source module\'s identifier rule')
        if not (c.get('domain') or c.get('new_domain')):
            errs.append(f'{name}: cluster {i} maps to no domain')
    if BANNED.search(text):
        errs.append(f'{name}: contains an open-question marker')
    return errs


def check_queue(root):
    errs = []
    q = json.load(open(os.path.join(root, 'work_queue.json'), encoding='utf-8'))
    ids = set()
    for t in q['tasks']:
        if t['id'] in ids:
            errs.append(f'queue: duplicate id {t["id"]}')
        ids.add(t['id'])
        if t['status'] not in ('todo', 'claimed', 'done', 'verified', 'failed'):
            errs.append(f'queue: {t["id"]} bad status {t["status"]}')
        if t['type'] == 'cards' and len((t.get('seed') or {}).get('tickers', [])) > CARD_CAP:
            errs.append(f'queue: {t["id"]} holds more than {CARD_CAP} instruments for one agent task')
        if t['status'] in ('done', 'verified') and t['type'] in ('domain', 'company', 'scan'):
            if not os.path.exists(os.path.join(root, t['output'])):
                errs.append(f'queue: {t["id"]} is {t["status"]} but {t["output"]} does not exist')
        errs += [f'queue: {t["id"]}: a holding field ({p}) is refused' for p in holding_fields(t)]
    return errs


GOOD_DOMAIN = '''```json
{"type": "domain", "slug": "x", "name": "X", "parent": "p", "source_themes": {}, "aliases": ["x"],
 "companies": [{"ticker": "EX-AAA", "name": "A", "tier": "core", "role": "maker", "position": "#1 by share [E1]", "listed": "EX-XCH"}],
 "related_domains": [], "as_of": "2026-01-16", "run": "T", "verified": false}
```
## What it is
A thing.
## Value chain
Stage one.
## Market
Size 4.2bn in FY25 [E1].
## Players and position
| company | ticker | role | share | exposure | edge | move | E |
|---|---|---|---|---|---|---|---|
| A | EX-AAA | maker | 41% [E1] | 80% of revenue [E2] | patents | new fab | E1 E2 |
## Competitive dynamics
A gains.
## What news moves it
Standards.
## Criteria notes
none computed
## Gaps
Share of B: N/A·NOTFOUND (not disclosed; searched 10-K).
## Evidence
| E1 | https://filings.example.org/a | "A had a 41% share and revenue of 4.2bn" | 10-K p.3 | 2026-01-16 |
| E2 | https://filings.example.org/b | "segment was 80% of revenue in FY25" | 10-K p.40 | 2026-01-16 |
'''

GOOD_CARD = {'type': 'card', 'ticker': 'EX-AAA', 'name': 'A', 'exchange': 'EX-XCH', 'industry': 'x',
             'what_it_does': 'Makes x [E1]',
             'segments': [{'name': 's', 'revenue': '$4.2bn', 'pct': '80%', 'period': 'FY25', 'e': 'E1'}],
             'domains': [{'slug': 'x', 'tier': 'core', 'why': 'segment s is 80% of revenue [E1]'}],
             'competitors_named': [{'name': 'B', 'ticker': 'EX-BBB', 'e': 'E1'}],
             'key_numbers': {'revenue': {'value': '$5.2bn', 'period': 'FY25', 'e': 'E1'}}, 'criteria': {},
             'evidence': [{'e': 'E1', 'url': 'https://filings.example.org/10k',
                           'quote': 'segment s was 80% of revenue of $5.2bn, $4.2bn of it from x', 'doc': '10-K',
                           'loaded': '2026-01-16'}],
             'as_of': '2026-01-16', 'run': 'T', 'verified': False}

# Each mutant names the check it breaks; the kind's script mutants (schemas/kinds.json, knowledge-map) are marked.
DOMAIN_MUTANTS = {
    'evidence row removed': lambda t: t.replace('| E2 | https://filings.example.org/b | "segment was 80% of revenue in FY25" | 10-K p.40 | 2026-01-16 |\n', ''),
    'invented-number (a figure without an E-id)': lambda t: t.replace('Size 4.2bn in FY25 [E1].', 'Size 4.2bn in FY25.'),
    'wrong-row (a figure cited to a row that does not hold it)': lambda t: t.replace('Size 4.2bn in FY25 [E1].', 'Size 4.2bn in FY25 [E2].'),
    'bad tier': lambda t: t.replace('"tier": "core"', '"tier": "major"'),
    'open question': lambda t: t.replace('A gains.', 'A gains (TBD).'),
    'missing section': lambda t: t.replace('## Criteria notes\nnone computed\n', ''),
    'front-matter figure unsourced': lambda t: t.replace('#1 by share [E1]', '41% share'),
    'non-http url': lambda t: t.replace('https://filings.example.org/a', 'filings.example.org/a'),
    'no aliases': lambda t: t.replace('"aliases": ["x"]', '"aliases": []'),
    'a gap code outside the registry': lambda t: t.replace('N/A·NOTFOUND (not disclosed; searched 10-K)', 'N/A·NOTDISCLOSED (searched 10-K)'),
    'a holding field': lambda t: t.replace('"listed": "EX-XCH"}', '"listed": "EX-XCH", "held": true}'),
    'themes not keyed by input module': lambda t: t.replace('"source_themes": {}', '"source_themes": ["T7"]'),
}


def _card(fn):
    m = copy.deepcopy(GOOD_CARD)
    fn(m)
    return m


CARD_MUTANTS = {
    'segment number unsourced': lambda: _card(lambda m: m['segments'][0].pop('e')),
    'card bad tier': lambda: _card(lambda m: m['domains'][0].update(tier='major')),
    'card tier unsourced': lambda: _card(lambda m: m['domains'][0].update(why='big')),
    'card bad url': lambda: _card(lambda m: m['evidence'][0].update(url='x')),
    'card what_it_does unsourced': lambda: _card(lambda m: m.update(what_it_does='Makes x')),
    'card key number unsourced': lambda: _card(lambda m: m['key_numbers']['revenue'].pop('e')),
    'card wrong-row (a key number its row does not hold)': lambda: _card(lambda m: m['key_numbers']['revenue'].update(value='$6.1bn')),
    'card holding field': lambda: _card(lambda m: m.update(held=True)),
    'card criteria not a per-set reference': lambda: _card(lambda m: m.update(criteria='PASS')),
}


def selftest():
    fails = 0
    good = check_text(GOOD_DOMAIN)
    print(f'  {"ok    " if not good else "FAILED"} the good domain passes' + (f': {good[0]}' if good else ''))
    fails += bool(good)
    for k, fn in DOMAIN_MUTANTS.items():
        e = check_text(fn(GOOD_DOMAIN))
        print(f'  {"caught" if e else "PASSED"} {k}' + (f': {e[0][:90]}' if e else ''))
        fails += not e
    gc = check_card(GOOD_CARD)
    print(f'  {"ok    " if not gc else "FAILED"} the good card passes' + (f': {gc[0]}' if gc else ''))
    fails += bool(gc)
    for k, fn in CARD_MUTANTS.items():
        e = check_card(fn())
        print(f'  {"caught" if e else "PASSED"} {k}' + (f': {e[0][:90]}' if e else ''))
        fails += not e
    n = 2 + len(DOMAIN_MUTANTS) + len(CARD_MUTANTS)
    print(f'map_validate selftest: {n - fails}/{n} as expected')
    return 1 if fails else 0


def files_under(root):
    return sorted(glob.glob(os.path.join(root, 'domains', '*.md')) + glob.glob(os.path.join(root, 'companies', '*.md'))
                  + glob.glob(os.path.join(root, 'cards', '*.json')) + glob.glob(os.path.join(root, 'scans', '*.md')))


def check_file(f, scan_rules=None):
    if f.endswith('.json'):
        try:
            return check_card(json.load(open(f, encoding='utf-8')), f)
        except ValueError as e:
            return [f'{f}: not valid JSON: {e}']
    text = open(f, encoding='utf-8').read()
    if os.sep + 'scans' + os.sep in f:
        try:
            mod = parse(text)[0].get('module')
        except Exception:
            mod = None
        return check_scan(text, f, ((scan_rules or {}).get(mod) or {}).get('id_pattern'))
    return check_text(text, f)


def main(argv):
    if '--selftest' in argv:
        return selftest()
    root, rules, files, it = None, None, [], iter(argv)
    for a in it:
        if a == '--root':
            root = next(it, None)
        elif a == '--scan-rules':
            rules = json.load(open(next(it, ''), encoding='utf-8'))
        elif not a.startswith('--'):
            files.append(a)
    if not root:
        print(__doc__.split('\n\n')[0])
        return 2
    files = files or files_under(root)
    errs = []
    for f in files:
        errs += check_file(f, rules)
    if '--queue' in argv:
        errs += check_queue(root)
    for e in errs:
        print('FAIL', e)
    print(f'{len(files)} files, {len(errs)} failures')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
