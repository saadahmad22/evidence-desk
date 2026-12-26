#!/usr/bin/env python3
"""scripts/screen_to_evidence.py: step 4 of the S job (DESIGN.md §1.6, design/profiles.md §3). Zero model tokens, no network.

Reads what `scripts/sec_balance_sheet_screen.py --out-dir DIR` wrote (DIR/<TICKER>.json) and turns it into
  * E-lines: every balance-sheet row the screen counted (and every row it left to read) becomes one evidence line. A value the
    screen took from an XBRL fact (`via` xbrl_fact: the statement page does not print it) cites the screen's `source` page and
    quotes its record instead; with no such source the run stops (never an invented quote, never a dropped debt)
        [E3] tool=script module=input.sec-filings@0.1.0 kind=filing access=public url=<R page> quote="<caption> <value as printed>" value=<dollars> subject=<ticker> as_of=<period>
    the quote is the caption and the value as the statement printed it (the dollar value divided by the statement's scale);
  * a ⟨CALC:...⟩ for each sum and each ratio, computed here from those E-lines and rechecked by `recheck`;
  * the typed gaps (N/A·...) the screen left: a ticker it could not read, a row to read, no price, no debt row;
  * one company record per ticker for criteria/evaluate.py, carrying only what the E-lines support.

Nothing here decides a verdict and nothing invents a number: a figure with no E-line is a typed N/A. Market-value tests are
`N/A·NOTOOL` here (scripts/run_s.py adds them when INPUTS/prices.csv exists); the ratios printed are of TOTAL ASSETS and
labelled so, never DIC's. `recheck` also reads the price lines: `[Un]` is a row of the operator's own file.

  screen_to_evidence.py IN_DIR --out-dir OUT [--start N]     writes OUT/evidence.md and OUT/screen.json; exit 0, 1 on any error
  screen_to_evidence.py --recheck OUT                        recompute every sum and ratio from the E-lines; exit 0 or 1
  screen_to_evidence.py --selftest [--mutant NAME]           one planted defect per rule; a mutant must make it print `selftest FAIL`
An unreadable, empty or malformed input is an error, never an empty report.
"""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_citations  # noqa: E402  the match rule the run's own check applies

MUTANT = None
MODULE = 'input.sec-filings@0.1.0'
COUNTED = {('asset', 'interest_bearing'): 'ib', ('liability', 'debt'): 'debt', ('liability', 'hybrid'): 'hybrid',
           ('equity', 'hybrid'): 'hybrid', ('liability', 'finance_lease'): 'finance_lease', ('liability', 'lease'): 'lease_unspecified'}
REVIEW = {('asset', 'review'), ('liability', 'review')}
SHOWN = {('liability', 'operating_lease')}              # printed, never counted under DIC (blocks.json B1 excluded_lines)
EVAL_LINES = {'ib': 'deposits_interest_bearing', 'debt': 'loans', 'hybrid': 'hybrid', 'finance_lease': 'finance_lease',
              'lease_unspecified': 'lease_unspecified'}
NOTOOL = 'N/A·NOTOOL (no INPUTS/prices.csv: the market-value tests are not decided here; SETUP.md, the price file)'


class InputError(Exception):
    pass


def printed(value, scale):
    """The value as the statement printed it: dollars divided by the statement's scale, with thousands separators."""
    x = value / scale
    return f'{x:,.0f}' if abs(x - round(x)) < 1e-9 else f'{x:,.3f}'.rstrip('0').rstrip('.')


def eline(eid, url, quote, value, subject, as_of):
    q = quote.replace('"', "'")
    return (f'[{eid}] tool=script module={MODULE} kind=filing access=public url={url} quote="{q}" '
            f'value={value:.0f} subject={subject} as_of={as_of}')


def need(d, key, where):
    if not isinstance(d, dict) or key not in d or d[key] in (None, ''):
        raise InputError(f'{where}: `{key}` is missing')
    return d[key]


