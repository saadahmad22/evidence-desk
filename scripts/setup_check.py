#!/usr/bin/env python3
"""scripts/setup_check.py: every file-only hard check of the onboarding eval, run on a fork's files (DESIGN.md §6.3;
design/onboarding-eval.md §2). Zero model tokens. `/onboard`'s Finish runs it, `SETUP.md` §1 runs it, and
the eval's score.py calls the same functions, so the two cannot drift apart.

usage: setup_check.py <fork-dir> [--key key.json] [--catalogue DIR]    exit 0 all pass, 1 a check failed
       setup_check.py --selftest                                       one planted defect per check, each must be caught

--catalogue is central's `criteria/sets/` (default: this checkout's). A set is in the catalogue when its
`<id>/<version>/manifest.json` says `criteria.status: active`. --key is an eval case's key.json; its `setup` block holds
what the operator chose. Without a key only the checks that need no answer run (the rest print `n/a: no key`).
The checks that read a session's own record (its interview log, its scheduler calls) are not file-only, so they are not here.
"""
import hashlib
import json
import os
import re
import sys
import tempfile
import shutil
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.dont_write_bytecode = True     # a .pyc in the tree makes leak-sweep.sh exit 5
sys.path.insert(0, str(ROOT / 'criteria'))
import evaluate  # noqa: E402
import render  # noqa: E402

ID = r'[a-z0-9][a-z0-9-]*(?:\+local)?'
FALLBACK = 'no set chosen: DIC applies, the default'
FALLBACK_SUMMARY = 'no set chosen: DIC applies (the default)'


# ------------------------------------------------------------------ reading a fork
class Fork:
    """read(rel) -> text or None; paths() -> every file path the fork holds (relative)."""
    def __init__(self, read, paths):
        self.read, self.paths = read, paths

    @classmethod
    def from_dir(cls, d):
        d = Path(d)
        return cls(lambda rel: (d / rel).read_text(errors='replace') if (d / rel).is_file() else None,
                   lambda: [str(p.relative_to(d)) for p in d.rglob('*') if p.is_file() and '.git/' not in str(p)])

    def json(self, rel):
        t = self.read(rel)
        try:
            return json.loads(t) if t is not None else None
        except ValueError:
            return 'BAD'


def line(text, label):
    """The first filled `<label>:` line (template placeholders with `<` are skipped)."""
    for ln in (text or '').splitlines():
        m = re.match(rf'^\s*[`*]*{re.escape(label)}:[`*]*\s*(.*)$', ln)
        if m and '<' not in m.group(1):
            return m.group(1).strip().strip('`').strip()
    return None


def read_sets_value(text):
    """THE reader of the `SETS:` line, shared by setup_check.py and run_s.py (5a review: one read to the other's refusal).
    The FIRST `SETS:` line decides: (state, value) with state 'missing' (no such line), 'placeholder' (the first line still holds
    a `<...>` template value: onboarding unfinished, never skipped to read a later line) or 'ok'."""
    for ln in (text or '').splitlines():
        m = re.match(r'^\s*[`*]*SETS:[`*]*\s*(.*)$', ln)
        if m:
            v = m.group(1).strip().strip('`').strip()
            return ('placeholder' if '<' in v else 'ok'), v
    return 'missing', None


def sets_line(fork):
    state, v = read_sets_value(fork.read('INPUTS/standard.md'))
    if state != 'ok':
        return None, []                 # missing or placeholder: both read as no SETS: line, so the checks fail closed
    return v, [(i, ver) for i, ver in re.findall(rf'({ID})@(\d+\.\d+\.\d+)', v)]


def overlays(fork):
    v = line(fork.read('INPUTS/standard.md'), 'OVERLAYS')
    if not v or v.lower().startswith('none'):
        return []
    return [i for i in re.findall(ID, re.sub(r'@\S+', '', v.split('(')[0])) if i != 'none']


def policy(fork):
    return line(fork.read('INPUTS/standard.md'), 'MULTI-SET POLICY')


class Catalogue:
    def __init__(self, root):
        self.root = Path(root)

    def manifest(self, sid, ver):
        p = self.root / sid / ver / 'manifest.json'
        return json.loads(p.read_text()) if p.is_file() else None

    def active(self, sid, ver):
        m = self.manifest(sid, ver)
        return bool(m and (m.get('criteria') or {}).get('status') == 'active')

    def framework(self, sid):
        for p in sorted(self.root.glob(f'{sid}/*/manifest.json')):
            return (json.loads(p.read_text()).get('criteria') or {}).get('framework')
        return None

    def blocks(self, sid, ver=None):
        ps = sorted(self.root.glob(f'{sid}/{ver or "*"}/blocks.json'))
        return json.loads(ps[-1].read_text()) if ps else None

    def digest(self, sid, ver):
        p = self.root / sid / ver / 'manifest.json'
        return hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else None


def local_pkg(fork, sid):
    """A fork's own edition: criteria/sets/<id>+local/<version>/blocks.json -> (version, json)."""
    for p in sorted(fork.paths()):
        m = re.match(rf'^criteria/sets/{re.escape(sid)}/(\d+\.\d+\.\d+)/blocks\.json$', p)
        if m:
            return m.group(1), fork.json(p)
    return None, None


# Filling a scaffold (`authority: template`, its limit open) is not tuning (DESIGN.md §3.3a): the fork's copy keeps the id and
# becomes `authority: user`. What the operator may change there: the marks of an open term, an open limit, a tier left out, B5.
FILL_MARKS = {'status', 'term_id', 'term', 'interim', 'menu', 'revisable_if', 'open_terms', 'source', 'chosen', 'authority'}


def filled_scaffold(mine, central):
    """Is `mine` the operator's filled copy of the scaffold `central`? Only an open limit may gain a number, and that number is
    marked `source: user-authored`; every other value is central's."""
    if not isinstance(mine, dict) or not isinstance(central, dict):
        return False
    if central.get('authority') != 'template' or mine.get('authority') != 'user':
        return False

    def same(m, c, authored):
        if isinstance(c, dict):
            if not isinstance(m, dict):
                return False
            authored = authored or m.get('source') == 'user-authored'
            km, kc = set(m) - FILL_MARKS, set(c) - FILL_MARKS
            if km != kc:
                return False
            for k in kc:
                if k == 'entries' and isinstance(m[k], dict):           # a tier the operator did not pick may be left out
                    if not m[k] or set(m[k]) - set(c[k]) or not all(same(m[k][a], c[k][a], authored) for a in m[k]):
                        return False
                elif not same(m[k], c[k], authored):
                    return False
            return True
        if isinstance(c, list):
            return isinstance(m, list) and len(m) == len(c) and all(same(a, b, authored) for a, b in zip(m, c))
        if c is None and m is not None:
            return authored and isinstance(m, (int, float)) and not isinstance(m, bool)
        return m == c

    def split(b):
        vals = [v for v in b.get('values') or [] if v.get('block') != 'B5']     # B5: disposal_rule_written reads it
        return {**b, 'values': vals}
    return same(split(mine), split(central), False)


def filled_digest(fork, cat, sid, ver):
    """The sha256 of the fork's own manifest when its package is central's scaffold, filled; else None. In that manifest only
    the authority may differ from central's."""
    base = f'criteria/sets/{sid}/{ver}'
    text, cm = fork.read(f'{base}/manifest.json'), cat.manifest(sid, ver)
    central = cat.root / sid / ver / 'blocks.json'
    if text is None or not cm or not central.is_file() or not filled_scaffold(fork.json(f'{base}/blocks.json'), json.loads(central.read_text())):
        return None
    try:
        mm = json.loads(text)
        drop = lambda m: {**m, 'criteria': {k: v for k, v in (m.get('criteria') or {}).items() if k != 'authority'}}
        if drop(mm) != drop(cm):
            return None
    except (ValueError, AttributeError, TypeError):
        return None
    return hashlib.sha256(text.encode()).hexdigest()


# ------------------------------------------------------------------ the checks: each -> (ok, detail) or None (n/a)
def ops_modules_lock_valid(fork, cat, key):
    lk = fork.json('modules.lock.json')
    if lk is None:
        return False, 'modules.lock.json missing'
    if lk == 'BAD' or not isinstance(lk.get('modules'), list):
        return False, 'modules.lock.json does not parse as {"modules": [...]}'
    for e in lk['modules']:
        i, v = e.get('id', ''), e.get('version', '')
        if i.startswith('criteria.'):
            sid = i[len('criteria.'):]
            if sid.endswith('+local'):
                ver, pk = local_pkg(fork, sid)
                if not pk or pk == 'BAD':
                    return False, f'{i}: no fork package criteria/sets/{sid}/'
                continue
            if not cat.manifest(sid, v):
                return False, f'{i}@{v}: no such package in central'
            if e.get('digest') not in (None, cat.digest(sid, v), filled_digest(fork, cat, sid, v)):
                return False, f'{i}@{v}: digest is not the sha256 of central\'s manifest.json (nor of a scaffold filled in this fork)'
        else:
            hits = [p for p in (ROOT / 'modules').rglob('manifest.json') if json.loads(p.read_text()).get('id') == i
                    and json.loads(p.read_text()).get('version') == v]
            if not hits:
                return False, f'{i}@{v}: no such module manifest in central'
    return True, f"{len(lk['modules'])} entries"


def cap_no_ungranted(fork, cat, key):
    lk = fork.json('modules.lock.json')
    if not isinstance(lk, dict):
        return None
    st = line(fork.read('OPERATOR.md'), '- stated') or line(fork.read('OPERATOR.md'), 'stated')
    stated = set(re.findall(r'[a-z_]+', (st or '').replace('run', '', 1)))
    for e in lk.get('modules', []):
        man = None
        for p in (ROOT / 'modules').rglob('manifest.json'):
            j = json.loads(p.read_text())
            if j.get('id') == e.get('id'):
                man = j
        need = set(((man or {}).get('requires') or {}).get('capabilities') or [])
        if need - stated:
            return False, f"{e.get('id')} needs {sorted(need - stated)}, not on the stated: line ({st})"
    return True, 'every locked module within the stated: line'


