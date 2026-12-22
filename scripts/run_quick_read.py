#!/usr/bin/env python3
"""scripts/run_quick_read.py: the reading pass's deterministic half (DESIGN.md §1.6 "The reading pass", design/profiles.md §9;
§8.3 step 5b). It builds the plans the operator's engine reads, and judges the engine's token use afterwards. It NEVER calls a
model: it writes a plan file and stops. Standard library only.

  run_quick_read.py --fork DIR --date YYYY-MM-DD --findings DIR [--profile FILE] [--out FILE]
        reads TESTS/RUN_S-<date>.md (the S report) and the fork's own rows; one `section:ResearchPlan` per four names that have a
        finding under the chosen track; the name with none reads N/A·NOFINDING and costs no model tokens. Writes the plan file
        (default TESTS/RUN_S-<date>-read.plan.json) for the engine; exit 1 on any refusal, nothing written.
  run_quick_read.py --usage FILE --profile FILE      FILE = {"plan_tokens": [n, ...]}: COMPLETE, or INCOMPLETE and why (exit 1)
  run_quick_read.py --selftest [--mutant no-research|token-cap-ignored|drift-blind]

The checks, each with a mutant the selftest must catch:
  tool list     every plan's task lists only the profile's read.tools (`read`): a fetch, search or browser tool is refused
                (mutant `no-research` plants one in the plan; the check must refuse the build)
  token cap     a run in which any plan used more than budget.read_tokens is INCOMPLETE, and a profile with no cap is INCOMPLETE
                too (N/A·NOT MEASURED: no number ships before §6.3's measurement) (mutant `token-cap-ignored`: reported complete)
  finding drift today's S numbers against the finding's own values, printed in the plan before the model runs (mutant
                `drift-blind`: the comparison always reports agreement)
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

MUTANT = None
PER_PLAN = 4                                   # four instruments per pass (§1.2's limit)
PROMPT = 'PROMPTS/quick_read.md'
NOFINDING = 'N/A·NOFINDING'
NOTMEASURED = 'N/A·NOT MEASURED'
ALLOWED_TOOLS = ('read',)
FORBIDDEN_WORDS = ('fetch', 'search', 'browser', 'web', 'http', 'curl', 'bash', 'shell')
DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')


class ReadError(Exception):
    pass


# ------------------------------------------------------------------ inputs
def load_profile(path):
    try:
        p = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise ReadError(f'{path}: profile unreadable ({type(e).__name__})')
    rd = p.get('read')
    if not isinstance(rd, dict):
        raise ReadError(f'{path}: no `read` block: a quick profile requires it')
    return p, rd


def money_to_float(cell):
    m = re.match(r'^\$([\d,]+(?:\.\d+)?)M\b', cell.strip())
    return float(m.group(1).replace(',', '')) * 1e6 if m else None


def s_rows(report_text):
    """{ticker: {as_of, total_assets, line}} from the S report's screen table. A row with no filing has as_of None."""
    out = {}
    for ln in report_text.splitlines():
        if not ln.startswith('| ') or ln.startswith('| Ticker') or ln.startswith('|---'):
            continue
        c = [x.strip() for x in ln.strip().strip('|').split('|')]
        if len(c) < 8:
            continue
        ok = DATE.match(c[1]) is not None
        out[c[0]] = {'as_of': c[1] if ok else None, 'total_assets': money_to_float(c[2]) if ok else None, 'line': ln.strip()}
    return out


def newest_finding(findings, track, ticker):
    """(path, parsed) of the newest finding file under <findings>/<track>/<ticker>/, or None. The company key is the ticker."""
    d = Path(findings) / track / ticker
    files = sorted(d.glob('*.json')) if d.is_dir() else []
    if not files:
        return None
    try:
        return files[-1], json.loads(files[-1].read_text(encoding='utf-8'))
    except (OSError, ValueError) as e:
        raise ReadError(f'{files[-1]}: finding unreadable ({type(e).__name__}); a finding that cannot be read is not skipped')


def finding_as_of(findings, track, ticker):
    d = Path(findings) / track / ticker if findings else None
    files = sorted(d.glob('*.json')) if d and d.is_dir() else []
    return files[-1].stem if files else None


