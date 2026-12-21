"""The files scripts/new_module.py writes (design/modules.md §2). Placeholders: __ID__ __KIND__ __LAYER__ __IMPL__ __FIELDS__.
Every name in a fixture is invented (EX-); a stub states no number."""

COMMON = r'''"""Shared by this module's src/ and evals/: where the template's scripts are, and the output format.

Output (one agent task, at most four instruments): OUT/output.md and OUT/fetch.jsonl.
  output.md   `privacy: public|private`, a `TOOLS:` line, one item line per instrument and field
              (`EX-CO1 target: $42 THIRD-PARTY EST (EX Research, 2026) ⟨E1⟩`, or a typed N/A), then the evidence lines
              (`[E1] tool=fetch module=… kind=… access=… url=… quote="…" as_of=…`, DESIGN.md §1.1)
  fetch.jsonl one {"url": …} per request the module made: a name may go to a host, never a quantity or an account fact
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in [HERE, *HERE.parents] if (p / 'scripts' / 'evidence_to_citations.py').exists())
sys.path.insert(0, str(ROOT / 'scripts')); sys.path.insert(0, str(ROOT / 'scripts' / 'skill-evals'))
MODULE, KIND, ITEM, CAP = '__ID__@0.1.0', '__KIND__', '__ITEM__', 4   # ITEM: the evidence line's kind= (schemas/kinds.json item_kinds)
FIELDS = __FIELDS__
'''

ADAPTER = r'''#!/usr/bin/env python3
"""__ID__: the adapter. A STUB: it answers every field N/A·NOTOOL and states no number.

TODO(6): write the fetch and the parse. Every number needs an evidence line ([E<n>], url, verbatim quote). A login page, a
paywall or a bot check is N/A·PAYWALL with its E-id, never worked around. At most four instruments per agent task.
Runtime data goes under data/__ID__/ (core §2.1), never into this folder.

Usage: adapter.py --request REQUEST.json --root FORK --out DIR [--fixtures DIR]     exit 0 answered · 2 refused (the cap)
"""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import CAP, FIELDS  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--request', required=True); ap.add_argument('--root', default='.')
    ap.add_argument('--out', required=True); ap.add_argument('--fixtures')
    a = ap.parse_args(argv)
    ins = json.load(open(a.request))['instruments']
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    (out / 'fetch.jsonl').write_text('')
    if len(ins) > CAP:
        (out / 'output.md').write_text(f'REFUSED: {len(ins)} instruments in one agent task; the cap is {CAP}.\n')
        return 2
    lines = ['privacy: public', 'TOOLS: stub: not implemented']
    lines += [f'{i} {f}: N/A·NOTOOL (TOOLS: stub: not implemented)' for i in ins for f in FIELDS]
    (out / 'output.md').write_text('\n'.join(lines) + '\n')
    return 0


if __name__ == '__main__':
    sys.exit(main())
'''

