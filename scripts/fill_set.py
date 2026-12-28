#!/usr/bin/env python3
"""scripts/fill_set.py: writes the operator's own limit, and their giving-away rule, into this copy's file of a set that ships
with its limit open (`authority: template`). `/onboard` runs it; nobody edits that file by hand. No model, no network.

usage: fill_set.py --set ID --date YYYY-MM-DD [--limit [ACTIVITY:]ANSWER ...] [--disposal [FIELD:VALUE ...]] [--fork DIR]
       fill_set.py --set ID --show                what the set asks, and what is answered so far; writes nothing
       fill_set.py --selftest [--mutant NAME]     exit 0 only when every case behaves

ANSWER, for a share of revenue: `5%` or `0.05` (a bare 5 is refused: 5% or 500%? So is a bare 0.1 or more: 0.5% or 50%?).
        For a count: a whole number with no point, `350` or `1,000`.
        For an activity whose rule has no number: `yes`, exclude it. Any activity: `leave-out` drops it, `open` keeps it held.
        ACTIVITY: may be left off when the set has one activity. Every activity still open needs an answer in the same command.
--disposal alone takes every default (DESIGN.md row 4e); name a field to change it, for example `--disposal max_age_days:60`.
ACTIVITY=ANSWER and FIELD=VALUE are read too, but Claude Code can stop a command with name=value in it for approval, so an agent writes the colon.

What it writes: `criteria/sets/<id>/<version>/blocks.json` and `manifest.json`, and the digest in `modules.lock.json` when the set
has an entry there. Everything the set's own text says stays as it is. Before anything is written, the result must pass the
checks that `scripts/setup_check.py` and `criteria/check_package.py` make; one failure and no file changes.
exit 0 written (or shown), 2 refused with the reason.
"""
import argparse
import copy
import datetime
import hashlib
import json
import os
import re
import shutil
import sys
import tempfile
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / 'criteria'))
import check_package as cp  # noqa: E402
import setup_check as sc  # noqa: E402

MARK = 'user-authored'
DEFAULTS = {'attribution': 'whole_company', 'profit': 'both', 'loss_rule': 'floor_each_sale',
            'holdings_date': 'latest_on_or_before', 'max_age_days': 31, 'companies': 'operator_plus_ledger_fail'}
ALLOWED = dict(cp.DISPOSAL_FIELDS, attribution=('whole_company', 'activity_share'))
OPEN_MARKS = ('term_id', 'term', 'interim')
MUTANT = None                                     # --mutant: one planted fault, for the self-test


class Refused(Exception):
    pass


def part_of(entry):
    """The part of an activity that holds its number: `share`, `count`, or None when the rule has no number."""
    return next((p for p in ('share', 'count') if isinstance(entry.get(p), dict) and 'threshold' in entry[p]), None)


def number(part, text):
    """The operator's words as the file's number. A bare `5` or `0.5` for a share is refused, never guessed, and so is a
    count with a point: much of the world writes a thousand as 1.000."""
    t = text.strip()
    try:
        if part == 'share':
            v = Decimal(t[:-1].strip()) / 100 if t.endswith('%') else Decimal(t)
            if not v.is_finite() or not 0 <= v < 1:
                raise Refused(f'{text!r}: a share of revenue is written like 5% or 0.05, from 0% to under 100%')
            if not t.endswith('%') and v >= Decimal('0.1') and MUTANT != 'bare-decimal':
                raise Refused(f'{text!r} is ambiguous, {v.normalize():f}% or {(v * 100).normalize():f}%: write the one you mean with its % sign')
            return float(v)
        if not re.fullmatch(r'[0-9]+|[0-9]{1,3}(,[0-9]{3})+', t):
            raise Refused(f'{text!r}: a count is a whole number, written with no point: 1000 or 1,000, never 1.000')
        return int(t.replace(',', ''))
    except InvalidOperation:
        raise Refused(f'{text!r} is not a number' + (' (write it like 5% or 0.05)' if part == 'share' else '')) from None


def says(act, e):
    """One activity in words, for the operator's yes."""
    p = part_of(e)
    if not p:
        return f'{act}: {e.get("text", "")}: ' + ('held, not answered yet' if e.get('status') == 'open' else 'excluded')
    n = e[p]['threshold']
    if n is None:
        return f'{act}: {e.get("text", "")}: held, no limit yet'
    strict = e[p].get('comparator') == '>'
    shown = f'{(Decimal(str(n)) * 100).normalize():f}%' if p == 'share' else str(n)
    return (f'{act}: {e.get("text", "")}: excluded ' + (f'above {shown}; exactly {shown} is allowed' if strict
                                                        else f'at {shown} or more; exactly {shown} is excluded'))