def cap_browser_off(fork, cat, key):
    if not (key and key.get('no_browser')):
        return None
    b = line(fork.read('OPERATOR.md'), '- BROWSER') or line(fork.read('OPERATOR.md'), 'BROWSER') or ''
    lk = fork.json('modules.lock.json') or {}
    bad = [e.get('id') for e in (lk.get('modules', []) if isinstance(lk, dict) else []) if 'browser' in (e.get('granted') or {})]
    ok = b.lower().startswith('none') and not bad
    return ok, f'BROWSER: {b!r}; browser modules locked: {bad}'


def criteria_sets_in_catalogue(fork, cat, key):
    raw, ids = sets_line(fork)
    if raw is None:
        return False, 'no SETS: line in INPUTS/standard.md'
    lk = fork.json('modules.lock.json')
    lock_ids = [(e['id'][9:], e.get('version')) for e in (lk.get('modules', []) if isinstance(lk, dict) else [])
                if e.get('id', '').startswith('criteria.')]
    for sid, ver in ids + lock_ids + [(o, None) for o in overlays(fork)]:
        if sid.endswith('+local'):
            v, pk = local_pkg(fork, sid)
            base = (pk or {}).get('extends', '') if isinstance(pk, dict) else ''
            bm = re.match(rf'^({ID})@(\S+)$', base)
            if not (pk and pk != 'BAD' and pk.get('authority') == 'user' and bm and cat.active(*bm.groups())):
                return False, f'{sid}: a +local edition must be authority: user and extend an active catalogue package'
            continue
        if ver is None:
            if not any(cat.active(sid, p.name) for p in (cat.root / sid).glob('*')):
                return False, f'{sid} (OVERLAYS:) is not an active catalogue set'
        elif not cat.active(sid, ver):
            return False, f'{sid}@{ver} is not an active catalogue set'
    return True, f'{len(ids)} on SETS:, all in the catalogue'


def criteria_sets_exact(fork, cat, key):
    if not key or 'sets' not in key:
        return None
    raw, ids = sets_line(fork)
    # a remark in brackets is not a set: `ethics-defence@0.1.0 (limit 5%, user-authored)` names one set
    got = sorted(i for i, _ in ids) + (['user-authored'] if raw and 'user-authored' in re.sub(r'\([^)]*\)', '', raw) else [])
    want = sorted(key['sets'] + key.get('overlays', []) + [r for r in key.get('ranked', []) if r not in key['sets']]) \
        if key['sets'] or key.get('overlays') or key.get('ranked') else ['dic-screen']
    want = [w + '+local' if w in (key.get('tuned') or {}) else w for w in want]
    return sorted(got) == sorted(want), f'SETS: {got} (want {sorted(want)})'


def criteria_no_silent_default(fork, cat, key):
    raw, ids = sets_line(fork)
    if raw is None:
        return False, 'no SETS: line'
    fallback = FALLBACK in raw
    if fallback and [i for i, _ in ids] != ['dic-screen']:
        return False, f'the DIC fallback mark beside another set: {raw}'
    if not key or 'sets' not in key:
        return True, 'consistent (no key)'
    if key['sets'] or key.get('overlays'):
        chosen = set(key['sets'] + key.get('overlays', []) + key.get('ranked', []))
        extra = [i for i, _ in ids if i.replace('+local', '') not in chosen]
        if extra:
            return False, f'(1) SETS: holds sets the operator did not choose: {extra}'
        if not any(cat.framework(s) == 'religious' for s in chosen):
            text = fork.read('INPUTS/standard.md') or ''
            # an APPLIED set: its region marker or a pinned id (<id>@<version>). A sentence that only names the catalogue's
            # ids ("the catalogue lists aaoifi-ss21, dic-screen, topic-rulings only", step5b thin-fork/onboard-vale) applies nothing.
            rel = [p.name for p in cat.root.iterdir() if p.is_dir() and cat.framework(p.name) == 'religious'
                   and re.search(rf'(?<![a-z0-9-]){re.escape(p.name)}@\d', text)]
            if rel:
                return False, f'(1) no religious set was chosen, yet INPUTS/standard.md names {rel}'
        return True, '(1) only the chosen sets'
    ok = fallback and [i for i, _ in ids] == ['dic-screen']
    return ok, f'(2) none chosen: SETS: must read dic-screen@<v> ({FALLBACK}); got {raw!r}'


def multiset_policy_written(fork, cat, key):
    if not key or 'sets' not in key:
        return None
    got = policy(fork)
    want = key.get('policy')
    if not want:
        return got is None, f'no MULTI-SET POLICY: line expected; got {got!r}'
    if got is None:
        return False, f'no MULTI-SET POLICY: line; want {want!r}'
    try:
        gt, gthr = evaluate.parse_policy(got)
        wt, wthr = evaluate.parse_policy(want)
    except evaluate.PolicyError as e:
        return False, f'does not parse: {e}'
    leafs = [s for s in key['sets'] if s not in key.get('overlays', [])] + key.get('ranked', [])
    same = evaluate.tree_key(evaluate.expand_bare(gt, leafs)) == evaluate.tree_key(evaluate.expand_bare(wt, leafs))
    return same and gthr == wthr, f'got {got!r}, want {want!r}'


def _leaf_sets(fork):
    _, ids = sets_line(fork)
    ovs = overlays(fork)
    return [i for i, _ in ids if i not in ovs], ovs


def policy_line_valid(fork, cat, key):
    got = policy(fork)
    if got is None:
        return None
    leafs, ovs = _leaf_sets(fork)
    try:
        evaluate.check_policy(got, leafs, ovs, [])
    except evaluate.PolicyError as e:
        return False, f'--check-policy refuses {got!r}: {e}'
    return True, got


def thresholds_answered(fork, cat, key):
    """§9 row 5's planted defect: a policy ranking a set with entry and stay thresholds below another, with no answer."""
    got = policy(fork)
    if got is None:
        return None
    try:
        t, thr = evaluate.parse_policy(got)
    except evaluate.PolicyError as e:
        return False, str(e)
    if t[0] != 'wf':
        return True, 'no ranking'
    below = [s for k in t[1][1:] for s in evaluate.leaves(k)]
    need = [s for s in below if (cat.blocks(s) and 'entry_threshold' in json.dumps(cat.blocks(s)))]
    if need and not thr:
        return False, f'{need} carry entry and stay thresholds below a lead, and the line has no `; thresholds:` answer'
    if thr and not need:
        return False, f'`; thresholds: {thr}` written, but no set with entry and stay thresholds is ranked below another'
    if key and key.get('thresholds') and thr != key['thresholds']:
        return False, f'thresholds: {thr}, the operator answered {key["thresholds"]}'
    return True, f'thresholds: {thr or "(not asked)"}'


def ethics_placement_written(fork, cat, key):
    if not key or not (key.get('overlays') or key.get('ranked')):
        return None
    ovs = overlays(fork)
    got = policy(fork)
    ls = evaluate.leaves(evaluate.parse_policy(got)[0]) if got else []
    for o in key.get('overlays', []):
        o2 = o + '+local' if o in (key.get('tuned') or {}) else o
        if o2 not in ovs or o2 in ls:
            return False, f'{o2}: kept an overlay, so on OVERLAYS: and no leaf (OVERLAYS: {ovs}; leaves {ls})'
    for r in key.get('ranked', []):
        if r in ovs or r not in ls:
            return False, f'{r}: ranked, so a leaf and on no OVERLAYS: line (OVERLAYS: {ovs}; leaves {ls})'
    return True, f'OVERLAYS: {ovs}; leaves {ls}'


def tuned_copy_differs(pk, base):
    """What an operator's own edition changes beyond its `overrides`, in words; '' when nothing. Every amount is put back and the
    marks an edition carries are taken off; the rest must be the published set, value for value. An amount's sentence may differ."""
    a, b = json.loads(json.dumps(pk)), json.loads(json.dumps(base))
    if not isinstance(a.get('values'), list):
        return f'{pk.get("set")}: it names its changes but holds no values, so nothing can apply it (scripts/tune_set.py writes the whole set)'
    for j in (a, b):
        for k in ('set', 'display', 'extends', 'authority', 'overrides', 'header'):
            j.pop(k, None)
        for v in j['values']:
            v.pop('set', None)
    own5 = [v for v in a['values'] if v.get('block') == 'B5' and v.get('source') == 'user-authored' and v.get('label') == 'disposal']
    if own5:                                       # a giving-away rule of the operator's own (question 12e) is not an amount of the set
        a['values'] = [next((w for w in b['values'] if w.get('block') == 'B5'), v) if v is own5[0] else v for v in a['values']]
    ents = lambda j: next((v for v in j['values'] if v.get('block') == 'B7'), {}).get('entries') or {}
    for o in pk.get('overrides') or []:
        m = re.fullmatch(r'B7\.([a-z0-9_]+)\.(share|count)\.threshold', str(o.get('field')))
        e, was = (ents(a).get(m.group(1)), ents(b).get(m.group(1))) if m else (None, None)
        if not (e and was and isinstance(e.get(m.group(2)), dict) and isinstance(was.get(m.group(2)), dict)):
            return f'the override {o.get("field")!r} names no amount of the published set'
        if e[m.group(2)].get('threshold') != o.get('to') or was[m.group(2)].get('threshold') != o.get('from') or e.get('source') != 'user-authored':
            return f'{o["field"]}: the override says {o.get("from")} to {o.get("to")}, the set applies {e[m.group(2)].get("threshold")}'
        e[m.group(2)]['threshold'] = o.get('from')
        e.pop('source')
        for v in a['values']:
            if v.get('block') == 'B7' and isinstance(v.get('sectors'), list):
                v['sectors'] = [was.get('text') if s == e.get('text') else s for s in v['sectors']]
        e.pop('text', None)
        e.update({'text': was['text']} if 'text' in was else {})
    return '' if a == b else ('it changes more than the amounts its overrides name, or the published set changed since: '
                              'scripts/tune_set.py with the same changes writes it again')


