#!/usr/bin/env python3
"""test_activity_lens.py: the activity lens against recorded offline caches, no network.

The caches are invented (fixtures/make_fixtures.py writes them, in the sites' own markup): ex-co1.json, EX-CO1, no listing
on either database and EDGAR hits for "military", "defense" and a phrase matched only across a comma; ex-co2.json, EX-CO2
(--name Zorvex), 44 Who Profits results over three pages, the AFSC divestment shortlist, and a 20-F filer with no 10-K to
search; ex-co3.json, EX-CO3 (--no-snippets), where Who Profits answers 0 for the SEC name less "Inc" and 25 for the brand.
On top of them, each failure the lens must not turn into "no hits" is played back: a 503, a bot wall served with a 200, a
network error, an EDGAR 500 or 403, a filing not yet in the index, a coverage probe that failed, an EDGAR total that is
only a floor ("gte"), a document that will not load, and results pages whose rows fall short of their own count. The
summary's `complete` and `failed` logic is tested on records built by hand; the network code (retries, a 403, gzip, SEC
pacing, which host gets which User-Agent) with a stand-in for urlopen; the terms file against the activity vocabulary;
the declared universe, the identity rule and the data/ path through main().

    python3 modules/criteria/activity-lens/src/test_activity_lens.py      exit 0 when every check passes
mutants.py runs it against broken copies of the module; each must fail.
"""
import copy, gzip, importlib.util, io, json, os, re, sys, tempfile, time, urllib.error
from contextlib import redirect_stderr

HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.normpath(os.path.join(HERE, '..', 'fixtures'))
SCRIPT = os.path.join(HERE, 'activity_lens.py')
UNIVERSE = os.path.join(FIX, 'universe.json')
TODAY = '2026-10-24'
AT = '2026-10-24T00:00:00Z'
Q2, Q1, K10 = '0009990001-26-000012', '0009990001-26-000008', '0009990001-26-000004'
WP_CO1 = 'https://www.whoprofits.org/companies/find?Text=Northern+Examplar'
WP_CO1_TITLE = 'https://www.whoprofits.org/companies/find?Text=NORTHERN+EXAMPLAR+CORP'
AFSC_CO1 = 'https://investigate.afsc.org/company-search?key=Northern+Examplar'
AFSC_ZV = 'https://investigate.afsc.org/company-search?key=Zorvex'
WP_ZV = 'https://www.whoprofits.org/companies/find?Text=Zorvex'
WP_CO3 = 'https://www.whoprofits.org/companies/find?Text='
ZV_LISTING = 'https://www.whoprofits.org/companies/company/9002?zorvex-systems'
EXL_LISTING = 'https://www.whoprofits.org/companies/company/9003?examplaria'
CONTACT = 'Example Test leak-probe@example.org'

fails, passes = [], 0


def check(cond, what):
    global passes
    if cond:
        passes += 1
    else:
        fails.append(what)


class section:
    """One group of checks: a crash in it is a FAIL of that group (the mutant harness wants a check, not a crash, to
    catch each mutant), and the groups after it still run."""

    def __init__(self, name):
        self.name = name

    def __enter__(self):
        return self

    def __exit__(self, t, e, tb):
        if t is not None:
            fails.append(f'{self.name}: crashed, {t.__name__}: {e}'[:300])
        return True


