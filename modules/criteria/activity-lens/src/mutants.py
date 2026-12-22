#!/usr/bin/env python3
"""mutants.py: the activity lens with one rule broken at a time; test_activity_lens.py must fail on every one.

"Never trust an unfired checker." Most mutants put back the failure the lens exists to stop: a lookup that did not happen
read as "no hits". The others drop a reading rule (the plurals EDGAR will not stem into a term, the pages after Who Profits'
first, the index-coverage probe, the phrase matched across a comma, the name forms a phrase search needs, whole-word name
candidates), undo the identity, universe, vocabulary, data/ confinement and typed-gap rules, or are the lens kind's two
(`invented-number`, `wrong-row`). Each mutant patches one file of a copy of the module (laid out with criteria/blocks.json
as in the template), and counts as caught only when one of the test's checks fails: a crash alone does not count.

    python3 modules/criteria/activity-lens/src/mutants.py     exit 0 when every mutant is caught and the unmutated test passes
"""
import os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
MOD = os.path.dirname(HERE)
TEMPLATE = os.path.normpath(os.path.join(MOD, '..', '..', '..'))
L, T = 'src/activity_lens.py', 'src/terms.json'

MUTANTS = {
    # -- the tag strip
    'the old tag pattern, which ate "< 30 %" up to the next ">"':
        (L, "TAG = r'<(?=[A-Za-z/!?])[^>]*>'", "TAG = r'<[^>]+>'"),
    # -- the lens kind's two
    'invented-number (an AFSC count taken from the rows read, not the page)':
        (L, "    n = int(m_n.group(1))\n    short = set(", "    n = body.count('<div class=\"views-row\">')\n    short = set("),
    'wrong-row (a Who Profits hit\'s headquarters read from the traded-in cell)':
        (L, "                         'headquarters': links(cells[3]),", "                         'headquarters': links(cells[2]),"),
    # -- a lookup that did not happen read as "no hits"
    'a Who Profits fetch that failed (503) read as zero results':
        (L, "                return fail(rec, why)", "                rec.update(status='ok', result_count=0, hits=[]); return rec"),
    'a 200 page that is not a results page (a bot wall) read as zero results (AFSC)':
        (L, "        return fail(rec, 'HTTP 200 but not a company-search results page (a bot wall or a new layout)', 'N/A·PAYWALL')",
         "        rec.update(status='ok', result_count=0, hits=[]); return rec"),
    'a Who Profits 200 page with no results header (a block page) read as zero results':
        (L, "        if not (m_n and m_t):\n            return fail(",
         "        if not (m_n and m_t):\n            return {**rec, 'status': 'ok', 'result_count': 0, 'hits': []} or fail("),
    'a later Who Profits page that failed read as the end of the results':
        (L, "            rec.update(status='partial', error=why, result_count=n, hits=hits, pages_read=page - 1)",
         "            rec.update(status='ok', result_count=len(hits), hits=hits, pages_read=page - 1)"),
    'an AFSC network error read as zero results':
        (L, """        return fail(rec, r['error'] or f"HTTP {r['http_status']}")""",
         """        rec.update(status='ok', result_count=0, hits=[]); return rec"""),
    'an EDGAR query that failed (500) read as zero hits':
        (L, """            return fail(rec, f"page {page + 1}: {r['error'] or 'HTTP ' + str(r['http_status'])}"), None""",
         """            rec.update(status='ok', result_count=0, hits=[]); return rec, []"""),
    'a failed SEC submissions fetch read as an empty, searched scope':
        (L, """        sec.update(status='failed', error=f"submissions: {r['error'] or 'HTTP ' + str(r['http_status'])}", gap='N/A·NOTOOL')""",
         """        sec.update(status='ok', error=None)"""),
    'a connection dropped mid-body crashes the run instead of failing the lookup':
        (L, "OSError, http.client.HTTPException, EOFError) as e:", "OSError) as e:"),
    'an HTTP error (403) read as an empty 200 page':
        (L, "                out['http_status'], out['error'] = e.code, f'HTTP {e.code} {e.reason}'",
         "                out['http_status'], out['error'] = 200, None; out['body'] = ''"),
    # -- the reading rules
    'only the first Who Profits page read':
        (L, "    for page in range(1, MAX_PAGES + 1):", "    for page in range(1, 2):"),
    "the rows not checked against the page's own count (AFSC)":
        (L, """    if len(hits) != n:
        rec.update(status='partial', error=f'the page says {n} matches; {len(hits)} rows were read')""",
         """    if False:
        rec.update(status='partial', error=f'the page says {n} matches; {len(hits)} rows were read')"""),
    "Who Profits rows short of the header's count read as ok (a page served with no rows)":
        (L, "    if len(hits) != n:\n        rec.update(status='partial', error=f'the header says",
         "    if False:\n        rec.update(status='partial', error=f'the header says"),
    'the plurals dropped from the default terms (EDGAR does not stem)':
        (T, '  {"term": "weapons", "activity": "act_weapons_conventional"},\n', ''),
    'the index-coverage probe ignored (a 10-Q not yet indexed reads as searched)':
        (L, "'not_indexed': [x['accession'] for x in filings if x['accession'] not in seen]}", "'not_indexed': []}"),
    'a phrase EDGAR matched across a comma reported as the phrase':
        (L, "        how, ms = 'across punctuation', list(term_re(term, loose=True).finditer(doc_text))",
         "        how, ms = 'exact', list(term_re(term, loose=True).finditer(doc_text))"),
    'a document that would not load dropped from the failed list':
        (L, """                snippet_fails.append(f"edgar_fts snippets: {url}: {d['error'] or 'HTTP ' + str(d['http_status'])}")""",
         """                pass"""),
    'every Who Profits hit counted as a listing (a mention is not one)':
        (L, """            hits.append({'name': nm, 'url': m.group(1), 'name_match': bool(held), 'name_contains': held,""",
         """            hits.append({'name': nm, 'url': m.group(1), 'name_match': True, 'name_contains': held,"""),
    'AFSC takes any hit as a name candidate (a substring is enough)':
        (L, "        held = name_contains(nm, forms)\n        hits.append({'name': nm, 'url': AFSC_BASE + m.group(1), 'name_match': bool(held),",
         "        held = name_contains(nm, forms) or forms[:1]\n        hits.append({'name': nm, 'url': AFSC_BASE + m.group(1), 'name_match': bool(held),"),
    'EDGAR status ok although a term failed':
        (L, "    elif sec['coverage']['not_indexed'] or failed:", "    elif sec['coverage']['not_indexed']:"),
    "a database's status forced to ok":
        (L, "    src['status'] = ('failed' if not st or all(x == 'failed' for x in st) else",
         "    src['status'] = ('ok' if True else 'failed' if not st or all(x == 'failed' for x in st) else"),
    'an EDGAR total that is only a floor ("gte") read as exact':
        (L, "    if len(raw) < total['value'] or total.get('relation') != 'eq':", "    if len(raw) < total['value']:"),
    'a failed coverage probe dropped from the failed list (exit 0)':
        (L, """            failed.append(f"edgar_fts coverage probe: {cov['probe']['error']} (http {cov['probe']['http_status']})")""",
         """            pass"""),
    'SEC pacing off':
        (L, "def sec_pace(gap=0.125):", "def sec_pace(gap=0.0):"),
    'every EDGAR hit marked in scope':
        (L, "                       'in_scope': acc in in_scope,", "                       'in_scope': True,"),
    'a partial EDGAR term left out of the failed list':
        (L, """            failed.extend(f"edgar_fts '{t['term']}': {t['error']} (http {t['http_status']})" for t in bad)""",
         """            failed.extend(f"edgar_fts '{t['term']}': {t['error']} (http {t['http_status']})" for t in bad if t['status'] == 'failed')"""),
    'a partial database search left out of the failed list':
        (L, """            failed.append(f"{key} '{x['url']}': partial, {x['error']}")""", """            pass"""),
    'a filer with no 10-K scoped from a 10-Q':
        (L, "    k = next((x for x in rows if x['form'] == '10-K'), None)",
         "    k = next((x for x in rows if x['form'] in ('10-K', '10-Q')), None)"),
    'main() ignores the date it is given (the offline test then depends on the calendar)':
        (L, "    today = today or dt.date.today().isoformat()   # the test pins it",
         "    today = dt.date.today().isoformat()   # the test pins it"),
    # -- the name forms
    'one name form searched':
        (L, "    forms = name_forms(out['company']['sec_name'], names)\n", "    forms = name_forms(out['company']['sec_name'], names)[:1]\n"),
    'the brand form dropped':
        (L, "        forms.append((' '.join(brand), 'brand'))\n", ""),
    '".com" not put back':
        (L, "        if dotcom != legal:", "        if False:"),
    'a generic first word searched alone ("Northern")':
        (L, "first.lower() not in GENERIC | CORPORATE:", "first.lower() not in CORPORATE:"),
    '--name replaces the SEC forms instead of adding to them':
        (L, "    forms = [(n, '--name') for n in extra or ()]\n    if sec_name:",
         "    forms = [(n, '--name') for n in extra or ()]\n    if sec_name and not extra:"),
    'name candidates by substring':
        (L, "        if h and t and (holds(h, t) or holds(t, h)):",
         "        if h and t and (''.join(t) in ''.join(h) or ''.join(h) in ''.join(t)):"),
    'a database read as "no results" with a form failed':
        (L, "'no results on any form' if st and all(x == 'ok' for x in st) else", "'no results on any form' if st else"),
    'the outcome read from the SEC name less "Inc" alone (a false zero)':
        (L, "    got = [x for x in xs if x['status'] != 'failed' and x['result_count']]",
         "    got = [x for x in xs if x['status'] != 'failed' and x['result_count'] and 'SEC name less legal suffixes' in x.get('name_from', [])]"),
    'a zero that a shorter form contradicts not reported':
        (L, "    src['zero_while_a_shorter_name_hit'] = [z for z in src['zero_while_a_shorter_name_hit'] if z['shorter']]",
         "    src['zero_while_a_shorter_name_hit'] = []"),
    # -- identity: SEC_USER_AGENT required, its address SEC's business only, never in the output
    'a default User-Agent when SEC_USER_AGENT is unset':
        (L, "    ua = os.environ.get(UA_ENV, '').strip()\n", "    ua = os.environ.get(UA_ENV, '').strip() or 'Research Script research@example.org'\n"),
    'SEC_USER_AGENT without an address accepted':
        (L, "    if '@' not in ua:\n        raise UsageError(", "    if False:\n        raise UsageError("),
    'the SEC contact agent sent to every host':
        (L, "    return sec_ua if is_sec(urllib.parse.urlsplit(url).hostname) else plain_agent(sec_ua)", "    return sec_ua"),
    'SEC matched by "endswith(\'sec.gov\')" (notsec.gov)':
        (L, "    return host == 'sec.gov' or host.endswith('.sec.gov')", "    return host.endswith('sec.gov')"),
    'the User-Agent written into the output':
        (L, "    out = {'module': MODULE, 'schema': 2, 'ticker': ticker.upper(), 'run_at': now(),",
         "    out = {'module': MODULE, 'schema': 2, 'ticker': ticker.upper(), 'run_at': now(), 'user_agent': f.ua,"),
    # -- the declared universe, the vocabulary, data/<module-id>/, the typed gaps
    'an instrument outside the universe searched (the SEC ticker map trusted instead)':
        (L, "        if ticker not in uni:\n", "        if ticker not in uni and False:\n"),
    'a term naming an id outside the activity vocabulary accepted':
        (L, "        if fam not in vocab and fam not in declared:", "        if False:"),
    'a declared family accepted without a why':
        (L, "        if not (isinstance(v, dict) and v.get('short') and v.get('why')):", "        if False:"),
    'the default record written beside the fork root, not under data/<module-id>/':
        (L, "    return os.path.join(root, 'data', MODULE, f'{ticker}-{today}.json')", "    return os.path.join(root, f'{ticker}-{today}.json')"),
    'writes not confined to data/<module-id>/ (--out, --force and --record anywhere)':
        (L, "        if path is not None and not under_data(path, a.root):", "        if False:"),
    'the confinement fooled by a symlink or ".." (the path not resolved)':
        (L, "    d, p = data_dir(root), os.path.realpath(path)", "    d, p = data_dir(root), os.path.abspath(os.path.join(root, 'data', MODULE, os.path.basename(path)))"),
    'a ticker with a path in it accepted':
        (L, r"    if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9.\-]{0,19}', t or ''):", "    if False:"),
    'a bot wall typed N/A·NOTOOL, not N/A·PAYWALL':
        (L, "                             'a new layout)', 'N/A·PAYWALL')", "                             'a new layout)')"),
    'a 20-F filer typed N/A·NOTOOL, not N/A·NOFILING':
        (L, "'this search; read its annual report by hand)', gap='N/A·NOFILING')", "'this search; read its annual report by hand)')"),
    'a partial lookup left with no gap':
        (L, "            if x['status'] == 'partial' and not x.get('gap'):\n                x['gap'] = 'N/A·NOTOOL'",
         "            if False:\n                x['gap'] = 'N/A·NOTOOL'"),
    # -- the fetcher
    '--out replaces an existing file without --force':
        (L, "    if a.out and a.out != '-' and os.path.exists(a.out) and not a.force:", "    if False:"),
    '--force does not replace':
        (L, "    if force:\n        with open(path, 'w'", "    if False:\n        with open(path, 'w'"),
    'a default-path record replaced (mode "w", not "x")':
        (L, "            with open(p, 'x', encoding='utf-8') as fh:", "            with open(p, 'w', encoding='utf-8') as fh:"),
    'a gzip body left compressed':
        (L, "                    if r.headers.get('Content-Encoding') == 'gzip':", "                    if False:"),
    'a 503 not retried':
        (L, "                if e.code not in RETRY:", "                if True:"),
    'a 403 retried (a refusal only deepens)':
        (L, "RETRY = (429, 500, 502, 503, 504)", "RETRY = (403, 429, 500, 502, 503, 504)"),
}


