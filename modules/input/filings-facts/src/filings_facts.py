#!/usr/bin/env python3
"""input.filings-facts: raw duration facts from each 10-Q and 10-K's own XBRL instance, segment members included, one row
per fact and per filing that carried it (kind `filings`). The kill test lens (criteria.kill-test) reads its output. No model.
Standard library only.

SEC's companyfacts API drops dimensional (segment) facts, so this reads every 10-Q and 10-K instance a company filed since
--since, older submissions pages included, and writes one CSV row per fact: ticker, concept, member ('' = consolidated, no
dimension), start, end, value, accession, form, filed, eid. Each row's eid is the instance's own URL. Every version is kept
(a later filing's prior-year column can restate a figure); the reader picks the basis. No Q4 is derived here.

Usage:
  filings_facts.py TICKER CIK --universe U.json --concepts C1,C2 [--member-re REGEX] [--since 2022-06-01] [--instant]
                    [--root R] [--out PATH]
        refuses a TICKER:CIK the universe file does not declare; writes <root>/data/input.filings-facts/<TICKER>.csv (or --out, which must sit under that folder)
  filings_facts.py TICKER CIK --universe U.json --list-members [--root R]   the segment members in the latest 10-Q
  filings_facts.py check --facts PATH [--root R]            every row equals a fact in the instance its eid names
  filings_facts.py --selftest                               offline, on fixtures/cache/ (the invented EX-FF1)
  filings_facts.py --mutants                                each rule broken in a copy of this file: the selftest must fail
Exit: 0 · 1 a check failed, or a fetch failed · 2 usage error, a refused path, a name outside the universe, or no SEC_USER_AGENT

U.json is the declared universe: {"universe": [{"ticker": "EX-FF1", "cik": 9000101}, ...]}. No company is named in code.

A segment member is kept only when the context is that one segment axis (optionally crossed with ConsolidationItemsAxis =
OperatingSegmentsMember, the segment-reporting tagging); a segment crossed with any other axis is dropped.

SEC asks every automated client for a User-Agent naming the requester and a contact address. This module ships none: set
SEC_USER_AGENT or it refuses to fetch (`export SEC_USER_AGENT='<your name or organisation> <your contact email>'`, which you type yourself, before you start an agent).
Raw responses are cached under <root>/data/input.filings-facts/cache/ (runtime data, never committed).
"""
import argparse, csv, gzip, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request
import xml.etree.ElementTree as ET

MODULE, KIND = 'input.filings-facts', 'filings'
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, '..', 'fixtures')
UA_ENV = 'SEC_USER_AGENT'
SEG_AXIS = re.compile(r'(StatementBusinessSegmentsAxis|SegmentsAxis)$')
OK_EXTRA = re.compile(r'ConsolidationItemsAxis$')      # segment tagging adds ConsolidationItemsAxis=OperatingSegmentsMember
COLS = ['ticker', 'concept', 'member', 'start', 'end', 'value', 'accession', 'form', 'filed', 'eid']
CACHE = None                                           # set by main() or the selftest
OFFLINE = False                                        # the selftest: a URL not in the cache is an error, never a request


class NoUserAgent(Exception):
    pass


def data_dir(root):
    return os.path.join(os.path.abspath(root), 'data', MODULE)


def under_data(path, root):
    rel = os.path.relpath(os.path.abspath(path), data_dir(root))
    return not rel.startswith('..') and rel != '.' and not os.path.isabs(rel)


def user_agent():
    ua = os.environ.get(UA_ENV, '').strip()
    if not ua:
        raise NoUserAgent(f'{UA_ENV} is not set: SEC asks for a User-Agent naming you and a contact address; none is shipped')
    return ua


def segment_of(dims):
    """The segment member if the context is one segment (optionally x OperatingSegmentsMember), else None."""
    seg = [m for d, m in dims if SEG_AXIS.search(d.split(':')[-1])]
    extra = [(d, m) for d, m in dims if not SEG_AXIS.search(d.split(':')[-1])]
    if len(seg) != 1 or any(not (OK_EXTRA.search(d.split(':')[-1]) and m.endswith('OperatingSegmentsMember'))
                            for d, m in extra):
        return None
    return seg[0]


