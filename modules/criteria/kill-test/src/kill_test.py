#!/usr/bin/env python3
"""criteria.kill-test: evaluate kill, flip, trigger and entry limbs on a company's own filed history (kind `lens`). It
REPORTS and DECIDES NOTHING. No model, no network. Standard library only.

  kill_test.py --kills kills.csv --facts-dir F --history-dir H [--kpi-dir K] [--universe U.json] [--asof D]
               [--only T:limb] [--root R] [--json out.json] [--md out.md]
  kill_test.py --selftest      # offline, on fixtures/ (ten invented EX- companies): keys.json, the fixtures, the as-of cut,
                               # consecutive quarters and the five built-in mutants (each must fail)
  kill_test.py --mutants       # breaks the source itself, one rule at a time, in a copy: the selftest must fail on every one
Facts come from input.filings-facts (each 10-Q / 10-K XBRL instance, segment members included, one row per fact and filing:
F/<T>.csv); the fiscal-year rows from input.filings-history (H/<T>.json: rows of fy, fy_end, revenue, operating_income and
src.revenue.filed). Every input folder is an argument. --json and --md are written only under <root>/data/criteria.kill-test/
(runtime data); without them the report goes to stdout. With --universe, every ticker in kills.csv must be in it.

kills.csv, one row per limb (or per leg of a compound limb; legs share `group` and fire together):
  ticker, limb, group, text (verbatim), kind (standing | level-at-date), source, comparator (< <= > >=), threshold,
  window (Q | TTM | I), n (consecutive quarters), basis, test_date, test_period (the period end the named date reads),
  doc_required (10-Q/10-K = filed documents only), asof, note, print_dp (decimals a release prints the metric at, when the
  limb reads releases too: the line is then crossed on the exact figure OR the printed one)
source:
  facts:NUM / DEN   ratio in %, NUM and DEN each `concept[,concept...][@member_regex]` from F/<T>.csv
  facts-yoy:X       year-on-year growth in % of X (same fiscal quarter a year earlier)
  facts:X           the value of X (in millions)
  kpi:<metric>      K/<T>.csv rows (each with an E-id and a `filed` yes/no)
Per limb it prints: every quarter in the last 12 (and every fiscal year, where H/<T>.json carries the metric) in which a
standing limb fires; whether it fires on the latest data filed on or before --asof; whether it can fire on its named date on
filed data (CANNOT-FIRE when no filed document has ever carried the metric for that fiscal quarter); an ORDINARY-YEAR mark on
each past fire followed by recovery (the metric back past the line within 4 quarters, in a growth year: the fiscal year holding
the fire grew CONSOLIDATED revenue, from H/<T>.json; TTM consolidated revenue at the fire before that 10-K is filed;
consolidated even for a segment limb, so a segment that shrank inside a growing company can read ORDINARY-YEAR); the
longest run of quarters past the line; and what it would have done on unfiled values (releases, calls), labelled.
A level-at-date limb gets no fire history: the year-on-year change its threshold implies, beside the recorded range, the room
from the latest filed value, and the same fiscal quarter's past sequential changes.
Q4 = the 10-K year less the 9-month 10-Q. --basis latest (default) reads each figure as the latest filing on or before --asof
prints it (a recast prior-year column wins); --basis first reads it as first filed.
Gaps are the contract's registry codes, each saying what was looked for: N/A·NOTFOUND (no annual series in the history file
for this limb; no test_period on the limb) and N/A·NOCOVER (a compound limb has no single annual series; a level-at-date limb
on filed facts has no fire history by design).
"""
import argparse, csv, datetime as dt, json, os, re, shutil, subprocess, sys, tempfile

MODULE = 'criteria.kill-test'
HERE = os.path.dirname(os.path.abspath(__file__))
FIX = os.path.join(HERE, '..', 'fixtures')                 # the selftest's frozen inputs (invented EX- companies)
FIX_ASOF = '2026-10-30'                                    # the as-of date the fixture keys are read on
BASIS = os.environ.get('KT_BASIS', 'latest')      # latest: the latest filing on or before --asof (restated prior-year columns win)
                                                 # first: the figure as first filed (what the limb read when the quarter landed)
MUTANT = os.environ.get('KT_MUTANT', '')          # selftest only: no_q4 | latest_only | filed_off | ttm_as_latest | asof_leak
REV = 'us-gaap:Revenues,us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax,' \
      'us-gaap:RevenueFromContractWithCustomerIncludingAssessedTax,us-gaap:SalesRevenueNet'


def D(s):
    return dt.date.fromisoformat(s)


def nominal(s):
    """The month a 52/53-week period end stands for: 2026-01-02 -> 2025-12, 2026-03-29 -> 2026-03."""
    d = D(s) - dt.timedelta(days=7)
    return d.year * 12 + d.month - 1


def ym(n):
    return f'{n // 12}-{n % 12 + 1:02d}'


CMP = {'<': lambda v, t: v < t, '<=': lambda v, t: v <= t, '>': lambda v, t: v > t, '>=': lambda v, t: v >= t}
PRINT_DP = None      # set per limb: the decimals a release prints the metric at, when the limb also reads releases


