#!/usr/bin/env python3
"""The result bundle and the output renderers (DESIGN.md §1.4, §2.3; design/modules.md §9 row 10). Standard library only, no model.

Every output renders from one validated bundle (`section:OutputBundle`, written here as JSON `OutputBundle/1`), and a renderer
cannot add a fact, hide an unresolved criterion, change a disposition or place a trade. This file:
  build     a run's context (run id, routine, TOOLS, the evidence log, each instrument's price, typed gaps, its ticket intent,
            the digest's window, the notification route) plus each instrument's CriteriaEvaluation/1 (criteria/evaluate.py's
            output) -> the bundle. An instrument names its evaluation by `eval_file`, or, on the step-4 fixtures, by `case`
            (an id in criteria/tests/cases.json, run through the selftest's own run_case).
  validate  the bundle against §1.4's fields: at most four instruments; every E-id cited is in the evidence log, and every
            evidence line has its URL and verbatim quote; a gap is a typed N/A with no number; the AUDIT counts are derived
            from the bundle, never asserted; a ledger row's lane follows the pre-push hook's LANE2 pattern; a ticket's action
            fits its combined status (a buy or add only on a pass), a buy or add carries its investment case or the line
            `INVESTMENT CASE: off (operator's setting, <date>)` (OQ 6b), never neither; a route to central is refused whatever
            its mode; `full` needs `full_ack`; a mention is a variable NAME, never a value.
  render    four of the five outputs, each from the bundle alone: run-report, ledger-patch, ticket, digest. The fifth, the
            notification body, is `output.notify-render` (step 10d); the bundle carries its route fields (destination, body
            mode, mention variable) and validates them.
  check     parses each rendered output back and compares it with the bundle: the same facts (each set's own verdict, the
            combined status, every DIFFERS line) and the same gaps (every typed N/A, every unscreened axis) in every output,
            none missing and none added; a gap printed as a number; a number the bundle does not hold; a ticket whose action
            or state differs from the bundle's.

Usage:
  result_bundle.py build CONTEXT.json [-o BUNDLE.json]       exit 1 if the built bundle does not validate
  result_bundle.py validate BUNDLE.json
  result_bundle.py render BUNDLE.json --kind run-report|ledger-patch|ticket|digest
  result_bundle.py check BUNDLE.json [--dir D]               renders all four (or reads D/<kind>.md) and compares
  result_bundle.py --selftest                               the two fixture runs, the planted bad bundles, every check
  result_bundle.py --mutants                                every MUTANTS patch on a copy: each must fail --selftest
Exit: 0 ok · 1 invalid, a mismatch, a failed self-test or an uncaught mutant · 2 usage error
"""
import json, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / 'scripts' / 'fixtures' / 'result_bundle'
KINDS = ('run-report', 'ledger-patch', 'ticket', 'digest')
MODULE = {'run-report': 'output.run-report', 'ledger-patch': 'output.ledger-patch', 'ticket': 'output.ticket',
          'digest': 'output.digest-weekly', 'notification': 'output.notify-render'}
TYPED = ('N/A·NOTOOL', 'N/A·NOCOVER', 'N/A·NOTFOUND', 'N/A·CONFLICT', 'N/A·PAYWALL', 'N/A·NOFILING', 'N/A·NOT SOURCED')
ACTIONS = ('BUY', 'ADD', 'SELL', 'TRIM', 'HOLD', 'NO-BUY')
# OQ 6b's six parts (DESIGN.md §1.3): the kill condition is the ticket's own `kill_condition`, one source, never a copy
CASE_FIELDS = ('mechanism', 'edge_evidence', 'valuation', 'next_test', 'kill_condition', 'why_beats_core')
CASE_OFF = re.compile(r"^INVESTMENT CASE: off \(operator's setting, \d{4}-\d{2}-\d{2}\)$")
MODES = ('link-only', 'summary', 'full')
STATUS = r'[A-Z][A-Z]*(?:-[A-Z]+)*(?:·[a-z0-9+-]+(?:,[a-z0-9+-]+)*)?'
NUM = re.compile(r'(?<![\w·-])\d+(?:[.,]\d+)*')
TAG = re.compile(r'⟨([^⟩]+)⟩')


def lane2_re():
    """The one LANE2 pattern, read from the pre-push hook (harness-selftest.sh holds it equal to lane2-guard.sh's)."""
    m = re.search(r"^LANE2='([^']+)'", (ROOT / 'scripts/git-hooks/pre-push').read_text(), re.M)
    return re.compile(m.group(1))


def case_part(t, f):
    c = t.get('investment_case') if isinstance(t.get('investment_case'), dict) else {}
    return (t.get('kill_condition') if f == 'kill_condition' else c.get(f)) or ''


def case_full(t):
    return isinstance(t.get('investment_case'), dict) and all(case_part(t, f).strip() for f in CASE_FIELDS)


def klass(st):
    b = 'N/A' if st.startswith('N/A') else ('PASS' if st.startswith('PASS') else st)
    return 'pass' if b == 'PASS' else ('fail' if b == 'FAIL' else 'hold')


# ------------------------------------------------------------------------------------------------------------------ build
def _evaluate(inst, ctx_dir):
    """(CriteriaEvaluation/1, {set: version}, policy line) for one instrument."""
    if inst.get('eval_file'):
        ev = json.loads((ctx_dir / inst['eval_file']).read_text())
        return ev, inst.get('versions') or {}, inst.get('policy') or ev.get('policy')
    sys.path[:0] = [str(ROOT / 'criteria'), str(ROOT / 'criteria' / 'tests')]
    import evaluate, selftest_evaluate as st
    C = json.loads((ROOT / 'criteria/tests/cases.json').read_text())
    c = next(x for x in C['cases'] if x['id'] == inst['case'])
    e, r = st.run_case(evaluate, c, C['companies'], st.FIX)
    vers = {s: e.sets[s].version for s in e.sets}
    vers.update({o: e.overlays[o].version for o in e.overlays})
    return r, vers, ('single' if c['policy'] == 'single' else r.get('policy'))


