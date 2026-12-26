#!/usr/bin/env python3
"""The `new-info` PR kind's deterministic checks (DESIGN.md §5 "The new-info PR kind", row 11a-ii (a); §4.3 gates 1 and 7).
Standard library only. Run by /contribute at export (gate 1, against the fresh upstream clone) and by the maintainer (gate 7,
against the PR's base).

A new-info change corrects or adds a source to research central already holds. It is refused when it:
  (a) adds a company to a domain-level map (a JSON with a `companies` list): a company enters only with its map's registrant
      list, through the export schema (row 8 (b); §8.3 step 8), never through new-info;
  (b) adds a new domain-level map: that is an export through the export schema (step 8), not a correction;
  (c) carries a per-company record: a JSON object outside `findings/` keyed by one `company`, or any file under a
      `companies/` folder (row 8 (b): a company's facts leave a fork only as rows of a domain-level map);
  (d) drops a fact a map held instead of keeping it, dated and marked `superseded` (11a-ii (iii)(a)): a company row whose
      `facts` entry disappears;
  (e) gate 7: carries a citation that does not verify. Every `*citations*.json` the change adds or edits is re-fetched with
      verify_citations.py (or read offline with --pages), exit 0 required; a change to research with no citations file is
      refused (nothing was verified, so nothing passed).

Usage:  python3 scripts/new_info_check.py --base BASE_DIR --head HEAD_DIR [--pages INDEX.json] PATH ...
          PATH are the changed files, relative to the roots
        python3 scripts/new_info_check.py --selftest
Exit:   0 passes · 1 refused · 3 a citation UNREACHABLE (for a human; not passed)
"""
import json, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
RESEARCH = ('REFERENCE/', 'maps/', 'criteria/sets/', 'findings/')