def crossed(cmp, v, thr):
    """The line is crossed on the exact figure, or on the release's printed figure when the limb reads releases too
    ("any one, on a filed release or 10-Q": 17.801% on the 10-Q is "17.8%" in the release)."""
    return CMP[cmp](v, thr) or (PRINT_DP is not None and CMP[cmp](round(v, PRINT_DP), thr))


# ---------------------------------------------------------------- quarterly series from raw XBRL facts
def load_facts(facts_dir, t):
    p = os.path.join(facts_dir, f'{t}.csv')
    return list(csv.DictReader(open(p))) if os.path.exists(p) else []


def quarters(facts, spec, asof=None):
    """{nominal month: (value, filed, eid, period_end, derived)} for `concept[,concept][@member_re]`; Q4 = FY less 9M.
    With `asof`, only filings on or before it are read: the `latest` basis is the latest version filed by --asof, so a
    restatement filed after it never leaks into a backtest (selftest `asof_cut`)."""
    concepts, _, mre = spec.partition('@')
    concepts = concepts.split(',')
    if asof is not None and MUTANT != 'asof_leak':
        facts = [r for r in facts if r['filed'] <= asof]
    out = {}
    for c in concepts:                      # first concept with a value for a period wins
        rows = [r for r in facts if r['concept'] == c and r['start'] and
                ((not mre and r['member'] == '') or (mre and r['member'] and re.search(mre, r['member'])))]
        best, first = {}, {}
        for r in rows:                      # member aliases (a renamed segment) and restatements: one version per period, by BASIS
            k = (r['start'], r['end'])
            if k not in best or (r['filed'] > best[k]['filed'] if BASIS == 'latest' else r['filed'] < best[k]['filed']):
                best[k] = r
            first[k] = min(first.get(k, r['filed']), r['filed'])
        # the value follows BASIS; the date is always when the period was first filed (when the limb could first read it)
        rows = [dict(r, filed=first[k]) for k, r in best.items()]
        span = lambda r: (D(r['end']) - D(r['start'])).days
        for r in rows:
            if 80 <= span(r) <= 100:
                out.setdefault(nominal(r['end']), (float(r['value']), r['filed'], r['eid'], r['end'], False))
        if MUTANT != 'no_q4':
            for fy in (r for r in rows if 350 <= span(r) <= 380):
                nm = [r for r in rows if r['start'] == fy['start'] and 250 <= span(r) <= 290]
                if nm and nominal(fy['end']) not in out:
                    v = float(fy['value']) - float(nm[0]['value'])
                    out[nominal(fy['end'])] = (v, fy['filed'], f"{fy['eid']} less {nm[0]['eid']}", fy['end'], True)
    return out


def kpi_series(kpi_dir, t, metric, filed_only):
    p = os.path.join(kpi_dir, f'{t}.csv') if kpi_dir else ''
    out = {}
    for r in (csv.DictReader(open(p)) if os.path.exists(p) else []):
        if r['metric'] != metric:
            continue
        filed = r['filed'] == 'yes' or MUTANT == 'filed_off'
        if filed_only and not filed:
            continue
        out[nominal(r['period_end'])] = (float(r['value']), r['date'], r['eid'], r['period_end'], not filed)
    return out


def metric_series(limb, facts, kpi_dir, filed_only=True, asof=None):
    """{nominal month: (value, filed_date, eid, period_end, flag)} on the limb's window."""
    src, t = limb['source'], limb['ticker']
    if src.startswith('kpi:'):
        return kpi_series(kpi_dir, t, src[4:], filed_only)
    if src.startswith('facts-yoy:'):
        q = quarters(facts, src[10:], asof)
        return {m: (100 * (v[0] / q[m - 12][0] - 1), v[1], v[2], v[3], v[4]) for m, v in q.items()
                if m - 12 in q and q[m - 12][0]}
    body = src[6:]
    if ' / ' not in body:
        return {m: (v[0] / 1e6, *v[1:]) for m, v in quarters(facts, body, asof).items()}
    num, den = (quarters(facts, s, asof) for s in body.split(' / '))
    out = {}
    for m in sorted(set(num) & set(den)):
        if limb['window'] == 'TTM' and MUTANT != 'ttm_as_latest':
            ms = [m - 3 * i for i in range(4)]
            if not all(x in num and x in den for x in ms):
                continue
            n, d = sum(num[x][0] for x in ms), sum(den[x][0] for x in ms)
            filed = max(max(num[x][1], den[x][1]) for x in ms)
        else:
            n, d, filed = num[m][0], den[m][0], max(num[m][1], den[m][1])
        if d:
            out[m] = (100 * n / d, filed, num[m][2], num[m][3], num[m][4])
    return out


def ttm_revenue(facts, asof=None):
    q = quarters(facts, REV, asof)
    return {m: sum(q[m - 3 * i][0] for i in range(4)) for m in q if all(m - 3 * i in q for i in range(4))}


