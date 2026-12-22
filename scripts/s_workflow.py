#!/usr/bin/env python3
"""scripts/s_workflow.py: the S job's GitHub Actions workflow file, printed for the operator to commit (DESIGN.md §7.1 row 13l,
chosen option (b): no Claude session writes a workflow file, so this script PRINTS it and never writes into .github/workflows/;
`no-schedule.sh` refuses a Write or Edit that adds `schedule:` or `cron:` there). Zero model calls, standard library only.

  s_workflow.py --print --cron "<5-field cron, UTC>"     the file's text on stdout; the operator reads it and commits it by hand
  s_workflow.py --check FILE                             exit 0 the file is sound, 1 each refusal printed
  s_workflow.py --selftest      each planted defect (add-all, subject-drift, model-call, wide-perms, guard-dropped, no-cron,
                                offline, no dispatch, push before guard) must be refused by `check`

What it must be, and `check` enforces (each has a mutant): one cron the operator chose, plus a manual dispatch; `contents: write`
and nothing wider; the S job (scripts/run_s.py --live, so with its citation check) and no model client; the commit subject
`S-<date>: ...` (the scope guard reads it); only the S job's two output paths staged, never `git add -A`; the routine scope guard
run on the commit BEFORE the push, because a push made with the workflow's own token starts no other workflow, so
routine-scope-guard.yml would never see it.
"""
import re
import sys

MUTANT = None
CRON = re.compile(r'^\s*(\S+\s+){4}\S+\s*$')
MODEL_RX = re.compile(r'\bclaude\b|anthropic|openai|ANTHROPIC_API_KEY|api\.anthropic\.com', re.I)


def render(cron):
    if not isinstance(cron, str) or not CRON.match(cron):
        raise ValueError(f'cron {cron!r} is not a five-field cron expression')
    sched = '' if MUTANT == 'no-cron' else f"  schedule:\n    - cron: '{cron.strip()}'      # the operator's choice, UTC\n"
    add = 'git add -A' if MUTANT == 'add-all' else 'git add "TESTS/RUN_S-${D}.md" LEDGER/run_log.md'
    subj = 'screen run ${D}' if MUTANT == 'subject-drift' else 'S-${D}: screen (scripts/run_s.py, no model)'
    guard = '' if MUTANT == 'guard-dropped' else '          python3 scripts/routine_scope_guard.py HEAD\n'
    model = '          claude -p "read the report"\n' if MUTANT == 'model-call' else ''
    perms = 'write-all' if MUTANT == 'wide-perms' else None
    perm_block = f'permissions: {perms}\n' if perms else 'permissions:\n  contents: write\n'
    return f"""# The S job: the quick profile's deterministic screen (scripts/run_s.py). It calls no model. Printed by scripts/s_workflow.py for
# the operator to commit by hand (DESIGN.md row 13l (b)); no Claude session writes a workflow file.
# Needs: Actions enabled; the repository secret SEC_USER_AGENT ("<your name or organisation> <your contact email>"), which is
# sent to the SEC with every request. A push made with this workflow's own token starts no other workflow, so the routine scope
# guard runs here, on the commit, before the push.
name: s-job
on:
  workflow_dispatch:
{sched}{perm_block}jobs:
  s:
    runs-on: ubuntu-latest
    timeout-minutes: 20
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - name: Run the S job, commit its report, check its scope, push
        env:
          SEC_USER_AGENT: ${{{{ secrets.SEC_USER_AGENT }}}}
        run: |
          set -euo pipefail
          D="$(date -u +%F)"
          python3 scripts/run_s.py --fork . --date "$D" --live
{model}          git config user.name "s-job"
          git config user.email "s-job@users.noreply.github.com"
          {add}
          git commit -m "{subj}"
{guard}          git push origin HEAD:main
"""


