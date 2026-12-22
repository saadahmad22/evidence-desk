#!/usr/bin/env python3
"""scripts/profile_check.py: refuses a profile file (DESIGN.md §2.2 "The profile schema", §1.6; design/profiles.md §4).
Zero model tokens, no network. The profile is data that only selects; this is the one place that says it is well formed.

  profile_check.py                       check every profiles/*.json
  profile_check.py FILE...               check these files
  profile_check.py --selftest [--mutant NAME]    one planted profile per refusal; a mutant must make it print `selftest FAIL`

Refused unless
  (1) every module id and version exists centrally (modules/*/*/manifest.json; a `^0.a.b` range matches 0.a.c, c >= b);
  (2) its modules' capabilities are a subset of the profile's own, and both are allowed at its `tier`
      (an R0 profile listing a module that requires chat, subagents or claude_hooks is refused);
  (3) `routines` is empty when `tier` is R0, and a job with host_tier R0 (the S job) lists no module that needs `chat`
      (or any capability outside R0's), and only modules the profile itself lists;
  (4) `cannot` is non-empty;
  (5) `measured` is null or a tokens.json that scripts/tokens.py --check accepts;
  (6) `onboarding.ask`, `accept_defaults` and `not_asked` together cover every /onboard question exactly once
      (`profile` and `tz` are the two setup steps that are not numbered questions);
and, beside them, (7) the reading pass's tools are exactly ["read"] (the `no-research` refusal: a fetch, search or browser tool
in the pass's task), (8) `sets.none_chosen` is `dic-screen@<semver>` printed, never prefilled, (9) `read.budget.read_tokens`
is null unless `measured` names the run that set it, (10) the fields are the schema's: an unknown or missing one is refused,
`id` matches the file name, and a file that cannot be read is an error, never a pass.
"""
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
MUTANT = None

TIER_CAPS = {
    'R0': {'shell', 'http_fetch', 'repo_write', 'git_hooks', 'scheduler', 'repo_actions'},
    'R1': {'chat'},
    'R2': {'chat', 'http_fetch', 'shell', 'repo_write', 'git_hooks', 'claude_hooks', 'subagents', 'workflow', 'scheduler', 'repo_actions'},
}
TIER_CAPS['R3'] = TIER_CAPS['R2'] | {'browser', 'second_model'}
TIER_CAPS['R4'] = {'chat', 'http_fetch', 'shell', 'repo_write', 'git_hooks', 'scheduler', 'repo_actions'}
TIER_CAPS['R5'] = TIER_CAPS['R4'] | {'browser'}
FIELDS = ['profile', 'id', 'version', 'summary', 'tier', 'requires', 'modules', 'sets', 'routines', 'jobs', 'read',
          'onboarding', 'notify', 'cannot', 'measured']
OPTIONAL_FIELDS = {'read'}
SEMVER = re.compile(r'^(\d+)\.(\d+)\.(\d+)$')
PSEUDO = ('profile', 'tz')


def central_modules(root=ROOT):
    out = {}
    for f in Path(root).glob('modules/*/*/manifest.json'):
        m = json.loads(f.read_text())
        caps = m.get('requires', {})
        caps = caps.get('capabilities', []) if isinstance(caps, dict) else caps
        out[m['id']] = (m['version'], set(caps))
    return out


def onboard_labels(root=ROOT):
    import glossary_check
    text = (Path(root) / '.claude/skills/onboard/SKILL.md').read_text()
    labels = ['q' + l for l, _ in glossary_check.questions(text)]
    if not labels:
        raise ValueError('no onboarding questions found')
    return labels


def range_ok(rng, have):
    m, h = SEMVER.match(rng.lstrip('^') or ''), SEMVER.match(have or '')
    if not m or not h or not rng.startswith('^'):
        return False
    a, b = tuple(map(int, m.groups())), tuple(map(int, h.groups()))
    if a[0] == 0:
        return b[0] == 0 and b[1] == a[1] and b[2] >= a[2]
    return b[0] == a[0] and b[1:] >= a[1:]