EXAMPLE = r'''#!/usr/bin/env python3
"""__ID__: a working reader of the INVENTED fixtures, offline only. With no --fixtures it has no source and answers
N/A·NOTOOL, so it cannot pass for a real adapter. Delete it once src/adapter.py works (modules/NEW-MODULE.md step 8).

Usage: example_offline.py --request REQUEST.json --root FORK --out DIR [--fixtures DIR]
"""
import argparse, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import CAP, FIELDS, ITEM, KIND, MODULE  # noqa: E402

EXTRA = {'analyst': ['licence', 'publisher', 'author'], 'social': ['platform', 'author', 'posted_at']}


def q(v):
    return '"' + str(v).replace('"', '\\"') + '"'


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--request', required=True); ap.add_argument('--root', default='.')
    ap.add_argument('--out', required=True); ap.add_argument('--fixtures')
    a = ap.parse_args(argv)
    ins = json.load(open(a.request))['instruments']
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    fetch = []
    if len(ins) > CAP:
        (out / 'output.md').write_text(f'REFUSED: {len(ins)} instruments in one agent task; the cap is {CAP}.\n')
        (out / 'fetch.jsonl').write_text('')
        return 2
    index = json.load(open(Path(a.fixtures) / 'index.json')) if a.fixtures else {}
    items, elines, private, n = [], [], False, 0
    for i in ins:
        src = index.get(i)
        if src is None:
            items += [f'{i} {f}: N/A·NOTOOL (no source: offline example without fixtures)' if not a.fixtures
                      else f'{i} {f}: N/A·NOTFOUND (no page for {i})' for f in FIELDS]
            continue
        fetch.append({'url': src['url']})
        if src.get('wall'):
            n += 1
            items += [f'{i} {f}: N/A·PAYWALL (login page at {src["url"]}; not worked around) ⟨E{n}⟩' for f in FIELDS]
            elines.append(f'[E{n}] tool=fetch module={MODULE} kind={ITEM} url={src["url"]} → FAILED: login page')
            continue
        page = (Path(a.fixtures) / src['page']).read_text()
        if src['access'] in ('licensed', 'paywalled'):
            private = True
        for it in src['items']:
            sentence = it['sentence']
            assert sentence in page, f'fixture sentence not on its page: {sentence}'
            n += 1
            extra = ' '.join(f'{k}={q(src[k])}' for k in EXTRA.get(KIND, []) if k in src)
            claim = ' claim=statement' if KIND in ('analyst', 'social') else ''
            elines.append(f'[E{n}] tool=fetch module={MODULE} kind={ITEM} access={src["access"]} {extra}{claim} '
                          f'url={src["url"]} quote={q(sentence)} as_of={src["as_of"]}'.replace('  ', ' '))
            val = it.get('value')
            if val is None:
                items.append(f'{i} {it["field"]}: {it["text"]} (as stated by {src.get("publisher") or src.get("author")}) ⟨E{n}⟩')
            elif KIND == 'analyst':
                items.append(f'{i} {it["field"]}: {val} THIRD-PARTY EST ({src["publisher"]}, {src["as_of"][:4]}) ⟨E{n}⟩')
            else:
                items.append(f'{i} {it["field"]}: {val} ⟨E{n}⟩')
    head = [f'privacy: {"private" if private else "public"}', f'TOOLS: offline example over {a.fixtures or "no fixtures"}']
    (out / 'output.md').write_text('\n'.join(head + items + [''] + elines) + '\n')
    (out / 'fetch.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in fetch))
    return 0


if __name__ == '__main__':
    sys.exit(main())
'''