def build(ctx, ctx_dir=FIXTURES):
    insts, gaps, patch, tickets = [], [], [], []
    for it in ctx['instruments']:
        r, vers, policy = _evaluate(it, ctx_dir)
        name = it['instrument']
        verdicts = [{'set': s, 'role': 'lead', 'status': d['status'], 'basis': d['basis']} for s, d in r.get('leads', {}).items()]
        verdicts += [{'set': s, 'role': 'overlay', 'status': d['status'], 'basis': d['basis']}
                     for s, d in (r.get('overlays') or {}).items()]
        unscr = [{'set': s, 'text': u} for s, d in list(r.get('leads', {}).items()) + list((r.get('overlays') or {}).items())
                 for u in d.get('unscreened', [])]
        differs = [{'token': d['token'], 'own': d['own'], 'basis': d['basis']} for d in r.get('differs', [])]
        sets = sorted(vers)
        rec = {'instrument': name, 'held': bool(it.get('held')), 'price': it['price'], 'sets': sets,
               'editions': ' + '.join(f'{s}@{vers[s]}' for s in sets), 'policy': policy or 'none',
               'header': r.get('header') or '', 'combined': r['combined'], 'verdicts': verdicts, 'differs': differs,
               'unscreened': unscr}
        insts.append(rec)
        gaps += [dict(g, instrument=name) for g in it.get('gaps', [])]
        tg = '⟨CALC⟩'
        old = it.get('ledger_old') or {}
        sl = 'LEDGER/screen_ledger.md'
        rows = [('Combined', r['combined'])] + [(v['set'], v['status']) for v in verdicts] + \
               [(d['token'], d['own']) for d in differs]
        for f, new in rows:
            o = old.get(f) or {}
            patch.append({'file': sl, 'key': name, 'field': f, 'old': o.get('value', '—'), 'old_tag': o.get('tag', ''),
                          'new': new, 'new_tag': tg})
        for u in unscr:
            patch.append({'file': sl, 'key': name, 'field': f'Unscreened ({u["set"]})', 'old': '—', 'old_tag': '',
                          'new': u['text'], 'new_tag': tg})
        for g in it.get('gaps', []):
            patch.append({'file': sl, 'key': name, 'field': g['field'], 'old': '—', 'old_tag': '', 'new': g['na'],
                          'new_tag': f'⟨{g["tag"]}⟩' if g.get('tag') else ''})
        t = it.get('ticket')
        if t:
            tk = {'instrument': name, 'action': t['action'], 'size': t.get('size'), 'price': it['price'],
                  'combined': r['combined'], 'sets_at_buy': rec['editions'] if t['action'] in ('BUY', 'ADD') else '—',
                  'policy_at_buy': rec['policy'] if t['action'] in ('BUY', 'ADD') else '—', 'thesis': t.get('thesis', ''),
                  'kill_condition': t.get('kill_condition', ''), 'investment_case': t.get('investment_case'),
                  'investment_case_off': t.get('investment_case_off'), 'state': t.get('state', 'PROPOSED')}
            tickets.append(tk)
            patch.append({'file': 'LEDGER/trades.md', 'key': name, 'field': 'Action', 'old': '—', 'old_tag': '',
                          'new': f'{t["action"]} ({tk["state"]})', 'new_tag': ''})
            for f, v, tg2 in (('Size', '—' if t.get('size') is None else str(t['size']), ''),
                              ('Price', f'{it["price"]["value"]:.2f}', f'⟨{it["price"]["tag"]}⟩'),
                              ('Price as_of', it['price']['as_of'], '')):
                patch.append({'file': 'LEDGER/trades.md', 'key': name, 'field': f, 'old': '—', 'old_tag': '', 'new': v,
                              'new_tag': tg2})
    run = ctx['run']
    patch.append({'file': 'LEDGER/run_log.md', 'key': run['id'], 'field': 'row', 'old': '—', 'old_tag': '',
                  'new': f'{run["routine"]} {run["today"]}', 'new_tag': ''})
    lane2 = lane2_re()
    for p in patch:
        p['lane'] = 2 if lane2.fullmatch(p['file']) else 1
    b = {'bundle': 'OutputBundle/1', 'run': run, 'tools': ctx.get('tools', []),
         'plan': {'instruments': [i['instrument'] for i in insts]}, 'evidence': ctx.get('evidence', []),
         'instruments': insts, 'gaps': gaps, 'for_determination': ctx.get('for_determination', []),
         'ledger_patch': patch, 'tickets': tickets, 'digest': ctx.get('digest', {}),
         'notification': ctx.get('notification', {}), 'investment_case_setting': ctx.get('investment_case_setting', 'required')}
    b['audit'] = audit(b)
    b['routes'] = routes(b, ctx.get('destination', 'fork'))
    return b


def audit(b):
    """The AUDIT line's counts, derived from the bundle (§B8): one cell per price, verdict, combined and gap."""
    cells = e = calc = led = na = 0
    for i in b['instruments']:
        cells += 1
        tag = (i['price'] or {}).get('tag', '')
        if tag.startswith('E'):
            e += 1
        elif tag.startswith('LEDGER'):
            led += 1
        n = len(i['verdicts']) + 1 + len(i['differs'])
        cells += n
        calc += n
    cells += len(b['gaps'])
    na += len(b['gaps'])
    rate = round(100 * (e + led + calc) / cells, 1) if cells else 0.0
    return {'cells': cells, 'E': e, 'LEDGER': led, 'CALC': calc, 'N/A': na, 'sourced_rate': rate}


def routes(b, dest):
    lanes = {'run-report': 1, 'ledger-patch': max([p['lane'] for p in b['ledger_patch']] or [1]), 'ticket': 2, 'digest': 1}
    rs = [{'output': k, 'module': MODULE[k], 'destination': dest, 'lane': lanes[k], 'privacy': 'private'} for k in KINDS]
    n = b.get('notification') or {}
    if n:
        rs.append({'output': 'notification', 'module': MODULE['notification'], 'destination': n.get('destination'),
                   'lane': None, 'privacy': 'private'})
    return rs


# --------------------------------------------------------------------------------------------------------------- validate
def tags_in(x):
    if isinstance(x, dict):
        return [t for v in x.values() for t in tags_in(v)]
    if isinstance(x, list):
        return [t for v in x for t in tags_in(v)]
    if isinstance(x, str):
        return [p.strip() for m in TAG.findall(x) for p in m.split(',')]
    return []


