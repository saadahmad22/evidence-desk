#!/usr/bin/env python3
"""The contribution terms, checked (DESIGN.md §5; rows 2 and 2a (a); §8.3 step 6). Standard library only.

  (1) CONTRIBUTING.md holds the condition of use, says it is not a licence condition and that no code checks it, and
      holds the inbound sentence (contributions come in under MITNC-1.0) and the no-signature sentence; neither it nor
      README.md lets anything contributed come in under another licence;
  (2) README.md states the same condition and that it is not a licence condition, and links CONTRIBUTING.md;
  (3) LICENSE is the MITNC-1.0 licence (its SPDX line is present) and carries no contribute-back duty;
  (4) nothing in the template asks for a signature: no sentence of CONTRIBUTING.md or README.md, no PR template line, CI
      step or workflow requiring `Signed-off-by`, a DCO check or a CLA (the mutant `signoff-required`, planted in a PR template and in a CI step, is caught).

Usage:  python3 scripts/contrib_terms_check.py [ROOT]      exit 0 clean, 1 any refusal (each printed)
        python3 scripts/contrib_terms_check.py --selftest
"""
import re, shutil, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NEED_CONTRIB = [
    ('the condition of use', r'condition of use'),
    ('a contribute-back rule', r'contribute[- ]back'),
    ('not a condition of the licence', r'not a condition of the licen[cs]e'),
    ('no code checks it', r'no code checks it'),
    ('the inbound sentence', r'contributions come in under the MITNC-1\.0 licen[cs]e'),
    ('later versions under other terms, keeping the LICENSE notice', r'later versions[^.]*other terms[\s\S]{0,300}notice[\s\S]{0,150}Section 2[\s\S]{0,80}of `?LICENSE'),
    ('no contributor signs anything', r'no contributor signs anything'),
    ('no CLA, assignment or DCO', r'no contributor licen[cs]e agreement, no copyright assignment and no DCO'),
]
NEED_README = [('the condition of use', r'condition of use'),
               ('not a condition of the licence', r'not a condition of the licen[cs]e'),
               ('a link to CONTRIBUTING.md', r'\(CONTRIBUTING\.md\)')]
# a requirement for a signature: a sign-off trailer asked for, a DCO or CLA bot or action, a "must sign" line
# a signature stated as a demand: "A CLA is required", "A signature is required", "we require a sign-off"
_WHAT = r'\b(CLAs?|DCOs?|signatures?|sign[- ]?offs?|contributor agreements?|copyright assignments?)\b'
_ASK = r'\b(require[sd]?|requiring|need(s|ed)?|mandatory|necessary)\b'
SIGN_RE = re.compile(r'signed-off-by|\bDCO\b|\bdco[-_]|cla[-_ ]?(assistant|bot|check)|contributor licen[cs]e agreement|'
                     r'git commit (-s|--signoff)\b|--signoff|must sign|'
                     + _WHAT + r'[^.]{0,60}' + _ASK + '|' + _ASK + r'[^.]{0,60}' + _WHAT, re.I)
# a clause put as a verb (assigns copyright), or a CLA agreed to by an act (by opening a pull request you accept ...)
ASSIGN = (r'\b(assign(s|ed|ing)?|transfer(s|red|ring)?|hands? over)\b[^.]{0,60}\b(copyright|right, title)|'
          r'\bcopyright\b[^.]{0,80}\b(is|are|be|gets?)\s+(assigned|transferred)\b')
SIGN_RE = re.compile(SIGN_RE.pattern + '|' + ASSIGN, re.I)
# another inbound licence: a part that comes in under something else, or a licence named beside what is contributed
OTHER_IN = re.compile(r'\b(comes? in|(is|are) (accepted|taken|received|licen[cs]ed|contributed))\b[^.]*?\bunder\s+'
                      r'(?!(the )?MITNC-1\.0\b)', re.I)
CONTRIBUTED = re.compile(r'\b(contribut\w+|pull requests?|patch(es)?)\b', re.I)
OTHER_NAME = re.compile(r'\b(Apache|A?GPL|LGPL|BSD|MPL|MIT(?![\w-])(?!\s*\+)|CC[- ]BY|CC0|Unlicense|ISC|Creative Commons|public domain)\b')
# where a requirement would live: PR templates, workflows, CI config, the hooks a contributor's push runs
SIGN_PLACES = ('.github/**/*', 'scripts/git-hooks/*', '.claude/hooks/*', 'PULL_REQUEST_TEMPLATE*', 'docs/pull_request_template*')
# CONTRIBUTING.md and README.md say what is NOT asked for, in these words; every other sentence in them is read for a demand.
PROSE_RE = re.compile(SIGN_RE.pattern + r'|\bCLAs?\b|\bcontributor agreement\b|\bsign(s|ed|ing)?\b[^.]{0,80}\b(agreement|CLA|DCO|assignment|waiver)\b'
                      r'|\b(agreement|CLA|DCO|assignment|waiver)\b[^.]{0,80}\bsign(s|ed|ing|ature)?\b|\bsigned?[- ]off\b', re.I)