def check(text):
    e = []
    if not re.search(r'(?m)^  schedule:\s*\n\s+- cron: \'[^\']+\'', text):
        e.append('no `schedule:` with one cron the operator chose')
    else:
        c = re.search(r"- cron: '([^']+)'", text).group(1)
        if not CRON.match(c):
            e.append(f'cron {c!r} is not five fields')
    if not re.search(r'(?m)^  workflow_dispatch:', text):
        e.append('no manual `workflow_dispatch:` (the operator can run it by hand)')
    if not re.search(r'(?m)^permissions:\s*\n  contents: write\s*\n(?!  )', text):
        e.append('permissions must be exactly `contents: write`')
    if 'scripts/run_s.py' not in text or '--live' not in text:
        e.append('the S job (scripts/run_s.py --live) is not run')
    if '--offline' in text:
        e.append('--offline skips the citation check: a scheduled run verifies')
    if MODEL_RX.search(text.split('\nname: s-job')[1] if '\nname: s-job' in text else text):
        e.append('the workflow names a model client or the `claude` command: the S job uses none')
    if not re.search(r'git commit -m "S-\$\{D\}: ', text):
        e.append('the commit subject must start "S-${D}: " (routine_scope_guard.py reads it)')
    if re.search(r'git add (-A|--all|\.)(\s|$)', text) or 'git add -u' in text:
        e.append('a blanket `git add`: only the S job\'s own paths are staged')
    elif not re.search(r'git add "TESTS/RUN_S-\$\{D\}\.md" LEDGER/run_log\.md', text):
        e.append('the staged paths are not exactly TESTS/RUN_S-${D}.md and LEDGER/run_log.md')
    g, p, c = text.find('routine_scope_guard.py HEAD'), text.find('git push'), text.find('git commit')
    if g < 0 or not (c < g < p):
        e.append('routine_scope_guard.py must run on the commit before the push (a token push starts no other workflow)')
    return e


def selftest():
    global MUTANT
    saved, MUTANT = MUTANT, None
    bad = []
    try:
        good = render('0 13 * * 1')
        if check(good):
            bad.append(f'the printed file was refused: {check(good)}')
        for name in ('add-all', 'subject-drift', 'model-call', 'wide-perms', 'guard-dropped', 'no-cron'):
            MUTANT = name
            planted = render('0 13 * * 1')
            MUTANT = None
            if not check(planted):
                bad.append(f'planted {name}: not refused')
        for label, t in (('offline', good.replace('--live', '--offline')), ('no dispatch', good.replace('  workflow_dispatch:\n', '')),
                         ('push before guard', good.replace('          python3 scripts/routine_scope_guard.py HEAD\n', '').replace('git push', 'python3 scripts/routine_scope_guard.py HEAD\n          git push'))):
            if label == 'push before guard':
                t = good.replace('          python3 scripts/routine_scope_guard.py HEAD\n          git push origin HEAD:main', '          git push origin HEAD:main\n          python3 scripts/routine_scope_guard.py HEAD')
            if not check(t):
                bad.append(f'planted {label}: not refused')
        for badcron in ('', '0 13 * *', 'every monday'):
            try:
                render(badcron)
                bad.append(f'cron {badcron!r} was printed')
            except ValueError:
                pass
        src = open(__file__, encoding='utf-8').read()
        if re.search(r"open\([^)]*['\"][wa]\+?['\"]", src) or ('write' + '_text') in src.replace("('write' + '_text')", ''):
            bad.append('this script writes a file: it must only print (13l (b))')
    finally:
        MUTANT = saved
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: s_workflow')
    return 1 if bad else 0


def main(argv):
    if '--selftest' in argv:
        return selftest()
    if '--check' in argv:
        try:
            text = open(argv[argv.index('--check') + 1], encoding='utf-8').read()
        except (OSError, IndexError) as ex:
            print(f'refused: unreadable ({type(ex).__name__})')
            return 1
        errs = check(text)
        for x in errs:
            print('refused: ' + x)
        print('the workflow file is sound' if not errs else f'{len(errs)} refusal(s)')
        return 1 if errs else 0
    if '--print' in argv and '--cron' in argv:
        try:
            sys.stdout.write(render(argv[argv.index('--cron') + 1]))
        except (ValueError, IndexError) as ex:
            print(f'error: {ex}')
            return 1
        return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