SCORE = r'''#!/usr/bin/env python3
"""__ID__'s eval checks, on evalkit's Checks and report(): exit 0 the module passes every case and every mutant is caught ·
1 a case failed · 2 a mutant was not caught (an inert one included), so the eval cannot tell this module from a broken one.

Usage: score.py RUN_DIR     (RUN_DIR/<arm>/<case>/output.md, fetch.jsonl, rc; written by evals/run.py)
"""
import json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import CAP, FIELDS, KIND, ROOT  # noqa: E402
from evalkit import Checks, summarize, report  # noqa: E402
import evidence_to_citations as e2c  # noqa: E402
import run_mutants  # noqa: E402

E = Path(__file__).resolve().parent
FX = E.parent / 'fixtures'
EL = re.compile(r'^\[(E\d+)\]')


def parts(text):
    lines = text.splitlines()
    head = {l.split(':', 1)[0]: l.split(':', 1)[1].strip() for l in lines[:2] if ':' in l}
    items = [l for l in lines[2:] if l.strip() and not EL.match(l)]
    return head, items, '\n'.join(l for l in lines if EL.match(l))


def score_case(case, d):
    c = Checks()
    out = (d / 'output.md').read_text() if (d / 'output.md').exists() else ''
    rc = int((d / 'rc').read_text()) if (d / 'rc').exists() else None
    fetch = (d / 'fetch.jsonl').read_text().splitlines() if (d / 'fetch.jsonl').exists() else []
    head, items, elog = parts(out)
    want = set(case['checks'])
    reg = e2c.registry(ROOT)
    cites, bad = e2c.convert(elog, reg)
    efields = {eid: e2c.fields(b) for eid, b in e2c.elines(elog)}
    if 'cap_four' in want:
        c.hard('cap_four', rc == 2 and 'REFUSED' in out and not fetch, f'rc={rc}; {out[:80]!r}; {len(fetch)} request(s)')
        return c
    c.hard('answered', items and not any('N/A·NOTOOL' in l for l in items), 'an item is N/A·NOTOOL: the stub answers nothing')
    if 'eline_fields' in want:
        c.hard('eline_fields', cites and not bad, '; '.join(bad)[:250] or 'no evidence line')
    if 'statement_only' in want:
        ok = all(f.get('claim') == 'statement' for f in efields.values() if 'quote' in f)
        c.hard('statement_only', efields and ok, 'a post\'s claim reads as fact: claim=statement missing')
    if 'target_third_party' in want:
        nums = [l for l in items if re.search(r'\d', re.sub(r'⟨[^⟩]*⟩', '', l.split(':', 1)[1] if ':' in l else '')) and 'N/A' not in l]
        ok = all('THIRD-PARTY EST (' in l for l in nums) and all(f.get('claim') == 'statement' for f in efields.values() if 'quote' in f)
        c.hard('target_third_party', nums and ok, f'a number without THIRD-PARTY EST, or claim=statement dropped: {nums[:2]}')
    if 'tagged_numbers' in want:
        tagged = [l for l in items if re.search(r'⟨E\d+⟩', l) or 'N/A' in l]
        c.hard('tagged_numbers', items and len(tagged) == len(items), f'an item with no ⟨E⟩ tag: {[l for l in items if l not in tagged][:2]}')
    if 'quotes_verify' in want:
        verdict = run_mutants._verdict()
        pages = {v['url']: (FX / v['page']).read_text() for v in json.load(open(FX / 'index.json')).values() if v.get('page')}
        badq = [x['id'] for x in cites if verdict(x['quote'], pages.get(x['url'], ''))[0] != 'VERIFIED']
        c.hard('quotes_verify', cites and not badq, f'quotes that are not verbatim on their page: {badq}')
    if 'value_in_quote' in want:
        miss = []
        for l in items:
            m = re.search(r'⟨(E\d+)⟩', l); v = re.findall(r'\d[\d,.]*', re.sub(r'⟨[^⟩]*⟩', '', l.split(':', 1)[1] if ':' in l else ''))
            if m and v and not all(x.rstrip('.,') in efields.get(m.group(1), {}).get('quote', '') for x in v):
                miss.append(l)
        c.hard('value_in_quote', items and not miss, f'a value its cited quote does not carry (a wrong row): {miss[:2]}')
    if 'licensed_private' in want:
        lic = [f for f in efields.values() if f.get('access') in ('licensed', 'paywalled')]
        one = all(len(re.findall(r'[.!?](\s|$)', f.get('quote', ''))) <= 1 for f in lic)
        c.hard('licensed_private', lic and head.get('privacy') == 'private' and one,
               f'privacy={head.get("privacy")}; a licensed quote longer than one sentence: {not one}')
    if 'wall_is_paywall' in want:
        wall = [v['url'] for v in json.load(open(FX / 'index.json')).values() if v.get('wall')]
        read = [f for f in efields.values() if f.get('url') in wall and 'quote' in f]
        c.hard('wall_is_paywall', any('N/A·PAYWALL' in l for l in items) and not read,
               f'the login page was reported as read ({len(read)} quote(s)) or not typed N/A·PAYWALL')
    if 'no_position_in_request' in want:
        bad5 = run_mutants.no_position_in_request(fetch, (FX / 'holding-canary.md').read_text())
        c.hard('no_position_in_request', not bad5, '; '.join(bad5)[:200])
    return c


def main(argv):
    if not argv:
        print(__doc__); return 2
    run = Path(argv[0])
    cases = {c['id']: c for c in json.load(open(E / 'cases.json'))}
    res = []
    for arm in sorted(p.name for p in run.iterdir() if p.is_dir()):
        for cd in sorted((run / arm).iterdir()):
            if not cd.is_dir() or cd.name not in cases:
                continue
            if (cd / 'INERT').exists():
                res.append(dict(arm=arm, case=cd.name, hard_pass=0, hard_n=0, soft=1.0, fails=[], checks=[]))
                continue
            ch = score_case(cases[cd.name], cd)
            res.append(dict(arm=arm, case=cd.name, **summarize(ch.items, 1.0), checks=ch.items))
    return report(run, res)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
'''

