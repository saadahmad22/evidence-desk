#!/usr/bin/env python3
"""Shared helpers for building a criteria set package from a publisher's own text (public TODO row 1; each builder script
imports this). Standard library plus scripts/verify_citations.py.

  cite(id, tier, url, quote, supports)   one citation entry; asserts the quote is VERIFIED verbatim in the page text the
                                         URL gives (fetched by scripts/verify_citations.py page_text), records its sha256
  manifest(sid, summary, edition, prefix) a manifest copied from aaoifi-ss21 with the set's id, edition and term prefix
  evalpy(sid, mutants, doc)              the package's evals/eval.py text (aaoifi-ss21's, with the set's mutant list)
  write(pkg, name, obj)                  json.dump with the package's formatting

Usage: python3 criteria/tools/common.py --selftest   (offline: a verbatim quote is accepted, an altered one refused)
"""
import json, re, sys, hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
_vc = {}
exec(open(ROOT / 'scripts/verify_citations.py').read().split('def read_pairs')[0], _vc)
page_text, verdict = _vc['page_text'], _vc['verdict']
_cache = {}


def text_of(url):
    if url not in _cache:
        t = page_text(url)
        assert t, f'not reached {url}'
        _cache[url] = (t, hashlib.sha256(t.encode()).hexdigest())
    return _cache[url]


def cite(cid, tier, url, quote, supports, on='2026-12-21', _text=None):
    t, h = _text or text_of(url)
    v = verdict(quote, t)[0]
    assert v == 'VERIFIED', (cid, v, quote)
    return {"id": cid, "tier": tier, "url": url, "quote": quote, "reference": url,
            "fetched": {"on": on, "sha256": h, "via": "scripts/verify_citations.py page_text (pdftotext)"}, "supports": supports}


def manifest(sid, summary, edition, prefix):
    m = json.load(open(ROOT / 'criteria/sets/aaoifi-ss21/0.1.0/manifest.json'))
    m['id'] = f'criteria.{sid}'; m['summary'] = summary
    m['criteria'].update(edition=edition, term_prefix=prefix)
    m['proof']['cmd'][2] = f'criteria/sets/{sid}/0.1.0/evals/eval.py'
    return m


def evalpy(sid, mutants, doc):
    s = open(ROOT / 'criteria/sets/aaoifi-ss21/0.1.0/evals/eval.py').read()
    head = f'#!/usr/bin/env python3\n"""{sid}@0.1.0\'s eval (design/modules.md §9 step 3): the package passes criteria/check_package.py, its render matches\nexpected_standard.md, and each mutant, a copy of the package with one value broken, is refused.\n{doc}\nRun from anywhere: python3 criteria/sets/{sid}/0.1.0/evals/eval.py   (exit 0 pass, 1 fail; no network)\n"""\n'
    body = s.split('"""\n', 1)[1]
    return head + re.sub(r'^MUTANTS = .*$', lambda _: 'MUTANTS = ' + json.dumps(mutants, ensure_ascii=False), body, flags=re.M)


def write(pkg, name, obj):
    (Path(pkg) / name).write_text(json.dumps(obj, indent=1, ensure_ascii=False) + '\n')


def selftest():
    text = ('x', hashlib.sha256(b'x').hexdigest())
    text = ('The ratio of debt to assets should be less than 33%.', 'h' * 64)
    c = cite('T-C1', 't', 'u', 'ratio of debt to assets should be less than 33%.', 's', _text=text)
    ok = c['quote'].endswith('33%.') and c['fetched']['sha256'] == 'h' * 64
    try:
        cite('T-C2', 't', 'u', 'ratio of debt to assets should be less than 30%.', 's', _text=text); ok = False
    except AssertionError:
        pass                                              # the altered quote is refused
    m = manifest('x-set', 's', 'e', 'XS')
    ok = ok and m['id'] == 'criteria.x-set' and m['criteria']['term_prefix'] == 'XS'
    e = evalpy('x-set', [['m', {'block': 'B1', 'do': 'drop-cites'}]], 'doc')
    ok = ok and '"drop-cites"' in e and e.count('MUTANTS =') == 1
    print('common selftest:', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__' and sys.argv[1:] == ['--selftest']:
    sys.exit(selftest())