def load(path):
    spec = importlib.util.spec_from_file_location('activity_lens_under_test', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fixture(name):
    with open(os.path.join(FIX, f'{name}.json'), encoding='utf-8') as fh:
        return json.load(fh)


def gone(code, err):
    return {'fetched_at': AT, 'http_status': code, 'body': None, 'error': err}


def term(out, t):
    return next(x for x in out['edgar_fts']['terms'] if x['term'] == t)


def efts_key(rep, al, q):
    return next(u for u in rep if u.startswith(al.EFTS) and f'q={q}&' in u)


def edit_efts(rep, al, q, fn):
    k = efts_key(rep, al, q)
    d = json.loads(rep[k]['body'])
    fn(d)
    rep[k] = {**rep[k], 'body': json.dumps(d)}


class Resp:
    def __init__(self, status, body, headers=None):
        self.status, self.body, self.headers = status, body, headers or {}

    def read(self):
        return self.body

    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def opener(script):
    """A stand-in for urlopen: each call takes the next answer (a Resp, or an exception to raise) and logs its agent."""
    calls = []

    def op(req, timeout=None):
        calls.append((req.full_url, req.get_header('User-agent')))
        a = script.pop(0) if len(script) > 1 else script[0]       # the last answer repeats: a retry is counted, not a crash
        if isinstance(a, Exception):
            raise a
        return a
    return op, calls


def http_error(url, code, msg):
    return urllib.error.HTTPError(url, code, msg, {}, None)


def with_env(ua, fn):
    old = os.environ.get('SEC_USER_AGENT')
    if ua is None:
        os.environ.pop('SEC_USER_AGENT', None)
    else:
        os.environ['SEC_USER_AGENT'] = ua
    try:
        return fn()
    finally:
        if old is None:
            os.environ.pop('SEC_USER_AGENT', None)
        else:
            os.environ['SEC_USER_AGENT'] = old


def main_code(al, argv, rep=None):
    """main() under the test's agent: its exit code (argparse's 2 included)."""
    def go():
        try:
            with redirect_stderr(io.StringIO()):
                return al.main(argv, fetcher=al.Fetcher(CONTACT, replay=rep) if rep is not None else None, today=TODAY)
        except SystemExit as x:
            return x.code
        except Exception as e:                      # a crash is no exit code: the check then fails, it does not crash
            return f'crashed, {type(e).__name__}: {e}'
    return go


def main():
    al = load(SCRIPT)
    co1, co2, co3 = fixture('ex-co1'), fixture('ex-co2'), fixture('ex-co3')
    uni = {r['ticker']: r for r in json.load(open(UNIVERSE, encoding='utf-8'))['universe']}

    def run(rep, tk='EX-CO1', **kw):
        u = uni[tk]
        return al.run(al.Fetcher(CONTACT, replay=rep), tk, u['cik'], kw.pop('names', None), TODAY,
                      kw.pop('want_snippets', True), u['sec_title'], **kw)

    # -- the names searched: the SEC name less its suffixes, and the other forms a phrase search needs
    with section('the names searched'):
        for sec, want in (('NORTHERN EXAMPLAR CORP /DE/', 'Northern Examplar'), ('QUILLFEN CORP', 'Quillfen'),
                          ('Examplaria.com Holdings, Inc.', 'Examplaria.com'), ('ZORVEX INTERNATIONAL INC', 'Zorvex International'),
                          ('OneExam Inc.', 'OneExam'), ('Vexil Precision Group, Inc.', 'Vexil Precision Group'),
                          ('ZORVEX SYSTEMS LTD', 'Zorvex Systems'), ('EXAMTEK INC/', 'Examtek'), ('EXA INC.', 'EXA')):
            check(al.search_name(sec) == want, f'search_name({sec!r}) = {al.search_name(sec)!r}, want {want!r}')
        forms = lambda sec, extra=(): [x['name'] for x in al.name_forms(sec, extra)]
        for sec, want in (('EXAMPLARIA COM INC', ['Examplaria', 'Examplaria Com', 'Examplaria.com', 'EXAMPLARIA COM INC']),
                          ('Zorvex Technologies, Inc', ['Zorvex', 'Zorvex Technologies', 'Zorvex Technologies, Inc']),
                          ('Park Vexil Software Technologies Ltd.', ['Park Vexil', 'Park Vexil Software Technologies',
                                                                     'Park Vexil Software Technologies Ltd.']),
                          ('VEXILLO JOHN B & SON INC', ['Vexillo John B & Son', 'Vexillo', 'VEXILLO JOHN B & SON INC']),
                          ('EXAMTEK INC/', ['Examtek', 'EXAMTEK INC']),
                          ('NORTHERN EXAMPLAR CORP /DE/', ['Northern Examplar', 'NORTHERN EXAMPLAR CORP'])):
            check(forms(sec) == want, f'name_forms({sec!r}) = {forms(sec)}, want {want}')
        check(forms('Parentco Inc.', ['Childbrand']) == ['Childbrand', 'Parentco', 'Parentco Inc.'],
              f"--name adds to the SEC forms, not replaces them: {forms('Parentco Inc.', ['Childbrand'])}")
        check(forms(None, ['Zorvex']) == ['Zorvex'], f"no SEC name: the --name forms only: {forms(None, ['Zorvex'])}")
        fx = al.name_forms('EXAMPLARIA COM INC')
        check(fx[0]['from'] == ['brand', 'first word'] and fx[2]['from'] == ['.com put back'], f'each form says how it was made {fx}')

    with section('a name candidate shares whole words with a form; a substring is not one'):
        for hit, fm, want in (('Hexagram Air', ['Exa'], []), ('Ovi Cranes', ['Crane'], []), ('Dravometa AG', ['Meta'], []),
                              ('Parentco Inc', ['Childbrand', 'Parentco'], ['Parentco']),
                              ('Childbrand LLC (Parentco Inc.)', ['Childbrand'], ['Childbrand']),
                              ('Examplaria', ['Examplaria.com'], ['Examplaria.com']),
                              ('Examplaria.com Inc', ['Examplaria'], ['Examplaria']), ('Quillfen Motor Company', ['Zorvex'], []),
                              ("O'Vexil's Corp", ['Ovexils'], ['Ovexils']), ('Zorvex Systems', ['Zorvex'], ['Zorvex'])):
            got = al.name_contains(hit, fm)
            check(got == want, f'name_contains({hit!r}, {fm}) = {got}, want {want}')

    # -- the terms: the default file, read against the activity vocabulary; EDGAR does not stem, so plurals are terms
    with section('the terms file and the activity vocabulary'):
        terms = dict(al.TERMS)
        for t in ('military', 'defense', 'weapon', 'weapons', 'munition', 'munitions', 'missile', 'missiles', 'pork', 'swine',
                  'alcohol', 'alcoholic', 'gambling', 'casino', 'casinos', 'tobacco', 'cannabis', 'adult', 'interest income'):
            check(t in terms, f'term {t!r} missing from the default terms')
        vocab = set(json.load(open(al.BLOCKS, encoding='utf-8'))['activities'])
        check(all(f in vocab for f in terms.values()), f'a default family outside the vocabulary: {set(terms.values()) - vocab}')
        with tempfile.TemporaryDirectory() as d:
            def tf(doc):
                p = os.path.join(d, f'{len(os.listdir(d))}.json')
                json.dump(doc, open(p, 'w'))
                return p

            def refused(doc):
                try:
                    al.load_terms(tf(doc), al.BLOCKS)
                    return False
                except al.UsageError:
                    return True
            check(refused({'terms': [{'term': 'opium', 'activity': 'act_opium'}]}), 'a term naming no vocabulary id accepted')
            check(refused({'declared_families': {'fam_x': {'short': 'x'}}, 'terms': [{'term': 'x', 'activity': 'fam_x'}]}),
                  'a declared family with no why accepted')
            check(refused({'terms': []}), 'an empty terms file accepted')
            ok = al.load_terms(tf({'declared_families': {'fam_x': {'short': 'x', 'why': 'a list set the fork authors'}},
                                   'terms': [{'term': 'x', 'activity': 'fam_x'}, {'term': 'pork', 'activity': 'act_pork'}]}),
                               al.BLOCKS)
            check(ok == [('x', 'fam_x'), ('pork', 'act_pork')], f'a declared family refused: {ok}')
            out = run(copy.deepcopy(co1), terms=[('military', 'act_defence_non_weapon')])
            check([t['term'] for t in out['edgar_fts']['terms']] == ['military'] and '1 terms over' in out['summary']['edgar_fts'],
                  'run() does not search the terms it is given')

    with section('scope'):
        sub = lambda rows: {'filings': {'recent': {'form': [r[0] for r in rows], 'filingDate': [r[1] for r in rows],
                                                   'accessionNumber': [r[2] for r in rows], 'reportDate': ['' for _ in rows],
                                                   'primaryDocument': ['d.htm' for _ in rows]}}}
        sc = al.scope(sub([('10-Q', '2026-07-30', 'c'), ('10-K', '2026-02-25', 'b'), ('10-Q', '2025-10-30', 'a'),
                           ('8-K', '2026-08-01', 'd')]))
        check([x['accession'] for x in sc or []] == ['c', 'b'], f'scope from the latest 10-K: {sc}')
        check(al.scope(sub([('10-Q', '2026-07-30', 'c'), ('20-F', '2026-03-01', 'b')])) is None, 'a filer with no 10-K has a scope')

    # -- EX-CO1 as served: nothing on either database under either form; EDGAR hits with their snippets
    with section('EX-CO1 as served'):
        out = run(copy.deepcopy(co1))
        check(out['complete'] is True and out['failed'] == [], f"EX-CO1: complete {out['complete']}, failed {out['failed']}")
        check(out['company']['cik'] == 9990001 and out['company']['search_names'] == ['Northern Examplar', 'NORTHERN EXAMPLAR CORP'],
              f"EX-CO1 company {out['company']}")
        check(out['module'] == 'criteria.activity-lens' and 'tool' not in out, 'the record names its module')
        wp, af = out['whoprofits']['searches'][0], out['afsc']['searches'][0]
        check(wp['status'] == 'ok' and wp['result_count'] == 0 and wp['hits'] == [] and wp['gap'] is None,
              f'EX-CO1 Who Profits {wp["status"]} {wp["hits"]} {wp["gap"]}')
        check(wp['quote'] == '0 Search Results: Northern Examplar' and wp['name'] == 'Northern Examplar', f'Who Profits quote {wp["quote"]!r}')
        check(out['whoprofits']['searches'][1]['url'] == WP_CO1_TITLE and out['whoprofits']['searches'][1]['result_count'] == 0,
              'EX-CO1: the SEC title searched as well')
        check(af['status'] == 'ok' and af['result_count'] == 0 and af['hits'] == [], f'EX-CO1 AFSC {af["status"]} {af["hits"]}')
        check((af['quote'] or '').startswith('Sorry, we could not find any results matching "Northern Examplar"'), f'AFSC quote {af["quote"]!r}')
        check(wp['cite'].startswith('module=criteria.activity-lens ') and f'url={WP_CO1} http=200' in wp['cite'], f'cite {wp["cite"]!r}')
        for k in ('whoprofits', 'afsc'):
            check(out[k]['status'] == 'ok' and out[k]['outcome'] == 'no results on any form' and out[k]['candidates'] == []
                  and out[k]['gap'] is None, f"EX-CO1 {k}: {out[k]['status']} {out[k]['outcome']} {out[k]['gap']}")
            check('No results on any of the 2 form(s).' in out['summary'][k], f"EX-CO1 {k} summary {out['summary'][k]!r}")
        e = out['edgar_fts']
        check(e['status'] == 'ok' and e['gap'] is None, f"EX-CO1 EDGAR status {e['status']} {e['gap']}")
        check([x['accession'] for x in e['scope']['filings']] == [Q2, Q1, K10], f"EX-CO1 scope {e['scope']['filings']}")
        check(e['scope']['startdt'] == '2026-02-25' and e['scope']['enddt'] == TODAY, f"EX-CO1 range {e['scope']}")
        check(e['coverage']['not_indexed'] == [] and len(e['coverage']['indexed']) == 3, f"EX-CO1 coverage {e['coverage']}")
        pk = term(out, 'pork')
        check(pk['status'] == 'ok' and pk['hits'] == [] and pk['result_count'] == 0 and pk['family'] == 'act_pork',
              f'EX-CO1 pork {pk["status"]} {pk["hits"]} {pk.get("family")}')
        mil = term(out, 'military')
        check(len(mil['hits']) == 1 and mil['hits'][0]['form'] == '10-K' and mil['hits'][0]['in_scope'], f"military {mil['hits']}")
        check(mil['hits'][0]['occurrences'] and 'military facilities' in mil['hits'][0]['snippets'][0], 'military snippet')
        check(mil['hits'][0]['document_url'].endswith('/9990001/000999000126000004/exa-20251231.htm'), 'military document URL')
        dfn = term(out, 'defense')
        k10 = [h for h in dfn['hits'] if h['document'] == 'exa-20251231.htm']
        check(k10 and k10[0]['occurrences'] == 2 and len(set(k10[0]['snippets'])) == len(k10[0]['snippets']), f'a snippet shown twice: {k10}')
        q2 = [h for h in dfn['hits'] if h['accession'] == Q2]
        check(len(dfn['hits']) == 3 and q2 and 'aerospace and defense' in ' '.join(q2[0]['snippets']), f"defense {dfn['hits']}")
        ii = term(out, 'interest income')['hits'][0]
        check(ii['match'] == 'across punctuation' and 'interest, income taxes' in ii['snippets'][0],
              f"'interest income' should be reported as matched across a comma: {ii['match']} {ii['snippets'][:1]}")
        check('No hits: weapon, weapons, munition' in out['summary']['edgar_fts'], 'EX-CO1 summary no-hit list')
        check('user_agent' not in out and 'leak-probe' not in json.dumps(out), 'the output records the User-Agent')

    # -- EX-CO2: a listed name, three Who Profits pages, the AFSC shortlist, and a 20-F filer
    with section('EX-CO2'):
        out = run(copy.deepcopy(co2), 'EX-CO2', names=['Zorvex'])
        check(out['company']['search_names'] == ['Zorvex', 'Zorvex Systems', 'ZORVEX SYSTEMS LTD'], f"EX-CO2 forms {out['company']}")
        wp, af = out['whoprofits']['searches'][0], out['afsc']['searches'][0]
        check(wp['status'] == 'ok' and wp['result_count'] == 44 and len(wp['hits']) == 44 and wp['pages_read'] == 3,
              f"EX-CO2 Who Profits {wp['status']} {wp['result_count']} {len(wp['hits'] or [])} {wp.get('pages_read')}")
        es = [h for h in wp['hits'] or [] if h['name_match']]
        check([h['url'] for h in es] == [ZV_LISTING], f'EX-CO2 name matches {es}')
        check(es and es[0]['headquarters'] == ['Exampleland'] and es[0]['traded'] == ['EX-EXCH']
              and es[0]['categories'] == ['Example Category A'], f'the listing row read from the wrong cells: {es[:1]}')
        check(any(h['name'] == 'Quillfen Motor Company' and not h['name_match'] for h in wp['hits'] or []), 'a mention is not a listing')
        c = out['whoprofits']['candidates']
        check([h['url'] for h in c] == [ZV_LISTING] and len(c[0]['returned_by']) == 3,
              f'EX-CO2 candidates, one per page, with the searches that returned it: {c}')
        check(af['status'] == 'ok' and af['result_count'] == 1 and len(af['hits']) == 1, f"EX-CO2 AFSC {af['status']} {af['hits']}")
        h = (af['hits'] or [{}])[0]
        check(h.get('url') == 'https://investigate.afsc.org/company/zorvex-systems' and h.get('bds_divestment_shortlist') is True
              and h.get('headquarters') == 'Exampleland' and h.get('summary', '').startswith('Exampleland’s largest'),
              f'EX-CO2 AFSC hit {h}')
        check('on the BDS divestment shortlist' in out['summary']['afsc'], 'the shortlist missing from the AFSC summary')
        check('not a finding' in out['summary']['whoprofits'] and 'not a finding' in out['summary']['afsc'],
              'a name candidate not called a page to read')
        check(out['edgar_fts']['status'] == 'failed' and 'no 10-K' in out['edgar_fts']['error'] and not out['complete']
              and out['edgar_fts']['gap'] == 'N/A·NOFILING', f"a 20-F filer: EDGAR {out['edgar_fts']['status']} "
                                                             f"{out['edgar_fts'].get('gap')}, complete {out['complete']}")
        check("NOT 'no hits'" in out['summary']['edgar_fts'], 'a 20-F filer summarised as not searched')

    # -- EX-CO3: the SEC name less "Inc" is a false zero on Who Profits; the other forms find the listing
    with section('EX-CO3'):
        out = run(copy.deepcopy(co3), 'EX-CO3', want_snippets=False)
        wps = out['whoprofits']['searches']
        check([(x['name'], x['result_count']) for x in wps] == [('Examplaria', 25), ('Examplaria Com', 0), ('Examplaria.com', 1),
                                                                ('EXAMPLARIA COM INC', 0)], f'EX-CO3 forms and counts {[(x["name"], x["result_count"]) for x in wps]}')
        check(out['complete'] is True and out['whoprofits']['outcome'] == 'results',
              f"EX-CO3: complete {out['complete']}, outcome {out['whoprofits']['outcome']}, failed {out['failed']}")
        check([h['url'] for h in out['whoprofits']['candidates']] == [EXL_LISTING], f"EX-CO3 candidates {out['whoprofits']['candidates']}")
        z = {x['zero']: [(g['name'], g['result_count']) for g in x['shorter']] for x in out['whoprofits']['zero_while_a_shorter_name_hit']}
        check(z.get('Examplaria Com') == [('Examplaria', 25), ('Examplaria.com', 1)] and 'EXAMPLARIA COM INC' in z, f'EX-CO3 zeros {z}')
        s = out['summary']['whoprofits']
        check("'Examplaria Com' returned 0 while 'Examplaria' returned 25" in s and 'No results on any' not in s and EXL_LISTING in s,
              f'EX-CO3 Who Profits summary {s!r}')
        check(all(h['snippet_note'] == 'snippets not fetched (--no-snippets)' for t in out['edgar_fts']['terms'] for h in t['hits'] or []),
              'a --no-snippets hit without its note')

    with section('a source is "no hits" only when every form came back zero'):
        rep = copy.deepcopy(co3)
        for q in ('Examplaria', 'Examplaria.com'):
            rep[WP_CO3 + q] = gone(503, 'HTTP 503 Service Unavailable')
        out = run(rep, 'EX-CO3', want_snippets=False)
        check(out['whoprofits']['status'] == 'partial' and out['whoprofits']['outcome'] == 'not settled' and not out['complete'],
              f"zero on two forms, two failed: {out['whoprofits']['status']} {out['whoprofits']['outcome']}")
        check("NOT 'no hits'" in out['summary']['whoprofits'] and 'No results on any' not in out['summary']['whoprofits'],
              f"two zeros and two failures summarised as no hits: {out['summary']['whoprofits']!r}")

    # -- failures: each is failed, with its status and its typed gap, and never zero hits
    with section('failures'):
        rep = copy.deepcopy(co1)
        rep[WP_CO1] = gone(503, 'HTTP 503 Service Unavailable')
        rep[AFSC_CO1] = {'fetched_at': AT, 'http_status': 200, 'body': '<html><head><title>Just a moment...</title></head><body>'
                         'Checking your browser before accessing the site.</body></html>', 'error': None}
        rep[efts_key(rep, al, '%22pork%22')] = gone(500, 'HTTP 500 Internal Server Error')
        rep[efts_key(rep, al, '%22tobacco%22')] = gone(403, 'HTTP 403 Forbidden')
        rep[f'{al.ARCHIVES}/9990001/000999000126000012/exa-20260630.htm'] = gone(404, 'HTTP 404 Not Found')
        out = run(rep)
        wp, af, pk = out['whoprofits']['searches'][0], out['afsc']['searches'][0], term(out, 'pork')
        check(wp['status'] == 'failed' and wp['http_status'] == 503 and wp['hits'] is None and wp['result_count'] is None
              and wp['gap'] == 'N/A·NOTOOL', f"a 503 must be failed with its status, not zero: {wp['status']} {wp['hits']} {wp['gap']}")
        check(af['status'] == 'failed' and af['http_status'] == 200 and af['hits'] is None and af['gap'] == 'N/A·PAYWALL',
              f"a bot wall served with 200 must be failed, PAYWALL: {af['status']} {af['hits']} {af['gap']}")
        for k in ('whoprofits', 'afsc'):
            check(out[k]['status'] == 'partial' and out[k]['outcome'] == 'not settled' and out[k]['gap'],
                  f"one form failed, one zero: {k} {out[k]['status']} {out[k]['outcome']} {out[k].get('gap')}")
        check(pk['status'] == 'failed' and pk['http_status'] == 500 and pk['hits'] is None and pk['gap'] == 'N/A·NOTOOL',
              f"an EDGAR 500 must be failed: {pk['status']} {pk['hits']}")
        check(term(out, 'tobacco')['status'] == 'failed' and term(out, 'tobacco')['http_status'] == 403, 'an EDGAR 403 must be failed')
        check(out['edgar_fts']['status'] == 'partial' and out['edgar_fts']['gap'] == 'N/A·NOTOOL',
              f"EDGAR with a failed term: status {out['edgar_fts']['status']}")
        noh = [x.strip() for x in out['summary']['edgar_fts'].split('No hits:')[1].split('.')[0].split(',')]
        check('pork' not in noh and 'tobacco' not in noh and 'swine' in noh, f'a failed term listed under no hits: {noh}')
        check('pork:' in out['summary']['edgar_fts'].split('FAILED or PARTIAL')[-1], 'the failed pork query not named as failed')
        q2 = [h for h in term(out, 'defense')['hits'] if h['accession'] == Q2][0]
        check(q2['snippets'] is None and 'HTTP 404' in (q2['snippet_note'] or ''), f'a 404 document: {q2}')
        check(not out['complete'] and any('503' in x for x in out['failed']) and any("'pork'" in x for x in out['failed'])
              and any('404' in x for x in out['failed']) and any('afsc' in x for x in out['failed'])
              and any("'tobacco'" in x for x in out['failed']), f"failed list {out['failed']}")
        check("NOT 'no hits'" in out['summary']['whoprofits'] and "NOT 'no hits'" in out['summary']['afsc'], 'failed sources summarised')
        with tempfile.TemporaryDirectory() as d:
            dd = al.data_dir(d)
            code = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d, '--out', os.path.join(dd, 'o.json')], rep))
            written = json.load(open(os.path.join(dd, 'o.json'), encoding='utf-8'))
            ok_code = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d, '--out', os.path.join(dd, 'p.json')],
                                                  copy.deepcopy(co1)))
            raw = open(os.path.join(dd, 'p.json'), encoding='utf-8').read()
        check(code == 1 and written['complete'] is False and ok_code == 0, f'exit codes {code} / {ok_code}: 1 when incomplete')
        check('leak-probe' not in raw and 'user_agent' not in raw, 'the written record carries the User-Agent')

        rep = copy.deepcopy(co1)
        for u in (WP_CO1, WP_CO1_TITLE):
            rep[u] = gone(503, 'HTTP 503 Service Unavailable')
        out = run(rep)
        check(out['whoprofits']['status'] == 'failed' and out['whoprofits']['outcome'] == 'not settled',
              f"every form failed: {out['whoprofits']['status']} {out['whoprofits']['outcome']}")

        rep = copy.deepcopy(co1)
        rep[AFSC_CO1] = gone(None, 'URLError: <urlopen error timed out>')
        rep[WP_CO1] = {'fetched_at': AT, 'http_status': 200, 'body': '<html><title>Attention Required!</title><body>Sorry, '
                       'you have been blocked</body></html>', 'error': None}
        out = run(rep)
        af, wp = out['afsc']['searches'][0], out['whoprofits']['searches'][0]
        check(af['status'] == 'failed' and af['hits'] is None and 'timed out' in af['error'] and af['gap'] == 'N/A·NOTOOL',
              f'a network error: {af}')
        check(wp['status'] == 'failed' and wp['http_status'] == 200 and wp['hits'] is None and wp['gap'] == 'N/A·PAYWALL',
              f'a Who Profits block page: {wp}')

    with section('a later Who Profits page that fails'):
        rep = copy.deepcopy(co2)
        rep[WP_ZV + '&page=2'] = gone(429, 'HTTP 429 Too Many Requests')
        out = run(rep, 'EX-CO2', names=['Zorvex'])
        wp = out['whoprofits']['searches'][0]
        check(wp['status'] == 'partial' and len(wp['hits'] or []) == 20 and wp['result_count'] == 44 and '429' in (wp['error'] or '')
              and wp['gap'] == 'N/A·NOTOOL' and any('partial' in x for x in out['failed']),
              f"page 2 of Who Profits failing: {wp['status']} {wp['result_count']} {wp['error']}")
        check(out['whoprofits']['status'] == 'partial', f"a partial search, source status {out['whoprofits']['status']}")

    with section('a later Who Profits page served with 200 and no rows'):
        rep = copy.deepcopy(co2)
        b = rep[WP_ZV + '&page=2']['body']
        rep[WP_ZV + '&page=2'] = {**rep[WP_ZV + '&page=2'], 'body': b.split('<tr>')[0]}
        wp = run(rep, 'EX-CO2', names=['Zorvex'])['whoprofits']['searches'][0]
        check(wp['status'] == 'partial' and len(wp['hits'] or []) == 20 and 'header says 44' in (wp['error'] or ''),
              f"a page with no rows: {wp['status']} {wp['error']}")

    with section('a filing the index does not hold yet was not searched'):
        rep = copy.deepcopy(co1)

        def drop_q2(d):
            d['hits']['hits'] = [h for h in d['hits']['hits'] if h['_source']['adsh'] != Q2]
            d['hits']['total']['value'] = len(d['hits']['hits'])
        edit_efts(rep, al, '%22Securities%20and%20Exchange%20Commission%22', drop_q2)
        out = run(rep)
        check(out['edgar_fts']['coverage']['not_indexed'] == [Q2] and out['edgar_fts']['status'] == 'partial'
              and not out['complete'], f"an unindexed 10-Q: {out['edgar_fts']['coverage']} complete {out['complete']}")
        check('NOT SEARCHED' in out['summary']['edgar_fts'] and any(Q2 in x for x in out['failed']), 'unindexed 10-Q summarised')

    with section('the coverage probe failed'):
        rep = copy.deepcopy(co1)
        rep[efts_key(rep, al, '%22Securities%20and%20Exchange%20Commission%22')] = gone(500, 'HTTP 500 Internal Server Error')
        out = run(rep)
        check(out['edgar_fts']['status'] == 'partial' and not out['complete'] and any('coverage probe' in x for x in out['failed'])
              and 'UNKNOWN' in out['summary']['edgar_fts'], f"a failed probe: {out['edgar_fts']['status']} {out['failed']}")

    with section('an EDGAR total that is only a floor ("gte"), and a hit outside the filings in scope'):
        rep = copy.deepcopy(co1)

        def floor_and_stray(d):
            d['hits']['total']['relation'] = 'gte'
            d['hits']['hits'].append({'_id': '0009990001-25-000001:old.htm', '_source': {
                'adsh': '0009990001-25-000001', 'form': '10-Q', 'file_type': '10-Q', 'file_date': '2026-03-01'}})
            d['hits']['total']['value'] = len(d['hits']['hits'])
        edit_efts(rep, al, '%22military%22', floor_and_stray)
        out = run(rep, want_snippets=False)
        mil = term(out, 'military')
        check(mil['status'] == 'partial' and not out['complete'] and any("'military'" in x for x in out['failed'])
              and mil['gap'] == 'N/A·NOTOOL', f"a 'gte' total: {mil['status']} {out['failed']}")
        check(out['edgar_fts']['status'] == 'partial', f"EDGAR with a partial term: {out['edgar_fts']['status']}")
        check(sorted(h['in_scope'] for h in mil['hits']) == [False, True], f"in_scope {[(h['accession'], h['in_scope']) for h in mil['hits']]}")

    with section('an AFSC page whose rows fall short of its own count'):
        rep = copy.deepcopy(co2)
        b = rep[AFSC_ZV]['body']
        i = b.find('<div class="views-row">')
        j = b.find('</div></div>', b.find('views-field-field-company-summary', i)) + len('</div></div>')
        rep[AFSC_ZV] = {**rep[AFSC_ZV], 'body': b[:i] + b[j:]}
        af = run(rep, 'EX-CO2', names=['Zorvex'])['afsc']['searches'][0]
        check(af['status'] == 'partial' and af['result_count'] == 1 and af['hits'] == [], f'AFSC rows short of the count: {af}')

    with section('the summary complete/failed logic, on records built by hand'):
        def srch(name, status, n, hits=None):
            return {'name': name, 'url': f'u:{name}', 'status': status, 'result_count': None if status == 'failed' else n,
                    'hits': None if status == 'failed' else (hits or []), 'error': None if status == 'ok' else 'E',
                    'http_status': 500 if status == 'failed' else 200, 'quote': 'q'}

        def record(wp, af, terms, probe_ok=True, not_indexed=()):
            fl = [{'form': '10-K', 'filing_date': '2026-02-25', 'accession': 'A'}]
            return {'whoprofits': al.settle({'searches': wp}), 'afsc': al.settle({'searches': af}),
                    'edgar_fts': {'scope': {'filings': fl, 'startdt': '2026-02-25', 'enddt': TODAY},
                                  'coverage': ({'probe': {}, 'indexed': ['A'], 'not_indexed': list(not_indexed)} if probe_ok else
                                               {'probe': {'error': 'HTTP 500', 'http_status': 500}, 'indexed': None,
                                                'not_indexed': None}),
                                  'terms': [{'term': t, 'status': st, 'hits': [] if st != 'failed' else None, 'error': None
                                             if st == 'ok' else 'E', 'http_status': 200} for t, st in terms],
                                  'snippet_failures': []}}
        clean = lambda: ([srch('X', 'ok', 0)], [srch('X', 'ok', 0)], [('alcohol', 'ok'), ('pork', 'ok')])
        s, failed = al.summarise(record(*clean()))
        check(failed == [] and 'No results on any' in s['whoprofits'], f'a clean record: {failed}')
        wp_, af_, t_ = clean()
        s, failed = al.summarise(record(wp_, af_, t_, probe_ok=False))
        check(any('coverage probe' in x for x in failed), f'a failed probe not in failed: {failed}')
        s, failed = al.summarise(record(wp_, af_, [('alcohol', 'ok'), ('pork', 'partial')]))
        check(any("'pork'" in x for x in failed), f'a partial term not in failed: {failed}')
        s, failed = al.summarise(record(wp_, af_, t_, not_indexed=['A']))
        check(any('not in the full-text index' in x for x in failed), f'an unindexed filing not in failed: {failed}')
        s, failed = al.summarise(record([srch('X', 'partial', 3)], af_, t_))
        check(any('whoprofits' in x and 'partial' in x for x in failed), f'a partial search not in failed: {failed}')
        s, failed = al.summarise(record([srch('X', 'ok', 0), srch('Y', 'failed', None)], af_, t_))
        check(any("whoprofits 'u:Y'" in x for x in failed) and "NOT 'no hits'" in s['whoprofits'], f'one form failed: {failed}')
        db = al.settle({'searches': [srch('Exa Widgets', 'ok', 0), srch('Exa', 'ok', 2, [{'name': 'Exa', 'url': 'h',
                                                                                       'name_match': True, 'name_contains': ['Exa']}])]})
        check(db['status'] == 'ok' and db['outcome'] == 'results' and [c['url'] for c in db['candidates']] == ['h']
              and (db['zero_while_a_shorter_name_hit'] or [{}])[0].get('zero') == 'Exa Widgets', f'settle on a zero and a hit: {db}')

    # -- the network code: who gets which User-Agent, retries, a 403, gzip, and SEC's pace
    with section('the network code'):
        with tempfile.TemporaryDirectory() as d:
            al.PACE_FILE = os.path.join(d, 'pace')
            check(al.is_sec('www.sec.gov') and al.is_sec('efts.sec.gov') and al.is_sec('sec.gov') and not al.is_sec('notsec.gov')
                  and not al.is_sec('www.whoprofits.org'), 'is_sec')
            op, calls = opener([Resp(200, b'{}'), Resp(200, b'<html>'), Resp(200, b'<html>')])
            f = al.Fetcher(CONTACT, opener=op, sleep=lambda s: None)
            for u in ('https://efts.sec.gov/LATEST/search-index?q=x', 'https://www.whoprofits.org/companies/find?Text=x',
                      'https://investigate.afsc.org/company-search?key=x'):
                f.get(u)
            ua = {u.split('/')[2]: a for u, a in calls}
            check(ua.get('efts.sec.gov') == CONTACT, f'SEC must get the contact agent: {ua}')
            check(ua.get('www.whoprofits.org') == 'Example Test' and ua.get('investigate.afsc.org') == 'Example Test',
                  f'the contact address sent beyond SEC, or the operator\'s name not sent: {ua}')
            check(with_env(CONTACT, al.sec_agent) == CONTACT, 'SEC_USER_AGENT not read')
            for bad in (None, '', 'Example Test', 'admin@example.org'):
                try:
                    with_env(bad, al.sec_agent)
                    refused = False
                except al.UsageError:
                    refused = True
                check(refused, f'SEC_USER_AGENT={bad!r} accepted (no default, an address and a name required)')
            check(not hasattr(al, 'DEFAULT_UA') and not hasattr(al, 'GENERIC_UA'), 'a default User-Agent is defined')
            u = 'https://www.whoprofits.org/companies/find?Text=y'
            op, calls = opener([http_error(u, 403, 'Forbidden')])
            r = al.Fetcher(CONTACT, opener=op, sleep=lambda s: None).get(u)
            check(r['http_status'] == 403 and r['error'] == 'HTTP 403 Forbidden' and r['body'] is None and len(calls) == 1,
                  f'a 403: {r} after {len(calls)} call(s) (a refusal is not retried)')
            op, calls = opener([http_error(u, 503, 'Service Unavailable'), Resp(200, b'ok')])
            r = al.Fetcher(CONTACT, opener=op, sleep=lambda s: None).get(u)
            check(r['http_status'] == 200 and r['body'] == 'ok' and r['error'] is None and len(calls) == 2, f'a 503 then 200: {r}')
            op, calls = opener([http_error(u, 503, 'Service Unavailable') for _ in range(3)])
            r = al.Fetcher(CONTACT, opener=op, sleep=lambda s: None).get(u)
            check(r['http_status'] == 503 and r['body'] is None and len(calls) == 3, f'three 503s: {r} after {len(calls)} call(s)')
            op, calls = opener([urllib.error.URLError('timed out') for _ in range(3)])
            r = al.Fetcher(CONTACT, opener=op, sleep=lambda s: None).get(u)
            check(r['http_status'] is None and 'URLError' in (r['error'] or '') and r['body'] is None, f'a network error: {r}')
            op, calls = opener([Resp(200, gzip.compress('Search Results: ü'.encode()), {'Content-Encoding': 'gzip'})])
            r = al.Fetcher(CONTACT, opener=op, sleep=lambda s: None).get(u)
            check(r['body'] == 'Search Results: ü', f'a gzip body: {r["body"]!r}')
            with open(al.PACE_FILE, 'w') as fh:
                fh.write(repr(time.time()))
            t0 = time.time()
            al.sec_pace()
            check(time.time() - t0 >= 0.1, f'SEC pacing: {time.time() - t0:.3f} s after a request just made (want 0.125)')

    # -- the declared universe, the identity rule and the data/ path, through main()
    with section('main(): the universe, the identity rule, data/<module-id>/'):
        with tempfile.TemporaryDirectory() as d:
            code = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d], copy.deepcopy(co1)))
            want = os.path.join(d, 'data', 'criteria.activity-lens', f'EX-CO1-{TODAY}.json')
            check(code == 0 and os.path.exists(want), f'the default record not at <root>/data/criteria.activity-lens/: {code} '
                                                       f'{[os.path.join(a, f) for a, _, fs in os.walk(d) for f in fs]}')
            check(sorted(os.listdir(d)) == ['data'], f'a file written outside data/: {os.listdir(d)}')
            code = with_env(CONTACT, main_code(al, ['EX-CO9', '--universe', UNIVERSE, '--root', d], copy.deepcopy(co1)))
            check(code == 2, f'an instrument outside the universe searched: exit {code}')
            code = with_env(CONTACT, main_code(al, ['EX-CO1', '--root', d], copy.deepcopy(co1)))
            check(code == 2, f'no --universe accepted: exit {code}')
            pu = os.path.join(d, 'path-universe.json')
            json.dump({'universe': [{'ticker': '../../EX-CO1', 'cik': 9990001, 'sec_title': 'NORTHERN EXAMPLAR CORP /DE/'}]},
                      open(pu, 'w'))
            code = with_env(CONTACT, main_code(al, ['../../EX-CO1', '--universe', pu, '--root', d], copy.deepcopy(co1)))
            check(code == 2, f'a ticker with a path in it accepted: exit {code}')
            code = with_env(None, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d], copy.deepcopy(co1)))
            check(code == 2, f'no SEC_USER_AGENT and the run went ahead: exit {code}')
            bad = os.path.join(d, 'bad-terms.json')
            json.dump({'terms': [{'term': 'x', 'activity': 'act_not_in_vocabulary'}]}, open(bad, 'w'))
            code = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d, '--terms', bad], copy.deepcopy(co1)))
            check(code == 2, f'a terms file outside the vocabulary accepted: exit {code}')
            code = with_env(CONTACT, main_code(al, ['EX-CO2', '--universe', UNIVERSE, '--root', d, '--out',
                                                    os.path.join(al.data_dir(d), 'z.json')], copy.deepcopy(co2)))
            z = json.load(open(os.path.join(al.data_dir(d), 'z.json'), encoding='utf-8'))
            check(z['company']['search_names'] == ['Zorvex', 'Zorvex Systems', 'ZORVEX SYSTEMS LTD'] and z['company']['cik_source'] == 'universe',
                  f"the universe row's names not searched: {z['company']}")

    with section('every write stays under <root>/data/criteria.activity-lens/ (--out, --force and --record included)'):
        with tempfile.TemporaryDirectory() as d:
            root = os.path.join(d, 'fork')
            os.makedirs(root)
            outside = os.path.join(d, 'victim.json')
            with open(outside, 'w') as fh:
                fh.write('PRIOR')
            for argv, what in ((['--out', outside], '--out outside data/'), (['--out', outside, '--force'], '--force outside data/'),
                               (['--out', os.path.join(root, 'data', 'criteria.activity-lens', '..', '..', 'x.json')], '--out with ..'),
                               (['--out', os.path.join(root, 'data', 'other-module', 'x.json')], "--out into another module's data/"),
                               (['--record', os.path.join(d, 'rec')], '--record outside data/')):
                code = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', root] + argv, copy.deepcopy(co1)))
                check(code == 2, f'{what} accepted: exit {code}')
            os.symlink(d, os.path.join(root, 'data'))
            code = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', root, '--out',
                                                    os.path.join(root, 'data', 'victim.json'), '--force'], copy.deepcopy(co1)))
            check(code == 2, f'--out through a symlink out of data/ accepted: exit {code}')
            check(open(outside).read() == 'PRIOR' and not os.path.exists(os.path.join(d, 'rec')),
                  f'a file written outside data/: {sorted(os.listdir(d))}')
            os.unlink(os.path.join(root, 'data'))
            rec = os.path.join(al.data_dir(root), 'cache')
            code = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', root, '--record', rec],
                                               copy.deepcopy(co1)))
            check(code == 0 and os.path.exists(os.path.join(rec, 'responses.json')), f'--record under data/ refused: exit {code}')

    with section('a record is never replaced unless forced'):
        with tempfile.TemporaryDirectory() as d:
            p = al.default_out('EX-CO1', TODAY, d)
            os.makedirs(os.path.dirname(p))
            with open(p, 'w') as fh:
                fh.write('PRIOR')
            got = al.write_new('NEW', al.default_out('EX-CO1', TODAY, d))
            check(got.endswith(f'EX-CO1-{TODAY}-2.json') and open(p).read() == 'PRIOR' and open(got).read() == 'NEW',
                  f'an existing record is replaced: {got}')
            r = with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d, '--out', p], copy.deepcopy(co1)))
            check(r == 2 and open(p).read() == 'PRIOR', f'--out over an existing file without --force: {r}')
            with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d, '--out', p, '--force'], copy.deepcopy(co1)))
            check(open(p).read().startswith('{'), '--force did not replace the file')

    with section('an AFSC hit whose name only contains the company as a substring is not a candidate'):
        rep = copy.deepcopy(co1)
        body = re.sub(r'(?i)zorvex[ -]systems( ltd)?', lambda m: 'northern-examplaring-systems-ab' if '-' in m.group(0)
                      else 'Northern Examplaring Systems AB', co2[AFSC_ZV]['body']).replace('Zorvex', 'Northern Examplaring')
        for k in [k for k in rep if k.startswith('https://investigate.afsc.org/company-search?key=')]:
            rep[k] = {'fetched_at': AT, 'http_status': 200, 'body': body, 'error': None}
        out = run(rep)
        hits = [h.get('name') for x in out['afsc']['searches'] for h in (x.get('hits') or [])]
        names = [c.get('name') for c in out['afsc'].get('candidates') or []]
        check(any('Examplaring' in (n or '') for n in hits), f'the lookalike fixture did not parse as a hit: {hits}')
        check(not any('Examplaring' in (n or '') for n in names),
              f"'Northern Examplaring Systems AB' taken as a name candidate for Northern Examplar: {names}")
    with section('a failed SEC submissions fetch leaves EDGAR failed, never an empty searched scope'):
        rep = copy.deepcopy(co1)
        sub = [k for k in rep if k.startswith('https://data.sec.gov/submissions/')][0]
        rep[sub] = gone(503, 'HTTP 503 Service Unavailable')
        try:
            out, err = run(rep), None
        except Exception as e:                      # a crash is as wrong as a false "searched": a failed check, not a crash
            out, err = None, f'{type(e).__name__}: {e}'
        check(out is not None and out['edgar_fts']['status'] == 'failed' and not out['complete'] and out['failed']
              and out['edgar_fts']['gap'] == 'N/A·NOTOOL',
              f"submissions 503: {err or (out['edgar_fts']['status'], out['complete'], out['failed'])}")
    with section('a connection dropped mid-body or a truncated gzip body is a failed lookup, not a crash'):
        import http.client
        for exc in (http.client.IncompleteRead(b'partial'), EOFError('Compressed file ended before the end-of-stream')):
            op, calls = opener([exc])
            try:
                got = al.Fetcher(CONTACT, opener=op, sleep=lambda s: None).get('https://www.whoprofits.org/companies/find?Text=X')
            except Exception as e:                  # the bug itself: it escaped as a crash
                got = {'body': None, 'error': None, 'raised': f'{type(e).__name__}: {e}'}
            check(got['body'] is None and got['error'] and type(exc).__name__ in got['error'],
                  f"{type(exc).__name__} not recorded as a failed lookup: {got}")
    with section('text() keeps a raw "<" as text'):
        got = al.text('<p>Revenue < 30 % of total, <b>gaming</b> not > 5</p>')
        check(got == 'Revenue < 30 % of total, gaming not > 5', f'text() read {got!r}')
    with section('main() searches to the date it is given, never the calendar'):
        try:
            with tempfile.TemporaryDirectory() as d:
                with_env(CONTACT, main_code(al, ['EX-CO1', '--universe', UNIVERSE, '--root', d, '--out',
                                                 os.path.join(al.data_dir(d), 'q.json')], copy.deepcopy(co1)))
                got = json.load(open(os.path.join(al.data_dir(d), 'q.json'), encoding='utf-8'))['edgar_fts']['scope']['enddt']
        except Exception as e:                      # an unpinned date asks the replay for a window it never saved
            got = f'{type(e).__name__}: {e}'
        check(got == TODAY, f'main() searched to {got}, not the pinned {TODAY}')
    print('\n'.join(f'FAIL {x}' for x in fails))
    print(f'selftest: {passes} passed, {len(fails)} failed')
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
