#!/usr/bin/env python3
"""scripts/agent_commands_check.py: no command this project hands to an agent holds NAME=value. No model, no network.

usage: agent_commands_check.py [--root DIR]     exit 0 none found, 1 each one listed as file:line
       agent_commands_check.py --write          the list of shipped pages, scripts/agent_commands_pages.txt, made again
       agent_commands_check.py --selftest [--mutant NAME]

WHY. Claude Code stops such a command and asks a person to approve it; an agent working alone cannot run it, and says so or gives up.
Probed 2026-12-27 (Haiku, Bash in the sandbox and allowed there): stopped are `NAME=1 cmd`, `cmd x=5%` (either case, quotes or not),
`cmd -f x=y`, `cmd -c a.b=c`, `export NAME=...`, `R="$(cmd)"`. Not stopped: `cmd x:5%`, `cmd --option=x`, `cmd --field=x=y`.
With an allow rule for the script itself, only the first form was stopped.
So: an option or a colon in place of NAME=value.

WHERE. In your own copy: only the pages on that list, which the project ships, so nothing you or a run writes is read. In the project's
own tree (it holds .MIRROR_OF, which is never published): every tracked file, and a list that is out of date fails.
WHAT IS READ. Every tracked .md: fenced blocks, and `spans` that start with a command, an option or NAME=value and a command. Every
tracked .py: its strings (help, usage, messages). Every tracked .sh: its comment lines. Not read: evals, fixtures, tests, saved runs, LESSONS.md (what happened
once), a .sh under .claude (its comments quote what it blocks) and this file (its cases are the fault).
WHAT MAY STAY. (1) A line the person types: the words around it must say so ("your own terminal", "type it yourself", "you type this
one"). (2) The Lane 2 override (OVERRIDE below): a person's, so being stopped for that person's yes is right. (3) A module README's
`Proof:` line: a copy of its manifest, run by module_check.py.
"""
import argparse
import ast
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = 'scripts/agent_commands_pages.txt'
OVERRIDE = 'LANE2' + '_OK'                        # in two parts: the Lane 2 hook reads any command that spells it, this file's text too
MUTANT = None                                     # --mutant: one planted fault, for the self-test
MUTANTS = ('prefix_ok', 'argument_ok', 'export_ok', 'assign_ok', 'fence_unread', 'strings_unread', 'comments_unread', 'by_hand_anywhere', 'own_files_read', 'stale_list_ok')
SKIP = re.compile(r'(^|/)(evals|fixtures|tests|conformance|skill-evals/tools)/|(^|/)(test_|selftest)[^/]*$|^TESTS/|^LESSONS\.md$|^\.claude/.*\.sh$|^scripts/agent_commands_check\.py$')
HEAD = r'(?:python3?|bash|sh|git|gh|claude|env|curl|node|(?:\./)?(?:scripts|modules|criteria)/\S+)'
VALUE = r'''=(?=[^\s=>~|)])'''
PREFIX = re.compile(r'(?<![\w$./-])[A-Za-z_]\w*' + VALUE + r'''(?:"[^"]*"|'[^']*'|[^\s"'])*\s+''' + HEAD + r'(?=\s|$)')
EXPORT = re.compile(r'(?<![\w-])export\s+[A-Za-z_]\w*=')
ASSIGN = re.compile(r'''(?:^|[;&|(]|\b(?:do|then)\b)\s*[A-Za-z_]\w*=["']?\$''')
ARG = re.compile(r'''(?<=\s)["'\[]*(?:<[\w-]+>|[A-Za-z_][\w.]*)\]?=(?=[^\s=])''')
OPTION = re.compile(r'''(?<![\w-])--?[a-z][a-z-]* ["'\[]*(?:<[\w-]+>|[A-Za-z_][\w.]*)\]?=(?=[^\s=])''')
STARTS = re.compile(r'^(?:\$ )?(?:' + HEAD + r'(?=\s|$)|--[a-z])')
BY_HAND = re.compile(r'your own terminal|(?:type|run) (?:it|this one|the `export` line) yourself|you type (?:this one|yourself)', re.I)


def faults(cmd, whole=False):
    """The NAME=value words of one command line. `whole`: the text is a command from its first word (a fence, a span)."""
    cmd = re.sub(r'\b' + OVERRIDE + r'=1\b', OVERRIDE, cmd)
    code = re.sub(r'\s#\s.*$', '', cmd)
    out = []
    for name, pat, on in (('prefix_ok', PREFIX, True), ('export_ok', EXPORT, True), ('assign_ok', ASSIGN, whole),
                          ('argument_ok', OPTION, True), ('argument_ok', ARG, whole and STARTS.match(code.strip()))):
        if on and MUTANT != name:
            out += [m.group(0).strip() for m in pat.finditer(code)]
    return out