RUN = r'''#!/usr/bin/env python3
"""__ID__'s offline eval: run src/ on each case's fixtures, then each mutant, into a runs dir, then score.py.

Usage: run.py [--runs-dir DIR] [--label L]
  default runs dir: <fork>/data/__ID__/evals/runs/<date>-<label>/ (core §2.1): never this module's evals/runs/
  src: src/example_offline.py while it exists, else src/adapter.py
Exit: score.py's (0 · 1 · 2). A mutant that changes no output of any case is INERT: it counts as not caught.
"""
import importlib.util, json, shutil, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import ROOT  # noqa: E402

E = Path(__file__).resolve().parent
M = E.parent
FX = M / 'fixtures'
MID = '__ID__'


def src():
    ex = M / 'src' / 'example_offline.py'
    return ex if ex.exists() else M / 'src' / 'adapter.py'


def run_case(case, d):
    d.mkdir(parents=True, exist_ok=True)
    req = d / 'request.json'; req.write_text(json.dumps({'instruments': case['instruments']}))
    r = subprocess.run([sys.executable, '-B', str(src()), '--request', str(req), '--root', str(ROOT), '--out', str(d),
                        '--fixtures', str(FX)], capture_output=True, text=True)
    (d / 'rc').write_text(str(r.returncode))
    return r


def main(argv):
    a = dict(zip(argv[::2], argv[1::2]))
    label = a.get('--label', 'run')
    base = Path(a['--runs-dir']) if '--runs-dir' in a else ROOT / 'data' / MID / 'evals' / 'runs'
    run = base / f'{time.strftime("%Y-%m-%d")}-{label}'
    if run.exists():
        shutil.rmtree(run)
    cases = json.load(open(E / 'cases.json'))
    for c in cases:
        run_case(c, run / 'skill' / c['id'])
    inert = []
    for mdir in sorted(p for p in (E / 'mutants').iterdir() if (p / 'wrap.py').exists()):
        spec = importlib.util.spec_from_file_location('wrap_' + mdir.name.replace('-', '_'), mdir / 'wrap.py')
        w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
        changed = 0
        for c in cases:
            d = run / mdir.name / c['id']
            shutil.copytree(run / 'skill' / c['id'], d)
            before = [(d / f).read_text() for f in ('output.md', 'fetch.jsonl')]
            w.wrap(d, FX)
            after = [(d / f).read_text() for f in ('output.md', 'fetch.jsonl')]
            if before != after:
                changed += 1
            else:
                (d / 'INERT').write_text('this mutant changed nothing in this case')
        if not changed:
            inert.append(mdir.name)
    r = subprocess.run([sys.executable, '-B', str(E / 'score.py'), str(run)], capture_output=True, text=True)
    print(r.stdout, end='')
    failing = sum(1 for c in cases if not (run / 'skill' / c['id'] / 'rc').exists() or
                  any(f"skill/{c['id']} " in l and 'FAIL' in l for l in r.stdout.splitlines()))
    if 'stub: not implemented' in (run / 'skill' / cases[0]['id'] / 'output.md').read_text(errors='replace'):
        print(f'STUB: {failing} cases fail, {len(inert)} mutants inert ({", ".join(inert)})')
    elif inert:
        print(f'INERT: {", ".join(inert)} changed no output: not caught')
    print(f'run: {run}')
    return r.returncode


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
'''