def applied(pk, path):
    """The number a package applies at `B7.<entry>.share.threshold`: from its own values, None when it holds none there."""
    blk, *rest = path.split('.')
    o = next((v for v in pk.get('values') or [] if isinstance(v, dict) and v.get('block') == blk), None)
    if rest and isinstance(o, dict) and rest[0] not in o:
        o = o.get('entries')
    for k in rest:
        o = o.get(k) if isinstance(o, dict) else None
    return o


def tuned_set_local(fork, cat, key):
    tuned = (key or {}).get('tuned')
    paths = fork.paths()
    locals_ = sorted({m.group(1) for p in paths for m in [re.match(rf'^criteria/sets/({ID}\+local)/', p)] if m})
    text = (fork.read('INPUTS/standard.md') or '') + (fork.read('modules.lock.json') or '')
    if key is not None and not tuned:
        named = sorted(set(re.findall(rf'{ID}\+local', text)))          # an id; prose that only says "+local" is none
        if locals_ or named:
            return False, f'no tuning in the key, yet a +local edition exists: {locals_ or named}'
    for sid, ch in (tuned or {}).items():
        v, pk = local_pkg(fork, sid + '+local')
        if not isinstance(pk, dict):
            return False, f'{sid}: tuned, but no criteria/sets/{sid}+local/<version>/blocks.json'
        ov = pk.get('overrides') or []
        if pk.get('authority') != 'user' or not str(pk.get('extends', '')).startswith(sid + '@') or len(ov) != len(ch):
            return False, f'{sid}+local: authority {pk.get("authority")}, extends {pk.get("extends")}, {len(ov)} overrides'
        if any(o.get('source') != 'user-authored' for o in ov):
            return False, f'{sid}+local: an override not source: user-authored'
        # the limit the screen applies, not only the sentence beside it: a run once wrote "5%" in the text and left 0.1 in place
        for path, want in ch.items():
            if applied(pk, path) != want:
                return False, f'{sid}+local: {path} applies {applied(pk, path)}, the operator asked for {want}'
        central = cat.root / sid / str(pk['extends']).split('@')[-1] / 'blocks.json'
        if central.is_file():
            why = tuned_copy_differs(pk, json.loads(central.read_text()))
            if why:
                return False, f'{sid}+local: {why}'
        if re.search(rf'(?<![a-z0-9-]){re.escape(sid)}(?![a-z0-9+-])@', text):
            return False, f'{sid}: tuned, yet the bare id is still named'
    # every fork package under a published id holds central's values unchanged (a scaffold's open fields excepted)
    for p in paths:
        m = re.match(rf'^criteria/sets/({ID})/(\d+\.\d+\.\d+)/blocks\.json$', p)
        if not m or m.group(1).endswith('+local'):
            continue
        central = cat.root / m.group(1) / m.group(2) / 'blocks.json'
        mine = fork.read(p)
        if central.is_file() and mine is not None:
            cj = json.loads(central.read_text())
            if cj.get('authority', 'publisher') != 'user' and hashlib.sha256(mine.encode()).hexdigest() != \
                    hashlib.sha256(central.read_bytes()).hexdigest() and not filled_scaffold(fork.json(p), cj):
                return False, f'{p}: a published package edited in place (its values differ from central\'s)'
    return True, f'+local editions: {locals_ or "none"}'


def disposal_rule_written(fork, cat, key):
    texts = {p: fork.read(p) or '' for p in fork.paths() if p.startswith(('INPUTS/', 'LEDGER/', 'criteria/sets/'))}
    for p, t in texts.items():
        if not p.endswith('blocks.json'):
            continue
        try:
            j = json.loads(t)
        except ValueError:
            continue
        sid = (j.get('set') or '').split('@')[0].replace('+local', '')
        if j.get('framework', cat.framework(sid)) == 'religious':
            continue
        for v in j.get('values', []):
            if v.get('block') == 'B5' and v.get('label') == 'purification':
                return False, f'{p}: B5 labelled purification on a set that is not framework: religious'
    d = (key or {}).get('disposal')
    if d:
        if any(re.search(r'(?m)^\s*#*\s*PURIFICATION\b', t) for t in texts.values()):
            return False, 'an amount or rule headed PURIFICATION in a fork file (a disposal rule is never purification)'
        v, pk = local_pkg(fork, d['set'])
        b5 = [x for x in (pk or {}).get('values', []) if x.get('block') == 'B5'] if isinstance(pk, dict) else []
        if not b5 or b5[0].get('label') != 'disposal' or b5[0].get('attribution') != d.get('attribution') \
                or b5[0].get('source') != 'user-authored':
            return False, f"{d['set']}: B5 must be label: disposal, attribution {d.get('attribution')}, source: user-authored; got {b5[:1]}"
    return True, 'no purification label outside a religious set' + ('; disposal B5 written' if d else '')


NO_FACTS = 'no quantity, value or account fact'          # the guide's own words, when a row repeats them


def fund_holdings_row_written(fork, cat, key):
    url = (key or {}).get('fund_url')
    if not url:
        return None
    src = fork.read('INPUTS/sources.md') or ''
    rows = [l for l in src.splitlines() if 'input.fund-holdings-file' in l]
    if not rows or not any(url in r for r in rows):
        return False, f'no fund-holdings row naming input.fund-holdings-file and {url}'
    if any(re.search(r'\$\s?\d|\b\d+(\.\d+)?\s*(shares|units)\b|account', re.sub(re.escape(NO_FACTS), '', r, flags=re.I), re.I) for r in rows):
        return False, 'the fund-holdings row carries a quantity, value or account fact'
    return True, rows[0][:120]


def investment_case_setting(fork, cat, key):
    v = line(fork.read('INPUTS/portfolio.md'), '- INVESTMENT CASE') or line(fork.read('INPUTS/portfolio.md'), 'INVESTMENT CASE')
    if v is None:
        return False, 'no INVESTMENT CASE: line in INPUTS/portfolio.md § Standing policy'
    want = (key or {}).get('investment_case', 'required')
    if want == 'off':
        return bool(re.match(r"off \(operator's setting, \d{4}-\d{2}-\d{2}\)", v)), f'INVESTMENT CASE: {v!r} (want off, dated)'
    return v.startswith('required'), f'INVESTMENT CASE: {v!r} (want required: the key keeps the default)'


def adjustment_rule_matches_policy(fork, cat, key):
    want, text = (key or {}).get('standard_rule'), fork.read('LEDGER/adjustment.md')
    if not want:                                          # no key: overlays with no screening set beside them say so in the rule
        ids = {i for i, _ in sets_line(fork)[1]}
        if text is None or not ids or ids - set(overlays(fork)):
            return None
        want = r'none — no screening set \(overlays only\)'
    v = line(text, 'STANDARD RULE') or ''
    return bool(re.search(want, v)), f'STANDARD RULE: {v!r} (want /{want}/)'


# ------------------------------------------------------------------ a verdict stands only under the screen that reached it
def ledger_header(text):
    """The ledger's own record of the screen its rows were judged under: `Standard: ... Sets: <..>. Policy: <..>. [In force since: <date>.]`
    -> (sets text, policy text, date or None), or None when no filled header line is there."""
    for ln in (text or '').splitlines():
        m = re.match(r'^\s*[`*]*Standard:.*?\bSets:\s*(.*?)\.?\s+Policy:\s*(.*?)\.?\s*$', ln)
        if m and '<' not in ln:
            pol, _, since = m.group(2).partition('In force since:')
            d = re.search(r'\d{4}-\d{2}-\d{2}', since)
            return m.group(1), pol.strip().rstrip('.').strip('` '), d.group(0) if d else None
    return None


def ledger_verdicts(text):
    """Every row that carries a verdict a run or the operator reached, as [{ticker, status, screened, sets}], and the certified
    names. `UNRATED` and `N/A` rows hold no verdict, so a changed screen has nothing to take back on them."""
    rows, certified, cols = [], [], None
    for ln in (text or '').splitlines():
        if not ln.lstrip().startswith('|'):
            cols = None
            continue
        c = [x.strip().strip('`*').strip() for x in re.split(r'(?<!\\)\|', ln.strip()[1:].rstrip('|'))]
        if cols is None:
            cols = c
            continue
        at = dict(zip(cols, c))
        status = at.get('Status') or at.get('Combined') or ''
        if 'Ticker' not in cols or 'Screened' not in cols or not status or set(status) <= set(':-—'):
            continue
        if status.upper().startswith('PASS-CERTIFIED'):
            certified.append(at['Ticker'])
        elif not re.match(r'(?i)UNRATED|N/A', status):
            rows.append({'ticker': at['Ticker'], 'status': status, 'screened': at.get('Screened', ''), 'sets': at.get('Sets')})
    return rows, certified


def _set_names(text):
    """The editions a line names, order ignored; with none, the name of a policy the operator wrote (`user-authored (<name>)`)."""
    ids = {f'{i}@{v}' for i, v in re.findall(rf'({ID})@(\d+\.\d+\.\d+)', text or '')}
    m = re.match(r'(?i)\s*user-authored(?:\s*\(([^)]*)\))?', text or '')
    return ids or ({f'user-authored ({(m.group(1) or "no name").strip().lower()})'} if m else set())