def load(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def companies(j):
    cs = j.get('companies') if isinstance(j, dict) else None
    if not isinstance(cs, list):
        return None
    return {((c.get('key') or c.get('ticker')) if isinstance(c, dict) else c): c for c in cs}   # DomainMap/1 rows are keyed by ticker


def check(base, head, paths):
    """structural refusals (a)-(d), and the citation files gate 7 must verify"""
    base, head = Path(base), Path(head)
    bad, cites, research = [], [], False
    for rel in paths:
        rel = str(rel).lstrip('./')
        h, b = head / rel, base / rel
        research |= rel.startswith(RESEARCH)
        if 'citations' in Path(rel).name and rel.endswith('.json'):
            cites.append(h)
            cj = load(h)
            if isinstance(cj, dict) and ('company' in cj or 'companies' in cj):
                bad.append(f'(c) {rel}: a company record inside a citations file')
            continue
        if '/companies/' in f'/{rel}':
            bad.append(f'(c) {rel}: a per-company record never leaves a fork (row 8 (b))')
            continue
        hj = load(h) if rel.endswith('.json') and h.exists() else None
        bj = load(b) if rel.endswith('.json') and b.exists() else None
        if companies(bj) is not None and companies(hj) is None:
            bad.append(f'(d) {rel}: the change removes a map central holds')
            continue
        hc = companies(hj) if hj is not None else None
        if hc is not None:
            bc = companies(bj) if bj is not None else None
            if bc is None:
                bad.append(f'(b) {rel}: a new domain-level map is an export through the export schema (§8.3 step 8), not new-info')
                continue
            added = sorted(k for k in hc if k not in bc)
            if added:
                bad.append(f'(a) {rel}: adds {", ".join(map(str, added))} to a map; a company enters only with its registrant list')
            lost = sorted(str(k) for k in bc if k not in hc)
            if lost:
                bad.append(f'(d) {rel}: drops {", ".join(lost)} and its facts from a map')
            for k, row in bc.items():
                if k in hc and isinstance(row, dict) and isinstance(hc[k], dict):
                    old = {json.dumps(f, sort_keys=True) for f in row.get('facts') or []}
                    new = hc[k].get('facts') or []
                    kept = {json.dumps({x: y for x, y in f.items() if x not in ('superseded', 'superseded_by')},
                                       sort_keys=True) for f in new} | {json.dumps(f, sort_keys=True) for f in new}
                    gone = [f for f in old if f not in kept]
                    if gone:
                        bad.append(f'(d) {rel}: {k} drops a fact instead of keeping it, dated, marked superseded')
            continue
        if any(isinstance(x, dict) and 'company' in x for x in (hj if isinstance(hj, list) else [hj])) and not rel.startswith('findings/'):
            bad.append(f'(c) {rel}: a per-company record (one company\'s facts) never leaves a fork (row 8 (b))')
    if research and not cites:
        bad.append('(e) research changed with no citations file: nothing was verified, so nothing passed')
    return bad, cites


def verify(cites, pages=None, out=print):
    argv, sys.argv = sys.argv, sys.argv[:1]
    try:
        import verify_citations as vc
    finally:
        sys.argv = argv
    pairs = vc.read_pairs([str(c) for c in cites])
    return vc.run(pairs, vc.saved_pages(pages) if pages else vc.page_text, out)


def run(base, head, paths, pages=None, out=print):
    bad, cites = check(base, head, paths)
    for b in bad:
        out(f'REFUSED {b}')
    if bad:
        return 1
    rc = verify(cites, pages, out) if cites else 0
    if rc:
        out(f'REFUSED (e) a citation did not verify (verify_citations.py exit {rc})')
    return rc


def selftest():
    quiet = lambda *_: None
    ok = n = 0
    with tempfile.TemporaryDirectory() as td:
        base, head = Path(td) / 'base', Path(td) / 'head'
        url = 'https://filings.example.org/ex-co3/10-K-2099.htm'
        pad = ' This page is an invented filing for a test fixture; every figure on it is invented. ' * 8
        m = {"domain": "ex-domain-tools", "registrant_list": {"url": "https://registrants.example.org/ex-tools", "as_of": "2099-01-01"},
             "companies": [{"key": "EX-CO3", "facts": [{"field": "revenue.total", "value": 90, "url": url,
                                                        "quote": "Total revenue 90", "as_of": "2098-01-31"}]}]}
        for r in (base, head):
            (r / 'maps').mkdir(parents=True)
            (r / 'maps/ex-domain-tools.json').write_text(json.dumps(m))
        (Path(td) / 'p.html').write_text(f'<html><body>{pad}<p>Total revenue 100.</p><p>Total revenue 90.</p></body></html>')
        idx = Path(td) / 'index.json'
        idx.write_text(json.dumps({url: 'p.html'}))
        def setup(fn):
            for p in sorted(head.rglob('*'), reverse=True):
                p.unlink() if p.is_file() else p.rmdir()
            (head / 'maps').mkdir(parents=True)
            h = json.loads(json.dumps(m)); fn(h)
            (head / 'maps/ex-domain-tools.json').write_text(json.dumps(h))
            (head / 'maps/ex-citations.json').write_text(json.dumps({'citations': [
                {'id': 'E1', 'tier': 'filing', 'url': url, 'quote': 'Total revenue 100'}]}))
        newer = {"field": "revenue.total", "value": 100, "url": url, "quote": "Total revenue 100", "as_of": "2099-01-31"}
        def restated(h):
            h['companies'][0]['facts'][0]['superseded'] = '2099-01-31'
            h['companies'][0]['facts'].append(newer)
        P = ['maps/ex-domain-tools.json', 'maps/ex-citations.json']
        cases = [
            ('a fact restated from a newer filing, the old kept and marked superseded', restated, P, 0),
            ('a company added to a map (gate 1 and gate 7)', lambda h: (restated(h), h['companies'].append({"key": "EX-CO77"})), P, 1),
            ('a fact dropped instead of superseded', lambda h: h['companies'][0].update(facts=[newer]), P, 1),
        ]
        for label, fn, paths, want in cases:
            setup(fn)
            rc = run(base, head, paths, str(idx), quiet)
            n += 1; ok += rc == want
            print(f"  {'ok ' if rc == want else 'BAD'} {label} (exit {rc})")
        # the shipped map form (DomainMap/1, keyed by ticker): the same two refusals
        for label, fn, want in [
                ('a DomainMap/1 fact superseded and kept', lambda h: h['companies'][0]['facts'][0].update(superseded='2099-01-31'), 0),
                ('a company added to a DomainMap/1 map', lambda h: h['companies'].append({"ticker": "EX-CO77", "facts": []}), 1),
                ('a DomainMap/1 fact dropped', lambda h: h['companies'][0].update(facts=[]), 1)]:
            dm = {"schema": "DomainMap/1", "slug": "ex-domain-tools",
                  "companies": [{"ticker": "EX-CO3", "facts": [{"fact": "revenue was 90", "url": url, "quote": "Total revenue 90", "as_of": "2098-01-31"}]}]}
            setup(lambda h: None)
            (base / 'maps/ex-dm.json').write_text(json.dumps(dm))
            h = json.loads(json.dumps(dm)); fn(h)
            (head / 'maps/ex-dm.json').write_text(json.dumps(h))
            rc = run(base, head, ['maps/ex-dm.json', 'maps/ex-citations.json'], str(idx), quiet); n += 1; ok += rc == want
            print(f"  {'ok ' if rc == want else 'BAD'} {label} (exit {rc})")
        setup(restated)
        (head / 'companies').mkdir()
        (head / 'companies/EX-CO3.json').write_text(json.dumps({"company": "EX-CO3", "revenue": 100}))
        rc = run(base, head, P + ['companies/EX-CO3.json'], str(idx), quiet); n += 1; ok += rc == 1
        print(f"  {'ok ' if rc == 1 else 'BAD'} a per-company record carried in a new-info PR (gate 1 and gate 7) (exit {rc})")
        (head / 'REFERENCE').mkdir()
        (head / 'REFERENCE/ex-co3.json').write_text(json.dumps({"company": "EX-CO3", "facts": []}))
        rc = run(base, head, ['REFERENCE/ex-co3.json', 'maps/ex-citations.json'], str(idx), quiet); n += 1; ok += rc == 1
        print(f"  {'ok ' if rc == 1 else 'BAD'} a per-company record under another name (exit {rc})")
        setup(restated)
        (head / 'maps/ex-new.json').write_text(json.dumps({"companies": [{"key": "EX-CO3"}]}))
        rc = run(base, head, P + ['maps/ex-new.json'], str(idx), quiet); n += 1; ok += rc == 1
        print(f"  {'ok ' if rc == 1 else 'BAD'} a new domain map sent as new-info (exit {rc})")
        setup(restated)
        (head / 'maps/ex-citations.json').write_text(json.dumps({'citations': [
            {'id': 'E1', 'tier': 'filing', 'url': url, 'quote': 'Total revenue 110'}]}))
        rc = run(base, head, P, str(idx), quiet); n += 1; ok += rc == 1
        print(f"  {'ok ' if rc == 1 else 'BAD'} gate 7: a planted new-info PR whose citation does not verify (exit {rc})")
        setup(restated)
        rc = run(base, head, ['maps/ex-domain-tools.json'], str(idx), quiet); n += 1; ok += rc == 1
        print(f"  {'ok ' if rc == 1 else 'BAD'} research changed with no citations file (exit {rc})")
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    base = head = pages = None
    paths = []
    it = iter(argv)
    for a in it:
        if a == '--base': base = next(it, None)
        elif a == '--head': head = next(it, None)
        elif a == '--pages': pages = next(it, None)
        else: paths.append(a)
    if not (base and head and paths):
        print(__doc__.split('\n\n')[0]); return 2
    return run(base, head, paths, pages)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
