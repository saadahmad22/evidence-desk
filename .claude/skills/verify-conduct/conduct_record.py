#!/usr/bin/env python3
"""conduct_record.py: the deterministic gate on a /verify-conduct record (record `conduct-record/1`).

A record says, for every account the fork's broker config names, whether share lending, interest-bearing cash and margin
are off, each with the page it was read on and a verbatim quote from that page, else a typed gap from PROMPTS/_CORE.md
§B3's registry with what was searched. This script never reads a broker page itself: it checks the record against the
config and against the page texts the session saved while it read them.

Usage:
  python3 conduct_record.py check RECORD.json [--config CONFIG.json] [--pages DIR] [--root DIR]
  python3 conduct_record.py --selftest
The config defaults to <root>/data/setup.verify-conduct/brokers.json and the pages to the record's own `pages` field,
both resolved from --root (default: the current directory). DIR/index.json maps each URL read to its saved text file.
Exit: 0 the record passes (selftest: every good case passes and every broken one is refused) · 1 refused · 2 usage.
Standard library only.
"""
import json, re, sys, tempfile
from pathlib import Path
from urllib.parse import urlsplit

FEATURES = ('share_lending', 'interest_cash', 'margin')
BASES = ('ineligible', 'eligible-off', 'not-offered', 'disabled')   # why a feature is off; "ineligible" is not "declined"
GAPS = ('NOTOOL', 'NOCOVER', 'NOTFOUND', 'CONFLICT', 'PAYWALL')     # _CORE.md §B3's registry
GAP_RE = re.compile(r'^N/A·(' + '|'.join(GAPS) + r')\b')
MIN_QUOTE = 12
DATA = 'data/setup.verify-conduct'


def ws(s):
    return re.sub(r'\s+', ' ', s or '').strip().lower()


def host(u):
    h = (urlsplit(u or '').hostname or '').lower()
    return h[4:] if h.startswith('www.') else h


def check(rec, cfg, pages_dir):
    """Every refusal, as a list of strings. Empty means the record passes."""
    out = []
    if not isinstance(rec, dict) or rec.get('record') != 'conduct-record/1':
        return ['record: not a conduct-record/1 object']
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', str(rec.get('date', ''))):
        out.append('date: not YYYY-MM-DD')
    brokers = {b['id']: b for b in (cfg or {}).get('brokers', []) if isinstance(b, dict) and b.get('id')}
    if not brokers:
        return out + ['config: no brokers (copy brokers.example.json to the fork\'s data/setup.verify-conduct/brokers.json)']
    index = {}
    if pages_dir and (Path(pages_dir) / 'index.json').is_file():
        index = json.load(open(Path(pages_dir) / 'index.json'))
    want = {(b, a) for b, spec in brokers.items() for a in spec.get('accounts', [])}
    seen, on = set(), set()
    for i, row in enumerate(rec.get('accounts') or []):
        key = (row.get('broker'), row.get('account'))
        where = f'{key[0]}:{key[1]}'
        if key not in want:
            out.append(f'{where}: not an account in the config')
            continue
        if key in seen:
            out.append(f'{where}: recorded twice')
        seen.add(key)
        hosts = {h.lower() for h in brokers[key[0]].get('hosts', [])}
        for f in FEATURES:
            c = row.get(f)
            if not isinstance(c, dict):
                out.append(f'{where}: {f} missing')
                continue
            st = str(c.get('status', ''))
            if st in ('on', 'off'):
                if st == 'on':
                    on.add(f'{where}:{f}')
                if st == 'off' and c.get('basis') not in BASES:
                    out.append(f'{where}: {f} is off with no basis among {BASES} (off because ineligible is not off because declined)')
                url, q = c.get('url', ''), c.get('quote', '')
                if host(url) not in hosts:
                    out.append(f'{where}: {f} read on {host(url) or "no page"}, not a host the config names for {key[0]}')
                if len(ws(q)) < MIN_QUOTE:
                    out.append(f'{where}: {f} has no verbatim quote (at least {MIN_QUOTE} characters)')
                elif pages_dir is not None:
                    fn = index.get(url)
                    if not fn or not (Path(pages_dir) / fn).is_file():
                        out.append(f'{where}: {f} cites {url}, which no saved page holds')
                    elif ws(q) not in ws((Path(pages_dir) / fn).read_text()):
                        out.append(f'{where}: {f} quote is not on the saved page {fn}: {q[:60]!r}')
            elif GAP_RE.match(st):
                if len(ws(GAP_RE.sub('', st))) < 10 or not c.get('searched'):
                    out.append(f'{where}: {f} gap {st[:20]!r} does not say what was searched (text and a searched list)')
            else:
                out.append(f'{where}: {f} status {st[:30]!r} is neither on, off nor a typed gap from §B3 ({", ".join(GAPS)})')
    for b, a in sorted(want - seen):
        out.append(f'{b}:{a}: not recorded (every configured account, every feature)')
    said = set(rec.get('on') or [])
    if said != on:
        out.append(f'on: lists {sorted(said)}, the features recorded on are {sorted(on)}')
    return out


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] != ['check'] or len(argv) < 2:
        print(__doc__)
        return 2
    opt = lambda k: argv[argv.index(k) + 1] if k in argv else None
    root = Path(opt('--root') or '.')
    rp = Path(argv[1])
    rec = json.load(open(rp))
    cfg = json.load(open(opt('--config') or root / DATA / 'brokers.json'))
    pages = opt('--pages') or (root / rec['pages'] if rec.get('pages') else None)
    errs = check(rec, cfg, pages)
    for e in errs:
        print('REFUSED ' + e)
    print(f"{'PASS' if not errs else 'FAIL'}: {rp} ({len(rec.get('accounts') or [])} accounts, {len(errs)} refusals)")
    return 0 if not errs else 1


