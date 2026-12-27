#!/usr/bin/env python3
"""input.filings-events: watch SEC EDGAR for each declared company's material filings and queue each one once (kind
`filings`). No model. Standard library only.

Usage:
  filings_events.py SINCE_ISO --universe U.json [--root R] [--queue PATH] [--once]
        checks every TICKER:CIK in U.json against SEC's company_tickers.json, then polls every 5 minutes; prints each new
        material filing once and appends it to the watch queue
  filings_events.py check --queue PATH --cache sec.json    every queued row equals its source submissions row
  filings_events.py --selftest                             offline, on fixtures/sec.json (invented EX- companies)
  filings_events.py --mutants                              each rule broken in a copy of this file: the selftest must fail
Exit: 0 · 1 a check failed · 2 usage error, or a refused queue path, or no SEC_USER_AGENT · 3 a CIK that does not match

U.json is the declared universe: {"universe": [{"ticker": "EX-EV1", "cik": 9000001}, ...]}. No company is named in code.

The rules:
  1. the CIK check first: every ticker's CIK must match SEC's company_tickers.json, or the watch exits 3 before polling (a
     company watched on a CIK it no longer files under is never read);
  2. every filing accepted since the last poll, not the newest 15;
  3. the material set: 8-K items 1.01 1.02 2.01 2.02 2.03 2.04 2.05 2.06 3.02 4.01 4.02 5.01 5.02; an 8.01 or 9.01 8-K
     carrying an EX-99 exhibit (a results release filed without Item 2.02); large-holder, resale and late filings; 10-Q and
     10-K. Form 4s and routine 8-Ks (5.07 alone, 7.01 alone, 8.01 with no EX-99) are not.

SEC asks every automated client for a User-Agent naming the requester and a contact address. This module ships none: set
SEC_USER_AGENT or it refuses to fetch (`export SEC_USER_AGENT='<your name or organisation> <your contact email>'`, which you type yourself, before you start an agent).

THE WATCH QUEUE (default <root>/data/input.filings-events/watch_queue.tsv): one tab-separated row per filing, append-only,
keyed on the accession, so a filing is queued once across restarts. Each row carries `src`, the submissions row it was read
from (`CIK<cik>:recent[<i>]`), so `check` can trace it. The queue may live only under <root>/data/input.filings-events/:
it is runtime data, and the module writes nothing else, no ledger row and no verdict.
"""
import gzip, json, os, re, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.request

MODULE, KIND = 'input.filings-events', 'filings'
HERE = os.path.dirname(os.path.abspath(__file__))
FIXTURE = os.path.join(HERE, '..', 'fixtures', 'sec.json')
UNIVERSE = os.path.join(HERE, '..', 'fixtures', 'universe.json')
QUEUE_COLS = ['queued_at', 'ticker', 'cik', 'form', 'accepted', 'accn', 'why', 'doc', 'url', 'src', 'status']
UA_ENV = 'SEC_USER_AGENT'
POLL_S = 300

MATERIAL_ITEMS = {'1.01', '1.02', '2.01', '2.03', '2.04', '3.02', '2.05', '2.06', '4.01', '4.02', '5.01', '5.02', '2.02'}
RELEASE_ITEMS = {'8.01', '9.01'}
EIGHT_K = {'8-K', '8-K/A'}
PERIODIC = {'10-Q', '10-K', '10-Q/A', '10-K/A'}
OWNER_FORMS = {'SC 13D', 'SC 13D/A', 'SC 13G', 'SC 13G/A', 'SCHEDULE 13D', 'SCHEDULE 13D/A', 'SCHEDULE 13G',
               'SCHEDULE 13G/A', '144', '144/A', 'S-3', 'S-3/A', 'S-3ASR', '424B7', 'NT 10-K', 'NT 10-Q'}

_FX = None                                    # the selftest's recorded responses, keyed by URL
_last = [0.0]


class CIKMismatch(Exception):
    pass


class NoUserAgent(Exception):
    pass