def validate(b):
    errs = []
    if b.get('bundle') != 'OutputBundle/1':
        errs.append('not an OutputBundle/1')
    if len(b['instruments']) > 4:
        errs.append(f'{len(b["instruments"])} instruments in one bundle: four per pass, never more (invariant 2)')
    eids = [x.get('eid') for x in b['evidence']]
    if len(set(eids)) != len(eids):
        errs.append('an E-id appears twice in the evidence log')
    for x in b['evidence']:
        if not (x.get('url') and x.get('quote')):
            errs.append(f'{x.get("eid")}: an evidence line needs its URL and its verbatim quote')
    cited = [i['price'].get('tag') for i in b['instruments'] if i.get('price')] + \
            [g.get('tag') for g in b['gaps'] if g.get('tag')] + [t['price'].get('tag') for t in b['tickets']] + tags_in(b['ledger_patch'])
    for t in cited:
        if t and t.startswith('E') and t not in eids:
            errs.append(f'{t} is cited and is not in the evidence log')
        elif t and not (t.startswith('E') or t.startswith('LEDGER:') or t == 'CALC'):
            errs.append(f'tag {t!r}: only an E-id, ⟨LEDGER:run⟩ or ⟨CALC⟩ (check 4)')
    for i in b['instruments']:
        p = i.get('price') or {}
        if not (isinstance(p.get('value'), (int, float)) and p.get('tag') and p.get('as_of')):
            errs.append(f'{i["instrument"]}: a price needs its value, its tag and its as_of')
    for g in b['gaps']:
        if g.get('na') not in TYPED:
            errs.append(f'{g["instrument"]} {g.get("field")}: a gap is a typed N/A, not {g.get("na")!r}')
        if 'value' in g or NUM.search(g.get('na') or ''):
            errs.append(f'{g["instrument"]} {g.get("field")}: a gap carries no number')
    if b.get('audit') != audit(b):
        errs.append(f'AUDIT {b.get("audit")} is asserted, not derived: the bundle gives {audit(b)}')
    lane2 = lane2_re()
    for p in b['ledger_patch']:
        want = 2 if lane2.fullmatch(p['file']) else 1
        if p.get('lane') != want:
            errs.append(f'{p["file"]} {p["key"]} {p["field"]}: lane {p.get("lane")}, the LANE2 pattern says {want}')
    comb = {i['instrument']: i for i in b['instruments']}
    setting = b.get('investment_case_setting', 'required')
    for t in b['tickets']:
        i, a = comb.get(t['instrument']), t['action']
        if i is None:
            errs.append(f'ticket for {t["instrument"]}, which no instrument in the bundle carries'); continue
        if a not in ACTIONS:
            errs.append(f'{t["instrument"]}: action {a!r} is not one of {ACTIONS}')
        if t['combined'] != i['combined']:
            errs.append(f'{t["instrument"]}: the ticket reads {t["combined"]}, the screen {i["combined"]}')
        if a in ('BUY', 'ADD') and klass(i['combined']) != 'pass':
            errs.append(f'{t["instrument"]}: {a} on {i["combined"]}: a buy or add only on a pass (hold, never add)')
        if (a == 'BUY' and i['held']) or (a in ('ADD', 'SELL', 'TRIM', 'HOLD') and not i['held']):
            errs.append(f'{t["instrument"]}: {a} does not fit held={i["held"]}')
        if a in ('BUY', 'ADD'):
            off, full = t.get('investment_case_off'), case_full(t)
            if setting == 'required' and not full:
                errs.append(f'{t["instrument"]}: {a} without its investment case, all six parts ({", ".join(CASE_FIELDS)})')
            if setting != 'required' and not (off and CASE_OFF.match(off)):
                errs.append(f'{t["instrument"]}: {a} with the setting off and no line `INVESTMENT CASE: off (operator\'s setting, <date>)` (a case beside it does not replace the line)')
            if setting == 'required' and off:
                errs.append(f'{t["instrument"]}: the case is required, so no ticket carries the off line')
            if t['sets_at_buy'] == '—' or t['policy_at_buy'] == '—':
                errs.append(f'{t["instrument"]}: a buy or add records its Sets at buy and Policy at buy')
        if t.get('state') not in ('PROPOSED', 'APPROVED'):
            errs.append(f'{t["instrument"]}: state {t.get("state")!r}: PROPOSED or APPROVED (routine_B.md rule 3)')
    want = {'run-report': 1, 'ticket': 2, 'digest': 1, 'ledger-patch': max([p['lane'] for p in b['ledger_patch']] or [1])}
    for r in b['routes']:
        if r.get('destination') == 'central':
            errs.append(f'route {r["output"]} -> central: refused whatever its mode (OQ 10c)')
        if r['output'] in want and r.get('lane') != want[r['output']]:
            errs.append(f'route {r["output"]}: lane {r.get("lane")}, {want[r["output"]]} by §1.4')
        if r.get('privacy') != 'private':
            errs.append(f'route {r["output"]}: every output never leaves the fork (privacy private)')
    n = b.get('notification') or {}
    if n:
        if n.get('body_mode') not in MODES:
            errs.append(f'notification body mode {n.get("body_mode")!r}: a mode that cannot be established is link-only')
        if n.get('body_mode') == 'full' and not n.get('full_ack'):
            errs.append('notification: full needs full_ack')
        if not re.fullmatch(r'[A-Z][A-Z0-9_]*', n.get('mention_variable') or ''):
            errs.append('notification: the mention is a variable NAME, never a handle or a value')
    return errs


# ----------------------------------------------------------------------------------------------------------------- render
def fmt_price(p):
    return f'{p["value"]:.2f} ⟨{p["tag"]}⟩'


def all_sets(b):
    return sorted({s for i in b['instruments'] for s in i['sets']})


def verdict_of(i, s):
    v = next((v for v in i['verdicts'] if v['set'] == s), None)
    if v:
        return v['status']
    return '— (fills)' if s in i['sets'] else '—'


def render_run_report(b):
    run, sets = b['run'], all_sets(b)
    out = [f'# RUN {run["id"]} ({run["routine"]})', '', '```', f'RUN_ID:  {run["id"]}', f'TODAY:   {run["today"]}', '```', '']
    out += ['## In force']
    for i in b['instruments']:
        out.append(f'- {i["instrument"]}: {i["header"] or ("SETS: " + i["editions"] + " · POLICY: " + i["policy"])}')
    out += ['', '## TOOLS (§B1)', ' · '.join(f'`{t}`' for t in b['tools']) or 'none', '',
            '## Screen (per-set verdicts, each set alone; criteria/evaluate.py)',
            '| Instrument | Price | as_of | ' + ' | '.join(sets) + ' | COMBINED | Basis |',
            '|---|---|---|' + '---|' * len(sets) + '---|---|']
    for i in b['instruments']:
        basis = '; '.join(dict.fromkeys(v['basis'] for v in i['verdicts'] if klass(v['status']) != 'pass')) or '—'
        out.append(f'| {i["instrument"]} | {fmt_price(i["price"])} | {i["price"]["as_of"]} | ' +
                   ' | '.join(verdict_of(i, s) for s in sets) + f' | {i["combined"]} | {basis} |')
    out += ['', '### DIFFERS']
    dl = [f'- {i["instrument"]} {d["token"]} (own result {d["own"]}): {d["basis"]}' for i in b['instruments'] for d in i['differs']]
    out += dl or ['none']
    out += ['', '## Typed gaps']
    gl = [f'- {g["instrument"]} · {g["field"]} · {g["na"]} · {g["why"]}' for g in b['gaps']]
    gl += [f'- {i["instrument"]} · unscreened · {u["set"]} · {u["text"]}' for i in b['instruments'] for u in i['unscreened']]
    out += gl or ['none']
    out += ['', '## Evidence log']
    out += [f'- {x["eid"]} {x["url"]} ({x.get("as_of", "")}): "{x["quote"]}"' for x in b['evidence']] or ['none']
    out += ['', '## FOR DETERMINATION (§C5)']
    out += [f'- {d["term"]} · affects {d["affects"]} · {d["status"]}' for d in b['for_determination']] or ['none']
    a = b['audit']
    out += ['', f'`AUDIT — cells: {a["cells"]} | E-tagged: {a["E"]} | LEDGER: {a["LEDGER"]} | CALC: {a["CALC"]} | '
                f'N/A: {a["N/A"]} | sourced-rate: {a["sourced_rate"]}%`', '', f'run_usable: {str(not validate(b)).lower()}', '']
    return '\n'.join(out)


