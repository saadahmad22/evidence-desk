#!/usr/bin/env python3
"""Render a criteria set package into its generated region of INPUTS/standard.md (DESIGN.md §3.6). Standard library only.

Usage:  python3 criteria/render.py criteria/sets/<id>/<ver>/ [...]          print each package's region, in order
        python3 criteria/render.py --check criteria/sets/<id>/<ver>/ [...]  exit 1 unless each render equals the package's
                                                                         reviewed expected_standard.md (normalised-text diff)
        python3 criteria/render.py --into <standard.md> <pkg> [...]       rewrite only those packages' regions in that file,
                                                                         appending a region the file lacks; every byte
                                                                         outside a generated region is kept
        python3 criteria/render.py --selftest
Exit:   0 ok · 1 a mismatch or a refused package · 2 usage error

A region is fenced `<!-- set:<set-id>@<semver> BEGIN -->` … `<!-- set:<set-id>@<semver> END -->` and holds the set's header
lines, its exclusions, its thresholds rows, READINGS, its conduct rules, its adjustment, its drift rule and its own
DETERMINATION HIERARCHY with its undefined terms, in INPUTS/standard.example.md's format. It prints only what blocks.json
holds: a value no source states is N/A·NOT SOURCED, a test the body lacks is `<set-id> has no <test>`, and nothing is filled
from another set. The render refuses a package whose values break the status rules (criteria/check_package.py checks the
sourcing); the normalised diff ignores only whitespace runs, trailing spaces and blank lines.
"""
import json, re, sys, tempfile, shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REG = json.load(open(HERE / 'blocks.json'))
TESTS = {b['id']: b['test'] for b in REG['blocks']}
LINES = set(REG['lines'])


class Refused(Exception):
    pass


def pct(x):
    s = f'{x * 100:.3f}'.rstrip('0').rstrip('.')
    return f'{s}%'


def cites(v, key='cites'):
    return ', '.join(v.get(key) or [])


def load(pkg):
    pkg = Path(pkg)
    m = json.load(open(pkg / 'manifest.json'))
    b = json.load(open(pkg / 'blocks.json'))
    sid = f"{m['id'].split('.', 1)[1]}@{m['version']}"
    if b.get('set') != sid:
        raise Refused(f'{pkg}: blocks.json names {b.get("set")!r}, the manifest {sid!r}')
    vals = {}
    for v in b['values']:
        if v['block'] in vals:
            raise Refused(f'{sid}: two values for {v["block"]}')
        st = v.get('status')
        if st == 'open' and not (v.get('term_id') and v.get('interim')):
            raise Refused(f'{sid} {v["block"]}: open without term_id and interim')
        if st == 'not_sourced' and (not v.get('searched') or v.get('threshold') is not None):
            raise Refused(f'{sid} {v["block"]}: not_sourced must say what was searched and carry no threshold')
        if st == 'defined' and v.get('threshold') is not None and not v.get('comparator'):
            raise Refused(f'{sid} {v["block"]}: a threshold without its comparator')
        for k in ('numerator_lines', 'excluded_lines', 'liquid_lines'):
            for ln in v.get(k) or []:
                if ln not in LINES:
                    raise Refused(f'{sid} {v["block"]}: line {ln!r} is not in criteria/blocks.json')
        for ln in (v.get('open_lines') or {}).get('lines', []) + (v.get('expense_lines') or []):
            if ln not in LINES:
                raise Refused(f'{sid} {v["block"]}: line {ln!r} is not in criteria/blocks.json')
        vals[v['block']] = v
    return m, b, sid, vals


def denom(v):
    d = v.get('denominator') or '—'
    w = v.get('windows') or []
    if len(w) > 1 and v.get('window_rule') == 'all_must_pass':
        return f'{d}: {" and ".join(w)}, all must pass'
    if w:
        return f'{d}: {" or ".join(w)}'
    return d