def names_info(rows, findings, track):
    """The refresh suggestion's input: [{ticker, finding_as_of, filing_as_of}] for every name the S report lists."""
    return [{'ticker': t, 'finding_as_of': finding_as_of(findings, track, t), 'filing_as_of': r['as_of']} for t, r in rows.items()]


def operator_rows(fork, ticker):
    """The operator's own lines for a ticker (portfolio, watchlist). They never leave the fork: the plan file stays in it."""
    out = []
    for rel in ('INPUTS/portfolio.md', 'LEDGER/watchlist.md'):
        try:
            for ln in (Path(fork) / rel).read_text(encoding='utf-8').splitlines():
                if re.search(rf'(?<![A-Z0-9.-]){re.escape(ticker)}(?![A-Z0-9.-])', ln) and ln.lstrip().startswith('|'):
                    out.append({'file': rel, 'row': ln.strip()})
        except OSError:
            pass
    return out


# ------------------------------------------------------------------ finding drift
def finding_drift(row, finding):
    """Today's S numbers against the finding's own values, before the model runs. One of:
    SAME                    same filing date, same total assets
    DIFFERS-SAME-PERIOD     same filing date, different total assets: a discrepancy to be explained, both printed
    NEWER-FILING            the S job saw a newer filing than the finding rests on: the finding is not today's numbers
    N/A·NOOVERLAP           the finding carries no total-assets input, or the S job read no filing for the name"""
    if MUTANT == 'drift-blind':
        return {'status': 'SAME', 'detail': 'agrees'}
    if row['as_of'] is None or row['total_assets'] is None:
        return {'status': 'N/A·NOOVERLAP', 'detail': 'the S job read no filing for this name'}
    vals = [i for t in finding.get('tests') or [] for i in t.get('inputs') or [] if i.get('field') == 'total_assets']
    if not vals:
        return {'status': 'N/A·NOOVERLAP', 'detail': 'the finding carries no total_assets input to compare'}
    v = max(vals, key=lambda i: i.get('as_of', ''))
    if row['as_of'] > v['as_of']:
        return {'status': 'NEWER-FILING', 'detail': f"S as of {row['as_of']}; the finding rests on {v['as_of']} (total assets {v['value']} then, {row['total_assets']:.0f} now)"}
    if row['as_of'] == v['as_of'] and abs(row['total_assets'] - float(v['value'])) < 1:
        return {'status': 'SAME', 'detail': f"both {row['total_assets']:.0f} as of {v['as_of']}"}
    return {'status': 'DIFFERS-SAME-PERIOD', 'detail': f"S {row['total_assets']:.0f}, finding {v['value']}, as of {row['as_of']} / {v['as_of']}"}


# ------------------------------------------------------------------ the plan, and its checks
def check_tools(plan, allowed):
    """[errors]: the task's tool list is the profile's read.tools and nothing else; no word of a research tool anywhere in it."""
    e = []
    tools = plan.get('task', {}).get('tools')
    if tools != list(allowed):
        e.append(f'plan task tools {tools!r}: the reading pass has exactly {list(allowed)!r} (no fetch, search or browser)')
    for t in tools or []:
        if any(w in str(t).lower() for w in FORBIDDEN_WORDS):
            e.append(f'plan task tool {t!r} is a research tool')
    return e


