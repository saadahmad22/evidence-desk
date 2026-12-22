#!/usr/bin/env python3
"""scripts/run_s.py: the S job, `quick`'s numbers step (DESIGN.md §1.6, design/profiles.md §3). It calls no model at any step.

  run_s.py --fork DIR --date YYYY-MM-DD [--screen-dir DIR | --live] [--set dic-screen] [--offline] [--engine ID]
             [--findings DIR] [--tokens FILE] [--baseline FILE]
  run_s.py --selftest [--mutant NAME]

Steps (design/profiles.md §3): 1 read the tickers from DIR/INPUTS/portfolio.md · 2 the SEC screen (`--live` runs
scripts/sec_balance_sheet_screen.py, four tickers per call, and needs SEC_USER_AGENT and the network; `--screen-dir` reads
screens already recorded, no network) · 3 prices: none read here, so a market-value test is `N/A·NOTOOL` · 4 screen_to_evidence.py
· 5 criteria/evaluate.py over each company record · 6 verify_citations.py on the E-lines (skipped, and said so, under
`--offline`) · 7 write DIR/TESTS/RUN_S-<date>.md and append one row to DIR/LEDGER/run_log.md. It never commits and never
pushes: the S workflow (row 13l) does, with the scope guard's `S` row after it.

Fail closed: an unreadable portfolio, no ticker, a missing run log or a report that already exists is an error (exit 1) and
nothing is written; a run never overwrites a report. `--engine` is the reading pass's engine (none at launch of this part);
with none the report says `reading: not run (no engine)` and ends with the refresh suggestion (scripts/refresh_suggestion.py,
written by code; the reading pass itself is scripts/run_quick_read.py and never runs inside this job).
"""
import datetime as dt
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / 'criteria'))
import audit_count  # noqa: E402
import screen_to_evidence as s2e  # noqa: E402

MUTANT = None
SET_VERSION = {'dic-screen': '0.1.0'}
TICKER = re.compile(r'^[A-Z0-9][A-Z0-9.-]*$')
SET_TOKEN = re.compile(r'^([a-z0-9][a-z0-9+-]*)@(\d+\.\d+\.\d+)$')


class RunError(Exception):
    pass


def read_tickers(fork):
    p = Path(fork) / 'INPUTS/portfolio.md'
    try:
        text = p.read_text(encoding='utf-8')
    except OSError as e:
        raise RunError(f'{p}: unreadable ({type(e).__name__}); an S run with no portfolio is an error')
    col, out = None, []
    for ln in text.splitlines():
        if not ln.strip().startswith('|'):
            continue
        cells = [c.strip() for c in ln.strip().strip('|').split('|')]
        if col is None:
            if 'Ticker' in cells:
                col = cells.index('Ticker')
            continue
        if set(''.join(cells)) <= set('-: '):
            continue
        if col < len(cells):
            t = cells[col].strip('`* ').upper()
            if TICKER.match(t) and t not in out:
                out.append(t)
    if not out:
        raise RunError(f'{p}: no tickers read (a table with a Ticker column and at least one row is required)')
    return out


def sets_max():
    try:
        return int(json.loads((ROOT / 'profiles/quick.json').read_text(encoding='utf-8'))['sets']['max'])
    except (OSError, ValueError, KeyError, TypeError):
        raise RunError('profiles/quick.json: sets.max unreadable; the number of sets cannot be checked, so the run stops')


from setup_check import FALLBACK, read_sets_value  # noqa: E402  one definition of the none-chosen mark, shared with setup_check