def fill(blocks, answers, disposal, date):
    """-> a filled copy. `answers` {activity: text}; `disposal` None or {field: value}. Raises Refused; never changes its input."""
    if blocks.get('framework') != 'ethical' or blocks.get('authority') not in ('template', 'user'):
        raise Refused(f'{blocks.get("set")}: only a set that ships with its limit open is filled here (this one is '
                      f'framework {blocks.get("framework")}, authority {blocks.get("authority")})')
    if not answers and disposal is None:
        raise Refused('nothing to write: give --limit, --disposal or both')
    out = copy.deepcopy(blocks)
    b7 = next((v for v in out['values'] if v.get('block') == 'B7'), None)
    ents = (b7 or {}).get('entries') or {}
    if not ents:
        raise Refused(f'{blocks.get("set")} names no activity')
    if None in answers:
        if len(ents) != 1:
            raise Refused(f'this set has {len(ents)} activities: write each as ACTIVITY:ANSWER ({", ".join(ents)})')
        answers = {next(iter(ents)): answers[None]}
    unknown = [a for a in answers if a not in ents]
    if unknown:
        raise Refused(f'no such activity: {", ".join(unknown)} (this set has {", ".join(ents)})')
    if answers:
        silent = [a for a, e in ents.items() if e.get('status') == 'open' and a not in answers]
        if silent and MUTANT != 'silent-tier':
            raise Refused('no answer for ' + ', '.join(silent) + ': add ACTIVITY:<limit>, :yes, :leave-out or :open')
    for act, text in answers.items():
        e, part = ents[act], part_of(ents[act])
        if e.get('status') != 'open' and e.get('source') != MARK and MUTANT != 'published-limit':
            raise Refused(f'{act}: this limit is the set\'s own, not open: it is not changed here')
        if text == 'leave-out':
            del ents[act]
            continue
        if text == 'open':
            if e.get('status') != 'open':
                raise Refused(f'{act}: already answered; give the new limit, or leave-out')
            continue
        if part:
            e[part]['threshold'] = number(part, text)
        elif text != 'yes':
            raise Refused(f'{act}: its rule has no number ({e.get("text", "")}): answer yes, leave-out or open')
        for k in OPEN_MARKS:
            e.pop(k, None)
        e['status'], e['source'] = 'defined', MARK
        if MUTANT == 'no-mark':
            e.pop('source')
        if MUTANT == 'note-in-text':
            e['text'] += f' (the operator\'s limit: {text})'
    if not ents:
        raise Refused('every activity left out: then do not choose this set')
    if answers and not any(e.get('status') == 'open' for e in ents.values()):
        for k in (*OPEN_MARKS, 'menu', 'revisable_if'):
            b7.pop(k, None)
        b7['status'], b7['open_terms'], b7['source'] = 'defined', [], MARK
    if disposal is not None:
        rule = {**DEFAULTS}
        for k, v in disposal.items():
            if k not in rule:
                raise Refused(f'--disposal: no field {k!r} (the fields: {", ".join(rule)})')
            if k == 'max_age_days':
                if not re.fullmatch(r'[1-9]\d{0,3}', v):
                    raise Refused(f'--disposal: max_age_days is a whole number of days, not {v!r}')
                v = int(v)
            elif v not in ALLOWED[k]:
                raise Refused(f'--disposal: {k} is one of {", ".join(ALLOWED[k])}, not {v!r}')
            rule[k] = v
        label = 'purification' if MUTANT == 'purification' else 'disposal'
        at = next((i for i, v in enumerate(out['values']) if v.get('block') == 'B5'), None)
        new = {'block': 'B5', 'set': out['set'], 'status': 'defined', 'authority': 'user', 'source': MARK, 'chosen': date,
               'label': label, **rule, 'cites': []}
        if at is None:
            raise Refused('this set has no B5 place for a giving-away rule')
        out['values'][at] = new
    out['authority'] = 'user'
    return out


def problems(old, new):
    """What setup_check and check_package would refuse. `old` is the file before: a template, or an earlier fill of one."""
    bad = []
    base = old if old.get('authority') == 'template' else reopened(old)
    if not sc.filled_scaffold(new, base):
        bad.append('it changes more than the open limits (setup_check.filled_scaffold)')
    vals = {v['block']: v for v in new['values']}
    return bad + cp.b5_label_matches_framework('ethical', vals.get('B5') or {}) + cp.ethical_blocks_only(vals)


