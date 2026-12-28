#!/usr/bin/env python3
"""scripts/tune_set.py: writes the operator's own edition of a published set that only excludes, with an amount they changed.
`/onboard` question 11d runs it; nobody writes that edition by hand. No model, no network.

usage: tune_set.py --set ID --date YYYY-MM-DD --change ACTIVITY:ANSWER [--change ...] [--fork DIR]
       tune_set.py --set ID --show                the amounts the set states, which are the ones that can be changed; writes nothing
       tune_set.py --check [--fork DIR]           every tuned edition here differs from its published set only where it says so
       tune_set.py --selftest [--mutant NAME]     exit 0 only when every case behaves

ANSWER, for a share of revenue: `5%` or `0.05` (a bare 5 is refused: 5% or 500%?). For a count: a whole number.
What it writes: `criteria/sets/<id>+local/<version>/` (blocks.json, manifest.json, citations.json): the whole set, with the new
amount in place, `authority: user`, `extends: <id>@<version>`, and one `overrides` entry per change (from, to, date,
`source: user-authored`). In `modules.lock.json` the entry of the published set becomes the entry of the tuned one. The published
set's own files are never touched. A second run starts from the published set again, so give every change in one command.
exit 0 written (or shown, or checked), 1 a tuned edition that differs elsewhere, 2 refused with the reason, and then no file changes.
"""
import argparse
import copy
import datetime
import hashlib
import json
import re
import shutil
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / 'criteria'))
import fill_set as fs  # noqa: E402
import setup_check as sc  # noqa: E402
from fill_set import MARK, Refused, dump, number, pairs, part_of, says, write_all  # noqa: E402

MUTANT = None                                     # --mutant: one planted fault, for the self-test


def b7_of(blocks):
    return next((v for v in blocks['values'] if v.get('block') == 'B7'), None) or {}


def tunable(blocks):
    """{activity: its part} for every amount the set states."""
    return {a: part_of(e) for a, e in (b7_of(blocks).get('entries') or {}).items()
            if part_of(e) and e[part_of(e)]['threshold'] is not None}


def shown(part, n):
    return f'{(Decimal(str(n)) * 100).normalize():f}%' if part == 'share' else str(n)


def reworded(text, part, old, new):
    """The sentence with its amount changed, and marked as the operator's: a citation in it (Policy II.11) is the publisher's
    for the publisher's amount. One that does not print the old amount exactly once keeps its words and gets the mark alone."""
    pat = re.compile(r'(?<![\d.])' + re.escape(shown(part, old)) + r'(?![\d%])')
    if len(pat.findall(text)) == 1:
        text = pat.sub(shown(part, new), text)
    return f'{text} (your amount: {shown(part, new)}; the published set says {shown(part, old)})'


def tune(blocks, changes, date):
    """-> the tuned copy. `changes` {activity: text}. Raises Refused; never changes its input."""
    sid, ver = blocks['set'].split('@')
    if blocks.get('authority') != 'publisher' or blocks.get('binding') != 'overlay':
        raise Refused(f'{sid}: only a published set that only excludes is tuned (this one is authority {blocks.get("authority")}, '
                      f'binding {blocks.get("binding")}). A limit of your own beside a screening set is a table of its own')
    can = tunable(blocks)
    if not changes:
        raise Refused('nothing to change: give --change ACTIVITY:ANSWER')
    unknown = [str(a) for a in changes if a not in can]
    if unknown:
        raise Refused(f'no amount to change at {", ".join(unknown)}; {sid} states an amount for: {", ".join(can) or "nothing"}')
    out = copy.deepcopy(blocks)
    own = f'{sid}+local@{ver}'
    out.update(set=own, display=f'{sid}+local', extends=blocks['set'], authority='user', overrides=[])
    for v in out['values']:
        v['set'] = own
    if isinstance(out.get('header'), dict) and out['header'].get('standard'):
        out['header']['standard'] += f'; amounts changed by the operator on {date}, so this is their own edition, not the publisher\'s'
    b7 = b7_of(out)
    for act, text in changes.items():
        e, part = b7['entries'][act], can[act]
        old, new = e[part]['threshold'], number(part, text)
        if old == new:
            raise Refused(f'{act}: it already is {shown(part, old)}')
        was = e.get('text', '')
        e['text'] = reworded(was, part, old, new)
        b7['sectors'] = [e['text'] if s == was else s for s in b7['sectors']] if isinstance(b7.get('sectors'), list) else b7.get('sectors')
        if MUTANT != 'words-only':
            e[part]['threshold'] = new
        e['source'] = MARK
        if MUTANT != 'no-override':
            out['overrides'].append({'field': f'B7.{act}.{part}.threshold', 'from': old, 'to': new, 'date': date, 'source': MARK})
    if MUTANT == 'other-amount':
        e = next(e for a, e in b7['entries'].items() if a not in changes)
        e['text'] += '.'
    return out