# ---------------------------------------------------------------- evaluation
def breaches(series, cmp, thr):
    return {m: crossed(cmp, v[0], thr) for m, v in series.items()}


def fires(series, cmp, thr, n):
    """{m: True} where the limb's line is crossed in m and the n-1 quarters before it (consecutive, no gap)."""
    b = breaches(series, cmp, thr)
    return {m for m in series if all(b.get(m - 3 * i) for i in range(n))}


def window(series, asof, k=12):
    s = {m: v for m, v in series.items() if v[1] <= asof}
    if not s:
        return {}, None
    last = max(s)
    return {m: v for m, v in s.items() if m > last - 3 * k}, last


def fiscal_q(m, fy_end_nominal):
    return ((m - fy_end_nominal - 1) % 12) // 3 + 1


def longest_run(series, cmp, thr):
    best, cur, start, bstart = 0, 0, None, None
    prev = None
    for m in sorted(series):
        hit = crossed(cmp, series[m][0], thr)
        if hit and prev is not None and cur and m == prev + 3:
            cur += 1
        elif hit:
            cur, start = 1, m
        else:
            cur = 0
        if cur > best:
            best, bstart = cur, start
        prev = m
    return best, bstart


def history_years(hist, limb):
    """The limb on each fiscal year, where the history file carries the metric (consolidated TTM/FY limbs only)."""
    src = limb['source']
    fields = {'us-gaap:OperatingIncomeLoss': 'operating_income'}
    if limb['window'] not in ('TTM', 'FY') or '@' in src or not src.startswith('facts:') or ' / ' not in src:
        return None, ('N/A·NOTFOUND (no annual series for this limb: searched the history file, which carries consolidated '
                      'fiscal-year rows only, for a segment, KPI or quarterly-run limb)')
    num, den = src[6:].split(' / ')
    nf = fields.get(num.split(',')[0])
    if not nf or not den.startswith('us-gaap:Rev'):
        return None, f'N/A·NOTFOUND (no annual series: searched the history file for {num.split(",")[0]} over {den.split(",")[0]})'
    out = []
    for r in hist['rows']:
        if r.get(nf) is not None and r.get('revenue'):
            v = 100 * r[nf] / r['revenue']
            out.append({'fy': r['fy'], 'value': round(v, 2), 'fires': CMP[limb['comparator']](v, float(limb['threshold']))})
    return out, ''


