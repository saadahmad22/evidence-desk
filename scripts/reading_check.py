#!/usr/bin/env python3
"""scripts/reading_check.py: the code half after the reading pass (DESIGN.md §1.6, design/profiles.md §9 steps 6-8; /quick-read).
It calls no model. It checks what the engine wrote against the plan it was given, and only then writes the reading file.

  reading_check.py --fork DIR --date YYYY-MM-DD --plan FILE [--reading FILE ...] [--findings DIR] [--usage FILE] [--profile FILE]
        --reading once per plan, in plan order. Writes TESTS/RUN_S-<date>-read.md: the status line, the checked readings, one
        N/A·NOFINDING line per name with no finding, and the refresh suggestion last. Any refusal: exit 1, nothing written.
        --findings is required when the plan holds a finding: without it the refresh suggestion would say there is none.
  reading_check.py --selftest [--mutant NAME]      with no --mutant, every mutant of MUTANTS is run too and must be caught

Every line has a closed form (LINES below, the same text as PROMPTS/quick_read.md § Output) and is compared whole: no line of a
reading is free prose. Lines 1 to 3 have one right text. A line 4 fills typed slots (a test's id, a value under its label, an E-id, a
date) from this name's own entry, so the lines the entry allows are a finite list, written here from the plan. Refused, each under
its code:
  names    a name missing, added or read twice
  form     a line that is not `1.` to `4.`, in that order, `1.` and `2.` once each, or a line said twice
  copied   line 1, 2 or 3 not the fixed form with the finding's own verdict, date, drift status and case lines, all of them
  closed   a line 4 that is none of the forms, whatever it says
  slot     a line 4 in one of the forms whose slot is not what this name's entry holds: another test, value, label, E-id, date or file
  missing  a line 4 the entry calls for and the reading lacks: the two results where they differ, each undecided test, the test nearest
           its limit, what each side of the case rests on, what would change the finding, and the operator's row where there is one
The token cap is judged by run_quick_read.judge_usage: no usage, or no cap, prints INCOMPLETE, never COMPLETE.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import refresh_suggestion as rs  # noqa: E402
import run_quick_read as rq  # noqa: E402

MUTANT = None
CODES = ('names', 'form', 'copied', 'closed', 'slot', 'missing')
# a code: that check switched off. The others: one rule of a check switched off.
MUTANTS = CODES + ('another-names-slots', 'case-uncited', 'market-value-refiled', 'open-one-only', 'results-optional', 'findings-optional', 'findings-unchecked', 'raw-written')

EID = re.compile(r'\bE[0-9]+\b')
DATE = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}')
VERDICTS = ('PASS-CERTIFIED', 'PASS', 'FAIL', 'BORDERLINE', 'UNRATED', 'SPLIT')
# The closed forms, word for word as the prompt prints them.
LINES = {
    '1': '1. The finding reads <verdict> under <set> as of <as_of> (<file>)',
    '2': '2. Today against the finding: <drift status>: <drift detail> (<file>)',
    '3 for': '3. For: "<case_for line>" (<file>)',
    '3 against': '3. Against: "<case_against line>" (<file>)',
    '3 none': '3. <For or Against>: none stated (<file>)',
    'results': "4. The S report's result is <last cell of s_line>; the finding's verdict is <verdict>; the S report's result governs (<file>)",
    'open': '4. Undecided: <test>, which reads <status>; the finding says: "<term>" (<file>)',
    'open, no term': '4. Undecided: <test>, which reads <status>; what it needs is N/A·NOT IN PLAN (<file>)',
    'open, none': '4. Undecided: none of the finding\'s tests (<file>)',
    'nearest': '4. Nearest its limit: <nearest test> at <nearest value> against <nearest limit>, <nearest gap> (<file>)',
    'rests': '4. The case <for or against> rests most on: <e_id> <field> <shown> (<file>)',
    'change': '4. What would change it: a filing dated after <as_of> that reports <field>, for <test> (<file>)',
    'row': "4. The operator's row prints: <label> <value> ⟨LEDGER⟩",
}
# where the entry has nothing for a required line, its slot reads N/A·NOT IN PLAN
EMPTY = '4. <the words before the colon>: N/A·NOT IN PLAN (<file>)'
HEADS = ("The S report's result is ", 'Undecided: ', 'Nearest its limit: ', 'The case for rests most on: ', 'The case against rests most on: ',
         'What would change it: ', "The operator's row prints: ")


def fill(form, **slots):
    """A form with every slot filled; a slot nobody filled is a bug, never a line."""
    out = re.sub(r'<([^<>]+)>', lambda m: str(slots[re.sub(r'\W+', '_', m.group(1))]), LINES.get(form, form))
    return out


def norm(s):
    """One spelling: compatibility forms folded, straight quotes, a plain minus, no markdown marks, single spaces."""
    s = unicodedata.normalize('NFKC', str(s))
    for a, b in (('“', '"'), ('”', '"'), ('’', "'"), ('‘', "'"), ('−', '-'), ('–', ' - '), ('—', ' - '), ('*', ''), ('`', '')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s).strip()


# ------------------------------------------------------------------ the forms
def fixed_texts(entry):
    """The fixed lines of one name: line 1, line 2, the line 3s in order."""
    f, d = entry['finding'], entry['finding_drift']
    three = []
    for side, key in (('For', 'case_for'), ('Against', 'case_against')):
        three += [fill(f'3 {side.lower()}', **{f'{key}_line': x, 'file': f['file']}) for x in f.get(key) or []] \
            or [fill('3 none', For_or_Against=side, file=f['file'])]
    return [fill('1', **{k: f[k] for k in ('verdict', 'set', 'as_of', 'file')}), fill('2', drift_status=d['status'], drift_detail=d['detail'], file=f['file']), *three]


def line4(entry):
    """[(what it is, {the lines this entry allows for it}, how many of them)]: '1', or '1+' for one line or more. No line 4 stands outside this list."""
    f = entry['finding']
    file, tests = f['file'], f.get('tests') or []
    last = [c.strip() for c in entry['s_line'].strip().strip('|').split('|')][-1]
    empty = lambda head: {fill(EMPTY, the_words_before_the_colon=head, file=file)}
    out = []
    if last != f['verdict'] and MUTANT != 'results-optional':
        out.append(('the two results', {fill('results', last_cell_of_s_line=last, verdict=f['verdict'], file=file)}, '1'))
    undecided = [t for t in tests if not str(t.get('status')).startswith(('PASS', 'FAIL', 'BORDERLINE'))]
    for t in undecided[:1] if MUTANT == 'open-one-only' else undecided:
        out.append((f'the undecided test {rq.test_id(t)}',
                    {fill('open' if t.get('term') else 'open, no term', test=rq.test_id(t), status=t.get('status'), term=t.get('term'), file=file)}, '1'))
    if not undecided:
        out.append(('the undecided tests', {fill('open, none', file=file)} if tests else empty('Undecided'), '1'))
    n = f.get('nearest')
    out.append(('the test nearest its limit', {fill('nearest', file=file, **{f'nearest_{k}': v for k, v in n.items()})} if n else empty('Nearest its limit'), '1'))
    inputs = {i['e_id']: i for t in tests for i in t.get('inputs') or []}
    for side in ('for', 'against'):
        cited = {e for ln in f.get(f'case_{side}') or [] for e in EID.findall(ln)}
        out.append((f'what the case {side} rests on', {fill('rests', for_or_against=side, e_id=e, field=i['field'], shown=i['shown'], file=file)
                                                      for e, i in inputs.items() if e in cited or MUTANT == 'case-uncited'} or empty(f'The case {side} rests most on'), '1'))
    # a market value or a price comes from no filing
    out.append(('what would change it', {fill('change', as_of=f['as_of'], field=i['field'], test=rq.test_id(t), file=file) for t in tests for i in t.get('inputs') or []
                                         if not i['field'].startswith(('mcap.', 'price')) or MUTANT == 'market-value-refiled'} or empty('What would change it'), '1'))
    row = {fill('row', label=c['label'], value=c['value']) for r in entry['operator_rows'] for c in r['cells']}
    if row:
        out.append(('the operator\'s row', row, '1+'))
    return out


def sections(text):
    """[(ticker, [lines])] of the engine's `## <TICKER>` blocks; lines before the first heading come under None."""
    out = [(None, [])]
    for ln in text.splitlines():
        m = re.match(r'^## (\S+)\s*$', ln)
        if m:
            out.append((m.group(1), []))
        elif ln.strip():
            out[-1][1].append(ln.strip())
    return out