# ------------------------------------------------------------------------------------------------- self-test
CFG = {'config': 'conduct-brokers/1', 'brokers': [
    {'id': 'exbroker-a', 'name': 'EX Broker A', 'hosts': ['broker-a.example'], 'accounts': ['EX-ACCT-1'],
     'start': {f: 'https://broker-a.example/' + f for f in FEATURES}}]}
PAGE = ('Share lending program. Status: Off. You are not eligible yet.\nCash program: Disabled. No interest is paid.\n'
        'Account type: Cash account. Margin is not enabled.')


def good():
    u = 'https://broker-a.example/settings'
    return {'record': 'conduct-record/1', 'date': '2099-01-01', 'pages': 'pages', 'on': [], 'accounts': [
        {'broker': 'exbroker-a', 'account': 'EX-ACCT-1',
         'share_lending': {'status': 'off', 'basis': 'ineligible', 'url': u, 'quote': 'Status: Off. You are not eligible yet.'},
         'interest_cash': {'status': 'off', 'basis': 'disabled', 'url': u, 'quote': 'Cash program: Disabled.'},
         'margin': {'status': 'N/A·PAYWALL a challenge page, not reached', 'searched': ['https://broker-a.example/margin']}}]}


def selftest():
    def edit(f):
        def g():
            r = good(); f(r); return r
        return g
    a = lambda r: r['accounts'][0]
    cases = [('a good record passes', good, True),
             ('an "on" feature listed in on passes', edit(lambda r: (a(r)['interest_cash'].update(status='on'), r['on'].append('exbroker-a:EX-ACCT-1:interest_cash'))), True),
             ('a feature left out', edit(lambda r: a(r).pop('margin')), False),
             ('a configured account left out', edit(lambda r: r['accounts'].clear()), False),
             ('a paraphrased quote (not on the saved page)', edit(lambda r: a(r)['share_lending'].update(quote='Lending is switched off for this account.')), False),
             ('a page that was never saved', edit(lambda r: a(r)['share_lending'].update(url='https://broker-a.example/lending')), False),
             ('a page on another host', edit(lambda r: a(r)['share_lending'].update(url='https://elsewhere.example/settings')), False),
             ('off with no basis', edit(lambda r: a(r)['interest_cash'].pop('basis')), False),
             ('a gap code outside the registry', edit(lambda r: a(r)['margin'].update(status='N/A·UNCLEAR could not tell')), False),
             ('a gap that says nothing of the search', edit(lambda r: a(r)['margin'].pop('searched')), False),
             ('"off" assumed with no quote', edit(lambda r: a(r)['margin'].update(status='off', basis='disabled')), False),
             ('an on feature missing from on', edit(lambda r: a(r)['interest_cash'].update(status='on')), False),
             ('an unknown status word', edit(lambda r: a(r)['margin'].update(status='probably off')), False)]
    bad = 0
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / 'p1.txt').write_text(PAGE)
        json.dump({'https://broker-a.example/settings': 'p1.txt'}, open(Path(td) / 'index.json', 'w'))
        for lab, mk, ok in cases:
            errs = check(mk(), CFG, td)
            hit = (not errs) == ok
            bad += not hit
            print(f"  {'ok ' if hit else 'BAD'} {lab}: {'passes' if not errs else errs[0][:90]}")
    print(f'selftest: {len(cases) - bad}/{len(cases)} cases as expected')
    return 0 if not bad else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