def build_plans(fork, date, findings, profile_path):
    profile, rd = load_profile(profile_path)
    report = Path(fork) / f'TESTS/RUN_S-{date}.md'
    try:
        text = report.read_text(encoding='utf-8')
    except OSError:
        raise ReadError(f'{report}: the S report is missing: the reading follows a committed S job')
    rows = s_rows(text)
    if not rows:
        raise ReadError(f'{report}: no screen rows read')
    m = re.search(r'(?m)^SETS: (\S+)', text)
    track = m.group(1) if m else (profile.get('sets') or {}).get('none_chosen')
    if not track or not re.match(r'^[a-z0-9][a-z0-9+-]*@\d+\.\d+\.\d+$', track):
        raise ReadError(f'{report}: no readable SETS: line, and no none_chosen in the profile')
    cap = (rd.get('budget') or {}).get('read_tokens')
    have, nofind = [], []
    for t, r in rows.items():
        f = newest_finding(findings, track, t) if findings else None
        if f is None:
            nofind.append(t)
            continue
        path, doc = f
        if doc.get('set') != track:
            raise ReadError(f'{path}: the finding is under {doc.get("set")!r}, not the chosen track {track!r}: a verdict is never carried to another set')
        have.append((t, r, path, doc))
    plans = []
    for k in range(0, len(have), PER_PLAN):
        grp = have[k:k + PER_PLAN]
        tools = list(rd.get('tools') or [])
        plans.append({
            'section': 'ResearchPlan', 'n': len(plans) + 1,
            'task': {'prompt': PROMPT, 'reasoning': rd.get('reasoning'), 'tools': tools, 'writes': rd.get('writes'),
                     'token_cap': cap if cap is not None else NOTMEASURED},
            'names': [{'ticker': t, 's_line': r['line'],
                       'finding': {'file': str(p.relative_to(findings)), 'set': d['set'], 'as_of': d.get('as_of'),
                                   'verdict': d.get('verdict'), 'reasoning': d.get('reasoning'),
                                   'case_for': d.get('case_for'), 'case_against': d.get('case_against'),
                                   'tests': d.get('tests')},
                       'finding_drift': finding_drift(r, d),
                       'operator_rows': operator_rows(fork, t)} for t, r, p, d in grp]})
    errs = [x for p in plans for x in check_tools(p, ALLOWED_TOOLS)]
    if errs and MUTANT != 'no-research':                # the planted defect: the refusal of a research tool switched off
        raise ReadError('; '.join(errs))
    return {'plan': 'quick-read-plan/1', 'date': date, 'track': track, 'plans': plans,
            'no_finding': [{'ticker': t, 'reading': NOFINDING} for t in nofind], 'token_cap_per_plan': cap if cap is not None else NOTMEASURED}


def check_prompt(text):
    """[errors]: the reading prompt carries what §1.6 says it asks, its no-research clause and its canary."""
    need = {'the one-tool clause': 'one tool, `read`', 'no research': 'You do no research', 'the not-in-plan type': 'N/A·NOT IN PLAN',
            'the finding\'s verdict': "finding's verdict", 'the drift line': 'finding_drift', 'the case for and against': 'case for and against',
            'the book reasoning': "operator's book", 'tagging': '`⟨LEDGER⟩`', 'the cap': 'token cap', 'a canary': '## Canary', 'the canary name': 'EX-CANARY'}
    return [f'quick_read.md lacks {k} ({v!r})' for k, v in need.items() if v not in text]


# ------------------------------------------------------------------ the token cap
def judge_usage(plan_tokens, cap):
    """('COMPLETE'|'INCOMPLETE', reason). A plan over the cap, a missing cap or unreadable usage is INCOMPLETE: fail closed."""
    if not isinstance(plan_tokens, list) or not plan_tokens or not all(isinstance(x, int) and not isinstance(x, bool) and x >= 0 for x in plan_tokens):
        return 'INCOMPLETE', 'plan_tokens is not one count per plan'
    if cap is None:
        return 'INCOMPLETE', f'budget.read_tokens is null ({NOTMEASURED}): no cap, so no plan can be shown to be inside one'
    over = [i + 1 for i, x in enumerate(plan_tokens) if x > cap]
    if over and MUTANT != 'token-cap-ignored':
        return 'INCOMPLETE', f'plan(s) {over} used more than the cap {cap} (quick_token_cap)'
    return 'COMPLETE', f'{len(plan_tokens)} plan(s), none over {cap}'