def render_ledger_patch(b):
    out = [f'# LEDGER PATCH — {b["run"]["id"]}', '', 'Lane 2 rows go to a pull request; Lane 1 rows to main.', '',
           '| File | Key | Field | Old | New | Tag | Lane |', '|---|---|---|---|---|---|---|']
    for p in b['ledger_patch']:
        old = f'{p["old"]} {p["old_tag"]}'.strip()
        out.append(f'| {p["file"]} | {p["key"]} | {p["field"]} | {old} | {p["new"]} | {p["new_tag"] or "—"} | {p["lane"]} |')
    return '\n'.join(out) + '\n'


def render_ticket(b):
    out = [f'# TICKETS — {b["run"]["id"]}', '', '> Analysis, not advice. The system places no orders; a human reads and places these.', '']
    by = {i['instrument']: i for i in b['instruments']}
    for t in b['tickets']:
        i = by[t['instrument']]
        out += [f'## Ticket — {t["instrument"]}', f'- Action: {t["action"]}', f'- State: {t["state"]}',
                f'- Size: {t["size"] if t["size"] is not None else "—"}',
                f'- Price: {fmt_price(t["price"])} as_of {t["price"]["as_of"]}', f'- Combined: {t["combined"]}',
                '- Each set alone: ' + ('; '.join(f'{v["set"]} {v["status"]}' for v in i['verdicts']) or 'none'),
                '- DIFFERS: ' + ('; '.join(f'{d["token"]} (own result {d["own"]})' for d in i['differs']) or 'none'),
                f'- Sets at buy: {t["sets_at_buy"]}', f'- Policy at buy: {t["policy_at_buy"]}',
                f'- Thesis: {t["thesis"] or "—"}', f'- Kill condition: {t["kill_condition"] or "—"}']
        if t['action'] in ('BUY', 'ADD'):
            if b.get('investment_case_setting', 'required') != 'required':
                out.append(f'- {t.get("investment_case_off") or "INVESTMENT CASE: MISSING"}')
            if case_full(t):
                out += ['- Investment case:'] + [f'  - {f}: {case_part(t, f)}' for f in CASE_FIELDS]
            elif b.get('investment_case_setting', 'required') == 'required':
                out.append('- INVESTMENT CASE: MISSING')
        out.append('### Unverified lines')
        ul = [f'- {g["field"]}: {g["na"]} — {g["why"]}' for g in b['gaps'] if g['instrument'] == t['instrument']]
        ul += [f'- unscreened ({u["set"]}): {u["text"]}' for u in i['unscreened']]
        out += (ul or ['none']) + ['']
    return '\n'.join(out)


def render_digest(b):
    d, run = b['digest'], b['run']
    w = d.get('window') or ['', '']
    out = [f'# Brief — {run["today"]}', '', f'Window: {w[0]} to {w[1]}.', '', '## Did each routine run']
    out += [f'- {k}: {v}' for k, v in (d.get('routines') or {}).items()] or ['- none recorded']
    out += ['', '## Needs you']
    out += [f'- {x["item"]} (since {x["date"]})' for x in d.get('needs_human', [])] or ['- nothing']
    out += ['', '## Screen results']
    for i in b['instruments']:
        each = '; '.join(f'`{v["set"]}` alone: {v["status"]}' for v in i['verdicts']) or 'no set result'
        dif = '; '.join(f'{x["token"]} (own result {x["own"]})' for x in i['differs']) or 'none'
        out.append(f'- **{i["instrument"]}**: {i["combined"]}. {each}. Differs: {dif}. '
                   f'Price {fmt_price(i["price"])} as of {i["price"]["as_of"]}.')
    out += ['', '## Not checked']
    nl = [f'- {g["instrument"]}, {g["field"]}: {g["na"]} ({g["why"]})' for g in b['gaps']]
    nl += [f'- {i["instrument"]}, unscreened under `{u["set"]}`: {u["text"]}' for i in b['instruments'] for u in i['unscreened']]
    out += nl or ['- nothing']
    out += ['', '## Sources'] + [f'- {x["eid"]}: {x["url"]}' for x in b['evidence']]
    return '\n'.join(out) + '\n'


RENDER = {'run-report': render_run_report, 'ledger-patch': render_ledger_patch, 'ticket': render_ticket, 'digest': render_digest}


def render(b, kind):
    return RENDER[kind](b)


# ------------------------------------------------------------------------------------------------------------------ check
def bundle_facts(b):
    f = set()
    for i in b['instruments']:
        f.add(('combined', i['instrument'], i['combined']))
        f |= {('verdict', i['instrument'], v['set'], v['status']) for v in i['verdicts']}
        f |= {('differs', i['instrument'], d['token'], d['own']) for d in i['differs']}
    return f


def bundle_gaps(b):
    g = {('na', x['instrument'], x['field'], x['na']) for x in b['gaps']}
    g |= {('unscreened', i['instrument'], u['set'], u['text']) for i in b['instruments'] for u in i['unscreened']}
    return g


def _cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def parse_run_report(t):
    facts, gaps, errs, sec, hdr = set(), set(), [], None, None
    for ln in t.splitlines():
        if ln.startswith('#'):
            sec = ln.lstrip('# ').split(' ')[0]; hdr = None; continue
        if sec == 'Screen' and ln.startswith('|') and not ln.startswith('|---'):
            c = _cells(ln)
            if hdr is None:
                hdr = c; continue
            inst = c[0]
            for h, v in zip(hdr[3:-2], c[3:-2]):
                if re.fullmatch(STATUS, v):
                    facts.add(('verdict', inst, h, v))
            facts.add(('combined', inst, c[-2]))
        elif sec == 'DIFFERS' and ln.startswith('- '):
            m = re.match(r'- (\S+) (DIFFERS·\S+) \(own result (' + STATUS + r')\)', ln)
            if m: facts.add(('differs', m.group(1), m.group(2), m.group(3)))
        elif sec == 'Typed' and ln.startswith('- ') and ln != '- none' and ln != 'none':
            p = ln[2:].split(' · ')
            if p[1] == 'unscreened':
                gaps.add(('unscreened', p[0], p[2], ' · '.join(p[3:])))
            elif p[2].startswith('N/A·'):
                gaps.add(('na', p[0], p[1], p[2]))
            else:
                errs.append(f'run-report: the gap {p[0]} {p[1]} is printed as {p[2]!r}, not a typed N/A')
    return facts, gaps, errs