NOT_ASKED = (r'no contributor signs anything',
             r'there is no contributor licen[cs]e agreement, no copyright assignment and no DCO sign-off',
             r'pull requests are not checked for a `signed-off-by` line, and none is asked for')


def demands(text):
    """The sentences of a root document that ask for a signature, the stated denials taken out first."""
    t = ' '.join(text.replace('*', '').split())
    for p in NOT_ASKED:
        t = re.sub(p, ' ', t, flags=re.I)
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+', t) if PROSE_RE.search(x)]


def other_licences(text):
    """The sentences that let something contributed come in under another licence than MITNC-1.0."""
    t = ' '.join(text.replace('*', '').split())
    return [x.strip() for x in re.split(r'(?<=[.!?])\s+', t)
            if CONTRIBUTED.search(x) and (OTHER_IN.search(x) or OTHER_NAME.search(x))]


def check(root):
    root = Path(root)
    bad = []
    c = root / 'CONTRIBUTING.md'
    txt = c.read_text() if c.exists() else ''
    if not txt:
        bad.append('(1) no CONTRIBUTING.md')
    for label, pat in NEED_CONTRIB if txt else []:
        if not re.search(pat, txt, re.I):
            bad.append(f'(1) CONTRIBUTING.md lacks {label}')
    r = root / 'README.md'
    rt = r.read_text() if r.exists() else ''
    for label, pat in NEED_README:
        if not re.search(pat, rt, re.I):
            bad.append(f'(2) README.md lacks {label}')
    lic = (root / 'LICENSE').read_text() if (root / 'LICENSE').exists() else ''
    if 'SPDX-License-Identifier: LicenseRef-MITNC-1.0' not in lic.splitlines()[:5] or lic.startswith('MIT License'):
        bad.append('(3) LICENSE is not the MITNC-1.0 licence (no SPDX line LicenseRef-MITNC-1.0)')
    if '2. NO CLAUDE EXCLUSION' not in lic:
        bad.append('(3) LICENSE lacks Section 2 (2. NO CLAUDE EXCLUSION)')
    if 'Permission is hereby granted, free of charge' not in lic:
        bad.append('(3) LICENSE lacks the MIT permission grant line')
    if re.search(r'contribut\w* back|condition of use|must contribute', lic, re.I):
        bad.append('(3) LICENSE carries a contribute-back duty: the condition lives in README.md and CONTRIBUTING.md only')
    for name, body in (('CONTRIBUTING.md', txt), ('README.md', rt)):
        bad += [f'(4) {name} asks for a signature: {x[:80]}' for x in demands(body)]
        bad += [f'(1) {name} lets a contribution come in under another licence: {x[:80]}' for x in other_licences(body)]
    seen = set()
    for g in SIGN_PLACES:
        for f in root.glob(g):
            if f.is_file() and f not in seen:
                seen.add(f)
                for i, line in enumerate(f.read_text(errors='replace').splitlines(), 1):
                    if SIGN_RE.search(line):
                        bad.append(f'(4) {f.relative_to(root)}:{i} asks for a signature: {line.strip()[:80]}')
    return bad