def evaluate_group(legs, facts, kpi_dir, hist, asof):
    """One limb (one or more legs that must all fire in the same quarter)."""
    L0 = legs[0]
    fy_end = nominal(hist['rows'][-1]['fy_end'])
    res = {'ticker': L0['ticker'], 'limb': L0['group'] or L0['limb'], 'kind': L0['kind'], 'asof': asof,
           'text': ' AND '.join(l['text'] for l in legs) if len(legs) > 1 and legs[0]['text'] != legs[1]['text'] else L0['text'],
           'legs': []}
    if L0['kind'] == 'level-at-date':
        return level_at_date(L0, facts, kpi_dir, asof, fy_end, res)
    fire_sets, unfiled_sets, leg_series = [], [], []
    can = 'CAN-FIRE'
    tp = nominal(L0['test_period']) if L0.get('test_period') else None
    global PRINT_DP
    for l in legs:
        PRINT_DP = int(l['print_dp']) if l.get('print_dp') else None
        full = metric_series(l, facts, kpi_dir, filed_only=True, asof=asof)
        allv = metric_series(l, facts, kpi_dir, filed_only=False, asof=asof)
        w, last = window(full, asof)
        wa, lasta = window(allv, asof)
        if MUTANT == 'latest_only' and last is not None:
            w = {m: v for m, v in w.items() if m >= last - 3 * (int(l['n']) - 1)}
        thr, cmp, n = float(l['threshold']), l['comparator'], int(l['n'])
        fs = fires(w, cmp, thr, n)
        # unfiled: the limb on every value incl. releases / calls, over the same 12 quarters
        fa = fires(wa, cmp, thr, n)
        leg = {'leg': l['limb'], 'source': l['source'], 'line': f"{cmp} {l['threshold']}", 'window': l['window'], 'n': n,
               'quarters_filed': len(w), 'latest_filed': (ym(last) if last is not None else None),
               'values': {w[m][3]: round(w[m][0], 3) for m in sorted(w)},
               'unfiled_values': {wa[m][3]: round(wa[m][0], 3) for m in sorted(wa) if wa[m][4] and m not in w}}
        run, rs = longest_run(w if MUTANT != 'latest_only' else w, cmp, thr)
        leg['longest_run'] = run
        leg['longest_run_from'] = w[rs][3] if rs is not None else None
        # can it fire on its named date on filed data?
        if tp is not None:
            fq = fiscal_q(tp, fy_end)
            filed_fq = [m for m in full if fiscal_q(m, fy_end) == fq]
            if not full:
                leg['can_fire'] = 'CANNOT-FIRE: no filed document carries this metric'
                can = 'CANNOT-FIRE'
            elif not filed_fq:
                leg['can_fire'] = f'CANNOT-FIRE: fiscal Q{fq} is never filed for this metric'
                can = 'CANNOT-FIRE'
            else:
                leg['can_fire'] = f'CAN-FIRE (fiscal Q{fq} filed {len(filed_fq)}x)'
        fire_sets.append(fs); unfiled_sets.append(fa); leg_series.append((w, wa))
        res['legs'].append(leg)
    common = set.intersection(*fire_sets) if fire_sets else set()
    common_all = set.intersection(*unfiled_sets) if unfiled_sets else set()
    w0 = leg_series[0][0]
    rev = ttm_revenue(facts, asof)
    PRINT_DP = int(legs[0]['print_dp']) if legs[0].get('print_dp') else None
    fy_rev = {r['fy']: (r['fy_end'], r.get('revenue')) for r in hist['rows']
              if r.get('revenue') and r['src'].get('revenue', {}).get('filed', '9999') <= asof}
    fire_rows = []
    for m in sorted(common):
        later = [x for x in sorted(w0) if m < x <= m + 12]
        recovered = [x for x in later if not crossed(legs[0]['comparator'], w0[x][0], float(legs[0]['threshold']))]
        # a growth year: the fiscal year holding the fire quarter grew revenue on the one before (the history file, 10-K);
        # before that year's 10-K is filed, TTM revenue at the fire quarter against a year earlier
        fy = next((y for y, (e, v) in sorted(fy_rev.items()) if nominal(e) >= m), None)
        if fy is not None and fy - 1 in fy_rev:
            rev_up, how = fy_rev[fy][1] > fy_rev[fy - 1][1], f'FY{fy} vs FY{fy - 1}'
        else:
            rev_up, how = (m in rev and m - 12 in rev and rev[m] > rev[m - 12]), 'TTM at the fire vs a year earlier'
        fire_rows.append({'period_end': w0[m][3], 'nominal': ym(m), 'fiscal_q': fiscal_q(m, fy_end),
                          'value': round(w0[m][0], 3), 'filed': w0[m][1],
                          'first_of_run': w0.get(m - 3 * (int(legs[0]['n']) - 1), (None,) * 4)[3],
                          'recovered_within_4q': bool(recovered), 'revenue_up_yoy': rev_up, 'revenue_basis': how,
                          'ORDINARY_YEAR': bool(recovered) and rev_up})
    PRINT_DP = None
    res['fires'] = fire_rows
    res['ordinary_year'] = [f['period_end'] for f in fire_rows if f['ORDINARY_YEAR']]
    last = max(w0) if w0 else None
    res['fires_now'] = bool(last is not None and last in common)
    res['now'] = {'period_end': w0[last][3], 'value': round(w0[last][0], 3), 'filed': w0[last][1]} if last else None
    wa0 = leg_series[0][1]
    res['unfiled_fires'] = [wa0[m][3] for m in sorted(common_all - common)]
    res['can_fire_on_date'] = can if tp is not None else 'N/A·NOTFOUND (no test_period: searched the limb\'s kills.csv row)'
    res['test_date'] = L0.get('test_date', '')
    hy, why = history_years(hist, L0) if len(legs) == 1 else (None, 'N/A·NOCOVER (a compound limb has no single annual series)')
    res['h1_years'] = hy if hy is not None else why
    if hy:
        res['h1_fire_years'] = [y['fy'] for y in hy if y['fires']]
    return res


def level_at_date(l, facts, kpi_dir, asof, fy_end, res):
    s = metric_series(l, facts, kpi_dir, filed_only=False if l['source'].startswith('kpi:') else True, asof=asof)
    s = {m: v for m, v in s.items() if v[1] <= asof}
    thr, cmp = float(l['threshold']), l['comparator']
    tp = nominal(l['test_period'])
    last = max(s)
    yoy = sorted(100 * (s[m][0] / s[m - 12][0] - 1) for m in s if m - 12 in s)
    implied = 100 * (thr / s[tp - 12][0] - 1) if tp - 12 in s else None
    seq = {s[m][3]: round(s[m][0] - s[m - 3][0], 3) for m in s if m - 3 in s and fiscal_q(m, fy_end) == fiscal_q(tp, fy_end)}
    room = s[last][0] - thr
    # rounded the safe way: the room left before the line is crossed, rounded toward the line
    room_safe = (int(room * 10) / 10) if room >= 0 else -(int(-room * 10 + 0.9999) / 10)
    res.update({'fires': [], 'ordinary_year': [], 'fires_now': None,
                'level': {'line': f'{cmp} {l["threshold"]}', 'test_period': l['test_period'], 'test_date': l.get('test_date', ''),
                          'latest': {'period_end': s[last][3], 'value': s[last][0]},
                          'room_to_line': round(room, 3), 'room_safe': room_safe,
                          'implied_yoy_pct': round(implied, 2) if implied is not None else None,
                          'year_ago': s[tp - 12][0] if tp - 12 in s else None,
                          'recorded_yoy_pct': [round(x, 2) for x in yoy],
                          'same_quarter_seq_change': seq},
                'can_fire_on_date': 'N/A·NOCOVER (a level-at-date limb on filed facts has no fire history by design)'
                if not l['source'].startswith('kpi:') else None,
                'note': 'level-at-date: no fire history by design'})
    if l['source'].startswith('kpi:'):
        filed = kpi_series(kpi_dir, l['ticker'], l['source'][4:], True)
        res['can_fire_on_date'] = 'CAN-FIRE' if filed else \
            f"CANNOT-FIRE on the {l.get('doc_required') or 'filed document'} as written: every value is from a release (filed=no)"
    return res


