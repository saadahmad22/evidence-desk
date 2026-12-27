#!/usr/bin/env python3
"""The set-scoped finding check (DESIGN.md §4.1, §4.2 step 4, §4.3 gates 1 and 7, §5; row 8c, chosen (i)(a), (ii)(a), (iii)(b)).
Standard library only; zero model tokens.

A finding is one company's reading under one named set, one file:
    findings/<set-id>@<version>/<company-key>/<as_of>.json
with exactly these fields (8c (i)(a)):
    company       the company's key in one of central's domain-level maps (it must already be there)
    set           "<set-id>@<version>", one only, a version central's catalogue holds
    tests         one entry per test the set runs: {block, test, status, value, comparator, threshold, inputs, term};
                  `inputs` are the sourced values the test reads, each {e_id, field, value, url, quote, as_of}, where
                  `field` is the dotted path criteria/evaluate.py reads (`mcap.spot`, `lines.rev_interest`, ...);
                  a test the set cannot decide carries the set's own status (`N/A·NOT SOURCED`, an open term) instead
                  A set that tests the business (B7) has one row for it, {block: B7, test: main_business}, without comparator or
                  threshold; its inputs are `main_activity` and `described_lines`. With none, nobody read it and the row holds
    verdict       that set's status for the company, which this script recomputes with criteria/evaluate.py at the pinned
                  version from the inputs alone, and refuses on a mismatch (a schema check, not 11a (ii)'s re-derivation)
    reasoning     at most 150 words; every sentence cites a test (B<n>) or a sourced fact (E<n>)
    case_for, case_against   at most three lines each, every line citing a sourced fact (E<n>)
    as_of         the latest filing it rests on: the latest input's as_of, and the file's own name
Refused: any other field at any depth, a second set, a holding, position, size or weight, the contributor's other criteria,
book-relative words, a run id or run date (any date that is not an input's as_of or the set edition's), anything naming
the fork, a company central's maps do not hold, a verdict or a test status code does not reproduce.

Usage:  python3 scripts/finding_check.py [--maps DIR] [--root criteria/sets] [--verify] [--pages INDEX.json] FINDING.json ...
          --maps DIR       central's domain-level maps (*.json, each with `companies`: [{key}], [{ticker}] (DomainMap/1,
                           scripts/export_schema.py) or [key]); default maps/. A Universe/1 file there is not a map.
                           No map read is a refusal: unknown is not clean.
          --verify         gate 7: also re-fetch every input's (url, quote) with verify_citations.py, exit 0 required;
          --pages INDEX    the same, offline, against saved page bodies ({url: file})
          --citations-out F   write the finding's citations in verify_citations.py's flat format
        python3 scripts/finding_check.py --selftest     the fixture findings and the three named mutants of §8.3 step 6
Exit:   0 every finding passes · 1 any refused (each refusal printed) · 3 a citation UNREACHABLE (for a human; not passed)
"""
import json, re, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'criteria'))
sys.path.insert(0, str(ROOT / 'scripts'))

TOP = ('company', 'set', 'tests', 'verdict', 'reasoning', 'case_for', 'case_against', 'as_of')
TEST_FIELDS = {'block', 'test', 'status', 'value', 'comparator', 'threshold', 'inputs', 'term'}
INPUT_FIELDS = {'e_id', 'field', 'value', 'url', 'quote', 'as_of'}
# words a finding never carries: they place the reading inside someone's book (8c (i)(a) "book-relative words")
BOOK_RE = re.compile(r"\b(my|our|we|i)\s+(hold|held|own|owned|bought|sold|book|portfolio|position|account|watchlist)\b|"
                     r"\b(portfolio|position size|overweight|underweight|rebalanc\w*|allocation|cost basis|"
                     r"core holding|watchlist|tax lot|trim(med)?|top[- ]up|add(ed)? to (the|my|our) )\b", re.I)
