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
  screen_to_evidence.py --judge SET OUT                     each ticker's tests under one set, from OUT/screen.json (inputs of `--facts`)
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
FACT_INPUTS = ('book_equity', 'book_equity_total', 'exp_interest')          # sec_balance_sheet_screen.py --facts
NOTOOL = 'N/A·NOTOOL (no INPUTS/prices.csv: the market-value tests are not decided here; SETUP.md, the price file)'


class InputError(Exception):
    pass


def printed(value, scale):
    """The value as the statement printed it: dollars divided by the statement's scale, with thousands separators."""
    x = value / scale
    return f'{x:,.0f}' if abs(x - round(x)) < 1e-9 else f'{x:,.3f}'.rstrip('0').rstrip('.')


def eline(eid, url, quote, value, subject, as_of, more=''):
    q = quote.replace('"', "'")
    shown = f'{value:.6f}'.rstrip('0') if more and value % 1 else f'{value:.0f}'      # an amount per share keeps its cents
    return (f'[{eid}] tool=script module={MODULE} kind=filing access=public url={url} quote="{q}" '
            f'value={shown} subject={subject} as_of={as_of}{more}')


def _carries(x):
    """The fact's XBRL element holds its tag and its value; a record of SEC's concept service holds its value, and its URL the tag."""
    c = re.fullmatch(r'"end":"\d{4}-\d\d-\d\d","val":(-?\d+(?:\.\d+)?)', x.get('quote') or '')
    if c:
        if MUTANT == 'concept_unchecked':
            return True
        return float(c.group(1)) == x['value'] and (x.get('url') or '').endswith(f'/{x["tag"].split(":")[-1]}.json')
    m = re.fullmatch(r'<(?:[\w.-]+:)?([\w.-]+)\b[^>]*>\s*(-?\d+(?:\.\d+)?)\s*</[^>]+>', x.get('quote') or '')
    return bool(m) and m.group(1) == x['tag'].split(':')[-1] and float(m.group(2)) == x['value']


def need(d, key, where):
    if not isinstance(d, dict) or key not in d or d[key] in (None, ''):
        raise InputError(f'{where}: `{key}` is missing')
    return d[key]


