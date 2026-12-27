#!/usr/bin/env python3
"""scripts/run_quick_read.py: the reading pass's deterministic half (DESIGN.md §1.6 "The reading pass", design/profiles.md §9;
§8.3 step 5b). It builds the plans the operator's engine reads, and judges the engine's token use afterwards. It NEVER calls a
model: it writes a plan file and stops. Standard library only.

  run_quick_read.py --fork DIR --date YYYY-MM-DD --findings DIR [--profile FILE] [--out FILE]
        reads TESTS/RUN_S-<date>.md (the S report) and the fork's own rows; one `section:ResearchPlan` per four names that have a
        finding under the chosen track; the name with none reads N/A·NOFINDING and costs no model tokens. Writes the plan file
        (default TESTS/RUN_S-<date>-read.plan.json) for the engine; exit 1 on any refusal, nothing written.
  run_quick_read.py --usage FILE --profile FILE      FILE = {"plan_tokens": [n, ...]}: COMPLETE, or INCOMPLETE and why (exit 1)
  run_quick_read.py --selftest [--mutant NAME]       with no --mutant, each of SLOT_MUTANTS is run too and must be caught

The checks, each with a mutant the selftest must catch:
  tool list     every plan's task lists only the profile's read.tools (`read`): a fetch, search or browser tool is refused
                (mutant `no-research` plants one in the plan; the check must refuse the build)
  token cap     a run in which any plan used more than budget.read_tokens is INCOMPLETE, and a profile with no cap is INCOMPLETE
                too (N/A·NOT MEASURED: no number ships before §6.3's measurement) (mutant `token-cap-ignored`: reported complete)
  finding drift today's S numbers against the finding's own values, printed in the plan before the model runs (mutant
                `drift-blind`: the comparison always reports agreement)
  slots         what the model copies into its closed lines and would otherwise work out: each input's value as shown, the test nearest its
                limit with its gap, each operator cell under its column's name (mutants SLOT_MUTANTS)
"""
import json
import re
import shutil
import sys
import tempfile
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

MUTANT = None
SLOT_MUTANTS = ('nearest-is-first', 'loosest-window', 'gap-unsided', 'cells-unlabelled', 'shares-as-money')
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
    m = re.match(r'^(?:\$|[A-Z]{3} )([\d,]+(?:\.\d+)?)M\b', cell.strip())          # a total-assets set prints the statement's own currency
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


def cells(ln):
    return [x.strip() for x in ln.strip().strip('|').split('|')]


def operator_rows(fork, ticker):
    """The operator's own lines for a ticker (portfolio, watchlist), each cell that says something under its column's name. They never
    leave the fork: the plan file stays in it."""
    out = []
    for rel in ('INPUTS/portfolio.md', 'LEDGER/watchlist.md'):
        try:
            lines = (Path(fork) / rel).read_text(encoding='utf-8').splitlines()
        except OSError:
            continue
        head = []
        for k, ln in enumerate(lines):
            if ln.lstrip().startswith('|') and k + 1 < len(lines) and re.match(r'^\s*\|\s*:?-{3}', lines[k + 1]):
                head = cells(ln)
            if re.search(rf'(?<![A-Z0-9.-]){re.escape(ticker)}(?![A-Z0-9.-])', ln) and ln.lstrip().startswith('|'):
                c = cells(ln)
                named = zip(head, c) if len(head) == len(c) and MUTANT != 'cells-unlabelled' else []
                out.append({'file': rel, 'row': ln.strip(), 'cells': [{'label': h, 'value': v} for h, v in named
                                                                     if h not in ('', '#', 'Ticker') and v not in ('', '—', '-') and not v.startswith('TBD')]})
    return out