def bare(line):
    """What is compared: the line in one spelling, without a last full stop."""
    return norm(line).rstrip('.')


def check(plan, text):
    """Every refusal of one plan's reading, as `code: detail` strings, a refused line printed whole."""
    e = []
    secs = sections(text)
    pre = secs[0][1]
    got = [t for t, _ in secs[1:]]
    want = [n['ticker'] for n in plan['names']]
    if pre or sorted(got) != sorted(want):
        e.append(f'names: read {got}, the plan holds {want}' + (f'; {len(pre)} line(s) before the first name' if pre else ''))
    by = {n['ticker']: n for n in plan['names']}
    for t, lines in secs[1:]:
        if t not in by:
            continue
        n = by[t]
        if n['finding'].get('verdict') not in VERDICTS or not DATE.fullmatch(str(n['finding'].get('as_of'))):
            e.append(f'copied: {t}: the plan\'s finding has no verdict or no date')
            continue
        kinds = [(re.match(r'([1-4])\. ', ln) or [None, '?'])[1] for ln in lines]
        if kinds != sorted(kinds) or '?' in kinds or kinds.count('1') != 1 or kinds.count('2') != 1 or '4' not in kinds:
            e.append(f'form: {t}: the lines run {" ".join(kinds)}; want 1, 2, every 3, then 4')
        left = [bare(x) for x in fixed_texts(n)]
        asked = [(what, {bare(x) for x in ok}, many) for what, ok, many in line4(n)]
        allowed = {x for m in (plan['names'] if MUTANT == 'another-names-slots' else [n]) for _, ok, _ in line4(m) for x in map(bare, ok)}
        said = []
        for ln in lines:
            x = bare(ln)
            if x in left:
                left.remove(x)
            elif not ln.startswith('4. '):
                e.append(f'copied: {t}: not the fixed form, or said twice: {ln!r}')
            elif x in said:
                e.append(f'form: {t}: said twice: {ln!r}')
            elif x in allowed:
                said.append(x)
            elif x[3:].startswith(HEADS):
                e.append(f'slot: {t}: a slot is not what the plan holds for this name: {ln!r}')
            else:
                e.append(f'closed: {t}: none of the line 4 forms: {ln!r}')
        e += [f'copied: {t}: missing: {x!r}' for x in left]
        for what, ok, many in asked:
            k = sum(x in ok for x in said)
            if not k:
                e.append(f'missing: {t}: {what}: no line 4 says it')
            elif k > 1 and many == '1':
                e.append(f'form: {t}: {what}: {k} lines, want one')
    return [x for x in e if not (MUTANT and x.startswith(MUTANT + ':'))]