def convert_one(r, n):
    """One ticker's screen JSON -> (record, next E number). Raises InputError on a malformed one."""
    tk = need(r, 'ticker', 'screen file')
    if 'error' in r:
        # no answer from the SEC is not "this company has no filing": it says nothing about the company
        na = 'N/A·NOTOOL' if r.get('unread') and MUTANT != 'outage_is_nofiling' else 'N/A·NOFILING'
        why = 'the SEC did not answer, so its filing was not read (this is not "no filing"; run again): ' if na == 'N/A·NOTOOL' else ''
        return ({'ticker': tk, 'status': na, 'gaps': [f'{na}: {why}{str(r["error"])[:160]}'], 'elines': [],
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
        if row and row.get('factors'):                      # shares times the amount per share: two records, and the sum cites their product
            ids = []
            for x in row['factors']:
                if MUTANT != 'factor_unsourced' and not (x.get('url') and _carries(x)):
                    raise InputError(f'{tk}: {caption}: an XBRL value with no source record that carries it; run the screen again')
                elines.append(eline(f'E{n}', x['url'], x['quote'], x['value'], tk, as_of, f' tag={x["tag"]}'))
                ids.append(f'E{n}')
                n += 1
            return '*'.join(ids)
        eid = f'E{n}'
        n += 1
        page, quote = url, f'{caption} {printed(value, scale)}'          # the statement page and what it prints
        if row and row.get('via') == 'xbrl_fact' and MUTANT != 'xbrl_on_face':
            src = row.get('source') or {}
            page, quote = src.get('url'), src.get('quote') or ''
            if MUTANT != 'xbrl_unsourced' and not (page and _carries({'tag': row.get('tag') or '', 'value': value, 'quote': quote, 'url': page})):
                raise InputError(f'{tk}: {caption}: an XBRL value with no source record that carries it; run the screen again')
        elines.append(eline(eid, page, quote, value, tk, (row or {}).get('as_of') or as_of))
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
            gaps.append(f'N/A·REVIEW: {l["caption"]} [{eid}] is a row to read in the filing\'s note before it is counted'
                        + (': it is owed to former owners out of future tax savings, and whether that counts as debt is for your own rule'
                           if re.search(r'tax receivable|\btra\b', l['caption'], re.I) else ''))
            if MUTANT == 'review_counted':
                groups.setdefault('ib' if key[0] == 'asset' else 'debt', []).append((eid, l['value']))
        elif key in SHOWN:
            eid = add(l['caption'], l['value'], l)
            gaps.append(f'not counted: {l["caption"]} [{eid}] is an operating lease (never in the DIC debt numerator)')
    facts, fact_calcs = {}, []                                  # --facts: equity and interest expense, each from its own XBRL record
    for name in FACT_INPUTS if 'fact_inputs' in r else ():
        d = r['fact_inputs'].get(name) or {'na': 'N/A·NOTFOUND: the screen file has no entry for it'}
        if 'na' in d:
            gaps.append(f'{d["na"]} [{name}]')
            continue
        expr = ''
        for sign, x in d['parts']:
            if not (x.get('url') and _carries(x)):
                raise InputError(f'{tk}: {name}: an XBRL fact with no record that carries it; run the screen again')
            elines.append(eline(f'E{n}', x['url'], x['quote'], x['value'], tk, x['end'],
                                f' tag={x["tag"]} period={x["start"] + ".." if x.get("start") else ""}{x["end"]}'))
            expr += ('-' if sign < 0 else '+' if expr else '') + f'E{n}'
            n += 1
        facts[name] = d['value'] if MUTANT != 'fact_invented' else d['value'] + 1
        fact_calcs.append({'name': name, 'expr': expr, 'value': facts[name]})
        if d.get('note'):
            gaps.append(f'{name}: {d["note"]}')
    if 'exp_interest' in facts:
        gaps.append('N/A·NOTFOUND: no revenue line is read here, so a test of interest expense against revenue is not decided '
                    '(give `revenue` only together with its interest income and other counted lines: a line left out reads as zero)')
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
    calcs += fact_calcs
    held = None
    if facts:
        import run_s                                            # its table says which open check leaves which test undecided (it imports this file)
        put = lambda lines: dict(company, lines=dict(lines, **{k: v for k, v in facts.items() if k.startswith('exp_')}),
                                 **{k: v for k, v in facts.items() if not k.startswith('exp_')})
        still = [str(c)[:120] for c in r.get('checks') or [] if 'IFRS captions' in str(c) or run_s.undecided(str(c))]
        more = {}
        for l in lines:
            if (l.get('side'), l.get('class')) in REVIEW:
                k = run_s.REVIEW_AS[l['side']]
                more[k] = more.get(k, 0) + l['value']
        if (still or more) and MUTANT != 'open_ignored':
            held = {'low': put(company['lines']), 'high': put({k: company['lines'].get(k, 0) + more.get(k, 0) for k in {**company['lines'], **more}}), 'open': still}
            gaps.append(f'{", ".join(facts)}: printed above and not put in the company file, where a row still to read would count as zero: '
                        'judge with `screen_to_evidence.py --judge <set>` (both ways; an open check is never a pass)')
        else:
            company = put(company['lines'])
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
             'company': company, 'checks': list(r.get('checks') or []), 'ta_id': ta_id, **({'held_inputs': held} if held else {})}, n)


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
            if c['name'] in FACT_INPUTS:                        # an amount, also when it is small, zero or below zero
                out.append(f'⟨CALC:{c["expr"]}⟩ {c["name"]} = {v:,.0f}')
                continue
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