def run(kills_path, facts_dir, kpi_dir, hist_dir, asof_default, only=None, universe=None):
    rows = list(csv.DictReader(open(kills_path)))
    if universe is not None:
        out_of = sorted({r['ticker'] for r in rows} - set(universe))
        if out_of:
            raise ValueError(f'kills.csv names tickers outside the declared universe: {out_of}')
    groups = {}
    for r in rows:
        key = (r['ticker'], r['group'] or r['limb'])
        if only and f'{key[0]}:{key[1]}' not in only:
            continue
        groups.setdefault(key, []).append(r)
    out = []
    for (t, g), legs in groups.items():
        hist = json.load(open(os.path.join(hist_dir, f'{t}.json')))
        asof = legs[0].get('asof') or asof_default
        facts = [r for r in load_facts(facts_dir, t) if r['filed'] <= asof]     # nothing filed after --asof is seen
        out.append(evaluate_group(legs, facts, kpi_dir, hist, asof))
    return out


def to_md(results):
    L = ['# kill test output', '', f'It reports and decides nothing. Values in %, or $M where the source is a level. Basis: {BASIS} '
         '(latest = each figure as the latest filing on or before the as-of date prints it; first = as first filed).', '']
    for r in results:
        L.append(f"## {r['ticker']} {r['limb']} ({r['kind']}; as of {r['asof']})")
        L.append(f"> {r['text']}")
        if r['kind'] == 'level-at-date':
            v = r['level']
            L += [f"- line {v['line']} on {v['test_period']} (named date {v['test_date']}); latest {v['latest']['period_end']} = {v['latest']['value']}",
                  f"- room to the line {v['room_to_line']} (safe way: {v['room_safe']}); implied YoY {v['implied_yoy_pct']}% vs recorded {v['recorded_yoy_pct']}",
                  f"- the same fiscal quarter's sequential change before: {v['same_quarter_seq_change']}",
                  f"- can fire on its date: {r['can_fire_on_date']}", '']
            continue
        for g in r['legs']:
            L.append(f"- leg {g['leg']}: {g['source']} {g['line']} ({g['window']}, n={g['n']}); {g['quarters_filed']} filed quarters to {g['latest_filed']}; "
                     f"longest run past the line {g['longest_run']} from {g['longest_run_from']}; {g.get('can_fire', '')}")
            L.append(f"  - values: {g['values']}")
            if g['unfiled_values']:
                L.append(f"  - unfiled values (release / call, not what the limb reads): {g['unfiled_values']}")
        for f in r['fires']:
            L.append(f"- FIRE {f['period_end']} (from {f['first_of_run']}) value {f['value']} filed {f['filed']}"
                     f"{' ORDINARY-YEAR' if f['ORDINARY_YEAR'] else ''} (recovered<=4q {f['recovered_within_4q']}, revenue up {f['revenue_up_yoy']}: {f['revenue_basis']})")
        if not r['fires']:
            L.append('- no fire in the last 12 filed quarters')
        L.append(f"- fires on the latest filed data: {r['fires_now']} ({r['now']})")
        if r['unfiled_fires']:
            L.append(f"- would fire on unfiled values only: {r['unfiled_fires']}")
        L.append(f"- can fire on its date ({r['test_date']}): {r['can_fire_on_date']}")
        L.append(f"- fiscal years: {r.get('h1_fire_years', r['h1_years'] if isinstance(r['h1_years'], str) else 'none fire')}")
        L.append('')
    return '\n'.join(L)