def md_commands(text):
    """(line, command) for each fenced line and each inline span that is a command."""
    fence, prose = False, []
    for n, line in enumerate(text.split('\n'), 1):
        if line.lstrip().startswith('```'):
            fence = not fence
            prose.append('')
        elif fence:
            prose.append('')
            if MUTANT != 'fence_unread':
                yield n, line
        else:
            prose.append(line)
    body = '\n'.join(prose)
    for para in re.finditer(r'(?:[^\n]+\n?)+', body):               # a span never crosses an empty line
        for m in re.finditer(r'`([^`]+)`', para.group(0)):
            s = ' '.join(m.group(1).split())
            if STARTS.match(s) or PREFIX.match(s) or EXPORT.match(s):
                yield body.count('\n', 0, para.start() + m.start()) + 1, s


def found(path, text):
    """[(line, words)] in one file, those a person types left out."""
    lines, hits = text.split('\n'), []
    if path.endswith('.md'):
        hits = [(n, f) for n, c in md_commands(text) if 'Proof: `' not in lines[n - 1] for f in faults(c, whole=True)]
    elif path.endswith('.py') and MUTANT != 'strings_unread':
        for node in ast.walk(ast.parse(text)):
            if isinstance(node, ast.keyword) and node.arg == 'metavar' and '=' in str(getattr(node.value, 'value', '')):
                hits.append((node.value.lineno, node.value.value))
            if isinstance(node, ast.Constant) and isinstance(node.value, str):
                hits += [(node.lineno + k, f) for k, l in enumerate(node.value.split('\n')) for f in faults(l)]
    elif path.endswith('.sh') and MUTANT != 'comments_unread':
        hits = [(n, f) for n, l in enumerate(lines, 1) if l.lstrip().startswith('#') for f in faults(l)]
    near = lambda n: ' '.join(' '.join(lines[max(0, n - 4):n + 7]).split())
    return sorted({(n, f) for n, f in hits if MUTANT != 'by_hand_anywhere' and not BY_HAND.search(near(n))})


def pages(root, names):
    """The .md files among `names` that hold a command. Generated set pages and dated source pages instruct nobody: only the
    project's tree reads them."""
    return sorted(f for f in names if f.endswith('.md') and not re.match(r'criteria/sets/|REFERENCE/.*_\d{4}-\d\d-\d\d\.md$', f) and any(True for _ in md_commands((root / f).read_text(encoding='utf-8'))))


def check(root):
    files = subprocess.run(['git', '-C', str(root), 'ls-files', '-z', '--', '*.md', '*.py', '*.sh'], capture_output=True, text=True, check=True).stdout
    names = [f for f in files.split('\0') if f and not SKIP.search(f) and (root / f).is_file()]
    listed = (root / PAGES).read_text(encoding='utf-8').split() if (root / PAGES).is_file() else []
    stale = []
    if (root / '.MIRROR_OF').is_file():
        if listed != pages(root, names) and MUTANT != 'stale_list_ok':
            stale = [f'{PAGES}: out of date: run agent_commands_check.py --write']
    elif MUTANT != 'own_files_read':
        names = [f for f in names if f in set(listed)]
    if not names:
        raise SystemExit(f'agent_commands_check: no page to read under {root}: nothing was read')
    return len(names), stale + [f'{f}:{n}: {w}' for f in names for n, w in found(f, (root / f).read_text(encoding='utf-8'))]