def judge(rec, set_id):
    """{block: status} of one record under one set. Rows still to read are counted and left out, and a difference is BORDERLINE; while a
    check is open no test reads PASS."""
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'criteria'))
    import evaluate
    ev = evaluate.build([set_id], 'all', str(Path(evaluate.__file__).parent / 'sets'))
    read = lambda co: {t['block']: t['status'] for t in ev.run(co)['leads'][set_id].get('tests', [])}
    h = rec.get('held_inputs')
    if not h:
        return read(rec['company'])
    low, high = read(h['low']), read(h['high'])
    out = {b: low[b] if low[b] == high.get(b) else 'BORDERLINE' for b in low}
    return {b: 'BORDERLINE' if v == 'PASS' and h['open'] and MUTANT != 'open_passes' else v for b, v in out.items()}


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
    un = convert([{'ticker': 'EX-UNR', 'error': 'URLError: timed out', 'unread': True}])[0]
    expect('no answer from the SEC is not "no filing"', (un['status'], 'did not answer' in un['gaps'][0], un['elines']), ('N/A·NOTOOL', True, []))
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
    rec = '<us-gaap:FinanceLeaseLiability contextRef="c-1" decimals="-3" id="f-1" unitRef="usd">25000000</us-gaap:FinanceLeaseLiability>'
    api = 'https://data.example.org/EX-LSE/ex_htm.xml'
    lse = fixture('EX-LSE')
    lse['lines'].append({'side': 'liability', 'caption': 'Finance lease liabilities (an XBRL fact)', 'tag': 'us-gaap:FinanceLeaseLiability',
                         'value': 25000000.0, 'class': 'finance_lease', 'via': 'xbrl_fact', 'source': {'url': api, 'quote': rec}})
    x = convert([lse])[0]
    ln = next((e for e in x['elines'] if 'value=25000000 ' in e), '')
    q = re.search(r' url=(\S+) quote="([^"]*)"', ln)
    served = '<xbrl>' + rec + '</xbrl>'
    expect('an XBRL value cites the page that carries it, and the quote is on that page',
           (q.group(1), verify_citations.verdict(q.group(2), served)[0]) if q else None, (api, 'VERIFIED'))
    expect('the XBRL lease stays in the debt sum', {c['name']: c['value'] for c in x['calcs']}.get('finance_lease_total'), 25000000.0)
    for label, src in (('no source', None), ('a source that does not carry the value', {'url': api, 'quote': rec.replace('25000000', '1')})):
        lse['lines'][-1]['source'] = src
        try:
            convert([lse])
            bad.append(f'an XBRL value with {label} was written as evidence')
        except InputError:
            pass
    # EX-PRF (made up): preferred stock as shares times the amount per share, two records; EX-INS: an amount from SEC's concept service, with its own date
    el = lambda tag, v: {'tag': f'us-gaap:{tag}', 'value': float(v), 'url': api, 'quote': f'<us-gaap:{tag} contextRef="c-1" id="f-1">{v}</us-gaap:{tag}>'}
    prf = fixture('EX-PRF')
    prf['lines'].append({'side': 'equity', 'caption': 'Preferred stock (2,000 shares at 25,000.50 each)', 'tag': 'us-gaap:PreferredStockLiquidationPreference', 'value': 50001000.0,
                         'class': 'hybrid', 'via': 'xbrl_fact', 'factors': [el('PreferredStockSharesOutstanding', '2000'), el('PreferredStockLiquidationPreference', '25000.5')]})
    x = convert([prf])[0]
    expect('a product of two facts: both records cited, the sum rechecks', (next(c['expr'] for c in x['calcs'] if c['name'] == 'hybrid_total'), [e.split(' value=')[1].split()[0] for e in x['elines'][-2:]],
           recheck_text(render_evidence([x]))), ('E7*E8', ['2000', '25000.5'], []))
    prf['lines'][-1]['factors'][1]['value'] = 26000.0
    try:
        convert([prf])
        bad.append('a factor whose record does not carry its value was written as evidence')
    except InputError:
        pass
    svc = 'https://data.example.org/us-gaap/CashSurrenderValueOfLifeInsurance.json'
    ins = lambda **k: convert([dict(fixture('EX-INS'), lines=fixture()['lines'] + [dict({'side': 'asset', 'caption': 'Cash value of life insurance', 'tag': 'us-gaap:CashSurrenderValueOfLifeInsurance',
                                    'value': 22000000.0, 'class': 'review', 'via': 'xbrl_fact', 'as_of': '2025-12-31', 'source': {'url': svc, 'quote': '"end":"2025-12-31","val":22000000'}}, **k)])])[0]
    ln = next((e for e in ins()['elines'] if 'value=22000000 ' in e), '')
    expect('an amount from the concept service cites its record and its own date', (f'url={svc} ' in ln, ln.endswith('as_of=2025-12-31')), (True, True))
    for k in ({'value': 23000000.0}, {'tag': 'us-gaap:BankOwnedLifeInsurance'}):
        try:
            ins(**k)
            bad.append(f'a concept record that does not carry {k} was written as evidence')
        except InputError:
            pass
    tra = convert([dict(fixture(), lines=fixture()['lines'] + [{'side': 'liability', 'caption': 'Tax receivable agreements liability', 'tag': 'ex:T', 'value': 9e6, 'class': 'review', 'via': None}])])[0]
    expect('a tax receivable agreement: the row says whose rule decides', [g for g in tra['gaps'] if 'your own rule' in g and 'Tax receivable' in g] != [], True)
    # --facts (invented): two equities, one of them worked out, and interest expense; then judged by a set that divides by book equity
    fact = lambda tag, v, start=None: {'tag': f'us-gaap:{tag}', 'value': float(v), 'start': start, 'end': '2026-06-30', 'url': 'https://data.example.org/ex_htm.xml',
                                       'quote': f'<us-gaap:{tag} contextRef="c-1" decimals="-3" id="f-1" unitRef="usd">{v}</us-gaap:{tag}>'}
    eq, out_, ie = fact('StockholdersEquity', 1200000000), fact('MinorityInterest', 100000000), fact('InterestExpense', 9000000, '2026-01-01')
    fx = dict(fixture('EX-FCT'), fact_inputs={'book_equity': {'value': 1.2e9, 'parts': [[1, eq]]}, 'book_equity_total': {'value': 1.3e9, 'parts': [[1, eq], [1, out_]]},
                                              'exp_interest': {'value': 9e6, 'parts': [[1, ie]]}})
    fx['checks'], fx['lines'] = [], [l for l in fx['lines'] if l['class'] != 'review']      # nothing left to read
    y = convert([fx])[0]
    expect('--facts: the company file holds the three inputs', (y['company'].get('book_equity'), y['company'].get('book_equity_total'),
                                                                y['company']['lines'].get('exp_interest')), (1.2e9, 1.3e9, 9e6))
    ln = next(x for x in y['elines'] if 'InterestExpense' in x)
    expect('--facts: the quote verifies on the filing, and not on one that prints another value',
           [verify_citations.verdict(re.search(r'quote="([^"]*)"', ln).group(1), f'<xbrl>{ie["quote"].replace("9000000", v)}</xbrl>')[0] == 'VERIFIED' for v in ('9000000', '9100000')], [True, False])
    expect('--facts: revenue is not put there (a revenue line left out would read as zero and pass)', 'revenue' in y['company'], False)
    expect('--facts: every input rechecks from its own E-lines', recheck_text(render_evidence([y])), [])
    expect('--facts: an E-line names its tag and its period', any(' tag=us-gaap:InterestExpense period=2026-01-01..2026-06-30' in e for e in y['elines']), True)
    expect('--facts: a set that divides by book equity is judged from the script-made file; its revenue test stays unread', judge(y, 'jo-iftaa-ase'),
           {'B1': 'PASS', 'B2': 'PASS', 'B3': 'N/A·NOTFOUND'})
    expect('without --facts the same set reads N/A throughout', set(judge(convert([fixture()])[0], 'jo-iftaa-ase').values()), {'N/A·NOTFOUND'})
    gap = dict(fx, fact_inputs=dict(fx['fact_inputs'], book_equity_total={'na': 'N/A·REVIEW: a row to read'}))
    z = convert([gap])[0]
    expect('--facts: an input the filing does not give is a typed gap, is not in the file, and the test is not decided',
           ('book_equity_total' in z['company'], 'N/A·REVIEW: a row to read [book_equity_total]' in z['gaps'], judge(z, 'jo-iftaa-ase')['B1']), (False, True, 'N/A·NOTFOUND'))
    big = dict(fx, lines=fx['lines'] + [{'side': 'asset', 'caption': 'Long-term investments', 'tag': 'ex:Tag', 'value': 90000000.0, 'class': 'review', 'via': None}],
               checks=['read the note before counting: Long-term investments'])
    w = convert([big])[0]
    expect('--facts: a row still to read keeps the inputs out of the company file, and moves the test over its line: BORDERLINE',
           ('book_equity' in w['company'], judge(w, 'jo-iftaa-ase')['B1']), (False, 'BORDERLINE'))
    fgn = convert([dict(fx, lines=[l for l in fx['lines'] if l['class'] == 'other'], checks=['20-F: IFRS captions — the classes are less reliable; read the statement'])])[0]
    expect('--facts: debt rows the screen could not class do not read as no debt: never a PASS', (judge(fgn, 'jo-iftaa-ase')['B1'], 'book_equity' in fgn['company']), ('BORDERLINE', False))
    lost = convert([dict(fx, lines=fx['lines'] + [{'side': 'liability', 'caption': 'Bank loan', 'tag': 'ex:Tag', 'value': 4e8, 'class': 'debt', 'via': None}], checks=['a check this script does not know'])])[0]
    expect('--facts: a FAIL stands while a check is open', judge(lost, 'jo-iftaa-ase')['B1'], 'FAIL')
    try:
        convert([dict(fx, fact_inputs={'book_equity': {'value': 5.0, 'parts': [[1, dict(eq, quote=ie['quote'])]]}})])
        bad.append('--facts: a fact whose record does not carry its value was written as evidence')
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
        if argv[:1] == ['--judge']:
            for rec in json.loads(Path(argv[2], 'screen.json').read_text(encoding='utf-8'))['tickers']:
                got = judge(rec, argv[1]) if rec['company'] else {}
                print(f'{rec["ticker"]} {argv[1]}: ' + (' · '.join(f'{b} {v}' for b, v in got.items()) or rec['status']))
                for c in (rec.get('held_inputs') or {}).get('open', []):
                    print(f'  open: {c}')
            return 0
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