def check(p, mods, labels, root=ROOT, name=None):
    """Every refusal, as strings; [] means accepted."""
    e = []
    if not isinstance(p, dict):
        return ['profile is not a JSON object']
    unknown = [k for k in p if k not in FIELDS]
    missing = [k for k in FIELDS if k not in p and k not in OPTIONAL_FIELDS]
    if (unknown or missing) and MUTANT != 'fields_free':
        e.append(f'(10) fields: unknown {unknown} missing {missing}')
        if missing:
            return e
    if p.get('profile') != 'profile/1':
        e.append('(10) profile must be "profile/1"')
    if name and p.get('id') != name and MUTANT != 'id_free':
        e.append(f'(10) id {p.get("id")!r} does not match the file name {name!r}')
    tier = p.get('tier')
    if tier not in TIER_CAPS:
        return e + [f'(2) tier {tier!r} is not R0-R5']
    own = set((p.get('requires') or {}).get('capabilities') or [])
    mod_ids = set()
    for m in p.get('modules') or []:
        mid, rng = m.get('id'), m.get('version')
        mod_ids.add(mid)
        if mid not in mods:
            if MUTANT != 'module_free':
                e.append(f'(1) module {mid} does not exist centrally')
            continue
        if not range_ok(rng, mods[mid][0]) and MUTANT != 'version_free':
            e.append(f'(1) module {mid} {rng} does not match central {mods[mid][0]}')
        if MUTANT != 'caps_free':
            extra = mods[mid][1] - own
            if extra:
                e.append(f'(2) module {mid} requires {sorted(extra)}, which the profile does not')
    if MUTANT != 'tier_free':
        out = own - TIER_CAPS[tier]
        if out:
            e.append(f'(2) the profile requires {sorted(out)}, not allowed at tier {tier}')
        for m in p.get('modules') or []:
            bad = (mods.get(m.get('id'), (None, set()))[1]) - TIER_CAPS[tier]
            if bad:
                e.append(f'(2) module {m["id"]} requires {sorted(bad)}, not allowed at tier {tier}')
    if tier == 'R0' and p.get('routines') and MUTANT != 'routine_r0_free':
        e.append('(3) a routine is a model run: routines must be empty at tier R0')
    for j in p.get('jobs') or []:
        if j.get('host_tier') != 'R0' or MUTANT == 'job_free':
            continue
        for mid in j.get('modules') or []:
            if mid not in mod_ids:
                e.append(f'(3) job {j.get("letter")} lists {mid}, which the profile does not list')
            bad = (mods.get(mid, (None, set()))[1]) - TIER_CAPS['R0']
            if bad:
                e.append(f'(3) R0 job {j.get("letter")} lists {mid}, which needs {sorted(bad)}')
    if (not isinstance(p.get('cannot'), list) or not p['cannot']) and MUTANT != 'cannot_free':
        e.append('(4) cannot is empty: every tier has something it cannot carry')
    meas = p.get('measured')
    if meas is not None and MUTANT != 'measured_free':
        import tokens
        errs = tokens.check(Path(root) / meas) if isinstance(meas, str) else ['measured is not a path']
        if errs:
            e.append(f'(5) measured {meas!r}: {errs[0]}')
    ob = p.get('onboarding') or {}
    seen = [x for k in ('ask', 'accept_defaults', 'not_asked') for x in (ob.get(k) or [])]
    if MUTANT != 'cover_free':
        want = set(labels) | set(PSEUDO)
        dup = sorted({x for x in seen if seen.count(x) > 1})
        gone = sorted(want - set(seen))
        alien = sorted(set(seen) - want)
        if dup or gone or alien:
            e.append(f'(6) onboarding must cover every question once: twice {dup}, missing {gone}, unknown {alien}')
    rd = p.get('read')
    if p.get('id') == 'quick' and not isinstance(rd, dict) and MUTANT != 'read_optional':
        e.append('(11) a quick profile requires its `read` block (the reading pass: engine, prompt, tools, track, budget)')
    if rd is not None:
        if rd.get('tools') != ['read'] and MUTANT != 'tools_free':
            e.append(f'(7) read.tools is {rd.get("tools")!r}: the reading pass has one read-only tool and no fetch, search or browser')
        rt = (rd.get('budget') or {}).get('read_tokens')
        if rt is not None and (not isinstance(rt, int) or isinstance(rt, bool) or rt <= 0 or meas is None) and MUTANT != 'budget_free':
            e.append('(9) read.budget.read_tokens is a figure with no `measured` run behind it: it is typed, not measured')
        elif rt is not None and isinstance(meas, str) and MUTANT != 'cap_free':
            import tokens
            want = tokens.cap(Path(root) / meas, 'quick-read')
            if rt != want:
                e.append(f'(9) read.budget.read_tokens {rt} is not the measured cap {want} (tokens.cap of {meas!r}, quick-read)')
    nc = (p.get('sets') or {}).get('none_chosen')
    if not (isinstance(nc, str) and re.match(r'^dic-screen@\d+\.\d+\.\d+$', nc)) and MUTANT != 'sets_free':
        e.append(f'(8) sets.none_chosen {nc!r}: DIC applies, printed, never prefilled')
    return e


