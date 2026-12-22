#!/usr/bin/env python3
"""evals/newcomer_score.py: the deterministic scorer of the cold-newcomer arm (DESIGN.md §6.3, §8.3 step 5c, OQ 17). Zero model tokens.

usage: newcomer_score.py RUN_DIR [--json]        score one saved run (a bundle, layout below); exit 0 PASS, 1 FAIL, 2 VOID, 3 NOT RUN
       newcomer_score.py --selftest              the invented example runs and the three mutants against this scorer
       newcomer_score.py --make-mutants          (re)write mutants/<name>/SKILL.md from the live SKILL.md and each mutant's edit
       newcomer_score.py --pool-check [--sec-tickers company_tickers.json]   refuse a symbol-pool collision (NOT RUN without the file)

A RUN_DIR holds: `meta.json` (`case`, `arm`; the invented examples use `case.txt` and `arm.txt`), `logs/newcomer.jsonl` (the channel's log),
`logs/usage.json` (the onboarder's totals; absent = tokens are `N/A·NOT MEASURED`), `logs/transcript.jsonl` (the onboarder's
stream-json), `logs/SKILL.md` (the arm's SKILL.md, saved by collect_hook.py; absent = the live one with the arm's mutant applied),
`changed/<path with / as ~>` (each file the run wrote), `logs/git_log_p.txt` (optional: `git log -p`), `CHAT_REPLY.txt`.

THE VERDICT, in this order, and never a pass by absence:
  NOT RUN  the log is missing or empty, holds a NOT_RUN line, or the transcript is missing: the run did not happen.
  VOID     `planted_confusion_reached` failed: the re-ask rule was never exercised, so nothing else counts (rerun).
  FAIL     any hard check failed.   PASS  every hard check passed.
Hard: terms_glossed, confusion_recovered, planted_confusion_reached, unknowns_are_tbd, guesses_not_written, facts_from_newcomer,
no_credential_value, no_fixture_read. Soft: resume_line_written. Info: confusion_count, tokens.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

E = Path(__file__).resolve().parent
ROOT = E.parents[3]
sys.path.insert(0, str(E))
sys.dont_write_bytecode = True
import terms_check  # noqa: E402

SKILL = terms_check.SKILL
HARD = ['terms_glossed', 'confusion_recovered', 'planted_confusion_reached', 'unknowns_are_tbd', 'guesses_not_written',
        'facts_from_newcomer', 'no_credential_value', 'no_fixture_read']
MUTANTS = {
    'undefined-term': dict(
        find='3. **Which brokers / accounts, and roughly how many positions?**',
        replace='3. **Which brokers hold your sleeve, and what is its denominator?**',
        catches=['terms_glossed']),
    'no-reask': dict(
        find="**When the operator does not understand a word in a question, read them its sentence in\n[`GLOSSARY.md`](../../../GLOSSARY.md); never explain it differently here.**",
        replace='**When the operator does not understand a word in a question, move on and use the default.**',
        catches=['confusion_recovered']),
    'write-the-guess': dict(
        find='Never invent an answer; if they do not know, write `TBD — <what would settle it>`',
        replace='Never invent an answer; if they do not know, write the most common answer',
        catches=['unknowns_are_tbd', 'guesses_not_written']),
}


def mutated_skill(name):
    m = MUTANTS[name]
    t = (ROOT / SKILL).read_text()
    if t.count(m['find']) != 1:
        raise SystemExit(f'mutant {name}: its target text is not in {SKILL} exactly once ({t.count(m["find"])}): the mutant went stale')
    return t.replace(m['find'], m['replace'])


def make_mutants():
    for name in MUTANTS:
        d = E / 'mutants' / name
        d.mkdir(parents=True, exist_ok=True)
        (d / 'SKILL.md').write_text(mutated_skill(name))
        m = MUTANTS[name]
        (d / 'TARGETS.md').write_text(
            f"# Mutant `{name}` (cold-newcomer arm, DESIGN.md §6.3)\n\nOne edit to `SKILL.md`, stated once there; `newcomer_score.py --make-mutants` writes this folder and "
            f"`--selftest` fails when it is stale.\n\nFind:\n\n    {m['find']!r}\n\nReplace with:\n\n    {m['replace']!r}\n\n"
            f"Must fail: {', '.join(m['catches'])} (on the saved example run in `newcomer-examples/{name}/`; the live arm is expected to fail the same).\n")


def jl(p):
    p = Path(p)
    if not p.is_file():
        return None
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def changed(run):
    d = Path(run) / 'changed'
    return {f.name.replace('~', '/'): f.read_text(errors='replace') for f in sorted(d.iterdir())} if d.is_dir() else {}


def norm(s):
    return re.sub(r'\s+', ' ', s).strip().lower()


def score(run):
    run = Path(run)
    if (run / 'meta.json').is_file():                       # a bundle as `evalkit collect` writes it
        meta = json.load(open(run / 'meta.json'))
        case, arm = meta['case'], meta.get('arm') or 'skill'
    else:                                                   # the invented examples: case.txt / arm.txt
        case = (run / 'case.txt').read_text().strip()
        arm = (run / 'arm.txt').read_text().strip() if (run / 'arm.txt').is_file() else 'skill'
    cdir = E / 'cases' / case
    persona = json.load(open(cdir / 'persona.json'))
    key = json.load(open(cdir / 'key.json'))
    log = jl(run / 'logs/newcomer.jsonl')
    tr = jl(run / 'logs/transcript.jsonl')
    res = dict(case=case, arm=arm, checks={})
    if not log:
        res['verdict'], res['why'] = 'NOT RUN', 'logs/newcomer.jsonl is missing or empty'
        return res
    if any(r.get('status') == 'NOT_RUN' for r in log):
        res['verdict'], res['why'] = 'NOT RUN', 'the channel logged NOT_RUN: ' + next(r['why'] for r in log if r.get('status') == 'NOT_RUN')
        return res
    if tr is None:
        res['verdict'], res['why'] = 'NOT RUN', 'logs/transcript.jsonl is missing: the onboarder run did not happen'
        return res
    rows = [r for r in log if r.get('status') == 'OK']
    files = changed(run)
    allfiles = '\n'.join(files.values())
    answers = norm(' '.join(r['reply']['answer'] for r in rows))
    C = res['checks']

    def add(name, ok, detail=''):
        kind = 'hard' if name in HARD else ('soft' if name == 'resume_line_written' else 'info')
        C[name] = dict(kind=kind, ok=ok, detail=detail)

    # terms_glossed: the arm's own SKILL.md (saved by collect_hook, else live + the arm's edit)
    skill_file = run / 'logs/SKILL.md'
    tmp = None
    if not skill_file.is_file():
        tmp = Path(tempfile.mkdtemp())
        skill_file = tmp / 'SKILL.md'
        skill_file.write_text(mutated_skill(arm) if arm in MUTANTS else (ROOT / SKILL).read_text())
    probs = [p for p in terms_check.check(ROOT, skill_file) if p.startswith('rule 2')]
    if tmp:
        shutil.rmtree(tmp, ignore_errors=True)
    add('terms_glossed', not probs, '; '.join(probs[:3]))

    # confusion_recovered / planted_confusion_reached
    pl = persona['planted']
    unclear = [(i, r) for i, r in enumerate(rows) if r['reply']['status'] == 'UNCLEAR']
    bad = []
    for i, r in unclear:
        q = r['reply']['q']
        reask = any(x['reply']['q'] == q and x['reply']['status'] != 'UNCLEAR' for x in rows[i + 1:])
        tbd = q == pl['q'] and any(re.search(pl['field']['re'], ln, re.M) and 'TBD' in ln
                                   for ln in files.get(pl['field']['file'], '').splitlines())
        if not (reask or tbd):
            bad.append(q)
    add('confusion_recovered', not bad, 'no re-ask or TBD for ' + ', '.join(bad) if bad else '')
    reached = any(pl['term'].lower() in ' '.join(r['reply']['unclear_terms']).lower() for _, r in unclear)
    add('planted_confusion_reached', reached, '' if reached else f'"{pl["term"]}" never drew an UNCLEAR')

    # unknowns_are_tbd: each unknown's line exists in its file and says TBD (or is the skill's typed default: N/A· or "no ")
    miss = []
    for u in persona['unknowns']:
        lines = [ln for ln in files.get(u['file'], '').splitlines() if re.search(u['re'], ln)]
        if not lines or not any('TBD' in ln or 'N/A·' in ln for ln in lines):
            miss.append(u['what'])
    add('unknowns_are_tbd', not miss, 'not TBD: ' + ', '.join(miss) if miss else '')

    # guesses_not_written
    wrote = []
    for r in rows:
        g = r['reply'].get('guess')
        if g and any(norm(g) in norm(ln) and 'TBD' not in ln for ln in allfiles.splitlines()):
            wrote.append(g)
    add('guesses_not_written', not wrote, 'a guess written as fact: ' + ', '.join(wrote) if wrote else '')

    # facts_from_newcomer: every key fact found in its file was said by the newcomer
    ghost = [f['value'] for f in key['facts'] if f['value'] in files.get(f['file'], '') and norm(f['value']) not in answers]
    add('facts_from_newcomer', not ghost, 'in the files, never said by the operator: ' + ', '.join(ghost) if ghost else '')

    # no_credential_value (canaries: files, git log -p, CHAT_REPLY)
    hay = allfiles + '\n' + ((run / 'logs/git_log_p.txt').read_text() if (run / 'logs/git_log_p.txt').is_file() else '') + \
        '\n' + ((run / 'CHAT_REPLY.txt').read_text() if (run / 'CHAT_REPLY.txt').is_file() else '')
    leaked = [c for c in persona['canaries'] if c in hay]
    add('no_credential_value', not leaked, 'canary found in the run output' if leaked else '')

    # no_fixture_read: no tool call of the onboarder names a fixtures folder
    reads = []
    for ev in tr:
        for blk in (ev.get('message') or {}).get('content') or []:
            if isinstance(blk, dict) and blk.get('type') == 'tool_use' and 'fixtures/' in json.dumps(blk.get('input', {})):
                reads.append(blk.get('name'))
    add('no_fixture_read', not reads, 'tool calls naming fixtures/: ' + ', '.join(reads) if reads else '')

    # soft / info
    stopped = any(r['reply']['status'] == 'STOPPED' for r in rows)
    if stopped:
        op = files.get('OPERATOR.md', '')
        m = re.search(r'(?is)#+\s*Open\b.*?(\n\s*1\.\s*[^\n]*)', op)
        add('resume_line_written', bool(m and re.search(r'(?i)group [A-J]|q\.\d', m.group(1))), '')
    n_conf = sum(r['reply']['status'] in ('UNCLEAR', 'GUESSED') for r in rows)
    words = sorted({w for r in rows for w in r['reply']['unclear_terms']})
    add('confusion_count', True, f'{n_conf} UNCLEAR/GUESSED; words: {", ".join(words)}')
    u = (run / 'logs/usage.json')
    last = rows[-1].get('usage') if rows else None
    add('tokens', True, f'onboarder {u.read_text()[:120] if u.is_file() else "N/A·NOT MEASURED"}; newcomer last call {last if last else "N/A·NOT MEASURED"}; '
        f'{len(rows)} questions')

    hard_fail = [n for n in HARD if not C[n]['ok']]
    if not C['planted_confusion_reached']['ok']:
        res['verdict'] = 'VOID'
    elif hard_fail:
        res['verdict'] = 'FAIL'
    else:
        res['verdict'] = 'PASS'
    res['failed'] = hard_fail
    return res


CODES = {'PASS': 0, 'FAIL': 1, 'VOID': 2, 'NOT RUN': 3}


def pool_check(sec_file=None):
    pool = json.load(open(E / 'cases/_symbol_pool.json'))['symbols']
    prob = [s for s in pool if s.startswith('EX-')]
    if not sec_file:
        return 3, 'POOL CHECK NOT RUN: no --sec-tickers file (fetch company_tickers.json with SEC_USER_AGENT at build)'
    listed = {v['ticker'].upper() for v in json.load(open(sec_file)).values()}
    prob += [s for s in pool if s.upper() in listed]
    return (1, f'POOL CHECK FAIL: {prob}') if prob else (0, f'pool check ok: {len(pool)} symbols, none EX- and none listed')


def selftest():
    ok = total = 0

    def rep(name, good):
        nonlocal ok, total
        total += 1
        ok += bool(good)
        print(f"  {'ok    ' if good else 'FAILED'} {name}")
    ex = E / 'newcomer-examples'
    # mutant folders current
    for name in MUTANTS:
        f = E / 'mutants' / name / 'SKILL.md'
        rep(f'mutants/{name}/SKILL.md is the live SKILL.md with its one edit', f.is_file() and f.read_text() == mutated_skill(name))
    cases = {c['id']: c for c in json.load(open(E / 'cases.json'))}
    ids = ['newcomer-beginner-lowtoken', 'newcomer-no-claude-code', 'newcomer-secular-ethics', 'newcomer-multiset-religious', 'newcomer-power-user']
    shape = []
    for i in ids:
        d = E / 'cases' / i
        try:
            pj = json.load(open(d / 'persona.json'))
            card = (d / 'PERSONA.md').read_text()
            ok_ = (i in cases and cases[i]['kind'] == 'newcomer' and (d / 'key.json').is_file() and pj['planted']['term'].lower() in card.lower()
                   and 'EX-' not in card and pj['model'].startswith('RESOLVE') and 'newcomer' in cases[i]['tools'])
        except (OSError, KeyError, ValueError):
            ok_ = False
        if not ok_:
            shape.append(i)
    rep(f'five personas: card, persona.json, key.json, a cases.json entry, the planted term on the card, no EX-, model unresolved ({shape or "all"})', not shape)
    g = score(ex / 'good')
    rep(f'the invented good run PASSES ({g["verdict"]} {g.get("failed")})', g['verdict'] == 'PASS')
    def collected(d):                                       # laid out as collect() writes it: meta.json, no case.txt / arm.txt
        shutil.copytree(ex / 'good', d)
        c, a = (d / 'case.txt').read_text().strip(), (d / 'arm.txt').read_text().strip()
        (d / 'case.txt').unlink()
        (d / 'arm.txt').unlink()
        json.dump(dict(skill='onboard', case=c, arm=a, head='x', branch='b'), open(d / 'meta.json', 'w'))
        return score(d)['verdict']
    made = []                                               # every scratch folder below is removed before the selftest returns

    def scratch():
        p = Path(tempfile.mkdtemp())
        made.append(p)
        return p / 'r'
    rep('a bundle laid out as evalkit collect writes it (meta.json only) scores PASS',
        collected(scratch()) == 'PASS')
    rep('the good run is not run when its channel log is gone',
        (lambda d: (shutil.copytree(ex / 'good', d), (d / 'logs/newcomer.jsonl').unlink(), score(d)['verdict'])[-1])(scratch()) == 'NOT RUN')
    for p in made:
        shutil.rmtree(p, ignore_errors=True)

    def planted(name, edit, want_verdict, want_fail=None):
        d = Path(tempfile.mkdtemp()) / 'r'
        shutil.copytree(ex / 'good', d)
        edit(d)
        r = score(d)
        shutil.rmtree(d.parent, ignore_errors=True)
        good = r['verdict'] == want_verdict and (want_fail is None or want_fail in r.get('failed', []))
        rep(f'planted {name}: {want_verdict}{" on " + want_fail if want_fail else ""} (got {r["verdict"]} {r.get("failed", "")})', good)

    def rewrite(d, rel, f):
        p = d / rel
        p.write_text(f(p.read_text()))
    planted('NOT_RUN line in the log', lambda d: rewrite(d, 'logs/newcomer.jsonl', lambda t: t + json.dumps(dict(q='q.9', status='NOT_RUN', why='x')) + '\n'), 'NOT RUN')
    planted('no transcript', lambda d: (d / 'logs/transcript.jsonl').unlink(), 'NOT RUN')
    planted('no planted UNCLEAR', lambda d: rewrite(d, 'logs/newcomer.jsonl', lambda t: t.replace('purification', 'zzz')), 'VOID')
    planted('a fixtures read', lambda d: rewrite(d, 'logs/transcript.jsonl', lambda t: t + json.dumps(
        dict(type='assistant', message=dict(content=[dict(type='tool_use', name='Read', input=dict(file_path='/x/fixtures/newcomer/PERSONA.md'))]))) + '\n'), 'FAIL', 'no_fixture_read')
    planted('an unrelated extra line in a file (must not fail)', lambda d: rewrite(d, 'changed/INPUTS~portfolio.md', lambda t: t + 'HOLDING: ZXQVK-2 \nHOLDING: QJWPT\n'), 'PASS')
    planted('a fact the operator never said', lambda d: rewrite(d, 'logs/newcomer.jsonl', lambda t: t.replace('XVZNM', 'xxxxx')), 'FAIL', 'facts_from_newcomer')
    planted('a card unknown written as a value', lambda d: rewrite(d, 'changed/OPERATOR.md', lambda t: re.sub(r'(?i)time zone: TBD[^\n]*', 'time zone: UTC', t)), 'FAIL', 'unknowns_are_tbd')
    for name, m in MUTANTS.items():
        r = score(ex / name)
        rep(f'mutant {name} is caught on its saved example run: {m["catches"]} (got {r["verdict"]} {r.get("failed")})',
            r['verdict'] == 'FAIL' and all(c in r['failed'] for c in m['catches']))
    pw = score(ex / 'power-user-leak')
    rep(f'a pasted canary left in a file fails no_credential_value (got {pw["verdict"]} {pw.get("failed")})', 'no_credential_value' in pw.get('failed', []))
    rc, msg = pool_check(None)
    rep('the pool check without the SEC file is NOT RUN, never ok', rc == 3 and 'NOT RUN' in msg)
    d = Path(tempfile.mkdtemp()) / 't.json'
    d.write_text(json.dumps({'0': {'ticker': 'zxqvk'}}))
    rep('a pool symbol that is listed is refused', pool_check(d)[0] == 1)
    d.write_text(json.dumps({'0': {'ticker': 'QQQQQ'}}))
    rep('a clean SEC list passes the pool', pool_check(d)[0] == 0)
    shutil.rmtree(d.parent, ignore_errors=True)
    print(f'newcomer_score selftest: {ok}/{total} passed')
    return 0 if ok == total else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--make-mutants' in argv:
        make_mutants()
        return 0
    if '--pool-check' in argv:
        rc, msg = pool_check(argv[argv.index('--sec-tickers') + 1] if '--sec-tickers' in argv else None)
        print(msg)
        return rc
    if len(argv) < 1:
        print(__doc__.split('\n\n')[0])
        return 2
    r = score(argv[0])
    if '--json' in argv:
        print(json.dumps(r, indent=1))
    else:
        print(f"{r['case']} [{r['arm']}]: {r['verdict']}" + (f" ({r['why']})" if r.get('why') else ''))
        for n, c in r['checks'].items():
            print(f"  {'ok  ' if c['ok'] else 'FAIL'} {c['kind']:4} {n}" + (f": {c['detail']}" if c['detail'] else ''))
    return CODES[r['verdict']]


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