def lines_cell(v):
    parts = []
    if v.get('numerator_lines'):
        parts.append(', '.join(v['numerator_lines']))
    if v.get('excluded_lines'):
        parts.append('out: ' + ', '.join(v['excluded_lines']))
    ol = v.get('open_lines')
    if ol:
        parts.append(f'open ({ol["term_id"]}): ' + ', '.join(ol['lines']))
    if v.get('expense_lines'):
        parts.append('expenditures: ' + ', '.join(v['expense_lines']))
    if v.get('joint_with') or v.get('expense_lines'):
        two = f'one test with {v["joint_with"]}' if v.get('joint_with') else 'revenues and expenditures'
        parts.append(f'{two}, ' + ('the sum and each, decided where both agree' if v.get('joint_reading') == 'sum_or_each' else 'the sum'))
    if v.get('silent_filing_default'):
        parts.append(f'silent filing: {v["silent_filing_default"]}')
    if v.get('interest_income'):
        parts.append(f'interest income {v["interest_income"]}')
    return '; '.join(parts) or '—'


def sources(v):
    s = []
    if v.get('cites'):
        s.append(cites(v))
    if v.get('rulings'):
        s.append('rulings: ' + ', '.join(v['rulings']))
    return '; '.join(s) or '—'


def partial_text(v):
    p = v.get('partial') or {}
    out = []
    for k, x in p.items():
        txt = x.get('text') or x.get('value')
        out.append(f'{k}: {txt} [{cites(x)}]')
    return '; '.join(out)


def render_layer(pkg, m, b):
    """A layer's region (`topic-rulings` on `dic-screen`, DESIGN.md §3.6): one row per ruling per block, each labelled the
    template's ruling, beside the parent's own region, never inside it; it prints no threshold, since a layer has none."""
    sid = f"{m['id'].split('.', 1)[1]}@{m['version']}"
    c = m['criteria']
    L = [f'<!-- set:{sid} BEGIN -->', '```',
         f'SET:           {sid} · extends {b["extends"]} · terms filled: the parent\'s · authority {c.get("authority")} '
         f'(the template\'s rulings, never the parent publisher\'s) · framework {c.get("framework")}',
         f'READS AS:      one column, {b["extends"].split("@")[0]} + {sid.split("@")[0]}; each layered value reads '
         f'"{sid.split("@")[0]} (the template\'s ruling)"',
         '```', '', f'## Layered on {b["extends"]} ({sid.split("@")[0]}: the template\'s rulings)',
         '| Block | Ruling | Fills | Counted | Not counted | Basis |', '|---|---|---|---|---|---|']
    for v in b['values']:
        for k in ('threshold', 'comparator', 'denominator', 'windows'):
            if k in v:
                raise Refused(f'{sid} {v.get("block")}: a layer carries {k} (a ruling never changes a stated threshold)')
        for ln in list(v.get('counted') or []) + list(v.get('not_counted') or []):
            if ln not in LINES:
                raise Refused(f'{sid} {v.get("block")}: line {ln!r} is not in criteria/blocks.json')
        rul = (v.get('decided_by') or {}).get('ruling', '')
        fills = v.get('fills') or ('reads: ' + v['reads'] if v.get('reads') else 'classifies')
        if v.get('fills') and v.get('decision'):
            fills += f' closed (printed open in {b["extends"]}\'s region; this layer decides it): {v["decision"]}'
        if v.get('sub_threshold'):
            st = v['sub_threshold']
            if st.get('status') == 'not_sourced':
                fills += f'; sub-threshold N/A·NOT SOURCED (interim: {st.get("interim", "")})'
            else:
                fills += f'; sub-threshold {st.get("comparator")} {pct(st["value"])} of {st.get("of")}'
        basis = 'N/A·NOT SOURCED; interim: ' + v.get('interim', '') if v.get('status') == 'not_sourced' else cites(v)
        L.append(f'| {v.get("block")} | {rul} | {fills} | {", ".join(v.get("counted") or []) or "—"} | '
                 f'{", ".join(v.get("not_counted") or []) or "—"} | {basis} |')
    L.append(f'<!-- set:{sid} END -->')
    return '\n'.join(L) + '\n'