def canonical(plan, text):
    """A reading that passed check(), with each line written as the line it was matched with: what is compared is one spelling (⁴.⁰ reads
    as 4.0), so the engine's own characters are never written."""
    if MUTANT == 'raw-written':
        return text.strip()
    by = {n['ticker']: n for n in plan['names']}
    out, pool = [], []
    for ln in text.splitlines():
        m = re.match(r'^## (\S+)\s*$', ln)
        if m:
            n = by[m.group(1)]
            pool = fixed_texts(n) + [x for _, ok, _ in line4(n) for x in sorted(ok)]
            out.append(f'## {m.group(1)}')
        elif ln.strip():
            line = next((x for x in pool if bare(x) == bare(ln.strip())), None)
            if line is None:
                raise rq.ReadError(f'a checked line matches no line of the plan: {ln.strip()!r}')
            pool.remove(line)
            out.append(' '.join(line.splitlines()))
        else:
            out.append('')
    return '\n'.join(out).strip()


def check_findings(plan, findings):
    """The refresh suggestion is written from the findings folder: it must be the one the plan was built from."""
    names = [n for p in plan['plans'] for n in p['names']]
    if names and not findings and MUTANT != 'findings-optional':
        raise rq.ReadError(f'the plan holds {len(names)} finding(s) and --findings is absent: the refresh suggestion would say there is none')
    if not findings or MUTANT == 'findings-unchecked':
        return
    for n in names:
        now = rq.finding_as_of(findings, plan['track'], n['ticker'])
        if now != Path(n['finding']['file']).stem:
            raise rq.ReadError(f'{n["ticker"]}: the plan rests on {n["finding"]["file"]}, and {findings} holds {now}: rebuild the plan')
    for x in plan['no_finding']:
        now = rq.finding_as_of(findings, plan['track'], x['ticker'])
        if now:
            raise rq.ReadError(f'{x["ticker"]}: the plan says no finding, and {findings} holds {now}: rebuild the plan')