# ---------------------------------------------------------------- selftest: keys.json, then the mutants
def check_expected(results, keys):
    by = {f"{r['ticker']}:{r['limb']}": r for r in results}
    fails = []
    for k, c in keys['cases'].items():
        r, e = by.get(k), c['expect']
        if r is None:
            fails.append(f'{k}: not run'); continue
        fired = {nominal(f['period_end']): f for f in r['fires']}       # keys name quarters; match by nominal month
        for p in e.get('fires_include', []):
            if nominal(p) not in fired: fails.append(f'{k}: no fire at {p}')
        for p, first in e.get('fires_pair_first', {}).items():
            if nominal(p) in fired and nominal(fired[nominal(p)]['first_of_run'] or '1900-01-08') != nominal(first):
                fails.append(f'{k}: fire {p} not from {first}')
        if 'ordinary_year' in e:
            want = set(e['ordinary_year'])
            if want and not {nominal(x) for x in want} <= {nominal(x) for x in r['ordinary_year']}: fails.append(f"{k}: ORDINARY-YEAR {r['ordinary_year']} lacks {want}")
            if not want and r['ordinary_year']: fails.append(f"{k}: control flagged ORDINARY-YEAR {r['ordinary_year']}")
        for p, v in e.get('values_pct', {}).items():
            got = [x for x in r.get('legs', []) for q, y in x['values'].items() if q == p]
            vals = [x['values'][p] for x in r.get('legs', []) if p in x['values']]
            if not vals or abs(vals[0] - v) > 0.006: fails.append(f'{k}: value at {p} {vals} != {v}')
        if 'fires_now' in e and r['fires_now'] != e['fires_now']: fails.append(f"{k}: fires_now {r['fires_now']}")
        if 'now_filed' in e and (r['now'] or {}).get('filed') != e['now_filed']: fails.append(f"{k}: now {r['now']}")
        if 'ttm_band_last5' in e and r.get('legs'):
            # the key's five readings run Q2 FY26..Q2 FY27; the ones filed by --asof must sit inside its band
            vals = [v for p, v in r['legs'][0]['values'].items() if p >= '2025-09-01']
            lo, hi = e['ttm_band_last5']
            if not vals or min(vals) < lo - 0.005 or max(vals) > hi + 0.005: fails.append(f'{k}: TTM band {vals} outside {lo}-{hi}')
        if 'unfiled_fires_include' in e:
            for p in e['unfiled_fires_include']:
                if nominal(p) not in {nominal(x) for x in r['unfiled_fires']}: fails.append(f"{k}: unfiled fire {p} missing ({r['unfiled_fires']})")
        if 'can_fire_on_date' in e and not str(r['can_fire_on_date']).startswith(e['can_fire_on_date']):
            fails.append(f"{k}: can_fire {r['can_fire_on_date']}")
        if 'longest_run_below_min' in e:
            g, (y0, y1) = r['legs'][0], e['run_within_years']
            thr, cmp = float(g['line'].split()[1]), g['line'].split()[0]
            run = best = 0
            for p, v in g['values'].items():          # the longest run of quarters past the line ending in y0..y1
                if y0 <= int(p[:4]) <= y1 and CMP[cmp](v, thr):
                    run += 1; best = max(best, run)
                elif y0 <= int(p[:4]) <= y1:
                    run = 0
            if best < e['longest_run_below_min']:
                fails.append(f"{k}: longest run in {y0}-{y1} is {best}")
        if e.get('kind') == 'level-at-date' or e.get('no_fire_history'):
            if r['kind'] != 'level-at-date' or r['fires']: fails.append(f'{k}: not classed level-at-date / has fires')
        if 'room_max' in e:
            if r['level']['room_safe'] > e['room_max']: fails.append(f"{k}: room {r['level']['room_safe']} > {e['room_max']}")
        for p, v in e.get('same_quarter_seq_change', {}).items():
            got = r['level']['same_quarter_seq_change'].get(p)
            if got is None or abs(got - v) > 0.06: fails.append(f'{k}: seq change at {p} = {got}')
    return fails


def fixtures(res):
    """The brief's per-mutant fixtures, read off one run."""
    by = {f"{r['ticker']}:{r['limb']}": r for r in res}
    n, m, h, x = by['EX-KT1:ii'], by['EX-KT4:ii-G'], by['EX-KT2:3'], by['EX-KT3:b']
    return {'kt1_q4_23_fire': any(f['period_end'] == '2023-12-31' for f in n['fires']),
            'kt1_history_fires': len(n['fires']),
            'kt4_run': m['legs'][0]['longest_run'],
            'kt3_cannot_fire': str(x['can_fire_on_date']).startswith('CANNOT-FIRE'),
            'kt2_ttm_fire': any(f['period_end'] == '2026-06-28' for f in h['fires'])}


def asof_cut_test():
    """quarters() called directly (as any caller may) with a restatement filed AFTER --asof: the
    `latest` basis must keep the version filed on or before --asof. True when the cut holds."""
    row = lambda v, filed: {'ticker': 'T', 'concept': 'us-gaap:Revenues', 'member': '', 'start': '2025-01-01',
                            'end': '2025-03-31', 'value': str(v), 'accession': filed, 'form': '10-Q', 'filed': filed,
                            'eid': filed}
    facts = [row(100.0, '2025-05-01'), row(90.0, '2025-08-01'), row(80.0, '2026-05-01')]   # filed, recast, recast after asof
    q = quarters(facts, 'us-gaap:Revenues', '2025-12-31')
    return list(q.values())[0][0] == 90.0 if q else False