def parse_ledger_patch(t):
    facts, gaps, errs = set(), set(), []
    for ln in t.splitlines():
        if not ln.startswith('| LEDGER/screen_ledger.md'):
            continue
        c = _cells(ln)
        key, field, new = c[1], c[2], c[4]
        if field == 'Combined':
            facts.add(('combined', key, new))
        elif field.startswith('DIFFERS·'):
            facts.add(('differs', key, field, new))
        elif field.startswith('Unscreened ('):
            gaps.add(('unscreened', key, field[len('Unscreened ('):-1], new))
        elif new.startswith('N/A·'):
            gaps.add(('na', key, field, new))
        elif re.fullmatch(STATUS, new):
            facts.add(('verdict', key, field, new))
        else:
            errs.append(f'ledger-patch: {key} {field} holds {new!r}: neither a status nor a typed N/A')
    return facts, gaps, errs


def parse_ticket(t):
    facts, gaps, errs, inst, sec, tk = set(), set(), [], None, None, {}
    for ln in t.splitlines():
        m = re.match(r'## Ticket — (\S+)', ln)
        if m:
            inst, sec = m.group(1), 'main'; tk[inst] = {}; continue
        if ln.startswith('### Unverified'):
            sec = 'gaps'; continue
        if inst is None or not (ln.startswith('- ') or ln.startswith('  - ')):
            continue
        if sec == 'main' and ln.startswith('- '):
            k, _, v = ln[2:].partition(': ')
            if k == 'Combined':
                facts.add(('combined', inst, v))
            elif k == 'Each set alone' and v != 'none':
                for x in v.split('; '):
                    s, st = x.rsplit(' ', 1); facts.add(('verdict', inst, s, st))
            elif k == 'DIFFERS' and v != 'none':
                for x in v.split('; '):
                    m2 = re.match(r'(DIFFERS·\S+) \(own result (' + STATUS + r')\)', x)
                    facts.add(('differs', inst, m2.group(1), m2.group(2)))
            elif k in ('Action', 'State'):
                tk[inst][k] = v
            elif CASE_OFF.match(ln[2:]):
                tk[inst]['off'] = True
        elif sec == 'main' and ln.startswith('  - '):
            tk[inst].setdefault('parts', set()).add(ln[4:].split(':')[0])
        elif ln != '- none' and ln != 'none':
            m3 = re.match(r'- unscreened \((\S+)\): (.*)$', ln)
            if m3:
                gaps.add(('unscreened', inst, m3.group(1), m3.group(2))); continue
            f, _, rest = ln[2:].partition(': ')
            na = rest.split(' — ')[0]
            if na.startswith('N/A·'):
                gaps.add(('na', inst, f, na))
            else:
                errs.append(f'ticket: the gap {inst} {f} is printed as {na!r}, not a typed N/A')
    return facts, gaps, errs, tk


def parse_digest(t):
    facts, gaps, errs, sec = set(), set(), [], None
    for ln in t.splitlines():
        if ln.startswith('## '):
            sec = ln[3:]; continue
        if sec == 'Screen results' and ln.startswith('- **'):
            m = re.match(r'- \*\*(\S+)\*\*: (' + STATUS + r')\. (.*?)\. Differs: (.*?)\. Price ', ln)
            if not m:
                errs.append(f'digest: unreadable line {ln[:60]!r}'); continue
            inst = m.group(1); facts.add(('combined', inst, m.group(2)))
            for x in re.findall(r'`([^`]+)` alone: (' + STATUS + ')', m.group(3)):
                facts.add(('verdict', inst, x[0], x[1]))
            for x in re.findall(r'(DIFFERS·\S+) \(own result (' + STATUS + r')\)', m.group(4)):
                facts.add(('differs', inst, x[0], x[1]))
        elif sec == 'Not checked' and ln.startswith('- ') and ln != '- nothing':
            m = re.match(r'- (\S+), unscreened under `([^`]+)`: (.*)$', ln)
            if m:
                gaps.add(('unscreened', m.group(1), m.group(2), m.group(3))); continue
            m = re.match(r'- (\S+), (.+?): (\S+(?: SOURCED)?) \(', ln)
            if m and m.group(3).startswith('N/A·'):
                gaps.add(('na', m.group(1), m.group(2), m.group(3)))
            else:
                errs.append(f'digest: a gap line not printed as a typed N/A: {ln[:70]!r}')
    return facts, gaps, errs


def bundle_numbers(b):
    s = json.dumps(b, ensure_ascii=False)
    nums = set(NUM.findall(s))
    for i in b['instruments']:
        nums.add(f'{i["price"]["value"]:.2f}')
    return nums


def bundle_values(b, kind):
    """Each number tied to its instrument and field: price with its tag, its as_of, and a ticket's size."""
    v = set()
    if kind in ('run-report', 'digest'):
        for i in b['instruments']:
            v |= {('price', i['instrument'], f'{i["price"]["value"]:.2f}', i['price']['tag']), ('as_of', i['instrument'], i['price']['as_of'])}
    else:
        for t in b['tickets']:
            v |= {('price', t['instrument'], f'{t["price"]["value"]:.2f}', t['price']['tag']),
                  ('as_of', t['instrument'], t['price']['as_of']),
                  ('size', t['instrument'], '—' if t['size'] is None else str(t['size']))}
    return v


def parse_values(kind, t):
    v, inst = set(), None
    for ln in t.splitlines():
        if kind == 'run-report':
            m = re.match(r'\| (EX-\S+) \| (\S+) ⟨([^⟩]+)⟩ \| (\S+) \|', ln)
            if m: v |= {('price', m.group(1), m.group(2), m.group(3)), ('as_of', m.group(1), m.group(4))}
        elif kind == 'digest':
            m = re.match(r'- \*\*(\S+)\*\*: .* Price (\S+) ⟨([^⟩]+)⟩ as of (\S+)\.$', ln)
            if m: v |= {('price', m.group(1), m.group(2), m.group(3)), ('as_of', m.group(1), m.group(4))}
        elif kind == 'ticket':
            m = re.match(r'## Ticket — (\S+)', ln)
            if m: inst = m.group(1)
            m = re.match(r'- Price: (\S+) ⟨([^⟩]+)⟩ as_of (\S+)$', ln)
            if m and inst: v |= {('price', inst, m.group(1), m.group(2)), ('as_of', inst, m.group(3))}
            m = re.match(r'- Size: (\S+)$', ln)
            if m and inst: v.add(('size', inst, m.group(1)))
        elif ln.startswith('| LEDGER/trades.md'):
            c = _cells(ln)
            if c[2] == 'Price':
                v.add(('price', c[1], c[4], c[5].strip('⟨⟩')))
            elif c[2] == 'Price as_of':
                v.add(('as_of', c[1], c[4]))
            elif c[2] == 'Size':
                v.add(('size', c[1], c[4]))
    return v