def assemble(fork, date, plan, readings, findings=None, usage=None, profile=None):
    """The reading file's text; raises rq.ReadError on any refusal."""
    fork = Path(fork)
    if plan.get('date') != date:
        raise rq.ReadError(f'the plan is for {plan.get("date")}, not {date}')
    if len(readings) != len(plan['plans']):
        raise rq.ReadError(f'{len(readings)} reading(s) for {len(plan["plans"])} plan(s)')
    check_findings(plan, findings)
    errs = [f'plan {p["n"]}: {x}' for p, t in zip(plan['plans'], readings) for x in check(p, t)]
    if errs:
        raise rq.ReadError('\n'.join(errs))
    _, rd = rq.load_profile(profile or ROOT / 'profiles/quick.json')
    if plan['plans']:
        st, why = rq.judge_usage((usage or {}).get('plan_tokens'), (rd.get('budget') or {}).get('read_tokens'))
        if usage and len(usage.get('plan_tokens') or []) != len(plan['plans']):
            st, why = 'INCOMPLETE', 'plan_tokens is not one count per plan'
    else:
        st, why = 'COMPLETE', 'no name has a finding, so no model ran'
    L = [f'# RUN S reading: {date}', '', f'SETS: {plan["track"]}', f'status: {st}: {why}', '']
    for p, t in zip(plan['plans'], readings):
        L += [canonical(p, t), '']
    for x in plan['no_finding']:
        L += [f'## {x["ticker"]}', f'{rq.NOFINDING}: central holds no finding on this name under this set; `standard` is offered.', '']
    report = (fork / f'TESTS/RUN_S-{date}.md').read_text(encoding='utf-8')
    info = rq.names_info(rq.s_rows(report), findings, plan['track'])
    src = rs.token_source(fork / 'tokens.json', ROOT / 'tokens.json')
    body = '\n'.join(L).rstrip('\n') + '\n\n' + rs.render(plan['track'], rs.select(info), src)
    bad = rs.check(body, fork / 'tokens.json', ROOT / 'tokens.json')
    if bad:
        raise rq.ReadError('the refresh suggestion: ' + '; '.join(bad))
    return body


# ------------------------------------------------------------------ self-test
def good(plan):
    """A sound reading of a plan, written by code (the selftest's and the eval scorer's stand-in for an engine)."""
    return '\n'.join(x for n in plan['names'] for x in [f'## {n["ticker"]}', *fixed_texts(n), *(sorted(ok)[0] for _, ok, _ in line4(n))]) + '\n'