# ------------------------------------------------------------------ what the model copies, and never works out
def shown(field, v):
    """One input's value as the S report prints one: money in dollars, a share count as a plain count."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return str(v)
    if 'share' in str(field).lower() and MUTANT != 'shares-as-money':
        return f'{v:,.0f}'
    return f'${v / 1e6:,.1f}M' if abs(v) >= 1e6 else f'${v:,.2f}' if v % 1 else f'${v:,.0f}'


def test_id(t):
    return f'{t.get("block")} {t.get("test")}'


def nearest(tests):
    """The decided test nearest its limit, for its size, and by how much; None when no test prints a percentage against a numeric limit. A test
    read over two windows is as near as its nearer one."""
    best = None
    for t in tests or []:
        lim, vals = t.get('threshold'), re.fullmatch(r'-?[\d,.]+%(?: / -?[\d,.]+%)*', str(t.get('value')))
        if t.get('status') not in ('PASS', 'FAIL') or isinstance(lim, bool) or not isinstance(lim, (int, float)) or not lim or not vals:
            continue
        lim = (Decimal(str(lim)) * 100).normalize()
        got = [Decimal(x.rstrip('%').replace(',', '')) for x in vals.group(0).split(' / ')]
        v = (max if ('<' in str(t.get('comparator')) or '≤' in str(t.get('comparator'))) != (MUTANT == 'loosest-window') else min)(got)
        far = abs(v - lim) / lim
        if best is None or (far < best[0] and MUTANT != 'nearest-is-first'):
            side = 'inside' if t['status'] == 'PASS' or MUTANT == 'gap-unsided' else 'past'
            best = far, {'test': test_id(t), 'value': f'{v}%', 'limit': f'{t["comparator"]} {lim:f}%', 'gap': f'{abs(v - lim)} points {side}'}
    return best and best[1]


def with_shown(tests):
    return [{**t, 'inputs': [{**i, 'shown': shown(i.get('field'), i.get('value'))} for i in t.get('inputs') or []]} for t in tests or []]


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
                                   'tests': with_shown(d.get('tests')), 'nearest': nearest(d.get('tests'))},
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
def _finding(i, name, ta, as_of):
    """One invented finding in finding_check.py's shape: N1, N2 and N3 leave the debt test open, N2 fails the income test, N4's tests cite no
    input, N5 and N6 leave nothing open."""
    def inp(e, field, value):
        return {'e_id': e, 'field': field, 'value': value, 'url': 'https://filings.example.org/x', 'quote': 'x', 'as_of': as_of}
    income = {0: (16000000, '4.0%', 'PASS'), 1: (22400000, '5.6%', 'FAIL')}.get(i, (4000000, '1.0%', 'PASS'))
    b3 = {'block': 'B3', 'test': 'ratio', 'status': income[2], 'value': income[1], 'comparator': '≤', 'threshold': 0.05,
          'inputs': [inp('E1', 'revenue.total', 400000000), inp('E2', 'lines.rev_interest', income[0])]}
    b4 = {'block': 'B4', 'test': 'floor', 'status': 'PASS', 'value': '40.0%', 'comparator': '≥', 'threshold': 0.3,
          'inputs': [inp('E3', 'total_assets', ta), inp('E4', 'non_liquid', ta * 2 // 5)] if ta else []}
    b1 = {'block': 'B1', 'test': 'ratio', 'status': 'N/A·NOT SOURCED', 'value': 'debt of $200 million', 'comparator': '<', 'threshold': 0.3,
          'inputs': [inp('E5', 'lines.loans', 200000000)], 'term': 'no market value was read for this finding, so this test stays undecided'}
    tests = [{**b3, 'inputs': []}, {**b4, 'inputs': []}] if i == 3 else [b3, b4] if i > 3 else [b1, b3, b4]
    said = 'x (E1)' if i == 3 else f'Interest income is {income[1]} of revenue (E1, E2)'
    held = 'Assets other than cash and receivables are 40.0% of total assets (E3, E4)'
    owed = 'Loans of $200 million are not yet measured against market value (E5)'
    return {'company': name, 'set': 'dic-screen@0.1.0', 'tests': tests, 'verdict': income[2], 'reasoning': 'B3 is read on revenue (E1).',
            'case_for': [held] if i == 1 else [said, held] if i == 0 else [said],
            'case_against': [said, owed] if i == 1 else [owed] if i < 3 else ['y (E9)'],
            'as_of': as_of}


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
    (fork / 'INPUTS/portfolio.md').write_text('| # | Ticker | Name | Shares | Wt % |\n|---|---|---|---|---|\n| 1 | EX-N1 | Invented A | 120 | TBD |\n')
    for i, n in enumerate(names[:6]):
        d = find / 'dic-screen@0.1.0' / n
        d.mkdir(parents=True)
        # N1: same period same value; N2: same period, different value; N3: older finding; the rest carry no total_assets input
        ta = {0: (1000000000, '2026-06-30'), 1: (900000000, '2026-06-30'), 2: (800000000, '2026-03-31')}.get(i)
        doc = _finding(i, n, *(ta or (None, '2026-03-31')))
        (d / f'{doc["as_of"]}.json').write_text(json.dumps(doc))
    return fork, find, names


def slot_cases():
    """[wrong]: the slots code hands the model, on invented tests, an invented book and invented values."""
    bad = []

    def want(what, got, ref):
        if got != ref:
            bad.append(f'{what}: {got!r}, wanted {ref!r}')

    def t(block, status, value, cmp_, lim):
        return {'block': block, 'test': 'ratio', 'status': status, 'value': value, 'comparator': cmp_, 'threshold': lim}
    far, near, over = t('B4', 'PASS', '60.0%', '≥', 0.3), t('B1', 'PASS', '20.0% / 27.0%', '<', 0.3), t('B3', 'FAIL', '5.1%', '<=', 0.05)
    want('the nearest of two', nearest([far, near]), {'test': 'B1 ratio', 'value': '27.0%', 'limit': '< 30%', 'gap': '3.0 points inside'})
    want('a failed test', nearest([far, near, over]), {'test': 'B3 ratio', 'value': '5.1%', 'limit': '<= 5%', 'gap': '0.1 points past'})
    want('no decided percentage', nearest([t('B1', 'N/A·NOT SOURCED', '20.0%', '<', 0.3), t('B4', 'PASS', 'price 10.00 > 3.00', '>', 'net liquid assets'),
                                           t('B2', 'PASS', None, '<', 0.3), t('B2', 'PASS', '1.0%', '<', None)]), None)
    for f, v, ref in (('total_assets', 1000000000, '$1,000.0M'), ('lines.loans', 0, '$0'), ('price', 10.25, '$10.25'), ('shares', 5000000, '5,000,000')):
        want(f'{f} {v}', shown(f, v), ref)
    with tempfile.TemporaryDirectory(prefix='quickread-selftest-') as tmp:
        (Path(tmp) / 'INPUTS').mkdir()
        (Path(tmp) / 'INPUTS/portfolio.md').write_text('| Rule | Ticker |\n|---|---|\n| none | EX-Z |\n\n| # | Ticker | Acct | Shares | Price | Wt % |\n|---|---|---|---|---|---|\n'
                                                       '| 1 | EX-A | Acct-A | 900 | TBD | — |\n| 2 | EX-A | Acct-B | 5 |\n')
        want('an operator row', [r['cells'] for r in operator_rows(tmp, 'EX-A')], [[{'label': 'Acct', 'value': 'Acct-A'}, {'label': 'Shares', 'value': '900'}], []])
    return bad


def selftest():
    global MUTANT
    slots = slot_cases()
    if MUTANT is None:
        for m in SLOT_MUTANTS:
            MUTANT = m
            if not slot_cases():
                slots.append(f'mutant {m}: not caught')
        MUTANT = None
    tmp = tempfile.mkdtemp(prefix='quickread-selftest-')
    bad = slots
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
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else f'selftest ok: run_quick_read ({len(SLOT_MUTANTS)} slot mutants caught)')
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