def declared(ticker, cik, universe_path):
    """None when TICKER:CIK is in the declared universe file, else the refusal."""
    try:
        uni = {(u['ticker'].upper(), int(u['cik'])) for u in json.load(open(universe_path))['universe']}
    except (OSError, ValueError, KeyError, TypeError) as e:
        return f'the universe file {universe_path} is unreadable: {e}'
    if (ticker.upper(), int(cik)) not in uni:
        return f'{ticker}:{int(cik)} is not in the declared universe {universe_path}'
    return None


def cache_key(url):
    return re.sub(r'[^A-Za-z0-9._-]', '_', url)[-180:]


def get(url):
    p = os.path.join(CACHE, cache_key(url))
    if os.path.exists(p) and os.path.getsize(p) > 0:
        return open(p, 'rb').read()
    if OFFLINE:
        raise RuntimeError(f'offline: no cached response for {url}')
    ua = user_agent()
    time.sleep(0.15)
    body = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': ua, 'Accept-Encoding': 'gzip'})
            with urllib.request.urlopen(req, timeout=60) as r:
                raw = r.read()
                body = gzip.decompress(raw) if r.headers.get('Content-Encoding') == 'gzip' else raw
            break
        except (urllib.error.URLError, OSError):
            time.sleep(1.5 * (attempt + 1))
    if body is None:
        raise RuntimeError(f'fetch failed: {url}')
    os.makedirs(CACHE, exist_ok=True)
    open(p, 'wb').write(body)
    return body


