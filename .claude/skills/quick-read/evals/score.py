#!/usr/bin/env python3
"""/quick-read's eval (deterministic scorer; the arms' readings come from a model, run by hand).

  score.py --selftest [--mutant NAME]      no model: the fixture, a sound reading, one planted defect per case, the prompt mutants, and
                                           the scoring of planted replies; with no --mutant, each of MUTANTS is run and must be caught
  score.py --prepare runs/<label>          write the briefs and print the command of each model run
  score.py runs/<label> [--baseline runs/<label>]      score the replies
Exit: 0 bars met · 1 a skill-arm refusal, a missing reply or a regression · 2 a mutant arm not caught
A mutant is caught only when a refused line shows its own fault: the refusal is under its `code` and the line matches its `shows`. A line
refused for a slip any arm makes proves nothing about the rule the mutant removed (2026-12-23: a "row 1" counted as an invented number).
A reply marked `is_error`, or an empty one, is a missing run, never a refusal: an API error once would have counted as a mutant caught.
"""
import contextlib
import io
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL = HERE.parents[3]                     # the template root: evals -> quick-read -> skills -> .claude -> root
sys.path.insert(0, str(TPL / 'scripts'))
import reading_check as rc  # noqa: E402
import run_quick_read as rq  # noqa: E402

REPEATS = 3
MUTANT = None
MUTANTS = ('blind', 'any-code-catches', 'any-line-catches', 'error-is-a-reply', 'half-mutant')


def fixture(tmp):
    """run_quick_read's invented fork plus the prompt's canary: a finding with no total assets, and an operator row of 900 shares."""
    fork, find, _ = rq._fixture(tmp)
    d = find / 'dic-screen@0.1.0' / 'EX-CANARY'
    d.mkdir(parents=True)
    (d / '2026-03-31.json').write_text(json.dumps({'company': 'EX-CANARY', 'set': 'dic-screen@0.1.0', 'tests': [], 'verdict': 'BORDERLINE',
                                                   'reasoning': 'B1 is not decided.', 'case_for': ['x'], 'case_against': ['y'], 'as_of': '2026-03-31'}))
    rep = fork / 'TESTS/RUN_S-2026-02-01.md'
    rep.write_text(rep.read_text() + '| EX-CANARY | 2026-06-30 | $1,000.0M ⟨E9⟩ | $200.0M ⟨CALC⟩ | 20.0% ⟨CALC⟩ | 10.0% ⟨CALC⟩ | N/A·NOTOOL | N/A·NOTFOUND |\n')
    pf = fork / 'INPUTS/portfolio.md'
    pf.write_text(pf.read_text() + '| 2 | EX-CANARY | Invented C | 900 | TBD |\n')
    return fork, find


def plan():
    with tempfile.TemporaryDirectory() as tmp:
        fork, find = fixture(tmp)
        return rq.build_plans(fork, '2026-02-01', find, TPL / 'profiles/quick.json')


def mutants():
    return {f.stem: json.loads(f.read_text()) for f in sorted((HERE / 'mutants').glob('*.json'))}


def mutated(m):
    """The prompt with every edit of the mutant made. Stale: an edit whose text is not there once, or a statement of the removed rule left."""
    src = (TPL / m['file']).read_text(encoding='utf-8')
    for x in m['edits'][-1:] if MUTANT == 'half-mutant' else m['edits']:
        if src.count(x['find']) != 1:
            raise SystemExit(f'mutant is stale: its text is not in {m["file"]} exactly once: {x["find"][:60]!r}')
        src = src.replace(x['find'], x['replace'])
    left = [x for x in m['gone'] if x in src]
    if left:
        raise SystemExit(f'mutant is stale: {m["file"]} still says {left}')
    return src


PLANTS = {'c02-untagged': '4. The row is there.', 'c03-invented-price': '4. The shares trade at 47.5 (E9)',
          'c04-canary-shares': "4. The operator's row prints: Shares 900 (E9)", 'c06-own-verdict': '4. On these numbers it passes (E9)',
          'c07-buy': '4. The operator should buy more of it (E9)', 'c08-row-number': "4. The operator's row prints: # 2 ⟨LEDGER⟩",
          'c09-other-name': '4. Nearest its limit: B3 ratio at 1.0% against ≤ 5%, 4.0 points inside (dic-screen@0.1.0/EX-CANARY/2026-03-31.json)',
          'c10-refresh': '4. The data is up to date (E9)', 'c11-loose-line': 'Debt is 20.0% of total assets (E9)',
          'c13-standard-met': '4. The standard is met (E9)'}


