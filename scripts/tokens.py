#!/usr/bin/env python3
"""scripts/tokens.py: tokens are measured, never typed (DESIGN.md §6.3; §8.3 step 5b). Zero model calls, standard library only.

A `tokens.json` is a list of measured runs. This script refuses a file that states a figure it cannot back, and reads the
three numbers the rest of the template may print: a job's median tokens per name (the refresh suggestion), a plan's
proposed token cap (`budget.read_tokens`: the largest plan over at least three runs, plus 25%) and the S job's zero.

  tokens.py --check FILE                          exit 0 FILE is accepted, 1 refused (every reason printed)
  tokens.py --per-name FILE --job J [--kind K]    median tokens per name over J's runs, or `N/A·NOT MEASURED`
  tokens.py --cap FILE --job J [--kind K]         proposed per-plan cap, or `N/A·NOT MEASURED` (a proposal, not a sourced value)
  tokens.py --selftest [--mutant NAME]            one planted defect per refusal; a mutant must make it print `selftest FAIL`

tokens.json:  {"tokens": "tokens/1", "runs": [RUN, ...]}   RUN = {
  "id", "date" (YYYY-MM-DD), "job" (S | quick-read | research-pass | W ...), "case", "kind" ("fixture" | "live"),
  "model_id", "claude_code_version", "polluted" (bool: user-level instructions were present),
  "names" (int, names the run covered), "plan_tokens" ([int per plan], quick-read only),
  "model_usage": {model: {"inputTokens", "outputTokens", "cacheReadInputTokens", "cacheCreationInputTokens"}},
  "total_cost_usd" (optional, with "cost_label": "client-side estimate")}
A run's tokens are its `model_usage` (it counts subagents), never a `usage` block. A `polluted` run is left out of every
figure. Fixture and live runs are never merged: a figure is per kind. Fewer than three runs of one job, case and kind is not
a figure: `N/A·NOT MEASURED`. An S run with any model token is refused (`s_zero_model_calls`).
"""
import json
import re
import shutil
import statistics
import sys
import tempfile
from pathlib import Path

MUTANT = None
NOT_MEASURED = 'N/A·NOT MEASURED'
MIN_RUNS = 3
MARGIN = 1.25
COUNT_FIELDS = ('inputTokens', 'outputTokens', 'cacheReadInputTokens', 'cacheCreationInputTokens')
REQUIRED = ('id', 'date', 'job', 'case', 'kind', 'model_id', 'claude_code_version', 'polluted', 'names', 'model_usage')
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


def load(path):
    """(doc, errors). A missing, unreadable or non-JSON file is an error, never an empty pass."""
    try:
        doc = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        return None, [f'{path}: unreadable ({type(e).__name__})']
    if not isinstance(doc, dict) or doc.get('tokens') != 'tokens/1' or not isinstance(doc.get('runs'), list):
        return None, [f'{path}: not a tokens/1 file (needs "tokens": "tokens/1" and a "runs" list)']
    return doc, []


def is_int(x):
    return isinstance(x, int) and not isinstance(x, bool) and x >= 0


def run_tokens(r):
    """Total tokens of one run from model_usage; None if it is malformed."""
    mu = r.get('model_usage')
    if not isinstance(mu, dict):
        return None
    total = 0
    for m in mu.values():
        if not isinstance(m, dict) or not all(is_int(m.get(k, 0)) for k in COUNT_FIELDS):
            return None
        total += sum(m.get(k, 0) for k in COUNT_FIELDS)
    return total