def selftest():
    res = []
    bad = {
        'a variable in front (span)': ('a.md', 'With no login run `NO_LOGIN=1 bash scripts/x.sh` first.'),
        'a span over two lines': ('a.md', 'With no login run `NO_LOGIN=1 bash\nscripts/x.sh` first.'),
        'a variable in front (fence)': ('a.md', '```\nNO_LOGIN=1 python3 scripts/x.py\n```'),
        'a quoted value with a space': ('a.md', '```\nUNTIL="2026-01-01 10:00" scripts/x.sh a\n```'),
        'an argument, lower case': ('a.md', 'Write `python3 scripts/x.py --set s --change sales=5%`.'),
        'an argument with a placeholder': ('a.md', 'One `--limit <activity>=<answer>` each.'),
        'an option alone': ('a.md', 'A changed default: `--rule max_age_days=60`.'),
        'a short option': ('a.md', 'Send `gh workflow run x.yml -f test=true`.'),
        'a plain argument': ('a.md', '```\npython3 scripts/x.py AAA=12.34\n```'),
        'an export nobody is told to type': ('a.md', '```\nexport CONTACT="a b"\n```'),
        'an assignment': ('a.md', '```\nR="$(git remote get-url origin)"\n```'),
        'a usage line': ('a.py', '"""usage: x.py --price AAA=12.34 [--out DIR]"""'),
        'a message': ('a.py', 'print("give --change ACTIVITY=ANSWER")'),
        'a metavar': ('a.py', "ap.add_argument('--price', metavar='TICKER=PX')"),
        'a comment in a script': ('a.sh', '#!/bin/sh\n# run: NO_LOGIN=1 bash scripts/x.sh\n'),
    }
    good = {
        'a colon': ('a.md', 'Write `python3 scripts/x.py --change sales:5% --price AAA:12.34`.'),
        'an option joined to its value': ('a.md', 'Send `gh workflow run x.yml --raw-field=test=true`.'),
        'a line the person types': ('a.md', 'In your own terminal:\n```\nexport CONTACT="a b"\npython3 scripts/x.py\n```'),
        'the same, said beside it': ('a.md', '```\nexport CONTACT="a b"     # you type this one, before you start an agent\n```'),
        "a person's override": ('a.md', f'Then `{OVERRIDE}=1 git push origin main`.'),
        'a setting that is only named': ('a.md', 'It sets `CHILD_SESSION=1` and `spend: run=<n>`.'),
        'a comparison in code': ('a.md', '`python3 -c "assert 1 == 1"`'),
        'code, not text': ('a.py', 'price = 3\nrun(env=dict(A=1))\n'),
        'code in a script': ('a.sh', '#!/bin/sh\nNO_LOGIN=1 bash scripts/x.sh\n'),
    }
    for want, cases in ((True, bad), (False, good)):
        for what, (path, text) in cases.items():
            ok = bool(found(path, text)) == want
            res.append(ok)
            print(f"  {'ok ' if ok else 'BAD'} {'found' if want else 'left alone'}: {what}")
    bad_line, fine = 'Run `python3 scripts/x.py --change sales=5%`.\n', 'Run `python3 scripts/x.py`.\n'
    own = {'LEDGER/note.md': bad_line, 'mine.md': bad_line, 'modules/mine/README.md': bad_line, 'scripts/mine.py': f'"""{bad_line}"""\n'}
    for what, files, want in (
            ("the project's tree: a page is read, its evals are not", {'.MIRROR_OF': '', PAGES: 'a.md\n', 'a.md': bad_line, 'evals/b.md': bad_line}, ['a.md']),
            ("the project's tree: a page that is not on the list", {'.MIRROR_OF': '', PAGES: 'a.md\n', 'a.md': fine, 'b.md': fine}, [PAGES]),
            ("the project's tree, all in order", {'.MIRROR_OF': '', PAGES: 'a.md\n', 'a.md': fine}, []),
            ("a person's copy: their note, page, module and script are left alone", {PAGES: 'a.md\n', 'a.md': fine, **own}, []),
            ("a person's copy: a shipped page they changed is still found", {PAGES: 'a.md\n', 'a.md': bad_line, **own}, ['a.md'])):
        with tempfile.TemporaryDirectory() as td:
            for f, text in files.items():
                (Path(td) / f).parent.mkdir(parents=True, exist_ok=True)
                (Path(td) / f).write_text(text)
            subprocess.run(['git', 'init', '-q', td], check=True)
            subprocess.run(['git', '-C', td, 'add', '-A'], check=True)
            ok = sorted({h.split(':')[0] for h in check(Path(td))[1]}) == want
            res.append(ok)
            print(f"  {'ok ' if ok else 'BAD'} {what}")
    print(f"selftest {'ok' if all(res) else 'FAIL'}: {sum(res)}/{len(res)}" + (f' (mutant {MUTANT})' if MUTANT else ''))
    return 0 if all(res) else 1


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--root', type=Path, default=ROOT)
    ap.add_argument('--write', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--mutant', choices=MUTANTS)
    a = ap.parse_args()
    if a.selftest:
        MUTANT = a.mutant
        sys.exit(selftest())
    if a.write:
        names = subprocess.run(['git', '-C', str(a.root), 'ls-files', '-z', '--', '*.md'], capture_output=True, text=True, check=True).stdout.split('\0')
        (a.root / PAGES).write_text('\n'.join(pages(a.root, [f for f in names if f and not SKIP.search(f) and (a.root / f).is_file()])) + '\n', encoding='utf-8')
    n, hits = check(a.root)
    print('\n'.join(hits + [f'{len(hits)} command(s) with NAME=value in {n} files' + (': write a colon or an option, or say that the person types it' if hits else '')]))
    sys.exit(1 if hits else 0)
