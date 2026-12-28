#!/usr/bin/env python3
"""scripts/run_s.py: the S job, `quick`'s numbers step (DESIGN.md §1.6, design/profiles.md §3). It calls no model at any step.

  run_s.py --fork DIR --date YYYY-MM-DD [--screen-dir DIR | --live] [--set dic-screen|dic-screen-plain|derayah-opportunistic] [--offline] [--engine ID]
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

A set whose B1 and B2 divide by TOTAL ASSETS (derayah-opportunistic) needs no share price: step 3 does not run and INPUTS/prices.csv
is not read, and the same holds that a priced set gets (`hold`) apply to its B1, B2 and set result. This set reads the latest AUDITED
report, so --live asks the screen for the annual one; it counts every lease as debt, so B1 is also judged with the rows a lease or
another debt may sit in (`MAY_HOLD_DEBT`), and a PASS that those rows could turn is BORDERLINE.

A set whose B1 and B2 divide by the market value at the LAST CLOSE ONLY (dic-screen-plain, the template's reading and not DIC's)
runs step 3 like DIC's. The last close alone decides, and no close is `N/A·NOTFOUND`. The 36-month average and both ratios on it are
printed as a WARNING line that decides nothing (`on_average`), and the line says when a test would not pass on the average.

What a company does is not in its statements. DIR/INPUTS/business/<TICKER>.business.json, where there is one, is a reading of the annual
report's business section that `business_reading.py check` accepted: the engine gets it, the report prints what it names, and its quotes
become E-lines, so step 6 looks them up in the filing again. A reading of another annual report than the one screened, one filed before
last year, and one not asked about an activity the set tests are not used, and the report says so. Without a reading the report says that nobody read the business.
<TICKER>.revenue.json beside it, where there is one, is a reading of the same report's revenue rows that `revenue_reading.py check` accepted: a set
that limits a share of revenue fails on what the rows hold at least, and the rows and the shares are printed, each amount an E-line.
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
import business_reading as br  # noqa: E402
import revenue_reading as rr  # noqa: E402
import price_inputs as pin  # noqa: E402
import screen_to_evidence as s2e  # noqa: E402

MUTANT = None
SET_VERSION = {'dic-screen': '0.1.0', 'dic-screen-plain': '0.1.0', 'derayah-opportunistic': '0.1.0'}
AUDITED = {'derayah-opportunistic'}         # the set's own words: "the latest audited report" (DRYO-C4)
# a liability row the screen files under `other` whose caption does not say what is inside: an operating lease, a supply-chain
# finance balance or a related party's loan may be in it, and this set counts all three
MAY_HOLD_DEBT = re.compile(r'\b(other|accrued|payables?|affiliates?|related part|(?:long-term|non-?current) liabilities)', re.I)
TICKER = re.compile(r'^[A-Z0-9][A-Z0-9.-]*$')
SET_TOKEN = re.compile(r'^([a-z0-9][a-z0-9+-]*)@(\d+\.\d+\.\d+)$')


class RunError(Exception):
    pass


def sec_words(cause):
    """what a person is told when the SEC refuses or does not answer: whose answer it was, what to look at, what to do next"""
    if '(429)' in cause or 'too many requests from this internet address' in cause:      # a 403 whose own page names the rate
        return ('The SEC refused the request: too many requests from your internet address. It is the SEC\'s answer, and nothing is wrong '
                'with your setup. Try again in an hour')
    if '(403)' in cause:
        return ('The SEC refused the request (403). It does so when SEC_USER_AGENT is not a name and a contact address, or after too many '
                'requests from your internet address. Look at SEC_USER_AGENT first; if it is right, nothing is wrong with your setup. Try again later')
    return 'The SEC did not answer. Check that this computer is online, then try again later'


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


def screen_live(tickers, tmp, annual=False):
    if not os.environ.get('SEC_USER_AGENT'):
        raise RunError('--live needs SEC_USER_AGENT ("<your name or organisation> <your contact email>")')
    for i in range(0, len(tickers), 4):                         # four instruments per pass
        r = subprocess.run([sys.executable, '-B', str(HERE / 'sec_balance_sheet_screen.py'), *tickers[i:i + 4], '--out-dir', tmp]
                           + (['--annual'] if annual else []),
                           capture_output=True, text=True)
        # 1 = a ticker errored, recorded in its own file; with a file missing the script itself stopped, and that is no "no filing"
        if r.returncode not in (0, 1) or (MUTANT != 'outage-is-nofiling' and any(not (Path(tmp) / f'{t}.json').is_file() for t in tickers[i:i + 4])):
            said = r.stderr.strip()                             # the screen's own last word, whole; else the end of what it wrote
            cause = next((x for x in reversed(said.splitlines()) if x.startswith('STOPPED: ') and MUTANT != 'refusal-cut'), said[-300:])
            if r.returncode == 3 and MUTANT != 'refusal-unexplained':       # 3 = the SEC refused or did not answer
                raise RunError(f'{sec_words(cause)}. No report was written. (What the screen said: {cause})')
            raise RunError(f'the SEC screen failed (exit {r.returncode}), nothing was written, run again later: {cause}')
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
            out[r['ticker']] = r['status']
        else:
            out[r['ticker']] = ev.run(r['company'])['combined']
    return out


# Every open check the SEC screen can raise -> the market-value tests it leaves undecided. Undecided holds a PASS at
# BORDERLINE (and the set result with it); a FAIL stands, since each held check is about something that may be unread.
# The selftest reads the screen's source and fails on a check with no row here, or a row no check matches. A check this
# table does not know (a screen file from another version) holds both. A row's third item, where there is one, is what it
# holds for a set that divides by total assets (the second is for a set that divides by market value); its comment says why.
BOTH = ('B1', 'B2')
OPEN_CHECKS = (
    (r'^the first period column .* is nearly blank', BOTH),               # the figures may be another period's
    (r'does not equal the rows above it', BOTH),                          # a component may be missing, on either side
    (r'which was not read as a number', BOTH),                            # a printed amount that is in no sum
    (r'was treated as a subtotal because', BOTH),                         # a row left out of every sum
    (r'is captioned as a total but equals no run', ()),                   # counted: can only add to a sum
    (r'rows above it, but they are not all', ()),                         # counted as a line
    (r'printed after the last total, their concept nowhere', ()),         # counted, and the side then reconciles
    (r'printed after the statement\'s last total', ()),                   # a side that does not reconcile says so itself
    (r'no "Total assets" row', BOTH),
    (r'^asset rows sum to', ('B2',), BOTH),                          # by total assets: the total read may be the wrong one, and it is B1's base too
    (r'^debt, lease and hybrid rows sum to', ('B1',)),
    (r'^liability rows sum to', ('B1',)),
    (r'^DEBT \$0', ('B1',)),                                         # the screen also marks the ticker as an error
    (r'^finance-lease XBRL lookup failed', ('B1',)),
    (r'^finance leases tagged in XBRL but printed inside', ()),           # added to the debt
    (r'^life insurance is tagged in this filing, no row shows it', ('B2',)),   # with an amount it is a row to read, judged both ways
    (r'^a lease row was taken whole', ()),                                # counted: it can only add to the debt
    (r'^cash and securities are', ()),                                    # the illiquid-asset test, not B1 or B2
    (r'^interest expense is reported but no debt row', ('B1',)),
    (r'^no income statement found', ('B1',)),                             # the unread-debt alarm above could not run
    (r'share counts on the cover', ()),                                   # price_inputs refuses the market value
    (r'^the cover names depositary shares', ()),                          # the same
    (r'^a price was supplied but', ()),                                   # this job supplies no price to the screen
    (r'^the statement is in', ()),                                        # price_inputs refuses a non-dollar statement; by total assets
                                                                          # both sides of a ratio are in that one currency
    (r'IFRS captions', (), BOTH),                                         # price_inputs refuses a 20-F or 40-F; no price is used by total
                                                                          # assets, so a row the reader did not recognise must hold here
    (r'^the latest statement is .* days old', BOTH),
    (r'^read the note before counting', ()),                              # judged with and without the rows to read
)


def set_values(set_id):
    """the set's own B1 and B2 values, from its blocks.json"""
    p = ROOT / 'criteria/sets' / set_id / SET_VERSION[set_id] / 'blocks.json'
    try:
        return {v['block']: v for v in json.loads(p.read_text(encoding='utf-8'))['values'] if v['block'] in BOTH}
    except (OSError, ValueError, KeyError, TypeError):
        raise RunError(f'{p}: unreadable')


def by_total_assets(set_id):
    """True: B1 and B2 both divide by total assets (no price). False: neither does. One of each is refused: not built."""
    got = {v.get('denominator') == 'total_assets' for v in set_values(set_id).values()}
    if len(got) != 1:
        raise RunError(f'set {set_id}: B1 and B2 do not divide by one kind of base; this job does not run it')
    return got.pop()


def close_only(set_id):
    """True: B1 and B2 divide by the market value at the last close only, so the 36-month average decides nothing."""
    return all(v.get('denominator') == 'market_cap' and v.get('windows') == ['spot'] for v in set_values(set_id).values())


def bad_quotes(said, cites):
    """The quotes the checker did not find, each with its page: no report is written, so the error is the only place that can name them."""
    lines = [x.split() for x in said.splitlines()]
    ids = [x[0] for x in lines if len(x) > 2 and x[2] in ('NOT-FOUND', 'PARTIAL')]
    if not ids or MUTANT == 'bad-quote-unnamed':
        return ''
    by = {c.get('id'): c for c in json.loads(Path(cites).read_text(encoding='utf-8'))['citations']}
    named = [f'"{str(by[i].get("quote"))[:160]}" on {by[i].get("url")}' for i in ids[:5] if i in by]
    return f'{len(ids)} quote(s) not found on their page: ' + '; '.join(named) + ('; and more' if len(ids) > 5 else '') + '. '


def short(caption):
    """A row's name for a list: a long one ends before its bracket, never in the middle of a date."""
    return caption if len(caption) <= 70 or MUTANT == 'caption-whole' else caption.split(' (')[0][:70]


def undecided(check, total=False):
    hits = [row[-1] if total else row[1] for row in OPEN_CHECKS if re.search(row[0], check)]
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


def sheet_old(screen, period, date, set_id):
    """why B1 and B2 are held for the accounts they were read from, or None"""
    if set_id not in AUDITED:
        return pin.sheet_old(period, date)
    import sec_balance_sheet_screen as sbs
    if screen.get('form') not in sbs.ANNUAL_FORMS and MUTANT != 'unaudited-passes':
        return f'the balance sheet is from a {screen.get("form") or "filing with no form named"}, and this set reads the latest audited (annual) report'
    try:
        age = (date - dt.date.fromisoformat(period)).days
    except (TypeError, ValueError):
        return f'the balance sheet has no readable period ({period!r})'
    return None if 0 <= age <= sbs.ANNUAL_DAYS else (f'the annual balance sheet is of {period}, {age} days before the run date {date} '
                                                     f'(0 to {sbs.ANNUAL_DAYS} is current)')