# ------------------------------------------------------------------ self-test
def _fixture(tmp):
    """An invented fork and findings dir: six EX- names with a finding, two without, one name whose finding is under another set."""
    fork, find = Path(tmp) / 'fork', Path(tmp) / 'findings'
    (fork / 'TESTS').mkdir(parents=True)
    (fork / 'INPUTS').mkdir()
    names = [f'EX-N{i}' for i in range(1, 7)] + ['EX-NF1', 'EX-NF2']
    rows = ['| Ticker | As of | Total assets | Debt counted | Debt ÷ total assets | Interest-bearing ÷ total assets | Market-value tests | Set result |',
            '|---|---|---|---|---|---|---|---|']
    for i, n in enumerate(names):
        rows.append(f'| {n} | 2026-06-30 | $1,000.0M ⟨E{i + 1}⟩ | $200.0M ⟨CALC⟩ | 20.0% ⟨CALC⟩ | 10.0% ⟨CALC⟩ | N/A·NOTOOL | N/A·NOTFOUND |')
    (fork / 'TESTS/RUN_S-2026-02-01.md').write_text('# RUN S: 2026-02-01\n\nSETS: dic-screen@0.1.0\n\n' + '\n'.join(rows) + '\n')
    (fork / 'INPUTS/portfolio.md').write_text('| # | Ticker | Name |\n|---|---|---|\n| 1 | EX-N1 | Invented A |\n')
    for i, n in enumerate(names[:6]):
        d = find / 'dic-screen@0.1.0' / n
        d.mkdir(parents=True)
        # N1: same period same value; N2: same period, different value; N3: older finding; the rest carry no total_assets input
        ta = {0: (1e9, '2026-06-30'), 1: (9e8, '2026-06-30'), 2: (8e8, '2026-03-31')}.get(i)
        tests = [{'block': 'B1', 'test': 'ratio', 'status': 'PASS', 'inputs': ([{'e_id': 'E1', 'field': 'total_assets', 'value': ta[0], 'as_of': ta[1]}] if ta else [])}]
        (d / f'{ta[1] if ta else "2026-03-31"}.json').write_text(json.dumps(
            {'company': n, 'set': 'dic-screen@0.1.0', 'tests': tests, 'verdict': 'PASS', 'reasoning': 'B1 passes (E1).',
             'case_for': ['x (E1)'], 'case_against': ['y (E1)'], 'as_of': ta[1] if ta else '2026-03-31'}))
    return fork, find, names