def user_agent():
    ua = os.environ.get(UA_ENV, '').strip()
    if not ua:
        raise NoUserAgent(f'{UA_ENV} is not set: SEC asks for a User-Agent naming you and a contact address; none is shipped')
    return ua


def get(url, as_json=True):
    if _FX is not None:
        if url not in _FX:
            raise RuntimeError(f'offline: no fixture for {url}')
        return _FX[url]
    ua = user_agent()
    body = None
    for attempt in range(4):
        wait = 0.2 - (time.time() - _last[0])            # about 5 requests a second, under SEC's 10
        if wait > 0:
            time.sleep(wait)
        _last[0] = time.time()
        try:
            req = urllib.request.Request(url, headers={'User-Agent': ua, 'Accept-Encoding': 'gzip'})
            with urllib.request.urlopen(req, timeout=30) as r:
                raw = r.read()
                body = gzip.decompress(raw) if r.headers.get('Content-Encoding') == 'gzip' else raw
            break
        except (urllib.error.URLError, OSError):
            time.sleep(1.5 * (attempt + 1))
    if body is None:
        raise RuntimeError(f'fetch failed: {url}')
    return json.loads(body) if as_json else body.decode('utf-8', 'replace')


# ---------- sources ----------
def load_universe(path):
    d = json.load(open(path, encoding='utf-8'))
    return [(u['ticker'], int(u['cik'])) for u in d['universe']]


def ticker_map():
    d = get('https://www.sec.gov/files/company_tickers.json')
    return {v['ticker'].upper(): int(v['cik_str']) for v in d.values()}


def cik_check(ticker, cik, tmap):
    want = tmap.get(ticker.upper())
    if want != int(cik):
        raise CIKMismatch(f'{ticker}: CIK {int(cik)} does not match company_tickers.json ({want})')


def check_all(names, tmap):
    bad = []
    for t, cik in names:
        try:
            cik_check(t, cik, tmap)
        except CIKMismatch as e:
            bad.append(str(e))
    return bad


def submissions(cik):
    """The `recent` block, newest first (a 5-minute poll never reaches the older pages); each row names its source index."""
    b = get(f'https://data.sec.gov/submissions/CIK{int(cik):010d}.json')['filings']['recent']
    n = len(b.get('form', []))
    rows = [{'form': b['form'][i], 'filed': b['filingDate'][i], 'accepted': b.get('acceptanceDateTime', [''] * n)[i],
             'accn': b['accessionNumber'][i], 'items': b.get('items', [''] * n)[i] or '',
             'doc': b.get('primaryDocument', [''] * n)[i] or '', 'src': f'CIK{int(cik)}:recent[{i}]'} for i in range(n)]
    return sorted(rows, key=lambda r: (r['accepted'] or r['filed'], r['accn']), reverse=True)


def exhibit_types(cik, accn):
    nodash = accn.replace('-', '')
    html = get(f'https://www.sec.gov/Archives/edgar/data/{int(cik)}/{nodash}/{accn}-index.htm', as_json=False)
    return sorted(set(re.findall(r'<td[^>]*>\s*(EX-[0-9A-Z.]+)\s*</td>', html, re.I)))


# ---------- the reading rules ----------
def items_of(row):
    return {x.strip() for x in row['items'].split(',') if x.strip()}


def classify(row, cik):
    """Why a filing is material, or None (Form 4 and routine 8-Ks: 5.07 alone, 7.01 alone, 8.01 with no EX-99)."""
    form = row['form']
    if form in PERIODIC:
        return form
    if form in EIGHT_K:
        its = items_of(row)
        hit = its & MATERIAL_ITEMS
        if hit:
            return 'items ' + ','.join(sorted(hit))
        if its & RELEASE_ITEMS:
            ex = [e for e in exhibit_types(cik, row['accn']) if e.upper().startswith('EX-99')]
            if ex:
                return 'release without 2.02 (items ' + ','.join(sorted(its)) + '; ' + ','.join(ex) + ')'
        return None
    if form in OWNER_FORMS:
        return ('holder ' if '13' in form else 'late ' if form.startswith('NT ') else 'resale ') + form
    return None