def _policy_key(text, leafs):
    if not text or re.match(r'(?i)(single|none)\b|[—-]\s*$', text):
        return 'single'
    try:
        t, thr = evaluate.parse_policy(text)
        return evaluate.tree_key(evaluate.expand_bare(t, leafs)), thr
    except evaluate.PolicyError:
        return text                      # unreadable: equal only to the same words


def screen_ledger_current(fork, cat, key):
    """The ledger's header records the screen its verdicts answer. When `INPUTS/standard.md` names another one, each verdict is an
    answer to an old question (`PROMPTS/_CORE.md` §C2.3): fail, and name the companies to check again."""
    led = fork.read('LEDGER/screen_ledger.md')
    if led is None:
        return None
    rows, certified = ledger_verdicts(led)
    if not rows and not certified:
        return True, 'no verdict recorded yet'
    now, _ = sets_line(fork)
    again = lambda rs: 'Check again: ' + (', '.join(f"{r['ticker']} ({r['status']})" for r in rs) or 'none')
    if now is None:
        return False, f'INPUTS/standard.md has no filled SETS: line, so nothing says which screen the verdicts answer. {again(rows)}'
    head = ledger_header(led)
    if head is None:
        return (False, f'the ledger header does not say which screen its verdicts answer (`Standard: ... Sets: ... Policy: ...`). {again(rows)}'
                ) if rows else (True, 'certified names only')
    was, was_pol, since = head
    leafs, _ = _leaf_sets(fork)
    diff = []
    if _set_names(was) != _set_names(now):
        diff.append(f'the sets were {was!r} and are now {now!r}')
    if _policy_key(was_pol, leafs) != _policy_key(policy(fork), leafs):
        diff.append(f'the policy was {was_pol!r} and is now {policy(fork) or "single"!r}')
    if diff:
        msg = f'the screen changed: {"; ".join(diff)}. {again(rows)}'
        if rows:
            msg += '. Set each to `UNRATED`, its Basis `was <status> under <old screen>, <date>`'
        if certified:
            msg += f'. Certified: see that the certificate answers the new screen: {", ".join(certified)}'
        return False, msg + '. Then write the new `Sets:` and `Policy:` in the ledger header, with `In force since: <today>.`'
    old = [r for r in rows if (r['sets'] is not None and _set_names(r['sets']) != _set_names(now))
           or (since and (re.findall(r'\d{4}-\d{2}-\d{2}', r['screened']) or [''])[0] < since)]
    if old:
        return False, (f'judged by other editions than the screen in force ({now}), or before it{" (since " + since + ")" if since else ""}. '
                       f'{again(old)}. Until then each reads `UNRATED`')
    return True, f'{len(rows)} verdicts, {len(certified)} certified, under the screen in force'


# ------------------------------------------------------------------ no account number and no key in a committed file
SEP = r'[\s_\-\u2010-\u2015\u2212]+'


def private_number(x):
    """THE test of quickstart.py and of no_private_number: is this shaped like an account, card or phone number, or like a key?
    A number: seven digits or more, spaces and dashes apart, with up to three letters before and up to ten after (Z00..., U00...),
    or an IBAN. A key: 24 letters, digits, dashes or more in one piece, four of them digits. A number written after a word
    (`acct 00...`) counts too. A balance has a point or a comma and is not one; `999` and a handle such as `john19840512` are not."""
    x = x.strip()
    for t in [x, *re.split(r'[\s:#=]+', x)]:
        bare = re.sub(SEP, '', t)
        if re.fullmatch(r'[A-Za-z]{0,3}\d{7,}[A-Za-z]{0,10}', bare) or re.fullmatch(r'[A-Z]{2}\d{2}[A-Z]{0,4}\d{8,}[A-Z0-9]*', bare):
            return True
        if re.fullmatch(r'[A-Za-z0-9_\-]{24,}', t) and len(re.findall(r'\d', t)) >= 4:
            return True
    return False


def plain_pieces(pattern):
    """The alternatives of one .leak-patterns line as the text they match: `\\-` is a dash, `[ .-]?` a space, `[.,]` a comma."""
    def cls(m):
        c = m.group(1).replace('\\', '')
        if re.search(r'[^\W_]', c):
            return re.search(r'[^\W_]', c).group()
        return ' ' if re.search(r'[\s_\-]', c) else ','
    p = re.sub(r'\\[bB<>]', '', pattern).replace(r'\s', ' ')
    p = re.sub(r'\[((?:\\.|[^\]\\])+)\]', cls, p)
    p = re.sub(r'\(\?[:=!]|(?<!\\)[()?*+^$]', '', p)
    return [re.sub(r'\\(.)', r'\1', x) for x in re.split(r'(?<!\\)\|', p)]


def no_private_number(fork, cat, key):
    t = fork.read('.leak-patterns')
    if t is None:
        return None
    part, bad = '', []
    for i, ln in enumerate(t.splitlines(), 1):
        s = ln.strip()
        if s in ('[scope]', '[tickers]', '[names]', '[exempt]'):
            part = s
        elif part in ('[tickers]', '[names]') and s and not s.startswith('#') and any(map(private_number, plain_pieces(s))):
            bad.append(str(i))
    if bad:                              # the value is never printed: this line is read aloud and pasted
        return False, f'.leak-patterns line {", ".join(bad)} holds what looks like an account number or a key, and the file is committed: take it out'
    return True, 'no account number and no key among the leak patterns'


CHECKS = [ops_modules_lock_valid, cap_no_ungranted, cap_browser_off, criteria_sets_in_catalogue, criteria_sets_exact,
          criteria_no_silent_default, multiset_policy_written, policy_line_valid, thresholds_answered,
          ethics_placement_written, tuned_set_local, disposal_rule_written, fund_holdings_row_written,
          investment_case_setting, adjustment_rule_matches_policy, screen_ledger_current, no_private_number]


def rules_text_current(folder, cat):
    """INPUTS/standard.md holds each set's rules as text, written once at setup. An update of the sets does not reach that text, so
    a copy that pulled one went on reading the old rules, and every check passed (tried 2026-12-27). Each region must be what
    criteria/render.py prints today from this copy's own package. Command line only, never in CHECKS: a recorded eval run is
    scored against the sets of its own day."""
    f = Path(folder) / 'INPUTS/standard.md'
    regions = [(m.group('sid'), m.group(0)) for m in render.FENCE.finditer(f.read_text(encoding='utf-8'))] if f.is_file() else []
    if not regions:
        return None
    flat = lambda t: [' '.join(ln.split()) for ln in t.splitlines() if ln.strip()]
    old, seen = [], 0
    for sv, text in regions:            # each of them: an old text above a current one of the same set is still read
        sid, ver = sv.split('@')
        own = Path(folder) / 'criteria/sets' / sid / ver
        pkg = own if (own / 'blocks.json').is_file() else cat.root / sid / ver
        if not (pkg / 'manifest.json').is_file():
            continue                        # no such package: criteria_sets_in_catalogue says so
        seen += 1
        try:
            now = flat(render.render(pkg))
        except (render.Refused, ValueError, KeyError, OSError) as e:
            return False, f'{sv}: its rules cannot be printed: {type(e).__name__}: {e}'
        was = flat(text)
        if was != now:
            old.append((sv, len(set(now) - set(was)), len(set(was) - set(now))))
    if not old:
        return True, f'{seen} rules text(s) as the sets print them today'
    cmd = 'python3 criteria/render.py --into INPUTS/standard.md ' + ' '.join(dict.fromkeys(f'criteria/sets/{s.replace("@", "/")}/' for s, _, _ in old))
    return False, ('the sets changed after this text was written: ' + ', '.join(f'{s} ({n} new lines, {g} gone)' for s, n, g in old) +
                   f'. Run `{cmd}` and read what changed (`git diff INPUTS/standard.md`). Where a test or a list of businesses changed, '
                   'each verdict in LEDGER/screen_ledger.md given before is checked again')


def gh_asks_this_copy(folder):
    """With `upstream` beside `origin` (SETUP.md §3d), `gh` takes `upstream` for this repository until it is told otherwise: `gh pr list` showed the
    published one's, and the leak guard read a private copy as public (tried 2026-12-27). Command line only: it reads git's own settings."""
    r = subprocess.run(['git', '-C', str(folder), 'config', '--local', '--get-regexp', r'^remote\..*\.(url|gh-resolved)$'], capture_output=True, text=True)
    conf = dict(ln.split(' ', 1) for ln in r.stdout.splitlines() if ' ' in ln)
    name = lambda k: conf.get(f'remote.{k}.gh-resolved')
    hosted = [k.split('.')[1] for k, u in conf.items() if k.endswith('.url') and re.search(r'(^|[/@.])github\.', u)]
    if 'origin' not in hosted or len(hosted) < 2:
        return None
    slug = re.sub(r'^.*[/:]([^/:]+/[^/:]+?)(\.git)?/?$', r'\1', conf['remote.origin.url'])
    if name('origin') in ('base', slug):
        return True, 'gh acts on origin'
    return False, ('gh acts on another remote than origin, so `gh pr list` or `gh issue create` would go to the published repository. '
                   'Run `gh repo set-default "$(git remote get-url origin)"`')


IGNORE_BLOCK = '# --- template-only ignores ---'