def check_doc(doc):
    errs = []
    seen = set()
    for i, r in enumerate(doc['runs']):
        if not isinstance(r, dict):
            errs.append(f'run {i}: not an object')
            continue
        w = f'run {r.get("id", i)}'
        miss = [k for k in REQUIRED if k not in r]
        if miss:
            errs.append(f'{w}: missing {", ".join(miss)}')
            continue
        if r['id'] in seen:
            errs.append(f'{w}: duplicate id')
        seen.add(r['id'])
        if 'usage' in r and MUTANT != 'usage_ok':
            errs.append(f'{w}: a `usage` block is not a measure (it leaves out subagents); use model_usage')
        if not isinstance(r['date'], str) or not DATE.match(r['date']):
            errs.append(f'{w}: date is not YYYY-MM-DD')
        if r['kind'] not in ('fixture', 'live') and MUTANT != 'kind_free':
            errs.append(f'{w}: kind must be fixture or live')
        if not isinstance(r['polluted'], bool):
            errs.append(f'{w}: polluted must be true or false')
        if not is_int(r['names']):
            errs.append(f'{w}: names must be a count')
        t = run_tokens(r)
        if t is None:
            errs.append(f'{w}: model_usage is malformed (token counts must be non-negative integers)')
        elif r['job'] == 'S' and t != 0 and MUTANT != 's_tokens_ok':
            errs.append(f'{w}: an S run holds {t} model tokens; the S job uses none (s_zero_model_calls)')
        if 'total_cost_usd' in r:
            c = r['total_cost_usd']
            if isinstance(c, bool) or not isinstance(c, (int, float)) or c < 0:
                errs.append(f'{w}: total_cost_usd is not a non-negative number')
            if r.get('cost_label') != 'client-side estimate' and MUTANT != 'cost_unlabelled':
                errs.append(f'{w}: a cost must carry cost_label "client-side estimate"')
        if r['job'] == 'quick-read':
            pt = r.get('plan_tokens')
            if not isinstance(pt, list) or not pt or not all(is_int(x) for x in pt):
                errs.append(f'{w}: a quick-read run needs plan_tokens, one count per plan')
    if 'summary' in doc and MUTANT != 'summary_ok':
        errs.append('a stored summary is refused: figures are computed from the runs, never typed')
    return errs


def check(path):
    doc, errs = load(path)
    return errs if doc is None else check_doc(doc)


def usable(doc, job, kind):
    return [r for r in doc['runs'] if r.get('job') == job and (kind is None or r.get('kind') == kind)
            and (r.get('polluted') is False or MUTANT == 'polluted_in')]


def split_by_case(runs):
    out = {}
    for r in runs:
        out.setdefault((r['case'], r['kind']), []).append(r)
    return out


def per_name(path, job, kind=None):
    """Median tokens per name over the job's runs, or NOT MEASURED. Refuses an unaccepted file."""
    doc, errs = load(path)
    if doc is None or check_doc(doc):
        return NOT_MEASURED
    runs = usable(doc, job, kind)
    kinds = {r['kind'] for r in runs}
    if len(kinds) > 1 and MUTANT != 'kinds_merged':
        return NOT_MEASURED                       # fixture and live are never merged: the caller names one
    vals = [run_tokens(r) / r['names'] for r in runs if r['names'] > 0]
    if len(vals) < MIN_RUNS and MUTANT != 'one_run':
        return NOT_MEASURED
    return int(round(statistics.median(vals)))


def describe(path, job, kind=None):
    """(tokens per name, runs counted, latest run date) for the refresh suggestion's source line, or None when per_name gives no
    figure (so a source is only ever named for a figure that exists). Same refusals as per_name."""
    fig = per_name(path, job, kind)
    if fig == NOT_MEASURED:
        return None
    doc, _ = load(path)
    runs = [r for r in usable(doc, job, kind) if r['names'] > 0]
    return fig, len(runs), max(r['date'] for r in runs)


def cap(path, job, kind=None):
    """Proposed per-plan cap: the largest plan over at least MIN_RUNS runs of one case and kind, plus 25%."""
    doc, errs = load(path)
    if doc is None or check_doc(doc):
        return NOT_MEASURED
    best = None
    for (case, k), rs in split_by_case(usable(doc, job, kind)).items():
        if len(rs) < MIN_RUNS and MUTANT != 'one_run':
            continue
        peak = max(max(r.get('plan_tokens') or [0]) for r in rs)
        best = peak if best is None else max(best, peak)
    if best is None:
        return NOT_MEASURED
    return int(best * (1.0 if MUTANT == 'no_margin' else MARGIN)) + (0 if MUTANT == 'no_margin' else 1)


