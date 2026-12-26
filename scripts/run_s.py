#!/usr/bin/env python3
"""scripts/run_s.py: the S job, `quick`'s numbers step (DESIGN.md §1.6, design/profiles.md §3). It calls no model at any step.

  run_s.py --fork DIR --date YYYY-MM-DD [--screen-dir DIR | --live] [--set dic-screen] [--offline] [--engine ID]
             [--price-pages INDEX.json]
             [--findings DIR] [--tokens FILE] [--baseline FILE]
  run_s.py --selftest [--mutant NAME]

Steps (design/profiles.md §3): 1 read the tickers from DIR/INPUTS/portfolio.md · 2 the SEC screen (`--live` runs
scripts/sec_balance_sheet_screen.py, four tickers per call, and needs SEC_USER_AGENT and the network; `--screen-dir` reads
screens already recorded, no network) · 4 screen_to_evidence.py · 3 prices, only when DIR/INPUTS/prices.csv exists: the
operator's closes, month ends from SEC fund filings and cover share counts (modules/input/prices-monthly/src/price_inputs.py;
`--price-pages INDEX.json` reads saved pages, `--offline` without it fetches nothing), else a market-value test is `N/A·NOTOOL`
· 5 criteria/evaluate.py over each company record · 6 verify_citations.py on the E-lines (skipped, and said so, under
`--offline`) · 7 write DIR/TESTS/RUN_S-<date>.md and append one row to DIR/LEDGER/run_log.md. It never commits and never
pushes: the S workflow (row 13l) does, with the scope guard's `S` row after it.

Fail closed: an unreadable portfolio, no ticker, a missing run log or a report that already exists is an error (exit 1) and
nothing is written; a run never overwrites a report. `--engine` is the reading pass's engine (none at launch of this part);
with none the report says `reading: not run (no engine)` and ends with the refresh suggestion (scripts/refresh_suggestion.py,
written by code; the reading pass itself is scripts/run_quick_read.py and never runs inside this job). That report's final text
goes through `refresh_suggestion.check` before it is written: a refusal is an error (exit 1), with no report and no log row.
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
sys.dont_write_bytecode = True     # a .pyc in the tree makes leak-sweep.sh exit 5
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / 'criteria'))
sys.path.insert(0, str(ROOT / 'modules/input/prices-monthly/src'))
import audit_count  # noqa: E402
import price_inputs as pin  # noqa: E402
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
            col = None                           # the table ended: only a table with its own Ticker column holds tickers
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


# Every open check the SEC screen can raise -> the market-value tests it leaves undecided. Undecided holds a PASS at
# BORDERLINE (and the set result with it); a FAIL stands, since each held check is about something that may be unread.
# The selftest reads the screen's source and fails on a check with no row here, or a row no check matches. A check this
# table does not know (a screen file from another version) holds both.
BOTH = ('B1', 'B2')
OPEN_CHECKS = (
    (r'^the first period column .* is nearly blank', BOTH),               # the figures may be another period's
    (r'does not equal the rows above it', BOTH),                          # a component may be missing, on either side
    (r'was treated as a subtotal because', BOTH),                         # a row left out of every sum
    (r'is captioned as a total but equals no run', ()),                   # counted: can only add to a sum
    (r'rows above it, but they are not all', ()),                         # counted as a line
    (r'printed after the last total, their concept nowhere', ()),         # counted, and the side then reconciles
    (r'printed after the statement\'s last total', ()),                   # a side that does not reconcile says so itself
    (r'no "Total assets" row', BOTH),
    (r'^asset rows sum to', ('B2',)),
    (r'^debt, lease and hybrid rows sum to', ('B1',)),
    (r'^liability rows sum to', ('B1',)),
    (r'^DEBT \$0', ('B1',)),                                         # the screen also marks the ticker as an error
    (r'^finance-lease XBRL lookup failed', ('B1',)),
    (r'^finance leases tagged in XBRL but printed inside', ()),           # added to the debt
    (r'^cash and securities are', ()),                                    # the illiquid-asset test, not B1 or B2
    (r'^interest expense is reported but no debt row', ('B1',)),
    (r'^no income statement found', ('B1',)),                             # the unread-debt alarm above could not run
    (r'share counts on the cover', ()),                                   # price_inputs refuses the market value
    (r'^the cover names depositary shares', ()),                          # the same
    (r'^a price was supplied but', ()),                                   # this job supplies no price to the screen
    (r'^the statement is in', ()),                                        # price_inputs refuses a non-dollar statement
    (r'IFRS captions', ()),                                               # price_inputs refuses a 20-F or 40-F
    (r'^the latest statement is .* days old', BOTH),
    (r'^read the note before counting', ()),                              # judged with and without the rows to read
)


def undecided(check):
    hits = [tests for rx, tests in OPEN_CHECKS if re.search(rx, check)]
    if not hits:
        return () if MUTANT == 'unknown-check-passes' else BOTH
    return tuple(t for t in BOTH if any(t in h for h in hits))


REVIEW_AS = {'asset': 'deposits_interest_bearing', 'liability': 'loans'}


def add_prices(prices, screens, recs, date, get, cache):
    """Step 3. Writes each read ticker's market values and price E-lines into its record -> {ticker: price result}."""
    src = pin.Source(get, cache) if get else None
    n = [sum(len(r['elines']) for r in recs), 0]

    def nxt(i, letter):
        def f():
            n[i] += 1
            return f'{letter}{n[i]}'
        return f
    out = {}
    for s, r in zip(screens, recs):
        if r['status'] != 'READ':
            continue
        if src is None:
            got = pin.none(r['ticker'], 'N/A·NOTFOUND (share counts and fund filings were not fetched: --offline, or no SEC_USER_AGENT)')
        else:
            got = pin.company({'ticker': r['ticker'], 'cik': s.get('cik'), 'name': s.get('company'), 'form': s.get('form'),
                               'currency': (s.get('balance_sheet') or {}).get('currency'),
                               'classes': len((s.get('shares_outstanding') or {}).get('values') or []), 'checks': r['checks']},
                              prices, date, src, nxt(0, 'E'), nxt(1, 'U'))
        out[r['ticker']] = got
        r['elines'] += got['elines'] + got['ulines']
        r['calcs'] += [{'name': name, 'expr': expr, 'value': v} for expr, name, v in got['calcs']]
        r['gaps'] = [g for g in r['gaps'] if not g.startswith('market-value tests:')]
        r['gaps'] += [f'market-value tests, {label}: {got[k]}' for label, k in (('spot', 'spot_why'), ('36-month average', 'avg_why')) if got[k]]
        r['company']['mcap'] = {k: got[v] for k, v in (('spot', 'spot'), ('avg_36m_month_end', 'avg')) if got[v] is not None}
    return out