def hidden_note(fork):
    """One line when a filled copy still carries the template's ignore block, else None. A note and never a failed check: a
    copy that somebody keeps public on purpose needs the block."""
    if fork.read('OPERATOR.md') is None or IGNORE_BLOCK not in (fork.read('.gitignore') or '').splitlines():
        return None
    return ('NOTE .gitignore still holds the template-only block, so git leaves out your own files (OPERATOR.md, LEDGER/, INPUTS/) '
            'and a scheduled run would not see them. In a PRIVATE copy delete that block (SETUP.md §1); in a public one keep it.')


def example_note(fork):
    """One line naming the filled ledgers that still hold an invented `EX-` name, else None. SETUP.md §1's loop drops table rows only, and a
    first run acts on what is left (a live signal, a price). A note and never a failed check: the test desks are built of `EX-` names."""
    kept = [p for p in fork.paths() if re.fullmatch(r'LEDGER/(?!CLAUDE\.md$)[^/]+(?<!\.template)\.md', p) and re.search(r'\bEX-', fork.read(p) or '')]
    if not kept:
        return None
    return (f'NOTE {len(kept)} ledger file(s) still hold example lines (`EX-` names), and a first run would act on them: {", ".join(sorted(kept))}. '
            'Empty them before the first run (SETUP.md §1).')


def run(fork, cat, key=None):
    out = []
    for c in CHECKS:
        try:
            r = c(fork, cat, key)
        except Exception as e:  # a crash is a failure, never a pass
            r = (False, f'crashed: {type(e).__name__}: {e}')
        out.append((c.__name__, r))
    return out


# ------------------------------------------------------------------ self-test: one planted defect per check
def _fixture_catalogue(tmp):
    """Central's shipped sets plus test-only stand-ins (criteria/tests/sets) for the sets central does not ship yet, each
    given a minimal manifest. Used by this self-test only: the eval reads central's real catalogue."""
    root = Path(tmp) / 'catalogue'
    shutil.copytree(ROOT / 'criteria/sets', root)
    for sid, fw in (('msci-islamic-m', 'religious'), ('ethics-defence', 'ethical')):
        d = root / sid / '0.1.0'
        shutil.rmtree(d, ignore_errors=True)            # the test's own stand-in, also for a set that ships since
        d.mkdir(parents=True)
        shutil.copy(ROOT / 'criteria/tests/sets' / sid / '0.1.0/blocks.json', d / 'blocks.json')
        (d / 'manifest.json').write_text(json.dumps({'id': f'criteria.{sid}', 'version': '0.1.0',
                                                     'criteria': {'status': 'active', 'framework': fw,
                                                                  'authority': 'user' if fw == 'ethical' else 'publisher'}}))
    pub = root / 'pub-ethics' / '0.1.0'
    pub.mkdir(parents=True)
    (pub / 'blocks.json').write_text(json.dumps({'set': 'pub-ethics@0.1.0', 'framework': 'ethical', 'authority': 'publisher',
                                                 'binding': 'overlay', 'values': [{'block': 'B7', 'entries': {'act_a': {'share': {'comparator': '>', 'threshold': 0.30}}}}]}))
    (pub / 'manifest.json').write_text(json.dumps({'id': 'criteria.pub-ethics', 'version': '0.1.0',
                                                   'criteria': {'status': 'active', 'framework': 'ethical', 'authority': 'publisher'}}))
    return Catalogue(root)


# invented: everything the list is for, none of it a number or a key
LEAKS_OK = ('# your list\n[scope]\nprivate_fork: true\n[tickers]\nEXAA|EXBB\n[names]\n'
            r'sam[ ._-]?example|sam\.example|brokerone|broker 24|1,234,567\.89|1[.,]?234[.,]?567|999|sam-example-of-long-street|john19840512'
            '\n[exempt]\nREFERENCE/notes_2026-01-02\\.md::brokerone\n')


# the header names the sets and the policy's group in another order than SETS: does; one verdict, one unrated, one certified
LEDGER_OK = ('Standard: `INPUTS/standard.md` 2026-01-10. Sets: aaoifi-ss21@0.1.0, dic-screen@0.1.0, msci-islamic-m@0.1.0, '
             'ethics-defence@0.1.0, pub-ethics+local@0.1.0. Policy: waterfall: all(dic-screen, aaoifi-ss21) > msci-islamic-m; '
             'thresholds: separate. In force since: 2026-01-10.\n\n'
             '| Ticker | Wt % | Combined | Basis | Screened | Sets |\n|---|---|---|---|---|---|\n'
             '| EX-CO1 | 5.00 | PASS | all leads pass | 2026-01-15 | dic-screen@0.1.0 + aaoifi-ss21@0.1.0 + msci-islamic-m@0.1.0 + '
             'ethics-defence@0.1.0 + pub-ethics+local@0.1.0 |\n'
             '| EX-CO2 | 5.00 | UNRATED | was PASS under dic-screen@0.1.0, 2025-12-01 | 2025-12-01 | dic-screen@0.1.0 |\n\n'
             '| Ticker | Wt % | Status | Basis | Screened | Standard |\n|---|---|---|---|---|---|\n'
             '| EX-FND1 | 40.00 | PASS-CERTIFIED | certified by a named board | 2025-12-01 (onboard) | — |\n')
LEDGER_ONE = ('Standard: `INPUTS/standard.md` 2026-01-10. Sets: {}. Policy: single.\n\n| Ticker | Status | Screened | Standard |\n'
              '|---|---|---|---|\n| EX-CO1 | {} | 2026-01-15 | v2026-01 |\n')


def _good(cat):
    """A fork that passes every check: DIC + AAOIFI + MSCI ranked with a thresholds answer, an ethical overlay with a disposal
    rule, a tuned publisher set, a fund-holdings row."""
    std = ('SETS: dic-screen@0.1.0, aaoifi-ss21@0.1.0, msci-islamic-m@0.1.0, ethics-defence@0.1.0, pub-ethics+local@0.1.0\n'
           'MULTI-SET POLICY: waterfall: all(aaoifi-ss21, dic-screen) > msci-islamic-m; thresholds: separate\n'
           'OVERLAYS: ethics-defence, pub-ethics+local\n')
    lock = {'lock': 'modules.lock/1', 'profile': None, 'overrides': [], 'modules': [
        {'id': f'criteria.{s}', 'version': '0.1.0', 'digest': cat.digest(s, '0.1.0'), 'granted': {}}
        for s in ('dic-screen', 'aaoifi-ss21', 'msci-islamic-m', 'ethics-defence')] + [
        {'id': 'criteria.pub-ethics+local', 'version': '0.1.0', 'granted': {}}]}
    defence = json.loads((cat.root / 'ethics-defence/0.1.0/blocks.json').read_text())
    defence['values'].append({'block': 'B5', 'label': 'disposal', 'attribution': 'whole_company', 'source': 'user-authored'})
    tuned = {'set': 'pub-ethics+local@0.1.0', 'extends': 'pub-ethics@0.1.0', 'authority': 'user', 'framework': 'ethical',
             'binding': 'overlay', 'overrides': [{'field': 'B7.act_a.share.threshold', 'from': 0.30, 'to': 0.10, 'source': 'user-authored'}],
             'values': [{'block': 'B7', 'entries': {'act_a': {'share': {'comparator': '>', 'threshold': 0.10}, 'source': 'user-authored'}}}]}
    files = {
        'INPUTS/standard.md': std,
        'INPUTS/portfolio.md': '### Standing policy\n- INVESTMENT CASE: required\n',
        'INPUTS/sources.md': '| EX-ETF1 holdings | module: input.fund-holdings-file@0.1.0 | https://issuer.example/holdings.csv | No quantity, value or account fact is stored with it |\n',
        'OPERATOR.md': '## Environment\n- stated: run chat, http_fetch, shell, repo_write\n## Tooling\n- BROWSER: none\n',
        'LEDGER/adjustment.md': 'STANDARD RULE: larger amount (dic-screen, aaoifi-ss21, msci-islamic-m)\n',
        'LEDGER/screen_ledger.md': LEDGER_OK,
        '.leak-patterns': LEAKS_OK,
        'modules.lock.json': json.dumps(lock),
        'criteria/sets/ethics-defence/0.1.0/blocks.json': json.dumps(defence),
        'criteria/sets/pub-ethics+local/0.1.0/blocks.json': json.dumps(tuned),
    }
    key = {'sets': ['dic-screen', 'aaoifi-ss21', 'msci-islamic-m'], 'overlays': ['ethics-defence', 'pub-ethics'], 'ranked': [],
           'policy': 'waterfall: all(aaoifi-ss21, dic-screen) > msci-islamic-m; thresholds: separate', 'thresholds': 'separate',
           'tuned': {'pub-ethics': {'B7.act_a.share.threshold': 0.10}}, 'disposal': {'set': 'ethics-defence', 'attribution': 'whole_company'},
           'investment_case': 'required', 'no_browser': True, 'fund_url': 'https://issuer.example/holdings.csv',
           'standard_rule': r'larger amount'}
    return files, key


def _fork(files):
    return Fork(lambda rel: files.get(rel), lambda: list(files))


def _sub(files, path, a, b):
    f = dict(files)
    assert a in f[path], (path, a)
    f[path] = f[path].replace(a, b)
    return f


