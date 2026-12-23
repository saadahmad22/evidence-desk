#!/usr/bin/env python3
"""scripts/glossary_check.py: every project word an onboarding question uses has a GLOSSARY.md entry, each entry cites
the line it was taken from, and every question reaches the GLOSSARY link (DESIGN.md §6.3, OQ 17f (a)). Zero model tokens.

usage: glossary_check.py [--root DIR]     exit 0 all pass, 1 a check failed
       glossary_check.py --selftest       planted defects, each must be caught

THE QUESTIONS. Group 0's bullets (`- **...**`, between `## Group 0 ` and `## Group 0b`; it asks the timezone and the egress
allowlist before any numbered question), and every numbered item of `.claude/skills/onboard/SKILL.md` before `## Then`
(`N. **...**` or `Na. **...**`). A question's text is the WHOLE item, from its first line to the next item or heading.

THE TERMS (an explicit list, checked both ways; a word heuristic alone can always be extended by a reviewer):
  (1) every term in `scripts/glossary_terms.txt` has a GLOSSARY.md entry;
  (2) every STRUCTURAL token in a question is listed there or carries an entry: a backtick field name (letters, digits,
      `_`, `-`, an optional trailing `:`, with a `_` or a trailing `:`, or all upper case of 3+ letters; no `/` or `.`), a
      backtick ALL-CAPS label with spaces (`TOTAL VALUE`), a run-step id (`W1b`, `M4`, `D0`: one capital, one or two
      digits, an optional lower-case letter), an `N/A·CODE`, and `E-id`.
  Plain-English words the project uses in its own sense are curated in the list by hand.
A word has an entry when a GLOSSARY.md table row's first column, after dropping backticks, splitting on ` / ` and `,`,
and removing a parenthesis, holds it (case-insensitive, a plural `s` ignored).

THE CITES. Every GLOSSARY.md row's third column is `path:line` (relative to the template root; several separated by `; `):
the file must exist, the line must be in it, and EVERY part of the term must appear, as a whole word (a final `s` allowed
either way), within three lines of one of its cites (whitespace collapsed, so a term wrapped across lines still reads). So a wrong definition is checkable at its source, and a cite moved to an unrelated line is caught.

THE LINK: GLOSSARY.md is linked from README.md, and from SKILL.md's `**Manner.**` paragraph, which comes before every
question.
"""
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = '.claude/skills/onboard/SKILL.md'
TERMS = 'scripts/glossary_terms.txt'
ITEM = re.compile(r'^(\d+[a-z]?)\. \*\*')
BULLET0 = re.compile(r'^- \*\*')
HEAD = re.compile(r'^#{1,6} ')
IDENT = re.compile(r'^[A-Za-z0-9_-]+:?$')
CAPS = re.compile(r'^[A-Z][A-Z0-9 &_-]*[A-Z]:?$')
STEP = re.compile(r'(?<![\w/.·-])([A-Z]\d{1,2}[a-z]?)(?![\w-])')
NACODE = re.compile(r'N/A·[A-Z_]+')
NACODE_SPACED = re.compile(r'^N/A·[A-Z_]+(?: [A-Z_]+)*$')  # only a whole backtick span may hold a space
CITE = re.compile(r'^([\w./-]+):(\d+)$')


def questions(skill_text):
    """[(label, text)]: Group 0's bullets (labels 0.1, 0.2, ...), then each numbered item before `## Then`."""
    out, cur, group0, n0 = [], None, False, 0
    for ln in skill_text.splitlines():
        if ln.startswith('## Then'):
            break
        m = ITEM.match(ln)
        b = group0 and BULLET0.match(ln)
        if m or b or HEAD.match(ln):
            if cur:
                out.append((cur[0], ' '.join(cur[1])))
            cur = None
            if HEAD.match(ln):
                group0 = ln.startswith('## Group 0 ')
            elif m:
                cur = (m.group(1), [ln])
            else:
                n0 += 1
                cur = (f'0.{n0}', [ln])
        elif cur:
            cur[1].append(ln.strip())
    if cur:
        out.append((cur[0], ' '.join(cur[1])))
    return out