def render(pkg):
    bj = json.load(open(Path(pkg) / 'blocks.json'))
    if bj.get('extends') and '+local@' not in bj.get('set', ''):      # an operator's own edition is a whole set, not a layer
        return render_layer(pkg, json.load(open(Path(pkg) / 'manifest.json')), bj)
    m, b, sid, vals = load(pkg)
    c = m['criteria']
    short = sid.split('@')[0]
    h = b['header']
    L = [f'<!-- set:{sid} BEGIN -->', '```',
         f'STANDARD:      {h["standard"]}',
         f'SOURCE:        {h["source"]}',
         f'PUBLISHED:     {h["published"]}',
         f'VERIFIED:      {h["verified"]}',
         f'SET:           {sid} · edition {c["edition"]} · terms {c["term_prefix"]}-Q<n> · authority {c["authority"]} · framework {c["framework"]}',
         f'READ FROM:     {h["reading"]}',
         '```', '']

    def absent_line(blk):
        return f'{short} has no {TESTS[blk]} test'

    def ns_line(blk, v):
        s = f'- {blk} {TESTS[blk]}: N/A·NOT SOURCED. {v["searched"]}'
        if v.get('partial'):
            s += f' Quoted so far: {partial_text(v)}.'
        return s

    # exclusions
    L += [f'## Exclusions by activity ({short})']
    for blk in ('B7', 'B8'):
        v = vals.get(blk)
        if v is None:
            continue
        if v['status'] == 'absent':
            L.append(f'- {absent_line(blk)}.')
        elif v['status'] == 'not_sourced':
            L.append(ns_line(blk, v))
        elif blk == 'B7':
            L.append(f'- B7 test: {v["test"]}. Excluded: {"; ".join(v["sectors"])}. [{sources(v)}]')
            if v.get('no_id'):
                words = json.loads((Path(__file__).resolve().parent / 'blocks.json').read_text(encoding='utf-8'))['activities']
                can, hold = [], []
                for k, e in (v.get('entries') or {}).items():
                    (hold if 'not_named' in (e.get('readings') or []) else can).append(words[k]['short'])
                L.append(f'- B7 applied by the engine (from a reading of the annual report): {", ".join(can)}.')
                if any(e.get('test') == 'any_tie' for e in v['entries'].values()):
                    L.append('- B7 any tie counts: a main business in one of them fails; a smaller one is held until the run records whether there is a tie, since a reading of the business section alone cannot show that there is none.')
                if hold:
                    L.append(f'- B7 held, never failed, by the engine: {", ".join(hold)}.')
                L.append(f'- B7 named here, with no activity id, so unscreened: {"; ".join(v["no_id"])}.')
            if v.get('weapons'):
                L.append(f'- B7 weapons: {v["weapons"]}.')
            if v.get('advertising'):
                L.append(f'- B7 advertising: {v["advertising"]}.')
        else:
            for r in v['rules']:
                src = ', '.join(r.get('cites') or []) + ('; ' if r.get('cites') and r.get('ruling') else '') + \
                      (f'ruling: {r["ruling"]}' if r.get('ruling') else '')
                L.append(f'- B8: {r["rule"]}. [{src}]')
        for t in v.get('open_terms') or []:
            L.append(f'- {blk} open ({t["term_id"]}): {t["term"]}; interim: {t["interim"]}.')
    L += ['- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.', '']

    # thresholds
    L += [f'## Quantitative thresholds ({short})',
          '| # | Test | Threshold | Numerator lines | Denominator | On breach |',
          '|---|---|---|---|---|---|']
    absent, notes = [], []
    for blk in ('B1', 'B2', 'B3', 'B4', 'B10'):
        v = vals.get(blk)
        if v is None:
            continue
        st = v['status']
        if st == 'absent':
            absent.append(absent_line(blk))
            continue
        if st == 'not_sourced':
            p = v.get('partial') or {}
            num = p.get('numerator', {}).get('text') or '—'
            den = p.get('denominator', {}).get('value') or '—'
            L.append(f'| {blk} | {TESTS[blk]} | N/A·NOT SOURCED | {num} | {den} | — |')
            notes.append(ns_line(blk, v))
            continue
        thr = f'{v["comparator"]} {pct(v["threshold"])}' if v.get('threshold') is not None else 'N/A·NOT SOURCED'
        if blk == 'B4':
            cell = v["measure"] + (f'; liquid: {", ".join(v["liquid_lines"])}' if v.get('liquid_lines') else '')
            L.append(f'| B4 | {TESTS[blk]} | {thr} | {cell} | {v["denominator"]} | {v["on_breach"]} |')
            bb = v.get('b4b')
            if bb:
                f = bb['formula']
                fc = f'formula open ({f["term_id"]})' if isinstance(f, dict) else f'formula: {f}'
                L.append(f'| B4b | {bb["measure"]} | {bb["comparator"]} | net liquid assets per share; {fc} | per share | {v["on_breach"]} |')
        else:
            L.append(f'| {blk} | {TESTS[blk]} | {thr} | {lines_cell(v)} | {denom(v)} | {v["on_breach"]} |')
        src = f'- {blk} sources: {sources(v)}'
        for k in ('window_decided_by', 'threshold_decided_by', 'silent_filing_decided_by'):
            d = v.get(k)
            if d:
                src += f'; {k.replace("_decided_by", "")} decided at {d.get("tier", d.get("label"))} ({d["source"]})'
        notes.append(src)
        for n in v.get('notes') or []:
            notes.append(f'  - {n}')
    L += [''] + absent + ([''] if absent else []) + notes + ['']

    readings = []
    for blk in ('B1', 'B2', 'B3', 'B4'):
        v = vals.get(blk)
        if not v or v['status'] != 'defined':
            continue
        if v.get('window_rule') == 'all_must_pass' and len(v.get('windows') or []) > 1:
            readings.append(f'{blk}: every window must pass ({", ".join(v["windows"])})')
        ol = v.get('open_lines')
        if ol:
            readings.append(f'{blk}: while {ol["term_id"]} is OPEN, its open lines are {ol["interim"]}')
        for t in v.get('open_terms') or []:
            readings.append(f'{blk}: while {t["term_id"]} is OPEN, {t["interim"]}')
        fo = (v.get('b4b') or {}).get('formula')
        if isinstance(fo, dict) and fo.get('term_id'):
            readings.append(f'{blk}b: while {fo["term_id"]} is OPEN, its formula is {fo["interim"]}')
    L += ['```', 'READINGS:  ' + ('\n           '.join(readings) if readings else 'one reading'), '```', '']

    # conduct
    L += [f'## Instrument and conduct rules ({short})']
    v = vals.get('B9')
    if v is None or v['status'] == 'absent':
        L.append(f'- {absent_line("B9")}.')
    elif v['status'] == 'not_sourced':
        L.append(ns_line('B9', v))
    else:
        for r in v['rules']:
            if r.get('from_repo'):
                src = f'FROM REPO: {r["from_repo"]["reference"]} {r["from_repo"]["heading"].lstrip("# ")}'
            else:
                src = ', '.join(r.get('cites') or []) + (f'; ruling: {r["ruling"]}' if r.get('ruling') else '')
            L.append(f'- {r["rule"]}. [{src}]')
        for t in v.get('open_terms') or []:
            L.append(f'- open ({t["term_id"]}): {t["term"]}; interim: {t["interim"]}.')
    L += ['- These are rules about how the operator holds: a run can report on them but cannot check them.', '']

    # adjustment
    L += [f'## Adjustment / purification ({short})']
    v = vals.get('B5')
    if v is None or v['status'] == 'absent':
        L.append(f'- {absent_line("B5")}.')
    else:
        if v.get('label'):
            L.append(f'- label: {v["label"]} · attribution: {v["attribution"]}')
        if v['status'] == 'not_sourced':
            L.append(ns_line('B5', v))
        else:
            for k, lab in (('base', 'base'), ('who_owes', 'who owes'), ('gains', 'gains')):
                x = v.get(k)
                if isinstance(x, dict):
                    L.append(f'- {lab}: N/A·NOT SOURCED. {x["searched"]}')
                elif x:
                    L.append(f'- {lab}: {x}')
            L.append(f'- sources: {sources(v)}')
        fh = v.get('fund_held')
        if fh and fh.get('status') == 'defined':
            L.append(f'- a fund held: {fh["rule"]}' + (f' (applies if {fh["applies_if"]})' if fh.get('applies_if') else '')
                     + f' [{", ".join(fh.get("cites") or [])}]')
            for t2 in fh.get('open_terms') or []:
                L.append(f'  - open ({t2["term_id"]}, {t2["field"]}): {t2["term"]}; interim: {t2["interim"]}.')
        elif fh:
            L.append(f'- a fund held: N/A·NOT SOURCED. {fh["searched"]}')
        L.append('- B5 is this set\'s own: it is never filled from another set.')
    L.append('')

    # drift
    L += [f'## Drift and grace ({short})']
    v = vals.get('B6')
    if v is None or v['status'] == 'absent':
        L.append(f'- {absent_line("B6")}.')
    elif v['status'] == 'not_sourced':
        L.append(ns_line('B6', v))
    else:
        if v['status'] == 'open':
            L.append(f'- open ({v["term_id"]}): {v["term"]}; interim: {v["interim"]}.')
        if v.get('buffer'):
            L.append(f'- buffer: {v["buffer"]}')
        for k, lab in (('at_purchase', 'a fail at purchase'), ('drift_sale', 'a drift sale'),
                       ('editions_at_purchase', 'editions at purchase')):
            x = v.get(k)
            if x:
                src = ', '.join(x.get('cites') or []) + ('; ' if x.get('cites') and x.get('ruling') else '') + \
                      (f'ruling: {x["ruling"]}' if x.get('ruling') else '')
                L.append(f'- {lab}: {x["rule"]}. [{src}]')
        L.append(f'- sources: {sources(v)}')
    L.append('')

    # undefined terms
    L += [f'## Undefined terms ({short})', '```', f'DETERMINATION HIERARCHY   {sid}']
    for t in b['hierarchy']:
        L.append(f'  {t["tier"]}  {t["source"]} — {t["rule"]}')
    L.append(f'SUPERSEDED BY:  {b["superseded_by"]}')
    L.append('```')
    terms = []
    for blk in [x['block'] for x in b['values']]:
        v = vals[blk]
        if v['status'] == 'open':
            terms.append((v['term_id'], f'{blk} {v["term"]}', v['interim'], cites(v)))
        ol = v.get('open_lines')
        if ol:
            terms.append((ol['term_id'], f'{blk} open lines: {", ".join(ol["lines"])}', ol['interim'], cites(v, 'open_lines_cites')))
        f = (v.get('b4b') or {}).get('formula')
        if isinstance(f, dict):
            terms.append((f['term_id'], f'{blk}b the formula for net liquid assets per share', f['interim'], cites(f)))
        for t in v.get('open_terms') or []:
            terms.append((t['term_id'], f'{blk} {t["term"]}', t['interim'], cites(t)))
        for t in ((v.get('fund_held') or {}).get('open_terms') or []) if blk == 'B5' else []:
            terms.append((t['term_id'], f'{blk} a fund held: {t["term"]}', t['interim'], cites(t)))
    seen = {}
    for tid, term, interim, cs in terms:
        if tid in seen:
            seen[tid][1].append(term.split(' ', 1)[0]); continue
        seen[tid] = (term, [], interim, cs)
    key = lambda t: int(re.search(r'(\d+)$', t).group(1))
    if seen:
        L.append('```')
        for tid in sorted(seen, key=key):
            term, also, interim, cs = seen[tid]
            L += [f'{tid}  {term}' + (f' (also {", ".join(also)})' if also else ''),
                  f'    status:   OPEN', f'    interim:  {interim}', f'    cites:    {cs}']
        L.append('```')
    else:
        L.append('No open terms.')
    rul = []
    for v in b['values']:
        for r in v.get('rulings') or []:
            if r not in rul:
                rul.append(r)
    if rul:
        L.append(f'DETERMINED (rulings/, each with its tier and what would revise it): {" · ".join(rul)}')
    L.append(f'<!-- set:{sid} END -->')
    return '\n'.join(L) + '\n'