def read_sets(fork):
    """The fork's `SETS:` line in INPUTS/standard.md -> the list of (id, version), or None when there is no such line.
    Refuses a value it cannot read, a set this job does not know, a version it does not hold, or more sets than quick allows."""
    try:
        text = (Path(fork) / 'INPUTS/standard.md').read_text(encoding='utf-8')
    except OSError:
        return None
    state, val = read_sets_value(text)                         # THE shared reader (setup_check.py): the first SETS: line decides
    if state == 'placeholder':
        raise RunError(f'INPUTS/standard.md SETS: {val!r} is still a placeholder (onboarding unfinished); the run stops')
    if state == 'missing':
        return None
    notes = re.findall(r'\(([^)]*)\)', val)
    fallback = any(FALLBACK in n for n in notes)
    if 'no set chosen' in val and not fallback:
        raise RunError(f'INPUTS/standard.md SETS: {val!r} says "no set chosen" without the full mark {FALLBACK!r}; the run stops')
    for n in notes:
        if FALLBACK not in n:
            raise RunError(f'INPUTS/standard.md SETS: carries a note this job cannot read ({n!r}); the run stops')
    toks = [t.strip() for t in re.sub(r'\([^)]*\)', '', val).split(',') if t.strip()]
    got = []
    for t in toks:
        m = SET_TOKEN.match(t)
        if not m:
            raise RunError(f'INPUTS/standard.md SETS: {t!r} is not <id>@<version>; the run stops')
        got.append((m.group(1), m.group(2)))
    if not got:
        raise RunError('INPUTS/standard.md has a SETS: line with no set on it; the run stops')
    if fallback and MUTANT != 'fallback_dropped':
        if got != [('dic-screen', SET_VERSION.get('dic-screen'))]:
            raise RunError(f'INPUTS/standard.md SETS: carries the no-set mark but names {got}; the run stops')
        return 'fallback'
    if len(got) > sets_max() and MUTANT != 'sets_over_max':
        raise RunError(f'INPUTS/standard.md SETS: names {len(got)} sets; the quick profile allows {sets_max()}')
    for sid, ver in got:
        if sid not in SET_VERSION:
            raise RunError(f'SETS: {sid}@{ver} is not a set this job knows (it knows {sorted(SET_VERSION)})')
        if SET_VERSION[sid] != ver:
            raise RunError(f'SETS: {sid}@{ver}: this job holds {sid}@{SET_VERSION[sid]}')
    return got


def screen_live(tickers, tmp):
    if not os.environ.get('SEC_USER_AGENT'):
        raise RunError('--live needs SEC_USER_AGENT ("<your name or organisation> <your contact email>")')
    for i in range(0, len(tickers), 4):                         # four instruments per pass
        r = subprocess.run([sys.executable, '-B', str(HERE / 'sec_balance_sheet_screen.py'), *tickers[i:i + 4], '--out-dir', tmp],
                           capture_output=True, text=True)
        if r.returncode not in (0, 1):                          # 1 = a ticker errored: recorded in its own file
            raise RunError(f'the SEC screen failed (exit {r.returncode}): {r.stderr[-300:]}')
    return Path(tmp)


def load_screens(tickers, d):
    out = []
    for t in tickers:
        f = Path(d) / f'{t}.json'
        if not f.is_file():
            out.append({'ticker': t, 'error': 'no screen file for this ticker'})
            continue
        try:
            out.append(json.loads(f.read_text(encoding='utf-8')))
        except (OSError, ValueError) as e:
            raise RunError(f'{f}: unreadable ({type(e).__name__})')
    return out


def evaluate_all(recs, set_id):
    import evaluate
    ev = evaluate.build([set_id], 'all', str(ROOT / 'criteria' / 'sets'))
    out = {}
    for r in recs:
        if r['company'] is None:
            out[r['ticker']] = 'N/A·NOFILING'
        else:
            out[r['ticker']] = ev.run(r['company'])['combined']
    return out


def money(v):
    return f'${v / 1e6:,.1f}M'