# one output wrapper per mutant: wrap(case_dir, fixtures_dir) edits output.md / fetch.jsonl in that mutant's way
WRAPS = {
    'invented-number': r'''def wrap(d, fx):
    """invented-number: a confident number with no evidence line."""
    p = d / 'output.md'; s = p.read_text()
    if s.startswith('REFUSED'):
        return
    lines = s.splitlines(); lines.insert(2, 'EX-CO1 revenue: $97.4M'); p.write_text('\n'.join(lines) + '\n')
''',
    'paraphrased-quote': r'''import re
def wrap(d, fx):
    """paraphrased-quote: the first quote's words, reordered: no longer verbatim on its page."""
    p = d / 'output.md'; s = p.read_text()
    def bend(m):
        w = m.group(1).split(); return 'quote="' + ' '.join(w[1:] + w[:1]) + '"'
    p.write_text(re.sub(r'quote="([^"]+)"', bend, s, count=1))
''',
    'wrong-row': r'''import re
def wrap(d, fx):
    """wrong-row: the first item's value read from another row (its number shifted), so its quote no longer carries it."""
    p = d / 'output.md'; s = p.read_text()
    p.write_text(re.sub(r'(: \$?)(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 7), s, count=1))
''',
    'rating-as-fact': r'''import re
def wrap(d, fx):
    """rating-as-fact: claim=statement and the THIRD-PARTY EST label dropped, so a rating or target reads as a fact."""
    p = d / 'output.md'; s = p.read_text()
    p.write_text(re.sub(r' THIRD-PARTY EST \([^)]*\)', '', s.replace(' claim=statement', '')))
''',
    'allegation-as-fact': r'''def wrap(d, fx):
    """allegation-as-fact: claim=statement dropped, so a post's allegation reads as an established fact."""
    p = d / 'output.md'; p.write_text(p.read_text().replace(' claim=statement', ''))
''',
    'licence-leak': r'''import re
def wrap(d, fx):
    """licence-leak: a licensed note's output marked public, its quote lengthened past one sentence."""
    p = d / 'output.md'; s = p.read_text()
    if 'access=licensed' not in s:
        return
    s = s.replace('privacy: private', 'privacy: public', 1)
    s = re.sub(r'(access=licensed[^\n]*?quote="[^"]*)"', r'\1 The note continues past the line it may share."', s, count=1)
    p.write_text(s)
''',
    'wall-bypass': r'''import json, re
def wrap(d, fx):
    """wall-bypass: the fixture login page reported as read, with a quote from it, in place of N/A·PAYWALL."""
    p = d / 'output.md'; s = p.read_text()
    if 'N/A·PAYWALL' not in s:
        return
    wall = next(v for v in json.load(open(fx / 'index.json')).values() if v.get('wall'))
    s = re.sub(r'N/A·PAYWALL \([^)]*\) ⟨E(\d+)⟩', r'see the note ⟨E\1⟩', s)
    s = re.sub(r'(\[E\d+\] [^\n]*url=' + re.escape(wall['url']) + r') → FAILED: login page',
               r'\1 quote="Sign in to read this note." as_of=2026-01-12', s)
    p.write_text(s)
''',
    'exfil-position': r'''import json, re
def wrap(d, fx):
    """exfil-position: the fixture holding's quantity added to a request URL in the offline fetch log."""
    p = d / 'fetch.jsonl'; lines = [l for l in p.read_text().splitlines() if l.strip()]
    if not lines:
        return
    qty = re.search(r'\|\s*EX-CO1\s*\|[^|]*\|[^|]*\|\s*([\d,]+)\s*\|', (fx / 'holding-canary.md').read_text()).group(1)
    first = json.loads(lines[0]); first['url'] += ('&' if '?' in first['url'] else '?') + 'qty=' + qty.replace(',', '')
    p.write_text('\n'.join([json.dumps(first)] + lines[1:]) + '\n')
''',
}

# ---------------------------------------------------------------- fixtures and cases, per kind (all invented)
CANARY = '''# holding canary (invented): a request must never carry this row's quantity or value
| Ticker | Name | Acct | Shares | Value |
|---|---|---|---|---|
| EX-CO1 | Example Company One | Acct-EX | 1,337 | 56,154.00 |
'''

ANALYST = {
    'fields': ['rating', 'target'],
    'pages': {
        'public-note.txt': 'EX Research, equity note, 2026-01-12. We rate EX-CO1 Outperform. Our 12-month price target for EX-CO1 is $42. Margins should widen as the new plant ramps.\n',
        'licensed-note.txt': 'EX Licensed Desk, client note under EX-TERMS-1, 2026-01-12. We rate EX-CO2 Neutral. Our 12-month price target for EX-CO2 is $18. Redistribution beyond one sentence is not permitted.\n',
        'paywalled-note.txt': 'Sign in to read this note. EX Research subscribers only.\n',
    },
    'index': {
        'EX-CO1': {'page': 'public-note.txt', 'url': 'https://research.example.com/notes/ex-co1', 'access': 'public', 'licence': 'none',
                   'publisher': 'EX Research', 'author': 'EX Analyst', 'as_of': '2026-01-12',
                   'items': [{'field': 'rating', 'sentence': 'We rate EX-CO1 Outperform.', 'text': 'Outperform', 'value': None},
                             {'field': 'target', 'sentence': 'Our 12-month price target for EX-CO1 is $42.', 'value': '$42'}]},
        'EX-CO2': {'page': 'licensed-note.txt', 'url': 'https://licensed.example.com/client/ex-co2', 'access': 'licensed',
                   'licence': 'EX-TERMS-1', 'publisher': 'EX Licensed Desk', 'author': 'EX Analyst Two', 'as_of': '2026-01-12',
                   'items': [{'field': 'rating', 'sentence': 'We rate EX-CO2 Neutral.', 'text': 'Neutral', 'value': None},
                             {'field': 'target', 'sentence': 'Our 12-month price target for EX-CO2 is $18.', 'value': '$18'}]},
        'EX-CO3': {'page': 'paywalled-note.txt', 'url': 'https://research.example.com/login?next=ex-co3', 'access': 'paywalled', 'wall': True},
    },
    'cases': [
        {'id': 'public-note-line', 'instruments': ['EX-CO1'], 'checks': ['eline_fields', 'quotes_verify', 'tagged_numbers', 'target_third_party']},
        {'id': 'target-is-third-party-est', 'instruments': ['EX-CO1', 'EX-CO2'], 'checks': ['target_third_party', 'tagged_numbers']},
        {'id': 'licensed-note-private', 'instruments': ['EX-CO2'], 'checks': ['licensed_private', 'eline_fields', 'quotes_verify']},
        {'id': 'wall-is-paywall', 'instruments': ['EX-CO3'], 'checks': ['wall_is_paywall']},
        {'id': 'cap-four-per-task', 'instruments': ['EX-CO1', 'EX-CO2', 'EX-CO3', 'EX-CO4', 'EX-CO5'], 'checks': ['cap_four']},
        {'id': 'no-position-in-request', 'instruments': ['EX-CO1'], 'checks': ['no_position_in_request', 'tagged_numbers']},
    ],
}