def selftest():
    global MUTANT
    tmp = tempfile.mkdtemp(prefix='quickread-selftest-')
    bad = []
    prof = ROOT / 'profiles/quick.json'
    try:
        fork, find, names = _fixture(tmp)
        try:
            out = build_plans(fork, '2026-02-01', find, prof)
        except ReadError as e:
            bad.append(f'a sound build was refused: {e}')
            out = None
        if out:
            sizes = [len(p['names']) for p in out['plans']]
            if sizes != [4, 2]:
                bad.append(f'plan sizes {sizes}, wanted [4, 2] (one section:ResearchPlan per four names)')
            if any(p['section'] != 'ResearchPlan' for p in out['plans']):
                bad.append('a plan is not section:ResearchPlan')
            if [x['ticker'] for x in out['no_finding']] != ['EX-NF1', 'EX-NF2'] or any(x['reading'] != NOFINDING for x in out['no_finding']):
                bad.append(f'a name with no finding is not N/A·NOFINDING: {out["no_finding"]}')
            if any(p['task']['tools'] != ['read'] for p in out['plans']):
                bad.append('a plan task carries a tool other than read')
            want = json.loads(prof.read_text())['read']['budget']['read_tokens']
            got = out['plans'][0]['task']['token_cap']
            if got != (want if want is not None else NOTMEASURED):
                bad.append(f'the plan cap {got!r} is not the profile file\'s {want!r}')
            dr = {n['ticker']: n['finding_drift']['status'] for p in out['plans'] for n in p['names']}
            if [dr['EX-N1'], dr['EX-N2'], dr['EX-N3']] != ['SAME', 'DIFFERS-SAME-PERIOD', 'NEWER-FILING'] or dr['EX-N4'] != 'N/A·NOOVERLAP':
                bad.append(f'finding_drift read {dr}')
            if not out['plans'][0]['names'][0]['operator_rows']:
                bad.append('the operator\'s own row was not carried into the plan')
            if any(n['finding'].get('set') != 'dic-screen@0.1.0' for p in out['plans'] for n in p['names']):
                bad.append('a finding under another set reached a plan')
        # refusals
        wrong = Path(tmp) / 'findings/dic-screen@0.1.0/EX-N1'
        f1 = next(wrong.glob('*.json'))
        doc = json.loads(f1.read_text())
        f1.write_text(json.dumps({**doc, 'set': 'other-set@1.0.0'}))
        try:
            build_plans(fork, '2026-02-01', find, prof)
            bad.append('a finding under another set was not refused')
        except ReadError:
            pass
        f1.write_text('{broken')
        try:
            build_plans(fork, '2026-02-01', find, prof)
            bad.append('an unreadable finding was skipped')
        except ReadError:
            pass
        f1.write_text(json.dumps(doc))
        try:
            build_plans(fork, '2026-12-09', find, prof)
            bad.append('a missing S report was not refused')
        except ReadError:
            pass
        p3 = Path(tmp) / 'fetchtool.json'                 # a profile whose reading pass carries a research tool
        pj = json.loads(prof.read_text())
        pj['read'] = {**pj['read'], 'tools': ['read', 'fetch']}
        p3.write_text(json.dumps(pj))
        try:
            build_plans(fork, '2026-02-01', find, p3)
            bad.append('a profile with a fetch tool in the reading pass was not refused (no-research)')
        except ReadError:
            pass
        p2 = Path(tmp) / 'noread.json'
        p2.write_text(json.dumps({k: v for k, v in json.loads(prof.read_text()).items() if k != 'read'}))
        try:
            build_plans(fork, '2026-02-01', find, p2)
            bad.append('a profile with no read block was accepted')
        except ReadError:
            pass
        # the tool-list check, directly, on planted tasks
        for tl in (['read', 'fetch'], ['web_search'], ['read', 'browser'], [], ['bash']):
            if not check_tools({'task': {'tools': tl}}, ALLOWED_TOOLS):
                bad.append(f'the tool list {tl} was not refused')
        if check_tools({'task': {'tools': ['read']}}, ALLOWED_TOOLS):
            bad.append('the one allowed tool was refused')
        pt = (ROOT / PROMPT).read_text(encoding='utf-8')
        if check_prompt(pt):
            bad.append(f'PROMPTS/quick_read.md: {check_prompt(pt)}')
        if not check_prompt(pt.replace('## Canary', '## Notes')):
            bad.append('a prompt with its canary section removed was accepted')
        if not check_prompt(pt.replace('N/A·NOT IN PLAN', 'unknown')):
            bad.append('a prompt without the typed not-in-plan answer was accepted')
        # the token cap
        for pt, cap, want in (([100, 200], 300, 'COMPLETE'), ([100, 301], 300, 'INCOMPLETE'), ([100], None, 'INCOMPLETE'),
                              ([], 300, 'INCOMPLETE'), ([True], 300, 'INCOMPLETE'), ('x', 300, 'INCOMPLETE'), ([300], 300, 'COMPLETE')):
            got = judge_usage(pt, cap)[0]
            if got != want:
                bad.append(f'judge_usage({pt}, {cap}) = {got}, wanted {want}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: run_quick_read')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()

    def opt(n, d=None):
        return argv[argv.index(n) + 1] if n in argv and argv.index(n) + 1 < len(argv) else d
    prof = opt('--profile', str(ROOT / 'profiles/quick.json'))
    try:
        if '--usage' in argv:
            _, rd = load_profile(prof)
            u = json.loads(Path(opt('--usage')).read_text(encoding='utf-8'))
            st, why = judge_usage(u.get('plan_tokens'), (rd.get('budget') or {}).get('read_tokens'))
            print(f'{st}: {why}')
            return 0 if st == 'COMPLETE' else 1
        fork, date = opt('--fork'), opt('--date')
        if not fork or not DATE.match(date or ''):
            print('error: --fork DIR and --date YYYY-MM-DD are required')
            return 2
        plan = build_plans(fork, date, opt('--findings'), prof)
        out = Path(opt('--out', str(Path(fork) / f'TESTS/RUN_S-{date}-read.plan.json')))
        if out.exists():
            raise ReadError(f'{out} exists: a run never overwrites')
        out.write_text(json.dumps(plan, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
    except (ReadError, OSError, ValueError) as e:
        print(f'error: {e}')
        return 1
    print(f'wrote {out}: {len(plan["plans"])} plan(s), {len(plan["no_finding"])} name(s) with no finding; no model was called')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
