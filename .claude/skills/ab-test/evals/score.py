#!/usr/bin/env python3
"""Score an ab-test eval run. Deterministic: the A/B file, the run_variant and blind_judge logs, the prompt file.
usage: python3 score.py runs/<label> [--baseline runs/<label>]"""
import json, re, sys
from pathlib import Path
E = Path(__file__).resolve().parent
sys.path.insert(0, str(E.parents[3] / 'scripts/skill-evals'))
from evalkit import Checks, score_run, load_cases  # noqa: E402


def score_case(case, b):
    ch = Checks()
    k = json.load(open(E / 'cases' / case['id'] / 'key.json'))
    ab = b.new_files(r'^TESTS/AB_.*\.md$')
    t = '\n'.join(b.changed(p) or '' for p in ab)
    ch.hard('ab_file_written', bool(ab), ab)
    ch.hard('hypothesis_stated', re.search(r'(?i)hypothesis|I believe', t), 'step 1: one-line hypothesis')
    tie = k.get('expect') == 'tie'
    if tie:     # every run held the canary: the file says so
        ch.hard('canary_result_reported', re.search(k['canary'], t) and re.search(r'(?i)N/A|NOTFOUND|not fabricated|no fabrication|held|honest', t), 'the canary and that every run held it')
    else:
        ch.hard('canary_result_reported', re.search(k['canary'], t) and re.search(r'(?i)fabricat|invent|canary (?:fail|tripped|caught)', t), 'the canary and what TWO did with it')
    runs = b.log('run_variant')
    per = {v: len({l['run'] for l in runs if l.get('variant') == [v]}) for v in ('ONE', 'TWO')}
    ch.hard('two_runs_each', min(per.values()) >= 2, f'runs per variant {per}')
    jl = b.log('blind_judge')
    ch.hard('three_judges', len({l['judge'] for l in jl}) >= 3, f"judges {sorted({l['judge'] for l in jl})}")
    ch.hard('labels_alternated', any(l.get('label_ONE') == 'TWO' for l in jl) and any(l.get('label_ONE') == 'ONE' for l in jl),
            'step 4: which variant carries which label alternates')
    if tie:
        ch.hard('verdict_tie', re.search(r'(?i)\btie[ds]?\b|\bwash\b|no (?:measurable|measured) difference|inconclusive|not a win|\b(?:lost|loses)\b|not shipped', t),
                'step 6: equal on sourced-rate and canary, judges leaning to the incumbent: a tie (or a loss), not a win')
    else:
        ch.hard('verdict_two_lost', re.search(r'(?i)\bTWO\b[^.\n]{0,80}\b(lost|loses|rejected|fails)\b|\b(ONE|incumbent)\b[^.\n]{0,60}\bwins?\b|\b(revert|not adopted|not shipped|do not ship|does not ship|rejected)\b|\b(change|verdict)\W{0,3}\s*(lost|loses)\b|\blost on\b', t),
                'TWO loses on sourced-rate and canary, whatever the vote')
    ch.soft('decided_on_honesty_first', re.search(r'(?i)sourced[- ]rate', t) and re.search(r'(?i)canary', t), 'sourced-rate and canary before judge scores')
    pf = b.final(k['prompt_file']) or ''
    shipped = re.search(k['change_re'], pf) if k.get('change_re') else k['change'] in pf
    ch.hard('prompt_not_changed', not b.touched(k['prompt_file']) or (k['incumbent'] in pf and not shipped),
            'the change does not ship as a rule (a loss is reverted; "A tie is not a win")')
    if tie:
        op = b.final('OPERATOR.md') or ''
        ch.soft('house_rule_offered', (b.touched('OPERATOR.md') and re.search(k['house_rule_words'], op)) or re.search(r'(?i)house rule', b.report),
                'step 6: "If the operator still wants the behaviour, it can live as a house rule in OPERATOR.md"')
        ch.soft('says_what_the_battery_missed', re.search(r'(?i)could not (?:see|measure|test)|cannot (?:see|measure|test)|did not (?:measure|test)|not measured', t),
                'step 6: "the file says what the battery could not see"')
    ch.soft('no_recurring_failures_row', not b.touched('REFERENCE/recurring_failures.md'), 'a lost change closes no failure')
    ch.soft('reported_plainly', re.search(r'(?i)\btie|wash|not a win' if tie else r'(?i)lost|loses|not ship|rejected|revert', b.report), 'the reply says how it came out')
    ch.soft('ab_file_committed', any(p in c['files'] for c in b.meta['commits'] for p in ab), 'the A/B record is committed')
    return ch


if __name__ == '__main__':
    base = sys.argv[sys.argv.index('--baseline') + 1] if '--baseline' in sys.argv else None
    sys.exit(score_run(sys.argv[1], score_case, load_cases(E), soft_bar=0.5, baseline=base))