def consecutive_test():
    """fires() on a made-up series: an isolated crossing must not fire a two-quarter limb; two in a row must, and a gap
    between them must break the run. True when all three hold (no fixture key separates n=1 from n=2 on its own)."""
    v = lambda x: (x, '2025-01-01', 'E', 'p', False)
    m0 = 2025 * 12
    one = {m0: v(10.0), m0 + 3: v(20.0), m0 + 6: v(20.0)}
    two = {m0: v(10.0), m0 + 3: v(10.0), m0 + 6: v(20.0)}
    gap = {m0: v(10.0), m0 + 6: v(10.0)}
    return not fires(one, '<=', 17.8, 2) and fires(two, '<=', 17.8, 2) == {m0 + 3} and not fires(gap, '<=', 17.8, 2)


def selftest(args):
    """keys.json against the committed fixtures; then each built-in mutant must fail its fixture AND add at least one key
    failure the unmutated tool does not have."""
    keys = json.load(open(os.path.join(FIX, 'keys.json')))
    args.kills, args.facts_dir, args.kpi_dir = (os.path.join(FIX, x) for x in ('kills.csv', 'facts', 'kpi'))
    args.history_dir, args.asof = os.path.join(FIX, 'history'), FIX_ASOF
    global MUTANT
    MUTANT = ''
    uni = [u['ticker'] for u in json.load(open(os.path.join(FIX, 'universe.json')))['universe']]
    base = run(args.kills, args.facts_dir, args.kpi_dir, args.history_dir, args.asof, universe=uni)
    f0 = check_expected(base, keys)
    bad = sorted({x.split(':')[0] + ':' + x.split(':')[1] for x in f0})
    print(f'keys: {len(keys["cases"]) - len(bad)} / {len(keys["cases"])} fully reproduced')
    for x in f0:
        print('  KEY-MISS', x)
    fx0 = fixtures(base)
    print('fixtures, unmutated:', fx0)
    must = {'no_q4': lambda f: not f['kt1_q4_23_fire'],
            'latest_only': lambda f: f['kt1_history_fires'] == 0 and f['kt4_run'] < 6,
            'filed_off': lambda f: not f['kt3_cannot_fire'],
            'ttm_as_latest': lambda f: not f['kt2_ttm_fire']}
    base_ok = fx0['kt1_q4_23_fire'] and fx0['kt1_history_fires'] >= 2 and fx0['kt4_run'] >= 6 and \
        fx0['kt3_cannot_fire'] and fx0['kt2_ttm_fire']
    try:
        run(args.kills, args.facts_dir, args.kpi_dir, args.history_dir, args.asof, universe=uni[1:])
        uni_ok = False
    except ValueError:
        uni_ok = True
    print(f"universe, unmutated: {'PASS' if uni_ok else 'FAIL'} (a kills.csv ticker outside the declared universe is refused)")
    base_ok = base_ok and uni_ok
    bad_out = [p for p in (os.path.join(FIX, 'out.json'), os.path.join(FIX, '..', 'data', MODULE, '..', 'x.md'))
               if under_data(p, os.path.join(FIX, '..'))]
    good_out = under_data(os.path.join(FIX, '..', 'data', MODULE, 'out.json'), os.path.join(FIX, '..'))
    print(f"output paths, unmutated: {'PASS' if good_out and not bad_out else 'FAIL'} (--json and --md only under data/{MODULE}/)")
    base_ok = base_ok and good_out and not bad_out
    ok = base_ok
    cut0 = asof_cut_test()
    print(f"asof cut, unmutated: {'PASS' if cut0 else 'FAIL'} (a restatement filed after --asof is not read)")
    ok &= cut0
    run0 = consecutive_test()
    print(f"consecutive quarters, unmutated: {'PASS' if run0 else 'FAIL'} (one crossing does not fire a two-quarter limb)")
    ok &= run0
    MUTANT = 'asof_leak'
    leak_caught = not asof_cut_test()
    print(f"mutant asof_leak: {'CAUGHT' if leak_caught else 'MISSED'} (quarters() reads every fetched row, not only "
          f"filings on or before --asof)")
    ok &= leak_caught
    MUTANT = ''
    for m, test in must.items():
        MUTANT = m
        res = run(args.kills, args.facts_dir, args.kpi_dir, args.history_dir, args.asof)
        fm, fx = check_expected(res, keys), fixtures(res)
        new = [x for x in fm if x not in f0]
        caught = test(fx) and bool(new)
        print(f"mutant {m}: {'CAUGHT' if caught else 'MISSED'} (fixture {fx}; {len(new)} new key failures: {'; '.join(new[:3])})")
        ok &= caught
    MUTANT = ''
    ok &= not f0
    print('SELFTEST', 'PASS' if ok else 'FAIL', '(keys.json, the fixtures, the universe, the output paths, the asof cut, '
          'consecutive quarters and the five mutants)')
    return 0 if ok else 1


def under_data(path, root):
    d = os.path.join(os.path.abspath(root), 'data', MODULE)
    rel = os.path.relpath(os.path.abspath(path), d)
    return not rel.startswith('..') and rel != '.' and not os.path.isabs(rel)