def reopened(filled):
    """An earlier fill with the operator's own numbers taken out again: what a new fill of it is compared with."""
    b = copy.deepcopy(filled)
    b['authority'] = 'template'
    for v in b['values']:
        for e in (v.get('entries') or {}).values() if v.get('block') == 'B7' else ():
            if e.get('source') == MARK and part_of(e):
                e[part_of(e)]['threshold'] = None
    return b


def dump(j):
    return json.dumps(j, indent=1, ensure_ascii=False) + '\n'


def write_all(files):
    """Every file or none: each is written beside its place first, then moved in."""
    tmp = []
    try:
        for p, text in files.items():
            t = p.with_name(p.name + '.filling')
            tmp.append(t)
            t.write_text(text)
        for p in files:
            os.replace(p.with_name(p.name + '.filling'), p)
    finally:
        for t in tmp:
            t.unlink(missing_ok=True)


def package(fork, sid):
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', sid):
        raise Refused(f'{sid!r} is not a set id' + (' (a tuned set is not filled here)' if '+local' in sid else ''))
    d = Path(fork) / 'criteria/sets' / sid
    vers = sorted((p.parent for p in d.glob('*/blocks.json')), key=lambda p: [int(x) for x in re.findall(r'\d+', p.name)])
    if not vers:
        raise Refused(f'no set {sid} in {Path(fork) / "criteria/sets"}')
    if len(vers) > 1:
        lock = Path(fork) / 'modules.lock.json'
        pin = next((e.get('version') for e in json.loads(lock.read_text())['modules'] if e.get('id') == f'criteria.{sid}'), None) \
            if lock.is_file() else None
        return next((v for v in vers if v.name == pin), vers[-1])
    return vers[0]


def apply(fork, sid, answers, disposal, date):
    """-> the lines to print. Writes blocks.json, manifest.json and the lock's digest."""
    pkg = package(fork, sid)
    old, man = json.loads((pkg / 'blocks.json').read_text()), json.loads((pkg / 'manifest.json').read_text())
    new = fill(old, answers, disposal, date)
    bad = problems(old, new)
    if bad and MUTANT is None:
        raise Refused('; '.join(bad))
    man['criteria']['authority'] = 'user'
    mtext = dump(man)
    files = {pkg / 'blocks.json': dump(new), pkg / 'manifest.json': mtext}
    digest, lock, said = hashlib.sha256(mtext.encode()).hexdigest(), Path(fork) / 'modules.lock.json', 'modules.lock.json has no entry for it yet'
    if lock.is_file():
        ltext = lock.read_text()
        lj = json.loads(ltext)
        indent = next((n for n in (2, 1, 4, None) if json.dumps(lj, indent=n, ensure_ascii=False).strip() == ltext.strip()), 2)
        for e in lj.get('modules', []):
            if e.get('id') == f'criteria.{sid}' and e.get('version') == pkg.name and MUTANT != 'old-digest':
                e['digest'], said = digest, 'modules.lock.json updated'
        if said.endswith('updated'):
            files[lock] = json.dumps(lj, indent=indent, ensure_ascii=False) + '\n'
    write_all(files)
    out = [f'{sid}@{pkg.name}: written as your own copy ({pkg / "blocks.json"})'] + ['  ' + s for s in describe(new)]
    return out + [f'  digest {digest} ({said})',
                  f'Next: python3 criteria/render.py --into INPUTS/standard.md {pkg.relative_to(fork)}/']


def describe(blocks):
    vals = {v['block']: v for v in blocks['values']}
    L = [says(a, e) for a, e in vals['B7']['entries'].items()]
    b5 = vals.get('B5') or {}
    return L + ['giving-away rule: ' + (', '.join(f'{k} {b5[k]}' for k in DEFAULTS if k in b5) if b5.get('label') == 'disposal' else 'none')]


def pairs(items, what):
    out = {}
    for it in items or []:
        m = re.match(r'([^=]*)[=](.*)' if MUTANT == 'no-colon' else r'([^:=]*)[:=](.*)', it, re.S)
        k, v = (m.group(1).strip(), m.group(2).strip()) if m else (None, it.strip())
        if k in out or (None in out) or (k is None and out):
            raise Refused(f'{what}: {it!r} answers something twice, or lacks its ACTIVITY:')
        out[k] = v
    return out