def check_file(path, mods, labels, root=ROOT):
    try:
        p = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError) as ex:
        return [f'{path}: unreadable ({type(ex).__name__})']
    return check(p, mods, labels, root, Path(path).stem)


# ------------------------------------------------------------------ self-test
def selftest():
    mods, labels = central_modules(), onboard_labels()
    base = json.loads((ROOT / 'profiles/quick.json').read_text())
    bad = []

    def probe(name, mutate, tag):
        p = json.loads(json.dumps(base))
        mutate(p)
        got = check(p, mods, labels, name='quick')
        if not any(g.startswith(tag) for g in got):
            bad.append(f'{name}: not refused with {tag} (got {got})')

    if check(base, mods, labels, name='quick'):
        bad.append(f'quick.json refused: {check(base, mods, labels, name="quick")}')
    for n in ('standard', 'full'):
        got = check_file(ROOT / f'profiles/{n}.json', mods, labels)
        if got:
            bad.append(f'{n}.json refused: {got}')
    probe('unknown module', lambda p: p['modules'].append({'id': 'input.nonesuch', 'version': '^0.1.0'}), '(1)')
    probe('version out of range', lambda p: p['modules'][0].update(version='^0.9.0'), '(1)')
    probe('module needs a capability the profile lacks', lambda p: p['requires']['capabilities'].remove('http_fetch'), '(2)')
    probe('capability outside the tier', lambda p: (p.update(tier='R0'), p['requires']['capabilities'].append('chat')), '(2)')
    probe('R0 with a routine', lambda p: (p.update(tier='R0'), p.update(routines=['W'])), '(3)')
    probe('R0 job lists a chat module', lambda p: (p['modules'].append({'id': 'output.digest-weekly', 'version': '^0.1.0'}),
                                                   p['requires']['capabilities'].append('chat'),
                                                   p['jobs'][0]['modules'].append('output.digest-weekly')), '(3)')
    probe('job lists a module the profile does not', lambda p: p['jobs'][0]['modules'].append('input.coverage-map'), '(3)')
    probe('cannot empty', lambda p: p.update(cannot=[]), '(4)')
    probe('measured names a missing file', lambda p: p.update(measured='tokens/none.json'), '(5)')
    probe('a question dropped', lambda p: p['onboarding']['not_asked'].pop(), '(6)')
    probe('a question twice', lambda p: p['onboarding']['ask'].append('q3'), '(6)')
    probe('quick without its read block', lambda p: p.pop('read'), '(11)')
    probe('a fetch tool in the reading pass', lambda p: p['read'].update(tools=['read', 'fetch']), '(7)')
    probe('a typed token cap', lambda p: p['read']['budget'].update(read_tokens=5000), '(9)')
    with tempfile.TemporaryDirectory() as td:                    # (9) a figure that is not the measured cap
        import tokens
        (Path(td) / 'tokens').mkdir()
        runs = [tokens.mk_run(i, toks=1000 * (i + 1)) for i in range(tokens.MIN_RUNS)]
        (Path(td) / 'tokens/m.json').write_text(json.dumps({'tokens': 'tokens/1', 'runs': runs}))
        want = tokens.cap(Path(td) / 'tokens/m.json', 'quick-read')
        for rtv, ok in ((want, True), (want + 1, False)):
            p = json.loads(json.dumps(base))
            p['measured'] = 'tokens/m.json'
            p['read']['budget']['read_tokens'] = rtv
            got = [g for g in check(p, mods, labels, Path(td), 'quick') if g.startswith('(9)')]
            if want == tokens.NOT_MEASURED:
                bad.append('selftest measured file yields no cap')
            elif bool(got) == ok:
                bad.append(f'read_tokens {rtv} (cap {want}): {"refused" if got else "not refused"} wrongly')
    probe('prefilled set', lambda p: p['sets'].update(none_chosen='prefill'), '(8)')
    probe('unknown field', lambda p: p.update(price_usd=5), '(10)')
    probe('wrong id', lambda p: p.update(id='full'), '(10)')
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / 'quick.json').write_text('{broken')
        if not check_file(Path(td) / 'quick.json', mods, labels):
            bad.append('unreadable file passed')
    if not check_file('/nonexistent/quick.json', mods, labels):
        bad.append('missing file passed')
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: profile_check')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    mods, labels = central_modules(), onboard_labels()
    files = argv or sorted(str(f) for f in (ROOT / 'profiles').glob('*.json'))
    if not files:
        print('no profiles found')
        return 1
    n = 0
    for f in files:
        errs = check_file(f, mods, labels)
        for x in errs:
            print(f'refused {Path(f).name}: {x}')
        n += len(errs)
    print(f'{len(files)} profile(s) checked, {n} refusal(s)')
    return 1 if n else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