def hold(screens, recs, tickers, verdicts, set_id, date):
    """B1 and B2 of each ticker in `tickers`, judged without and with the screen's rows still to read: a difference is BORDERLINE.
    An open check (OPEN_CHECKS), or a balance sheet over pin.SHEET_DAYS old at the run date, turns a PASS into BORDERLINE; a FAIL
    stands. The one place these holds are applied, for a priced set and a total-assets one. -> {ticker: {'B1': .., 'B2': ..}}"""
    import evaluate
    ev = evaluate.build([set_id], 'all', str(ROOT / 'criteria' / 'sets'))
    total_set = by_total_assets(set_id)
    off = total_set and MUTANT == 'holds-need-price'        # the planted fault: the holds left to the path that has prices
    tests_word = 'balance-sheet' if total_set else 'market-value'

    def read(company):
        res = ev.run(company)
        tests = res['leads'][set_id].get('tests', [])
        got = {t['block']: t['status'] for t in tests if t['block'] in BOTH}
        unread = list(dict.fromkeys(t['block'] for t in tests if t['status'].startswith(OPEN)))
        return res['combined'], {b: got.get(b, 'N/A·NOTFOUND') for b in BOTH}, unread
    names = {x['id']: x['test'] for x in json.loads((ROOT / 'criteria/blocks.json').read_text(encoding='utf-8'))['blocks']}
    out = {}
    for s, r in zip(screens, recs):
        if r['ticker'] not in tickers:
            continue
        lines = dict(r['company']['lines'])
        for row in s.get('lines') or []:
            if row.get('class') == 'review' and row.get('side') in REVIEW_AS:
                k = REVIEW_AS[row['side']]
                lines[k] = lines.get(k, 0) + row['value']
        inside = [row for row in s.get('lines') or [] if row.get('side') == 'liability' and row.get('class') == 'other'
                  and row['value'] > 0 and MAY_HOLD_DEBT.search(row.get('caption') or '')] if total_set and MUTANT != 'inside-ignored' else []
        for row in inside:
            lines['operating_lease'] = lines.get('operating_lease', 0) + row['value']
        low, a, unread = read(r['company'])
        high, b, _ = read(dict(r['company'], lines=lines))
        if MUTANT == 'review-ignored' or off:
            high, b = low, a
        merged = {k: a[k] if a[k] == b[k] else 'BORDERLINE' for k in a}
        total = low if low == high else 'BORDERLINE'
        by = {t: [c for c in r['checks'] if t in undecided(c, total_set)] for t in BOTH if MUTANT != 'open-check-passes'}
        held = {t for t in by if by[t]}
        old = sheet_old(s, r['as_of'], date, set_id) if MUTANT != 'stale-sheet' else None
        if old:
            held |= set(BOTH)
            r['gaps'].append(f'{tests_word} tests held, no PASS: {old}')
        for k in BOTH:
            if a[k] != b[k] and MUTANT != 'reason-dropped':
                still = [short(row['caption']) for row in s.get('lines') or [] if row.get('class') == 'review' and row['value']
                         and row.get('side') == ('liability' if k == 'B1' else 'asset')]
                r['gaps'].append(f'{k}: the rows still to read change the result ({a[k]} without them, {b[k]} with them): BORDERLINE'
                                 + (f'. Read: {"; ".join(still)}' if still else ''))
        if total_set:
            if 'deposits_interest_bearing' not in r['company']['lines']:      # no company holds no cash: the row was not read
                held.add('B2')
                r['gaps'].append('B2 held, no PASS: no cash or interest-bearing row was counted, so the statement was not read whole')
            if a['B1'] != b['B1'] and inside:
                r['gaps'].append('B1: a lease or another debt may be inside ' + ', '.join(row['caption'] for row in inside)
                                 + ': read the notes on leases, on supplier finance and on related parties')
        if off:
            held = set()
        for t in sorted(t for t in held if merged[t] == 'PASS' and MUTANT != 'reason-dropped'):
            why = '; '.join(f'"{re.split(" — |: ", c)[0][:110]}"' for c in by.get(t, []))
            r['gaps'].append(f'{t} held, no PASS: ' + (f'by the screen check {why}' if why else 'see the holds listed for this name'))
        for t in held:
            merged[t] = 'BORDERLINE' if merged[t] == 'PASS' else merged[t]
        if held:
            total = 'BORDERLINE' if total == 'PASS' else total
        r['unread'] = [f'{k} ({names[k]})' for k in unread]           # said once every test is decided: `open_tests`
        verdicts[r['ticker']] = total
        out[r['ticker']] = merged
    return out


def market_ratios(screen, rec, vals, cap):
    """{'B1': (low, high), 'B2': ..}: each test's rows over one market value; high counts the rows still to read and the set's open rows"""
    lines, more = rec['company']['lines'], dict(rec['company']['lines'])
    for row in screen.get('lines') or []:
        if row.get('class') == 'review' and row.get('side') in REVIEW_AS:
            k = REVIEW_AS[row['side']]
            more[k] = (more.get(k) or 0) + row['value']
    out = {}
    for b in BOTH:
        opened = vals[b].get('open_lines') or {}
        sure = vals[b]['numerator_lines'] + (opened.get('lines', []) if str(opened.get('interim', '')).startswith('counted') else [])
        every = vals[b]['numerator_lines'] + opened.get('lines', [])
        out[b] = tuple(sum(max(src.get(k) or 0, 0) for k in keys) / cap for src, keys in ((lines, sure), (more, every)))
    return out


def pc(v, limit):
    """one decimal, four where the ratio is at the limit's edge"""
    return f'{100 * v:.{4 if abs(v - limit) < 0.001 else 1}f}%'


def judge_priced(screens, recs, priced, verdicts, set_id, date):
    """`hold` for the priced tickers of a market-value set."""
    for t, blocks in hold(screens, recs, priced, verdicts, set_id, date).items():
        priced[t]['blocks'] = blocks
    vals = set_values(set_id)
    for s, r in zip(screens, recs):
        if r['ticker'] in priced:
            p = priced[r['ticker']]
            p['ratios'] = {k: market_ratios(s, r, vals, p[k]) for k in ('spot', 'avg') if p[k]}


def on_average(screens, recs, priced, set_id, date):
    """For a set that decides on the last close: B1 and B2 judged once more with the 36-month average in the close's place, under the
    same holds. It decides nothing: only the WARNING line reads it. -> {ticker: {'blocks': .., 'ratios': {'B1': (low, high), ..}}}"""
    have = {t for t, p in priced.items() if p['avg'] is not None}
    shadow = [dict(r, gaps=[], company=dict(r['company'], mcap={'spot': priced[r['ticker']]['avg']})) if r['ticker'] in have else r
              for r in recs]
    blocks = hold(screens, shadow, have, {}, set_id, date)
    vals, out = set_values(set_id), {}
    for s, r in zip(screens, recs):
        if r['ticker'] not in have:
            continue
        out[r['ticker']] = {'blocks': blocks[r['ticker']], 'ratios': market_ratios(s, r, vals, priced[r['ticker']]['avg'])}
    return out


def warning_lines(priced, average, set_id):
    """the WARNING line of each priced name under a set that decides on the last close: the average and what it would say"""
    vals = set_values(set_id)
    lim = {b: vals[b]['threshold'] for b in BOTH}
    out = []
    for tk, p in priced.items():
        head = f'- WARNING (decides nothing), {tk}: '
        if p['avg'] is None:
            out.append(head + f'the 36-month average market value could not be computed: {p["avg_why"]}. So this report cannot say '
                       'whether a recent price rise hides debt or cash.')
            continue
        a = average[tk]
        shown = {b: (pc(lo, lim[b]) if pc(lo, lim[b]) == pc(hi, lim[b]) else f'between {pc(lo, lim[b])} and {pc(hi, lim[b])}') for b, (lo, hi) in a['ratios'].items()}
        said = []
        for b in BOTH:
            close, avg = p['blocks'][b], a['blocks'][b]
            if avg == 'FAIL' and close != 'FAIL':
                said.append(f'{b} is {close} at the last close and would FAIL on the average.')
            elif avg == 'BORDERLINE' and close == 'PASS':
                said.append(f'{b} is PASS at the last close and would be BORDERLINE on the average.')
        if MUTANT == 'warning-dropped' and said:
            continue
        out.append(head + f'the 36-month average market value is {money(p["avg"])} ⟨CALC⟩. On it, B1 debt is {shown["B1"]} ⟨CALC⟩ '
                   f'and B2 interest-bearing is {shown["B2"]} ⟨CALC⟩ (each must be below {100 * vals["B1"]["threshold"]:.0f}%). '
                   f'On the average: B1 {a["blocks"]["B1"]}, B2 {a["blocks"]["B2"]}.'
                   + (' ' + ' '.join(said) if said else ''))
    return out


def on_total_assets(screens, recs):
    """Step 4's record, restated for a set that divides by total assets: no price gap, no DIC wording, and the two ratios the set
    tests, B1 (every debt, hybrid and lease row, operating leases included) and B2 (all cash and interest-bearing rows), each a
    ⟨CALC⟩ over the E-lines."""
    for s, r in zip(screens, recs):
        if r['status'] != 'READ':
            continue
        r['currency'] = (s.get('balance_sheet') or {}).get('currency')
        gaps = r['gaps']
        r['gaps'] = [g for g in gaps if not g.startswith(('market-value tests:', 'not counted: '))]
        c = {x['name']: x for x in r['calcs']}
        r['calcs'] = [x for x in r['calcs'] if x['name'] != 'debt_numerator_over_total_assets']
        # screen_to_evidence.py prints an operating lease as an E-line and says in a gap that DIC does not count it
        ids = {m.group(1) for g in gaps for m in [re.search(r'\[(E\d+)\] is an operating lease', g)] if m}
        leases = [(e, int(re.search(r' value=(-?\d+) ', ln).group(1))) for ln in r['elines'] for e in [ln[1:].split(']')[0]] if e in ids]
        if MUTANT == 'lease-left-out':
            leases = []
        if leases:
            r['company']['lines']['operating_lease'] = sum(v for _, v in leases)
        ta, old = r['company']['total_assets'], c.get('debt_numerator_over_total_assets')
        terms = (re.findall(r'E\d+(?:\*E\d+)*', old['expr'].split('/')[0]) if old else []) + [e for e, _ in leases]
        if terms:
            r['calcs'].append({'name': 'b1_debt_and_leases_over_total_assets', 'expr': f'({"+".join(terms)})/{r["ta_id"]}',
                               'value': (old['value'] if old else 0) + sum(v for _, v in leases) / ta})


def money(v, currency=None):
    return f'{"$" if currency in (None, "USD") else currency + " "}{v / 1e6:,.1f}M'


def b7_of(set_id):
    import evaluate
    return evaluate.build([set_id], 'all', str(ROOT / 'criteria' / 'sets')).sets[set_id].values.get('B7') or {}


def why_unused(screen, said, set_id, year):
    """None, or why a checked reading says nothing about this run's company: a wrong reading must never clear a test"""
    import sec_balance_sheet_screen as sbs
    acc = said['section']['accession']
    if screen.get('form') in sbs.ANNUAL_FORMS and screen.get('accession') not in (None, acc) and MUTANT != 'business-other-report':
        return f'it is of filing {acc}, and the annual report screened here is {screen["accession"]}'
    if 2000 + int(acc[11:13]) < year - 1 and MUTANT != 'business-old':
        return f'filing {acc} was made in 20{acc[11:13]}: read the newest annual report'
    missing = br.main_business(b7_of(set_id).get('entries')) - set(said['asked'])
    if missing and MUTANT != 'business-unasked':
        return 'the reader was not asked about ' + ', '.join(sorted(missing)) + ': make a new sheet and read again'
    return None


def add_business(screens, recs, folder, set_id, year):
    """What the checked readings in `folder` say, put into the records of the names they are of -> {ticker: {main, lines, b7} or {unused}}.
    Runs before the prices, whose E-ids go on from the last line written here."""
    out, n = {}, sum(len(r['elines']) for r in recs)
    for i, (s, r) in enumerate(zip(screens, recs)):
        f = Path(folder, f'{r["ticker"]}.business.json')
        if r['status'] != 'READ' or not f.exists():
            if r['status'] == 'READ' and Path(folder, f'{r["ticker"]}.revenue.json').exists() and MUTANT != 'rows-alone-silent':
                r['gaps'].append('the reading of its revenue rows is not used: no checked reading of its business stands beside it (business_reading.py check)')
            continue
        try:
            new, said = s2e.with_business(r, folder), json.loads(f.read_text(encoding='utf-8'))
            named = said['company']['described_lines']
            words = {k: said['quotes'][k] for k in ['main_activity', *named]}
            if not re.fullmatch(r'\d{10}-\d{2}-\d{6}', said['section']['accession']) or not isinstance(said['asked'], list) \
                    or not all(isinstance(q, str) and q.strip() for q in words.values()) or not {said['company']['main_activity'], *named} <= {'other', br.UNCLEAR, *br.PLAIN}:
                raise ValueError('a field is empty or unknown')
        except s2e.InputError as e:
            raise RunError(f'INPUTS/business/{e}')
        except (ValueError, KeyError, TypeError, AttributeError) as e:
            raise RunError(f'INPUTS/business/{f.name} is not a file that business_reading.py check wrote ({type(e).__name__}: {e})')
        why = why_unused(s, said, set_id, year)
        rows_file = Path(folder, f'{r["ticker"]}.revenue.json')
        if why:
            found = [k for k in dict.fromkeys([said['company']['main_activity'], *named]) if k not in ('other', br.UNCLEAR)]
            if found and MUTANT != 'business-unused-silent':           # "not read" must not hide what an older reading saw
                why += '. It named: ' + '; '.join(br.PLAIN[k] for k in found)
            out[r['ticker']] = {'unused': why}
            r['gaps'].append(f'the reading of its business{" and the one of its revenue rows are" if rows_file.exists() else " is"} not used: {why}')
            continue
        ids = {}
        for q in dict.fromkeys(words.values()):
            n += 1
            ids[q] = f'E{n}'
            mod = s2e.MODULE if MUTANT != 'business-unverifiable' else 'business_reading.py'
            r['elines'].append(f'[E{n}] tool=reading module={mod} kind=filing access=public url={said["url"]} quote="{q.replace(chr(34), chr(39))}" '
                               f'claim={"+".join(k for k in words if words[k] == q)} subject={r["ticker"]} as_of=20{said["section"]["accession"][11:13]}')
        recs[i] = new
        out[r['ticker']] = {'filed': '20' + said['section']['accession'][11:13], 'main': (said['company']['main_activity'], ids[words['main_activity']]), 'lines': [(k, ids[words[k]]) for k in named],
                            'b7': s2e.judge(new, set_id).get('B7') if br.reading_tests(b7_of(set_id).get('entries')) else None}
        if rows_file.exists() and MUTANT != 'rows-ignored':
            n = add_revenue_rows(new, out[r['ticker']], rows_file, set_id, n)
    return out


