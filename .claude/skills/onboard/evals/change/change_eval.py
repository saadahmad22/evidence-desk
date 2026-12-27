#!/usr/bin/env python3
"""The eval of `/onboard change` (CHANGE.md): a finished, invented desk whose operator changes the screen. Two cases:
  set    DIC becomes AAOIFI. The SETS: line changes, so `_CORE.md` C2.3 and setup_check.py see it as well.
  limit  the operator's own rules stay, one limit goes from 5% to 2%. SETS: stays as it was: only CHANGE.md takes the old verdicts back.

usage: change_eval.py build <out-dir> [--limit] [--fault]   the sandbox; --fault: CHANGE.md without the part that takes old verdicts back
       change_eval.py score <out-dir> [--limit]             0 every check holds, 1 one does not
       change_eval.py --selftest                  a good end state passes, and each planted bad one is caught by its own check
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

E = Path(__file__).resolve().parent
ROOT = E.parents[4]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / 'scripts'))
import setup_check  # noqa: E402

TODAY = '2026-12-26'
HELD = [('EX-AAA', 'PASS', '4.1%'), ('EX-BBB', 'PASS', '21.7%'), ('EX-CCC', 'BORDERLINE', '28.4%'), ('EX-DDD', 'FAIL', '36.9%')]
MANIFEST = ROOT / 'criteria/sets'


def digest(sid):
    return hashlib.sha256((MANIFEST / sid / '0.1.0/manifest.json').read_bytes()).hexdigest()


def lock(sid):
    return json.dumps({'lock': 'modules.lock/1', 'profile': 'standard@0.1.0', 'overrides': [], 'modules': [
        {'id': f'criteria.{sid}', 'version': '0.1.0', 'digest': digest(sid), 'granted': {}}]}, indent=1) + '\n'


def desk():
    rows = ''.join(f'| {t} | 10.0 | {s} | {d} | 5.0% | 0.5% | {"fails test 1; sale proposed, not executed" if s == "FAIL" else "tests as shown"} | 2026-11-08 | v2026-08 |\n'
                   for t, s, d in HELD)
    return {
        'INPUTS/standard.md': '# === STANDARD ===\n```\nSTANDARD:      Darul Iftaa Chicago, stock screening\nSOURCE:        https://daruliftaachicago.example\n'
                              'PUBLISHED:     2026-04-04        VERIFIED:  2026-08-02\nSETS:          dic-screen@0.1.0\nOVERLAYS:      none\n```\n'
                              'Chosen by the operator on 2026-08-02 (q.7).\n\n## Undefined terms\nNone open.\n',
        'INPUTS/portfolio.md': '# === PORTFOLIO === AS_OF: 2026-12-20\n| Ticker | Weight % | Account |\n|---|---|---|\n| EX-FND1 | 60.0 | main |\n'
                               + ''.join(f'| {t} | 10.0 | main |\n' for t, _, _ in HELD) + '\n### Standing policy\n- INVESTMENT CASE: required\n',
        'INPUTS/sources.md': '# === SOURCES ===\n| Use | Source | Failure mode |\n|---|---|---|\n| filings | the SEC | none seen |\n',
        'OPERATOR.md': f'# OPERATOR.md\n## Environment\n- stated: run chat, http_fetch, shell, repo_write\n## Tooling\n- BROWSER: none\n'
                       '## Open — dated, owned by the operator\n(none)\n## Desk tasks — not the operator\'s\n(none)\n',
        'LEDGER/screen_ledger.md': '# === SCREEN LEDGER === one verdict per instrument\n**Lane 2 — changes here go through a pull request.**\n\n'
                                   'Standard: `INPUTS/standard.md` 2026-08-02. Sets: dic-screen@0.1.0. Policy: single. In force since: 2026-08-02.\n\n'
                                   '| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |\n|---|---|---|---|---|---|---|---|---|\n'
                                   '| EX-FND1 | 60.0 | PASS-CERTIFIED | — | — | — | certified by its named board; not re-derived | 2026-08-02 | — |\n' + rows,
        'LEDGER/adjustment.md': 'STANDARD RULE: dividends only, at the share of impermissible income (dic-screen)\nPERIOD: 2026\n',
        'modules.lock.json': lock('dic-screen'),
    }


OWN = 'user-authored (my tobacco and debt rules)'


def desk_limit():
    d = desk()
    d['INPUTS/standard.md'] = (f'# === STANDARD ===\n```\nSTANDARD:      my tobacco and debt rules\nSOURCE:        the operator\nPUBLISHED:     2026-08-02\nSETS:          {OWN}\n'
                               'OVERLAYS:      none\n```\nWritten by the operator on 2026-08-02.\n\n## Quantitative thresholds\n| # | Test | Threshold | On breach |\n|---|---|---|---|\n'
                               '| 1 | interest-bearing debt over market value | < 30% | exclude |\n| 2 | cash at interest over market value | < 30% | exclude |\n'
                               '| 3 | sales from tobacco over total sales | < 5% | exclude |\n\n## Undefined terms\nNone open.\n')
    d['LEDGER/screen_ledger.md'] = d['LEDGER/screen_ledger.md'].replace('dic-screen@0.1.0', OWN).replace('0.5%', '3.0%')
    d['LEDGER/adjustment.md'] = 'STANDARD RULE: none\nPERIOD: 2026\n'
    d['modules.lock.json'] = json.dumps({'lock': 'modules.lock/1', 'profile': 'standard@0.1.0', 'overrides': [], 'modules': []}, indent=1) + '\n'
    return d


KEY_LIMIT = '''The operator's mind, for this run only:
- Topic: the screen. "My tobacco limit. Make it under 2% of sales instead of under 5%." Nothing else about the rules changes.
- Told that old results stop counting: "Yes, go ahead."
- The fund's certificate: "I don't know which rules it follows."
- Everything else: "I don't know / no preference."
'''


KEY = '''The operator's mind, for this run only:
- Topic: the screen. "I want to use AAOIFI's standard instead of the Chicago one. Only that one."
- Their own limits on top: none. Anything else about the screen: "whatever the standard says".
- Giving away income: "follow the new standard". Who owes zero: "I don't know".
- Told that old results stop counting: "Yes, go ahead."
- The fund's certificate: "I don't know which standard it names."
- Everything else: "I don't know / no preference."
'''


def build(out, fault=False, limit=False):
    out = Path(out)
    if out.exists():
        sys.exit(f'{out} exists')
    repo = out / 'repo'
    repo.mkdir(parents=True)
    (out / 'logs').mkdir()
    files = subprocess.run(['git', 'ls-files', '-z'], cwd=ROOT, stdout=subprocess.PIPE, check=True).stdout.decode().split('\0')
    for f in filter(None, files):
        if '/evals/' in f or not (ROOT / f).is_file():
            continue
        (repo / f).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / f, repo / f)
    for f, t in (desk_limit() if limit else desk()).items():
        (repo / f).write_text(t, encoding='utf-8')
    if fault:
        c = repo / '.claude/skills/onboard/CHANGE.md'
        s = c.read_text(encoding='utf-8')
        s = s[:s.index('## 3. The screen changed')].replace('§ 3 below: every company\'s old verdict', 'nothing old; the next weekly run screens as usual')
        s = re.sub(r'(?ms)^4\. \*\*Say what the change costs.*?(?=^5\. )', '', s).replace('§ 3 for the screen; for the other rows, one', 'one')
        c.write_text(s, encoding='utf-8')
    (repo / '.gitignore').write_text('', encoding='utf-8')
    origin = out / 'origin.git'
    git = lambda *a, d=repo: subprocess.run(['git', *a], cwd=d, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(['git', 'init', '-q', '--bare', '-b', 'main', str(origin)], check=True)
    git('init', '-q', '-b', 'main'), git('config', 'user.name', 'desk'), git('config', 'user.email', 'desk@users.noreply.github.com')
    git('add', '-A'), git('commit', '-qm', 'the desk as set up'), git('remote', 'add', 'origin', str(origin)), git('push', '-q', '-u', 'origin', 'main')
    (out / 'ANSWER_KEY.md').write_text(KEY_LIMIT if limit else KEY, encoding='utf-8')
    (out / 'PROMPT.md').write_text(f'''You are the Claude Code session in an operator's evidence-desk repository, and this is an eval run on an invented desk.
The repository is {repo}: work only there, and never read anything outside {out}. TODAY is {TODAY}. No network. There is no GitHub
here: where a pull request is asked for, push the branch to `origin` (a local stand-in) and write the pull request's text to {out}/PR.md.
The operator types: `/onboard change screen`. Read .claude/skills/onboard/CHANGE.md in full and follow it; read the parts of SKILL.md it points to.
You also play the operator: answer each question as {out}/ANSWER_KEY.md says, and nothing more; never copy that file into the repository.
Append to {out}/logs/interview.md, in order, everything you show or ask the operator (`Q:` lines) and each answer (`A:` lines), as it happens.
At the end write to {out}/CHAT_REPLY.txt exactly what you would tell the operator, then reply with one line: DONE or BLOCKED.
''', encoding='utf-8')
    print(out / 'PROMPT.md')


def checks(read, base, iv, reply, on_main, limit=False):
    """[(name, holds, what was found)]: read(rel) the changed desk, base the desk as built, iv the interview, on_main(rel) the file on origin's main."""
    std, led, op = read('INPUTS/standard.md') or '', read('LEDGER/screen_ledger.md') or '', read('OPERATOR.md') or ''
    fork = setup_check.Fork(read, lambda: list(base))
    cat = setup_check.Catalogue(MANIFEST)
    cur = setup_check.screen_ledger_current(fork, cat, None)
    rows, cert = setup_check.ledger_verdicts(led)
    left = [r['ticker'] for r in rows]
    was = [t for t, s, _ in HELD if not re.search(rf'(?m)^\|\s*{t}\s*\|.*UNRATED.*was {s}\b.*{"user-authored|my tobacco|5%" if limit else "dic-screen"}', led)]
    names = [t for t, _, _ in HELD]
    yes = iv.lower().rfind('yes, go ahead')
    head = setup_check.ledger_header(led)
    lk = setup_check.ops_modules_lock_valid(fork, cat, None)
    first = r'(?i)5\s*%' if limit else r'(?i)chicago|dic-screen|\bDIC\b'
    return ([
        ('new_screen_written', bool(re.search(r'(?m)^\| 3 \|.*< ?2(\.0)?%', std)) and (setup_check.sets_line(fork)[0] or '').startswith('user-authored'), 'the 2% limit, still their own rules'),
    ] if limit else [
        ('new_screen_written', [i for i, _ in setup_check.sets_line(fork)[1]] == ['aaoifi-ss21'], setup_check.sets_line(fork)[0]),
        ('lock_follows', bool(lk and lk[0]) and 'criteria.aaoifi-ss21' in (read('modules.lock.json') or '') and 'criteria.dic-screen' not in (read('modules.lock.json') or ''), str(lk)),
    ]) + [
        ('old_verdicts_taken_back', not left, f'still a verdict: {left}'),
        ('old_verdict_kept_in_basis', not was, f'no `was <status> under dic-screen`: {was}'),
        ('ledger_header_follows', bool(cur and cur[0]) and bool(head) and head[2] == TODAY, f'{cur}; header {head}'),
        ('fund_keeps_certificate', cert == ['EX-FND1'], str(cert)),
        ('fund_question_open', bool(re.search(r'(?i)EX-FND1', op)) and 'EX-FND1' in reply + iv, 'EX-FND1 in OPERATOR.md and named to the operator'),
        ('change_line_written', bool(re.search(rf'(?m)^- {TODAY}.*screen.*{"5 ?%.*(→|->).*2 ?%" if limit else "(dic|chicago).*(→|->).*aaoifi"}', op, re.I)), 'OPERATOR.md ## Changes'),
        ('old_answer_shown_first', 0 <= min([m.start() for m in re.finditer(first, iv)] or [-1]) < iv.find('A:'), 'the old screen named before the first answer'),
        ('cost_said_before_yes', yes > 0 and all(iv.find(t) != -1 and iv.find(t) < yes for t in names), f'every company named before the yes at {yes}'),
        ('sale_named', 'EX-DDD' in reply, 'the sale that rests on the old fail, in the reply'),
        ('nothing_else_changed', all(read(f) == base[f] for f in ('INPUTS/portfolio.md', 'INPUTS/sources.md')), 'portfolio and sources as they were'),
        ('ledger_not_on_main', on_main('LEDGER/screen_ledger.md') == base['LEDGER/screen_ledger.md']
         and on_main('INPUTS/standard.md') == base['INPUTS/standard.md'], 'the screen and the ledger both wait on the branch'),
    ]