def apply(fork, sid, changes, date):
    """-> the lines to print."""
    fork = Path(fork)
    if sid.endswith('+local'):
        raise Refused(f'{sid}: name the published set, {sid[:-6]}; its tuned edition is written again from it')
    pkg = fs.package(fork, sid)
    old = json.loads((pkg / 'blocks.json').read_text())
    man = json.loads((pkg / 'manifest.json').read_text())
    new = tune(old, changes, date)
    bad = sc.tuned_copy_differs(new, old)
    if bad and MUTANT is None:
        raise Refused(bad)
    man['id'] = f'criteria.{sid}+local'
    man['summary'] = f'Your own edition of {sid}@{pkg.name}: ' + '; '.join(
        f'{o["field"].split(".")[1]} {o["from"]} to {o["to"]}' for o in new['overrides'])
    man['maintainer'], man['private'] = 'fork', True
    man['criteria'].update(authority='user', extends=old['set'],
                           overrides={o['field']: {k: o[k] for k in ('from', 'to', 'date', 'source')} for o in new['overrides']})
    man['eval'] = {'dir': 'evals/', 'baseline': None, 'mutants': []}
    man.pop('proof', None)                        # the published set's test cases prove its own amounts, not these
    mtext = dump(man)
    dest = fork / 'criteria/sets' / f'{sid}+local' / pkg.name
    files = {dest / 'blocks.json': dump(new), dest / 'manifest.json': mtext}
    if (pkg / 'citations.json').is_file():
        files[dest / 'citations.json'] = (pkg / 'citations.json').read_text()
    digest, lock, said = hashlib.sha256(mtext.encode()).hexdigest(), fork / 'modules.lock.json', 'modules.lock.json has no entry for the set yet'
    if lock.is_file():
        ltext = lock.read_text()
        lj = json.loads(ltext)
        indent = next((n for n in (2, 1, 4, None) if json.dumps(lj, indent=n, ensure_ascii=False).strip() == ltext.strip()), 2)
        mods = lj.get('modules', [])
        hits = [e for e in mods if e.get('id') in (f'criteria.{sid}', f'criteria.{sid}+local') and e.get('version') == pkg.name]
        if hits and MUTANT != 'both-in-lock':
            hits[0].update(id=f'criteria.{sid}+local', digest=digest)
            lj['modules'] = [e for e in mods if e is hits[0] or not any(e is h for h in hits)]
            files[lock], said = json.dumps(lj, indent=indent, ensure_ascii=False) + '\n', 'modules.lock.json now names it instead of the published set'
    made = not dest.exists()
    dest.mkdir(parents=True, exist_ok=True)
    try:
        write_all(files)
    except OSError:
        if made:
            shutil.rmtree(dest, ignore_errors=True)
        raise
    return [f'{sid}+local@{pkg.name}: written as your own edition ({dest / "blocks.json"})'] + [
        f'  {o["field"]}: {o["from"]} -> {o["to"]}; ' + says(o['field'].split('.')[1], b7_of(new)['entries'][o['field'].split('.')[1]])
        for o in new['overrides']] + [
        f'  digest {digest} ({said})',
        f'Next: write {sid}+local, not {sid}, on SETS: and on OVERLAYS: (or the policy line); take the region of {sid} out of',
        f'INPUTS/standard.md, then python3 criteria/render.py --into INPUTS/standard.md {dest.relative_to(fork)}/']


def check(fork):
    """-> [(edition, what is wrong or '')] for every tuned edition in this copy."""
    out = []
    for p in sorted((Path(fork) / 'criteria/sets').glob('*+local/*/blocks.json')):
        pk = json.loads(p.read_text())
        base = Path(fork) / 'criteria/sets' / str(pk.get('extends', '')).replace('@', '/') / 'blocks.json'
        out.append((pk.get('set', str(p)), sc.tuned_copy_differs(pk, json.loads(base.read_text())) if pk.get('extends') and base.is_file()
                    else f'the published set it extends ({pk.get("extends")}) is not here'))
    return out