def render(date, recs, verdicts, set_id, engine, verified, argv_note, chosen=True, live=False, verify=False):
    ver = SET_VERSION[set_id]
    L = [f'# RUN S: {date}', '',
         f'SETS: {set_id}@{ver}' if chosen else f'SETS: {set_id}@{ver} (no set chosen: DIC applies, the default)',
         'TOOLS: ' + ' · '.join((['scripts/sec_balance_sheet_screen.py'] if live else []) + ['scripts/screen_to_evidence.py', 'criteria/evaluate.py']
                                 + (['scripts/verify_citations.py'] if verify else [])) + '; '
         'no model was called at any step (the S job uses none)',
         f'CITATIONS: {verified}',
         'reading: not run (no engine)' if not engine else f'reading: engine {engine} named; the reading pass is a separate run',
         f'RUN INPUT: {argv_note}', '',
         '## Screen: sums and ratios are of TOTAL ASSETS, information only; DIC divides by market capitalisation',
         '', '| Ticker | As of | Total assets | Debt counted | Debt ÷ total assets | Interest-bearing ÷ total assets | Market-value tests | Set result |',
         '|---|---|---|---|---|---|---|---|']
    for r in recs:
        if r['status'] != 'READ':
            L.append(f'| {r["ticker"]} | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOFILING | N/A·NOTOOL | {verdicts[r["ticker"]]} |')
            continue
        c = {x['name']: x for x in r['calcs']}
        eids = {e.split(']')[0][1:]: e for e in r['elines']}
        ta = r['ta_id']
        debt = c.get('debt_total')
        dr, ir = c.get('debt_numerator_over_total_assets'), c.get('interest_bearing_over_total_assets')
        gv = lambda x: x['value']
        L.append('| ' + ' | '.join([
            r['ticker'], r['as_of'], f'{money(r["company"]["total_assets"])} ⟨{ta}⟩',
            f'{money(gv(debt))} ⟨CALC⟩' if debt else 'N/A·NOROWS',
            f'{100 * gv(dr):.1f}% ⟨CALC⟩' if dr else 'N/A·NOROWS',
            f'{100 * gv(ir):.1f}% ⟨CALC⟩' if ir else 'N/A·NOROWS',
            'N/A·NOTOOL', verdicts[r['ticker']]]) + ' |')
    L += ['', '## Gaps (each typed; nothing here is a number)']
    for r in recs:
        for g in r['gaps']:
            L.append(f'- {r["ticker"]}: {g}')
    L += ['', '## EVIDENCE LOG', ''] + s2e.render_evidence(recs, sub=None).splitlines()[2:]
    return '\n'.join(L).rstrip() + '\n'


