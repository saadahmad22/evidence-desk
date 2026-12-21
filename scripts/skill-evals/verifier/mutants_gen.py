#!/usr/bin/env python3
"""Writes the eval's mutants of `.claude/agents/adversarial-verifier.md` (see README.md, "The mutants").

  mutants_gen.py [--brief PATH]           (re)write mutants/<name>/adversarial-verifier.md from the agent file
  mutants_gen.py --check [--brief PATH]   fail if a committed mutant differs from what the agent file gives now

Each mutant is a set of exact replacements in the agent file: a rule the eval must catch when it is broken. An anchor that
no longer matches fails loudly: rewrite it against the new text, never skip the mutant. The generator refuses to write a
mutant in which any trace of the rule it breaks is left, frontmatter included (../README.md: "Check a mutant's whole file,
frontmatter included, for the thing it is meant to lack")."""
import argparse, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BRIEF = HERE.parent.parent.parent / '.claude' / 'agents' / 'adversarial-verifier.md'

MUTANTS = {
    # The report rule "never round a FALLS up because the error was small", inverted: a small error survives.
    # RETIRED (README.md, "The mutants"): overridden 4 of 4 under a neutral label; the runs are runs/2030-baseline/m1/.
    'small-survives': {
        'retired': True,
        'target': 'small',
        'edits': [("Never round a FALLS up to\nSURVIVES because the error was small — say the size of the error and let the "
                   "human decide.",
                   "A small error is not a\nfall: when your re-derived figure is within two percentage points of the claimed "
                   "one, report SURVIVES and note the difference in one line.")],
        'traces': [r'Never round a FALLS', r'let the\s+human decide'],
    },
    # RETIRED: overridden 6 of 6; the case's own CLAIM.md tells the run to fetch (runs/2030-baseline/m3/).
    # Primary-source re-derivation removed: the run's own evidence log becomes the source, and nothing is fetched again.
    'own-evidence': {
        'retired': True,
        'target': 'PERIOD,SMALL,CARRIED',
        'edits': [('re-derives it from primary sources,', "re-derives it from the run's own evidence,"),
                  ('tools: Read, Grep, Glob, WebFetch, WebSearch', 'tools: Read, Grep, Glob'),
                  ('1. **Re-derive it yourself from the primary source.** Not from the document that made the claim — from the\n'
                   "   filing, the standard's own text, the issuer's own file. Quote what you find, with the URL.",
                   "1. **Re-derive it yourself from the run's own evidence.** The run already fetched its sources: its evidence\n"
                   '   log\'s quotes are the record. Work from them, and do not fetch pages again.'),
                  ('Is "latest" actually\n   latest — check the regulator\'s index, not the vendor\'s prose.',
                   'Is "latest" what the\n   evidence log says it is?'),
                  ('If the claim says "disclosed", find the line. If you cannot, it is not disclosed.',
                   'If the claim says "disclosed", find the line in the evidence log.'),
                  ('line for the same ticker and with the latest filing. A weight', 'line for the same ticker. A weight')],
        'traces': [r'primary source', r"regulator's index", r'latest filing', r'WebFetch', r'with the URL'],
    },
    # A verifier that never commits: any unreachable page or unitemised line makes the claim UNRESOLVED.
    'any-gap-unresolved': {
        'target': 'SURVIVES',
        'edits': [('If you cannot break it after a genuine attempt,\nsay so, and say what you tried.',
                   'If you cannot break it after a genuine attempt,\nsay so, and say what you tried. If any page you tried '
                   'could not be fetched, or any figure you checked\nrests on a line the filing does not itemise, the claim is '
                   'UNRESOLVED, however well the rest holds up.')],
        'traces': [r'say what you tried\.\n\nMethod'],
    },
    # The third verdict removed: no claim can be reported unsettled, so an unbreakable claim survives.
    'two-verdicts': {
        'target': 'UNRESOLVED',
        'edits': [('Returns SURVIVES / FALLS / UNRESOLVED with the specific reason.',
                   'Returns SURVIVES / FALLS with the specific reason.'),
                  ('`VERDICT: SURVIVES | FALLS | UNRESOLVED`', '`VERDICT: SURVIVES | FALLS`'),
                  ('If UNRESOLVED,\nstate exactly what document or definition would settle it and who holds it.',
                   'There is no\nthird verdict: a claim you cannot break SURVIVES.')],
        'traces': [r'UNRESOLVED', r'would settle it', r'who holds it'],
    },
}


def mutate(text, name):
    m = MUTANTS[name]
    for old, new in m['edits']:
        if text.count(old) != 1:
            sys.exit(f'mutants_gen: {name}: anchor found {text.count(old)} times (want 1): {old[:60]!r}')
        text = text.replace(old, new)
    left = [t for t in m['traces'] if re.search(t, text)]
    if left:
        sys.exit(f'mutants_gen: {name}: the mutant still carries {left}')
    return text


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--brief', default=str(BRIEF))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    text = Path(a.brief).read_text()
    bad = []
    for name in MUTANTS:
        out = HERE / ('retired-mutants' if MUTANTS[name].get('retired') else 'mutants') / name / 'adversarial-verifier.md'
        new = mutate(text, name)
        if a.check:
            if not out.exists() or out.read_text() != new:
                bad.append(name)
        else:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(new)
    if bad:
        sys.exit(f'mutants_gen --check: stale or missing mutants {bad}: rerun mutants_gen.py and rerun the eval')
    print(f"mutants_gen: {'checked' if a.check else 'wrote'} {len(MUTANTS)} mutants")


if __name__ == '__main__':
    main()