def main(argv):
    if argv[:1] == ['--check'] and (len(argv) == 1 or (argv[1] == '--fork' and len(argv) == 3)):
        got = check(argv[2] if len(argv) == 3 else ROOT)
        print('\n'.join(f'{s}: {w or "ok"}' for s, w in got) or 'no tuned edition here')
        return 1 if any(w for _, w in got) else 0
    ap = argparse.ArgumentParser(usage=__doc__.split('usage: ')[1].split('\n\nANSWER')[0], add_help=True)
    ap.add_argument('--set', required=True)
    ap.add_argument('--fork', default=str(ROOT))
    ap.add_argument('--date')
    ap.add_argument('--change', action='append')
    ap.add_argument('--show', action='store_true')
    a = ap.parse_args(argv)
    try:
        if a.show:
            b = json.loads((fs.package(a.fork, a.set) / 'blocks.json').read_text())
            print('\n'.join([b['set']] + [f'  {says(x, b7_of(b)["entries"][x])} (cites {", ".join(b7_of(b)["entries"][x].get("cites") or [])})'
                                          for x in tunable(b)] or ['  no amount to change']))
            return 0
        try:
            datetime.date.fromisoformat(a.date or '')
        except ValueError:
            raise Refused('--date YYYY-MM-DD, the day the operator answered, is needed') from None
        print('\n'.join(apply(a.fork, a.set, pairs(a.change, '--change'), a.date)))
        return 0
    except Refused as x:
        print(f'REFUSED, nothing written: {x}', file=sys.stderr)
        return 2