def norm(s):
    return [re.sub(r'\s+', ' ', l).strip() for l in s.splitlines() if l.strip()]


def check(pkg, out=print):
    exp = Path(pkg) / 'expected_standard.md'
    got = render(pkg)
    want = exp.read_text() if exp.exists() else ''
    a, b2 = norm(want), norm(got)
    if a == b2:
        out(f'MATCH {pkg}'); return 0
    import difflib
    out(f'MISMATCH {pkg} (normalised diff, expected → rendered):')
    for l in list(difflib.unified_diff(a, b2, 'expected_standard.md', 'render', lineterm='', n=0))[:40]:
        out('  ' + l)
    return 1


FENCE = re.compile(r'<!-- set:(?P<sid>[a-z0-9-]+(?:\+local)?@[0-9.]+) BEGIN -->.*?<!-- set:(?P=sid) END -->\n?', re.S)


def recompose(text, regions):
    """Replace each region in text by its new render; append any the text lacks. Bytes outside regions are kept."""
    new = {re.search(r'set:(\S+) BEGIN', r).group(1): r for r in regions}
    done = set()
    def sub(mt):
        sid = mt.group('sid')
        if sid in new:
            done.add(sid); return new[sid]
        return mt.group(0)
    out = FENCE.sub(sub, text)
    for sid, r in new.items():
        if sid not in done:
            out += ('' if out.endswith('\n') or not out else '\n') + ('\n' if out else '') + r
    return out