def convert_one(r, n):
    """One ticker's screen JSON -> (record, next E number). Raises InputError on a malformed one."""
    tk = need(r, 'ticker', 'screen file')
    if 'error' in r:
        return ({'ticker': tk, 'status': 'N/A·NOFILING', 'gaps': [f'N/A·NOFILING: {str(r["error"])[:160]}'], 'elines': [],
                 'calcs': [], 'company': None, 'checks': []}, n)
    ev = need(r, 'evidence', tk)
    url = need(ev, 'balance_sheet', f'{tk}.evidence')
    bs = need(r, 'balance_sheet', tk)
    scale = float(need(bs, 'scale', f'{tk}.balance_sheet'))
    if scale <= 0:
        raise InputError(f'{tk}: scale {scale} is not positive')
    as_of = need(r, 'period', tk)
    lines = need(r, 'lines', tk)
    ta = need(r, 'total_assets', tk)
    elines, calcs, gaps, groups, rows = [], [], [], {}, []

    def add(caption, value, row=None):
        nonlocal n
        eid = f'E{n}'
        n += 1
        page, quote = url, f'{caption} {printed(value, scale)}'          # the statement page and what it prints
        if row and row.get('via') == 'xbrl_fact' and MUTANT != 'xbrl_on_face':
            src = row.get('source') or {}
            page, quote = src.get('url'), src.get('quote') or ''
            if MUTANT != 'xbrl_unsourced' and not (page and re.search(rf'"val":\s*{value:.0f}\b', quote)):
                raise InputError(f'{tk}: {caption}: an XBRL value with no source record that carries it; run the screen again')
        elines.append(eline(eid, page, quote, value, tk, as_of))
        return eid

    ta_id = add('Total assets', ta)
    for l in lines:
        key = (l.get('side'), l.get('class'))
        if key in COUNTED:
            eid = add(l['caption'], l['value'], l)
            g = COUNTED[key]
            if MUTANT == 'review_counted':
                pass
            groups.setdefault(g, []).append((eid, l['value']))
            rows.append((eid, l['caption'], g))
        elif key in REVIEW:
            eid = add(l['caption'], l['value'], l)
            gaps.append(f'N/A·REVIEW: {l["caption"]} [{eid}] is a row to read in the filing\'s note before it is counted')
            if MUTANT == 'review_counted':
                groups.setdefault('ib' if key[0] == 'asset' else 'debt', []).append((eid, l['value']))
        elif key in SHOWN:
            eid = add(l['caption'], l['value'], l)
            gaps.append(f'not counted: {l["caption"]} [{eid}] is an operating lease (never in the DIC debt numerator)')
    for c in r.get('checks') or []:
        gaps.append(f'screen check: {str(c)[:200]}')
        if str(c).startswith('finance-lease XBRL lookup failed'):
            gaps.append('N/A·NOTOOL: finance leases were not read: the debt sum and its ratio may be short of them')
    gaps.append(f'market-value tests: {NOTOOL}')
    company = {'total_assets': ta, 'lines': {}, 'main_activity': 'other', 'about': f'{tk}: from the screen, E-lines {ta_id}..E{n - 1}'}
    ids = lambda g: [e for e, _ in groups.get(g, [])]
    for g, rows_g in sorted(groups.items()):
        s = sum(v for _, v in rows_g)
        calcs.append({'name': f'{g}_total', 'expr': '+'.join(ids(g)), 'value': s})
        company['lines'][EVAL_LINES[g]] = s
    for g in ('debt', 'ib'):
        if g not in groups:
            gaps.append(f'N/A·NOROWS: the balance sheet prints no {"debt" if g == "debt" else "interest-bearing asset"} row counted here')
    num_ids = [e for g in ('debt', 'hybrid', 'finance_lease', 'lease_unspecified') for e in ids(g)]
    if num_ids:
        calcs.append({'name': 'debt_numerator_over_total_assets', 'expr': f'({"+".join(num_ids)})/{ta_id}',
                      'value': sum(v for g in ('debt', 'hybrid', 'finance_lease', 'lease_unspecified') for _, v in groups.get(g, [])) / ta,
                      'note': 'of TOTAL ASSETS, information only: DIC divides by market capitalisation'})
    if ids('ib'):
        calcs.append({'name': 'interest_bearing_over_total_assets', 'expr': f'({"+".join(ids("ib"))})/{ta_id}',
                      'value': sum(v for _, v in groups['ib']) / ta,
                      'note': 'of TOTAL ASSETS, information only: DIC divides by market capitalisation'})
    if MUTANT == 'invented':
        calcs.append({'name': 'invented', 'expr': ta_id, 'value': ta * 1.01})
    return ({'ticker': tk, 'status': 'READ', 'as_of': as_of, 'elines': elines, 'calcs': calcs, 'gaps': gaps,
             'company': company, 'checks': list(r.get('checks') or []), 'ta_id': ta_id}, n)


def read_inputs(in_dir):
    d = Path(in_dir)
    files = sorted(d.glob('*.json')) if d.is_dir() else []
    if not files:
        raise InputError(f'{in_dir}: no <TICKER>.json files (an unreadable or empty input is an error, never a pass)')
    out = []
    for f in files:
        try:
            out.append(json.loads(f.read_text(encoding='utf-8')))
        except (OSError, ValueError) as e:
            raise InputError(f'{f.name}: unreadable ({type(e).__name__})')
    return out


def convert(results, start=1):
    n, recs = start, []
    for r in results:
        rec, n = convert_one(r, n)
        recs.append(rec)
    return recs