def poll(names, last, seen):
    """One pass: every filing accepted at or after `last` and not yet seen, classified. Returns queue rows."""
    hits = []
    for t, cik in names:
        for r in submissions(cik):
            if r['accepted'] < last or r['accn'] in seen:
                continue
            why = classify(r, cik)
            if why:
                seen.add(r['accn'])
                url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{r['accn'].replace('-', '')}/{r['doc']}"
                hits.append({'ticker': t, 'cik': str(int(cik)), 'form': r['form'], 'accepted': r['accepted'],
                             'accn': r['accn'], 'why': why, 'doc': r['doc'], 'url': url, 'src': r['src'], 'status': 'OPEN'})
    return hits


def trace(hits, fx):
    """Every queued value equals its source submissions row (the kind's script mutants: invented-number, wrong-row)."""
    bad = []
    for h in hits:
        m = re.fullmatch(r'CIK(\d+):recent\[(\d+)\]', h.get('src', ''))
        if not m:
            bad.append(f"{h.get('accn')}: no source row"); continue
        b = fx.get(f'https://data.sec.gov/submissions/CIK{int(m.group(1)):010d}.json', {}).get('filings', {}).get('recent', {})
        i = int(m.group(2))
        if i >= len(b.get('form', [])) or str(int(m.group(1))) != str(h['cik']):
            bad.append(f"{h['accn']}: source row {h['src']} does not exist"); continue
        if b['accessionNumber'][i] != h['accn'] or b['form'][i] != h['form'] or b['primaryDocument'][i] != h['doc']:
            bad.append(f"{h['accn']}: wrong row (source {h['src']} is {b['accessionNumber'][i]})")
        elif b['acceptanceDateTime'][i] != h['accepted']:
            bad.append(f"{h['accn']}: invented number (accepted {h['accepted']}, source {b['acceptanceDateTime'][i]})")
    return bad


# ---------- the watch queue ----------
def queue_dir(root):
    return os.path.join(os.path.abspath(root), 'data', MODULE)


def queue_ok(path, root):
    rel = os.path.relpath(os.path.abspath(path), queue_dir(root))
    return not rel.startswith('..') and rel != '.' and not os.path.isabs(rel)


def read_queue(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding='utf-8') as fh:
        lines = fh.read().splitlines()
    head = lines[0].split('\t') if lines else QUEUE_COLS
    return [dict(zip(head, l.split('\t'))) for l in lines[1:] if l.strip()]


def queued(path):
    return {r['accn'] for r in read_queue(path)}


def enqueue(path, hits, now):
    """Append the rows whose accession is not already queued; returns the rows written."""
    have = queued(path)
    new = [h for h in hits if h['accn'] not in have]
    if not new:
        return []
    head = not os.path.exists(path)
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, 'a', encoding='utf-8') as fh:
        if head:
            fh.write('\t'.join(QUEUE_COLS) + '\n')
        for h in new:
            have.add(h['accn'])
            fh.write('\t'.join(str(dict(h, queued_at=now).get(c, '')).replace('\t', ' ') for c in QUEUE_COLS) + '\n')
    return new


def watch(since, names, root, queue=None, once=False):
    queue = queue or os.path.join(queue_dir(root), 'watch_queue.tsv')
    if not queue_ok(queue, root):
        print(f'ERROR the watch queue may live only under {queue_dir(root)}: {queue}', file=sys.stderr)
        return 2
    try:
        bad = check_all(names, ticker_map())
    except NoUserAgent as e:
        print(f'ERROR {e}', file=sys.stderr)
        return 2
    if bad:
        print('ERROR ' + '\nERROR '.join(bad), file=sys.stderr)
        return 3
    seen, last = queued(queue), since
    while True:
        now = time.strftime('%Y-%m-%dT%H:%M:%S.000Z', time.gmtime())
        for h in enqueue(queue, poll(names, last, seen), now):
            print(f"{h['ticker']} cik={h['cik']} {h['form']} {h['accepted']} accn={h['accn']} {h['why']} doc={h['doc']}",
                  flush=True)
        last = now
        if once:
            return 0
        time.sleep(POLL_S)