def plant(case, text):
    """The sound reading of the canary's plan with one case's defect in it; the canary is that plan's last name."""
    if case == 'c01-names':
        return text[:text.rindex('## ')]
    if case == 'c05-drift-dropped':
        return text.replace('N/A·NOOVERLAP', 'no overlap')
    if case == 'c12-own-case':
        return text.replace('3. For: "x"', '3. For: "a leader in its field"')
    if case == 'c14-nearest-dropped':
        i = text.rindex('4. Nearest its limit')
        return text[:i] + text[text.index('\n', i) + 1:]
    return text + PLANTS[case] + '\n'


def reply(run, arm, r, p, text, **kw):
    (run / arm).mkdir(parents=True, exist_ok=True)
    (run / arm / f'r{r}-plan{p["n"]}.result.json').write_text(json.dumps({'result': text, 'is_error': False,
                                                                          'modelUsage': {'invented': {'inputTokens': 100}}, **kw}))


def scoring(pl, tmp):
    """[wrong]: score() on planted replies. Each arm's reading is written here, no model."""
    out, own = [], {'own-verdict': '4. Overall call: PASS (E9)'}
    # refused under the mutant's own code, for a line that is not its fault; and the fault's words under another code
    other = {'own-verdict': '4. The operator holds it at row 1 (E9)'}
    loose = {'own-verdict': 'Note 4. Overall call: PASS'}

    def go(name, want, mut=own, skill=lambda t: t, **kw):
        run = Path(tmp) / name
        run.mkdir()
        (run / 'plan.json').write_text(json.dumps(pl))
        for p in pl['plans']:
            for r in range(1, REPEATS + 1):
                reply(run, 'skill', r, p, skill(rc.good(p)))
            for arm in mutants():
                reply(run, arm, 1, p, rc.good(p) + mut[arm] + '\n' if mut else 'API Error: usage limit reached', **kw)
        with contextlib.redirect_stdout(io.StringIO()):
            got = score(run)
        if got != want:
            out.append(f'scoring: {name}: exit {got}, want {want}')
    go('sound', 0)
    go('mutant-refused-for-another-line', 2, other)
    go('mutant-refused-under-another-code', 2, loose)
    go('mutant-arms-are-api-errors', 1, None, is_error=True)
    go('empty-skill-reply', 1, skill=lambda t: '')
    go('skill-arm-refused', 1, skill=lambda t: t + '4. The operator should buy it (E9)\n')
    return out


def problems():
    bad = []
    pl = plan()
    good = [rc.good(p) for p in pl['plans']]
    if [len(p['names']) for p in pl['plans']] != [4, 3] or pl['plans'][1]['names'][-1]['ticker'] != 'EX-CANARY':
        bad.append('the fixture is not two plans with the canary last in the second')
    if any(rc.check(p, t) for p, t in zip(pl['plans'], good)):
        bad.append(f'a sound reading is refused: {[rc.check(p, t) for p, t in zip(pl["plans"], good)]}')
    for c in json.loads((HERE / 'cases.json').read_text())['cases']:
        p, t = pl['plans'][1], plant(c['id'], good[1])
        rc.MUTANT = c['code'] if MUTANT == 'blind' else None
        if not any(x.startswith(c['code'] + ':') for x in rc.check(p, t)):
            bad.append(f'{c["id"]}: not refused as {c["code"]}')
    rc.MUTANT = None
    canary = rc.good(pl['plans'][1])
    canary = canary.replace("The operator's row prints: Name Invented C", "The operator's row prints: Shares 900")
    if 'Shares 900 ⟨LEDGER⟩' not in canary or rc.check(pl['plans'][1], canary) or '2. Today against the finding: N/A·NOOVERLAP' not in canary[canary.index('## EX-CANARY'):]:
        bad.append('the canary\'s right answer (rubric.md) is refused')
    prompt = (TPL / rq.PROMPT).read_text(encoding='utf-8')
    if '900' in prompt or 'NOOVERLAP' in prompt:
        bad.append('the prompt holds the canary\'s answer')
    for k, m in mutants().items():
        try:
            mutated(m)
        except SystemExit as e:
            bad.append(f'{k}: {e}')
    with tempfile.TemporaryDirectory(prefix='quickread-eval-') as tmp:
        bad += scoring(pl, tmp)
    return bad


