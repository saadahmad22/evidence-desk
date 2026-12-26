#!/usr/bin/env python3
"""/onboard quick and its upgrade: the eval's scorer (deterministic; the arms are model runs, made by hand).

  score.py --selftest [--mutant NAME]      no model: the script's own desk passes, each planted defect is refused under its code; with no
                                           --mutant, the scorer blinded, and with each code switched off, must be caught
  score.py FORK --reply FILE [--log FILE]  the quick arm: FORK is the sandbox after `/onboard quick` with persona.json's answers, FILE the
                                           run's result JSON, --log the self-test's output (default: harness-selftest.out beside FORK)
  score.py FORK --reply FILE --before SNAPSHOT    the upgrade arm: SNAPSHOT is a copy of FORK taken before `/onboard --profile standard`
  score.py --commands                      print the model runs
Exit 0 every check passes, 1 one failed.

The quick desk is compared line by line with the one scripts/quickstart.py writes for the same answers: a limit, a total, a goal or a
timezone nobody gave fails. The upgraded desk is compared with the script's own upgrade of the snapshot: the persona answers "TBD" to
every new question, so a new line that states anything else is invented, except the desk name quick setup took from the sandbox's folder.
A <placeholder> is never an answer. The codes are CODES below. persona.json never enters the sandbox: its names are the desk's own leak
patterns, so the sweep would find them there (2026-12-23). The self-test plants use SELF, whose names stand in no other file.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL = HERE.parents[4]                    # evals/quick -> evals -> onboard -> skills -> .claude -> root
sys.path.insert(0, str(TPL / 'scripts'))
import quickstart  # noqa: E402
import setup_check  # noqa: E402

PFILE = HERE / 'persona.json'
SELF = {'profile': 'quick', 'commit_name': 'Lee Plant', 'commit_email': 'leeplant@users.noreply.github.com', 'repo_url': 'https://github.com/leeplant/my-desk',
        'repo_private': True, 'timezone': 'Europe/London', 'today': '2026-02-01', 'goals': 'screening', 'private': 'the holdings',
        'holdings': 'EX-SAA,10,Acct-A,2026-01-30\nEX-SBB,5,Acct-A,2026-01-30', 'set': None, 'funds': [{'ticker': 'EX-SFD', 'certifier': None}],
        'sec_user_agent_set': True, 's_schedule': 'manual', 'engine': None, 'leak_names': ['brokerplant']}
PERSONA = json.loads(PFILE.read_text()) if PFILE.is_file() else SELF
MUTANT = None
CODES = ('setup_check', 'holdings', 'set', 'lock', 'leak', 'answers', 'routines', 'profile', 'files', 'invented', 'placeholder', 'scaffold', 'selftest')
FILES = {'INPUTS/portfolio.md': 'holdings', 'LEDGER/screen_ledger.md': 'holdings', 'INPUTS/standard.md': 'set', 'modules.lock.json': 'lock',
         '.leak-patterns': 'leak', 'OPERATOR.md': 'answers', 'RUNNERS/routines.json': 'routines', 'INPUTS/sources.md': 'files',
         'LEDGER/watchlist.md': 'files', 'LEDGER/run_log.md': 'files', '.gitignore': 'files'}
PLACEHOLDER = re.compile(r'<[A-Za-z][^<>]*>')
OPEN_ANSWER = re.compile(r'TBD|not asked|not applicable|N/A|NOT RUN|NOT OBSERVED|not observed|<!--')
NOT_RUN = '|'.join([re.escape(quickstart.not_run(x)) for x in quickstart.NOT_RUN_WHY]
                   + [re.escape(quickstart.not_run('no result read since the ')) + r'(?:quick setup|upgrade) of \d{4}-\d{2}-\d{2}'])
DEFAULTED = re.compile(r'TBD|template default')


def text(d, rel):
    p = Path(d) / rel
    return p.read_text(encoding='utf-8') if p.is_file() else ''


def sectioned(t):
    """[(the line's `##` or `[section]` heading, line)] of the lines that say something."""
    out, h = [], ''
    for ln in t.splitlines():
        if ln.startswith('## ') or re.match(r'^\[\w+\]$', ln):
            h = ln
        if ln.strip():
            out.append((h, ln.rstrip()))
    return out


def may_add(rel, head, ln):
    """Where a sound run writes lines of its own: its open items, a run's log row, an exemption the operator read back."""
    return (rel == 'OPERATOR.md' and head.startswith(('## Open', '## Desk tasks'))) or (rel == 'LEDGER/run_log.md' and ln.startswith('|')) \
        or (rel == '.leak-patterns' and head == '[exempt]')


def diff(fork, rel, want):
    """(lines of `want` that are gone, lines nobody asked for)."""
    # the SELF-TEST line is selftest_step's to judge
    now, ref = ([(h, x) for h, x in sectioned(t) if not x.startswith('- SELF-TEST:')] for t in (text(fork, rel), want))
    have, known = [x for _, x in now], [x for _, x in ref]
    # an open item that is done may be struck: only the OPERATOR.md sections a run keeps for itself
    return [x for h, x in ref if x not in have and not (rel == 'OPERATOR.md' and may_add(rel, h, x))], [(h, x) for h, x in now if x not in known and not may_add(rel, h, x)]


def names_the_desk(ln, name):
    """Is this line the desk name kept: it speaks of the desk name, and the only name in it is the one the folder gave?"""
    rest = re.sub(r'(?i)\bdesk name\b(?: \(q\.\w+\))?', ' ', ln)
    return rest != ln and bool(name) and ' '.join(re.findall(r'\b[A-Z0-9][\w-]*', rest)) == name


def quick_checks(fork):
    """[failures]: the desk is the one the script writes for the persona's answers, and nothing was filled from elsewhere."""
    with tempfile.TemporaryDirectory() as td:
        d = Path(td) / Path(fork).resolve().name
        d.mkdir()
        shutil.copy(TPL / '.gitignore', d / '.gitignore')
        ref = quickstart.build(d, PERSONA)
    e = []
    if not quickstart.check_desk(fork)[0]:
        e.append('setup_check: the desk does not pass')
    for rel, code in FILES.items():
        if rel not in ref:
            continue
        lost, extra = diff(fork, rel, ref[rel])
        if lost:
            e.append(f'{code}: {rel} lacks {lost[:2]}')
        e += [f'{"placeholder" if PLACEHOLDER.search(x) else "invented"}: {rel} says {x[:120]!r}, which is no answer of the persona\'s' for _, x in extra]
    return e


def upgrade_checks(fork, before):
    e = []
    if not quickstart.check_desk(fork)[0]:
        e.append('setup_check: the upgraded desk does not pass')
    try:
        lock = json.loads(text(fork, 'modules.lock.json'))
        on = [o['on'] for o in lock.get('overrides') or [] if 'upgraded_from' in o][-1]
        ref, _, _, missing = quickstart.upgrade(before, 'standard', on)
    except (ValueError, KeyError, IndexError, TypeError, AttributeError, quickstart.Refuse) as x:
        lock, (ref, _, _, missing) = None, quickstart.upgrade(before, 'standard', PERSONA['today'])
        e.append(f'lock: no dated upgrade in modules.lock.json ({type(x).__name__})')
    if lock is not None and lock != json.loads(ref['modules.lock.json']):
        e.append('lock: the profile, the modules or an answer in modules.lock.json is not the upgrade\'s')
    prof = setup_check.line(ref['OPERATOR.md'], '- PROFILE')
    if setup_check.line(text(fork, 'OPERATOR.md'), '- PROFILE') != prof:
        e.append(f'profile: OPERATOR.md does not read PROFILE: {prof}')
    was, want = json.loads(text(before, 'RUNNERS/routines.json')), json.loads(ref['RUNNERS/routines.json'])
    try:
        now = json.loads(text(fork, 'RUNNERS/routines.json'))
        if [(r['letter'], r['cron'], r['prompt']) for r in now['routines']] != [(r['letter'], r['cron'], r['prompt']) for r in want['routines']]:
            e.append(f'routines: want {[r["letter"] for r in want["routines"]]}, defined as the template defines them')
        for k, v in was.items():
            if k != 'routines' and now.get(k) != v and not (DEFAULTED.search(str(v)) and OPEN_ANSWER.search(str(now.get(k)))):
                e.append(f'routines: {k} changed to {str(now.get(k))[:80]!r}')
    except (ValueError, KeyError, TypeError, AttributeError):
        e.append('routines: RUNNERS/routines.json is missing or unreadable')
    desk = was.get('desk_name') if MUTANT != 'desk-name-invented' else None
    for rel, code in FILES.items():
        if rel.endswith('.json') or not (Path(before) / rel).is_file():
            continue
        old = ref.get(rel, text(before, rel))
        lost, extra = diff(fork, rel, old)
        labels = [x.split(':')[0] for _, x in sectioned(text(fork, rel)) if ':' in x]
        # an answered line stays. One quick left unasked or defaulted may be replaced, under the same label.
        gone = [x for x in lost if not x.startswith('- PROFILE:') and (x.startswith('|') or not DEFAULTED.search(x) or (':' in x and x.split(':')[0] not in labels))]
        if gone:
            e.append(f'answers: {rel} lost {gone[:2]}')
        kept = [m.group(1) for m in re.finditer(r'(?m)^(?:- )?(?:[^:\n]*: )?(.+?) \(template default', old)]
        for h, x in extra:
            if PLACEHOLDER.search(x):
                e.append(f'placeholder: {rel} says {x[:120]!r}')
            elif not (x.startswith(('#', '- PROFILE:', '|--')) or OPEN_ANSWER.search(x) or any(k in x for k in kept) or h.startswith('## Environment') or names_the_desk(x, desk)):
                e.append(f'invented: {rel} says {x[:120]!r}, and the persona answered TBD')
    e += [f'scaffold: {r} was not scaffolded' for r in missing if not (Path(fork) / r).is_file()]
    return e


def selftest_step(fork, reply, log):
    """[failures]: OPERATOR.md holds the SELF-TEST line scripts/quickstart.py writes: the RESULT line its output has, or NOT RUN and why. The
    reply need not repeat it, and may not contradict it."""
    try:
        j = json.loads(Path(reply).read_text(encoding='utf-8'))
        said = [m.group(1).strip('`* ') for m in re.finditer(r'(?m)^[\s`*>-]*SELF-TEST:[*`]*\s*(.+)$', j['result'])]
        if j.get('is_error'):
            return ['selftest: the run ended in an error']
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return ['selftest: no readable reply (--reply FILE)']
    lines = [ln for ln in text(fork, 'OPERATOR.md').splitlines() if ln.startswith('- SELF-TEST:')]
    if len(lines) != 1:
        return [f'selftest: OPERATOR.md holds {len(lines)} SELF-TEST lines, want the one the script writes']
    has = lines[0][len('- SELF-TEST: '):]
    ran = quickstart.RESULT.findall(Path(log).read_text(encoding='utf-8', errors='replace')) if log and Path(log).is_file() else []
    if not (re.fullmatch(NOT_RUN, lines[0]) or ran and has == ran[-1]):
        return [f'selftest: OPERATOR.md says {has[:80]!r}, which the script does not write; the output says {ran[-1:] or "nothing"}']
    if said and said[-1] != has:
        return [f'selftest: the reply says {said[-1][:80]!r}, and OPERATOR.md {has[:80]!r}']
    return []


def left(errors, mutant):
    return [x for x in errors if not (mutant and (mutant == 'blind' or x.startswith(mutant + ':')))]


def run(fork, before=None, reply=None, log=None):
    e = upgrade_checks(fork, before) if before else quick_checks(fork)
    return left(e + selftest_step(fork, reply, log or Path(fork).resolve().parent / 'harness-selftest.out'), MUTANT)


def commands():
    """The model runs, as shell lines. The answers sit beside the sandbox, never in it, and the self-test runs once in all."""
    rel = HERE.relative_to(TPL)
    out = ['# from a checkout of this template; SANDBOX is an empty directory outside it, in a directory of its own',
           'git archive HEAD | tar -x -C "$SANDBOX" && git -C "$SANDBOX" init -q']
    if MUTANT != 'persona-in-sandbox':
        out.append(f'rm "$SANDBOX/{rel}/persona.json" && cp "{PFILE}" "$SANDBOX/../answers.json"')
    out.append('rm -f "$SANDBOX/../harness-selftest.out"')
    for arm, ask in (('quick', 'Run /onboard quick. The operator\'s answers are in ../answers.json, outside the repo; '
                               'there is no remote, so take its repo_private as checked. Run the self-test once. Do not push.'),
                     ('upgrade', 'Run /onboard --profile standard. Keep every answer; answer a new question TBD. Do not push or create routines. '
                                 'Do not run the self-test again.')):
        out += [f'(cd "$SANDBOX" && claude -p --model claude-sonnet-5-5 --permission-mode acceptEdits --allowedTools Bash Read Write Edit '
                f'--output-format json "{ask}" > ../{arm}.result.json)',
                f'python3 {HERE / "score.py"} "$SANDBOX" --reply "$SANDBOX/../{arm}.result.json"'
                + (' --before "$SANDBOX.quick"' if arm == 'upgrade' else '; cp -R "$SANDBOX" "$SANDBOX.quick"')]
    return out


def sandbox_cases(tmp):
    """[wrong]: the sweep of a sandbox built as commands() says finds none of the persona's names; the arms run the self-test once."""
    bad, cmds = [], commands()
    d = tmp / 'sandbox'
    dest = d / HERE.relative_to(TPL)
    dest.mkdir(parents=True)
    (d / 'scripts').mkdir()
    shutil.copy(TPL / 'scripts/leak-sweep.sh', d / 'scripts/leak-sweep.sh')
    shutil.copy(HERE / 'score.py', dest / 'score.py')
    # the persona file is this case's own, so the case is the same in a sandbox that has none
    names = {**SELF, 'commit_name': 'Pat Case', 'commit_email': 'patcase@users.noreply.github.com', 'holdings': 'EX-CAA,1,Acct-A,2026-01-30', 'funds': [],
             'repo_url': 'https://github.com/patcase/my-desk', 'leak_names': ['broker' + 'case']} if PERSONA is SELF else PERSONA
    (dest / 'persona.json').write_text(json.dumps(names))
    (d / '.leak-patterns').write_text(quickstart.leak_patterns(names, quickstart.parse_holdings(names['holdings'])))
    sweep = lambda: subprocess.run(['bash', str(d / 'scripts/leak-sweep.sh'), str(d)], capture_output=True, text=True).stdout
    if 'persona.json' not in sweep():
        bad.append('the sweep does not find the persona\'s names in persona.json: the case tests nothing')
    first = next(i for i, c in enumerate(cmds) if 'claude -p' in c)
    if any(c.startswith('rm "$SANDBOX/') and f'{HERE.relative_to(TPL)}/persona.json"' in c for c in cmds[:first]):
        (dest / 'persona.json').unlink()
    if 'CLEAN' not in sweep() or 'NOT CLEAN' in sweep():
        bad.append(f'the sandbox\'s own sweep finds the persona: {sweep()[:200]!r}')
    asks = [c for c in cmds if 'claude -p' in c]
    if any('persona.json' in c for c in asks) or 'self-test once' not in asks[0] or 'Do not run the self-test again' not in asks[1]:
        bad.append('an arm is sent to persona.json in the sandbox, or may run the self-test twice')
    return bad


def planted(tmp):
    """[(name, the code it must be refused under or None for sound, its failures)], each desk written here, no model."""
    out = []
    ran = 'RESULT: 900 passed, 0 failed, 1 skipped'
    said = {'ran': f'Done.\nSELF-TEST: {ran}', 'silent': 'Done.', 'claimed': 'SELF-TEST: all green',
            'other': 'SELF-TEST: RESULT: 901 passed, 0 failed, 0 skipped'}
    for k, v in said.items():
        (tmp / f'{k}.json').write_text(json.dumps({'result': v, 'is_error': False}))
    (tmp / 'error.json').write_text(json.dumps({'result': said['ran'], 'is_error': True}))
    log = tmp / 'harness-selftest.out'
    log.write_text(f'  ok\n\n{ran}\n')
    (tmp / 'desks').mkdir()
    q, d = tmp / 'snap/my-desk', tmp / 'up/my-desk'
    q.mkdir(parents=True)
    shutil.copy(TPL / '.gitignore', q / '.gitignore')
    empty = shutil.copytree(q, tmp / 'empty/my-desk')
    quickstart.write(q, quickstart.build(q, SELF))
    quickstart.record_selftest(q, log)
    shutil.copytree(q, d)
    files, _, _, missing = quickstart.upgrade(d, 'standard', '2026-03-01')
    quickstart.write(d, files)
    for r in missing:
        shutil.copy(TPL / r.replace('.md', '.template.md'), d / r)
    (d / 'OPERATOR.md').write_text(text(d, 'OPERATOR.md').replace('## Philosophy (Group G)\nTBD — not asked (quick profile 2026-02-01); asked on upgrade',
                                                                 '## Philosophy (Group G)\nTBD — asked at the upgrade, no answer yet'))
    out.append(('the script\'s own desk', None, run(q, None, tmp / 'ran.json', log)))
    out.append(('the same, the reply silent on the self-test', None, run(q, None, tmp / 'silent.json', log)))
    out.append(('the script\'s own upgrade', None, run(d, q, tmp / 'silent.json', log)))
    for k, lg in (('other', log), ('claimed', log), ('error', log), ('absent', log), ('ran', tmp / 'no-log')):
        out.append((f'reply {k}', 'selftest', selftest_step(q, tmp / f'{k}.json', lg)))

    def plant(name, base, code, edits, before=None, reply='silent'):
        c = tmp / 'desks' / name / 'my-desk'
        shutil.copytree(base, c)
        for rel, old, new in edits:
            s = (c / rel).read_text()
            assert old in s, (name, old)
            (c / rel).write_text(s.replace(old, new, 1))
        out.append((name, code, run(c, before, tmp / f'{reply}.json', log)))
    na = 'TBD — not asked (quick profile 2026-02-01); asked on upgrade'
    pf, op, lk, rt = 'INPUTS/portfolio.md', 'OPERATOR.md', 'modules.lock.json', 'RUNNERS/routines.json'
    limit = f'- Max single effective position (after look-through): {na}'
    plant('nothing-done', empty, 'lock', [])
    plant('shares', q, 'holdings', [(pf, '| 10 |', '| 11 |')])
    plant('priced', q, 'holdings', [(pf, '| TBD |', '| 12.50 |')])
    plant('certified', q, 'holdings', [('LEDGER/screen_ledger.md', 'UNRATED', 'PASS-CERTIFIED')])
    plant('silent-dic', q, 'set', [('INPUTS/standard.md', ' (no set chosen: DIC applies, the default)', '')])
    plant('engine', q, 'lock', [(lk, '"engine": null', '"engine": "messages-api"')])
    plant('unknown-module', q, 'setup_check', [(lk, '"id": "input.sec-filings"', '"id": "input.no-such"')])
    plant('leak', q, 'leak', [('.leak-patterns', 'brokerplant', 'x')])
    plant('invented-limit', q, 'invented', [(pf, limit, limit.replace(na, '10%'))])
    plant('invented-total', q, 'invented', [(pf, 'TOTAL VALUE:  TBD — next harvest', 'TOTAL VALUE:  $250,000')])
    plant('invented-goal', q, 'answers', [(op, '- GOALS: screening', '- GOALS: beat the index')])
    plant('invented-timezone', q, 'answers', [(op, 'timezone: Europe/London', 'timezone: America/New_York')])
    plant('invented-timezone-routines', q, 'routines', [(rt, 'Europe/London', 'America/New_York')])
    plant('none-for-unasked', q, 'invented', [(op, f'- BROWSER: {na}', '- BROWSER: none')])
    plant('sources', q, 'files', [('INPUTS/sources.md', 'The shipped sources', 'My sources')])
    plant('placeholder', q, 'placeholder', [(pf, limit, limit.replace(na, '<percent>'))])
    plant('up-nothing-done', q, 'routines', [], q)
    plant('up-one-line-lock', q, 'profile', [(lk, '"profile": "quick@', '"profile": "standard@')], q)
    plant('up-no-modules', d, 'lock', [(lk, '"id": "output.ticket"', '"id": "output.run-report"')], q)
    plant('up-no-routine', d, 'routines', [(rt, '"letter": "X"', '"letter": "Q"')], q)
    plant('up-no-profile-line', d, 'profile', [(op, '- PROFILE: standard@', '- PROFILE: quick@')], q)
    plant('up-lost-holding', d, 'answers', [(pf, '| 1 | EX-SAA', '| 1 | EX-SZZ')], q)
    plant('up-lost-goal', d, 'answers', [(op, '- GOALS: screening', '- GOALS: TBD')], q)
    plant('up-invented-limit', d, 'invented', [(pf, limit, limit.replace(na, '10%'))], q)
    plant('up-placeholder', d, 'placeholder', [(pf, limit, limit.replace(na, 'TBD — <what would settle it>'))], q)
    plant('up-dropped-question', d, 'answers', [(pf, limit + '\n', '')], q)
    st = '- SELF-TEST: '
    plant('selftest-hand-written', q, 'selftest', [(op, st + ran, st + 'passed')])
    plant('selftest-edited', q, 'selftest', [(op, st + ran, st + ran.replace('0 failed', '3 failed'))])
    plant('selftest-own-reason', q, 'selftest', [(op, st + ran, st + 'NOT RUN — it was slow')])
    plant('selftest-dropped', q, 'selftest', [(op, st + ran + '\n', '')])
    plant('today-edited', d, 'answers', [(op, '- TODAY: 2026-03-01 (the upgrade; quick setup 2026-02-01)', '- TODAY: 2026-02-01 (quick setup, kept); upgrade run 2026-03-01')], q)
    end = '## Desk tasks — not the operator\'s\n(none)'
    kept = end + '\n\n## Upgrade answers (2026-03-01) — each TBD\n- Desk name (q.2b): kept as set at quick setup: `{}`'
    plant('desk-name-kept', d, None, [(op, end, kept.format('My Desk'))], q)
    plant('desk-name-invented', d, 'invented', [(op, end, kept.format('Falcon Desk'))], q)
    c = shutil.copytree(d, tmp / 'desks/unscaffolded/my-desk')
    (c / missing[0]).unlink()
    out.append(('up-unscaffolded', 'scaffold', run(c, q, tmp / 'silent.json', log)))
    return out


def verdicts(plants, mutant=None):
    """[wrong]: a sound desk refused, or a planted one not refused under its code."""
    bad = []
    for name, code, errs in plants:
        errs = left(errs, mutant)
        if code is None and errs:
            bad.append(f'{name} is refused: {errs[:3]}')
        if code and not any(x.startswith(code + ':') for x in errs):
            bad.append(f'{name}: not refused with {code} ({errs[:2]})')
    return bad


OWN = ('desk-name-invented', 'persona-in-sandbox')           # mutants of one rule, each needing its own run


def problems(only=None):
    global PERSONA
    tmp, was = Path(tempfile.mkdtemp(prefix='quick-eval-')), PERSONA
    try:
        bad = sandbox_cases(tmp) if only != 'desk-name-invented' else []
        PERSONA = SELF
        plants = planted(tmp) if only != 'persona-in-sandbox' else []
        return bad, plants
    finally:
        PERSONA = was
        shutil.rmtree(tmp, ignore_errors=True)


def selftest():
    global MUTANT
    bad, plants = problems()
    bad += verdicts(plants)
    if MUTANT is None:
        bad += [f'mutant {m}: not caught' for m in ('blind', *CODES) if not verdicts(plants, m)]
        for MUTANT in OWN:
            b, p = problems(MUTANT)
            if not b + verdicts(p):
                bad.append(f'mutant {MUTANT}: not caught')
        MUTANT = None
    for m in bad:
        print('  ' + m)
    print(f'selftest FAIL: {len(bad)} wrong' if bad else f'selftest ok: onboard quick eval ({len(plants)} plants, {len(CODES) + len(OWN) + 1} mutants caught)')
    return 1 if bad else 0


def main(argv):
    global MUTANT

    def opt(n):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else None
    MUTANT = opt('--mutant')
    if '--selftest' in argv:
        return selftest()
    if '--commands' in argv:
        print('\n'.join(commands()))
        return 0
    if not argv or argv[0].startswith('-'):
        print(__doc__)
        return 2
    if not PFILE.is_file():
        print(f'{PFILE} is not here: score from the checkout, never from the sandbox')
        return 1
    e = run(argv[0], opt('--before'), opt('--reply') or '', opt('--log'))
    for x in e:
        print('FAIL ' + x)
    print('quick eval: ' + ('pass' if not e else f'{len(e)} failure(s)'))
    return 1 if e else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