def structural(text):
    """The structural tokens (as written) of one question's text, by the rule in the docstring."""
    found = set()
    spans = re.findall(r'`([^`]+)`', text)
    for s in spans:
        if NACODE_SPACED.match(s):
            found.add(s)
            continue
        if IDENT.match(s) and (('_' in s) or s.endswith(':') or (s.isupper() and len(s) > 2)):
            found.add(s.rstrip(':'))
        elif ' ' in s and CAPS.match(s):
            found.add(s.rstrip(':'))
    found |= set(STEP.findall(text))
    found |= set(NACODE.findall(re.sub(r'`[^`]+`', ' ', text)))
    if re.search(r'\bE-ids?\b', text):
        found.add('E-id')
    return found


def read_terms(text):
    return {ln.strip().lower() for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith('#')}


def parts(cell):
    cell = re.sub(r'\([^)]*\)', '', cell).replace('`', '')
    return [p.strip().rstrip(':') for p in re.split(r' / |,', cell) if p.strip().rstrip(':')]


def rows(gl_text):
    """[(line_no, term_cell, cite_cell or None)] for each GLOSSARY.md table row."""
    out = []
    for i, ln in enumerate(gl_text.splitlines(), 1):
        if not ln.startswith('|') or ln.startswith('|---') or ln.startswith('| Term'):
            continue
        cells = ln.split('|')
        out.append((i, cells[1], cells[3].strip() if len(cells) > 4 else None))
    return out


def entries(gl_text):
    return {p.lower() for _, cell, _ in rows(gl_text) for p in parts(cell)}


def has(have, w):
    w = w.lower()
    return w in have or (w.endswith('s') and w[:-1] in have) or (w + 's') in have


def word_in(k, text):
    """True when term k (or k less a final s, or k plus s) stands in text as a whole word, not inside a longer one."""
    forms = {k} | ({k[:-1]} if k.endswith('s') else set()) | {k + 's'}
    return any(f and re.search(rf'(?<![\w]){re.escape(f)}(?![\w])', text) for f in forms)


def check_cites(root, gl_text):
    problems = []
    cache = {}
    for ln, cell, cite in rows(gl_text):
        term = cell.strip()
        if not cite:
            problems.append(f'GLOSSARY.md:{ln} {term}: no source cite (third column, path:line)')
            continue
        keys = [p.lower() for p in parts(cell)]
        found = {k: False for k in keys}
        bad = False
        for c in cite.split(';'):
            m = CITE.match(c.strip())
            if not m or '..' in m.group(1) or m.group(1).startswith('/'):
                problems.append(f'GLOSSARY.md:{ln} {term}: cite "{c.strip()}" is not path:line')
                bad = True
                continue
            f = root / m.group(1)
            if f not in cache:
                cache[f] = f.read_text().splitlines() if f.is_file() else None
            lines, n = cache[f], int(m.group(2))
            if lines is None:
                problems.append(f'GLOSSARY.md:{ln} {term}: cited file {m.group(1)} does not exist')
                bad = True
                continue
            if not 1 <= n <= len(lines):
                problems.append(f'GLOSSARY.md:{ln} {term}: cited line {n} is past the end of {m.group(1)}')
                bad = True
                continue
            near = re.sub(r'\s+', ' ', ' '.join(lines[max(0, n - 4):n + 3]).lower().replace('`', ''))
            for k in keys:
                found[k] = found[k] or word_in(k, near)
        if not bad:
            for k, hit in found.items():
                if not hit:
                    problems.append(f'GLOSSARY.md:{ln} {term}: no cited line has the term "{k}" within three lines')
    return problems