def add_revenue_rows(rec, b, file, set_id, n):
    """The revenue rows of the same report, put beside its business reading: an E-line for the total, for each row that holds a listed activity
    and for each row between segments, a ⟨CALC⟩ for every share, and what the set makes of them (B7 and B3). -> the last E number used"""
    try:
        got = s2e.with_revenue(rec, file.parent)
        rows, total = got['revenue_rows'], got['revenue_rows']['revenue']['total']
        held, less = [x for x in rows['rows'] if x['holds']], rows['less']
        if not total > 0 or not isinstance(rows['total_printed'], str) or not all(isinstance(x['printed'], str) and isinstance(x['value'], (int, float)) for x in [*held, *less]) \
                or not {a for x in held for a in x['holds']} <= set(br.PLAIN):
            raise ValueError('a field is empty or unknown')
        ids = []
        for x in [{'printed': rows['total_printed'], 'value': total}, *held, *less]:
            n += 1
            ids.append(f'E{n}')
            rec['elines'].append(s2e.eline(ids[-1], rows['url'], re.sub('[\u200b\\s]+', ' ', x['printed']).strip(), x['value'], rec['ticker'], rows['period'][1]))
        minus, by, shares = ids[1 + len(held):], {}, []
        for x, e in zip(held, ids[1:]):
            classes = {c for a in x['holds'] for c in rr.REG[a]['revenue_classes']}
            for c in classes:
                by.setdefault(c, ([], []))[1].append(e)
                if not x['part'] and len(classes) == 1:
                    by[c][0].append(e)
        for c, (sure, all_) in by.items():
            ends = []
            for end, es, v in (('at_least', sure + (minus if sure else []), rows['at_least'][c]), ('at_most', all_, rows['at_most'][c])):
                if v:                                          # zero needs no sum: no row is known to be wholly this, or the rows between segments may be all of it
                    rec['calcs'].append({'name': f'{c}_{end}_over_revenue', 'expr': f'({"+".join(es)})/{ids[0]}', 'value': v / total})
                ends.append(v / total if v else 0)
            shares.append((c, *ends))
        together = []                                          # rows of several listed activities and nothing else: how much is which nobody said
        for g in rows['shared']:
            es = [e for x, e in zip(held, ids[1:]) if not x['part'] and sorted({c for a in x['holds'] for c in rr.REG[a]['revenue_classes']}) == g['lines']]
            rec['calcs'].append({'name': '_and_'.join(g['lines']) + '_together_over_revenue', 'expr': f'({"+".join(es)})/{ids[0]}', 'value': g['value'] / total})
            together.append((g['lines'], g['value'] / total, es))
    except s2e.InputError as e:
        raise RunError(f'INPUTS/business/{e}')
    except (ValueError, KeyError, TypeError, AttributeError) as e:
        raise RunError(f'INPUTS/business/{file.name} is not a file that this version of revenue_reading.py check wrote ({type(e).__name__}: {e})')
    found = s2e.judge(got, set_id)
    b['rows'] = {'total': (total, ids[0]), 'held': [(dict(x, whole=e in {i for v in by.values() for i in v[0]}), e) for x, e in zip(held, ids[1:])], 'count': len(rows['rows']), 'shares': shares, 'together': together, 'money': rec.get('currency'),
                 'B3': found.get('B3'), 'B7': found.get('B7'), 'end': rows['period'][1]}
    b['share_asked'] = str(b['b7']).startswith('N/A')            # the business reading alone left it to a share
    b['by_rows'] = b['b7'] != 'FAIL' and found.get('B7') == 'FAIL'
    if b['b7'] is not None:
        b['b7'] = found.get('B7')
    return n


def rows_decide(business, verdicts, decided, recs):
    """What the revenue rows settle: a FAIL on B3 or B7 fails the set. Between the limits, or a pass, the test stays on the list of what is
    open, in its own words: the set result was made before the rows were read, and this job never prints a PASS from them."""
    say = {'BORDERLINE': 'its revenue rows lie on both sides of the limit', 'PASS': 'its revenue rows are under the limit; the set result does not count them'}
    for r in recs:
        rows = business.get(r['ticker'], {}).get('rows')
        for t in ('B3', 'B7') if rows else ():
            if rows[t] == 'FAIL' and MUTANT != 'rows-fail-dropped':
                verdicts[r['ticker']] = 'FAIL'
                decided.setdefault(r['ticker'], {})[t] = 'FAIL'
            elif rows[t] in say:
                r['unread'] = [f'{t} ({say[rows[t]]})' if x.startswith(t + ' ') else x for x in r.get('unread') or []]


def rows_section(recs, business):
    """the revenue rows a reader ruled on, and the share each activity brings"""
    got = [(r['ticker'], business[r['ticker']]['rows']) for r in recs if business.get(r['ticker'], {}).get('rows')]
    if not got or MUTANT == 'rows-silent':
        return []
    L = ['', '## What share of revenue it brings (rows of the annual report)', '',
         'The rows add up to the total, checked by code; what each one holds was read by a person or a model. A row that holds other sales too counts as nothing in "at least" and whole in '
         '"at most". The set fails on "at least" alone. Interest income is in none of these shares.', '',
         '| Ticker | Activity | At least | At most | From these rows |', '|---|---|---|---|---|']
    for t, x in got:
        for c, low, high in x['shares']:
            caps = [r['caption'] for r, _ in x['held']]
            name = lambda r: (r['caption'] if r['caption'] and caps.count(r['caption']) == 1 else r['member']).replace('|', '/')      # "Products" of four segments: say which
            of = '; '.join(f'{name(r)} {money(r["value"], x["money"])} ⟨{e}⟩{"" if r["whole"] else " in part" if r["part"] else " shared"}'
                           for r, e in x['held'] if any(c in rr.REG[a]['revenue_classes'] for a in r['holds']))
            L.append(f'| {t} | {c[4:].replace("_", " ")} | {f"{100 * low:.1f}% ⟨CALC⟩" if low else "0: no row is known to be wholly this"} | {100 * high:.1f}% ⟨CALC⟩ | {of} |')
        if not x['shares']:
            L.append(f'| {t} | none of the listed activities | | | all {x["count"]} rows, revenue {money(x["total"][0], x["money"])} ⟨{x["total"][1]}⟩ |')
    L.append('')
    for t, x in got:
        for lines, share, es in x['together'] if MUTANT != 'rows-shared-unsaid' else ():
            L += [f'- {t}: {100 * share:.1f}% ⟨CALC⟩ of revenue ({", ".join(f"⟨{e}⟩" for e in es)}) is in rows that hold only {" and ".join(c[4:].replace("_", " ") for c in lines)}, and how much is '
                  'which was not said. A test fails on them only where it fails however they are divided.', '']
        for b in ('B3', 'B7'):
            if x[b] in ('FAIL', 'BORDERLINE') and MUTANT != 'rows-result-unsaid':
                L += [f'- **{t}: {b} is {x[b]} on these rows**' + ('.' if x[b] == 'FAIL' else ': under the limit at least, over it at most. Find out how much of the rows ' + ('in part or shared' if x['together'] else 'in part') + ' it is.'), '']
    return L[:-1]


def what_is_open(b, b7):
    """after a line of business the set names: what decides it. A set that asks for the main business is not asked for a share."""
    if b.get('rows') and b['share_asked'] and MUTANT != 'rows-unsaid':
        return f'What share of its revenue that is stands below: B7 is {b7}' + (', since something this test counts is in no revenue row, such as interest income.' if b7 == 'ACTIVITY-UNRESOLVED' else '.')
    if MUTANT != 'business-share-always':
        if b7 == s2e.CLEARED or b7 == 'PASS':
            return ('This set asks what the main business is, and the reader says it is none of those, so B7 does not fail it. What that line earns belongs in the '
                    'income test (B3): this job counts interest income only, so read that amount.')
        if b7 == 'ACTIVITY-UNRESOLVED':
            return ('B7 is held, not passed: ' + ('find out which line is the main business.' if b['main'][0] == br.UNCLEAR else
                                                  'the set\'s own words leave open whether they name this business, and no share of revenue settles that.'))
    return 'B7 is open, not passed: read what share of its revenue that is.'


def business_section(recs, business, set_id):
    """what the companies do, as read; and in every report who still has to be read, since no test above looks at it"""
    read = [r['ticker'] for r in recs if r['status'] == 'READ']
    left = [t for t in read if 'main' not in business.get(t, {})]
    if not read or MUTANT == 'business-silent':
        return []
    L = ['', '## What the companies do (B7)', '']
    if len(left) < len(read):
        L += ['Read in the annual report by a person or a model; the quotes were checked by code, the judgement was not.', '',
              '| Ticker | Annual report read | Main business, as read | Lines of business the reader named | B7 |', '|---|---|---|---|---|']
        for t in read:
            b = business.get(t, {})
            if 'main' in b:
                (main, eid), other = b['main'], [x for x in b['lines'] if x[0] != b['main'][0]]
                L.append(f'| {t} | filed {b["filed"]} | {br.UNCLEAR_WORDS if main == br.UNCLEAR else br.PLAIN.get(main, "none of the listed activities")} ⟨{eid}⟩ | '
                         + ('; '.join(f'{br.PLAIN[k]} ⟨{e}⟩' for k, e in other) or ('no other' if main != 'other' else 'none')) + ' | '
                         + (b['b7'] or 'not tested: decide it yourself') + ' |')
        L.append('')
        tested = br.reading_tests(b7_of(set_id).get('entries'))
        hit = {t: list(dict.fromkeys(k for k in [b['main'][0], *(k for k, _ in b['lines'])] if k in tested)) for t, b in business.items() if 'main' in b}
        for t in (t for t in read if hit.get(t) and business[t]['b7'] != 'FAIL' and MUTANT != 'business-hit-unsaid'):
            main = business[t]['main'][0] == hit[t][0]
            L += [f'- **{t}: the reader named {"as its main business" if main else "as a line of business"} what this set excludes or may exclude** ({"; ".join(br.PLAIN[k] for k in hit[t])}). '
                  + what_is_open(business[t], business[t]['b7']), '']
        for t in (t for t in read if business.get(t, {}).get('b7') == 'FAIL' and MUTANT != 'business-hit-unsaid'):
            if business[t].get('by_rows'):
                L += [f'- **{t} fails this set on the share of revenue an excluded activity brings** (the table below), whatever the ratios above say.', '']
                continue
            L += [f'- **{t} fails this set on its main business** ({br.PLAIN[business[t]["main"][0]]}), whatever the ratios above say.', '']
        if not tested:
            L += [f'No code applies this set\'s business test. Its words are in `criteria/sets/{set_id}/{SET_VERSION[set_id]}/standard.md`: hold each line named here against them.', '']
    if left:
        L += [f'- **Not read: {", ".join(left)}.** The tests above look at statements only, so a bank or a brewer can pass them. Read the business '
              'before you rely on any PASS (SETUP.md, "what the company\'s business is").']
    return (L if L[-1] else L[:-1]) + rows_section(recs, business)


def screen_table(recs, verdicts, set_id, blocks, business=()):
    """the table of a total-assets set: each ratio beside its limit (from blocks.json) and its result"""
    vals = set_values(set_id)
    lim = {b: f'{vals[b]["comparator"]} {100 * vals[b]["threshold"]:.3f}%' for b in BOTH}

    def pc(calc, b):                                      # one decimal, four where the ratio is at the limit's edge
        if calc is None:
            return 'N/A·NOROWS'
        near = abs(calc['value'] - vals[b]['threshold']) < 0.001
        return f'{100 * calc["value"]:.{4 if near else 1}f}% ⟨CALC⟩'
    head = ('## Screen: B1 and B2 divide by TOTAL ASSETS' if MUTANT != 'market-sentence' else
            '## Screen: sums and ratios are of TOTAL ASSETS, information only; DIC divides by market capitalisation')
    L = [head, '', 'Both come from the balance sheet alone: no share price is used.', '',
         f'| Ticker | As of | Total assets | B1 debt ÷ total assets (limit {lim["B1"]}) | B1 | '
         f'B2 cash and interest-bearing ÷ total assets (limit {lim["B2"]}) | B2 | Set result |',
         '|---|---|---|---|---|---|---|---|']
    for r in recs:
        if r['status'] != 'READ':
            L.append(f'| {r["ticker"]} |' + f' {r["status"]} |' * 6 + f' {verdicts[r["ticker"]]} |')
            continue
        c = {x['name']: x for x in r['calcs']}
        L.append('| ' + ' | '.join([
            r['ticker'], r['as_of'], f'{money(r["company"]["total_assets"], r.get("currency"))} ⟨{r["ta_id"]}⟩',
            pc(c.get('b1_debt_and_leases_over_total_assets'), 'B1'), blocks[r['ticker']]['B1'],
            pc(c.get('interest_bearing_over_total_assets'), 'B2'), blocks[r['ticker']]['B2'], verdicts[r['ticker']]]) + ' |')
    return L + ['', "B1 counts every lease as debt, operating leases included, and B2 counts all cash: the set's own words are \"total conventional "
                'debt" and "cash". The accounts are the latest audited annual report.',
                'The set result is never PASS from this job: of the income test (B3) it reads interest income only, and '
                + ('of the business activity (B7) it knows only what a checked reading says, below. ' if any('main' in business[t] for t in business)
                   else 'it does not read the business activity (B7). ') +
                'The reading pass is a separate run (/quick-read) over findings held under this set.']


OPEN = ('N/A', 'ACTIVITY-UNRESOLVED')              # a test nothing decided yet, and a business nobody read or that the set leaves open