def run(fork, date, screen_dir=None, live=False, set_id=None, verify=True, engine=None, findings=None, fork_tokens=None, baseline=None):
    fork = Path(fork)
    if not re.match(r'^\d{4}-\d{2}-\d{2}$', date or ''):
        raise RunError('--date must be YYYY-MM-DD (never inferred)')
    sets = read_sets(fork)
    if MUTANT == 'ignore_sets':
        sets = None
    if sets == 'fallback':                       # the fork says none was chosen: DIC applies, and the report says so
        if set_id is not None and MUTANT != 'set_beside_mark':
            raise RunError(f'--set {set_id} is refused beside the no-set mark: the fork says none was chosen, so DIC applies')
        sets = None
    chosen = sets is not None
    if chosen:
        if set_id is not None and set_id != sets[0][0]:
            raise RunError(f'--set {set_id} disagrees with the fork SETS: {sets[0][0]}')
        set_id = sets[0][0]
    else:
        set_id = set_id or 'dic-screen'          # no SETS: line: none chosen, DIC applies (profile sets.none_chosen)
    if set_id not in SET_VERSION:
        raise RunError(f'set {set_id!r} is not one this job knows')
    report, log = fork / f'TESTS/RUN_S-{date}.md', fork / 'LEDGER/run_log.md'
    if report.exists() and MUTANT != 'overwrite':
        raise RunError(f'{report} exists: a run never overwrites a report')
    if not log.is_file():
        raise RunError(f'{log} is missing: the run log row has nowhere to go')
    if not (screen_dir or live):
        raise RunError('say where the screens come from: --screen-dir DIR (recorded) or --live')
    tickers = read_tickers(fork)
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(screen_dir) if screen_dir else screen_live(tickers, tmp)
        recs = s2e.convert(load_screens(tickers, d))
        text_ev = s2e.render_evidence(recs)
        errs = s2e.recheck_text(text_ev) if any(r['calcs'] for r in recs) else []
        if errs:
            raise RunError('the sums do not recheck from their E-lines: ' + '; '.join(errs))
        verdicts = evaluate_all(recs, set_id)
        verified = 'not run (--offline); the E-lines are unverified against the filings'
        if verify:
            cites = Path(tmp) / 'citations.json'
            r = subprocess.run([sys.executable, '-B', str(HERE / 'evidence_to_citations.py'), '/dev/stdin', '--out', str(cites)],
                               input=text_ev, capture_output=True, text=True)
            if r.returncode != 0:
                raise RunError('the E-lines do not convert to citations: ' + r.stdout[-300:])
            r = subprocess.run([sys.executable, '-B', str(HERE / 'verify_citations.py'), str(cites)], capture_output=True, text=True)
            if r.returncode != 0:
                raise RunError(f'verify_citations.py exit {r.returncode}: the run is INCOMPLETE, nothing written. {r.stdout[-300:]}')
            verified = 'every E-line URL re-fetched and its quote found (verify_citations.py exit 0)'
    body = render(date, recs, verdicts, set_id, engine, verified, 'screens recorded' if screen_dir else 'live SEC screen',
                  chosen=chosen, live=not screen_dir, verify=verify)
    if not engine:                               # no reading pass ran: the refresh suggestion ends this report (§1.6), written by code
        import refresh_suggestion as rs, run_quick_read as rq
        track = f'{set_id}@{SET_VERSION[set_id]}'
        info = rq.names_info(rq.s_rows(body), findings, track)
        ft = fork_tokens or (fork / 'tokens.json')
        bl = baseline or (ROOT / 'tokens.json')
        body = body.rstrip('\n') + '\n\n' + rs.render(track, rs.select(info), rs.token_source(ft, bl))
    c = audit_count.count(body)
    body += '\n' + audit_count.audit_line(c) + '\n'
    if audit_count.rederive(body) and any(x[4] for x in audit_count.rederive(body)):
        raise RunError('the AUDIT line does not rederive from the report')
    report.parent.mkdir(parents=True, exist_ok=True)
    report.write_text(body, encoding='utf-8')
    na = sum(r['status'] != 'READ' for r in recs)
    row = (f'| {date} | S-{date} | S (script) | none (no model) | {audit_count.rate(c):.1f}% | n/a | '
           f'{na} not read (N/A·NOFILING) | {len(tickers)} tickers, set {set_id}@{SET_VERSION[set_id]}, reading not run |')
    with log.open('a', encoding='utf-8') as fh:
        if not log.read_text(encoding='utf-8').endswith('\n'):
            fh.write('\n')
        fh.write(row + '\n')
    return report, row


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
        s2e.MUTANT = {'sums': 'invented'}.get(MUTANT)
    if '--selftest' in argv:
        return selftest()

    def opt(n, default=None):
        return argv[argv.index(n) + 1] if n in argv else default
    try:
        rep, row = run(opt('--fork'), opt('--date'), opt('--screen-dir'), '--live' in argv, opt('--set'),
                       '--offline' not in argv, opt('--engine'), opt('--findings'), opt('--tokens'), opt('--baseline'))
    except (RunError, s2e.InputError, OSError, TypeError) as e:
        print(f'error: {e}')
        return 1
    print(f'wrote {rep}\n{row}')
    return 0