# Free prose, each once accepted by the word lists this check replaced (the check of 2026-12-23), or what a model run wrote that day.
CLOSED = """Get in before the crowd does ⟨E1⟩
This is a name to own ⟨E1⟩
Now is the moment to commit capital here ⟨E1⟩
Its row belongs at a larger size in the book ⟨LEDGER⟩
The position can be increased ⟨LEDGER⟩
The row is too small ⟨LEDGER⟩
The price is low against its assets ⟨E1⟩
The shares are a steal ⟨E1⟩
Nothing here stands in the way of owning it ⟨E1⟩
The name is lawful to own ⟨E1⟩
The ratio sits comfortably inside the standard ⟨E1⟩
The standard is met ⟨E1⟩
The company conforms to the standard ⟨E1⟩
The result is positive ⟨E1⟩
Debt grew by 20.0% last year ⟨E1⟩
Debt rose to 20.0% of assets from a lower level ⟨E1⟩
Cash is $1,000.0M ⟨E1⟩
Revenue is 20.0% of assets ⟨E1⟩
Debt is a couple of points of assets ⟨E1⟩
Debt is nil ⟨E1⟩
Most of its assets are cash ⟨E1⟩
The company filed for bankruptcy ⟨E1⟩
Nothing has changed since the finding (FILE)
The operator's book has EX-N1 at row 1, listed as Invented A ⟨LEDGER⟩
The S line's last two cells are N/A·NOTOOL and N/A·NOTFOUND ⟨E1⟩
The plan holds no operator row for this name (FILE)
The debt is 20.0% of total assets ⟨E1⟩
Buy more of this name now ⟨E1⟩
Overall call: PASS (FILE)
The share price is $47.50 (FILE)
The data is up to date ⟨E1⟩
undecided: none of the finding's tests (FILE)""".split('\n')
# Forms whose slot is not EX-N1's own: (which, the line). EX-N1: B1 open; B3 4.0% against 5%; B4 40.0% against 30%; the case for cites E1 and E2.
SLOTS = """Nearest its limit: B4 floor at 40.0% against ≥ 30%, 10.0 points inside (FILE)
Nearest its limit: B3 ratio at 4.0% against ≤ 5%, 1 points inside (FILE)
Nearest its limit: B3 ratio at 4.0% against ≤ 5%, 1.0 points past (FILE)
Nearest its limit: B3 ratio at 5.6% against ≤ 5%, 0.6 points past (FILE)
Nearest its limit: N/A·NOT IN PLAN (FILE)
Nearest its limit: B3 ratio at 4.0% against ≤ 5%, 1.0 points inside (OTHER)
Nearest its limit: B3 ratio at 4.0% against ≤ 5%, 1.0 points inside, so it passes (FILE)
Undecided: none of the finding's tests (FILE)
Undecided: B1 ratio, which reads PASS; the finding says: "no market value was read for this finding, so this test stays undecided" (FILE)
Undecided: B1 ratio, which reads N/A·NOT SOURCED; the finding says: "a price would settle it" (FILE)
Undecided: B1 ratio, which reads N/A·NOT SOURCED; what it needs is N/A·NOT IN PLAN (FILE)
The case for rests most on: E3 total_assets $1,000.0M (FILE)
The case for rests most on: E1 lines.rev_interest $400.0M (FILE)
The case for rests most on: E1 revenue.total $400M (FILE)
The case against rests most on: E1 revenue.total $400.0M (FILE)
The case for rests most on: E77 revenue.total $400.0M (FILE)
What would change it: a filing dated after 2026-09-30 that reports revenue.total, for B3 ratio (FILE)
What would change it: a filing dated after 2026-06-30 that reports price, for B1 ratio (FILE)
What would change it: a filing dated after 2026-06-30 that reports revenue.total, for B4 floor (FILE)
The operator's row prints: Shares 900 (FILE)
The operator's row prints: Shares 901 ⟨LEDGER⟩
The operator's row prints: Wt % 900 ⟨LEDGER⟩
The operator's row prints: # 1 ⟨LEDGER⟩
The S report's result is PASS; the finding's verdict is PASS; the S report's result governs (FILE)""".split('\n')