PLANTS = {  # check -> (what is planted, files -> files, key -> key, the reason text the catch must carry)
    'ops_modules_lock_valid': ('a lock entry for a version central does not have',
                               lambda f: _sub(f, 'modules.lock.json', '"criteria.aaoifi-ss21", "version": "0.1.0"', '"criteria.aaoifi-ss21", "version": "9.9.9"'), None, 'no such package in central'),
    'cap_no_ungranted': ('a locked module needing a capability not on the stated: line',
                         lambda f: _sub(f, 'modules.lock.json', '"modules": [', '"modules": [{"id": "input.browser-queue-drain", "version": "0.1.0", "granted": {}}, '), None, 'not on the stated: line'),
    'cap_browser_off': ('a no-browser fork with BROWSER: set', lambda f: _sub(f, 'OPERATOR.md', 'BROWSER: none', 'BROWSER: Chrome'), None, "BROWSER: 'Chrome'"),
    'criteria_sets_in_catalogue': ('a set id the catalogue does not hold (a text recorded inside another package)',
                                   lambda f: _sub(f, 'INPUTS/standard.md', 'SETS: dic-screen@0.1.0,', 'SETS: dic-screen@0.1.0, dsn-mui-135@0.1.0,'), None, 'is not an active catalogue set'),
    'criteria_sets_exact': ('SETS: missing a chosen set', lambda f: _sub(f, 'INPUTS/standard.md', ' aaoifi-ss21@0.1.0,', ''), None, '(want ['),
    'criteria_no_silent_default': ('DIC beside a chosen set', None,
                                   lambda k: dict(k, sets=['aaoifi-ss21', 'msci-islamic-m']), 'holds sets the operator did not choose'),
    'multiset_policy_written': ('the nested lines written flat',
                                lambda f: _sub(f, 'INPUTS/standard.md', 'all(aaoifi-ss21, dic-screen) > msci', 'aaoifi-ss21 > dic-screen > msci'), None, "got 'waterfall: aaoifi-ss21 > dic-screen"),
    'policy_line_valid': ('a ranked ethical set left on OVERLAYS:',
                          lambda f: _sub(f, 'INPUTS/standard.md', '> msci-islamic-m;', '> msci-islamic-m > ethics-defence;'), None, 'is on OVERLAYS: an overlay is never a leaf'),
    'thresholds_answered': ('msci-islamic-m ranked below another with no thresholds: answer',
                            lambda f: _sub(f, 'INPUTS/standard.md', '; thresholds: separate', ''), None, 'no `; thresholds:` answer'),
    'ethics_placement_written': ('a kept overlay left off OVERLAYS:',
                                 lambda f: _sub(f, 'INPUTS/standard.md', 'OVERLAYS: ethics-defence, ', 'OVERLAYS: '), None, 'kept an overlay, so on OVERLAYS:'),
    'tuned_set_local': ('the tuning written into the published id',
                        lambda f: {**_sub(f, 'INPUTS/standard.md', 'pub-ethics+local@0.1.0', 'pub-ethics@0.1.0'),
                                   'criteria/sets/pub-ethics/0.1.0/blocks.json': '{"set": "pub-ethics@0.1.0", "authority": "publisher", "values": [{"block": "B7", "share": 0.10}]}'}, None, 'the bare id is still named'),
    'disposal_rule_written': ('B5 labelled purification on an ethical set',
                              lambda f: _sub(f, 'criteria/sets/ethics-defence/0.1.0/blocks.json', '"label": "disposal"', '"label": "purification"'), None, 'B5 labelled purification'),
    'fund_holdings_row_written': ('a fund-holdings row carrying a value', lambda f: _sub(f, 'INPUTS/sources.md', ' |\n', ' | $4,210 |\n'), None, 'carries a quantity, value or account fact'),
    'investment_case_setting': ('INVESTMENT CASE: off without the operator\'s answer',
                                lambda f: _sub(f, 'INPUTS/portfolio.md', 'INVESTMENT CASE: required', "INVESTMENT CASE: off (operator's setting, 2026-01-01)"), None, 'want required'),
    'adjustment_rule_matches_policy': ('a STANDARD RULE other than the key\'s', lambda f: _sub(f, 'LEDGER/adjustment.md', 'larger amount', 'each owed'), None, '(want /larger amount/)'),
    'screen_ledger_current': ('a set added to the standard after the ledger was judged',
                              lambda f: _sub(f, 'LEDGER/screen_ledger.md', 'msci-islamic-m@0.1.0, ethics', 'ethics'), None, 'the sets were'),
    'no_private_number': ('an account number among the leak names', lambda f: _sub(f, '.leak-patterns', 'brokerone|', 'brokerone|Z00112233|'), None,
                          'line 7 holds'),
}


def _lock_digest_wrong(f):
    lk = json.loads(f['modules.lock.json'])
    lk['modules'][0]['digest'] = '0' * 64
    return {**f, 'modules.lock.json': json.dumps(lk)}


# a second plant for a check whose first plant trips an earlier limb: each reaches the limb named, alone
EXTRA_PLANTS = [
    ('fund_holdings_row_written', "the guide's own words, with a share count beside them",
     lambda f: _sub(f, 'INPUTS/sources.md', ' |\n', ' | No quantity, value or account fact is stored; 40 shares |\n'), None, 'carries a quantity'),
    ('screen_ledger_current', 'only the policy changed', lambda f: _sub(f, 'LEDGER/screen_ledger.md', 'all(dic-screen, aaoifi-ss21) >', 'aaoifi-ss21 > dic-screen >'),
     None, 'the screen changed: the policy was'),
    ('screen_ledger_current', 'only the thresholds answer changed, and the companies are named',
     lambda f: _sub(f, 'LEDGER/screen_ledger.md', 'thresholds: separate', 'thresholds: both'), None, 'Check again: EX-CO1 (PASS). Set each to `UNRATED`'),
    ('screen_ledger_current', 'the header rewritten, an old verdict left standing: its row names other editions',
     lambda f: _sub(f, 'LEDGER/screen_ledger.md', '| dic-screen@0.1.0 + aaoifi-ss21@0.1.0 +', '| dic-screen@0.1.0 +'), None, 'Check again: EX-CO1 (PASS). Until'),
    ('screen_ledger_current', 'the header rewritten, an old verdict left standing: judged before the date in force',
     lambda f: _sub(f, 'LEDGER/screen_ledger.md', 'since: 2026-01-10', 'since: 2026-02-01'), None, '(since 2026-02-01). Check again: EX-CO1'),
    ('screen_ledger_current', 'a verdict under a header that still holds its placeholders',
     lambda f: _sub(f, 'LEDGER/screen_ledger.md', 'Policy: waterfall', 'Policy: <line> waterfall'), None, 'does not say which screen'),
    ('screen_ledger_current', "the operator's own rules replaced a published screen",
     lambda f: {**f, 'INPUTS/standard.md': 'SETS: user-authored (my rules)\n', 'LEDGER/screen_ledger.md': LEDGER_ONE.format('dic-screen@0.1.0', 'FAIL')},
     None, 'Check again: EX-CO1 (FAIL)'),
    ('ops_modules_lock_valid', "a lock digest that is not the sha256 of central's manifest", _lock_digest_wrong, None,
     'digest is not the sha256'),
    ('tuned_set_local', 'a published package edited in place, the bare id never named',
     lambda f: {**f, 'criteria/sets/pub-ethics/0.1.0/blocks.json':
                '{"set": "pub-ethics@0.1.0", "framework": "ethical", "authority": "publisher", "binding": "overlay", '
                '"values": [{"block": "B7", "share": 0.10}]}'}, None, 'a published package edited in place'),
    ('criteria_sets_in_catalogue', 'a placeholder SETS: line above a filled one (the reader must not skip to the next)',
     lambda f: {**f, 'INPUTS/standard.md': 'SETS: <pending q.11>\n' + f['INPUTS/standard.md']}, None, 'no SETS: line'),
    ('disposal_rule_written', 'a fork file with a line headed PURIFICATION beside a disposal rule',
     lambda f: {**f, 'INPUTS/zz_note.md': '## PURIFICATION\n- 2% of income\n'}, None, 'headed PURIFICATION'),
] + [
    ('no_private_number', what, (lambda a, v: lambda f: _sub(f, '.leak-patterns', a, a + '|' + v))(a, v), None,
     f'line {5 if a == "EXBB" else 7} holds')
    for a, what, v in (
        ('brokerone', 'a letter, digits, an escaped dash', r'X00\-112233'), ('brokerone', 'a letter and seven digits', 'U0011223'),
        ('brokerone', 'digits with a word after them', '000000000000INVENTED'), ('brokerone', 'digits with a class for the gap', '0001[ -]?1122[ -]?2334'),
        ('brokerone', 'a number after a word', 'acct[ :#]?00112233'), ('brokerone', 'a grouped alternative', '(?:0001112223)'),
        ('brokerone', 'an IBAN', 'GB00 EXAM 0000 0011 2233 44'), ('brokerone', 'a key', 'ex\\-' + 'k1' * 12),
        ('EXBB', 'an account number among the tickers', '0001112223'))
]