def render_evidence(recs, sub='###'):
    out = ['## Evidence (S job; every number below is a script reading of a filing, `tool=script`)', '']
    for rec in recs:
        out.append(f'{sub} {rec["ticker"]}: {rec["status"]}' if sub else f'**{rec["ticker"]}: {rec["status"]}**')
        out += rec['elines']
        for c in rec['calcs']:
            v = c['value']
            out.append(f'⟨CALC:{c["expr"]}⟩ {c["name"]} = {v:,.0f}' if abs(v) >= 10 else f'⟨CALC:{c["expr"]}⟩ {c["name"]} = {100 * v:.1f}%')
        out += [f'- {g}' for g in rec['gaps']]
        out.append('')
    return '\n'.join(out)


# ------------------------------------------------------------------ recheck: every CALC from its E-lines alone
EL = re.compile(r'^\[([EU]\d+)\].*?\bvalue=(-?\d+(?:\.\d+)?)\b')
CALC = re.compile(r'^⟨CALC:([^⟩]+)⟩ (\S+) = (-?[\d,.]+)(%?)\s*$')


def recheck_text(text):
    vals, errs, n = {}, [], 0
    for ln in text.splitlines():
        m = EL.match(ln)
        if m:
            vals[m.group(1)] = float(m.group(2))
    for ln in text.splitlines():
        m = CALC.match(ln)
        if not m:
            continue
        n += 1
        expr, name, shown, pct = m.groups()
        try:
            got = eval(re.sub(r'[EU]\d+', lambda t: repr(vals[t.group(0)]), expr), {'__builtins__': {}}, {})
        except (KeyError, SyntaxError, ZeroDivisionError):
            errs.append(f'{name}: ⟨CALC:{expr}⟩ cites an E-id with no E-line (or is not arithmetic)')
            continue
        want = float(shown.replace(',', ''))
        have = round(got * 100, 1) if pct else round(got)
        if abs(have - want) > (0.05 if pct else 0.5) and MUTANT != 'recheck_blind':
            errs.append(f'{name}: the line says {shown}{pct}, its E-lines give {have:,}{pct}')
    if not n:
        errs.append('no ⟨CALC⟩ line found: an empty recheck is not a pass')
    return errs


def run(in_dir, out_dir, start=1):
    recs = convert(read_inputs(in_dir), start)
    text = render_evidence(recs)
    errs = recheck_text(text) if any(r['calcs'] for r in recs) else []
    if errs:
        raise InputError('; '.join(errs))
    od = Path(out_dir)
    od.mkdir(parents=True, exist_ok=True)
    (od / 'evidence.md').write_text(text, encoding='utf-8')
    (od / 'screen.json').write_text(json.dumps({'screen': 'screen/1', 'tickers': recs}, indent=1, ensure_ascii=False), encoding='utf-8')
    return recs


# ------------------------------------------------------------------ self-test
def fixture(tk='EX-AAA'):
    row = lambda side, cap, cls, v: {'side': side, 'caption': cap, 'tag': 'ex:Tag', 'value': v, 'class': cls, 'via': None}
    return {'ticker': tk, 'cik': 1000001, 'form': '10-Q', 'accession': '0001000001-26-000001', 'period': '2026-06-30',
            'evidence': {'balance_sheet': f'https://filings.example.org/{tk}/R2.htm'},
            'balance_sheet': {'scale': 1000.0, 'currency': 'USD'},
            'total_assets': 1000000000.0, 'checks': ['read the note before counting: Notes receivable'],
            'lines': [row('asset', 'Cash and cash equivalents', 'interest_bearing', 100000000.0),
                      row('asset', 'Notes receivable', 'review', 40000000.0),
                      row('liability', 'Term loan', 'debt', 150000000.0),
                      row('liability', 'Senior notes', 'debt', 50000000.0),
                      row('liability', 'Operating lease liability', 'operating_lease', 10000000.0),
                      row('liability', 'Accounts payable', 'other', 30000000.0)]}