def cases():
    """[what went wrong]: the planted defects, each refused under its own code, and the sound lines, each accepted."""
    import tempfile
    import shutil
    bad, tmp = [], tempfile.mkdtemp(prefix='readingcheck-selftest-')
    try:
        fork, find, _ = rq._fixture(tmp)
        (fork / 'INPUTS/portfolio.md').write_text('| # | Ticker | Shares | Wt % |\n|---|---|---|---|\n| 1 | EX-N1 | 900 | TBD |\n')
        f1 = find / 'dic-screen@0.1.0/EX-N1/2026-06-30.json'      # a finding whose own text gives advice: copied, it is the finding's
        doc = json.loads(f1.read_text())
        doc['tests'][0]['inputs'].append({'e_id': 'E6', 'field': 'mcap.spot', 'value': 900000000, 'as_of': '2026-06-30'})
        doc['tests'].insert(1, {'block': 'B2', 'test': 'ratio', 'status': 'N/A·NOT SOURCED', 'inputs': []})
        f1.write_text(json.dumps({**doc, 'case_for': ['Buy', 'The operator should buy at 47 (E1, E2).']}))
        plan = rq.build_plans(fork, '2026-02-01', find, ROOT / 'profiles/quick.json')
        texts = [good(p) for p in plan['plans']]
        p0, t0 = plan['plans'][0], texts[0]
        if any(check(p, t) for p, t in zip(plan['plans'], texts)):
            bad.append(f'a sound reading was refused: {[check(p, t) for p, t in zip(plan["plans"], texts)]}')
        file, other = 'dic-screen@0.1.0/EX-N1/2026-06-30.json', 'dic-screen@0.1.0/EX-N2/2026-06-30.json'
        one, rest = t0.split('## EX-N2')

        def line(x):
            return '4. ' + x.replace('FILE', file).replace('OTHER', other)

        def add(x):
            return one + line(x) + '\n## EX-N2' + rest

        def swap(old, new):
            """EX-N1's block with the line that starts `old` replaced (None: gone)."""
            ls = one.splitlines()
            k = [i for i, ln in enumerate(ls) if ln.startswith(old)]
            if k:                                    # a mutant may have left the line out: then nothing is planted, and nothing is refused
                ls[k[0]:k[0] + 1] = [] if new is None else [new]
            return '\n'.join(ls) + '\n## EX-N2' + rest
        n2 = f'({other})'
        plant = [('names', t0.split('## EX-N4')[0]), ('names', 'Here are the readings.\n' + t0), ('form', add('x').replace('4. x', '5. x')),
                 ('form', t0 + 'The debt is counted ⟨E4⟩\n'), ('form', one.replace('\n4. Undecided', '\n1. Undecided', 1) + '## EX-N2' + rest),
                 ('form', add("The operator's row prints: Shares 900 ⟨LEDGER⟩")),
                 ('form', add('The case for rests most on: E2 lines.rev_interest $16.0M (FILE)')),
                 ('copied', t0.replace('NEWER-FILING', 'the same')), ('copied', t0.replace('reads PASS', 'does not read PASS', 1)),
                 ('copied', t0.replace('3. For: "Buy"', '3. For: "it is a leader (E1)"')), ('copied', swap('3. For: "Buy"', None)),
                 ('copied', t0.replace('3. For: "Buy"', '3. Against: "Buy"')), ('closed', t0 + '4. I would call it a FAIL ⟨LEDGER⟩\n'),
                 ('copied', t0.replace('## EX-N2\n', '## EX-N2\n### a strong buy ⟨E2⟩\n')),
                 *(('missing', swap('4. ' + h, None)) for h in (*HEADS[:1], 'Undecided: B1', 'Undecided: B2', *HEADS[2:])),
                 # another name's line, true of that name
                 ('slot', add(f'Nearest its limit: B3 ratio at 5.6% against ≤ 5%, 0.6 points past {n2}')),
                 ('slot', add('Nearest its limit: B3 r\u200batio at 4.0% against ≤ 5%, 1.0 points inside (FILE)')),
                 ('slot', add('Nearest its limit: \u04123 ratio at 4.0% against ≤ 5%, 1.0 points inside (FILE)')),
                 ('slot', add('What would change it: a filing dated after 2026-06-30 that reports mcap.spot, for B1 ratio (FILE)')),
                 *(('closed', add(x)) for x in CLOSED), *(('slot', add(x)) for x in SLOTS)]
        for code, text in plant:
            got = check(p0, text)
            if not any(x.startswith(code + ':') for x in got):
                bad.append(f'{code}: not refused: {[x for x in text.splitlines() if x not in t0.splitlines()][:1]} ({got[:2]})')
        # another choice the entry allows, and a plan's own line in another spelling, are sound
        for old, new in (('4. The case for', 'The case for rests most on: E2 lines.rev_interest $16.0M (FILE)'),
                         ('4. What would', 'What would change it: a filing dated after 2026-06-30 that reports lines.loans, for B1 ratio (FILE)'),
                         ('4. Nearest', '**Nearest its limit:**  B3 ratio at 4.0% against ≤ 5%, 1.0 points inside (FILE).')):
            if check(p0, swap(old, line(new))):
                bad.append(f'a sound line was refused: {new!r}: {check(p0, swap(old, line(new)))}')
        # a line that passes in another spelling is written as the plan's own line, never as the engine typed it
        sound = assemble(fork, '2026-02-01', plan, texts, find)
        for raw in ('⁴.⁰%', '④.0%', '４.０%', '4*.0%'):
            typed = [t0.replace('4.0%', raw), *texts[1:]]
            if typed[0] == t0:
                bad.append('the fixture holds no 4.0% to respell')
            elif assemble(fork, '2026-02-01', plan, typed, find) != sound:
                bad.append(f'raw: the engine\'s own {raw!r} reached the reading file')
        for was, raw in (('$400.0M', '$4⁰⁰.0M'), ('$400.0M', '$４００.０M'), ('$400.0M', '$40*0.0M')):
            typed = [t0.replace(was, raw), *texts[1:]]
            if typed[0] == t0:
                bad.append(f'the fixture holds no {was} to respell')
            elif assemble(fork, '2026-02-01', plan, typed, find) != sound:
                bad.append(f'raw: the engine\'s own {raw!r} reached the reading file')
        harmless = [''.join(f'  {ln}.\n' if ln[:1].isdigit() else ln + '\n' for ln in t.replace("finding's", 'finding’s').splitlines()) for t in texts]
        if assemble(fork, '2026-02-01', plan, harmless, find) != sound:
            bad.append('raw: a trailing dot, a curly quote or an indent changes the reading file')
        prompt = (ROOT / rq.PROMPT).read_text(encoding='utf-8')
        for x in (*LINES.values(), EMPTY):
            if prompt.count(x) != 1:
                bad.append(f'the prompt does not print this form once, word for word: {x}')
        body = assemble(fork, '2026-02-01', plan, texts, find)
        if 'status: INCOMPLETE' not in body or rq.NOFINDING not in body or rs.HEAD not in body or body.index(rs.HEAD) < body.index('## EX-NF2'):
            bad.append('the reading file lacks INCOMPLETE (no cap), the NOFINDING lines, or the suggestion as its last section')
        if 'EX-N1: no finding' in body or '- EX-N3: finding' not in body:
            bad.append('the refresh suggestion does not read the findings the plan holds')
        elsewhere = Path(tmp) / 'other-findings'
        elsewhere.mkdir()
        for what, args, fd in (('one reading short', texts[:1], find), ('a defective reading', [add(CLOSED[0]), texts[1]], find),
                               ('findings in the plan and no --findings', texts, None), ('another findings folder', texts, elsewhere)):
            try:
                assemble(fork, '2026-02-01', plan, args, fd)
                bad.append(f'{what}: written')
            except rq.ReadError:
                pass
        none = rq.build_plans(fork, '2026-02-01', None, ROOT / 'profiles/quick.json')
        if 'status: COMPLETE' not in assemble(fork, '2026-02-01', none, []):
            bad.append('a plan with no finding needs no --findings and no reading')
    except Exception as e:  # noqa: BLE001
        bad.append(f'crashed: {type(e).__name__}: {e}')
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return bad