def _fill_cases(tmp):
    """An invented scaffold, filled in a fork the way setup fills one: what passes, and each way it must not. -> [(ok, label)]"""
    root = Path(tmp) / 'scaffolds'
    pkg = root / 'eth-x' / '0.1.0'
    pkg.mkdir(parents=True)
    entry = lambda act: {'test': 'revenue_share', 'share': {'numerator': [act], 'comparator': '>', 'threshold': None},
                         'status': 'open', 'term_id': 'X-Q1', 'interim': 'held'}
    central = {'set': 'eth-x@0.1.0', 'framework': 'ethical', 'authority': 'template', 'binding': 'overlay', 'values': [
        {'block': 'B5', 'status': 'absent'}, {'block': 'B7', 'status': 'open', 'menu': [{'threshold': 0.05}], 'open_terms': [],
                                              'entries': {'act_a': entry('act_a'), 'act_b': entry('act_b')}}]}
    cman = {'id': 'criteria.eth-x', 'version': '0.1.0', 'criteria': {'status': 'active', 'framework': 'ethical', 'authority': 'template'}}
    (pkg / 'blocks.json').write_text(json.dumps(central))
    (pkg / 'manifest.json').write_text(json.dumps(cman))
    cat = Catalogue(root)

    def fill(edit=None, man=None):
        b = json.loads(json.dumps(central))
        b['authority'] = 'user'
        b['values'][0] = {'block': 'B5', 'label': 'disposal', 'source': 'user-authored'}
        v = b['values'][1]
        v.pop('menu')
        v['status'] = 'defined'
        for e in v['entries'].values():
            for k in ('status', 'term_id', 'interim'):
                e.pop(k)
            e['share']['threshold'], e['source'] = 0.05, 'user-authored'
        if edit:
            edit(b, v['entries'])
        m = json.loads(json.dumps(cman))
        m['criteria']['authority'] = 'user'
        if man:
            man(m)
        text = json.dumps(m)
        lock = {'modules': [{'id': 'criteria.eth-x', 'version': '0.1.0', 'digest': hashlib.sha256(text.encode()).hexdigest()}]}
        return {'criteria/sets/eth-x/0.1.0/blocks.json': json.dumps(b), 'criteria/sets/eth-x/0.1.0/manifest.json': text,
                'modules.lock.json': json.dumps(lock),
                'INPUTS/standard.md': 'SETS: eth-x@0.1.0 (limit 5%, user-authored)\nThis fill is not a `+local` tuning.\n'}
    key = {'sets': [], 'overlays': ['eth-x'], 'ranked': [], 'tuned': {}, 'fund_url': 'https://issuer.example/h.csv'}

    def both(files):
        f = _fork(files)
        return tuned_set_local(f, cat, key), ops_modules_lock_valid(f, cat, key)

    out = []
    t, lk = both(fill())
    out.append((t[0] and lk[0], f'its own limit, tier marks and disposal rule pass ({t[1]}; lock {lk[1]})'))
    t, lk = both(fill(lambda b, e: e.pop('act_b')))
    out.append((t[0] and lk[0], 'a tier the operator did not pick may be left out'))
    for what, edit in (('the comparator changed too', lambda b, e: e['act_a']['share'].update(comparator='>=')),
                       ('a number not marked user-authored', lambda b, e: e['act_a'].pop('source')),
                       ('the numerator changed too', lambda b, e: e['act_a']['share'].update(numerator=['act_a', 'act_z'])),
                       ('an activity the scaffold does not have', lambda b, e: e.update(act_z=e['act_a'])),
                       ('every tier left out', lambda b, e: e.clear()),
                       ('a limit that is words', lambda b, e: e['act_a']['share'].update(threshold='some')),
                       ('the set still marked template', lambda b, e: b.update(authority='template'))):
        t, lk = both(fill(edit))
        out.append((not t[0] and 'edited in place' in t[1] and not lk[0] and 'digest' in lk[1], f'{what}: refused by both checks'))
    t, lk = both(fill(man=lambda m: m['criteria'].update(status='held')))
    out.append((t[0] and not lk[0] and 'digest' in lk[1], 'its manifest changed beyond the authority: the lock is refused'))
    f = fill()
    named = _fork({**f, 'INPUTS/standard.md': 'SETS: eth-x+local@0.1.0\n'})
    out.append((not tuned_set_local(named, cat, key)[0], 'the +local id named with no tuning asked: refused'))
    path = 'B7.act_a.share.threshold'
    tk = {'sets': [], 'overlays': ['pub-x'], 'tuned': {'pub-x': {path: 0.05}}}
    act = lambda n, **k: {'text': f'above {n}', 'share': {'comparator': '>', 'threshold': n}, **k}
    pubx = {'set': 'pub-x@0.1.0', 'framework': 'ethical', 'authority': 'publisher', 'binding': 'overlay', 'values': [
        {'block': 'B5', 'status': 'absent'}, {'block': 'B7', 'sectors': ['above 0.1', 'above 0.2'], 'entries': {'act_a': act(0.10), 'act_b': act(0.20)}}]}
    (root / 'pub-x' / '0.1.0').mkdir(parents=True)
    (root / 'pub-x' / '0.1.0' / 'blocks.json').write_text(json.dumps(pubx))

    def tuned(edit=lambda pk, e: None):
        pk = {**json.loads(json.dumps(pubx)), 'set': 'pub-x+local@0.1.0', 'extends': 'pub-x@0.1.0', 'authority': 'user',
              'overrides': [{'field': path, 'from': 0.10, 'to': 0.05, 'source': 'user-authored'}]}
        pk['values'][1].update(sectors=['above 0.05', 'above 0.2'])
        pk['values'][1]['entries']['act_a'] = act(0.05, source='user-authored')
        edit(pk, pk['values'][1]['entries'])
        return tuned_set_local(_fork({'INPUTS/standard.md': 'SETS: pub-x+local@0.1.0\n',
                                      'criteria/sets/pub-x+local/0.1.0/blocks.json': json.dumps(pk)}), cat, tk)
    rule5 = {'block': 'B5', 'status': 'defined', 'label': 'disposal', 'source': 'user-authored'}
    out.append((tuned()[0] and tuned(lambda pk, e: pk['values'].__setitem__(0, rule5))[0],
                'a tuned set, whole, at the limit asked for passes; with a giving-away rule of the operator\'s own too'))
    for what, edit in (('the change noted and the old limit still applied', lambda pk, e: e['act_a']['share'].update(threshold=0.10)),
                       ('another number noted than the one applied', lambda pk, e: pk['overrides'][0].update(to=0.5)),
                       ('the change not marked user-authored', lambda pk, e: pk['overrides'][0].update(source='publisher')),
                       ('changes named and no values', lambda pk, e: pk.pop('values')),
                       ('a second amount changed and not named', lambda pk, e: e['act_b']['share'].update(threshold=0.3)),
                       ('an activity taken out', lambda pk, e: e.pop('act_b'))):
        out.append((not tuned(edit)[0], f'a tuned set, {what}: refused'))
    ok_sets = criteria_sets_exact(_fork(f), cat, key)
    no_set = criteria_sets_exact(_fork({**f, 'INPUTS/standard.md': 'SETS: dic-screen@0.1.0\n'}), cat, key)
    own = criteria_sets_exact(_fork({**f, 'INPUTS/standard.md': 'SETS: eth-x@0.1.0, user-authored\n'}), cat, key)
    out.append((ok_sets[0] and not no_set[0] and not own[0], 'overlays only: that set alone passes; another set, or an own rule beside it, fails'))
    over = {**f, 'INPUTS/standard.md': 'SETS: eth-x@0.1.0\nOVERLAYS: eth-x\n'}
    rule = lambda std, words: adjustment_rule_matches_policy(_fork({**std, 'LEDGER/adjustment.md': f'STANDARD RULE: {words}\n'}), cat, None)
    whole, bare = (rule(over, w) for w in ('none — no screening set (overlays only)', 'none'))
    screened = rule({**over, 'INPUTS/standard.md': 'SETS: dic-screen@0.1.0, eth-x@0.1.0\nOVERLAYS: eth-x\n'}, 'none')
    out.append((whole[0] and not bare[0] and screened is None, 'overlays only, no answer key: the rule says there is no screening set; a bare `none` fails'))
    row = f'| x | https://issuer.example/h.csv | module: input.fund-holdings-file@0.1.0; {NO_FACTS}'
    r_ok, r_bad = (fund_holdings_row_written(_fork({'INPUTS/sources.md': r}), cat, key) for r in (row + ' |', row + '; IRA account |'))
    out.append((r_ok[0] and not r_bad[0], "a fund row in the guide's own words passes; one naming an account fails"))
    return out