def judge_priced(screens, recs, priced, verdicts, set_id, date):
    """B1 and B2 of each priced ticker, judged without and with the screen's rows still to read: a difference is BORDERLINE.
    A balance sheet over pin.SHEET_DAYS old at the run date holds both: a PASS becomes BORDERLINE, a FAIL stands."""
    import evaluate
    ev = evaluate.build([set_id], 'all', str(ROOT / 'criteria' / 'sets'))

    def read(company):
        res = ev.run(company)
        got = {t['block']: t['status'] for t in res['leads'][set_id].get('tests', []) if t['block'] in ('B1', 'B2')}
        return res['combined'], {b: got.get(b, 'N/A·NOTFOUND') for b in ('B1', 'B2')}
    for s, r in zip(screens, recs):
        if r['ticker'] not in priced:
            continue
        lines = dict(r['company']['lines'])
        for row in s.get('lines') or []:
            if row.get('class') == 'review' and row.get('side') in REVIEW_AS:
                k = REVIEW_AS[row['side']]
                lines[k] = lines.get(k, 0) + row['value']
        low, a = read(r['company'])
        high, b = read(dict(r['company'], lines=lines))
        if MUTANT == 'review-ignored':
            high, b = low, a
        merged = {k: a[k] if a[k] == b[k] else 'BORDERLINE' for k in a}
        total = low if low == high else 'BORDERLINE'
        held = {t for c in r['checks'] for t in undecided(c)} if MUTANT != 'open-check-passes' else set()
        old = pin.sheet_old(r['as_of'], date) if MUTANT != 'stale-sheet' else None
        if old:
            held |= set(BOTH)
            r['gaps'].append(f'market-value tests held, no PASS: {old}')
        for t in held:
            merged[t] = 'BORDERLINE' if merged[t] == 'PASS' else merged[t]
        if held:
            total = 'BORDERLINE' if total == 'PASS' else total
        verdicts[r['ticker']] = total
        priced[r['ticker']]['blocks'] = merged