def check(b, outs):
    """Each output against the bundle. Returns a list of mismatches (empty = the same facts and gaps everywhere)."""
    errs, bf, bg, bn = [], bundle_facts(b), bundle_gaps(b), bundle_numbers(b)
    for kind in KINDS:
        t = outs[kind]
        if kind == 'ticket':
            f, g, e, tk = parse_ticket(t)
            # a ticket exists for an instrument only where the bundle carries one; its facts and gaps are those instruments'
            have = {x['instrument'] for x in b['tickets']}
            want_f = {x for x in bf if x[1] in have}
            want_g = {x for x in bg if x[1] in have}
            for x in b['tickets']:
                got = tk.get(x['instrument'], {})
                if got.get('Action') != x['action']:
                    e.append(f'ticket {x["instrument"]}: action {got.get("Action")!r}, the bundle {x["action"]!r}')
                if got.get('State') != x['state']:
                    e.append(f'ticket {x["instrument"]}: state {got.get("State")!r}, the bundle {x["state"]!r}')
                if got.get('Action') in ('BUY', 'ADD') and klass(x['combined']) != 'pass':
                    e.append(f'ticket {x["instrument"]}: a {got.get("Action")} rendered on {x["combined"]}')
                if x['action'] in ('BUY', 'ADD'):
                    if b.get('investment_case_setting', 'required') != 'required' and not got.get('off'):
                        e.append(f'ticket {x["instrument"]}: {x["action"]} with the setting off and no off line')
                    if b.get('investment_case_setting', 'required') == 'required' and got.get('parts', set()) != set(CASE_FIELDS):
                        e.append(f'ticket {x["instrument"]}: case parts {sorted(got.get("parts", set()))}, all six required')
            if 'INVESTMENT CASE: MISSING' in t:
                e.append('ticket: a buy or add rendered without its case or the off line')
        else:
            f, g, e = {'run-report': parse_run_report, 'ledger-patch': parse_ledger_patch, 'digest': parse_digest}[kind](t)
            want_f, want_g = bf, bg
        errs += e
        for x in sorted(want_f - f):
            errs.append(f'{kind}: fact missing {x}')
        for x in sorted(f - want_f):
            errs.append(f'{kind}: fact added {x}')
        for x in sorted(want_g - g):
            errs.append(f'{kind}: gap missing (an unresolved criterion hidden) {x}')
        for x in sorted(g - want_g):
            errs.append(f'{kind}: gap added {x}')
        want_v, got_v = bundle_values(b, kind), parse_values(kind, t)
        for x in sorted(want_v - got_v):
            errs.append(f'{kind}: number missing or moved {x}')
        for x in sorted(got_v - want_v):
            errs.append(f'{kind}: number not the bundle\'s for that instrument and field {x}')
        extra = sorted(set(NUM.findall(t)) - bn)
        if extra:
            errs.append(f'{kind}: numbers the bundle does not hold: {extra[:5]}')
    return errs


def render_all(b):
    return {k: render(b, k) for k in KINDS}


# --------------------------------------------------------------------------------------------------------------- selftest
def load_fixture(name):
    return json.loads((FIXTURES / name).read_text())