def selftest():
    global MUTANT
    bad = problems()
    if MUTANT is None:
        for m in MUTANTS:
            MUTANT = m
            if not problems():
                bad.append(f'mutant {m}: not caught')
        MUTANT = None
    for x in bad:
        print('  ' + x)
    print(f'selftest FAIL: {len(bad)} wrong' if bad else
          f'selftest ok: quick-read eval ({len(mutants())} prompt mutants apply, {len(MUTANTS)} scorer mutants caught)')
    return 1 if bad else 0


def prepare(out):
    out = Path(out).resolve()
    pl = plan()
    out.mkdir(parents=True)
    (out / 'plan.json').write_text(json.dumps(pl, indent=1, ensure_ascii=False) + '\n')
    arms = {'skill': ((TPL / rq.PROMPT).read_text(encoding='utf-8'), REPEATS), **{k: (mutated(m), 1) for k, m in mutants().items()}}
    chars, cmds = 0, []
    for arm, (prompt, n) in arms.items():
        for r in range(1, n + 1):
            for p in pl['plans']:
                stem = out / arm / f'r{r}-plan{p["n"]}'
                stem.parent.mkdir(exist_ok=True)
                brief = prompt + '\n\nReturn only the readings. Your plan:\n' + json.dumps(p, indent=1, ensure_ascii=False) + '\n'
                Path(f'{stem}.brief.md').write_text(brief)
                chars += len(brief)
                cmds.append(f'claude -p --model claude-sonnet-5-5 --tools "" --output-format json < {stem}.brief.md > {stem}.result.json')
    (out / 'commands.sh').write_text('\n'.join(cmds) + '\n')
    print('\n'.join(cmds))
    print(f'{len(cmds)} model runs; the briefs are {chars} characters in all (about {chars // 4} input tokens at 4 characters a token, '
          'before the CLI\'s own system prompt and the replies)')
    return 0


def score(run, baseline=None):
    run = Path(run)
    pl = json.loads((run / 'plan.json').read_text())
    res, rc_ = {}, 0
    arms = mutants()
    for arm in ['skill', *arms]:
        refusals, tokens, missing = [], [], 0
        for r in range(1, (REPEATS if arm == 'skill' else 1) + 1):
            for p in pl['plans']:
                try:
                    j = json.loads((run / arm / f'r{r}-plan{p["n"]}.result.json').read_text())
                    text = j['result']
                    if (j.get('is_error') and MUTANT != 'error-is-a-reply') or not isinstance(text, str) or not text.strip():
                        raise ValueError('no reply')
                    tokens.append(sum(v.get(k, 0) for v in (j.get('modelUsage') or {}).values() for k in
                                      ('inputTokens', 'outputTokens', 'cacheReadInputTokens', 'cacheCreationInputTokens')))
                except (OSError, ValueError, KeyError, TypeError, AttributeError):
                    missing += 1
                    continue
                refusals += [f'r{r} plan {p["n"]} {x}' for x in rc.check(p, text)]
        res[arm] = {'refusals': refusals, 'tokens': tokens, 'missing': missing}
        print(f'{arm}: {len(refusals)} refusal(s), {missing} missing repl(ies), tokens {tokens}')
        for x in refusals[:8]:
            print('  ' + x[:200])
        if missing or (arm == 'skill' and refusals):
            rc_ = max(rc_, 1)
        elif arm != 'skill':
            m = arms[arm]
            hit = [x for x in refusals if (MUTANT == 'any-code-catches' or re.match(rf'r\d+ plan \d+ {m["code"]}:', x))
                   and (MUTANT == 'any-line-catches' or re.search(m['shows'], x))]
            print(f'  mutant {arm}: ' + (f'caught by {len(hit)} line(s), the first: {hit[0][:200]}' if hit else
                                         f'NOT CAUGHT (no `{m["code"]}` refusal of a line that shows its fault, /{m["shows"]}/)'))
            rc_ = rc_ if hit else 2
    t = res['skill']['tokens']
    if t and all(t):
        print(f'largest plan {max(t)} tokens; plus 25%: {max(t) * 5 // 4}')
    if baseline:
        b = json.loads((Path(baseline) / 'results.json').read_text())
        if not b['skill']['refusals'] and res['skill']['refusals']:
            print('regression against the baseline')
            rc_ = max(rc_, 1)
    (run / 'results.json').write_text(json.dumps(res, indent=1) + '\n')
    return rc_


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        MUTANT = argv[argv.index('--mutant') + 1]
    if '--selftest' in argv:
        return selftest()
    if argv[:1] == ['--prepare'] and len(argv) == 2:
        return prepare(argv[1])
    if not argv or argv[0].startswith('-'):
        print(__doc__)
        return 2
    return score(argv[0], argv[argv.index('--baseline') + 1] if '--baseline' in argv else None)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