# ---------- selftest ----------
def selftest():
    global _FX
    fx = json.load(open(FIXTURE, encoding='utf-8'))
    _FX = fx
    uni = dict(load_universe(UNIVERSE))
    tmap = ticker_map()
    fails = []

    def check(name, ok):
        print(('ok   ' if ok else 'FAIL ') + name)
        if not ok:
            fails.append(name)

    def safe(r, cik):
        try:
            return classify(r, cik) or ''
        except RuntimeError as e:            # a lookup the rule should not have needed (no fixture): a failed check, not a crash
            return f'ERROR {e}'

    check('the CIK check stops EX-EV3:9000033 (a CIK it no longer files under) before any poll',
          bool(check_all([('EX-EV3', 9000033)], tmap)))
    check('the CIK check passes the declared universe', not check_all(list(uni.items()), tmap))
    for t, day, what in (('EX-EV1', '2026-07-09', '1.01'), ('EX-EV1', '2026-09-10', '5.02'), ('EX-EV2', '2026-09-08', '2.05'),
                         ('EX-EV2', '2026-09-30', '2.06')):
        hit = [r for r in submissions(uni[t]) if r['filed'] == day and r['form'] == '8-K']
        check(f'{t} {day} 8-K Item {what} is material', any(what in safe(r, uni[t]) for r in hit))
    rel = [r for r in submissions(uni['EX-EV3']) if r['form'] == '8-K' and items_of(r) <= {'9.01'} and r['filed'] >= '2026-10-20']
    check('EX-EV3 release (8-K 9.01 only, EX-99.1) is material', bool(rel) and all(
        'release without 2.02' in (safe(r, uni['EX-EV3'])) for r in rel))
    e801 = [r for r in submissions(uni['EX-EV3']) if r['form'] == '8-K' and items_of(r) == {'8.01'}]
    check('an 8.01 8-K with no EX-99 is routine', bool(e801) and all(safe(r, uni['EX-EV3']) == '' for r in e801))
    check('a 10-Q is material', classify({'form': '10-Q', 'items': '', 'accn': 'x'}, 0) == '10-Q')
    check('a 5.07-only 8-K is routine', classify({'form': '8-K', 'items': '5.07', 'accn': 'x'}, 0) is None)
    check('a Form 4 is not material', classify({'form': '4', 'items': '', 'accn': 'x'}, 0) is None)
    # every filing since the last poll, not the newest 15: EX-EV1 filed 45 Form 4s after its 07-09 8-K
    hits = poll([('EX-EV1', uni['EX-EV1'])], '2026-07-01T00:00:00.000Z', set())
    check('a poll since 07-01 reaches EX-EV1 8-K 1.01 (filed 07-09) behind 45 newer filings',
          any(h['accn'] == '0009000001-26-000002' and '1.01' in h['why'] for h in hits))
    check('every polled row traces to its source submissions row', bool(hits) and trace(hits, fx) == [])
    if hits:
        bad = [dict(hits[0], accepted='2026-01-01T00:00:00.000Z'), dict(hits[1 % len(hits)], src=hits[0]['src'])]
        d = trace(bad, fx)
        check('the trace refuses an invented time and a row read from another source row',
              any('invented number' in x for x in d) and any('wrong row' in x for x in d))
    with tempfile.TemporaryDirectory() as root:
        q = os.path.join(queue_dir(root), 'watch_queue.tsv')
        first = enqueue(q, hits, 'T1')
        again = enqueue(q, poll([('EX-EV1', uni['EX-EV1'])], '2026-07-01T00:00:00.000Z', set()), 'T2')
        rows = open(q, encoding='utf-8').read().splitlines()
        check('the queue gets one row per filing, with a header', len(rows) == len(first) + 1 and len(first) == len(hits) > 0)
        check('a restart queues nothing twice (keyed on the accession)', again == [] and len(queued(q)) == len(first))
        check('a queued row is OPEN and carries its document URL',
              all(r['status'] == 'OPEN' and r['url'].startswith('https://www.sec.gov/Archives/') for r in read_queue(q)))
        check('the queue read back traces to its source rows', trace(read_queue(q), fx) == [])
        check('the queue is refused outside data/input.filings-events/ (LEDGER/)',
              not queue_ok(os.path.join(root, 'LEDGER', 'watchlist.md'), root))
        check('the queue is refused at the root', not queue_ok(os.path.join(root, 'watch_queue.tsv'), root))
        check('the default queue is allowed', queue_ok(q, root))
    _FX = None
    calls, real = [], urllib.request.urlopen
    def no_net(*a, **k):
        calls.append(a)
        raise OSError('the selftest makes no request')
    old = os.environ.pop(UA_ENV, None)
    urllib.request.urlopen = no_net
    try:
        try:
            get('https://www.sec.gov/files/company_tickers.json')
            refused = False
        except NoUserAgent:
            refused = True
        except RuntimeError:
            refused = False
    finally:
        urllib.request.urlopen = real
        if old is not None:
            os.environ[UA_ENV] = old
    check(f'with no {UA_ENV} a fetch is refused before any request (no default User-Agent)', refused and not calls)
    _FX = None
    print(f'selftest: {len(fails)} failed')
    return 1 if fails else 0