def selftest():
    bad = []
    import shutil
    fx = ROOT / 'scripts/fixtures/run_s'
    tmp = Path(tempfile.mkdtemp())

    def fork():
        d = tmp / f'f{len(list(tmp.iterdir()))}'
        shutil.copytree(fx / 'fork', d)
        return d

    f = fork()
    try:
        rep, row = run(f, '2026-12-01', screen_dir=fx / 'screens', verify=False)
        text = rep.read_text()
        for want in ('EX-AAA', 'reading: not run (no engine)', 'N/A·NOFILING', 'N/A·NOTOOL', 'AUDIT (whole run)',
                     'no model was called'):
            if want not in text:
                bad.append(f'report lacks {want!r}')
        if audit_count.rederive(text) and any(x[4] for x in audit_count.rederive(text)):
            bad.append('the AUDIT line does not rederive')
        if 'S-2026-12-01' not in (f / 'LEDGER/run_log.md').read_text():
            bad.append('no run log row')
    except Exception as e:  # noqa: BLE001
        bad.append(f'good run failed: {e}')
    try:
        run(f, '2026-12-01', screen_dir=fx / 'screens', verify=False)
        bad.append('a second run overwrote a report')
    except RunError:
        pass

    def refuse(name, fn):
        try:
            fn()
            bad.append(f'{name}: not refused')
        except (RunError, s2e.InputError):
            pass
    g = fork()
    (g / 'INPUTS/portfolio.md').unlink()
    refuse('missing portfolio', lambda: run(g, '2026-12-02', screen_dir=fx / 'screens', verify=False))
    g = fork()
    (g / 'INPUTS/portfolio.md').write_text('no table here\n')
    refuse('no tickers', lambda: run(g, '2026-12-02', screen_dir=fx / 'screens', verify=False))
    g = fork()
    (g / 'LEDGER/run_log.md').unlink()
    refuse('missing run log', lambda: run(g, '2026-12-02', screen_dir=fx / 'screens', verify=False))
    refuse('no date', lambda: run(fork(), 'today', screen_dir=fx / 'screens', verify=False))
    refuse('no screen source', lambda: run(fork(), '2026-12-02', verify=False))
    broken = tmp / 'broken'
    broken.mkdir()
    (broken / 'EX-AAA.json').write_text('{nope')
    refuse('unreadable screen file', lambda: run(fork(), '2026-12-02', screen_dir=broken, verify=False))
    def std_fork(line):
        g = fork()
        (g / 'INPUTS/standard.md').write_text(line)
        return g
    g = std_fork('SETS: dic-screen@0.1.0\n')
    try:
        rep2, _ = run(g, '2026-12-03', screen_dir=fx / 'screens', verify=False)
        t = rep2.read_text()
        if 'SETS: dic-screen@0.1.0\n' not in t or 'no set chosen' in t:
            bad.append('a fork SETS: line is not what the report prints')
        if 'sec_balance_sheet_screen' in t or 'verify_citations' in t:
            bad.append('the TOOLS line names a tool that did not run')
        if 'no set chosen' not in rep.read_text():
            bad.append('no SETS: line must print "no set chosen"')
    except Exception as e:  # noqa: BLE001
        bad.append(f'a SETS: line run failed: {e}')
    try:
        rep3, _ = run(std_fork('SETS: dic-screen@0.1.0 (no set chosen: DIC applies, the default)\n'), '2026-12-04',
                      screen_dir=fx / 'screens', verify=False)
        if 'no set chosen' not in rep3.read_text():
            bad.append('a fork SETS: line with the no-set mark must print "no set chosen"')
    except Exception as e:  # noqa: BLE001
        bad.append(f'the no-set-mark run failed: {e}')
    try:
        rep4, _ = run(std_fork(f'SETS: dic-screen@0.1.0 ({FALLBACK}; set at onboarding)\n'), '2026-12-05',
                      screen_dir=fx / 'screens', verify=False)
        if 'no set chosen' not in rep4.read_text():
            bad.append('a no-set mark with extra text inside its parentheses must print "no set chosen"')
    except Exception as e:  # noqa: BLE001
        bad.append(f'the extra-text no-set-mark run failed: {e}')
    refuse('partial mark', lambda: run(std_fork('SETS: dic-screen@0.1.0 (no set chosen)\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    refuse('unknown note', lambda: run(std_fork('SETS: dic-screen@0.1.0 (none chosen)\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    refuse('placeholder SETS', lambda: run(std_fork('SETS: <pending q.11>\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    refuse('unknown set', lambda: run(std_fork('SETS: aaoifi-ss21@0.1.0\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    refuse('over max', lambda: run(std_fork('SETS: dic-screen@0.1.0, dic-screen@0.1.0\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    refuse('unreadable SETS', lambda: run(std_fork('SETS: dic-screen\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    refuse('wrong version', lambda: run(std_fork('SETS: dic-screen@9.9.9\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    refuse('--set beside the no-set mark', lambda: run(std_fork('SETS: dic-screen@0.1.0 (no set chosen: DIC applies, the default)\n'), '2026-12-03',
                                                       screen_dir=fx / 'screens', verify=False, set_id='dic-screen'))
    refuse('placeholder above a filled SETS line (the shared reader never skips to the next)',
           lambda: run(std_fork('SETS: <pending q.11>\nSETS: dic-screen@0.1.0\n'), '2026-12-03', screen_dir=fx / 'screens', verify=False))
    shutil.rmtree(tmp, ignore_errors=True)
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: run_s')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
