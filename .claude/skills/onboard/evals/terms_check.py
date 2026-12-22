#!/usr/bin/env python3
"""evals/terms_check.py: the jargon check, `terms_glossed` (DESIGN.md §6.3, §8.3 step 5c; OQ 17). Zero model tokens.

usage: terms_check.py [--root DIR] [--skill FILE]   exit 0 every check passes, 1 a check failed
       terms_check.py --selftest                    planted defects, each must be caught

THE LIST: `evals/JARGON.txt`, one project word per line (a '#' line is a comment). It seeds from what a cold read found a
newcomer is not told (design/onboarding-eval.md §1); the live newcomer arm adds the words it finds missed.
THE FILES: USER_FACING below. Every file a newcomer reads before or while setting up. The list is part of the check: a
file leaves it only by a change this check's selftest pins (`user_facing_list_pinned`), never to make a run pass.
THE RULES (one statement each; the selftest plants one defect per rule):
  1. every JARGON term has a `GLOSSARY.md` entry (first-column match, as glossary_check.py reads it), and the entry's
     sentence is at most two sentences;
  2. in the onboarding skill's SKILL.md, every JARGON term in an operator-facing line of a question (its bold spans and
     its `*Why:*` text; the item is read whole, as glossary_check.py reads it) is glossed IN THAT ITEM: the term followed by
     `(` and a definition (never `:` or a dash), or a link to GLOSSARY.md in the item;
  3. in a prose file (README.md, SETUP.md, CONTRIBUTING.md), the first paragraph that uses a JARGON term (outside fenced
     code) glosses it the same way, or the file has linked GLOSSARY.md before that paragraph.
A file that does not exist is a failure, never a skip (fail closed).
"""
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]                      # public/ (evals -> onboard -> skills -> .claude -> public)
SKILL = '.claude/skills/onboard/SKILL.md'
JARGON = '.claude/skills/onboard/evals/JARGON.txt'
PROSE = ['README.md', 'SETUP.md', 'CONTRIBUTING.md']
USER_FACING = PROSE + [SKILL]
LINK = re.compile(r'GLOSSARY\.md')


def _gc(root):
    sys.path.insert(0, str(Path(root) / 'scripts'))
    import importlib
    import glossary_check
    return importlib.reload(glossary_check)


def _base(t):
    """The singular stem of a term, so a plural entry ("routines") also finds its singular and the reverse."""
    return t[:-1] if t.lower().endswith('s') and len(t) > 3 else t


def term_re(t):
    return re.compile(rf'(?<![\w-]){re.escape(_base(t))}s?(?![\w-])', re.I)


def glossed(term, text):
    """A real gloss only: the term followed by a parenthesis that explains it, or a GLOSSARY.md link in the item.
    Never a `:` (a backtick field name such as `BENCHMARKS:` is not a definition) and never a bare dash."""
    return bool(re.search(rf'(?<![\w-]){re.escape(_base(term))}s?[*`]*\s*\(', text, re.I)) or bool(LINK.search(text))


def load_terms(root):
    p = Path(root) / JARGON
    if not p.is_file():
        return None
    return [l.strip() for l in p.read_text().splitlines() if l.strip() and not l.lstrip().startswith('#')]


def operator_facing(item_text):
    lead = ' '.join(re.findall(r'\*\*(.+?)\*\*', item_text))
    why = ' '.join(re.findall(r'\*Why:\*(.*)', item_text))
    return lead + ' ' + why


def gloss_sentences(cell):
    """Sentences in a glossary definition: a stop followed by a space and a capital; 'e.g.' and 'i.e.' do not end one."""
    c = re.sub(r'\b(e\.g|i\.e)\.', 'eg', cell.strip())
    return len([s for s in re.split(r'(?<=[.!?])\s+(?=[A-Z`])', c) if s.strip()])


def check(root, skill=None):
    root = Path(root)
    problems = []
    terms = load_terms(root)
    if not terms:
        return [f'{JARGON} missing or empty']
    gl = root / 'GLOSSARY.md'
    if not gl.is_file():
        return ['GLOSSARY.md missing']
    g = _gc(root)
    have = g.entries(gl.read_text())
    defs = {}
    for ln in gl.read_text().splitlines():
        if ln.startswith('|') and not ln.startswith('|---') and not ln.startswith('| Term'):
            cells = ln.split('|')
            for k in g.entries('| ' + cells[1] + ' | x |'):
                defs[k] = cells[2] if len(cells) > 2 else ''
    for t in terms:                                           # rule 1
        if not g.has(have, t.lower()):
            problems.append(f'rule 1: no GLOSSARY.md entry for "{t}"')
        else:
            d = defs.get(t.lower()) or defs.get(t.lower() + 's') or defs.get(t.lower().rstrip('s')) or ''
            if gloss_sentences(d) > 2:
                problems.append(f'rule 1: the GLOSSARY.md entry for "{t}" is over two sentences')
    skill_path = Path(skill) if skill else root / SKILL
    if not skill_path.is_file():
        problems.append(f'{skill_path} missing')
    else:                                                     # rule 2
        qs = g.questions(skill_path.read_text())
        if len(qs) < 30:
            problems.append(f'rule 2: only {len(qs)} questions found in the skill: the extraction broke')
        for lab, txt in qs:
            op = operator_facing(txt)
            for t in terms:
                if term_re(t).search(op) and not glossed(t, txt):
                    problems.append(f'rule 2: q.{lab} uses "{t}" with no gloss or GLOSSARY.md link in its item')
    for f in PROSE:                                           # rule 3
        p = root / f
        if not p.is_file():
            problems.append(f'{f} missing')
            continue
        text = re.sub(r'```.*?```', lambda m: '\n' * m.group(0).count('\n'), p.read_text(), flags=re.S)
        linked = False
        seen = set()
        for para in re.split(r'\n\s*\n', text):
            for t in terms:
                if t in seen or not term_re(t).search(para):
                    continue
                seen.add(t)
                if not (linked or glossed(t, para)):
                    problems.append(f'rule 3: {f} uses "{t}" before any gloss or GLOSSARY.md link')
            if LINK.search(para):
                linked = True
    return problems