MUTANTS = {
    'invented-number (the accepted time replaced by the poll time)':
        ("'accepted': r['accepted'],\n                             'accn'",
         "'accepted': last,\n                             'accn'"),
    'wrong-row (the source index off by one)':
        ("'src': f'CIK{int(cik)}:recent[{i}]'} for i in range(n)]", "'src': f'CIK{int(cik)}:recent[{i + 1}]'} for i in range(n)]"),
    'Item 2.02 only (misses 1.01, 2.05, 2.06, 5.02)':
        ("MATERIAL_ITEMS = {'1.01', '1.02', '2.01', '2.03', '2.04', '3.02', '2.05', '2.06', '4.01', '4.02', '5.01', '5.02', '2.02'}\n",
         "MATERIAL_ITEMS = {'2.02'}\n"),
    'no release without 2.02 (misses an 8-K tagged 9.01 only)':
        ("        if its & RELEASE_ITEMS:\n", "        if False:\n"),
    'no CIK check (a company watched on a CIK it no longer files under)':
        ("    if want != int(cik):\n", "    if False:\n"),
    'the newest 15 filings only':
        ("        for r in submissions(cik):\n", "        for r in submissions(cik)[:15]:\n"),
    'periodic reports dropped (a 10-Q not queued)':
        ("    if form in PERIODIC:\n        return form\n", ""),
    'the queue not keyed on the accession (a restart queues a filing twice)':
        ("    new = [h for h in hits if h['accn'] not in have]\n", "    new = list(hits)\n"),
    'the queue allowed outside data/<module-id>/':
        ("    return not rel.startswith('..') and rel != '.' and not os.path.isabs(rel)\n", "    return True\n"),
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
            shutil.copytree(os.path.join(HERE, '..', 'fixtures'), os.path.join(d, 'fixtures'))
            p = os.path.join(d, 'src', 'filings_events.py')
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
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return run_mutants()
    opts, pos, it = {}, [], iter(argv)
    for x in it:
        if x == '--once':
            opts['once'] = True
        elif x in ('--universe', '--root', '--queue', '--cache'):
            opts[x[2:]] = next(it, None)
        else:
            pos.append(x)
    if pos[:1] == ['check']:
        if not (opts.get('queue') and opts.get('cache')):
            print(__doc__.split('\n\n')[1]); return 2
        bad = trace(read_queue(opts['queue']), json.load(open(opts['cache'], encoding='utf-8')))
        for b in bad:
            print('DEFECT', b)
        print(f'check: {len(bad)} defects')
        return 1 if bad else 0
    if len(pos) != 1 or not opts.get('universe'):
        print(__doc__.split('\n\n')[1]); return 2
    return watch(pos[0], load_universe(opts['universe']), opts.get('root') or '.', opts.get('queue'), opts.get('once', False))


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