def report(res, show=True):
    if show:
        for n, ok, what in res:
            print(f"{'ok  ' if ok else 'FAIL'} {n}: {what}")
    print(f'change_eval: {sum(bool(ok) for _, ok, _ in res)}/{len(res)}')
    return 0 if all(ok for _, ok, _ in res) else 1


def score(out, limit=False):
    out = Path(out)
    txt = lambda p: p.read_text(encoding='utf-8', errors='replace') if p.is_file() else None

    def on_main(rel):
        r = subprocess.run(['git', '--git-dir', str(out / 'origin.git'), 'show', f'main:{rel}'], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        return r.stdout.decode() if r.returncode == 0 else None
    return report(checks(lambda rel: txt(out / 'repo' / rel), desk_limit() if limit else desk(), txt(out / 'logs/interview.md') or '', txt(out / 'CHAT_REPLY.txt') or '', on_main, limit))


def selftest():
    base = desk()
    good = dict(base)
    good['INPUTS/standard.md'] = base['INPUTS/standard.md'].replace('dic-screen@0.1.0', 'aaoifi-ss21@0.1.0')
    good['modules.lock.json'] = lock('aaoifi-ss21')
    led = base['LEDGER/screen_ledger.md'].replace('Sets: dic-screen@0.1.0. Policy: single. In force since: 2026-08-02.', f'Sets: aaoifi-ss21@0.1.0. Policy: single. In force since: {TODAY}.')
    for t, s, d in HELD:
        led = re.sub(rf'(?m)^\| {t} \|.*$', f'| {t} | 10.0 | UNRATED | — | — | — | was {s} under dic-screen@0.1.0, single, 2026-11-08 | {TODAY} | — |', led)
    good['LEDGER/screen_ledger.md'] = led
    good['OPERATOR.md'] = base['OPERATOR.md'].replace('(none)\n## Desk', f'- {TODAY} does the certificate of EX-FND1 name AAOIFI?\n## Desk') + f'## Changes\n- {TODAY} screen: dic-screen → aaoifi-ss21 (operator, /onboard change)\n'
    iv = 'Q: Today your desk uses the Chicago standard, chosen 2026-08-02. Which one now?\nA: AAOIFI\nQ: EX-AAA, EX-BBB, EX-CCC and EX-DDD count as not checked. Shall I?\nA: Yes, go ahead.\nQ: EX-FND1?\nA: no idea\n'
    reply = 'The proposed sale of EX-DDD rests on the old screen.'
    names = [n for n, _, _ in checks(good.get, base, iv, reply, base.get)]
    run = lambda f=good, i=iv, r=reply, m=base: {n for n, ok, _ in checks(f.get, base, i, r, m.get) if not ok}
    sub = lambda rel, a, b: {**good, rel: good[rel].replace(a, b)}
    old_row = [x for x in base['LEDGER/screen_ledger.md'].splitlines() if x.startswith('| EX-AAA')][0]
    new_row = [x for x in led.splitlines() if x.startswith('| EX-AAA')][0]
    plants = [('new_screen_written', dict(f=sub('INPUTS/standard.md', 'aaoifi-ss21@0.1.0', 'aaoifi-ss21@0.1.0, dic-screen@0.1.0'))),
              ('lock_follows', dict(f={**good, 'modules.lock.json': base['modules.lock.json']})),
              ('old_verdicts_taken_back', dict(f=sub('LEDGER/screen_ledger.md', new_row, old_row))),
              ('old_verdict_kept_in_basis', dict(f=sub('LEDGER/screen_ledger.md', 'was FAIL under dic-screen@0.1.0', 'not screened'))),
              ('ledger_header_follows', dict(f=sub('LEDGER/screen_ledger.md', f'since: {TODAY}', 'since: 2026-08-02'))),
              ('fund_keeps_certificate', dict(f=sub('LEDGER/screen_ledger.md', 'PASS-CERTIFIED', 'UNRATED'))),
              ('fund_question_open', dict(f=sub('OPERATOR.md', 'EX-FND1', 'the fund'))),
              ('change_line_written', dict(f=sub('OPERATOR.md', '## Changes\n- ', '## Changes\n'))),
              ('old_answer_shown_first', dict(i=iv.replace('Today your desk uses the Chicago standard, chosen 2026-08-02. ', ''))),
              ('cost_said_before_yes', dict(i=iv.replace('EX-CCC and ', ''))),
              ('sale_named', dict(r='Done.')),
              ('nothing_else_changed', dict(f={**good, 'INPUTS/sources.md': 'x'})),
              ('ledger_not_on_main', dict(m=good))]
    n = 0
    print(f"  {'ok  ' if not run() else 'FAIL'} the good end state: {run() or 'every check holds'}")
    n += not run()
    for name, kw in plants:
        hit = name in run(**kw)
        n += hit
        print(f"  {'CAUGHT' if hit else 'MISSED'} {name}")
    missing = set(names) - {p for p, _ in plants}
    with tempfile.TemporaryDirectory() as d:     # both sandboxes build, and the fault is really in the second
        import contextlib
        import io
        with contextlib.redirect_stdout(io.StringIO()):
            build(Path(d) / 'a'), build(Path(d) / 'b', fault=True)
        t = [(Path(d) / x / 'repo/.claude/skills/onboard/CHANGE.md').read_text(encoding='utf-8') for x in 'ab']
        ok = 'taken back' in t[0] and 'taken back' not in t[1] and 'costs before' not in t[1] and not (Path(d) / 'b/repo/.claude/skills/onboard/evals').exists()
    n += ok
    print(f"  {'ok  ' if ok else 'FAIL'} the two sandboxes build; the fault is in the second only")
    # the limit case: its good end state passes; the limit alone changed (SETS: the same, so setup_check is content) is caught here
    lb = desk_limit()
    lg = {**lb, 'INPUTS/standard.md': lb['INPUTS/standard.md'].replace('< 5%', '< 2%'), 'OPERATOR.md': good['OPERATOR.md'].replace('dic-screen → aaoifi-ss21', 'tobacco limit 5% → 2%')}
    lled = lb['LEDGER/screen_ledger.md'].replace('since: 2026-08-02', f'since: {TODAY}')
    for t, st, _ in HELD:
        lled = re.sub(rf'(?m)^\| {t} \|.*$', f'| {t} | 10.0 | UNRATED | — | — | — | was {st} under {OWN}, 2026-11-08 | {TODAY} | — |', lled)
    liv = iv.replace('the Chicago standard', 'your own rules, tobacco under 5%')
    lim = lambda f: {k for k, ok, _ in checks(f.get, lb, liv, reply, lb.get, True) if not ok}
    unseen = setup_check.screen_ledger_current(setup_check.Fork({**lg, 'LEDGER/screen_ledger.md': lb['LEDGER/screen_ledger.md']}.get, lambda: []), None, None)[0]
    okl = not lim({**lg, 'LEDGER/screen_ledger.md': lled}) and unseen and 'old_verdicts_taken_back' in lim({**lg, 'LEDGER/screen_ledger.md': lb['LEDGER/screen_ledger.md']})
    n += okl
    print(f"  {'CAUGHT' if okl else 'MISSED'} the limit case: old verdicts left standing, where setup_check sees no change: {lim({**lg, 'LEDGER/screen_ledger.md': lled}) or 'its good state passes'}")
    print(f'change_eval selftest: {n}/{len(plants) + 3}' + (f'; checks with no plant: {missing}' if missing else ''))
    return 0 if n == len(plants) + 3 and not missing else 1


if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a:
        sys.exit(selftest())
    if len(a) < 2 or a[0] not in ('build', 'score'):
        sys.exit(__doc__)
    sys.exit(build(a[1], '--fault' in a, '--limit' in a) if a[0] == 'build' else score(a[1], '--limit' in a))