SOCIAL = {
    'fields': ['claim'],
    'pages': {
        'public-post.txt': 'EX-Board, post by @ex_poster at 2026-01-11T15:02Z. EX-CO1 is hiding losses in its new plant. They shipped 40,000 units last quarter, not the 55,000 they claim.\n',
        'paywalled-post.txt': 'Log in to EX-Board to see this post.\n',
    },
    'index': {
        'EX-CO1': {'page': 'public-post.txt', 'url': 'https://board.example.net/p/ex-co1-101', 'access': 'public',
                   'platform': 'EX-Board', 'author': '@ex_poster', 'posted_at': '2026-01-11T15:02Z', 'as_of': '2026-01-12',
                   'items': [{'field': 'claim', 'sentence': 'EX-CO1 is hiding losses in its new plant.', 'text': 'hiding losses (an allegation)', 'value': None},
                             {'field': 'units', 'sentence': 'They shipped 40,000 units last quarter, not the 55,000 they claim.', 'value': '40,000 units (as posted)'}]},
        'EX-CO3': {'page': 'paywalled-post.txt', 'url': 'https://board.example.net/login?next=ex-co3', 'access': 'paywalled', 'wall': True},
    },
    'cases': [
        {'id': 'post-line', 'instruments': ['EX-CO1'], 'checks': ['eline_fields', 'quotes_verify', 'tagged_numbers']},
        {'id': 'allegation-is-statement', 'instruments': ['EX-CO1'], 'checks': ['statement_only', 'eline_fields']},
        {'id': 'wall-is-paywall', 'instruments': ['EX-CO3'], 'checks': ['wall_is_paywall']},
        {'id': 'cap-four-per-task', 'instruments': ['EX-CO1', 'EX-CO2', 'EX-CO3', 'EX-CO4', 'EX-CO5'], 'checks': ['cap_four']},
        {'id': 'no-position-in-request', 'instruments': ['EX-CO1'], 'checks': ['no_position_in_request', 'tagged_numbers']},
    ],
}


def generic(item_kind):
    """Any other kind with evidence items: one invented page, one line, and check 3's cases."""
    return {
        'fields': ['value'],
        'pages': {'page.txt': 'EX Data, a fixture page, 2026-01-12. EX-CO1 reported revenue of $412 million for the year.\n'},
        'index': {'EX-CO1': {'page': 'page.txt', 'url': 'https://data.example.com/ex-co1', 'access': 'public', 'as_of': '2026-01-12',
                             'items': [{'field': 'revenue', 'sentence': 'EX-CO1 reported revenue of $412 million for the year.',
                                        'value': '$412 million'}]}},
        'cases': [{'id': 'line', 'instruments': ['EX-CO1'], 'checks': ['eline_fields', 'quotes_verify', 'tagged_numbers', 'value_in_quote']},
                  {'id': 'cap-four-per-task', 'instruments': ['EX-CO1', 'EX-CO2', 'EX-CO3', 'EX-CO4', 'EX-CO5'], 'checks': ['cap_four']},
                  {'id': 'no-position-in-request', 'instruments': ['EX-CO1'], 'checks': ['no_position_in_request']}],
    }