def money(v):
    return f'${v / 1e6:,.1f}M'


def render(date, recs, verdicts, set_id, engine, verified, argv_note, chosen=True, live=False, verify=False, priced=None):
    ver = SET_VERSION[set_id]
    L = [f'# RUN S: {date}', '',
         f'SETS: {set_id}@{ver}' if chosen else f'SETS: {set_id}@{ver} (no set chosen: DIC applies, the default)',
         'TOOLS: ' + ' · '.join((['scripts/sec_balance_sheet_screen.py'] if live else []) + ['scripts/screen_to_evidence.py', 'criteria/evaluate.py']
                                 + (['modules/input/prices-monthly/src/price_inputs.py'] if priced is not None else [])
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
            'N/A·NOTOOL' if priced is None else 'see below', verdicts[r['ticker']]]) + ' |')
    if priced:
        L += ['', '## Market-value tests: market capitalisation at spot AND the 36-month average; both must pass', '',
              'A close marked [U..] in the evidence is from your own INPUTS/prices.csv: it has no URL and is not verified.', '',
              '| Ticker | Spot market cap | 36-month average | B1 debt | B2 interest-bearing |', '|---|---|---|---|---|']
        for tk, p in priced.items():
            cap = lambda v: f'{money(v)} ⟨CALC⟩' if v is not None else 'N/A·NOTFOUND'
            L.append(f'| {tk} | {cap(p["spot"])} | {cap(p["avg"])} | {p["blocks"]["B1"]} | {p["blocks"]["B2"]} |')
        said = [f'- {tk}, B1 and B2: {pin.assumption(p)}' for tk, p in priced.items()
                if any(not b.startswith('N/A') for b in p['blocks'].values()) and MUTANT != 'assumption-dropped']
        L += [''] + said if said else []
        named = [f'- {tk}: month ends read from the fund holding {p["holding"]}' for tk, p in priced.items() if p.get('holding')]
        L += [''] + named if named else []
    L += ['', '## Gaps (each typed; nothing here is a number)']
    for r in recs:
        for g in r['gaps']:
            L.append(f'- {r["ticker"]}: {g}')
    L += ['', '## EVIDENCE LOG', ''] + s2e.render_evidence(recs, sub=None).splitlines()[2:]
    return '\n'.join(L).rstrip() + '\n'


def run(fork, date, screen_dir=None, live=False, set_id=None, verify=True, engine=None, findings=None, fork_tokens=None, baseline=None,
        price_pages=None, price_get=None):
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
        screens = load_screens(tickers, d)
        recs = s2e.convert(screens)
        try:
            prices = pin.read_prices(fork / 'INPUTS/prices.csv')
        except pin.PriceFileError as e:
            raise RunError(f'INPUTS/{e}')
        priced = None
        if prices is not None:
            get = price_get
            if get is None and price_pages:
                index = json.loads(Path(price_pages).read_text(encoding='utf-8'))
                get = lambda u: (Path(price_pages).parent / index[u]).read_text(encoding='utf-8')
            elif get is None and verify and os.environ.get('SEC_USER_AGENT'):
                get = pin.sec_get(os.environ['SEC_USER_AGENT'])
            saved = bool(price_pages or price_get)
            priced = add_prices(prices, screens, recs, dt.date.fromisoformat(date), get, None if saved else fork / 'data/input.prices-monthly')
        text_ev = s2e.render_evidence(recs)
        errs = s2e.recheck_text(text_ev) if any(r['calcs'] for r in recs) else []
        if errs:
            raise RunError('the sums do not recheck from their E-lines: ' + '; '.join(errs))
        if priced is not None:
            rows = (fork / 'INPUTS/prices.csv').read_text(encoding='utf-8-sig').splitlines()
            errs = [e for r in recs for ln in r['elines'] for e in pin.eline_errors(ln, rows)]
            if errs:
                raise RunError('a price line does not match its source: ' + '; '.join(errs))
        verdicts = evaluate_all(recs, set_id)
        if priced:
            judge_priced(screens, recs, priced, verdicts, set_id, dt.date.fromisoformat(date))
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
                  chosen=chosen, live=not screen_dir, verify=verify, priced=priced)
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
    if not engine and MUTANT != 'refresh-unchecked':    # the final text, checked before anything is written (a reading: reading_check.py)
        errs = rs.check(body, ft, bl)
        if errs:
            raise RunError('the report does not end with a sound refresh suggestion, so it is not written and no run is logged: '
                           + '; '.join(errs))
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
        if MUTANT.startswith('refresh-') and MUTANT != 'refresh-unchecked':
            import refresh_suggestion
            refresh_suggestion.MUTANT = MUTANT            # the writer's planted fault; the check in run() must refuse it
    if '-h' in argv or '--help' in argv or not argv:
        print(__doc__)
        return 0 if argv else 2
    if '--selftest' in argv:
        return selftest()

    def opt(n, default=None):
        return argv[argv.index(n) + 1] if n in argv else default
    try:
        rep, row = run(opt('--fork'), opt('--date'), opt('--screen-dir'), '--live' in argv, opt('--set'),
                       '--offline' not in argv, opt('--engine'), opt('--findings'), opt('--tokens'), opt('--baseline'), opt('--price-pages'))
    except (RunError, s2e.InputError, OSError, TypeError) as e:
        print(f'error: {e}')
        return 1
    print(f'wrote {rep}\n{row}')
    return 0