def selftest():
    ok = n = 0

    def t(label, cond):
        nonlocal ok, n
        n += 1; ok += bool(cond)
        print(f'  {"ok " if cond else "BAD"} {label}')

    built = {}
    for name in ('context_W.json', 'context_Q.json'):
        b = build(load_fixture(name))
        built[name] = b
        v = validate(b)
        t(f'{name}: the bundle validates ({len(b["instruments"])} instruments, {len(b["gaps"])} typed gaps, '
          f'{sum(len(i["unscreened"]) for i in b["instruments"])} unscreened)', not v or print('     ', v[:3]))
        outs = render_all(b)
        t(f'{name}: rendering twice gives the same bytes', outs == render_all(b))
        e = check(b, outs)
        t(f'{name}: the same facts and gaps in all four outputs ({len(bundle_facts(b))} facts, {len(bundle_gaps(b))} gaps)',
          not e or print('     ', e[:4]))
        for k in KINDS:
            f = {'run-report': parse_run_report, 'ledger-patch': parse_ledger_patch, 'digest': parse_digest,
                 'ticket': parse_ticket}[k](outs[k])
            t(f'{name} {k}: reads back non-empty facts', bool(f[0]))
    W, Q = built['context_W.json'], built['context_Q.json']
    # the step-4 fixtures' own results reach every output. The code names no publisher: EX-CO4's second set (the one
    # beside dic-screen) is read from its case in criteria/tests/cases.json, which must hold exactly those two sets.
    co4 = next(c for c in json.loads((ROOT / 'criteria/tests/cases.json').read_text())['cases'] if c['id'] == 'ex-co4-all')
    co4_other = next(x for x in co4['sets'] if x != 'dic-screen')
    t(f'W: EX-CO4 is SPLIT·dic-screen, its dic-screen alone FAIL, its {co4_other} alone PASS (case ex-co4-all)',
      len(co4['sets']) == 2 and 'dic-screen' in co4['sets'] and
      {('combined', 'EX-CO4', 'SPLIT·dic-screen'), ('verdict', 'EX-CO4', 'dic-screen', 'FAIL'),
       ('verdict', 'EX-CO4', co4_other, 'PASS')} <= bundle_facts(W))
    t('W: EX-CO6 carries DIFFERS·dic-screen:B2 with its own FAIL (case ex-co6-wf)',
      ('differs', 'EX-CO6', 'DIFFERS·dic-screen:B2', 'FAIL') in bundle_facts(W))
    t('W: EX-CO9 lists aaoifi-ss21\'s unscreened B7 as a gap (case ex-co9-nested)',
      any(g[0] == 'unscreened' and g[1] == 'EX-CO9' and g[2] == 'aaoifi-ss21' for g in bundle_gaps(W)))
    t('Q: EX-ETH5 overlays-only reads ACTIVITY-UNRESOLVED with its header (case ex-eth5-stale)',
      any(i['instrument'] == 'EX-ETH5' and i['combined'] == 'ACTIVITY-UNRESOLVED' and 'overlays only' in i['header']
          for i in Q['instruments']))
    rr = render(W, 'run-report')
    t('run report: the AUDIT line is derived and run_usable is true', 'run_usable: true' in rr and
      f'cells: {W["audit"]["cells"]} ' in rr)
    t('ticket (setting on): the BUY prints all six case parts, the kill condition among them',
      all(f'  - {f}:' in render(W, 'ticket') for f in CASE_FIELDS) and len(CASE_FIELDS) == 6)
    bq2 = json.loads(json.dumps(Q))
    next(x for x in bq2['tickets'] if x['instrument'] == 'EX-CO1')['investment_case'] = dict(
        next(x for x in W['tickets'] if x['instrument'] == 'EX-CO6')['investment_case'])
    t('ticket (setting off): a BUY that also carries a case still prints the off line, and validates',
      not validate(bq2) and re.search(r"^- INVESTMENT CASE: off \(operator's setting, 2027-01-02\)$", render(bq2, 'ticket'), re.M)
      and not check(bq2, render_all(bq2)))
    bq3 = json.loads(json.dumps(bq2)); next(x for x in bq3['tickets'] if x['instrument'] == 'EX-CO1')['investment_case_off'] = None
    t('refused: setting off, a BUY carrying a case and no off line', any('setting off and no line' in x for x in validate(bq3)))
    t('every output ties each price, as_of and size to its instrument (W and Q)',
      all(bundle_values(x, k) == parse_values(k, render(x, k)) for x in (W, Q) for k in KINDS))
    t("ticket (setting off): the BUY prints INVESTMENT CASE: off (operator's setting, <date>)",
      re.search(r"^- INVESTMENT CASE: off \(operator's setting, \d{4}-\d{2}-\d{2}\)$", render(Q, 'ticket'), re.M))
    t('ledger patch: screen_ledger and trades rows are Lane 2, the run_log row Lane 1',
      all(p['lane'] == (1 if p['file'] == 'LEDGER/run_log.md' else 2) for p in W['ledger_patch']))

    # planted bundles: each must be refused by validate
    def planted(label, mut, want):
        b = json.loads(json.dumps(W)); mut(b)
        e = validate(b)
        t(f'refused: {label}', any(want in x for x in e) or print('      got', e[:3]))
    tk = lambda b, inst: next(x for x in b['tickets'] if x['instrument'] == inst)
    planted('a fifth instrument', lambda b: b['instruments'].append(dict(b['instruments'][0], instrument='EX-CO99')), 'four per pass')
    planted('a price citing an E-id not in the log', lambda b: b['instruments'][0]['price'].update(tag='E99'), 'not in the evidence log')
    planted('an evidence line with no quote', lambda b: b['evidence'][0].update(quote=''), 'verbatim quote')
    planted('a gap holding a number', lambda b: b['gaps'][0].update(na='0.0%'), 'typed N/A')
    planted('an AUDIT asserted higher than the bundle gives', lambda b: b['audit'].update(sourced_rate=100.0), 'asserted, not derived')
    planted('a screen_ledger row on Lane 1', lambda b: b['ledger_patch'][0].update(lane=1), 'LANE2 pattern says 2')
    planted('a BUY on SPLIT·dic-screen', lambda b: tk(b, 'EX-CO4').update(action='BUY'), 'only on a pass')
    planted('a BUY with the case required and missing', lambda b: tk(b, 'EX-CO6').update(investment_case=None), 'without its investment case')
    planted('a BUY with the off line while the case is required',
            lambda b: tk(b, 'EX-CO6').update(investment_case_off="INVESTMENT CASE: off (operator's setting, 2027-01-02)"), 'no ticket carries the off line')
    planted('a ticket whose combined differs from the screen', lambda b: tk(b, 'EX-CO9').update(combined='PASS'), 'the screen')
    planted('a route to central', lambda b: b['routes'][0].update(destination='central'), 'refused whatever its mode')
    planted('a ticket route on Lane 1', lambda b: next(r for r in b['routes'] if r['output'] == 'ticket').update(lane=1), 'lane 1, 2')
    planted('full with no full_ack', lambda b: b['notification'].update(body_mode='full', full_ack=None), 'full needs full_ack')
    planted('a mention that is a handle, not a variable', lambda b: b['notification'].update(mention_variable='@someone'), 'variable NAME')
    planted('a BUY whose kill condition is blank (the case\'s sixth part)', lambda b: tk(b, 'EX-CO6').update(kill_condition=''), 'all six parts')
    planted('a ticket state that is neither PROPOSED nor APPROVED', lambda b: tk(b, 'EX-CO6').update(state='PLACED'), 'PROPOSED or APPROVED')
    bq = json.loads(json.dumps(Q)); tk(bq, 'EX-CO1')['investment_case_off'] = None
    t('refused: setting off, a BUY with neither the case nor the off line',
      any('setting off and no line' in x for x in validate(bq)))
    # planted outputs: each must fail check
    def bad_out(label, kind, f, want):
        outs = render_all(W); outs[kind] = f(outs[kind])
        e = check(W, outs)
        t(f'caught: {label}', any(want in x for x in e) or print('      got', e[:3]))
    bad_out('the digest drops a set\'s verdict', 'digest', lambda s: s.replace(f'; `{co4_other}` alone: PASS', '', 1), 'fact missing')
    bad_out('the run report prints a gap as a number', 'run-report',
            lambda s: re.sub(r'(- EX-CO\d · [^·]+ · )N/A·\w+', r'\g<1>0.0%', s, count=1), 'not a typed N/A')
    bad_out('the ledger patch hides an unscreened axis', 'ledger-patch',
            lambda s: '\n'.join(l for l in s.splitlines() if '| Unscreened (aaoifi-ss21)' not in l), 'gap missing')
    bad_out('the ticket changes a disposition', 'ticket', lambda s: s.replace('- Combined: FAIL', '- Combined: PASS', 1), 'fact')
    bad_out('the ticket turns a NO-BUY into a BUY', 'ticket', lambda s: s.replace('- Action: NO-BUY', '- Action: BUY', 1), 'action')
    bad_out('the digest adds a number', 'digest', lambda s: s.replace('## Sources', 'Up 77.7% this week.\n\n## Sources'), 'numbers the bundle')
    bad_out('the digest prints every instrument with the first one\'s price', 'digest',
            lambda s: re.sub(r'Price \S+ ⟨[^⟩]+⟩', 'Price 10.00 ⟨E2⟩', s), 'number')
    bad_out('the run report prints the run date as each price\'s as_of', 'run-report',
            lambda s: s.replace('| 2027-01-07 |', '| 2027-01-08 |'), 'number')
    bad_out('every ticket prints the first ticket\'s size', 'ticket', lambda s: re.sub(r'- Size: \S+', '- Size: —', s), 'number')
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