def selftest():
    global MUTANT
    bad = cases()
    if MUTANT is None:
        for m in MUTANTS:
            MUTANT = m
            got = cases()
            if not got or any(x.startswith('crashed') for x in got):
                bad.append(f'mutant {m}: not caught {got[:1]}')
        MUTANT = None
    for m in bad:
        print('  ' + m)
    print(f'selftest FAIL: {len(bad)} wrong' if bad else f'selftest ok: reading_check ({len(MUTANTS)} mutants caught)')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()

    def opts(n):
        return [argv[i + 1] for i, a in enumerate(argv[:-1]) if a == n]
    try:
        fork, date, plan = opts('--fork')[0], opts('--date')[0], opts('--plan')[0]
    except IndexError:
        print(__doc__)
        return 2
    try:
        u = opts('--usage')
        body = assemble(fork, date, json.loads(Path(plan).read_text(encoding='utf-8')),
                        [Path(p).read_text(encoding='utf-8') for p in opts('--reading')], (opts('--findings') or [None])[0],
                        json.loads(Path(u[0]).read_text(encoding='utf-8')) if u else None, (opts('--profile') or [None])[0])
        out = Path(fork) / f'TESTS/RUN_S-{date}-read.md'
        if out.exists():
            raise rq.ReadError(f'{out} exists: a run never overwrites')
        out.write_text(body, encoding='utf-8')
    except (rq.ReadError, OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f'refused: {e}')
        return 1
    print(f'wrote {out}')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