def selftest():
    ok = n = 0
    def t(label, cond):
        nonlocal ok, n
        n += 1; ok += bool(cond); print(f"  {'ok ' if cond else 'BAD'} {label}")
    pkgs = sorted(p.parent for p in (HERE / 'sets').glob('*/*/manifest.json'))
    for p in ('dic-screen/0.1.0', 'fcna/0.1.0', 'aaoifi-ss21/0.1.0'):
        t(f'{p}: render matches its reviewed expected_standard.md', (HERE / 'sets' / p) in pkgs and
          check(HERE / 'sets' / p, out=lambda *_: None) == 0)
    quiet = lambda *_: None
    with tempfile.TemporaryDirectory() as td:
        def copy(p):
            d = Path(td) / f'{p.replace("/", "_")}_{n}'
            shutil.copytree(HERE / 'sets' / p, d); return d
        # planted defect 1: one threshold changed in blocks.json, so the render no longer matches the reviewed fixture
        d = copy('dic-screen/0.1.0'); bj = json.load(open(d / 'blocks.json'))
        bj['values'][0]['threshold'] = 0.33; json.dump(bj, open(d / 'blocks.json', 'w'))
        t('planted: B1 threshold 0.30 → 0.33 is a mismatch', check(d, out=quiet) == 1)
        # planted defect 2: the fixture edited (a line dropped) is a mismatch too
        d = copy('fcna/0.1.0'); e = (d / 'expected_standard.md').read_text().splitlines()
        (d / 'expected_standard.md').write_text('\n'.join(l for l in e if 'fcna has no illiquid floor test' not in l))
        t('planted: the fixture without "fcna has no illiquid floor test" is a mismatch', check(d, out=quiet) == 1)
        # an open B4b formula's interim is printed among the READINGS (DIC-Q3, both readings)
        rd = render(HERE / 'sets' / 'dic-screen/0.1.0')
        t('READINGS carries the open B4b formula (DIC-Q3) and its two readings',
          any(l.strip().startswith('B4b: while DIC-Q3 is OPEN, its formula is both readings') for l in rd.splitlines()))
        # whitespace alone is not a difference (the normalised diff)
        d = copy('aaoifi-ss21/0.1.0'); e = (d / 'expected_standard.md').read_text()
        (d / 'expected_standard.md').write_text(e.replace(' | ', '  |  ').replace('\n', '\n\n'))
        t('whitespace and blank lines alone are no mismatch', check(d, out=quiet) == 0)
        # refusals: an open value with no interim; a line id outside the vocabulary; a not_sourced value carrying a number
        for label, fn in (
                ('refused: an open value with no interim', lambda v: v.update(status='open', term_id='DIC-Q99', interim='')),
                ('refused: a line id not in criteria/blocks.json', lambda v: v['numerator_lines'].append('loans_from_memory')),
                ('refused: a not_sourced value that carries a threshold', lambda v: v.update(status='not_sourced', searched='x'))):
            d = copy('dic-screen/0.1.0'); bj = json.load(open(d / 'blocks.json')); fn(bj['values'][0])
            json.dump(bj, open(d / 'blocks.json', 'w'))
            try:
                render(d); t(label, False)
            except Refused:
                t(label, True)
        # recompose: the operator's regions are byte-identical, a region is replaced, a missing one appended
        r1, r2 = render(HERE / 'sets/dic-screen/0.1.0'), render(HERE / 'sets/fcna/0.1.0')
        op = 'SETS: dic-screen@0.1.0\nBLOCKLIST: EX-ZZZ\n\n| Ticker | ... |\n|---|---|\n| EX-FND1 | certified |\n\nOP-Q1  an operator term\n'
        stale = r1.replace('< 30%', '< 99%')
        doc = op + stale + '\ntrailing operator note\n'
        out = recompose(doc, [r1, r2])
        t('recompose: the stale region is rewritten', r1 in out and stale not in out)
        t('recompose: a region the file lacks is appended', out.rstrip().endswith(r2.rstrip()))
        t('recompose: every byte outside the regions is kept', out.startswith(op) and '\ntrailing operator note\n' in out
          and FENCE.sub('', out).replace('\n', '') == (op + '\ntrailing operator note\n').replace('\n', ''))
        # an operator's own edition is replaced too: its id carries a `+`, and a second --into once left both texts standing
        own = [r2.replace('set:fcna@', 'set:fcna+local@').replace('SET:           fcna@', 'SET:           fcna+local@').replace('30%', n_) for n_ in ('30%', '25%')]
        two = recompose(recompose(op, own[:1]), own[1:])
        t("recompose: an operator's own edition (+local) is replaced, not added again", two.count('BEGIN -->') == 1 and own[1] in two and own[0] != own[1])
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if not argv:
        print(__doc__.split('\n\n')[1]); return 2
    try:
        if argv[0] == '--check':
            if len(argv) < 2: return 2
            return max(check(p) for p in argv[1:])
        if argv[0] == '--into':
            if len(argv) < 3: return 2
            f = Path(argv[1]); txt = f.read_text() if f.exists() else ''
            f.write_text(recompose(txt, [render(p) for p in argv[2:]]))
            print(f'recomposed {f}: {", ".join(argv[2:])}'); return 0
        sys.stdout.write('\n'.join(render(p) for p in argv))
        return 0
    except Refused as e:
        print(f'REFUSED {e}'); return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