RUN_RE = re.compile(r'\bRUN_[A-Z]+-\d{4}|\b[A-Z]-\d{4}-\d{2}-\d{2}-[a-z]', re.I)
DATE_RE = re.compile(r'\b(19|20)\d{2}-\d{2}-\d{2}\b')
SET_RE = re.compile(r'^([a-z0-9][a-z0-9+-]*)@(\d+\.\d+\.\d+)$')
CITE_RE = re.compile(r'\bE\d+\b')
TEST_CITE_RE = re.compile(r'\b(B\d+[a-z]?|E\d+)\b')


def walk(x, path='$'):
    """every (path, key, value) in a JSON value"""
    if isinstance(x, dict):
        for k, v in x.items():
            yield path, k, v
            yield from walk(v, f'{path}.{k}')
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from walk(v, f'{path}[{i}]')


def strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values(): yield from strings(v)
    elif isinstance(x, list):
        for v in x: yield from strings(v)


def map_companies(maps_dir):
    found, read = set(), 0
    d = Path(maps_dir)
    for f in sorted(d.glob('**/*.json')) if d.is_dir() else []:
        try:
            j = json.loads(f.read_text())
        except ValueError:
            continue
        cs = j.get('companies') if isinstance(j, dict) else None
        if isinstance(j, dict) and j.get('schema') == 'Universe/1':
            continue                                   # the registrant universe beside a map is not a map
        if isinstance(cs, list):
            read += 1
            found |= {(c.get('key') or c.get('ticker')) if isinstance(c, dict) else c for c in cs} - {None}
    return found, read


def catalogue(root):
    """{set_id: {version: path}} for every package central holds"""
    out = {}
    r = Path(root)
    for b in sorted(r.glob('*/*/blocks.json')):
        out.setdefault(b.parent.parent.name, {})[b.parent.name] = b.parent
    return out


def put(co, dotted, v):
    parts = dotted.split('.')
    cur = co
    for p in parts[:-1]:
        cur = cur.setdefault(p, {})
        if not isinstance(cur, dict):
            raise ValueError(dotted)
    cur[parts[-1]] = v


def recompute(f, pkg):
    """the set's own result for the company built from the finding's inputs alone"""
    import evaluate
    cs = evaluate.load_set(pkg)
    ev = evaluate.Ev({cs.id if hasattr(cs, 'id') else f['set'].split('@')[0]: cs},
                     ('all', [('leaf', f['set'].split('@')[0])], False), None)
    co = {}
    for t in f['tests']:
        for i in t.get('inputs') or []:
            put(co, i['field'], i['value'])
    return ev.run(co)


BUSINESS = ('B7', 'main_business')
CLEARED = 'no listed activity found (a term the set leaves open keeps this from PASS)'      # screen_to_evidence.py's words for the same result


def business(tests, pkg, read):
    """The set's rule on what the company does, as the one row a finding carries for it: the engine tests each activity apart, and one that
    fails or holds speaks for all. None: the set has no such test in code. `read`: the finding says what the main business is."""
    import evaluate
    got = [t['status'] for t in tests if t['block'] == 'B7']
    if got:
        return evaluate.first_label(got)
    values = json.loads((Path(pkg) / 'blocks.json').read_text(encoding='utf-8'))['values']
    if not any(v['block'] == 'B7' and v.get('entries') for v in values):
        return None
    return CLEARED if read else 'ACTIVITY-UNRESOLVED'