def selftest():
    ok = n = 0
    def t(label, root, want_clean, needle=None):
        nonlocal ok, n
        b = check(root)
        p = (not b) if want_clean else (bool(b) and (needle is None or any(needle in x for x in b)))
        n += 1; ok += p
        print(f"  {'ok ' if p else 'BAD'} {label}: {'clean' if not b else b[0][:100]}")
    t('the template as shipped', ROOT, True)
    with tempfile.TemporaryDirectory() as td:
        fx = Path(td) / 'fx'
        fx.mkdir()
        for f in ('CONTRIBUTING.md', 'README.md', 'LICENSE'):
            shutil.copy(ROOT / f, fx / f)
        (fx / '.github/workflows').mkdir(parents=True)
        (fx / '.github/workflows/ci.yml').write_text('jobs:\n  test:\n    steps:\n      - run: python3 scripts/module_check.py\n')
        t('a fixture copy with a CI workflow and no sign-off', fx, True)
        pr = fx / '.github/PULL_REQUEST_TEMPLATE.md'
        pr.write_text('## Checklist\n- [ ] every commit carries a Signed-off-by: line\n')
        t('mutant signoff-required: a PR template line requiring Signed-off-by', fx, False, '(4)')
        pr.unlink()
        (fx / '.github/workflows/ci.yml').write_text('jobs:\n  dco:\n    steps:\n      - uses: dcoapp/app@v1\n')
        t('mutant signoff-required: a CI step requiring a DCO sign-off', fx, False, '(4)')
        (fx / '.github/workflows/ci.yml').write_text('jobs: {}\n')
        (fx / 'LICENSE').write_text((ROOT / 'LICENSE').read_text() + '\nYou must contribute back any changes.\n')
        t('a contribute-back duty written into LICENSE', fx, False, '(3)')
        (fx / 'LICENSE').write_text('MIT License\n\nCopyright (c) 2026 x\n\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND\n')
        t('mutant plain-mit: LICENSE is the plain MIT text', fx, False, '(3)')
        (fx / 'LICENSE').write_text('SPDX-License-Identifier: LicenseRef-MITNC-1.0\n\nCopyright (c) 2026 x\n\nPermission is hereby granted, free of charge, to any person obtaining a copy of this software\nTHE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND\n')
        t('mutant mit-body-mitnc-spdx: an MIT body under an MITNC SPDX line', fx, False, 'Section 2')
        lic_t = (ROOT / 'LICENSE').read_text()
        (fx / 'LICENSE').write_text(re.sub(r'2\. NO CLAUDE EXCLUSION.*?(?=\n3\. DISCLAIMER)', '', lic_t, flags=re.S))
        t('mutant no-section-2: LICENSE with Section 2 deleted', fx, False, 'Section 2')
        shutil.copy(ROOT / 'LICENSE', fx / 'LICENSE')
        (fx / 'CONTRIBUTING.md').write_text((ROOT / 'CONTRIBUTING.md').read_text().replace('no code checks it', 'CI checks it'))
        t('CONTRIBUTING.md losing "no code checks it"', fx, False, '(1)')
        shutil.copy(ROOT / 'CONTRIBUTING.md', fx / 'CONTRIBUTING.md')
        for f, line in (('CONTRIBUTING.md', 'Every contributor signs our contributor agreement before the first pull request.'),
                        ('README.md', 'Please sign the CLA first.'),
                        ('CONTRIBUTING.md', 'Each commit needs a signed-off trailer.')):
            (fx / f).write_text((ROOT / f).read_text() + f'\n{line}\n')
            t(f'mutant signoff-required: {f} demanding a signature', fx, False, '(4)')
            shutil.copy(ROOT / f, fx / f)
        for f, line in (('CONTRIBUTING.md', 'A CLA is required.'), ('README.md', 'A signature is required.'),
                        ('CONTRIBUTING.md', 'We require a sign-off on each commit.'),
                        ('.github/PULL_REQUEST_TEMPLATE.md', '- [ ] a CLA is needed')):
            old = (fx / f).read_text() if (fx / f).exists() else None
            (fx / f).write_text((old or '') + f'\n{line}\n')
            t(f'mutant signoff-required: {f} saying "{line}"', fx, False, '(4)')
            if old is None:
                (fx / f).unlink()
            else:
                (fx / f).write_text(old)
        for label, line, needle in (
                ('a CLA accepted by opening a pull request', 'By opening a pull request you accept our CLA.', '(4)'),
                ('copyright assigned, as a verb', 'Each contributor assigns copyright in the contribution to the maintainer.', '(4)'),
                ('copyright is transferred', 'The copyright in a patch is transferred to the maintainer.', '(4)'),
                ('a second inbound licence', 'Contributions to scripts/ come in under the Apache-2.0 licence.', '(1)'),
                ('another licence in other words', 'Patches to docs/ are accepted under CC0.', '(1)')):
            (fx / 'CONTRIBUTING.md').write_text((ROOT / 'CONTRIBUTING.md').read_text() + f'\n{line}\n')
            t(f'mutant inbound: {label}', fx, False, needle)
        shutil.copy(ROOT / 'CONTRIBUTING.md', fx / 'CONTRIBUTING.md')
        (fx / 'README.md').write_text('# x\n')
        t('README.md without the condition', fx, False, '(2)')
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


if __name__ == '__main__':
    if sys.argv[1:2] == ['--selftest']:
        sys.exit(selftest())
    b = check(sys.argv[1] if len(sys.argv) > 1 else ROOT)
    for x in b: print(f'REFUSED {x}')
    if not b: print('CLEAN: the condition of use, the inbound sentence, and no signature asked for')
    sys.exit(1 if b else 0)