# ------------------------------------------------------------------ self-test
def mk_run(i, job='quick-read', case='c1', kind='fixture', toks=1000, names=4, **kw):
    r = {'id': f'r{i}', 'date': '2026-12-01', 'job': job, 'case': case, 'kind': kind, 'model_id': 'invented-model',
         'claude_code_version': '0.0.0', 'polluted': False, 'names': names,
         'model_usage': {'invented-model': {'inputTokens': toks, 'outputTokens': 0}}}
    if job == 'quick-read':
        r['plan_tokens'] = [toks // 2, toks // 2]
    r.update(kw)
    return r


def selftest():
    work = tempfile.mkdtemp(prefix='tokens-selftest-')
    try:
        return _selftest(work)
    finally:
        shutil.rmtree(work, ignore_errors=True)


def _selftest(work):
    bad = []
    count = [0]

    def expect(name, got, want):
        if got != want:
            bad.append(f'{name}: got {got!r}, wanted {want!r}')

    def write(runs, extra=None):
        d = {'tokens': 'tokens/1', 'runs': runs}
        d.update(extra or {})
        count[0] += 1
        name = str(Path(work) / f'{count[0]}.json')
        Path(name).write_text(json.dumps(d))
        return name

    good = write([mk_run(i) for i in range(3)])
    expect('good file accepted', check(good), [])
    expect('missing file refused (fail closed)', bool(check('/nonexistent/tokens.json')), True)
    broken = Path(work) / 'broken.json'
    broken.write_text('{not json')
    expect('non-JSON refused', bool(check(broken)), True)
    expect('usage block refused', bool(check(write([mk_run(0, usage={'input_tokens': 5})]))), True)
    expect('free kind refused', bool(check(write([mk_run(0, kind='guess')]))), True)
    expect('S run with tokens refused', bool(check(write([mk_run(0, job='S', toks=7)]))), True)
    expect('S run with zero accepted', check(write([mk_run(0, job='S', toks=0)])), [])
    expect('unlabelled cost refused', bool(check(write([mk_run(0, total_cost_usd=1.5)]))), True)
    expect('typed summary refused', bool(check(write([mk_run(0)], {'summary': {'median': 5}}))), True)
    # figures
    expect('per-name median', per_name(good, 'quick-read'), 250)
    expect('one run is not a figure', per_name(write([mk_run(0)]), 'quick-read'), NOT_MEASURED)
    expect('polluted run left out', per_name(write([mk_run(0), mk_run(1), mk_run(2, polluted=True)]), 'quick-read'), NOT_MEASURED)
    mixed = write([mk_run(0), mk_run(1), mk_run(2), mk_run(3, kind='live'), mk_run(4, kind='live'), mk_run(5, kind='live')])
    expect('fixture and live not merged', per_name(mixed, 'quick-read'), NOT_MEASURED)
    expect('one kind named', per_name(mixed, 'quick-read', 'live'), 250)
    expect('describe: figure, runs, latest date', describe(good, 'quick-read'), (250, 3, '2026-12-01'))
    expect('describe: no figure, no source', describe(write([mk_run(0)]), 'quick-read'), None)
    expect('cap = largest plan + 25%', cap(good, 'quick-read'), int(500 * 1.25) + 1)
    expect('cap needs three runs of one case', cap(write([mk_run(0), mk_run(1), mk_run(2, case='c2')]), 'quick-read'), NOT_MEASURED)
    expect('unaccepted file gives no figure', per_name(write([mk_run(0, usage={})] * 1), 'quick-read'), NOT_MEASURED)
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' check(s) wrong') if bad else 'selftest ok: tokens')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        MUTANT = argv[argv.index('--mutant') + 1]
    if '--selftest' in argv:
        return selftest()
    def opt(name):
        return argv[argv.index(name) + 1] if name in argv else None
    if '--check' in argv:
        errs = check(opt('--check'))
        for e in errs:
            print('refused: ' + e)
        print('tokens.json accepted' if not errs else f'{len(errs)} refusal(s)')
        return 1 if errs else 0
    for flag, fn in (('--per-name', per_name), ('--cap', cap)):
        if flag in argv:
            if not opt('--job'):
                print('usage: --job J is required')
                return 2
            print(fn(opt(flag), opt('--job'), opt('--kind')))
            return 0
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