def screen_checks():
    """the text of every check the SEC screen can raise, read from its source: each formatted value becomes `0`"""
    import ast
    import sec_balance_sheet_screen as sbs
    src = Path(sbs.__file__).read_text(encoding='utf-8')

    def text(n):
        if isinstance(n, ast.Constant):
            return str(n.value)
        if isinstance(n, ast.JoinedStr):
            return ''.join(text(v) for v in n.values)
        if isinstance(n, ast.BinOp):
            return text(n.left) + text(n.right)
        if isinstance(n, ast.Name) and n.id == 'alarm':
            return sbs.DEBT_ZERO
        return '0'
    out = []
    for f in ast.parse(src).body:
        if not isinstance(f, ast.FunctionDef) or f.name not in ('read_balance_sheet', 'screen', 'cover_checks'):
            continue
        name = 'out' if f.name == 'cover_checks' else 'checks'
        for n in ast.walk(f):
            if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in ('append', 'insert', 'extend') \
                    and isinstance(n.func.value, ast.Name) and n.func.value.id == name:
                out.append(text(n.args[-1]))
    return out + (['a check added by the selftest'] if MUTANT == 'new-check' else [])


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
    # step 3, on invented fund filings and counts: the review row decides B2, an unread debt holds a B1 PASS
    pw = tmp / 'priced'
    shutil.copytree(fx / 'screens', pw / 'screens')
    s = json.loads((pw / 'screens/EX-AAA.json').read_text())
    s.update(company='Ex Example Co.', cik=1)

    def priced_run(shares, checks=(), csv_edit=None, offline=False, **patch):
        g = fork()
        get, csv_text = pin.fake_world(dt.date(2026, 12, 1), shares=((2023, 6, 30, shares),))
        (g / 'INPUTS/prices.csv').write_text(csv_edit(csv_text) if csv_edit else csv_text)
        (pw / 'screens/EX-AAA.json').write_text(json.dumps(dict(s, checks=list(s['checks']) + list(checks), **patch)))
        rep, _ = run(g, '2026-12-01', screen_dir=pw / 'screens', verify=False, price_get=None if offline else get)
        return rep.read_text()

    def row(text):
        return next((ln for ln in text.splitlines() if ln.startswith('| EX-AAA | $')), '')
    try:
        t = priced_run(8_000_000)
        if not row(t).endswith('| FAIL | BORDERLINE |'):
            bad.append(f'the row to read must make B2 BORDERLINE: {row(t)!r}')
        if '- EX-AAA: month ends read from the fund holding EX EXAMPLE (CUSIP EX0000001)' not in t:
            bad.append('the report does not name the holding it read')
        if '[U1] tool=operator' not in t or 'quote="EX0000001 100.00 NS USD 5000.00"' not in t:
            bad.append('the report lacks its price evidence lines')
        t = priced_run(100_000_000)
        if not row(t).endswith('| PASS | PASS |'):
            bad.append(f'a large market cap passes B1 and B2: {row(t)!r}')
        if ('- EX-AAA, B1 and B2: assumes no split since the share count of 2026-09-25, or shortly before it if that cover still prints the old count; a reverse split you did not list, down to 2-for-3, '
                'would make a FAIL read PASS') not in t:
            bad.append('the split assumption is not printed beside a computed B1 and B2')
        for period, want in (('2026-05-15', '| PASS | PASS |'), ('2026-05-14', '| BORDERLINE | BORDERLINE |'), ('2024-12-31', '| BORDERLINE | BORDERLINE |')):
            t = priced_run(100_000_000, period=period)
            if not row(t).endswith(want) or ('tests held, no PASS' in t) != ('BORDER' in want):
                bad.append(f'a balance sheet of {period}: wanted {want} got {row(t)!r}')
        t = priced_run(1_000_000, period='2024-12-31')
        if not row(t).endswith('| FAIL | FAIL |'):
            bad.append(f'a FAIL on an old balance sheet stands: {row(t)!r}')
        t = priced_run(100_000_000, checks=['interest expense is reported but no debt row was classified'])
        if not row(t).endswith('| BORDERLINE | PASS |'):
            bad.append(f'an unread debt must hold the B1 PASS: {row(t)!r}')
        for check, want in (('liability rows sum to 30,000,000, Total liabilities is 900,000,000: a row was missed', '| BORDERLINE | PASS |'),
                            ('no income statement found — interest and revenue lines not read', '| BORDERLINE | PASS |'),
                            ('asset rows sum to 1, Total assets is 2: a row was missed', '| PASS | BORDERLINE |'),
                            ('a check no table knows', '| BORDERLINE | BORDERLINE |')):
            t = priced_run(100_000_000, checks=[check])
            if not row(t).endswith(want):
                bad.append(f'open check {check[:40]!r}: wanted {want} got {row(t)!r}')
        raised = screen_checks()
        for text in raised:
            if not any(re.search(rx, text) for rx, _ in OPEN_CHECKS):
                bad.append(f'the screen raises a check with no row in OPEN_CHECKS: {text[:80]!r}')
        for rx, _ in OPEN_CHECKS:
            if not any(re.search(rx, text) for text in raised):
                bad.append(f'no check of the screen matches the OPEN_CHECKS row {rx!r}')
        t = priced_run(8_000_000, offline=True)
        if 'were not fetched' not in t or '| EX-AAA | N/A·NOTFOUND | N/A·NOTFOUND |' not in t:
            bad.append('--offline with a price file must print the reason, not a figure')
        if 'assumes no split' in t:
            bad.append('the split assumption is printed beside tests that were not computed')
    except Exception as e:  # noqa: BLE001
        bad.append(f'a priced run failed: {type(e).__name__}: {e}')
    refuse('a price file with no header', lambda: priced_run(1, csv_edit=lambda c: c.replace('# currency: USD\n', '')))
    # the refresh check on the report this job writes: a sound one with a measured figure is written; each planted fault of the
    # writer is refused, with no report and no log row
    import refresh_suggestion as rs
    tk = tmp / 'refresh-tokens.json'
    tk.write_text(json.dumps({'tokens': 'tokens/1', 'runs': [rs._run_file(i, 4000) for i in range(3)]}))

    def refresh_run(plant):
        g = fork()
        before = (g / 'LEDGER/run_log.md').read_text()
        saved, rs.MUTANT = rs.MUTANT, plant or rs.MUTANT
        try:
            run(g, '2026-02-06', screen_dir=fx / 'screens', verify=False, fork_tokens=tk, baseline=tk)
            err = None
        except RunError as e:
            err = str(e)
        finally:
            rs.MUTANT = saved
        return err, (g / 'TESTS/RUN_S-2026-02-06.md').exists(), (g / 'LEDGER/run_log.md').read_text() != before
    err, wrote, logged = refresh_run(None)
    if err or not (wrote and logged):
        bad.append(f'a run with a sound refresh suggestion was not written: {err}')
    for plant in ('refresh-dropped', 'refresh-unsourced', 'refresh-runs-itself'):
        err, wrote, logged = refresh_run(plant)
        if 'refresh suggestion' not in (err or '') or wrote or logged:
            bad.append(f'{plant}: not refused before the write (error {err!r}, report written {wrote}, run logged {logged})')
    shutil.rmtree(tmp, ignore_errors=True)
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: run_s')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