def user_facing_pinned(root):
    """The list is code, so the selftest pins it: it must hold README, SETUP, CONTRIBUTING and the onboarding SKILL.md."""
    return sorted(USER_FACING) == sorted(['README.md', 'SETUP.md', 'CONTRIBUTING.md', SKILL])


def selftest():
    tmp = Path(tempfile.mkdtemp())
    ok = total = 0
    try:
        def fresh(name):
            d = tmp / name
            d.mkdir()
            for f in USER_FACING + ['GLOSSARY.md', JARGON, 'scripts/glossary_check.py']:
                (d / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy(ROOT / f, d / f)
            return d

        def report(name, good):
            nonlocal ok, total
            total += 1
            ok += bool(good)
            print(f"  {'ok    ' if good else 'FAILED'} {name}")

        base = fresh('base')
        p = check(base)
        report('the shipped tree passes' + (f': {p[:3]}' if p else ''), not p)
        report('user_facing_list_pinned', user_facing_pinned(base))
        report('glossed: a `TERM:` field name is no gloss', not glossed('benchmarks', 'the `BENCHMARKS:` line'))
        report('glossed: a bare dash is no gloss', not glossed('benchmarks', 'benchmarks — which ones?'))
        report('glossed: a parenthesis is a gloss', glossed('benchmarks', 'benchmarks (the indexes you compare to)'))
        report('term_re: a plural entry finds its singular', bool(term_re('routines').search('the routine prompts')))

        def plant(name, edit, want):
            d = fresh(name)
            edit(d)
            p = check(d)
            report(f'planted {name} caught ({want})', any(want in x for x in p))

        def sub(path, old, new, count=1):
            def f(d):
                t = (d / path).read_text()
                if old not in t:
                    raise SystemExit(f'selftest target not found in {path}: {old[:50]}')
                (d / path).write_text(t.replace(old, new, count))
            return f

        plant('undefined-term (q.3 in project words, no gloss)',
              sub(SKILL, '3. **Which brokers / accounts, and roughly how many positions?**',
                  '3. **Which brokers hold your sleeve, and what is its denominator?**'), 'rule 2: q.3 uses "sleeve"')
        plant('term-next-to-field-name (q.3, no gloss)',
              sub(SKILL, '3. **Which brokers / accounts, and roughly how many positions?**',
                  '3. **Which brokers hold your sleeve `SLEEVE:`?**'), 'rule 2: q.3 uses "sleeve"')
        plant('jargon-term-without-entry',
              lambda d: (d / JARGON).write_text((d / JARGON).read_text() + 'zeta-widget\n'), 'rule 1: no GLOSSARY.md entry for "zeta-widget"')
        plant('entry-over-two-sentences',
              sub('GLOSSARY.md', '| horizon |', '| horizon | One. Two. Three. | x |\n| horizonx |'), 'over two sentences') if False else None

        def long_entry(d):
            t = (d / 'GLOSSARY.md').read_text()
            t = re.sub(r'^\| sleeve \| .*$', '| sleeve | One thing. A second thing. A third thing. |', t, flags=re.M)
            (d / 'GLOSSARY.md').write_text(t)
        plant('long-glossary-entry', long_entry, 'rule 1: the GLOSSARY.md entry for "sleeve" is over two sentences')

        def unlink_readme(d):
            t = (d / 'README.md').read_text()
            t = re.sub(r'GLOSSARY\.md', 'GLOSS.md', t)
            (d / 'README.md').write_text(t)
        plant('prose-file-without-link', unlink_readme, 'rule 3: README.md uses')
        plant('missing-jargon-file', lambda d: (d / JARGON).unlink(), 'JARGON.txt missing')
        plant('missing-user-facing-file', lambda d: (d / 'SETUP.md').unlink(), 'SETUP.md missing')
        mut_ok = True
        try:                                                  # the pin catches a shrunk list
            saved = list(USER_FACING)
            USER_FACING.remove('SETUP.md')
            mut_ok = not user_facing_pinned(base)
        finally:
            USER_FACING[:] = saved
        report('shrunk user-facing list caught by the pin', mut_ok)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f'terms_check selftest: {ok}/{total} passed')
    return 0 if ok == total else 1


def main(argv):
    if '--selftest' in argv:
        return selftest()
    root = argv[argv.index('--root') + 1] if '--root' in argv else ROOT
    skill = argv[argv.index('--skill') + 1] if '--skill' in argv else None
    p = check(root, skill)
    for x in p:
        print('FAIL', x)
    print(f'terms_check: {"FAIL" if p else "ok"} ({len(p)} problems)')
    return 1 if p else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