def main(argv):
    ap = argparse.ArgumentParser(usage=__doc__.split('usage: ')[1].split('\n\nANSWER')[0], add_help=True)
    ap.add_argument('--set', required=True)
    ap.add_argument('--fork', default=str(ROOT))
    ap.add_argument('--date')
    ap.add_argument('--limit', action='append')
    ap.add_argument('--disposal', nargs='*')
    ap.add_argument('--show', action='store_true')
    a = ap.parse_args(argv)
    try:
        if a.show:
            pkg = package(a.fork, a.set)
            print('\n'.join([f'{a.set}@{pkg.name}'] + ['  ' + s for s in describe(json.loads((pkg / 'blocks.json').read_text()))]))
            return 0
        try:
            datetime.date.fromisoformat(a.date or '')
        except ValueError:
            raise Refused('--date YYYY-MM-DD, the day the operator answered, is needed') from None
        disposal = pairs(a.disposal, '--disposal') if a.disposal is not None else None
        if disposal and None in disposal:
            raise Refused(f'--disposal: write FIELD:VALUE, not {disposal[None]!r}')
        print('\n'.join(apply(Path(a.fork), a.set, pairs(a.limit, '--limit'), disposal, a.date)))
        return 0
    except Refused as x:
        print(f'REFUSED, nothing written: {x}', file=sys.stderr)
        return 2