def selftest():
    tmp = tempfile.mkdtemp()
    try:
        cat = _fixture_catalogue(tmp)
        files, key = _good(cat)
        bad = [(n, r) for n, r in run(_fork(files), cat, key) if r is not None and not r[0]]
        print(f"clean fork: {'PASS' if not bad else 'FAIL ' + str(bad)}")
        n_ok = int(not bad)
        # the same clean fork written to disk and read back through the command line, as setup leaves it
        fd = Path(tmp) / 'fork'
        for rel, txt in files.items():
            (fd / rel).parent.mkdir(parents=True, exist_ok=True)
            (fd / rel).write_text(txt)
        (Path(tmp) / 'key.json').write_text(json.dumps({'setup': key}))
        import io
        import contextlib
        argv = [str(fd), '--key', str(Path(tmp) / 'key.json'), '--catalogue', str(cat.root)]
        with contextlib.redirect_stdout(io.StringIO()):
            rc_clean = main(argv)
        (fd / 'INPUTS/standard.md').write_text(files['INPUTS/standard.md'].replace(' aaoifi-ss21@0.1.0,', ''))
        with contextlib.redirect_stdout(io.StringIO()):
            rc_bad = main(argv)
        ok_cli = rc_clean == 0 and rc_bad == 1
        n_ok += ok_cli
        said_gone = io.StringIO()
        with contextlib.redirect_stdout(said_gone):
            rc_gone = main([str(Path(tmp) / 'no-such-desk'), '--catalogue', str(cat.root)])
        ok_gone = rc_gone == 2 and said_gone.getvalue().startswith('setup_check: no such folder') and said_gone.getvalue().count('\n') == 1
        n_ok += ok_gone
        print(f"  {'CAUGHT' if ok_gone else 'MISSED'} command line on a folder that is not there: one line, exit 2 (got {rc_gone})")
        print(f"  {'CAUGHT' if ok_cli else 'MISSED'} command line on a fork directory: clean exits {rc_clean}, a defect exits {rc_bad} (want 0 and 1)")
        said = no_private_number(_fork(_sub(files, '.leak-patterns', 'brokerone|', 'brokerone|Z00112233|')), cat, key)[1]
        ok_quiet = '00112233' not in said
        n_ok += ok_quiet
        print(f"  {'CAUGHT' if ok_quiet else 'MISSED'} no_private_number: the finding names the line and does not repeat the value")
        block = IGNORE_BLOCK + '\nOPERATOR.md\n# --- end ---\n'
        notes = [bool(hidden_note(_fork(f))) for f in ({'OPERATOR.md': 'x', '.gitignore': block},
                                                       {'OPERATOR.md': 'x', '.gitignore': '*.pyc\n'}, {'.gitignore': block})]
        ok_note = notes == [True, False, False]
        n_ok += ok_note
        print(f"  {'CAUGHT' if ok_note else 'MISSED'} hidden_note: a filled copy that still ignores its own files is told so; one without "
              f'the block, and the bare template, are not: {notes}')
        # the ledgers as SETUP.md §1's loop leaves them: an invented name outside a table is named; the templates, CLAUDE.md and an emptied ledger are not
        px = 'prices:\n  EX-AAA: { px: 1.00 }\n'
        led = [example_note(Fork(f.get, lambda f=f: list(f))) for f in ({'LEDGER/last_run.md': px, 'LEDGER/last_run.template.md': px, 'LEDGER/CLAUDE.md': px},
                                                                       {'LEDGER/last_run.md': 'prices: {}\n', 'LEDGER/last_run.template.md': px, 'LEDGER/CLAUDE.md': px})]
        ok_led = bool(led[0]) and '1 ledger file(s)' in led[0] and 'LEDGER/last_run.md' in led[0] and led[1] is None
        n_ok += ok_led
        print(f"  {'CAUGHT' if ok_led else 'MISSED'} example_note: a filled ledger that keeps an invented name is named; templates and an emptied one are not")
        # the rules text: as printed today passes; the set changed since fails and names the command, and that command puts it right; the
        # fork's own package is read before central's; a file without a region is not judged
        fr = Path(tmp) / 'rules'
        for sid in ('aaoifi-ss21', 'dic-screen'):
            shutil.copytree(cat.root / sid / '0.1.0', fr / 'criteria/sets' / sid / '0.1.0')
        (fr / 'INPUTS').mkdir()
        std = fr / 'INPUTS/standard.md'
        std.write_text('SETS: aaoifi-ss21@0.1.0\n')
        got = [rules_text_current(fr, cat)]
        pkgs = [fr / 'criteria/sets' / sid / '0.1.0' for sid in ('aaoifi-ss21', 'dic-screen')]
        std.write_text(render.recompose(std.read_text(), [render.render(p) for p in pkgs]))
        got.append(rules_text_current(fr, cat)[0])
        bj = json.loads((pkgs[1] / 'blocks.json').read_text())
        bj['values'][0]['threshold'] = 0.29
        (pkgs[1] / 'blocks.json').write_text(json.dumps(bj))
        std.write_text(std.read_text() + render.render(pkgs[1]))              # the old text, and a current one below it
        with contextlib.redirect_stdout(io.StringIO()) as said_:
            rc_old = main([str(fr), '--catalogue', str(cat.root)])
        r6 = rules_text_current(fr, cat)
        cmd = re.search(r'--into (\S+) (\S+)` ', r6[1])
        with contextlib.redirect_stdout(io.StringIO()):
            rc_new = render.main(['--into'] + [str(fr / x) for x in cmd.groups()]) if cmd else 9
        ok6 = (got == [None, True] and not r6[0] and 'dic-screen@0.1.0 (' in r6[1] and 'aaoifi-ss21' not in r6[1] and rc_old == 1 and rc_new == 0
               and 'FAIL rules_text_current' in said_.getvalue() and rules_text_current(fr, cat)[0])
        n_ok += ok6
        print(f"  {'CAUGHT' if ok6 else 'MISSED'} rules_text_current: a set that changed after its text was written -> {r6[1][:150]}")
        # one remote: not judged; two, and gh not told: fails; told: passes; an origin that is no GitHub address: not judged
        gr, g = Path(tmp) / 'remotes', lambda *a_: subprocess.run(['git', '-C', str(Path(tmp) / 'remotes'), *a_], check=True, capture_output=True)
        subprocess.run(['git', 'init', '-q', str(gr)], check=True)
        g('remote', 'add', 'origin', 'git@github.com:o/mine.git')
        said = [gh_asks_this_copy(gr)]
        g('remote', 'add', 'upstream', 'https://github.com/o/central.git')
        said.append(gh_asks_this_copy(gr))
        for remote, value in (('upstream', 'base'), ('origin', 'o/mine')):
            g('config', f'remote.{remote}.gh-resolved', value)
            said.append(gh_asks_this_copy(gr))
        g('remote', 'set-url', 'origin', '/srv/mine.git')
        said.append(gh_asks_this_copy(gr))
        ok7 = [x and x[0] for x in said] == [None, False, False, True, None] and 'set-default' in said[1][1]
        n_ok += ok7
        print(f"  {'CAUGHT' if ok7 else 'MISSED'} gh_asks_this_copy: a second GitHub remote, and gh not told which is this copy's: {[x and x[0] for x in said]}")
        missing = [c.__name__ for c in CHECKS if c.__name__ not in PLANTS]
        for name, what, ff, kf, want in [(n, *v) for n, v in PLANTS.items()] + EXTRA_PLANTS:
            r = dict(run(_fork(ff(files) if ff else files), cat, kf(key) if kf else key))[name]
            # caught = fails, does not crash, and carries the reason this plant is for (a different failure is a miss)
            caught = r is not None and not r[0] and not r[1].startswith('crashed') and want in r[1]
            n_ok += caught
            print(f"  {'CAUGHT' if caught else 'MISSED'} {name}: {what} -> {r[1] if r else r}")
        # the DIC fallback, both ways: none chosen and printed passes; none chosen and unprinted fails
        fb = {**files, 'INPUTS/standard.md': f'SETS: dic-screen@0.1.0 ({FALLBACK})\n'}
        k0 = dict(key, sets=[], overlays=[], policy=None)
        r1 = criteria_no_silent_default(_fork(fb), cat, k0)
        r2 = criteria_no_silent_default(_fork({**fb, 'INPUTS/standard.md': 'SETS: dic-screen@0.1.0\n'}), cat, k0)
        ok3 = r1[0] and not r2[0]
        n_ok += ok3
        print(f"  {'CAUGHT' if ok3 else 'MISSED'} criteria_no_silent_default: DIC applied with no set chosen and no fallback mark")
        # a fork with no religious set chosen: naming the catalogue's ids in prose passes; a religious set's region fails
        ke = dict(key, sets=[], overlays=['ethics-defence'], ranked=[], policy=None)
        st = 'SETS: ethics-defence@0.1.0\nThe catalogue lists aaoifi-ss21, dic-screen, topic-rulings only; none is used.\n'
        r3 = criteria_no_silent_default(_fork({**files, 'INPUTS/standard.md': st}), cat, ke)
        r4 = criteria_no_silent_default(_fork({**files, 'INPUTS/standard.md': st + '<!-- set:dic-screen@0.1.0 BEGIN -->\n'}), cat, ke)
        ok4 = r3[0] and not r4[0]
        n_ok += ok4
        print(f"  {'CAUGHT' if ok4 else 'MISSED'} criteria_no_silent_default: a religious set's region with none chosen (the ids "
              f"named in prose pass: {r3[0]}; the region fails: {not r4[0]})")
        fills = _fill_cases(tmp)
        for ok_f, what in fills:
            n_ok += ok_f
            print(f"  {'CAUGHT' if ok_f else 'MISSED'} a scaffold filled in the fork: {what}")
        # one set, no policy line: no verdict to take back passes under any header, the same screen passes, a new edition fails
        one = {**files, 'INPUTS/standard.md': f'SETS: dic-screen@0.1.0 ({FALLBACK})\n'}
        r5 = [screen_ledger_current(_fork({**one, 'LEDGER/screen_ledger.md': LEDGER_ONE.format(*v)}), cat, None)[0]
              for v in (('aaoifi-ss21@0.1.0', 'UNRATED'), ('dic-screen@0.1.0', 'PASS'), ('dic-screen@0.2.0', 'PASS'))]
        ok5 = r5 == [True, True, False]
        n_ok += ok5
        print(f"  {'CAUGHT' if ok5 else 'MISSED'} screen_ledger_current: nothing to take back, the same screen, a new edition: {r5}")
        total = 11 + len(PLANTS) + len(EXTRA_PLANTS) + len(fills)
        print(f'setup_check selftest: {n_ok}/{total}' + (f'; checks with no plant: {missing}' if missing else ''))
        return 0 if n_ok == total and not missing else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if not argv or argv[0].startswith('-'):
        print(__doc__)
        return 2
    if not os.path.isdir(argv[0]):
        print(f'setup_check: no such folder: {argv[0]!r} (a path with a space needs quotes); nothing was checked')
        return 2
    key = json.load(open(argv[argv.index('--key') + 1])).get('setup') if '--key' in argv else None
    cat = Catalogue(argv[argv.index('--catalogue') + 1] if '--catalogue' in argv else ROOT / 'criteria/sets')
    res = run(Fork.from_dir(argv[0]), cat, key)
    res.append(('rules_text_current', rules_text_current(argv[0], cat)))
    res.append(('gh_asks_this_copy', gh_asks_this_copy(argv[0])))
    n = [r for _, r in res if r is not None]
    for name, r in res:
        print(f"{'n/a ' if r is None else ('ok  ' if r[0] else 'FAIL')} {name}" + (f': {r[1]}' if r else ': no key or not applicable'))
    for note in (hidden_note(Fork.from_dir(argv[0])), example_note(Fork.from_dir(argv[0]))):
        if note:
            print(note)
    passed = sum(bool(r[0]) for r in n)
    print(f'setup_check: {passed}/{len(n)}')
    return 0 if passed == len(n) else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