def check(root):
    root = Path(root)
    problems = []
    try:
        skill = (root / SKILL).read_text()
        gl = (root / 'GLOSSARY.md').read_text()
        listed = read_terms((root / TERMS).read_text())
    except OSError as e:
        return [f'unreadable: {e}']
    qs = questions(skill)
    g0 = sum(lab.startswith('0.') for lab, _ in qs) >= 2
    if len(qs) < 30 or not g0:
        problems.append(f'{len(qs)} questions found in {SKILL} (Group 0 read, two or more bullets: {g0}): the extraction rule broke')
    have = entries(gl)
    for t in sorted(listed):
        if not has(have, t):
            problems.append(f'no GLOSSARY.md entry for listed term "{t}"')
    used = {}
    for lab, txt in qs:
        for w in structural(txt):
            used.setdefault(w, []).append(lab)
    for w, labs in sorted(used.items()):
        if not has(listed, w) and not has(have, w):
            problems.append(f'structural token "{w}" (q.{", q.".join(labs[:4])}) is neither in {TERMS} nor in GLOSSARY.md')
        elif not has(have, w):
            problems.append(f'no GLOSSARY.md entry for "{w}" (q.{", q.".join(labs[:4])})')
    problems += check_cites(root, gl)
    readme = (root / 'README.md').read_text() if (root / 'README.md').is_file() else ''
    if not re.search(r'\]\((?:\./)?GLOSSARY\.md\)', readme):
        problems.append('README.md does not link GLOSSARY.md')
    m = re.search(r'\*\*Manner\.\*\*.*?(?=\n\s*\n)', skill, re.S)
    if not m or not re.search(r'\]\((?:\.\./){3}GLOSSARY\.md\)', m.group(0)):
        problems.append('SKILL.md\'s Manner paragraph does not link GLOSSARY.md (../../../GLOSSARY.md)')
    elif m.end() > skill.find('## Group 0 '):
        problems.append('the Manner paragraph comes after the first question')
    return problems