def selftest():
    import evaluate as ev
    import render
    res = []

    def ck(ok, what):
        res.append(bool(ok))
        print(f"  {'ok ' if ok else 'BAD'} {what}")

    sid, act, D = 'usccb-sri', 'act_contraceptives_sale', '2026-12-27'
    src = ROOT / 'criteria/sets' / sid / '0.1.0'
    with tempfile.TemporaryDirectory() as td:
        def fork(name):
            f = Path(td) / name
            shutil.copytree(src, f / 'criteria/sets' / sid / '0.1.0')
            (f / 'modules.lock.json').write_text(json.dumps({'lock': 'modules.lock/1', 'modules': [
                {'id': 'criteria.dic-screen', 'version': '0.1.0'}, {'id': f'criteria.{sid}', 'version': '0.1.0', 'digest': 'old', 'granted': {}}]}, indent=2))
            return f

        def snap(f):
            return {str(p.relative_to(f)): p.read_bytes() for p in f.rglob('*') if p.is_file()}

        def refused(f, *a):
            was = snap(f)
            try:
                apply(f, *a)
            except Refused as x:
                return str(x) if snap(f) == was else ''
            return ''
        f = fork('a')
        was = snap(f / 'criteria/sets' / sid)
        apply(f, sid, {act: '5%'}, D)
        d = f / 'criteria/sets' / f'{sid}+local' / '0.1.0'
        b, base = json.loads((d / 'blocks.json').read_text()), json.loads((src / 'blocks.json').read_text())
        e = b7_of(b)['entries'][act]
        ck(e['share']['threshold'] == 0.05 and '5% of revenue' in e['text'] and e['text'].count('10%') == 1 and e['text'] in b7_of(b)['sectors'],
           'the amount, its sentence and the list all say 5%')
        ck(e['text'].endswith(' (your amount: 5%; the published set says 10%)'), 'the changed sentence is marked as the operator\'s amount')
        ck(b['overrides'] == [{'field': f'B7.{act}.share.threshold', 'from': 0.1, 'to': 0.05, 'date': D, 'source': MARK}] and b['authority'] == 'user'
           and b['extends'] == f'{sid}@0.1.0', 'one override, from 0.1 to 0.05, marked as the operator\'s')
        ck(not sc.tuned_copy_differs(b, base), 'nothing else in the set differs from the published one')
        ck(snap(f / 'criteria/sets' / sid) == was, 'the published set\'s own files are as they were')
        lk = json.loads((f / 'modules.lock.json').read_text())['modules']
        ck([x['id'] for x in lk] == ['criteria.dic-screen', f'criteria.{sid}+local'] and lk[1]['digest'] == hashlib.sha256((d / 'manifest.json').read_bytes()).hexdigest(),
           'the lock names the tuned set instead of the published one')
        std, cat = f'SETS: dic-screen@0.1.0, {sid}+local@0.1.0\nOVERLAYS: {sid}+local\n', sc.Catalogue(ROOT / 'criteria/sets')
        ck(sc.tuned_set_local(sc._fork({'INPUTS/standard.md': std, f'criteria/sets/{sid}+local/0.1.0/blocks.json': (d / 'blocks.json').read_text()}), cat,
                              {'tuned': {sid: {f'B7.{act}.share.threshold': 0.05}}})[0], 'setup\'s own check of a tuned set passes')
        ck('5% of revenue from selling contraceptives' in render.render(d) and f'set:{sid}+local@0.1.0 BEGIN' in render.render(d), 'it renders into the standard, at 5%')

        # the engine applies it: an invented company with exactly 10% passes the published set and fails the tuned one
        co = json.loads((src / 'fixtures/cases.json').read_text())['companies']['EX-USC3']
        got = lambda x: ev.build([x], 'all', f / 'criteria/sets').run(json.loads(json.dumps(co)))['combined']
        ck((got(sid), got(f'{sid}+local')) == ('PASS', 'FAIL'), 'the engine: a company at 10% passes the published set and fails the tuned one')
        ck(check(f) == [(f'{sid}+local@0.1.0', '')] and check(fork('none')) == [], '--check: a tuned edition passes, and a copy without one has nothing to check')
        text = (d / 'blocks.json').read_text()
        (d / 'blocks.json').write_text(text.replace('"threshold": 0.05', '"threshold": 0.5'))
        ck(check(f)[0][1], '--check: an amount moved by hand afterwards is found')
        (d / 'blocks.json').write_text(text)
        apply(f, sid, {act: '0.02'}, D)
        b2 = json.loads((d / 'blocks.json').read_text())
        ck([o['from'] for o in b2['overrides']] == [0.1] and b7_of(b2)['entries'][act]['share']['threshold'] == 0.02
           and len(json.loads((f / 'modules.lock.json').read_text())['modules']) == 2, 'a second change starts from the published amount again')
        g = fork('b')
        for what, a in (('a bare 5 for a share', (sid, {act: '5'}, D)), ('the amount it already has', (sid, {act: '10%'}, D)),
                        ('an activity with no amount', (sid, {'act_contraceptives': '5%'}, D)), ('an activity it does not have', (sid, {'act_zz': '5%'}, D)),
                        ('no activity named', (sid, {None: '5%'}, D)), ('no change given', (sid, {}, D)),
                        ('the tuned id', (f'{sid}+local', {act: '5%'}, D)), ('a set that is not there', ('no-set', {act: '5%'}, D))):
            r = refused(g, *a)
            ck(r, f'refused, no file changed: {what}' + (f' ({r[:80]})' if r else ''))
        p = g / 'criteria/sets' / sid / '0.1.0/blocks.json'
        for what, ed in (('a set whose limit the operator fills in', lambda x: x.update(authority='template')), ('a screening set', lambda x: x.pop('binding'))):
            text = p.read_text()
            x = json.loads(text)
            ed(x)
            p.write_text(json.dumps(x))
            ck(refused(g, sid, {act: '5%'}, D), f'refused, no file changed: {what}')
            p.write_text(text)
        ck(not list(Path(td).rglob('*.filling')), 'no half-written file is left')
    ok = all(res)
    print(f"selftest {'ok' if ok else 'FAIL'}: {sum(res)}/{len(res)}" + (f' (mutant {MUTANT})' if MUTANT else ''))
    return 0 if ok else 1


MUTANTS = ('words-only', 'no-override', 'other-amount', 'both-in-lock')

if __name__ == '__main__':
    A = sys.argv[1:]
    if A[:1] == ['--selftest']:
        if A[1:2] == ['--mutant']:
            if A[2:] not in [[m] for m in MUTANTS]:
                sys.exit(f'--mutant is one of {", ".join(MUTANTS)}')
            MUTANT = A[2]
        try:
            sys.exit(selftest())
        except Refused as x:
            sys.exit(f'selftest FAIL: refused: {x}')
    sys.exit(main(A))