def filings(cik, since):
    d = json.loads(get(f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json'))
    blocks = [d['filings']['recent']] + [json.loads(get('https://data.sec.gov/submissions/' + f['name']))
                                         for f in d['filings'].get('files', [])]
    out = []
    for r in blocks:
        for form, acc, filed, rep in zip(r['form'], r['accessionNumber'], r['filingDate'], r['reportDate']):
            if form in ('10-Q', '10-K', '10-Q/A', '10-K/A') and filed >= since:
                out.append((form, acc, filed, rep))
    return sorted(set(out), key=lambda x: x[2])


def instance(cik, acc):
    base = f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{acc.replace("-", "")}/'
    idx = json.loads(get(base + 'index.json'))
    names = [i['name'] for i in idx['directory']['item']]
    xs = [n for n in names if n.endswith('_htm.xml')] or \
         [n for n in names if n.endswith('.xml') and not re.search(r'(_cal|_def|_lab|_pre|FilingSummary)', n)]
    if not xs:
        raise RuntimeError(f'no instance in {base}')
    return base + xs[0], get(base + xs[0])


def parse(xml):
    root = ET.fromstring(xml)
    ctx = {}
    for c in root.iter():
        if c.tag.endswith('}context'):
            cid = c.get('id'); start = end = inst = None; dims = []
            for e in c.iter():
                t = e.tag.split('}')[1]
                if t == 'startDate': start = e.text.strip()
                elif t == 'endDate': end = e.text.strip()
                elif t == 'instant': inst = e.text.strip()
                elif t in ('explicitMember', 'typedMember'): dims.append((e.get('dimension'), (e.text or '').strip()))
            ctx[cid] = (start, end or inst, dims)
    facts = []
    for e in root:
        cref = e.get('contextRef')
        if cref is None or e.text is None or cref not in ctx:
            continue
        try:
            v = float(e.text.strip())
        except ValueError:
            continue
        ns, name = e.tag[1:].split('}')
        pre = 'us-gaap' if 'fasb.org/us-gaap' in ns else ('dei' if 'dei' in ns else 'ext')
        facts.append((f'{pre}:{name}', ctx[cref], v))
    return facts


def collect(ticker, cik, concepts, mre, since, instant=False, warn=print):
    rows = []
    for form, acc, filed, rep in filings(cik, since):
        try:
            url, x = instance(cik, acc)
        except Exception as ex:
            warn(f'{ticker} {acc}: {ex}'); continue
        for c, (s, e, dims), v in parse(x):
            if c not in concepts or (s is None and not instant):
                continue
            s = s or ''
            if not dims:
                member = ''
            elif mre and segment_of(dims) and mre.search(segment_of(dims)):
                member = segment_of(dims)
            else:
                continue
            rows.append({'ticker': ticker, 'concept': c, 'member': member, 'start': s, 'end': e, 'value': v,
                         'accession': acc, 'form': form, 'filed': filed, 'eid': url})
    # every version is kept (a later filing's prior-year column can restate a figure); the reader picks the basis
    best = {}
    for r in rows:
        best[(r['concept'], r['member'], r['start'], r['end'], r['accession'])] = r
    return sorted(best.values(), key=lambda r: (r['concept'], r['member'], r['end'], r['start'], r['filed']))


def write_csv(path, out):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(out[0].keys()) if out else ['ticker'])
        w.writeheader(); w.writerows(out)


def trace(rows):
    """Every row's value equals a fact of that concept, member and period in the instance its eid names (the kind's script
    mutants: invented-number, wrong-row)."""
    bad, parsed = [], {}
    for r in rows:
        url = r['eid']
        if url not in parsed:
            try:
                parsed[url] = parse(get(url))
            except Exception as ex:
                bad.append(f"{r['concept']} {r['end']}: eid unreadable ({ex})"); continue
        same = [v for c, (s, e, dims), v in parsed[url] if c == r['concept'] and (s or '') == r['start'] and e == r['end']
                and (segment_of(dims) or '') == r['member'] and (bool(dims) == bool(r['member']))]
        if not same:
            bad.append(f"{r['concept']} {r['member'] or 'consolidated'} {r['start']}..{r['end']}: wrong row (no such fact in {url})")
        elif float(r['value']) not in same:
            bad.append(f"{r['concept']} {r['member'] or 'consolidated'} {r['start']}..{r['end']}: invented number "
                       f"{r['value']} (the instance says {same})")
    return bad


# ---------- selftest ----------
def selftest():
    global CACHE, OFFLINE
    CACHE, OFFLINE = os.path.join(FIX, 'cache'), True
    uni = {u['ticker']: int(u['cik']) for u in json.load(open(os.path.join(FIX, 'universe.json')))['universe']}
    fails = []

    def check(name, ok):
        print(('ok   ' if ok else 'FAIL ') + name)
        if not ok:
            fails.append(name)

    cik = uni['EX-FF1']
    con = {'us-gaap:Revenues', 'us-gaap:GrossProfit', 'us-gaap:Assets'}
    warns = []
    rows = collect('EX-FF1', cik, con, re.compile('SegAlpha'), '2024-06-01', warn=warns.append)
    accs = {r['accession'] for r in rows}
    check('the older submissions page is read (the FY2024 10-K is only there)', '0009000101-25-000004' in accs)
    check('a 10-Q filed before --since and an 8-K are not read',
          '0009000101-24-000012' not in accs and '0009000101-25-000020' not in accs and not warns)
    q125 = sorted((r['filed'], r['value']) for r in rows
                  if r['concept'] == 'us-gaap:GrossProfit' and r['end'] == '2025-03-31')
    check('both versions of Q1-2025 segment gross profit are kept (16.40M first filed, 15.52M recast)',
          q125 == [('2025-05-08', 16400000.0), ('2026-05-07', 15520000.0)])
    check('a consolidated fact has member \'\'', any(r['member'] == '' and r['value'] == 105000000.0 for r in rows))
    seg_rev = [r for r in rows if r['concept'] == 'us-gaap:Revenues' and r['member'] and r['end'] == '2025-03-31']
    check('a segment crossed with OperatingSegmentsMember is kept; crossed with a product axis it is dropped',
          [r['value'] for r in seg_rev] == [100000000.0])
    check('instant facts are dropped by default', not any(r['concept'] == 'us-gaap:Assets' for r in rows))
    ri = collect('EX-FF1', cik, con, re.compile('SegAlpha'), '2024-06-01', instant=True, warn=warns.append)
    check('--instant keeps them, start blank', any(r['concept'] == 'us-gaap:Assets' and r['start'] == '' for r in ri))
    check('no Q4 is derived (no three-month row ending 2025-12-31)',
          not any(r['end'] == '2025-12-31' and r['start'] == '2025-10-01' for r in rows))
    check('with no --member-re only consolidated facts are kept',
          all(r['member'] == '' for r in collect('EX-FF1', cik, con, None, '2024-06-01')))
    check('every row traces to a fact in the instance its eid names', bool(rows) and trace(rows) == [])
    bad = trace([dict(rows[0], value=rows[0]['value'] + 1000), dict(rows[1], end='2023-12-31')])
    check('the trace refuses an invented value and a row with no such fact',
          any('invented number' in b for b in bad) and any('wrong row' in b for b in bad))
    with tempfile.TemporaryDirectory() as root:
        check('the output must sit under data/input.filings-facts/',
              under_data(os.path.join(data_dir(root), 'EX-FF1.csv'), root) and
              not under_data(os.path.join(root, 'LEDGER', 'facts.csv'), root) and not under_data(root, root))
        U = os.path.join(FIX, 'universe.json')
        rc = main(['EX-FF1', str(cik), '--universe', U, '--concepts', 'us-gaap:Revenues', '--root', root, '--out',
                   os.path.join(root, 'facts.csv')])
        check('an --out outside data/input.filings-facts/ is refused (exit 2)', rc == 2)
        rc = main(['EX-FF2', '9000102', '--universe', U, '--concepts', 'us-gaap:Revenues', '--root', root])
        rc2 = main(['EX-FF1', '9000999', '--universe', U, '--concepts', 'us-gaap:Revenues', '--root', root])
        check('a name, or a CIK, the universe file does not declare is refused (exit 2) before any fetch or write',
              rc == 2 and rc2 == 2 and not os.path.exists(data_dir(root)))
        rc = main(['EX-FF1', str(cik), '--universe', U, '--concepts', 'us-gaap:Revenues', '--root', root])
        check('a declared name is read (exit 0)', rc == 0 and os.path.exists(os.path.join(data_dir(root), 'EX-FF1.csv')))
        CACHE, OFFLINE = os.path.join(root, 'nocache'), False
        calls, real = [], urllib.request.urlopen
        def no_net(*a, **k):
            calls.append(a)
            raise OSError('the selftest makes no request')
        old = os.environ.pop(UA_ENV, None)
        urllib.request.urlopen = no_net
        try:
            try:
                get('https://data.sec.gov/submissions/CIK0009000101.json'); refused = False
            except NoUserAgent:
                refused = True
            except RuntimeError:
                refused = False
        finally:
            urllib.request.urlopen = real
            if old is not None:
                os.environ[UA_ENV] = old
        check(f'with no {UA_ENV} a fetch is refused before any request (no default User-Agent)', refused and not calls)
    print(f'selftest: {len(fails)} failed')
    return 1 if fails else 0


MUTANTS = {
    'invented-number (each value rounded to the million)':
        ("        facts.append((f'{pre}:{name}', ctx[cref], v))\n",
         "        facts.append((f'{pre}:{name}', ctx[cref], round(v, -6)))\n"),
    'wrong-row (a value taken from the fact before it)':
        ("            rows.append({'ticker': ticker, 'concept': c, 'member': member, 'start': s, 'end': e, 'value': v,",
         "            rows.append({'ticker': ticker, 'concept': c, 'member': member, 'start': s, 'end': e, 'value': rows[-1]['value'] if rows else v,"),
    'one version per period (a recast prior-year column overwrites the first filing)':
        ("        best[(r['concept'], r['member'], r['start'], r['end'], r['accession'])] = r\n",
         "        best[(r['concept'], r['member'], r['start'], r['end'])] = r\n"),
    'older submissions pages ignored':
        ("    blocks = [d['filings']['recent']] + [", "    blocks = [d['filings']['recent']] + 0 * ["),
    'a segment crossed with any axis kept':
        ("    if len(seg) != 1 or any(", "    if len(seg) != 1 or False and any("),
    'instant facts kept by default':
        ("            if c not in concepts or (s is None and not instant):\n", "            if c not in concepts:\n"),
    'an output path outside data/<module-id>/ allowed':
        ("    return not rel.startswith('..') and rel != '.' and not os.path.isabs(rel)\n", "    return True\n"),
    'a name outside the declared universe read':
        ("    if (ticker.upper(), int(cik)) not in uni:\n", "    if False:\n"),
    'a default User-Agent':
        ("    ua = os.environ.get(UA_ENV, '').strip()\n", "    ua = os.environ.get(UA_ENV, '').strip() or 'research-script'\n"),
}


def run_mutants():
    src = open(os.path.abspath(__file__), encoding='utf-8').read()
    code, sep, rest = src.partition('\nMUTANTS = {')              # patch the code only, never this table's own strings
    base = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--selftest'], capture_output=True, text=True)
    if base.returncode != 0:
        print('the unmutated selftest fails: no mutant result means anything until it passes\n' + base.stdout[-400:])
        return 1
    caught = 0
    for name, (a, b) in MUTANTS.items():
        if code.count(a) != 1:
            print(f'  BAD mutant {name}: its patch site is not in the file exactly once (void)'); continue
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'src'))
            shutil.copytree(FIX, os.path.join(d, 'fixtures'))
            p = os.path.join(d, 'src', 'filings_facts.py')
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(code.replace(a, b) + sep + rest)
            env = {k: v for k, v in os.environ.items() if k != UA_ENV}
            r = subprocess.run([sys.executable, '-B', p, '--selftest'], capture_output=True, text=True, env=env)
        ok = r.returncode != 0 and 'Traceback' not in r.stderr
        caught += ok
        fails = '; '.join(l[5:] for l in r.stdout.splitlines() if l.startswith('FAIL '))[:110]
        print(f"  {'caught' if ok else 'MISSED'}  {name}: {fails or 'no failing check'}")
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