def selftest():
    import shutil
    tmp = Path(tempfile.mkdtemp())
    ok = total = 0
    try:
        def fresh(name):
            d = tmp / name
            shutil.copytree(ROOT, d, ignore=shutil.ignore_patterns('.git', 'runs', 'TESTS', 'research', 'DIGEST'))
            return d

        base = fresh('base')
        p = check(base)
        print(f"  {'ok    ' if not p else 'FAILED'} the shipped tree passes" + (f': {p[:3]}' if p else ''))
        ok += not p
        total += 1

        def mutant(name, what, edit, want):
            nonlocal ok, total
            d = fresh(name)
            edit(d)
            probs = check(d)
            hit = any(want in x for x in probs)
            total += 1
            ok += hit
            print(f"  {'CAUGHT' if hit else 'MISSED'} {name}: {what}" + ('' if hit else f' -> {probs[:2]}'))

        def drop_entry(term):
            def f(d):
                g = d / 'GLOSSARY.md'
                old = g.read_text().splitlines(True)
                keep = [x for x in old if not re.match(rf'\|\s*`?{re.escape(term)}`?\s*\|', x)]
                assert len(keep) < len(old), term
                g.write_text(''.join(keep))
            return f

        def sub(rel, a, b):
            def f(d):
                t = (d / rel).read_text()
                assert a in t, (rel, a)
                (d / rel).write_text(t.replace(a, b, 1))
            return f

        def recite(term, new):
            def f(d):
                g = d / 'GLOSSARY.md'
                out, hit = [], False
                for x in g.read_text().splitlines(True):
                    if re.match(rf'\|\s*`?{re.escape(term)}`?\s*\|', x):
                        c = x.split('|')
                        c[3] = f' {new} ' if new is not None else ' '
                        x, hit = '|'.join(c), True
                    out.append(x)
                assert hit, term
                g.write_text(''.join(out))
            return f

        mutant('listed-entry-deleted', 'the entry for a listed term is deleted (sandbox)', drop_entry('sandbox'),
               'listed term "sandbox"')
        mutant('identifier-entry-deleted', 'the entry for a backtick field name is deleted (SEC_USER_AGENT, q.30b)',
               drop_entry('SEC_USER_AGENT'), '"SEC_USER_AGENT"')
        mutant('new-identifier', 'a question gains a backtick identifier neither listed nor defined',
               sub(SKILL, '**A short desk name**', '**A short desk name (`ZZ_QUUX`)**'), '"ZZ_QUUX"')
        mutant('new-caps-label', 'a question gains an ALL-CAPS label with a space',
               sub(SKILL, '**A short desk name**', '**A short desk name (`ZZ QUUX:`)**'), '"ZZ QUUX"')
        mutant('new-step-id', 'a question gains a run-step id', sub(SKILL, '**A short desk name**',
               '**A short desk name (step Z9b)**'), '"Z9b"')
        mutant('new-na-code', 'a question gains an N/A code', sub(SKILL, '**A short desk name**',
               '**A short desk name (`N/A·ZZQUUX`)**'), '"N/A·ZZQUUX"')
        def plant_then(rel, text, then):
            def f(d):
                (d / rel).write_text(text)
                then(d)
            return f

        mutant('cite-substring', 'an entry is anchored only by its term inside a longer word (row 11 b)',
               plant_then('ZZ_sub.md', 'the sandboxing step\n', recite('sandbox', 'ZZ_sub.md:1')),
               'term "sandbox" within three lines')
        mutant('cite-one-term-of-row', 'one term of a two-term row has no cite near it (row 11 b)',
               recite('certified fund / certified', '.claude/skills/onboard/SKILL.md:249'),
               'term "certified fund" within three lines')
        mutant('na-code-with-space', 'a question gains an undefined N/A code whose first word is defined (row 11 c)',
               sub(SKILL, '**A short desk name**', '**A short desk name (`N/A·NOTFOUND ZZQUUX`)**'), '"N/A·NOTFOUND ZZQUUX"')
        d = fresh('na-code-defined-with-space')
        sub(SKILL, '**A short desk name**', '**A short desk name (`N/A·NOT SOURCED`)**')(d)
        p = check(d)
        total += 1
        ok += not p
        print(f"  {'ok    ' if not p else 'FAILED'} a question using the defined `N/A·NOT SOURCED` passes" + (f': {p[:2]}' if p else ''))
        mutant('group0-token', 'a Group 0 bullet gains an identifier (Group 0 must be read)',
               sub(SKILL, '- **Fix TODAY once.**', '- **Fix TODAY once (`ZZ_ZERO`).**'), '"ZZ_ZERO" (q.0.1')
        mutant('wrapped-bold', 'a question whose bold lead wraps onto the next line still has its words read',
               sub(SKILL, '**A short desk name**', '**A short\n    desk name (`ZZ_QUUX`)**'), '"ZZ_QUUX"')
        mutant('cite-dropped', 'an entry loses its source cite', recite('sandbox', None), 'sandbox: no source cite')
        mutant('cite-wrong-line', 'an entry cites a line nowhere near its term', recite('sandbox', 'LICENSE:1'),
               'sandbox: no cited line has the term')
        mutant('cite-file-missing', 'an entry cites a file that does not exist', recite('sandbox', 'ZZ/none.md:3'),
               'sandbox: cited file ZZ/none.md does not exist')
        mutant('cite-past-end', 'an entry cites a line past the end of its file', recite('sandbox', 'LICENSE:999999'),
               'sandbox: cited line 999999 is past the end')
        mutant('cite-absolute', 'an entry cites an absolute path outside the template', recite('sandbox', '/etc/hosts:1'),
               'sandbox: cite "/etc/hosts:1" is not path:line')
        mutant('readme-link-gone', 'README.md loses its GLOSSARY link',
               sub('README.md', '(GLOSSARY.md)', '(SETUP.md)'), 'README.md does not link')
        mutant('manner-link-gone', 'the Manner paragraph loses its GLOSSARY link',
               sub(SKILL, '](../../../GLOSSARY.md)', ']()'), 'Manner paragraph does not link')
        mutant('group0-unread', 'the Group 0 heading is renamed so its bullets are not read',
               sub(SKILL, '## Group 0 ', '## Grp 0 '), 'Group 0 read, two or more bullets: False')
        d = fresh('path-ok')
        sub(SKILL, '**A short desk name**', '**A short desk name (`INPUTS/zz.md`)**')(d)
        good = not check(d)
        print(f"  {'ok    ' if good else 'FAILED'} a file path in backticks is not a project word")
        ok += good
        total += 1
        print(f'glossary_check selftest: {ok}/{total}')
        return 0 if ok == total else 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main(argv):
    if '--selftest' in argv:
        return selftest()
    root = argv[argv.index('--root') + 1] if '--root' in argv else ROOT
    p = check(root)
    for x in p[:60]:
        print('FAIL', x)
    print(f'glossary_check: {"FAIL" if p else "ok"} ({len(p)} problems)')
    return 1 if p else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