def check(f, path=None, maps=None, root=None):
    """refusals for one finding (a list of strings); [] passes"""
    root = Path(root or ROOT / 'criteria/sets')
    bad = []
    if not isinstance(f, dict):
        return ['not a JSON object']
    extra = [k for k in f if k not in TOP]
    if extra:
        bad.append(f'a field outside 8c\'s schema: {", ".join(extra)}')
    missing = [k for k in TOP if k not in f]
    if missing:
        bad.append(f'missing: {", ".join(missing)}')
        return bad
    # one set, held in central's catalogue
    if not isinstance(f['set'], str) or not SET_RE.match(f['set']):
        bad.append(f'set must be one "<set-id>@<version>": {f["set"]!r}')
        return bad
    sid, ver = SET_RE.match(f['set']).groups()
    cat = catalogue(root)
    if ver not in cat.get(sid, {}):
        bad.append(f'set {f["set"]} is not in central\'s catalogue')
        return bad
    others = [s for s in cat if s != sid]
    # no field at any depth outside the schema; nothing naming a holding, a run or the fork
    for p, k, v in walk(f['tests'], '$.tests'):
        allowed = TEST_FIELDS if re.fullmatch(r'\$\.tests\[\d+\]', p) else INPUT_FIELDS if re.fullmatch(
            r'\$\.tests\[\d+\]\.inputs\[\d+\]', p) else None
        if allowed is not None and k not in allowed:
            bad.append(f'{p}.{k}: a field outside 8c\'s schema')
    if not isinstance(f['tests'], list) or not f['tests']:
        bad.append('tests: one entry per test the set runs')
        return bad
    texts = [f['reasoning']] + list(f['case_for']) + list(f['case_against'])
    for s in strings(f):
        for o in others:
            if re.search(rf'(?<![\w-]){re.escape(o)}(?![\w-])', s):
                bad.append(f'names a second set ({o}): a finding is one set\'s reading')
                break
        if RUN_RE.search(s):
            bad.append(f'a run id: {RUN_RE.search(s).group(0)}')
    for t in texts:
        m = BOOK_RE.search(t)
        if m:
            bad.append(f'book-relative words: "{m.group(0)}"')
    # dates: the filings' and the set edition's only, never the run's
    in_dates = sorted({i.get('as_of') for t in f['tests'] for i in (t.get('inputs') or []) if i.get('as_of')})
    if not in_dates:
        bad.append('no input carries an as_of')
    elif f['as_of'] != in_dates[-1]:
        bad.append(f'as_of {f["as_of"]} is not the latest filing it rests on ({in_dates[-1]})')
    pkg_text = (cat[sid][ver] / 'blocks.json').read_text()
    for s in texts + [str(t.get('term', '')) for t in f['tests']]:
        for d in DATE_RE.finditer(s):
            if d.group(0) not in in_dates and d.group(0) not in pkg_text:
                bad.append(f'a date that is no filing\'s and not the set edition\'s (a run date?): {d.group(0)}')
    # every input sourced
    for t in f['tests']:
        for i in t.get('inputs') or []:
            gaps = [k for k in ('e_id', 'field', 'url', 'quote', 'as_of') if not i.get(k)]
            if gaps or 'value' not in i:
                bad.append(f'{t.get("block")} input {i.get("e_id") or i.get("field")}: unsourced (missing {", ".join(gaps) or "value"})')
    # reasoning and the case for and against, narrow and cited
    words = len(f['reasoning'].split())
    if words > 150:
        bad.append(f'reasoning is {words} words (at most 150)')
    for sent in [x for x in re.split(r'(?<=[.!?])\s+', f['reasoning'].strip()) if x]:
        if not TEST_CITE_RE.search(sent):
            bad.append(f'a reasoning sentence cites no test or sourced fact: "{sent[:60]}"')
    eids = {i.get('e_id') for t in f['tests'] for i in (t.get('inputs') or [])}
    for side in ('case_for', 'case_against'):
        lines = f[side]
        if not isinstance(lines, list) or len(lines) > 3:
            bad.append(f'{side}: at most three lines')
            continue
        for ln in lines:
            cited = set(CITE_RE.findall(ln))
            if not cited:
                bad.append(f'{side}: a line cites no sourced fact: "{ln[:60]}"')
            elif cited - eids:
                bad.append(f'{side}: cites {", ".join(sorted(cited - eids))}, which no input carries')
    for sent in re.findall(r'\bE\d+\b', f['reasoning']):
        if sent not in eids:
            bad.append(f'reasoning cites {sent}, which no input carries')
    # the company: one central's maps already hold
    known, nread = map_companies(maps if maps is not None else ROOT / 'maps')
    if not nread:
        bad.append('no domain-level map read: a company central\'s maps do not hold is refused, and unknown is not clean')
    elif f['company'] not in known:
        bad.append(f'company {f["company"]} is in none of central\'s domain-level maps')
    # the file's own place
    if path is not None:
        want = f'findings/{f["set"]}/{f["company"]}/{f["as_of"]}.json'
        if not str(Path(path).as_posix()).endswith(want):
            bad.append(f'path must end {want}')
    if bad:
        return bad
    # the verdict, recomputed by code from the finding's own inputs
    try:
        r = recompute(f, cat[sid][ver])
    except (ValueError, KeyError, TypeError) as e:
        return [f'evaluate.py could not read the inputs: {e!r}']
    got = {(t['block'], t['test']): t['status'] for t in r['leads'][sid]['tests'] if t['block'] != 'B7'}
    biz = business(r['leads'][sid]['tests'], cat[sid][ver], any(i.get('field') == 'main_activity' for t in f['tests'] for i in t.get('inputs') or []))
    if biz:
        got[BUSINESS] = biz
    mine = {(t.get('block'), t.get('test')): t.get('status') for t in f['tests']}
    for k, st in got.items():
        if k not in mine:
            bad.append(f'{k[0]} {k[1]}: the set runs this test and the finding leaves it out')
        elif mine[k] != st:
            bad.append(f'{k[0]} {k[1]}: the finding says {mine[k]}, evaluate.py gives {st}')
    for k in mine:
        if k not in got:
            bad.append(f'{k[0]} {k[1]}: not a test {f["set"]} runs')
    if f['verdict'] != r['combined']:
        bad.append(f'verdict {f["verdict"]} does not match its tests: evaluate.py gives {r["combined"]} under {f["set"]}')
    return bad