def open_tests(recs, verdicts, decided):
    """A line for each name whose set result is still open: the tests that leave it open. Written last: a test decided after the engine's
    run ({ticker: {block: status}}) is no longer open, and a name that fails on it has its result."""
    for r in recs:
        total, done = str(verdicts.get(r['ticker'])), decided.get(r['ticker'], {})
        left = [x for x in r.get('unread') or [] if done.get(x.split(' ')[0], 'N/A').startswith(OPEN)]
        if (total.startswith(OPEN) or MUTANT == 'open-line-early') and left and MUTANT != 'open-test-unnamed':
            r['gaps'].append(f'set result {total if MUTANT != "open-line-early" else "N/A·NOTFOUND"}: not decided yet: {", ".join(left)}')


def income_lines(recs, income, set_id):
    """the table of the income test (B3): interest income alone, one part of what the set counts, so FAIL or not decided"""
    rows = [r for r in recs if r.get('income')]
    if not rows:
        return []
    import evaluate
    b3 = evaluate.build([set_id], 'all', str(ROOT / 'criteria' / 'sets')).sets[set_id]
    limit = b3.state('B3', 'threshold').value
    lim = f'limit {b3.state("B3", "comparator").value} {100 * limit:g}%' if limit is not None else 'no limit in this set'
    L = ['', '## Income test (B3): interest income alone', '',
         'Interest is only one part of the income this test counts. So a share over the limit fails, and a share under it decides nothing: '
         'read what else the company earns. Where the income statement prints no interest row of its own, the figure is the one the filing '
         'tags as interest income, often in a note: its E-line names the tag.', '',
         f'| Ticker | Months | Interest income | Revenue | Interest ÷ revenue ({lim}) | B3 |', '|---|---|---|---|---|---|']
    for r in rows:
        x = r['income']
        L.append(f'| {r["ticker"]} | {x["months"]} | {money(x["interest"], r.get("currency"))} ⟨{x["ids"][0]}⟩ | {money(x["revenue"], r.get("currency"))} ⟨{x["ids"][1]}⟩ | '
                 f'{pc(x["interest"] / x["revenue"], limit or 0)} ⟨CALC⟩ | {income[r["ticker"]]} |')
    over = [r['ticker'] for r in rows if limit is not None and r['income']['interest'] / r['income']['revenue'] > limit and income[r['ticker']].startswith('N/A')]
    if over and MUTANT != 'over-unexplained':
        L += ['', f'- {", ".join(over)}: over the limit against revenue, and not decided: this set also divides by revenue plus other income, which is not read here.']
    return L


def asset_floors(screens, recs, set_id, date):
    """{ticker: floor_test} of the read names, their two ends written as CALC lines; an old balance sheet gives no PASS"""
    out = {}
    for s, r in zip(screens, recs):
        if r['status'] != 'READ' or not r.get('assets'):
            continue
        old = sheet_old(s, r['as_of'], date, set_id)
        if old:
            r['assets']['stale'].append(old)
        b4 = out[r['ticker']] = s2e.floor_test(r, set_id)
        if r['assets']['held'] and MUTANT != 'floor-held-printed':      # the rows do not add up: no share of them is printed
            b4['low'] = b4['high'] = None
            continue
        r['calcs'] += [{'name': f'non_liquid_{k}_over_total_assets', 'expr': b4[k][1], 'value': b4[k][0]} for k in ('low', 'high')]
        if (b4['par'] or s2e.floor_rule(set_id)[2]) and r['assets'].get('no_liabilities') and MUTANT != 'no-total-unexplained':
            r['gaps'].append('the balance sheet prints no total liabilities, so the price against net liquid assets is not tested: ' + r['assets']['no_liabilities'])
        if b4['open']:
            r['gaps'].append('asset rows not sorted as liquid or non-liquid: ' + '; '.join(b4['open']))
    return out


def floor_lines(floors, set_id):
    """the table of the illiquid floor (B4): the lowest and the highest share the balance sheet allows, the floor and the par rule"""
    if not floors:
        return []
    c, t, market, liquid = s2e.floor_rule(set_id)
    par = any(b4['par'] for b4 in floors.values())
    L = ['', '## Illiquid floor (B4): what the company owns that is not cash, debt securities or money owed to it', '',
         'Rows that do not say what they are count once as liquid and once as non-liquid. A result is given only where both ways agree.'
         + (' "Price above net liquid assets" compares the market value with the liquid assets less all liabilities; where that is below zero, '
            'every price is above it, so no market value is needed.' if par else '')
         + (' This set divides by market value plus liabilities; the shares shown are of total assets, information only.' if market else ''), '',
         f'| Ticker | Non-liquid ÷ total assets, lowest | highest | Floor (limit {"liquid" if liquid else "non-liquid"} {c} {100 * t:g}%) |'
         + (' Price above net liquid assets |' if par else ''), '|---|---|---|---|' + ('---|' if par else '')]
    for tk, b4 in floors.items():
        lo, hi = (f'{pc(b4[k][0], t)} ⟨CALC⟩' if b4[k] else 'N/A·REVIEW' for k in ('low', 'high'))
        L.append(f'| {tk} | {lo} | {hi} | {b4["floor"]} |' + (f' {b4["par"]} |' if par else ''))
    return L