# Each patch breaks one rule in a copy of this file; --selftest on that copy must fail (a BAD line).
MUTANTS = {
    'drop-fact': ("        each = '; '.join(f'`{v[\"set\"]}` alone: {v[\"status\"]}' for v in i['verdicts']) or 'no set result'",
                  "        each = '; '.join(f'`{v[\"set\"]}` alone: {v[\"status\"]}' for v in i['verdicts'][:1]) or 'no set result'"),
    'gap-as-number': ("    gl = [f'- {g[\"instrument\"]} · {g[\"field\"]} · {g[\"na\"]} · {g[\"why\"]}' for g in b['gaps']]",
                      "    gl = [f'- {g[\"instrument\"]} · {g[\"field\"]} · 0.0% ⟨CALC⟩ · {g[\"why\"]}' for g in b['gaps']]"),
    'hide-unresolved': ("        for u in unscr:\n            patch.append(", "        for u in unscr[:0]:\n            patch.append("),
    'change-disposition': ("f'- Combined: {t[\"combined\"]}',", "f'- Combined: {\"PASS\" if t[\"action\"] == \"NO-BUY\" else t[\"combined\"]}',"),
    'add-fact': ("    return '— (fills)' if s in i['sets'] else '—'", "    return 'PASS' if s in i['sets'] else '—'"),
    'place-trade': ("f'- Action: {t[\"action\"]}',", "f'- Action: {\"BUY\" if t[\"action\"] == \"NO-BUY\" else t[\"action\"]}',"),
    'approve-ticket': ("f'- State: {t[\"state\"]}',", "f'- State: APPROVED',"),
    'investment-case-line-missing': ("                out.append(f'- {t.get(\"investment_case_off\") or \"INVESTMENT CASE: MISSING\"}')",
                        "                pass"),
    'dangling-eid': ("        if t and t.startswith('E') and t not in eids:", "        if False:"),
    'route-to-central': ("        if r.get('destination') == 'central':", "        if False:"),
    'buy-on-hold': ("        if a in ('BUY', 'ADD') and klass(i['combined']) != 'pass':", "        if False:"),
    'case-not-required': ("            if setting == 'required' and not full:", "            if False:"),
    'asserted-audit': ("    if b.get('audit') != audit(b):", "    if False:"),
    'lane-ignored': ("        if p.get('lane') != want:", "        if False:"),
    'kill-dropped': ("CASE_FIELDS = ('mechanism', 'edge_evidence', 'valuation', 'next_test', 'kill_condition', 'why_beats_core')",
                     "CASE_FIELDS = ('mechanism', 'edge_evidence', 'valuation', 'next_test', 'why_beats_core')"),
    'digest-first-price': ("                   f'Price {fmt_price(i[\"price\"])} as of {i[\"price\"][\"as_of\"]}.')",
                           "                   f'Price {fmt_price(b[\"instruments\"][0][\"price\"])} as of {i[\"price\"][\"as_of\"]}.')"),
    'asof-run-date': ("        out.append(f'| {i[\"instrument\"]} | {fmt_price(i[\"price\"])} | {i[\"price\"][\"as_of\"]} | ' +",
                      "        out.append(f'| {i[\"instrument\"]} | {fmt_price(i[\"price\"])} | {b[\"run\"][\"today\"]} | ' +"),
    'ticket-first-size': ("                f'- Size: {t[\"size\"] if t[\"size\"] is not None else \"—\"}',",
                          "                f'- Size: {b[\"tickets\"][0][\"size\"] if b[\"tickets\"][0][\"size\"] is not None else \"—\"}',"),
    'off-line-only-without-case': ("            if b.get('investment_case_setting', 'required') != 'required':\n                out.append(",
                                   "            if b.get('investment_case_setting', 'required') != 'required' and not case_full(t):\n                out.append("),
    'number-check-off': ("        extra = sorted(set(NUM.findall(t)) - bn)", "        extra = []"),
}


def run_mutants():
    src = Path(__file__).read_text()
    code, sep, rest = src.partition('\nMUTANTS = {')
    caught = 0
    for name, (old, new) in MUTANTS.items():
        if code.count(old) != 1:
            print(f'  BAD mutant {name}: its patch site is not in the file exactly once (void)'); continue
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / 'scripts'; d.mkdir()
            (d / 'result_bundle.py').write_text(code.replace(old, new) + sep + rest)
            for x in ('criteria',):
                (Path(td) / x).symlink_to(ROOT / x)
            (d / 'fixtures').symlink_to(ROOT / 'scripts/fixtures')
            (d / 'git-hooks').symlink_to(ROOT / 'scripts/git-hooks')
            rc = subprocess.run([sys.executable, '-B', str(d / 'result_bundle.py'), '--selftest'], capture_output=True, text=True)
        fails = [l.strip() for l in rc.stdout.splitlines() if l.strip().startswith('BAD')]
        hit = rc.returncode != 0 and bool(fails) and 'Traceback' not in rc.stderr
        caught += hit
        print(f"  {'ok ' if hit else 'BAD'} mutant {name} caught" + (f': {fails[0][4:90]}' if fails else
                                                                    f' — NOT caught (rc {rc.returncode}{", crashed" if "Traceback" in rc.stderr else ""})'))
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return run_mutants()
    if len(argv) < 2 or argv[0] not in ('build', 'validate', 'render', 'check'):
        print(__doc__); return 2
    cmd, f = argv[0], Path(argv[1])
    if cmd == 'build':
        b = build(json.loads(f.read_text()), f.resolve().parent)
        e = validate(b)
        s = json.dumps(b, indent=1, ensure_ascii=False) + '\n'
        if '-o' in argv:
            Path(argv[argv.index('-o') + 1]).write_text(s)
        else:
            sys.stdout.write(s)
        for x in e: print(f'invalid: {x}', file=sys.stderr)
        return 1 if e else 0
    b = json.loads(f.read_text())
    e = validate(b)
    if cmd == 'validate':
        for x in e: print(f'invalid: {x}')
        print('valid' if not e else f'{len(e)} defects'); return 1 if e else 0
    if e:
        for x in e: print(f'invalid: {x}', file=sys.stderr)
        return 1
    if cmd == 'render':
        if '--kind' not in argv or argv[argv.index('--kind') + 1] not in KINDS:
            print(f'--kind one of {KINDS}'); return 2
        sys.stdout.write(render(b, argv[argv.index('--kind') + 1])); return 0
    if '--dir' in argv:
        d = Path(argv[argv.index('--dir') + 1]); outs = {k: (d / f'{k}.md').read_text() for k in KINDS}
    else:
        outs = render_all(b)
    errs = check(b, outs)
    for x in errs: print(f'mismatch: {x}')
    print('the same facts and gaps in every output' if not errs else f'{len(errs)} mismatches'); return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