def citations(f):
    return {'citations': [{'id': i['e_id'], 'tier': 'filing', 'url': i['url'], 'quote': i['quote']}
                          for t in f['tests'] for i in (t.get('inputs') or [])]}


def verify(f, pages=None, out=print):
    argv, sys.argv = sys.argv, sys.argv[:1]        # verify_citations runs its own self-test on import when argv says so
    try:
        import verify_citations as vc
    finally:
        sys.argv = argv
    pairs = [(c['id'], c['tier'], c['url'], c['quote']) for c in citations(f)['citations']]
    return vc.run(pairs, vc.saved_pages(pages) if pages else vc.page_text, out)


# ------------------------------------------------------------------ the self-test
FIX = ROOT / 'scripts/fixtures/findings'


def selftest():
    import copy
    good_path = FIX / 'findings/dic-screen@0.1.0/EX-CO12/2099-03-31.json'
    good = json.loads(good_path.read_text())
    maps, pages = FIX / 'maps', FIX / 'pages/index.json'
    OTHER = next(s for s in sorted(catalogue(ROOT / 'criteria/sets')) if s != 'dic-screen')   # any second set
    cases = []
    def case(label, fn, want_ok, path=good_path, needle=None):
        cases.append((label, fn, want_ok, path, needle))
    case('the fixture finding passes', lambda f: None, True)
    # the three mutants §8.3 step 6 names
    case('mutant holding-field: a finding carrying a holding field', lambda f: f.update(position={'shares': 40}), False,
         needle='outside 8c')
    case('mutant holding-field (nested): a test input carrying the shares held',
         lambda f: f['tests'][0]['inputs'][0].update(shares_held=40), False, needle='outside 8c')
    case('mutant second-set: a finding naming a second set', lambda f: f.update(set=f'dic-screen@0.1.0,{OTHER}@0.1.0'), False)
    case('mutant second-set: the reasoning reads it under another set too',
         lambda f: f.update(reasoning=f['reasoning'] + f' Under {OTHER} it reads the same (B2).'), False, needle='second set')
    case('mutant verdict-mismatch: a verdict its tests do not give', lambda f: f.update(verdict='FAIL'), False,
         needle='does not match its tests')
    case('mutant verdict-mismatch: a test status the inputs do not give',
         lambda f: next(t for t in f['tests'] if t['block'] == 'B3').update(status='FAIL'), False, needle='evaluate.py gives')
    case('an input changed so the stated verdict no longer follows',
         lambda f: next(i for t in f['tests'] for i in t['inputs'] if i['field'] == 'lines.rev_interest').update(value=9),
         False, needle='does not match')
    # the rest of 8c's refusals
    case('a company central\'s maps do not hold', lambda f: f.update(company='EX-CO99'), False,
         path=FIX / 'findings/dic-screen@0.1.0/EX-CO99/2099-03-31.json', needle='none of central')
    case('a set version central does not hold', lambda f: f.update(set='dic-screen@0.9.0'), False, needle='catalogue')
    case('book-relative words in the case for', lambda f: f['case_for'].append('Fits my portfolio as a core holding (E1).'),
         False, needle='book-relative')
    case('a run id in the reasoning', lambda f: f.update(reasoning=f['reasoning'] + ' Read in RUN_W-2099-04-02 (B3).'),
         False, needle='run id')
    case('a run date in the reasoning', lambda f: f.update(reasoning=f['reasoning'] + ' Checked on 2099-04-02 (B3).'),
         False, needle='run date')
    case('as_of not the latest filing', lambda f: f.update(as_of='2099-01-31'), False, needle='latest filing')
    case('a fourth line for the case against', lambda f: f['case_against'].extend(['x (E1).'] * 2), False,
         needle='three lines')
    case('a reasoning sentence citing nothing', lambda f: f.update(reasoning=f['reasoning'] + ' It is a fine business.'),
         False, needle='cites no test')
    case('a case line citing an E-id no input carries', lambda f: f['case_for'].append('Margins rose (E99).'), False,
         needle='no input carries')
    case('an input with no quote', lambda f: f['tests'][0]['inputs'][0].pop('quote'), False, needle='unsourced')
    case('a file whose path is not its set, company and as_of', lambda f: None, False,
         path=FIX / 'findings/dic-screen@0.1.0/EX-CO12/2099-04-02.json', needle='path must end')
    case('a test the set runs, left out', lambda f: f.update(tests=[t for t in f['tests'] if t['test'] != 'b4b']), False,
         needle='leaves it out')
    biz = lambda f: next(t for t in f['tests'] if t['block'] == 'B7')
    case('the business row left out: the finding is held, and must say so', lambda f: f.update(tests=[t for t in f['tests'] if t['block'] != 'B7']), False,
         needle='B7 main_business: the set runs this test and the finding leaves it out')
    case('nobody read the business: the row holds, and a PASS does not match', lambda f: biz(f).update(inputs=[], status='ACTIVITY-UNRESOLVED'), False,
         needle='evaluate.py gives ACTIVITY-UNRESOLVED')
    case('...and held, it passes', lambda f: (biz(f).update(inputs=[], status='ACTIVITY-UNRESOLVED'), f.update(verdict='ACTIVITY-UNRESOLVED')), True)
    case('a casino fails on its business, whatever its ratios', lambda f: biz(f)['inputs'][0].update(value='act_gambling'), False,
         needle='evaluate.py gives FAIL')
    case('...and said so, it passes', lambda f: (biz(f)['inputs'][0].update(value='act_gambling'), biz(f).update(status='FAIL'), f.update(verdict='FAIL')), True)
    ok = 0
    for label, fn, want_ok, path, needle in cases:
        f = copy.deepcopy(good); fn(f)
        bad = check(f, path=path, maps=maps)
        passed = (not bad) if want_ok else (bool(bad) and (needle is None or any(needle in b for b in bad)))
        ok += passed
        print(f"  {'ok ' if passed else 'BAD'} {label}: {'passes' if not bad else bad[0][:100]}")
    n = len(cases)
    # no map read at all is a refusal (unknown is not clean)
    with tempfile.TemporaryDirectory() as td:
        bad = check(copy.deepcopy(good), path=good_path, maps=td)
        p = any('no domain-level map read' in b for b in bad); ok += p; n += 1
        print(f"  {'ok ' if p else 'BAD'} no map read → refused")
    # the shipped map form: a DomainMap/1 row is keyed by its ticker, and the universe beside it is never read as a map
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / 'd.json').write_text(json.dumps({'schema': 'DomainMap/1', 'companies': [{'ticker': 'EX-CO12', 'facts': []}]}))
        (Path(td) / 'd.universe.json').write_text(json.dumps({'schema': 'Universe/1', 'companies': [{'ticker': 'EX-CO99'}]}))
        p = check(copy.deepcopy(good), path=good_path, maps=td) == []; ok += p; n += 1
        print(f"  {'ok ' if p else 'BAD'} a DomainMap/1 map holds the company by its ticker")
        f = copy.deepcopy(good); f['company'] = 'EX-CO99'
        bad = check(f, path=FIX / 'findings/dic-screen@0.1.0/EX-CO99/2099-03-31.json', maps=td)
        p = any('none of central' in b for b in bad); ok += p; n += 1
        print(f"  {'ok ' if p else 'BAD'} a company only the universe lists is in no map → refused")
    # gate 7: a planted finding whose citation does not verify (offline, on saved bodies)
    quiet = lambda *_: None
    rc = verify(good, pages=str(pages), out=quiet); p = rc == 0; ok += p; n += 1
    print(f"  {'ok ' if p else 'BAD'} gate 7: the fixture's citations verify on the saved pages (exit {rc})")
    f = copy.deepcopy(good); f['tests'][0]['inputs'][0]['quote'] = 'Total revenue was 900'
    rc = verify(f, pages=str(pages), out=quiet); p = rc == 1; ok += p; n += 1
    print(f"  {'ok ' if p else 'BAD'} gate 7: a planted finding whose quote is not on its page fails (exit {rc})")
    import screen_to_evidence
    p = CLEARED == screen_to_evidence.CLEARED; ok += p; n += 1
    print(f"  {'ok ' if p else 'BAD'} the report and a finding use the same words for a business with no listed activity")
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    maps, root, do_verify, pages, cout, files = None, None, False, None, None, []
    it = iter(argv)
    for a in it:
        if a == '--maps': maps = next(it, None)
        elif a == '--root': root = next(it, None)
        elif a == '--verify': do_verify = True
        elif a == '--pages': pages, do_verify = next(it, None), True
        elif a == '--citations-out': cout = next(it, None)
        else: files.append(a)
    if not files:
        print(__doc__.split('\n\n')[0]); return 2
    worst = 0
    for p in files:
        try:
            f = json.loads(Path(p).read_text())
        except (OSError, ValueError) as e:
            print(f'REFUSED {p}: unreadable: {e}'); worst = 1; continue
        bad = check(f, path=p, maps=maps, root=root)
        if bad:
            print(f'REFUSED {p}'); [print(f'  {b}') for b in bad]; worst = 1; continue
        if cout:
            Path(cout).write_text(json.dumps(citations(f), indent=1, ensure_ascii=False) + '\n')
        if do_verify:
            rc = verify(f, pages=pages)
            if rc:
                print(f'REFUSED {p}: a citation did not verify (verify_citations.py exit {rc})'); worst = max(worst, rc); continue
        print(f'PASSES {p} ({f["company"]} under {f["set"]}: {f["verdict"]})')
    return worst


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