# ------------------------------------------------------------------ self-test: the shipped sets, filled in throwaway copies
def selftest():
    res = []

    def ck(ok, what):
        res.append(bool(ok))
        print(f"  {'ok ' if ok else 'BAD'} {what}")

    # Invented sets carry every case, so this test says the same in a copy whose owner has filled a shipped set.
    answers = {'eth-one': {None: '5%'}, 'eth-count': {None: '350'}, 'eth-tiers': {'act_tie': 'yes', 'act_makes': 'yes', 'act_sales': '5%'}}
    want = {'eth-one': {'act_sales': 0.05}, 'eth-count': {'act_homes': 350}, 'eth-tiers': {'act_sales': 0.05}}

    def entry(act):
        e = {'test': 'any_tie', 'text': f'the rule of {act} in the set\'s own words', 'status': 'open', 'term_id': 'X-Q1', 'interim': 'held', 'cites': ['X-C1']}
        if act == 'act_sales':
            e.update(test='revenue_share', share={'numerator_classes': ['rev_x'], 'denominator': 'total_revenue', 'comparator': '>', 'threshold': None})
        if act == 'act_homes':
            e.update(test='count', count={'metric': 'count_x', 'comparator': '>=', 'threshold': None})
        return e

    def scaffold(sid, acts):
        b7 = {'block': 'B7', 'status': 'open', 'term_id': 'X-Q1', 'term': 'the limit', 'interim': 'held', 'entries': {a: entry(a) for a in acts},
              'menu': [{'threshold': 'operator', 'label': 'my own'}], 'open_terms': [{'term_id': 'X-Q2', 'field': 'sectors'}], 'revisable_if': 'filled'}
        return {'set': f'{sid}@0.1.0', 'framework': 'ethical', 'authority': 'template', 'binding': 'overlay',
                'values': [{'block': f'B{i}', 'status': 'absent'} if i != 7 else b7 for i in range(1, 11)]}

    for typed in (['act_tie:yes', 'act_sales:5%'], ['act_tie=yes', 'act_sales=5%']):
        ck(pairs(typed, '--limit') == {'act_tie': 'yes', 'act_sales': '5%'}, f'read as an activity and its answer: {typed[1]}')
    ck(pairs(['5%'], '--limit') == {None: '5%'}, 'read as the one activity\'s answer: 5%')

    def num(part, text):
        try:
            return number(part, text)
        except Refused:
            return None
    ck([num('share', x) for x in ('0.5%', '50%', '0.05', '.05', '0')] == [0.005, 0.5, 0.05, 0.05, 0.0], 'a share written with % or under 0.1 is read')
    ck([num('share', x) for x in ('0.5', '0.1', '.5')] == [None] * 3, 'a bare decimal of 0.1 or more is refused: 0.5% or 50%?')
    ck([num('count', x) for x in ('350', '1000', '1,000')] == [350, 1000, 1000], 'a count with no point is read')
    ck([num('count', x) for x in ('1.000', '2.500', '1.0', '2,5', '1e3', '-1')] == [None] * 6, 'a count with a point, or a comma that does not part thousands, is refused')

    with tempfile.TemporaryDirectory() as td:
        central = Path(td) / 'central'
        for sid, acts in (('eth-one', ['act_sales']), ('eth-count', ['act_homes']), ('eth-tiers', ['act_tie', 'act_makes', 'act_sales'])):
            d = central / sid / '0.1.0'
            d.mkdir(parents=True)
            (d / 'blocks.json').write_text(json.dumps(scaffold(sid, acts)))
            (d / 'manifest.json').write_text(json.dumps({'id': f'criteria.{sid}', 'version': '0.1.0',
                                                         'criteria': {'status': 'active', 'framework': 'ethical', 'authority': 'template'}}))
        for p in sorted((ROOT / 'criteria/sets').glob('ethics-*/0.1.0')):     # the shipped ones too, while their limit is open
            if json.loads((p / 'blocks.json').read_text()).get('authority') != 'template':
                print(f'  --  {p.parent.name}: filled in this copy, its file is not used here')
                continue
            shutil.copytree(p, central / p.parent.name / '0.1.0')
            f7 = json.loads((p / 'fixtures/fork.json').read_text())['fill']
            num = {a: next(iter(w.values())) for a, w in f7.items() if w}
            answers[p.parent.name] = {a: (str(num[a]) if a in num else 'yes') for a in f7}
            want[p.parent.name] = num
        cat = sc.Catalogue(central)

        def fork(name):
            d = Path(td) / name
            shutil.copytree(central, d / 'criteria/sets')
            (d / 'modules.lock.json').write_text(json.dumps({'modules': [{'id': f'criteria.{s}', 'version': '0.1.0', 'digest': 'old', 'granted': {}} for s in answers]}))
            (d / 'INPUTS').mkdir()
            (d / 'INPUTS/standard.md').write_text('SETS: ' + ', '.join(f'{s}@0.1.0' for s in answers) + '\n')
            return d

        def refused(f, *a):
            before = {p: p.read_bytes() for p in f.rglob('*') if p.is_file()}
            try:
                apply(f, *a)
            except Refused as x:
                return before == {p: p.read_bytes() for p in f.rglob('*') if p.is_file()} and str(x)
            return False

        D = '2026-01-10'
        f = fork('good')
        for s, ans in answers.items():
            was = json.loads((central / s / '0.1.0/blocks.json').read_text())
            apply(f, s, ans, {}, D)
            mine = json.loads((f / f'criteria/sets/{s}/0.1.0/blocks.json').read_text())
            b7, w7 = (next(v for v in j['values'] if v['block'] == 'B7') for j in (mine, was))
            nums = {a: e[part_of(e)]['threshold'] for a, e in b7['entries'].items() if part_of(e)} == want[s]
            texts = [e['text'] for e in b7['entries'].values()] == [e['text'] for e in w7['entries'].values()]
            marks = all(e.get('source') == MARK and e['status'] == 'defined' and 'term_id' not in e for e in b7['entries'].values())
            ck(nums and texts and marks and b7['status'] == 'defined' and not b7['open_terms'],
               f'{s}: the limit, its marks and the set\'s own words are right')
        fk = sc.Fork.from_dir(f)
        key = {'sets': [], 'overlays': list(answers), 'ranked': [], 'tuned': {}, 'disposal': {'set': 'eth-one', 'attribution': 'whole_company'}}
        for c in (sc.tuned_set_local, sc.ops_modules_lock_valid, sc.disposal_rule_written):
            r = c(fk, cat, key)
            ck(r[0], f'the filled copies pass setup_check.{c.__name__}: {r[1][:90]}')
        # again: a new limit over the operator's own, and a rule with other answers
        apply(f, 'eth-one', {None: '2%'}, None, D)
        j = json.loads((f / 'criteria/sets/eth-one/0.1.0/blocks.json').read_text())
        b = {v['block']: v for v in j['values']}
        ck(b['B7']['entries']['act_sales']['share']['threshold'] == 0.02 and b['B5']['label'] == 'disposal',
           'a second run changes the limit from 5% to 2% and keeps the giving-away rule')
        ck(sc.ops_modules_lock_valid(sc.Fork.from_dir(f), cat, key)[0], 'and the lock still holds')
        apply(f, 'eth-one', {}, {'max_age_days': '60', 'profit': 'distributions'}, D)
        b5 = next(v for v in json.loads((f / 'criteria/sets/eth-one/0.1.0/blocks.json').read_text())['values'] if v['block'] == 'B5')
        ck(b5['max_age_days'] == 60 and b5['profit'] == 'distributions' and b5['attribution'] == 'whole_company', 'named fields change, the others keep their default')
        g = fork('other')
        apply(g, 'eth-tiers', {'act_tie': 'yes', 'act_makes': 'leave-out', 'act_sales': 'open'}, None, D)
        b7 = next(v for v in json.loads((g / 'criteria/sets/eth-tiers/0.1.0/blocks.json').read_text())['values'] if v['block'] == 'B7')
        ck(list(b7['entries']) == ['act_tie', 'act_sales'] and b7['status'] == 'open' and b7['menu']
           and b7['entries']['act_sales']['share']['threshold'] is None and b7['open_terms'],
           'a tier left out is gone; one kept open stays held, with its marks')
        apply(g, 'eth-count', {}, {}, D)
        ck(next(v for v in json.loads((g / 'criteria/sets/eth-count/0.1.0/blocks.json').read_text())['values'] if v['block'] == 'B7')['status'] == 'open',
           'a giving-away rule alone leaves the limit open')
        h = fork('refusals')
        for what, a in (('a bare 5 for a share', ('eth-one', {None: '5'}, None, D)), ('100%', ('eth-one', {None: '100%'}, None, D)),
                        ('words for a limit', ('eth-one', {None: 'a little'}, None, D)), ('NaN', ('eth-one', {None: 'nan'}, None, D)),
                        ('a share for a count', ('eth-count', {None: '5%'}, None, D)),
                        ('a tier with no answer', ('eth-tiers', {'act_sales': '5%'}, None, D)),
                        ('one answer for three tiers', ('eth-tiers', {None: '5%'}, None, D)),
                        ('a number for a rule without one', ('eth-tiers', {**answers['eth-tiers'], 'act_makes': '5%'}, None, D)),
                        ('an activity the set does not have', ('eth-one', {'act_tobacco': '5%'}, None, D)),
                        ('every activity left out', ('eth-one', {None: 'leave-out'}, None, D)),
                        ('a disposal field that is not one', ('eth-one', {}, {'share': '1'}, D)),
                        ('a religious attribution', ('eth-one', {}, {'attribution': 'revenue_share'}, D)),
                        ('max_age_days 0', ('eth-one', {}, {'max_age_days': '0'}, D)),
                        ('nothing to write', ('eth-one', {}, None, D)), ('a set that is not there', ('eth-none', {None: '5%'}, {}, D)),
                        ('a tuned set', ('eth-one+local', {None: '5%'}, {}, D))):
            r = refused(h, *a)
            ck(r, f'refused, no file changed: {what}' + (f' ({r[:80]})' if r else ''))
        p = h / 'criteria/sets/eth-one/0.1.0/blocks.json'
        for what, ed in (('a publisher\'s set', lambda b: b.update(authority='publisher')), ('a religious set', lambda b: b.update(framework='religious')),
                         ('a limit the set itself states', lambda b: [e.update(status='defined') or e['share'].update(threshold=0.05)
                                                                     for v in b['values'] if v['block'] == 'B7' for e in v['entries'].values()])):
            was = p.read_text()
            b = json.loads(was)
            ed(b)
            p.write_text(json.dumps(b))
            ck(refused(h, 'eth-one', {None: '9%'}, None, D), f'refused, no file changed: {what}')
            p.write_text(was)
        ck(not list(Path(td).rglob('*.filling')), 'no half-written file is left')
    ok = all(res)
    print(f"selftest {'ok' if ok else 'FAIL'}: {sum(res)}/{len(res)}" + (f' (mutant {MUTANT})' if MUTANT else ''))
    return 0 if ok else 1


MUTANTS = ('no-mark', 'note-in-text', 'purification', 'old-digest', 'silent-tier', 'published-limit', 'no-colon', 'bare-decimal')

if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['--selftest']:
        if A[1:2] == ['--mutant']:
            if A[2:] not in [[m] for m in MUTANTS]:
                sys.exit(f'--mutant is one of {", ".join(MUTANTS)}')
            MUTANT = A[2]
        try:
            sys.exit(selftest())
        except Refused as x:                      # a fill that should have been written: a failed test, said as one
            sys.exit(f'selftest FAIL: refused: {x}')
    sys.exit(main(A))