def main(argv):
    global CACHE
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return run_mutants()
    if argv[:1] == ['check']:
        ap = argparse.ArgumentParser(prog='filings_facts.py check')
        ap.add_argument('--facts', required=True); ap.add_argument('--root', default='.')
        a = ap.parse_args(argv[1:])
        CACHE = CACHE or os.path.join(data_dir(a.root), 'cache')
        try:
            bad = trace(list(csv.DictReader(open(a.facts))))
        except NoUserAgent as e:
            print(f'ERROR {e}', file=sys.stderr); return 2
        for b in bad:
            print('DEFECT', b)
        print(f'check: {len(bad)} defects')
        return 1 if bad else 0
    ap = argparse.ArgumentParser(prog='filings_facts.py')
    ap.add_argument('ticker'); ap.add_argument('cik', type=int)
    ap.add_argument('--universe', required=True)
    ap.add_argument('--concepts', default='')
    ap.add_argument('--member-re', default='')
    ap.add_argument('--since', default='2022-06-01')
    ap.add_argument('--root', default='.')
    ap.add_argument('--out')
    ap.add_argument('--list-members', action='store_true')
    ap.add_argument('--instant', action='store_true', help='keep instant (balance-sheet, cover) facts too; start is blank')
    a = ap.parse_args(argv)
    why = declared(a.ticker, a.cik, a.universe)
    if why:
        print(f'ERROR {why}', file=sys.stderr)
        return 2
    out_path = a.out or os.path.join(data_dir(a.root), f'{a.ticker}.csv')
    if not under_data(out_path, a.root):
        print(f'ERROR the output may live only under {data_dir(a.root)}: {out_path}', file=sys.stderr)
        return 2
    if CACHE is None or not OFFLINE:
        CACHE = os.path.join(data_dir(a.root), 'cache')
    try:
        if a.list_members:
            form, acc, filed, rep = [f for f in filings(a.cik, a.since) if f[0].startswith('10-Q')][-1]
            url, x = instance(a.cik, acc)
            seen = {}
            for c, (s, e, dims), v in parse(x):
                m = segment_of(dims)
                if m:
                    seen.setdefault(m, set()).add(c)
            print(url)
            for m, cs in sorted(seen.items()):
                print(m, '->', ', '.join(sorted(cs)))
            return 0
        concepts = set(c.strip() for c in a.concepts.split(',') if c.strip())
        mre = re.compile(a.member_re) if a.member_re else None
        out = collect(a.ticker, a.cik, concepts, mre, a.since, a.instant, warn=lambda m: print(m, file=sys.stderr))
    except NoUserAgent as e:
        print(f'ERROR {e}', file=sys.stderr)
        return 2
    except RuntimeError as e:                      # a fetch that failed, or offline with no cached response
        print(f'ERROR {e}', file=sys.stderr)
        return 1
    write_csv(out_path, out)
    print(f'{a.ticker}: {len(out)} facts -> {out_path}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