def layout(dst):
    """A copy of the module at its template path, with the activity vocabulary beside it."""
    os.makedirs(os.path.join(dst, 'criteria'))
    shutil.copy(os.path.join(TEMPLATE, 'criteria', 'blocks.json'), os.path.join(dst, 'criteria', 'blocks.json'))
    m = os.path.join(dst, 'modules', 'criteria', 'activity-lens')
    shutil.copytree(MOD, m, ignore=shutil.ignore_patterns('__pycache__'))
    return m


def run(m):
    env = {k: v for k, v in os.environ.items() if k != 'SEC_USER_AGENT'}
    return subprocess.run([sys.executable, '-B', os.path.join(m, 'src', 'test_activity_lens.py')],
                          capture_output=True, text=True, env=env)


def main():
    stale = []
    for n, (f, a, _) in MUTANTS.items():
        if open(os.path.join(MOD, f), encoding='utf-8').read().count(a) != 1:
            stale.append(n)
    if stale:
        print(f'mutant patterns not found exactly once: {stale}')
        return 1
    with tempfile.TemporaryDirectory() as d:
        base = run(layout(os.path.join(d, 'base')))
    if base.returncode != 0:
        print('the unmutated test fails: no mutant result means anything until it passes\n' + base.stdout[-600:])
        return 1
    caught = 0
    for i, (n, (f, a, b)) in enumerate(MUTANTS.items()):
        with tempfile.TemporaryDirectory() as d:
            m = layout(os.path.join(d, 'm'))
            p = os.path.join(m, f)
            src = open(p, encoding='utf-8').read()
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(src.replace(a, b))
            r = run(m)
        checks = [x for x in r.stdout.splitlines() if x.startswith('FAIL') and ': crashed, ' not in x]
        ok = r.returncode != 0 and bool(checks)          # a crash alone is not a catch: some check must fail
        caught += ok
        print(f"  {'caught' if ok else 'MISSED'}  {n}" + (f"  ({checks[0][5:90]})" if ok else
                                                            f"  ({r.stdout.strip().splitlines()[-1:]}; a crash only?)"))
    print(f'{base.stdout.strip().splitlines()[-1]}; mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


if __name__ == '__main__':
    sys.exit(main())