def render(date, recs, verdicts, set_id, engine, verified, argv_note, chosen=True, live=False, verify=False, priced=None,
           blocks=None, unused_prices=False, average=None, income=None, floors=None, business=None):
    plain, business = close_only(set_id), business or {}
    ver = SET_VERSION[set_id]
    L = [f'# RUN S: {date}', '',
         f'SETS: {set_id}@{ver}' if chosen else f'SETS: {set_id}@{ver} (no set chosen: DIC applies, the default)',
         'TOOLS: ' + ' · '.join((['scripts/sec_balance_sheet_screen.py'] if live else []) + ['scripts/screen_to_evidence.py', 'criteria/evaluate.py']
                                 + (['modules/input/prices-monthly/src/price_inputs.py'] if priced is not None else [])
                                 + (['scripts/verify_citations.py'] if verify else [])) + '; '
         'no model was called at any step (the S job uses none)',
         f'CITATIONS: {verified}',
         'reading: not run (no engine)' if not engine else f'reading: engine {engine} named; the reading pass is a separate run',
         f'RUN INPUT: {argv_note}', '']
    if blocks is not None:
        L += screen_table(recs, verdicts, set_id, blocks, business)
        L += ['', 'INPUTS/prices.csv was not read: this set uses no share price.'] if unused_prices else []
    else:
        L += ['## Screen: sums and ratios are of TOTAL ASSETS, information only; '
              + ('this set divides by the market value at the last close' if plain else 'DIC divides by market capitalisation'),
         '', '| Ticker | As of | Total assets | Debt counted | Debt ÷ total assets | Interest-bearing ÷ total assets | Market-value tests | Set result |',
         '|---|---|---|---|---|---|---|---|']
    for r in recs if blocks is None else []:
        if r['status'] != 'READ':
            L.append(f'| {r["ticker"]} |' + f' {r["status"]} |' * 5 + f' N/A·NOTOOL | {verdicts[r["ticker"]]} |')
            continue
        c = {x['name']: x for x in r['calcs']}
        eids = {e.split(']')[0][1:]: e for e in r['elines']}
        ta = r['ta_id']
        debt = c.get('debt_counted') or c.get('debt_total')         # the sum the ratio beside it divides
        dr, ir = c.get('debt_numerator_over_total_assets'), c.get('interest_bearing_over_total_assets')
        foreign = MUTANT != 'foreign-numbers' and any('IFRS captions' in x for x in r['checks'])      # a 20-F or 40-F: its classes are not
        no = 'N/A·CONFLICT (a foreign form: read the statement)' if foreign else 'N/A·NOROWS'          # reliable, so no share is printed
        debt, dr, ir = (None,) * 3 if foreign else (debt, dr, ir)
        gv = lambda x: x['value']
        L.append('| ' + ' | '.join([
            r['ticker'], r['as_of'], f'{money(r["company"]["total_assets"])} ⟨{ta}⟩',
            f'{money(gv(debt))} ⟨CALC⟩' if debt else no,
            f'{100 * gv(dr):.1f}% ⟨CALC⟩' if dr else no,
            f'{100 * gv(ir):.1f}% ⟨CALC⟩' if ir else no,
            'N/A·NOTOOL' if priced is None else 'see below', verdicts[r['ticker']]]) + ' |')
    if priced:
        cap = lambda v: f'{money(v)} ⟨CALC⟩' if v is not None else 'N/A·NOTFOUND'
        vals = set_values(set_id)

        def share(p, k, b):
            """the ratio one test is judged on: one figure, or two where rows still to read could add to it"""
            got = (p.get('ratios') or {}).get(k)
            if not got or MUTANT == 'ratio-dropped':
                return 'N/A·NOTFOUND'
            lo, hi = (pc(v, vals[b]['threshold']) for v in got[b])
            return f'{lo} ⟨CALC⟩' + (f' (with the rows to read {hi} ⟨CALC⟩)' if hi != lo and MUTANT != 'ratio-low-only' else '')
        L += ['', ('## Market-value tests: the market capitalisation at the last close decides; the 36-month average is a warning only'
                   if plain else '## Market-value tests: market capitalisation at spot AND the 36-month average; both must pass'), '',
              'A close marked [U..] in the evidence is from your own INPUTS/prices.csv: it has no URL and is not verified.', '']
        if plain:
            L += ["This set is the template's reading of DIC's screen, not DIC's own.", '',
                  f'| Ticker | Last close market cap | Debt ÷ market cap (B1, limit {100 * vals["B1"]["threshold"]:.0f}%) | '
                  f'Interest-bearing ÷ market cap (B2, limit {100 * vals["B2"]["threshold"]:.0f}%) | B1 debt | B2 interest-bearing |', '|---|---|---|---|---|---|']
            L += [f'| {tk} | {cap(p["spot"])} | {share(p, "spot", "B1")} | {share(p, "spot", "B2")} | {p["blocks"]["B1"]} | {p["blocks"]["B2"]} |'
                  for tk, p in priced.items()]
            whys = [f'- {tk}, B1 and B2 at the last close: {p["spot_why"]}' for tk, p in priced.items() if p['spot_why']]
            L += [''] + whys if whys else []
            L += [''] + warning_lines(priced, average, set_id)
        else:
            L += [f'| Ticker | Spot market cap | 36-month average | Debt ÷ market cap: spot; average (B1, limit {100 * vals["B1"]["threshold"]:.0f}%) | '
                  f'Interest-bearing ÷ market cap: spot; average (B2, limit {100 * vals["B2"]["threshold"]:.0f}%) | B1 debt | B2 interest-bearing |',
                  '|---|---|---|---|---|---|---|']
            L += [f'| {tk} | {cap(p["spot"])} | {cap(p["avg"])} | ' + ''.join(f'{share(p, "spot", b)}; {share(p, "avg", b)} | ' for b in BOTH)
                  + f'{p["blocks"]["B1"]} | {p["blocks"]["B2"]} |' for tk, p in priced.items()]
        said = [f'- {tk}, B1 and B2: {pin.assumption(p)}' for tk, p in priced.items()
                if any(not b.startswith('N/A') for b in p['blocks'].values()) and MUTANT != 'assumption-dropped']
        L += [''] + said if said else []
        named = [f'- {tk}: month ends read from the fund holding {p["holding"]}' for tk, p in priced.items() if p.get('holding')]
        L += [''] + named if named else []
    elif plain and priced is None:
        L += ['', '- WARNING (decides nothing): the 36-month average market value was not computed for any name: N/A·NOTOOL (there is no '
              'INPUTS/prices.csv). B1 and B2 are not decided either.']
    L += income_lines(recs, income or {}, set_id)
    L += floor_lines(floors or {}, set_id)
    L += business_section(recs, business, set_id)
    L += ['', '## Gaps (each typed; nothing here is a number)']
    for r in recs:
        for g in r['gaps']:
            L.append(f'- {r["ticker"]}: {g}')
    if verified.startswith('NOT VERIFIED'):
        L += ['', '## NEEDS A HUMAN: citations not verified', '', 'Rely on no PASS above until this has been done. Later, when the SEC answers again:', '',
              f'    python3 scripts/evidence_to_citations.py TESTS/RUN_S-{date}.md --out /tmp/citations.json',
              '    python3 scripts/verify_citations.py /tmp/citations.json', '', 'It must end with `EXIT 0`.']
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
    chosen = sets is not None or set_id not in (None, 'dic-screen')      # a set named by --set was chosen, never "DIC applies"
    if sets is not None:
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
        raise RunError(f'{log} is missing: the run log row has nowhere to go. /onboard makes it; by hand, copy LEDGER/run_log.template.md to that name')
    if not (screen_dir or live):
        raise RunError('say where the screens come from: --screen-dir DIR (recorded) or --live')
    tickers = read_tickers(fork)
    with tempfile.TemporaryDirectory() as tmp:
        d = Path(screen_dir) if screen_dir else screen_live(tickers, tmp, set_id in AUDITED)
        screens = load_screens(tickers, d)
        recs = s2e.convert(screens, assets=s2e.floor_rule(set_id) is not None)
        total_set = by_total_assets(set_id)
        if total_set:
            on_total_assets(screens, recs)
        business = add_business(screens, recs, fork / 'INPUTS/business', set_id, int(date[:4]))
        for r in recs if not total_set and MUTANT != 'foreign-numbers' else []:      # the table prints no share for a foreign form, so the evidence has none
            if r['status'] == 'READ' and any('IFRS captions' in c for c in r['checks']):
                r['calcs'] = [c for c in r['calcs'] if not c['name'].endswith('_over_total_assets')]
        plain = close_only(set_id)
        for r in recs if plain else []:                  # screen_to_evidence.py words this gap for DIC
            r['gaps'] = [g.replace('(never in the DIC debt numerator)', '(rent for use, which this set does not count as debt)')
                         for g in r['gaps']]
        try:
            prices = None if total_set else pin.read_prices(fork / 'INPUTS/prices.csv')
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
            for r in recs if plain else []:          # planted faults only: the average stands in for the close
                p = priced.get(r['ticker'])
                if p and p['avg'] is not None and (MUTANT == 'average-decides' or (MUTANT == 'missing-close-passes' and p['spot'] is None)):
                    r['company']['mcap']['spot'] = p['avg']
        floors = asset_floors(screens, recs, set_id, dt.date.fromisoformat(date))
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
        blocks = None
        if total_set:
            blocks = hold(screens, recs, {r['ticker'] for r in recs if r['status'] == 'READ'}, verdicts, set_id,
                          dt.date.fromisoformat(date))
        if priced:
            judge_priced(screens, recs, priced, verdicts, set_id, dt.date.fromisoformat(date))
        income = {r['ticker']: s2e.income_test(r, set_id) for r in recs if r['status'] == 'READ'}
        for t, b3 in income.items():
            if b3 == 'FAIL' and MUTANT != 'income-fail-dropped':      # a set that fails on one test fails
                verdicts[t] = 'FAIL'
        for t, b4 in floors.items():
            if 'FAIL' in (b4['floor'], b4['par']) and MUTANT != 'floor-fail-dropped':
                verdicts[t] = 'FAIL'
        decided = {t: {'B3': b3} for t, b3 in income.items()}
        for t, b4 in floors.items() if MUTANT != 'floor-still-open' else []:
            decided[t]['B4'] = s2e.worst(b4)
            r = next(r for r in recs if r['ticker'] == t)
            if b4['floor'] == 'PASS' and str(b4['par']).startswith('N/A') and MUTANT != 'price-test-unnamed':      # the floor is printed as PASS: say which half is open
                r['unread'] = ['B4 (its price test; the illiquid floor passes)' if x.startswith('B4 ') else x for x in r.get('unread') or []]
        rows_decide(business, verdicts, decided, recs)
        open_tests(recs, verdicts, decided)
        average = on_average(screens, recs, priced, set_id, dt.date.fromisoformat(date)) if plain and priced else None
        verified = 'not run (--offline); the E-lines are unverified against the filings'
        if verify and not any(r['elines'] for r in recs) and MUTANT != 'funds-need-quotes':     # funds only: there is no quote to fetch again
            verified = 'not run: no filing was read, so there is no E-line to verify'
        elif verify:
            cites = Path(tmp) / 'citations.json'
            r = subprocess.run([sys.executable, '-B', str(HERE / 'evidence_to_citations.py'), '/dev/stdin', '--out', str(cites)],
                               input=text_ev, capture_output=True, text=True)
            if r.returncode != 0:
                raise RunError('the E-lines do not convert to citations: ' + r.stdout[-300:])
            r = subprocess.run([sys.executable, '-B', str(HERE / 'verify_citations.py'), str(cites)], capture_output=True, text=True)
            refused = re.search(r'(?m)^SEC REFUSED \((\d+)\)', r.stdout)
            if r.returncode == 3 and refused and MUTANT != 'refusal-loses-run':     # 3: no bad quote. The figures were read; only the second look is missing
                verified = (f'NOT VERIFIED: the SEC refused ({refused.group(1)}) while the quotes were being fetched again; the figures come from '
                            'the first reading only')
            elif r.returncode != 0 and MUTANT != 'bad-quote-kept':
                raise RunError(f'verify_citations.py exit {r.returncode}: the run is INCOMPLETE, nothing written. {bad_quotes(r.stdout, cites)}{r.stdout[-300:]}')
            else:
                verified = 'every E-line URL re-fetched and its quote found (verify_citations.py exit 0)'
    body = render(date, recs, verdicts, set_id, engine, verified, 'screens recorded' if screen_dir else 'live SEC screen',
                  chosen=chosen, live=not screen_dir, verify=verify, priced=priced, blocks=blocks, income=income, floors=floors,
                  unused_prices=total_set and (fork / 'INPUTS/prices.csv').exists(), average=average, business=business)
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
           f'{na} not read ({", ".join(sorted({r["status"] for r in recs if r["status"] != "READ"})) or "N/A·NOFILING"}) | {len(tickers)} tickers, set {set_id}@{SET_VERSION[set_id]}, reading not run |')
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
    if '--live' in argv and '--offline' in argv and MUTANT != 'offline-asks':
        print('error: --live reads the SEC, so it cannot be --offline: give --screen-dir DIR (saved screens) with --offline')
        return 1
    from sec_balance_sheet_screen import SecRefused
    try:
        rep, row = run(opt('--fork'), opt('--date'), opt('--screen-dir'), '--live' in argv, opt('--set'),
                       '--offline' not in argv, opt('--engine'), opt('--findings'), opt('--tokens'), opt('--baseline'), opt('--price-pages'))
    except (RunError, s2e.InputError, OSError, TypeError) as e:
        print(f'error: {e}')
        return 1
    except SecRefused as e:                      # from the price step; the screen's own refusal is exit 3 and a RunError above
        print(f'error: {sec_words(str(e))}. No report was written. (What was asked: {e})')
        return 1
    print(f'wrote {rep}\n{row}')
    if '\nCITATIONS: NOT VERIFIED' in rep.read_text(encoding='utf-8'):
        print('NOTE: the report is written, but its citations are NOT verified: the SEC refused while they were being fetched again. Rely on '
              'no PASS in it yet: its NEEDS A HUMAN section gives the two commands to run later.')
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

    def priced_run(shares, checks=(), csv_edit=None, offline=False, sets=None, world=None, **patch):
        g = fork()
        if sets:
            (g / 'INPUTS/standard.md').write_text(sets)
        get, csv_text = pin.fake_world(dt.date(2026, 12, 1), shares=((2023, 6, 30, shares),), **(world or {}))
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
        # the ratio each test is judged on, beside it: 200 of 404 and of 400; 100, or 140 with the row to read
        t = priced_run(8_000_000)
        if '| 49.5% ⟨CALC⟩; 50.0% ⟨CALC⟩ | 24.8% ⟨CALC⟩ (with the rows to read 34.7% ⟨CALC⟩); 25.0% ⟨CALC⟩ (with the rows to read 35.0% ⟨CALC⟩) | FAIL | BORDERLINE |' not in t:
            bad.append(f'the ratios are not beside B1 and B2: {row(t)!r}')
        want, clean = '- EX-AAA: set result N/A·NOTFOUND: not decided yet: B3 (impermissible income), B4 (illiquid floor), B7 (excluded activities)\n', [l for l in s['lines'] if l['class'] != 'review']
        if priced_run(100_000_000, lines=clean, checks=[]).count(want) != 1:
            bad.append('PASS, PASS and an open set result: the report must name the tests that leave it open, once')
        inc = s2e.with_income(dict(s))                         # a year's interest income over the limit: the result is FAIL, and nothing is open
        t = priced_run(100_000_000, lines=clean, checks=[], evidence=inc['evidence'], income_statement=inc['income_statement'])
        if not re.search(r'\| EX-AAA \| 2026-06-30 .*\| FAIL \|\n', t) or 'set result' in t.split('## Gaps')[1]:
            bad.append('a set result that fails on income alone must not be called open below')
        # the illiquid floor is decided from the same rows: one that passes is not open any more, one that fails leaves nothing open
        asset_ = lambda c, v, k='other': {'side': 'asset', 'caption': c, 'tag': None, 'value': v * 1e6, 'class': k, 'via': None}
        owes = [l for l in clean if l['side'] != 'asset']
        for cash_, goods_, end in ((200, 700, ['- EX-AAA: set result N/A·NOTFOUND: not decided yet: B3 (impermissible income), B7 (excluded activities)']), (800, 200, [])):
            t = priced_run(10_000_000_000, total_liabilities=850e6, lines=[asset_('Cash and cash equivalents', cash_, 'interest_bearing'), asset_('Inventories', goods_)] + owes, checks=[])
            said_ = [ln for ln in t.splitlines() if ln.startswith('- EX-AAA: set result')]
            if said_ != end or ('| FAIL |\n' in t) == bool(end):
                bad.append(f'the illiquid floor with cash {cash_}, goods {goods_}: wanted {end!r}, got {said_!r}')
        # no total of the liabilities on the page: the price test is open, its reason is said, and the floor beside it is not called open
        t = priced_run(10_000_000_000, total_liabilities=None, lines=[asset_('Cash and cash equivalents', 200, 'interest_bearing'), asset_('Inventories', 700)] + owes, checks=[])
        for want in ('- EX-AAA: set result N/A·NOTFOUND: not decided yet: B3 (impermissible income), B4 (its price test; the illiquid floor passes), B7 (excluded activities)\n', '- EX-AAA: the balance sheet prints no total liabilities, so the price against net '
                     'liquid assets is not tested: no single row of all equity', '"Price above net liquid assets" compares the market value with the liquid assets less all liabilities'):
            if t.count(want) != 1:
                bad.append(f'no total liabilities on the page: wanted {want!r} once, got {t.split("## Illiquid floor")[-1][:1500]!r}')
        # life insurance no row shows (100 counted): 30 more breaks the limit at 404, not at 5,050; with no amount the PASS is held
        cash = [l for l in s['lines'] if l['class'] != 'review']
        life = cash + [{'side': 'asset', 'caption': 'Cash value of life insurance (CashSurrenderValueOfLifeInsurance at 2025-12-31, from another filing)',
                        'tag': 'ex:Tag', 'value': 30_000_000.0, 'class': 'review', 'via': None}]
        for shares, lines, checks, want in ((8_000_000, life, [], '| FAIL | BORDERLINE |'), (100_000_000, life, [], '| PASS | PASS |'), (8_000_000, cash, [], '| FAIL | PASS |'),
                                            (8_000_000, cash, ['life insurance is tagged in this filing, no row shows it and no amount was found — read'], '| FAIL | BORDERLINE |')):
            t = priced_run(shares, lines=lines, checks=checks)
            if not row(t).endswith(want):
                bad.append(f'life insurance, {shares} shares, checks {checks}: wanted {want} got {row(t)!r}')
            if ('B2: the rows still to read change the result (PASS without them, FAIL with them): BORDERLINE. Read: Cash value of life insurance\n' in t) != (lines is life and 'BORDER' in want):
                bad.append('a BORDERLINE from a row to read must name the row, whole or up to its bracket')
            if ('B2 held, no PASS: by the screen check "life insurance is tagged' in t) != bool(checks):
                bad.append('a BORDERLINE from a screen check must name the check')
        ev = priced_run(100_000_000, checks=['20-F: IFRS captions — the classes are less reliable; read the statement'])
        if '_over_total_assets' in ev or '_over_total_assets' not in t:
            bad.append('a foreign form whose table prints no share must print none in the evidence, and a 10-Q must')
        first = lambda t: next(ln for ln in t.splitlines() if ln.startswith('| EX-AAA |'))
        f20 = first(priced_run(100_000_000, checks=['20-F: IFRS captions — the classes are less reliable; read the statement']))
        if '%' in f20 or 'N/A·CONFLICT' not in f20 or '%' not in first(priced_run(100_000_000)):
            bad.append(f'the first table must print no share for a foreign form, and one for a 10-Q: {f20!r}')
        raised = screen_checks()
        for text in raised:
            if not any(re.search(row_[0], text) for row_ in OPEN_CHECKS):
                bad.append(f'the screen raises a check with no row in OPEN_CHECKS: {text[:80]!r}')
        for rx, *_ in OPEN_CHECKS:
            if not any(re.search(rx, text) for text in raised):
                bad.append(f'no check of the screen matches the OPEN_CHECKS row {rx!r}')
        t = priced_run(8_000_000, offline=True)
        if 'were not fetched' not in t or '| EX-AAA | N/A·NOTFOUND | N/A·NOTFOUND |' not in t:
            bad.append('--offline with a price file must print the reason, not a figure')
        if 'assumes no split' in t:
            bad.append('the split assumption is printed beside tests that were not computed')
    except Exception as e:  # noqa: BLE001
        bad.append(f'a priced run failed: {type(e).__name__}: {e}')
    # dic-screen-plain: the last close alone decides; the 36-month average is a warning line. The price rises 25 times over the 36
    # month ends, in steps too small to be refused as a jump, so a PASS at the close is a FAIL on the average.
    ends = sorted(pin.month_ends(dt.date(2026, 12, 1)))
    rising = {'prices': {m: 50.0 / 25 ** ((len(ends) - 1 - i) / (len(ends) - 1)) for i, m in enumerate(ends)}}
    plain = 'SETS: dic-screen-plain@0.1.0\n'

    def cells(text):                                      # (B1, B2) of the last-close table
        ln = next((x for x in text.splitlines() if x.startswith('| EX-AAA | $') or x.startswith('| EX-AAA | N/A·NOTFOUND |')), '')
        return tuple(c.strip() for c in ln.strip('|').split('|')[-2:]) if ln else ()

    def warned(text):
        return next((x for x in text.splitlines() if x.startswith('- WARNING')), '')
    try:
        t = priced_run(20_000_000, sets=plain, world=rising)
        if cells(t) != ('PASS', 'PASS'):
            bad.append(f'plain: the last close alone decides, wanted PASS PASS: {cells(t)}')
        for want in ('B1 is PASS at the last close and would FAIL on the average.', 'B2 is PASS at the last close and would FAIL on the average.',
                     'the 36-month average market value is $', 'B1 debt is ', '(each must be below 30%)'):
            if want not in warned(t):
                bad.append(f'plain: the warning lacks {want!r}: {warned(t)!r}')
        for want in ("template's reading of DIC's screen, not DIC's own", 'the 36-month average is a warning only'):
            if want not in t:
                bad.append(f'plain: the report lacks {want!r}')
        for no in ('both must pass', 'never in the DIC debt numerator', 'DIC divides by'):
            if no in t.split('\n## EVIDENCE LOG')[0]:
                bad.append(f'plain: the report says {no!r}')
        if '| EX-AAA | $1,010.0M ⟨CALC⟩ |' not in t:
            bad.append('plain: the table does not print the last close market value')
        t = priced_run(100_000_000, sets=plain)
        if cells(t) != ('PASS', 'PASS') or 'would' in warned(t) or 'On the average: B1 PASS, B2 PASS.' not in warned(t):
            bad.append(f'plain: a name that passes both ways is warned wrongly: {cells(t)} {warned(t)!r}')
        if '| 4.0% ⟨CALC⟩ | 2.0% ⟨CALC⟩ (with the rows to read 2.8% ⟨CALC⟩) | PASS | PASS |' not in t:
            bad.append('plain: the ratio at the last close is not beside its test')
        t = priced_run(20_000_000, sets=plain, world=rising, csv_edit=lambda c: c.replace('EX-AAA,2026-11-30', 'EX-ZZZ,2026-11-30'))
        if cells(t) != ('N/A·NOTFOUND', 'N/A·NOTFOUND') or 'no close in prices.csv' not in t:
            bad.append(f'plain: a missing close is a typed N/A, never a PASS: {cells(t)}')
        if 'B1 is N/A·NOTFOUND at the last close and would FAIL on the average.' not in warned(t):
            bad.append(f'plain: the warning beside a missing close: {warned(t)!r}')
        t = priced_run(100_000_000, sets=plain, csv_edit=lambda c: c.replace('EX-AAA,2026-11-30', 'EX-ZZZ,2026-11-30'))
        if cells(t) != ('N/A·NOTFOUND', 'N/A·NOTFOUND'):
            bad.append(f'plain: a missing close passed on the average: {cells(t)}')
        t = priced_run(100_000_000, sets=plain, world={'skip': (ends[5],)})
        if cells(t) != ('PASS', 'PASS') or 'could not be computed: N/A' not in warned(t) or 'only 35 of 36' not in warned(t):
            bad.append(f'plain: an average that cannot be computed is said with its reason: {cells(t)} {warned(t)!r}')
        lease = json.loads((pw / 'screens/EX-AAA.json').read_text())['lines']
        lease = lambda cls, v, base=lease: base + [{'side': 'liability', 'caption': 'Lease liabilities', 'tag': 'ex:Tag', 'value': v,
                                                    'class': cls, 'via': None}]
        for cls, want in (('lease', ('BORDERLINE', 'PASS')), ('operating_lease', ('PASS', 'PASS')), ('finance_lease', ('FAIL', 'PASS'))):
            t = priced_run(20_000_000, sets=plain, lines=lease(cls, 150_000_000.0))
            if cells(t) != want:
                bad.append(f'plain: a {cls} row: wanted {want} got {cells(t)}')
        t = priced_run(100_000_000, sets=plain, period='2024-12-31')
        if cells(t) != ('BORDERLINE', 'BORDERLINE'):
            bad.append(f'plain: an old balance sheet holds the PASS: {cells(t)}')
        t = priced_run(100_000_000, sets=plain, checks=['interest expense is reported but no debt row was classified'])
        if cells(t) != ('BORDERLINE', 'PASS'):
            bad.append(f'plain: an unread debt holds the B1 PASS: {cells(t)}')
        g = std_fork(plain)
        rep6, _ = run(g, '2026-12-08', screen_dir=fx / 'screens', verify=False)
        t = rep6.read_text()
        if 'was not computed for any name: N/A·NOTOOL' not in warned(t):
            bad.append(f'plain: with no price file the warning says so: {warned(t)!r}')
    except Exception as e:  # noqa: BLE001
        bad.append(f'a plain-set run failed: {type(e).__name__}: {e}')
    refuse('a price file with no header', lambda: priced_run(1, csv_edit=lambda c: c.replace('# currency: USD\n', '')))
    # DIC's own wording, and the total-assets set: no price, the same holds, its own table
    dic_head = '## Screen: sums and ratios are of TOTAL ASSETS, information only; DIC divides by market capitalisation'
    dic_report = (f / f'TESTS/RUN_S-{"2026-12"}-01.md')
    dic_report = dic_report.read_text() if dic_report.exists() else ''          # a planted fault may have left no report: that is a failure, not a crash
    for want in (dic_head, '| Ticker | As of | Total assets | Debt counted | Debt ÷ total assets | Interest-bearing ÷ total assets '
                 '| Market-value tests | Set result |', 'market-value tests: N/A·NOTOOL'):
        if want not in dic_report:
            bad.append(f"DIC's report changed: it lacks {want!r}")
    dry = 'SETS: derayah-opportunistic@0.1.0\n'
    dic_ = 'SETS: dic-screen@0.1.0\n'
    asset = lambda c, v, k='other': {'side': 'asset', 'caption': c, 'tag': None, 'value': v * 1e6, 'class': k, 'via': None}
    unsummed = ['asset rows sum to 900, Total assets is 1,000: a row was missed or double-counted']
    for sets, cash, goods, checks, cells in ((dic_, 200, 700, [], '70.0% ⟨CALC⟩ | 80.0% ⟨CALC⟩ | PASS | PASS |'), (dic_, 800, 200, [], '20.0% ⟨CALC⟩ | 20.0% ⟨CALC⟩ | FAIL | PASS |'),
                                             (dic_, 800, 200, unsummed, 'N/A·REVIEW | N/A·REVIEW | N/A·REVIEW | N/A·REVIEW |'), (dry, 800, 200, [], None)):
        name = f'illiquid floor, {sets.split("@")[0][6:]}, cash {cash}, goods {goods}, {len(checks)} check(s)'
        try:
            g, sd = std_fork(sets), Path(tempfile.mkdtemp(dir=tmp))
            one = dict(s2e.fixture('EX-AAA'), total_liabilities=850e6, checks=checks)
            one['lines'] = [asset('Cash and cash equivalents', cash, 'interest_bearing'), asset('Inventories', goods)] + one['lines'][2:]
            (sd / 'EX-AAA.json').write_text(json.dumps(one))
            shutil.copy(fx / 'screens/EX-BBB.json', sd)
            t = run(g, '2026-12-01', screen_dir=sd, verify=False)[0].read_text()
        except Exception as e:  # noqa: BLE001
            bad.append(f'{name}: {type(e).__name__}: {e}')
            continue
        part = t.split('## Illiquid floor (B4)')[1].split('\n## ')[0] if '## Illiquid floor (B4)' in t else ''
        result = next((ln.split('|')[-2].strip() for ln in t.splitlines() if re.match(r'\| EX-AAA \| \d{4}-', ln)), '')
        if (cells is None) != (not part) or (cells and f'| EX-AAA | {cells}' not in part):
            bad.append(f'{name}: wanted {cells!r}, got {part[-200:]!r}')
        if cells and (result == 'FAIL') != ('FAIL' in cells):
            bad.append(f'{name}: the set result is {result!r}')
    for sets, months, interest, b3 in ((plain, 12, 60e6, 'FAIL'), (plain, 12, 40e6, 'N/A·NOTFOUND'), (plain, 3, 60e6, s2e.PART_YEAR), (dry, 12, 60e6, 'N/A·NOTFOUND')):
        name = f'income test, {sets.split("@")[0][6:]}, {months} months, {interest:,.0f} of interest'
        try:
            g, sd = std_fork(sets), Path(tempfile.mkdtemp(dir=tmp))
            (sd / 'EX-AAA.json').write_text(json.dumps(s2e.with_income(s2e.fixture('EX-AAA'), months, interest)))
            shutil.copy(fx / 'screens/EX-BBB.json', sd)
            t = run(g, '2026-12-01', screen_dir=sd, verify=False)[0].read_text()
        except Exception as e:  # noqa: BLE001
            bad.append(f'{name}: {type(e).__name__}: {e}')
            continue
        row = next((ln for ln in t.splitlines() if ln.startswith(f'| EX-AAA | {months} |')), '')
        result = next((ln.split('|')[-2].strip() for ln in t.splitlines() if re.match(r'\| EX-AAA \| \d{4}-', ln)), '')
        if not row.endswith(f'| {interest / 1e7:.1f}% ⟨CALC⟩ | {b3} |') or (result == 'FAIL') != (b3 == 'FAIL') or 'limit ' not in t:
            bad.append(f'{name}: wanted {b3}, got {row!r}, set result {result!r}')
        if ('also divides by' in t) != (sets == dry):
            bad.append(f'{name}: a share over the limit that decides nothing says why')
    refuse('dic beside a second set', lambda: run(std_fork('SETS: dic-screen@0.1.0, derayah-opportunistic@0.1.0\n'), '2026-12-03',
                                                  screen_dir=fx / 'screens', verify=False))
    line = lambda side, cap, cls, v: {'side': side, 'caption': cap, 'tag': 'ex:Tag', 'value': v, 'class': cls, 'via': None}

    def ta_run(cash=100_000_000, debt=150_000_000, extra=(), checks=(), period='2025-12-31', currency='USD', prices=None, form='10-K'):
        g, sd = std_fork(dry), Path(tempfile.mkdtemp(dir=tmp))
        shutil.copy(fx / 'screens/EX-BBB.json', sd)
        x = s2e.fixture('EX-AAA')
        x.update(period=period, form=form, checks=list(checks), balance_sheet={'scale': 1000.0, 'currency': currency},
                 lines=([line('asset', 'Cash and cash equivalents', 'interest_bearing', float(cash))] if cash is not None else [])
                 + [line('liability', 'Term loan', 'debt', float(debt)),
                    line('liability', 'Operating lease liabilities', 'operating_lease', 50_000_000.0)] + list(extra))
        (sd / 'EX-AAA.json').write_text(json.dumps(x))
        if prices:
            (g / 'INPUTS/prices.csv').write_text(prices)
        rep, _ = run(g, '2026-12-01', screen_dir=sd, verify=False)
        return rep.read_text()

    def got(text):
        cells = next(([c.strip() for c in ln.strip('|').split('|')] for ln in text.splitlines()
                      if re.match(r'\| EX-AAA \| \d{4}-', ln)), [''] * 8)
        return tuple(cells[i] for i in (3, 4, 5, 6, 7))
    fct = lambda tag, v: {'tag': f'us-gaap:{tag}', 'value': float(v), 'url': 'https://data.example.org/x.xml', 'quote': f'<us-gaap:{tag} contextRef="c-1">{v}</us-gaap:{tag}>'}
    prf = dict(line('equity', 'Preferred stock (2,000 shares at 25,000 each)', 'hybrid', 5e7), factors=[fct('PreferredStockSharesOutstanding', 2000), fct('PreferredStockLiquidationPreference', 25000)])
    r20, r10 = '20.0% ⟨CALC⟩', '10.0% ⟨CALC⟩'
    P, F, B, N = 'PASS', 'FAIL', 'BORDERLINE', 'N/A·NOTFOUND'
    accrued = lambda v: line('liability', 'Accrued expenses and other current liabilities', 'other', float(v))
    try:
        t = ta_run()
        if got(t) != (r20, P, r10, P, N):
            bad.append(f'total assets, a clean company passes both tests (set result never PASS: B3 and B7 are not read): {got(t)}')
        t2 = ta_run(extra=[prf])                           # 150 + 2,000 x 25,000 + 50 of rent, of 1,000
        if got(t2)[0] != '25.0% ⟨CALC⟩' or not re.search(r'\(E\d+\+E\d+\*E\d+\+E\d+\)/E1⟩ b1_debt_and_leases', t2):
            bad.append(f'total assets: preferred stock as shares times the amount per share: {got(t2)}')
        for want in ('## Screen: B1 and B2 divide by TOTAL ASSETS', 'no share price is used', '(limit < 30.000%)',
                     'of the income test (B3) it reads interest income only, and it does not read the business activity (B7)', 'latest audited annual report', dry,
                     'b1_debt_and_leases_over_total_assets = 20.0%'):
            if want not in t:
                bad.append(f'the total-assets report lacks {want!r}')
        for no in ('market capitalisation', 'DIC', 'NOTOOL', 'market-value', 'no set chosen', 'not counted'):
            if no in t.split('\n## EVIDENCE LOG')[0].split('\n## Refresh')[0]:
                bad.append(f'the total-assets report says {no!r}')
        eur = 'the statement is in EUR: the market value must be in the same currency'
        for kw, want in (({'debt': 450_000_000}, ('50.0% ⟨CALC⟩', F, r10, P, F)),
                         ({'cash': 400_000_000}, (r20, P, '40.0% ⟨CALC⟩', F, F)),
                         ({'cash': 300_000_000}, (r20, P, '30.0000% ⟨CALC⟩', F, F)),
                         ({'cash': 299_999_000}, (r20, P, '29.9999% ⟨CALC⟩', P, N)),
                         ({'debt': 250_000_000}, ('30.0000% ⟨CALC⟩', F, r10, P, F)),            # 25% debt and 5% operating leases: the lease decides
                         ({'debt': 249_999_000}, ('29.9999% ⟨CALC⟩', P, r10, P, N)),
                         ({'extra': [accrued(99_999_000)]}, (r20, P, r10, P, N)),               # even if all of it were a lease
                         ({'extra': [accrued(100_000_000)]}, (r20, B, r10, P, B)),
                         ({'extra': [line('liability', 'Deferred revenue', 'other', 400_000_000.0)]}, (r20, P, r10, P, N)),
                         ({'period': '2026-06-30', 'form': '10-Q'}, (r20, B, r10, B, N)),
                         ({'form': None}, (r20, B, r10, B, N)),
                         ({'form': '10-Q', 'debt': 450_000_000}, ('50.0% ⟨CALC⟩', F, r10, B, F)),
                         ({'period': '2025-08-28'}, (r20, P, r10, P, N)),
                         ({'period': '2025-08-27'}, (r20, B, r10, B, N)),
                         ({'period': '2024-12-31', 'debt': 450_000_000}, ('50.0% ⟨CALC⟩', F, r10, B, F)),
                         ({'extra': [line('asset', 'Notes receivable', 'review', 300_000_000.0)]}, (r20, P, r10, B, B)),
                         ({'checks': ['asset rows sum to 1, Total assets is 2: a row was missed']}, (r20, B, r10, B, N)),
                         ({'checks': ['20-F: IFRS captions — the classes are less reliable; read the statement'], 'form': '20-F'},
                          (r20, B, r10, B, N)),
                         ({'checks': ['a check no table knows'], 'cash': 400_000_000}, (r20, B, '40.0% ⟨CALC⟩', F, F)),
                         ({'checks': [eur], 'currency': 'EUR'}, (r20, P, r10, P, N)),
                         ({'cash': None}, (r20, P, 'N/A·NOROWS', B, N))):
            t = ta_run(**kw)
            if got(t) != want:
                bad.append(f'total assets {kw}: wanted {want} got {got(t)}')
            if 'currency' in kw and ('EUR 1,000.0M' not in t or '$1,000.0M' in t):
                bad.append('a non-dollar total is printed as dollars')
            if want[3] == B and ('period' in kw or 'form' in kw) and 'checks' not in kw and 'balance-sheet tests held, no PASS' not in t:
                bad.append(f'{kw}: the unaudited or old accounts are not said')
            if want[1] == B and 'extra' in kw and 'may be inside Accrued expenses' not in t:
                bad.append('the row a lease may be inside is not named')
        t = ta_run(prices='not a price file')
        if got(t)[3] != 'PASS' or 'INPUTS/prices.csv was not read' not in t:
            bad.append('a total-assets set must not read the price file, and must say so')
        # what the company does: a checked reading in INPUTS/business, and what the report says without one
        def biz_run(sets, company=None, main='other', lines=(), acc='0001000001-26-000001', asked=None, prices=False, raw=None, rows=None, **screen):
            g, sd = std_fork(sets), Path(tempfile.mkdtemp(dir=tmp))
            shutil.copy(fx / 'screens/EX-BBB.json', sd)
            x = s2e.fixture('EX-AAA')
            x.update(period='2025-12-31', form='10-K', accession='0001000001-26-000001', checks=[], balance_sheet={'scale': 1000.0, 'currency': 'USD'},
                     lines=[line('asset', 'Cash and cash equivalents', 'interest_bearing', 1e8), line('liability', 'Term loan', 'debt', 1.5e8)])
            x.update(screen)
            (sd / 'EX-AAA.json').write_text(json.dumps(x))
            get = None
            if prices:
                x.update(company='Ex Example Co.', cik=1, **{k: s[k] for k in s if k.startswith('shares')})
                (sd / 'EX-AAA.json').write_text(json.dumps(x))
                get, rows_ = pin.fake_world(dt.date(2026, 12, 1), shares=((2023, 6, 30, 100_000_000),))
                (g / 'INPUTS/prices.csv').write_text(rows_)
            (g / 'INPUTS/business').mkdir()
            said = {'ticker': company or 'EX-AAA', 'url': 'https://filings.example.org/EX-AAA/annual.htm', 'section': {'accession': acc},
                    'asked': sorted(br.PLAIN) if asked is None else asked, 'company': {'main_activity': main, 'described_lines': sorted(lines)},
                    'quotes': {'main_activity': 'We make "small" paper cups for coffee shops', **{k: f'We also run a business of {k} in Ohio' for k in lines}}}
            if raw != 'none':
                (g / 'INPUTS/business/EX-AAA.business.json').write_text(raw or json.dumps(said))
            if rows is not None:
                (g / 'INPUTS/business/EX-AAA.revenue.json').write_text(json.dumps(rows))
            rep, _ = run(g, '2026-12-01', screen_dir=sd, verify=False, price_get=get)
            return rep.read_text()

        def beer(whole=0, part=0, less=0, acc='0001000001-26-000001', **more):
            """a checked reading of revenue 1,000M: `whole` wholly beer, `part` partly, `less` between segments"""
            zero, m = {c: 0 for c in rr.LINES if c not in rr.NEVER}, 1e6
            row = lambda n, cap, v, holds, p: {'n': n, 'caption': cap, 'member': cap, 'value': v * m, 'printed': f'{cap} $ {v} 90', 'holds': holds, 'part': p, 'quote': 'x'}
            return {**{'ticker': 'EX-AAA', 'url': 'https://filings.example.org/EX-AAA/annual.htm', 'sheet': 'x', 'accession': acc, 'period': ['2025-01-01', '2025-12-31'], 'total_printed': 'Total revenue $ 1,000 900',
                    'less': [{'caption': 'Eliminations', 'member': 'x', 'value': -less * m, 'printed': f'Eliminations ( {less} )'}] if less else [], 'revenue': {'total': 1000 * m, 'other_income': None},
                    'at_least': dict(zero, rev_alcohol=max(whole - less, 0) * m), 'at_most': dict(zero, rev_alcohol=(whole + part) * m, rev_interest=None), 'shared': [],
                    'rows': [r for r in (row(1, 'Beer', whole, ['act_alcohol'], False), row(2, 'Taprooms', part, ['act_alcohol'], True), row(3, 'Cups', 1000 + less - whole - part, [], False)) if r['value']]}, **more}
        biz = lambda text: next((ln for ln in text.split('## What the companies do (B7)')[-1].splitlines() if ln.startswith('| EX-AAA |')), '')
        dic = 'SETS: dic-screen@0.1.0\n'
        for sets in (dic, dry):
            t = biz_run(sets, raw='none')
            if '**Not read: EX-AAA.**' not in t or 'a bank or a brewer can pass them' not in t or biz(t):
                bad.append(f'{sets.strip()}: a report with no reading of the business does not say that nobody read it')
        t = biz_run(dry, lines=['act_alcohol', 'act_pork'])
        if not re.fullmatch(r'\| EX-AAA \| filed 2026 \| none of the listed activities ⟨E(\d+)⟩ \| makes or sells alcoholic drinks ⟨E\d+⟩; raises pigs, or makes or sells pork ⟨E\d+⟩ \| N/A·NOTFOUND \|', biz(t)) \
                or 'not read' in t.lower().split('## what the companies do (b7)')[1].split('## gaps')[0] or 'it does not read the business activity' in t:
            bad.append(f'the reading is not printed as read: {biz(t)!r}')
        if '**EX-AAA: the reader named as a line of business what this set excludes or may exclude** (makes or sells alcoholic drinks; raises pigs' not in t or 'what this set excludes' in biz_run(dry):
            bad.append('a line of business the set excludes is not said, or is said of a company that has none')
        if 'quote="We make \'small\' paper cups for coffee shops" claim=main_activity subject=EX-AAA as_of=2026' not in t or 'claim=act_pork' not in t:
            bad.append('the quotes of the reading are not E-lines, so nothing looks them up again')
        import evidence_to_citations as e2c
        cites_, refused_ = e2c.convert(t, e2c.registry())
        if refused_ or sum(c.get('url', '').endswith('/annual.htm') for c in cites_) != 3:
            bad.append(f'the quotes of the reading do not become citations, so a run that verifies would be lost: {refused_[:2]}')
        eids = re.findall(r'(?m)^\[(E\d+)\]', t)
        if len(eids) != len(set(eids)):
            bad.append(f'two E-lines share an id: {eids}')
        t = biz_run(dry, main='act_alcohol', lines=['act_alcohol'])
        if 'makes or sells alcoholic drinks' not in biz(t) or '| no other |' not in biz(t) or '**EX-AAA: the reader named as its main business what this set excludes or may exclude**' not in t:
            bad.append(f'a brewer under derayah-opportunistic: {biz(t)!r}')
        t = biz_run(dic, main='act_alcohol', lines=['act_alcohol'], prices=True, form='10-Q', period='2026-06-30')
        eids = re.findall(r'(?m)^\[(E\d+)\]', t)
        if not biz(t).endswith('| FAIL |') or '**EX-AAA fails this set on its main business** (makes or sells alcoholic drinks)' not in t or '| PASS | PASS |\n' not in t \
                or len(eids) != len(set(eids)) or f'⟨{next((i for i, ln in ((ln[1:].split("]")[0], ln) for ln in t.splitlines() if "claim=main_activity" in ln)), "")}⟩' not in biz(t):
            bad.append(f'a brewer with little debt under dic-screen: {biz(t)!r}')
        for label, main_, lines_, want in (('a maker of weapons', 'act_weapons_conventional', ['act_weapons_conventional'], 'as its main business'),
                                           ('two lines, and the reader cannot tell which is the main one', 'unclear', ['act_weapons_conventional'], 'as a line of business')):
            t = biz_run(dic, main=main_, lines=lines_)
            if not biz(t).endswith('| ACTIVITY-UNRESOLVED |') or f'**EX-AAA: the reader named {want} what this set excludes or may exclude**' not in t or 'fails this set on its main business' in t \
                    or (main_ == 'unclear') != (br.UNCLEAR_WORDS in biz(t)):
                bad.append(f'{label}, under dic-screen, is held and said: {biz(t)!r}')
        # what decides a line of business the set names: the amount only where the set asks for a share, and B7 is on the list of open tests until it is read
        for label, sets_, kw, want, listed in (
                ('nobody read it', dic, {'raw': 'none'}, None, True), ('none of the listed activities', dic, {}, None, False),
                ('a beer line beside another business', dic, {'lines': ['act_alcohol']}, 'so B7 does not fail it', False),
                ('two lines, main one unclear', dic, {'main': 'unclear', 'lines': ['act_alcohol']}, 'find out which line is the main business', True),
                ('a maker of weapons', dic, {'main': 'act_weapons_conventional', 'lines': ['act_weapons_conventional']}, 'no share of revenue settles that', True),
                ('a set that asks for a share', dry, {'lines': ['act_alcohol']}, 'read what share of its revenue that is', True)):
            t = biz_run(sets_, prices=sets_ == dic, **kw)
            says = [w for w in ('so B7 does not fail it', 'find out which line is the main business', 'no share of revenue settles that', 'read what share of its revenue that is') if w in t]
            left_ = [ln for ln in t.splitlines() if ln.startswith('- EX-AAA: set result')]
            if says != ([want] if want else []) or len(left_) != 1 or ('B7 (excluded activities)' in left_[0]) != listed:
                bad.append(f'{label}: what is still open: {says!r}, {left_!r}')
        was, globals()['b7_of'] = b7_of, lambda s: {}               # a set whose words have no entries
        try:
            t = biz_run(dic, main='act_alcohol', lines=['act_alcohol'])
        finally:
            globals()['b7_of'] = was
        if not biz(t).endswith('| not tested: decide it yourself |') or 'No code applies this set\'s business test' not in t:
            bad.append(f'a set with no entries: {biz(t)!r}')
        for label, kw, want in (('another annual report', {'acc': '0001000001-26-000009'}, 'the annual report screened here is 0001000001-26-000001'),
                                ('another annual report than the 20-F screened', {'acc': '0001000001-26-000009', 'form': '20-F'}, 'the annual report screened here is 0001000001-26-000001'),
                                ('an old reading beside a quarterly screen', {'acc': '0001000001-24-000009', 'form': '10-Q'}, 'read the newest annual report'),
                                ('not asked about pork', {'asked': [k for k in sorted(br.PLAIN) if k != 'act_pork']}, 'the reader was not asked about act_pork')):
            t = biz_run(dry, **kw)
            if want not in t or biz(t) or 'claim=main_activity' in t or '**Not read: EX-AAA.**' not in t:
                bad.append(f'a reading that must not be used ({label}): {biz(t)!r}')
        old = biz_run(dry, acc='0001000001-24-000009', form='10-Q', main='act_alcohol', lines=['act_alcohol', 'act_pork'])
        if 'read the newest annual report. It named: makes or sells alcoholic drinks; raises pigs' not in old or 'It named' in biz_run(dry, acc='0001000001-24-000009', form='10-Q'):
            bad.append('a reading that is not used does not say what it named, or names something where it named nothing')
        if '| filed 2025 |' not in biz(biz_run(dic, acc='0001000001-25-000009', form='10-Q')):
            bad.append('last year\'s annual report beside a quarterly screen is a reading that counts')
        ok_ = {'ticker': 'EX-AAA', 'url': 'https://filings.example.org/a.htm', 'section': {'accession': '0001000001-26-000001'}, 'asked': []}
        for label, kw in (('another company', {'company': 'EX-BBB'}), ('no JSON', {'raw': '{nope'}), ('a list', {'raw': '[]'}),
                          ('a line with no quote', {'raw': json.dumps(dict(ok_, company={'main_activity': 'other', 'described_lines': ['act_pork']}, quotes={'main_activity': 'x'}))}),
                          ('an unknown activity', {'raw': json.dumps(dict(ok_, company={'main_activity': 'act_cups', 'described_lines': []}, quotes={'main_activity': 'x'}))})):
            refuse(f'a business file of {label}', lambda kw=kw: biz_run(dry, **kw))
        # the revenue rows beside the business reading: fail on what they hold at least, open between, never a pass
        table = lambda text: [ln for ln in text.split('## What share of revenue it brings')[-1].split('\n## ')[0].splitlines() if ln.startswith('| EX-AAA |')] if '## What share' in text else []
        for label, kw, b7_, cell, fails in (('wholly beer, over the limit', {'whole': 70, 'less': 10}, 'FAIL', '| 6.0% ⟨CALC⟩ | 7.0% ⟨CALC⟩ | Beer $70.0M ⟨E', True),
                                            ('beer in part, on both sides of the limit', {'part': 70}, 'BORDERLINE', '| 0: no row is known to be wholly this | 7.0% ⟨CALC⟩ | Taprooms $70.0M ⟨E', False),
                                            ('little beer', {'whole': 10}, 'ACTIVITY-UNRESOLVED', '| 1.0% ⟨CALC⟩ | 1.0% ⟨CALC⟩ | Beer $10.0M ⟨E', False)):
            t = biz_run(dry, lines=['act_alcohol'], rows=beer(**kw))
            left_ = [ln for ln in t.splitlines() if ln.startswith('- EX-AAA: set result')]
            screen_ = next(ln for ln in t.splitlines() if ln.startswith('| EX-AAA |'))
            if not biz(t).endswith(f'| {b7_} |') or len(table(t)) != 1 or cell not in table(t)[0] or screen_.endswith('| FAIL |') != fails or bool(left_) == fails \
                    or ('fails this set on the share of revenue' in t) != fails or (f'stands below: B7 is {b7_}' in t) == fails or 'no share of revenue settles' in t or 'read what share of its revenue' in t or ('B7 is BORDERLINE on these rows' in t) != (b7_ == 'BORDERLINE') \
                    or b7_ == 'BORDERLINE' and 'B7 (its revenue rows lie on both sides of the limit)' not in left_[0] or 'fails this set on its main business' in t:
                bad.append(f'revenue rows, {label}: {biz(t)!r}, {table(t)!r}, {screen_[-40:]!r}, {left_!r}')
            if s2e.recheck_text(t) or e2c.convert(t, e2c.registry())[1] or 'quote="Total revenue $ 1,000 900" value=1000000000 ' not in t:
                bad.append(f'revenue rows, {label}: a share or an amount does not follow from its E-lines: {s2e.recheck_text(t)[:2]!r}')
        for label, other_, b7_ in (('both counted', 'act_tobacco', 'FAIL'), ('one counted', 'act_defence_non_weapon', 'BORDERLINE')):
            r_ = beer(part=70)
            line_ = rr.REG[other_]['revenue_classes'][0]
            r_['rows'][0].update(holds=['act_alcohol', other_], part=False)
            r_['at_most'][line_], r_['shared'] = 70e6, [{'lines': sorted(['rev_alcohol', line_]), 'value': 70e6}]
            t = biz_run(dry, lines=['act_alcohol'], rows=r_)
            if not biz(t).endswith(f'| {b7_} |') or '- EX-AAA: 7.0% ⟨CALC⟩ of revenue (⟨E' not in t or 'in rows that hold only alcohol and ' not in t or 'Taprooms $70.0M ⟨E' not in t or '⟩ shared |' not in table(t)[0] \
                    or ('rows in part or shared it is' in t) != (b7_ == 'BORDERLINE') or s2e.recheck_text(t):
                bad.append(f'a revenue row shared by two activities, {label}: {biz(t)!r}, {table(t)!r}, {s2e.recheck_text(t)[:2]!r}')
        t = biz_run(dry, rows=beer())
        if '| EX-AAA | none of the listed activities | | | all 1 rows, revenue $1,000.0M ⟨E' not in t:
            bad.append(f'revenue rows that hold nothing listed: {table(t)!r}')
        for label, kw, want in (('no business reading', {'raw': 'none'}, 'no checked reading of its business stands beside it'),
                                ('a business reading that is not used', {'acc': '0001000001-26-000009'}, 'the reading of its business and the one of its revenue rows are not used')):
            t = biz_run(dry, rows=beer(whole=70), **kw)
            if want not in t or table(t):
                bad.append(f'revenue rows beside {label}: {table(t)!r}')
        for label, rows_ in (('another report', beer(whole=70, acc='0001000001-26-000009')), *((f'an older version, no {gone}', {k: v for k, v in beer(whole=70).items() if k != gone}) for gone in ('less', 'shared'))):
            refuse(f'revenue rows of {label}', lambda rows_=rows_: biz_run(dry, rows=rows_))
        import run_quick_read as rq_
        g = std_fork(dry)
        rep5, _ = run(g, '2026-12-06', screen_dir=fx / 'screens', verify=False)
        plan = rq_.build_plans(g, '2026-12-06', None, ROOT / 'profiles/quick.json')
        if plan['track'] != 'derayah-opportunistic@0.1.0':
            bad.append(f'the reading pass does not take the set from the run: {plan["track"]}')
        asked, real = [], subprocess.run                      # --live: the annual report for a set that reads audited accounts, else the latest
        had = os.environ.get('SEC_USER_AGENT')
        os.environ['SEC_USER_AGENT'] = 'selftest'
        subprocess.run = lambda a, **k: (asked.append('--annual' in a), type('R', (), {'returncode': 0, 'stderr': ''})())[1]
        try:
            for sid in ('derayah-opportunistic', 'dic-screen'):
                try:
                    run(std_fork(f'SETS: {sid}@0.1.0\n'), '2026-12-07', live=True, verify=False)
                except Exception:  # noqa: BLE001  no screen file is written here: only the command matters
                    pass
        finally:
            subprocess.run = real
            os.environ.pop('SEC_USER_AGENT')
            if had is not None:
                os.environ['SEC_USER_AGENT'] = had
        # the SEC does not answer, or refuses: an error with its cause, no report (so the day's second try is not refused), no log row
        import contextlib, io
        def live(rc, err, flags=(), only=None):
            g, seen, out_ = fork(), [], io.StringIO()
            log = (g / 'LEDGER/run_log.md').read_text()

            def fake(a, **k):
                seen.append(1)
                return type('R', (), {'returncode': rc, 'stderr': err, 'stdout': ''})()
            subprocess.run, os.environ['SEC_USER_AGENT'] = fake, 'selftest'
            try:
                with contextlib.redirect_stdout(out_):
                    code = main(['--fork', str(g), '--date', '2026-02-07', '--live', *flags])
            finally:
                subprocess.run = real
                os.environ.pop('SEC_USER_AGENT')
                if had is not None:
                    os.environ['SEC_USER_AGENT'] = had
            wrote = any([(g / 'TESTS/RUN_S-2026-02-07.md').exists(), (g / 'LEDGER/run_log.md').read_text() != log])
            return code, out_.getvalue(), wrote, len(seen)
        for what, rc, err in (('an outage', 1, 'URLError: down'), ('a refusal', 3, 'STOPPED: SEC refused x (403)')):
            code, said, wrote, _ = live(rc, err)
            if code != 1 or err not in said or wrote:
                bad.append(f'{what} must end the run with its cause and no report: exit {code}, written {wrote}, said {said[:120]!r}')
        long_ = 'STOPPED: SEC refused x (403): ' + 'y' * 400 + '. Not read: EX-AAA.'
        if f'(What the screen said: {long_})' not in live(3, 'a line before it\n' + long_)[1]:
            bad.append("the screen's refusal must be told whole, from its first word")
        for cause, want in (('STOPPED: SEC refused x (429): too many requests', "It is the SEC's answer, and nothing is wrong with your setup"),
                            ('STOPPED: SEC refused x (403): too many requests from this internet address', "It is the SEC's answer, and nothing is wrong with your setup"),
                            ('STOPPED: SEC refused x (403): y', 'Look at SEC_USER_AGENT first'), ('STOPPED: the SEC did not answer (z)', 'The SEC did not answer')):
            said = live(3, cause)[1]
            if want not in said or 'No report was written' not in said:
                bad.append(f'a person is not told what happened: {cause!r} gave {said[:160]!r}')
        # the citation check, by stand-ins for its two scripts: a refusal there keeps the report and marks it; a bad quote or a page gone does not
        def cited(rc, out, only=None):
            g = fork()
            if only:
                p = g / 'INPUTS/portfolio.md'
                p.write_text('\n'.join(x for x in p.read_text().split('\n') if '| EX-' not in x or only in x))
            asked_ = []

            def fake(a, **k):
                v = any(str(x).endswith('verify_citations.py') for x in a)
                asked_.append(v)
                if not v:                                          # the E-lines are really turned into citations: a bad quote is named from them
                    return real(a, **k)
                return type('R', (), {'returncode': rc, 'stdout': out, 'stderr': ''})()
            out_ = io.StringIO()
            subprocess.run = fake
            try:
                with contextlib.redirect_stdout(out_):
                    code = main(['--fork', str(g), '--date', '2026-02-08', '--screen-dir', str(fx / 'screens')])
            finally:
                subprocess.run = real
            rep_ = g / 'TESTS/RUN_S-2026-02-08.md'
            return code, rep_.read_text() if rep_.exists() else None, out_.getvalue(), len(asked_)
        code, t, said, _ = cited(3, 'SEC REFUSED (429): https://www.sec.gov/x\nEXIT 3: 2 UNREACHABLE')
        if code != 0 or 'CITATIONS: NOT VERIFIED' not in (t or '') or '\n## NEEDS A HUMAN' not in t or 'NOT verified' not in said:
            bad.append(f'a refusal at the citation check must keep the report and mark it: exit {code}, {said[:160]!r}')
        for what, rc, out in (('a bad quote', 1, 'EXIT 1: a quote is NOT-FOUND'), ('a bad quote beside a refusal', 1, 'SEC REFUSED (429): x\nEXIT 1: y'),
                              ('a page that is gone', 3, 'EXIT 3: 1 UNREACHABLE')):
            code, t, said, _ = cited(rc, out)
            if code != 1 or t is not None:
                bad.append(f'{what} must end the run with no report: exit {code}')
            if what == 'a bad quote' and '"Total assets' not in cited(1, 'E1 filing NOT-FOUND 0/2 https://x\nEXIT 1: a quote is NOT-FOUND')[2]:
                bad.append('the error of a bad quote must name the quote: no report is written that could')
        code, t, said, _ = cited(0, 'EXIT 0')
        if code != 0 or 'NOT VERIFIED' in (t or 'NOT VERIFIED') or 'NEEDS A HUMAN' in t:
            bad.append(f'a verified report must not be marked: exit {code}')
        code, t, said, n_ = cited(1, 'EXIT 1: no citations read', only='EX-FND')
        if code != 0 or n_ or 'EX-FND' not in (t or '') or 'no filing was read' not in t:
            bad.append(f'a book of funds only must get its report: exit {code}, {n_} call(s), {said[:160]!r}')
        code, said, wrote, n_ = live(0, '', ('--offline',))
        if code != 1 or n_ or 'cannot be --offline' not in said:
            bad.append(f'--live --offline must be refused before any request: exit {code}, {n_} call(s)')
        if asked != [True, False]:
            bad.append(f'--annual must be asked for the audited set and never for DIC: {asked}')
    except Exception as e:  # noqa: BLE001
        bad.append(f'a total-assets run failed: {type(e).__name__}: {e}')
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