def selftest():
    bad = []

    def expect(name, got, want):
        if got != want:
            bad.append(f'{name}: got {got!r}, wanted {want!r}')

    recs = convert([fixture(), {'ticker': 'EX-BBB', 'error': 'not in the SEC ticker map'}])
    a, b = recs
    expect('ticker read', a['status'], 'READ')
    expect('debt rows summed from their own E-lines', {c['name']: c['value'] for c in a['calcs']}['debt_total'], 200000000.0)
    expect('review row is a gap, not counted', {c['name']: c['value'] for c in a['calcs']}['ib_total'], 100000000.0)
    expect('review gap printed', any(g.startswith('N/A·REVIEW') for g in a['gaps']), True)
    expect('operating lease shown not counted', 'lease_unspecified' in a['company']['lines'], False)
    expect('market-value tests typed N/A', any('N/A·NOTOOL' in g for g in a['gaps']), True)
    expect('unreadable ticker has no E-line and a typed gap', (b['elines'], b['status']), ([], 'N/A·NOFILING'))
    expect('company carries only supported figures', sorted(a['company']['lines']), ['deposits_interest_bearing', 'loans'])
    expect('quote is the printed value', 'quote="Term loan 150,000"' in ' '.join(a['elines']), True)
    text = render_evidence(recs)
    expect('recheck passes the true text', recheck_text(text), [])
    expect('recheck catches an edited CALC', bool(recheck_text(text.replace('debt_total = 200,000,000', 'debt_total = 201,000,000'))), True)
    expect('recheck catches an edited E-line', bool(recheck_text(text.replace('value=150000000', 'value=151000000'))), True)
    expect('recheck catches a CALC citing a missing E-id', bool(recheck_text(text.replace('⟨CALC:E4+E5⟩', '⟨CALC:E4+E99⟩'))), True)
    expect('recheck of no CALC is an error', bool(recheck_text('nothing')), True)
    priced = '[E1] x value=2.500000 s\n[U1] x value=4 s\n⟨CALC:E1*U1⟩ cap = 10\n'
    expect('recheck reads a decimal price and a file row', recheck_text(priced), [])
    expect('recheck catches an edited file row', bool(recheck_text(priced.replace('value=4', 'value=5'))), True)
    d = Path(tempfile.mkdtemp())
    try:
        read_inputs(d)
        bad.append('an empty input directory passed')
    except InputError:
        pass
    (d / 'x.json').write_text('{broken')
    try:
        read_inputs(d)
        bad.append('a broken input file passed')
    except InputError:
        pass
    (d / 'x.json').write_text(json.dumps({'ticker': 'EX-CCC', 'lines': []}))
    try:
        convert(read_inputs(d))
        bad.append('a screen file with no balance sheet passed')
    except InputError:
        pass
    # EX-LSE (made up): a finance lease that is an XBRL fact with no row on the statement. Its E-line cites the page that has it.
    rec = '"end":"2026-06-30","val":25000000,"accn":"0001000001-26-000001"'
    api = 'https://data.example.org/EX-LSE/FinanceLeaseLiability.json'
    lse = fixture('EX-LSE')
    lse['lines'].append({'side': 'liability', 'caption': 'Finance lease liabilities (an XBRL fact)', 'tag': 'ex:Lease',
                         'value': 25000000.0, 'class': 'finance_lease', 'via': 'xbrl_fact', 'source': {'url': api, 'quote': rec}})
    x = convert([lse])[0]
    ln = next((e for e in x['elines'] if 'value=25000000 ' in e), '')
    q = re.search(r' url=(\S+) quote="([^"]*)"', ln)
    served = '{"units":{"USD":[{' + rec + '}]}}'
    expect('an XBRL value cites the page that carries it, and the quote is on that page',
           (q.group(1), verify_citations.verdict(q.group(2), served)[0]) if q else None, (api, 'VERIFIED'))
    expect('the XBRL lease stays in the debt sum', {c['name']: c['value'] for c in x['calcs']}.get('finance_lease_total'), 25000000.0)
    for label, src in (('no source', None), ('a source that does not carry the value', {'url': api, 'quote': '"val":1'})):
        lse['lines'][-1]['source'] = src
        try:
            convert([lse])
            bad.append(f'an XBRL value with {label} was written as evidence')
        except InputError:
            pass
    recs2 = convert([fixture()])
    expect('a clean run rechecks clean (an invented figure would not)', recheck_text(render_evidence(recs2)), [])
    shutil.rmtree(d, ignore_errors=True)
    for m in bad:
        print('  ' + m)
    print(('selftest FAIL: ' + str(len(bad)) + ' wrong') if bad else 'selftest ok: screen_to_evidence')
    return 1 if bad else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    try:
        if argv[:1] == ['--recheck']:
            errs = recheck_text(Path(argv[1], 'evidence.md').read_text(encoding='utf-8'))
            for e in errs:
                print('refused: ' + e)
            print('recheck ok' if not errs else f'{len(errs)} refusal(s)')
            return 1 if errs else 0
        if len(argv) >= 3 and argv[1] == '--out-dir':
            start = int(argv[argv.index('--start') + 1]) if '--start' in argv else 1
            recs = run(argv[0], argv[2], start)
            print(f'{len(recs)} ticker(s): {sum(len(r["elines"]) for r in recs)} E-line(s) written to {argv[2]}')
            return 0
    except (InputError, OSError, ValueError, IndexError) as e:
        print(f'error: {e}')
        return 1
    print(__doc__)
    return 2


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