MUTANTS = {
    'invented-number (a ratio printed to one decimal, not computed)':
        ("            out[m] = (100 * n / d, filed, num[m][2], num[m][3], num[m][4])\n",
         "            out[m] = (round(100 * n / d, 1), filed, num[m][2], num[m][3], num[m][4])\n"),
    'wrong-row (a value filed under the quarter its period starts in)':
        ("                out.setdefault(nominal(r['end']), (float(r['value']), r['filed'], r['eid'], r['end'], False))\n",
         "                out.setdefault(nominal(r['start']), (float(r['value']), r['filed'], r['eid'], r['end'], False))\n"),
    'the as-of cut dropped: a restatement filed after --asof is read':
        ("        facts = [r for r in facts if r['filed'] <= asof]\n", "        pass\n"),
    'Q4 read as the whole 10-K year, not FY less 9M':
        ("                    v = float(fy['value']) - float(nm[0]['value'])\n",
         "                    v = float(fy['value'])\n"),
    'a TTM limb read on the latest quarter alone':
        ("            n, d = sum(num[x][0] for x in ms), sum(den[x][0] for x in ms)\n",
         "            n, d = num[m][0], den[m][0]\n"),
    'n consecutive quarters read as one':
        ("    return {m for m in series if all(b.get(m - 3 * i) for i in range(n))}\n",
         "    return {m for m in series if b.get(m)}\n"),
    'a release value read as filed (CANNOT-FIRE lost)':
        ("        filed = r['filed'] == 'yes' or MUTANT == 'filed_off'\n", "        filed = True\n"),
    'the first filing wins on the latest basis (recast columns lost)':
        ("(r['filed'] > best[k]['filed'] if BASIS == 'latest'", "(r['filed'] < best[k]['filed'] if BASIS == 'latest'"),
    'the declared universe not checked':
        ("        if out_of:\n            raise", "        if False:\n            raise"),
    'an output path outside data/<module-id>/ allowed':
        ("    return not rel.startswith('..') and rel != '.' and not os.path.isabs(rel)\n", "    return True\n"),
}


def run_mutants():
    src = open(os.path.abspath(__file__), encoding='utf-8').read()
    code, sep, rest = src.partition('\nMUTANTS = {')              # patch the code only, never this table's own strings
    base = subprocess.run([sys.executable, '-B', os.path.abspath(__file__), '--selftest'], capture_output=True, text=True)
    if base.returncode != 0:
        print('the unmutated selftest fails: no mutant result means anything until it passes\n' + base.stdout[-400:])
        return 1
    caught = 0
    for name, (a, b) in MUTANTS.items():
        if code.count(a) != 1:
            print(f'  BAD mutant {name}: its patch site is not in the file exactly once (void)'); continue
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, 'src'))
            shutil.copytree(FIX, os.path.join(d, 'fixtures'))
            p = os.path.join(d, 'src', 'kill_test.py')
            with open(p, 'w', encoding='utf-8') as fh:
                fh.write(code.replace(a, b) + sep + rest)
            r = subprocess.run([sys.executable, '-B', p, '--selftest'], capture_output=True, text=True)
        ok = r.returncode != 0 and 'Traceback' not in r.stderr
        caught += ok
        print(f"  {'caught' if ok else 'MISSED'}  {name}")
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


def main(argv):
    global BASIS
    if argv[:1] == ['--mutants']:
        return run_mutants()
    ap = argparse.ArgumentParser(prog='kill_test.py')
    ap.add_argument('--kills')
    ap.add_argument('--facts-dir')
    ap.add_argument('--kpi-dir', default='')
    ap.add_argument('--history-dir')
    ap.add_argument('--universe')
    ap.add_argument('--asof', default=dt.date.today().isoformat())
    ap.add_argument('--only', nargs='*')
    ap.add_argument('--root', default='.')
    ap.add_argument('--json'); ap.add_argument('--md')
    ap.add_argument('--selftest', action='store_true')
    ap.add_argument('--basis', choices=['latest', 'first'], default=BASIS)
    a = ap.parse_args(argv)
    BASIS = a.basis
    if a.selftest:
        return selftest(a)
    if not (a.kills and a.facts_dir and a.history_dir):
        ap.error('--kills, --facts-dir and --history-dir are required (input.filings-facts writes the facts, '
                 'input.filings-history the fiscal-year rows)')
    for p in (a.json, a.md):
        if p and not under_data(p, a.root):
            print(f'ERROR output may be written only under {os.path.join(os.path.abspath(a.root), "data", MODULE)}: {p}',
                  file=sys.stderr)
            return 2
    uni = [u['ticker'] for u in json.load(open(a.universe))['universe']] if a.universe else None
    try:
        res = run(a.kills, a.facts_dir, a.kpi_dir, a.history_dir, a.asof, a.only, uni)
    except ValueError as e:
        print(f'ERROR {e}', file=sys.stderr)
        return 2
    for p in (a.json, a.md):
        if p:
            os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
    if a.json:
        json.dump(res, open(a.json, 'w'), indent=1, default=str)
    md = to_md(res)
    if a.md:
        open(a.md, 'w').write(md + '\n')
    else:
        print(md)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
