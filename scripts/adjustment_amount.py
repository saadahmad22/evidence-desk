#!/usr/bin/env python3
"""The B5 calculator: purification and disposal amounts, per set and position, from the holdings snapshot, the screen ledger
and each set's B5 (DESIGN.md §3.7 "Purification and disposal (B5)"; design/ethics-sets.md §3 "Disposal (B5)"; row 4b, 4e's
chosen defaults). Reasoning-free: no model. Standard library only. It computes and prints; it pays nothing, names no
recipient and holds no money.

Usage:
  adjustment_amount.py --set <blocks.json or package dir> [--set ...] --fund F --event <kind>:<YYYY-MM-DD>:<amount> [...]
                       [--root R] [--ledger LEDGER/screen_ledger.md] [--direct] [--named N.csv] [--activity-shares A.csv]
                       [--book LEDGER/adjustment.md]
  adjustment_amount.py --selftest
  adjustment_amount.py --mutants
Exit: 0 · 1 a self-test or mutant failed · 2 usage error, or a set refused (b5_label_matches_framework)

  --event      distribution:<pay date>:<amount received> or sale:<sale date>:<realised gain, negative for a loss>. There is
               no unrealised event: an unrealised gain is never profit (4e (i)).
  --root       the fork root; snapshots are read from <root>/data/input.fund-holdings-file/*.jsonl (the module's output)
  --direct     F is a company held directly, not a fund: its share is 1 (whole_company) or its a_c (activity_share), when
               the rule names it
  --named      the operator's own companies, CSV `identifier,ticker,name` (a fork file, authority: user; never leaves it)
  --activity-shares  CSV `ticker,share,eid`: a_c, the excluded activity's sourced revenue share, for activity_share
  --book       append each DISPOSAL block to that file as an estimate line, under its own heading

Every line is its own: headed `PURIFICATION (<set-id>)` on a religious set and `DISPOSAL (<set-id>), estimate` on any
other, never one total across the two kinds and never compared across them. A disposal line prints what it could not
compute beside its amount (the unscreened weight, a holdings file too old or missing, an unmatched name). A set whose B5
label does not match its framework is refused (check_package.b5_label_matches_framework).
"""
import csv, json, re, shutil, subprocess, sys, tempfile
from datetime import date
from decimal import Decimal, ROUND_DOWN, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'criteria'))
from check_package import b5_label_matches_framework   # noqa: E402  one implementation of the label rule

SNAP = Path('data') / 'input.fund-holdings-file'
PASS_CLASS = ('PASS', 'PASS-ADJUST', 'PASS-CERTIFIED')
CENT = Decimal('0.01')


class Refused(Exception):
    pass


def money(x, floor=False):
    """A floor ("at least $X") rounds down, so the claim stays true; any other amount rounds half up."""
    x = x.quantize(CENT, ROUND_DOWN if floor else ROUND_HALF_UP)
    return f'-${-x:,.2f}' if x < 0 else f'${x:,.2f}'


def pct(x):
    s = format(x.normalize(), 'f')
    return s + ('.0' if '.' not in s else '') + '%'


# ---------- inputs ----------
def load_set(path):
    p = Path(path)
    f = p / 'blocks.json' if p.is_dir() else p
    b = json.load(open(f))
    fw = b.get('framework')
    man = f.parent / 'manifest.json'
    if fw is None and man.exists():
        fw = (json.load(open(man)).get('criteria') or {}).get('framework')
    sid = b.get('display') or b['set'].split('@')[0]
    b5 = next((v for v in b.get('values', []) if v.get('block') == 'B5'), None) or {'status': 'absent'}
    bad = b5_label_matches_framework(fw, b5)
    if bad:
        raise Refused(f'{sid}: {bad[0]}')
    return {'id': sid, 'framework': fw, 'b5': b5}


def load_ledger(path):
    """{ticker: {column: value}} from every table with a Ticker column (the multi-set table's set columns)."""
    out, cols = {}, None
    if not path or not Path(path).exists():
        return out
    for line in Path(path).read_text().splitlines():
        if not line.startswith('|'):
            cols = None; continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cols is None:
            cols = cells if 'Ticker' in cells else None
            continue
        if set(''.join(cells)) <= set('-: '):
            continue
        row = dict(zip(cols, cells))
        if row.get('Ticker'):
            out.setdefault(row['Ticker'], {}).update(row)
    return out


def load_snapshots(root, fund):
    """[(header, items)] for the fund, from the module's .jsonl files."""
    out = []
    for f in sorted((Path(root) / SNAP).glob('*.jsonl')):
        lines = [json.loads(l) for l in open(f) if l.strip()]
        if lines and lines[0].get('type') == 'file' and lines[0].get('fund') == fund:
            out.append((lines[0], [x for x in lines[1:] if x.get('type') == 'item']))
    return out


def read_csv(path):
    return list(csv.DictReader(open(path))) if path else []


# ---------- the share ----------
def classify(items, s, ledger, named, a_shares):
    """Split the constituents into excluded (s), unscreened (u) and passing, by 4e (iii)'s `companies` rule."""
    sys.path.insert(0, str(ROOT / 'modules/input/fund-holdings-file/src'))
    from fund_holdings_file import match
    companies = s['b5'].get('companies')
    if companies not in ('set_excludes', 'operator_named', 'operator_plus_ledger_fail'):
        raise Refused(f'{s["id"]}: B5 companies {companies!r} is not set_excludes, operator_named or operator_plus_ledger_fail')
    if companies == 'set_excludes':
        named = []                                           # (iii)(a): the set's own exclusions only, not the operator's names
    hit, unmatched = match(items, named)
    named_items = {id(it) for it in hit.values()}
    exc, unscr, notes = [], [], []
    if unmatched:
        notes.append(f'{len(unmatched)} named compan{"y" if len(unmatched) == 1 else "ies"} UNMATCHED (no identifier or ticker '
                     f'in the file: {", ".join(named[k].get("name") or named[k].get("ticker") or "?" for k in unmatched)})')
    for it in items:
        if id(it) in named_items:
            exc.append(it); continue
        if companies == 'operator_named':
            continue
        v = (ledger.get(it.get('ticker') or '') or {}).get(s['id'])
        if v == 'FAIL':
            exc.append(it)
        elif v in PASS_CLASS:
            continue
        else:                                                # not screened, or held in the hold class
            unscr.append(it)
    share = Decimal(0)
    for it in exc:
        w = Decimal(it['weight'])
        if s['b5'].get('attribution') == 'activity_share':
            a = a_shares.get(it.get('ticker'))
            if a:
                share += w * Decimal(a['share']); continue
            notes.append(f'{it["ticker"]}: no sourced activity share, counted whole-company')
        share += w
    u = sum((Decimal(i['weight']) for i in unscr), Decimal(0))
    return share, u, exc, notes


def profit(kind, amt, b5):
    """(the profit that counts, its words) under 4e (i)."""
    p = b5.get('profit') or 'both'
    if kind == 'distribution':
        return (amt, f'distribution') if p in ('distributions', 'both') else (None, 'distribution: not counted (profit: realised_gains)')
    if p == 'distributions':
        return None, 'sale: not counted (profit: distributions only)'
    if b5.get('loss_rule') == 'net_within_year':
        return None, ('sale: NOT YET COMPUTABLE — loss_rule net_within_year needs every sale of the year, which this '
                      'calculator does not net yet')
    return max(Decimal(0), amt), 'sale gain' if amt >= 0 else 'sale at a loss: a loss gives zero, never netted'


# ---------- one line per set and event ----------
def disposal_lines(s, fund, kind, d, amt, root, ledger, direct, named, a_shares):
    b5 = s['b5']
    head = f'DISPOSAL ({s["id"]}), estimate  {fund}'
    ev = f'{kind} {d}'
    counted, words = profit(kind, amt, b5)
    if counted is None:
        return [f'{head}  {ev}  {words}: no amount']
    if direct:
        v = (ledger.get(fund) or {}).get(s['id'])
        nm = b5.get('companies') != 'set_excludes' and any(e.get('ticker') == fund for e in named)
        if b5.get('companies') == 'operator_named':
            v = None                                         # (iii)(b): only the operator's names count
        if v != 'FAIL' and not nm:
            return [f'{head}  {ev}  not named by the rule ({s["id"]}: {v or "not screened"}): no amount']
        share, why = Decimal(1), '  held directly: share 1 (whole_company)'
        if b5.get('attribution') == 'activity_share':
            if a_shares.get(fund):
                share, why = Decimal(a_shares[fund]['share']), f'  activity share [{a_shares[fund]["eid"]}]'
            else:
                why = f'  held directly: {fund} has no sourced activity share, counted whole-company'
        out = counted * share
        return [f'{head}  {ev}  {money(counted)} × {pct(share * 100)} = {money(out)} ⟨CALC⟩', why,
                '  estimate line in LEDGER/adjustment.md: counted in no total, not an amount owed']
    if b5.get('holdings_date') != 'latest_on_or_before':
        return [f'{head}  {ev}  NOT YET COMPUTABLE — holdings_date {b5.get("holdings_date")!r} is not built in this calculator']
    every = load_snapshots(root, fund)
    fetched = sorted((h for h, _ in every if (h.get('fetched') or '') <= d), key=lambda h: h.get('fetched') or '')
    if fetched and 'outside Rule 6c-11' in (fetched[-1].get('gap') or ''):
        return [f'{head}  {ev}  {fetched[-1]["gap"]}: no amount, never an estimate']
    snaps = [(h, it) for h, it in every if h.get('as_of') and h['as_of'] <= d]
    if not snaps:
        return [f'{head}  {ev}  NOT YET COMPUTABLE — no holdings file for {fund} on or before {d}']
    h, items = max(snaps, key=lambda x: (x[0]['as_of'], x[0].get('fetched') or '', x[0].get('sha256') or ''))
    failed = [x for x in fetched if not x.get('as_of') and (x.get('fetched') or '') > (h.get('fetched') or '')]
    age = (date.fromisoformat(d) - date.fromisoformat(h['as_of'])).days
    if age > int(b5.get('max_age_days') or 31):
        return [f'{head}  {ev}  NOT YET COMPUTABLE — holdings file {h["as_of"]} is {age} days before the event']
    if h.get('gap'):
        return [f'{head}  {ev}  NOT YET COMPUTABLE — holdings file {h["as_of"]}: {h["gap"]}']
    share, u, exc, notes = classify(items, s, ledger, named, a_shares)
    notes += [f'newest fetch {x.get("fetched")}: {x["gap"]}; the file of {h["as_of"]} is used' for x in failed[-1:]]
    out = counted * share / 100
    floor = bool(u) and b5.get('companies') != 'operator_named'
    eid = h.get('eid') or 'E-id: the run assigns it'
    lines = [f'{head}  {ev}  {money(amt)} × {pct(share)} = {money(out, floor)} ⟨CALC⟩' if counted == amt else
             f'{head}  {ev}  {money(amt)} → {money(counted)} ({words}) × {pct(share)} = {money(out, floor)} ⟨CALC⟩',
             f'  share by portfolio weight at {h["as_of"]} [{eid}: holdings file sha256 {h["sha256"][:12]}…, rows '
             f'{", ".join(i["ticker"] or i["identifier"] for i in exc) or "none"}]']
    if b5.get('companies') == 'operator_named':
        lines.append(f'  only the companies you named')
    elif u:
        lines.append(f'  at least {money(out, True)}: {pct(u)} of the fund\'s weight not screened')
    lines += [f'  {n}' for n in notes]
    lines.append('  estimate line in LEDGER/adjustment.md: counted in no total, not an amount owed')
    return lines


def purification_lines(s, fund, kind, d, amt, direct):
    """A religious set's own B5, never another set's. A fund held needs the set's own fund rule (B5 fund_held)."""
    b5, head = s['b5'], f'PURIFICATION ({s["id"]})  {fund}  {kind} {d}'
    if b5.get('status') != 'defined':
        return [f'{head}  N/A·NOT SOURCED — {s["id"]}\'s B5 is {b5.get("status")}: its text states no purification rule']
    if not direct:
        fh = b5.get('fund_held') or {}
        if fh.get('status') != 'defined':
            return [f'{head}  N/A·NOT SOURCED — {s["id"]}\'s text, as its package reads it, states no rule for a fund held '
                    f'(B5 fund_held: {fh.get("status", "absent")}); never another set\'s rule']
        open_ids = ', '.join(x['term_id'] for x in fh.get('open_terms') or [])
        return [f'{head}  NOT YET COMPUTABLE — {s["id"]}\'s own fund rule needs each constituent\'s impermissible share '
                'of income (its B3); not built in this calculator' + (f'; open: {open_ids}' if open_ids else '')]
    return [f'{head}  NOT YET COMPUTABLE — {s["id"]}\'s B5 needs the company\'s impermissible share (its B3); not built in '
            'this calculator']


def run(sets, fund, events, root='.', ledger=None, direct=False, named=None, a_shares=None):
    led = load_ledger(ledger)
    named = named or []
    a_shares = {r['ticker']: r for r in (a_shares or [])}
    blocks = []
    for kind, d, amt in events:
        if kind not in ('distribution', 'sale'):
            raise Refused(f'event {kind!r}: only distribution or sale (an unrealised gain is never profit, 4e (i))')
        if kind == 'distribution' and amt < 0:
            raise Refused(f'distribution {amt}: a distribution received is never negative')
        for s in sets:
            if s['b5'].get('status') in ('absent', None) and s['framework'] != 'religious':
                continue                                     # an ethical set with no disposal rule gives nothing
            if s['framework'] == 'religious':
                blocks.append(purification_lines(s, fund, kind, d, amt, direct))
            elif s['b5'].get('status') != 'defined':
                blocks.append([f'DISPOSAL ({s["id"]}), estimate  {fund}  {kind} {d}  N/A·NOT SOURCED — {s["id"]}\'s B5 is '
                               f'{s["b5"].get("status")}: no amount'])
            else:
                blocks.append(disposal_lines(s, fund, kind, d, amt, root, led, direct, named, a_shares))
    return blocks


def book(path, blocks):
    """Append each DISPOSAL block to adjustment.md under its own heading, as an estimate line: never into the Owed table."""
    disp = [b for b in blocks if b[0].startswith('DISPOSAL')]
    if not disp:
        return
    p = Path(path)
    text = p.read_text() if p.exists() else ''
    hd = '## Estimate lines (DISPOSAL): counted in no total, not an amount owed'
    add = ('' if hd in text else f'\n{hd}\n') + ''.join('\n```\n' + '\n'.join(b) + '\n```\n' for b in disp)
    p.write_text(text + add)


# ---------- self-test ----------
FIXD = ROOT / 'scripts/fixtures/adjustment_amount'
MODF = ROOT / 'modules/input/fund-holdings-file'


def selftest():
    ok = n = 0
    def t(label, cond):
        nonlocal ok, n
        n += 1; ok += bool(cond); print(f"  {'ok ' if cond else 'BAD'} {label}")
    sys.path.insert(0, str(MODF / 'src'))
    from fund_holdings_file import fetch
    eth = load_set(FIXD / 'ethics-defence/blocks.json')
    dic = load_set(ROOT / 'criteria/sets/dic-screen/0.1.0')
    led = FIXD / 'screen_ledger.md'
    with tempfile.TemporaryDirectory() as td:
        def snap(d):
            raw = (MODF / f'fixtures/EX-ETF1_{d}.csv').read_bytes()
            fetch('EX-ETF1', f'https://issuer.example/etf1/{d}.csv', td, fetched=d, eid='E12', opener=lambda u: (200, raw))
        snap('2026-06-30')
        b = run([eth], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led)
        L = b[0] if b else ['']
        t('the worked example: DISPOSAL (ethics-defence), estimate  EX-ETF1  distribution 2026-07-01  $150.00 × 4.3% = $6.45 ⟨CALC⟩',
          L[0] == 'DISPOSAL (ethics-defence), estimate  EX-ETF1  distribution 2026-07-01  $150.00 × 4.3% = $6.45 ⟨CALC⟩')
        t('beside it: "at least $6.45: 18.0% of the fund\'s weight not screened"',
          "  at least $6.45: 18.0% of the fund's weight not screened" in L)
        t('share by portfolio weight at 2026-06-30, with the E-id and the rows EX-ETH1, EX-ETH6',
          any(x.startswith('  share by portfolio weight at 2026-06-30 [E12: holdings file sha256 ') and x.endswith('rows EX-ETH1, EX-ETH6]') for x in L))
        t('worded an estimate line, counted in no total', L[-1] == '  estimate line in LEDGER/adjustment.md: counted in no total, not an amount owed')
        snap('2026-09-14')
        b = run([eth], 'EX-ETF1', [('sale', '2026-09-15', Decimal('800.00'))], td, led)
        t('the 2026-09-15 sale: $800.00 × 4.0% = $32.00 from the 2026-09-14 file',
          b and b[0][0].endswith('sale 2026-09-15  $800.00 × 4.0% = $32.00 ⟨CALC⟩') and 'at 2026-09-14' in b[0][1])
        b = run([eth], 'EX-ETF1', [('sale', '2026-09-20', Decimal('-120.00'))], td, led)
        t('a sale at a loss gives $0.00 (floor_each_sale)', b and '= $0.00 ⟨CALC⟩' in b[0][0] and 'a loss gives zero' in b[0][0])
    with tempfile.TemporaryDirectory() as td:
        snap('2026-08-06')
        b = run([eth], 'EX-ETF1', [('sale', '2026-09-15', Decimal('800.00'))], td, led)
        t('the newest file 2026-08-06, 40 days before the sale: NOT YET COMPUTABLE — holdings file 2026-08-06 is 40 days before the event',
          b and b[0] == ['DISPOSAL (ethics-defence), estimate  EX-ETF1  sale 2026-09-15  NOT YET COMPUTABLE — holdings file 2026-08-06 is 40 days before the event'])
        b = run([eth], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led)
        t('no file on or before the event: NOT YET COMPUTABLE, never a later file', b and 'NOT YET COMPUTABLE — no holdings file' in b[0][0])
        snap('2026-06-30')
        b = run([eth, dic], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led)
        heads = [x[0] for x in b]
        t('with dic-screen also opted in: two lines of their own, PURIFICATION (dic-screen) in its own wording',
          len(b) == 2 and heads[0].startswith('DISPOSAL (ethics-defence), estimate') and heads[1].startswith('PURIFICATION (dic-screen)'))
        t("dic-screen's line follows its package's own fund rule (29, 68): NOT YET COMPUTABLE, its open terms named, "
          "no amount, never ethics-defence's rule",
          'NOT YET COMPUTABLE' in heads[1] and "dic-screen's own fund rule" in heads[1] and 'DIC-Q9' in heads[1]
          and 'DIC-Q10' in heads[1] and '$' not in heads[1])
        ns = dict(dic, b5=dict(dic['b5'], fund_held={'status': 'not_sourced', 'searched': 'x'}))
        b = run([eth, ns], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led)
        t('a religious set whose package states no fund rule: N/A·NOT SOURCED, no amount',
          'N/A·NOT SOURCED' in b[1][0] and '$' not in b[1][0])
        b = run([eth, dic], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led)
        allx = '\n'.join('\n'.join(x) for x in b)
        t('no amount is summed across PURIFICATION and DISPOSAL: no total line, one dollar result per line',
          not re.search(r'^\s*(TOTAL|Total|SUM)\b', allx, re.M) and len(re.findall(r'= \$', allx)) == 1)
        led2 = Path(td) / 'l.md'
        led2.write_text(led.read_text().replace('| EX-P30 | — | PASS | PASS | PASS |', '| EX-P30 | — | BORDERLINE | PASS | ACTIVITY-UNRESOLVED |'))
        b = run([eth], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led2)
        t('a constituent the ledger holds ACTIVITY-UNRESOLVED counts in u, never in s: 4.3% still, 20.57% unscreened',
          b and '× 4.3% = $6.45' in b[0][0] and "  at least $6.45: 20.57% of the fund's weight not screened" in b[0])
        named = [{'ticker': 'EX-P01'}, {'name': 'Example Passing 02'}]
        b = run([eth], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led, named=named)
        t('a named company matched by ticker counts (4.3 + 2.59 = 6.89%; $10.335 floored to $10.33); a name-only one is UNMATCHED and said so',
          b and '× 6.89% = $10.33' in b[0][0] and any('UNMATCHED' in x and 'Example Passing 02' in x for x in b[0]))
        only = dict(eth, b5=dict(eth['b5'], companies='operator_named'))
        b = run([only], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led, named=[{'identifier': 'EX0000006'}])
        t('companies: operator_named: only those, u is zero, "only the companies you named" (1.1% → $1.65)',
          b and '× 1.1% = $1.65' in b[0][0] and '  only the companies you named' in b[0] and not any('not screened' in x for x in b[0]))
        act = dict(eth, b5=dict(eth['b5'], attribution='activity_share'))
        b = run([act], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led,
                a_shares=[{'ticker': 'EX-ETH1', 'share': '0.12', 'eid': 'E20'}])
        t('activity_share: EX-ETH1 3.2 × 0.12 + EX-ETH6 1.1 whole (no sourced share, said so) = 1.484% ($2.226 floored)',
          b and '× 1.484% = $2.22' in b[0][0] and any('EX-ETH6: no sourced activity share, counted whole-company' in x for x in b[0]))
        dist = dict(eth, b5=dict(eth['b5'], profit='distributions'))
        b = run([dist], 'EX-ETF1', [('sale', '2026-07-02', Decimal('800.00'))], td, led)
        t('profit: distributions only: a sale gives no amount, and says why', b and 'not counted (profit: distributions only)' in b[0][0])
        b = run([eth], 'EX-ETH1', [('distribution', '2026-07-01', Decimal('10.00'))], td, led, direct=True)
        t('a company held directly that the rule names: share 1, $10.00 × 100.0% = $10.00', b and b[0][0].endswith('$10.00 × 100.0% = $10.00 ⟨CALC⟩'))
        b = run([eth], 'EX-P01', [('distribution', '2026-07-01', Decimal('10.00'))], td, led, direct=True)
        t('a company held directly that passes: no amount', b and 'not named by the rule' in b[0][0])
        try:
            run([eth], 'EX-ETF1', [('unrealised', '2026-07-01', Decimal('1'))], td, led); r = False
        except Refused:
            r = True
        t('an unrealised gain is refused as an event', r)
        # the cold read's cases (2026-11-15)
        b = run([eth], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.35'))], td, led)
        t('a floor rounds down: $150.35 × 4.3% = $6.46505 prints $6.46 and "at least $6.46", never $6.47',
          b and b[0][0].endswith('= $6.46 ⟨CALC⟩') and "  at least $6.46: 18.0% of the fund's weight not screened" in b[0])
        for st in ('not_sourced', 'open'):
            b = run([dict(eth, b5=dict(eth['b5'], status=st))], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led)
            t(f'a B5 that is {st}, not defined: N/A·NOT SOURCED, no amount', b and 'N/A·NOT SOURCED' in b[0][0] and '$' not in b[0][0])
        net = dict(eth, b5=dict(eth['b5'], loss_rule='net_within_year'))
        b = run([net], 'EX-ETF1', [('sale', '2026-07-02', Decimal('-100.00'))], td, led)
        t('net_within_year: NOT YET COMPUTABLE, never a negative amount', b and 'NOT YET COMPUTABLE' in b[0][0] and '-$' not in b[0][0])
        try:
            run([eth], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('-50'))], td, led); r = False
        except Refused:
            r = True
        t('a negative distribution is refused', r)
        exc = dict(eth, b5=dict(eth['b5'], companies='set_excludes'))
        b = run([exc], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led, named=[{'ticker': 'EX-P01'}])
        t('companies: set_excludes: the operator\'s names do not count (4.3%, not 6.89%)', b and '× 4.3% = $6.45' in b[0][0])
        b = run([only], 'EX-ETH1', [('distribution', '2026-07-01', Decimal('10.00'))], td, led, direct=True)
        t('held directly under operator_named: a ledger FAIL the operator did not name gives no amount', b and 'not named by the rule' in b[0][0])
        b = run([act], 'EX-ETH1', [('distribution', '2026-07-01', Decimal('10.00'))], td, led, direct=True)
        t('held directly under activity_share with no sourced share: whole-company, and said so',
          b and any('no sourced activity share, counted whole-company' in x for x in b[0]))
        try:
            run([dict(eth, b5=dict(eth['b5'], companies='everything'))], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('1'))], td, led); r = False
        except Refused:
            r = True
        t('an unknown companies value is refused, never read as the ledger default', r)
        fetch('EX-ETF1', 'https://issuer.example/etf1/holdings.csv', td, fetched='2026-07-01',
              opener=lambda u: (200, (MODF / 'fixtures/login_page.html').read_bytes()))
        b = run([eth], 'EX-ETF1', [('distribution', '2026-07-02', Decimal('150.00'))], td, led)
        t('the newest fetch a login page: the 06-30 file is used, and the line says the newest fetch failed',
          b and '× 4.3% = $6.45' in b[0][0] and any(x.startswith('  newest fetch 2026-07-01: N/A·PAYWALL') for x in b[0]))
    with tempfile.TemporaryDirectory() as td:
        fetch('EX-LEV1', 'https://issuer.example/lev1.csv', td, fund_type='leveraged', fetched='2026-07-01', opener=lambda u: (200, b''))
        b = run([eth], 'EX-LEV1', [('distribution', '2026-07-02', Decimal('150.00'))], td, led)
        t('a fund outside Rule 6c-11: N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11), no amount, never an estimate',
          b and 'N/A·NOTFOUND (no daily holdings file: outside Rule 6c-11)' in b[0][0] and '$150' not in b[0][0])
    with tempfile.TemporaryDirectory() as td:
        snap('2026-06-30')
        adj = Path(td) / 'adjustment.md'
        adj.write_text((ROOT / 'LEDGER/adjustment.template.md').read_text())
        table_before = [l for l in adj.read_text().splitlines() if l.startswith('| EX-')]
        b = run([eth, dic], 'EX-ETF1', [('distribution', '2026-07-01', Decimal('150.00'))], td, led)
        book(adj, b)
        txt = adj.read_text()
        t('booked to adjustment.md as an estimate line under its own heading; the Owed table untouched; no PURIFICATION block booked',
          '## Estimate lines (DISPOSAL): counted in no total, not an amount owed' in txt and b[0][0] in txt
          and [l for l in txt.splitlines() if l.startswith('| EX-')] == table_before and 'PURIFICATION (dic-screen)' not in txt)
    sec = dict(json.load(open(FIXD / 'ethics-defence/blocks.json')), framework='secular')
    for v in sec['values']:
        if v['block'] == 'B5':
            v['label'] = 'purification'
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / 'blocks.json'; json.dump(sec, open(p, 'w'))
        try:
            load_set(p); r = False
        except Refused as e:
            r = 'b5_label_matches_framework' in str(e)
        t('a secular set\'s amount labelled "purification" is refused (b5_label_matches_framework)', r)
    print(f'selftest: {ok}/{n}')
    return 0 if ok == n else 1


MUTANTS = {
    'unscreened-hidden': ("        else:                                                # not screened, or held in the hold class\n            unscr.append(it)",
                          "        else:                                                # not screened, or held in the hold class\n            continue"),
    'stale-holdings': ("    if age > int(b5.get('max_age_days') or 31):", "    if age > 10_000:"),
    'loss-negative': ("    return max(Decimal(0), amt), 'sale gain'", "    return amt, 'sale gain'"),
    'disposal-as-purification': ("    head = f'DISPOSAL ({s[\"id\"]}), estimate  {fund}'", "    head = f'PURIFICATION ({s[\"id\"]})  {fund}'"),
    'one-total': ("    return blocks\n", "    tot = sum((Decimal(m.group(1).replace(',', '')) for x in blocks for m in [re.search(r'= \\$([\\d,.]+)', x[0])] if m), Decimal(0))\n"
                  "    return blocks + [[f'TOTAL  {money(tot)}']]\n"),
    'name-only-counted': ("    hit, unmatched = match(items, named)",
                          "    hit, unmatched = match(items, named)\n"
                          "    for k in list(unmatched):\n"
                          "        it = next((i for i in items if i.get('description') == named[k].get('name')), None)\n"
                          "        if it: hit[k] = it; unmatched.remove(k)"),
    'disposal-as-owed': ("    hd = '## Estimate lines (DISPOSAL): counted in no total, not an amount owed'",
                         "    hd = '| Ticker | Basis amount | Rate | Owed | Source |'"),
    'floor-rounded-up': ("    x = x.quantize(CENT, ROUND_DOWN if floor else ROUND_HALF_UP)", "    x = x.quantize(CENT, ROUND_HALF_UP)"),
    'undefined-b5-computed': ("            elif s['b5'].get('status') != 'defined':", "            elif False:"),
    'outside-6c11-skipped': ("    if fetched and 'outside Rule 6c-11' in (fetched[-1].get('gap') or ''):", "    if False:"),
    'fund-rule-ignored': ("        if fh.get('status') != 'defined':", "        if True:"),
    'other-sets-rule': ("            blocks.append(purification_lines(s, fund, kind, d, amt, direct))",
                        "            blocks.append([x.replace('DISPOSAL (', 'PURIFICATION (').replace(', estimate', '') for x in "
                        "disposal_lines(dict(s, b5=sets[0]['b5'], id=s['id']), fund, kind, d, amt, root, led, direct, named, a_shares)])"),
}


def run_mutants():
    src = Path(__file__).read_text()
    code, sep, rest = src.partition('\nMUTANTS = {')
    caught = 0
    for name, (old, new) in MUTANTS.items():
        if code.count(old) != 1:
            print(f'  BAD mutant {name}: its patch site is not in the file exactly once (void)'); continue
        with tempfile.TemporaryDirectory() as td:
            d = Path(td) / 'scripts'; d.mkdir()
            (d / 'adjustment_amount.py').write_text(code.replace(old, new) + sep + rest)
            for x in ('criteria', 'modules', 'LEDGER'):
                (Path(td) / x).symlink_to(ROOT / x)
            (d / 'fixtures').symlink_to(ROOT / 'scripts/fixtures')
            rc = subprocess.run([sys.executable, '-B', str(d / 'adjustment_amount.py'), '--selftest'], capture_output=True, text=True)
        fails = [l.strip() for l in rc.stdout.splitlines() if l.strip().startswith('BAD')]
        hit = rc.returncode != 0 and bool(fails) and 'Traceback' not in rc.stderr
        caught += hit
        print(f"  {'ok ' if hit else 'BAD'} mutant {name} caught" + (f': {fails[0][4:80]}' if fails else
                                                                    f' — NOT caught (rc {rc.returncode}{", crashed" if "Traceback" in rc.stderr else ""})'))
    print(f'mutants: {caught}/{len(MUTANTS)} caught')
    return 0 if caught == len(MUTANTS) else 1


def main(argv):
    if argv[:1] == ['--selftest']:
        return selftest()
    if argv[:1] == ['--mutants']:
        return run_mutants()
    sets, events, a = [], [], {'root': '.'}
    flags = {'--direct'}
    it = iter(argv)
    try:
        for k in it:
            if k in flags:
                a[k[2:]] = True
            elif k == '--set':
                sets.append(load_set(next(it)))
            elif k == '--event':
                kind, d, amt = next(it).split(':')
                date.fromisoformat(d)
                events.append((kind, d, Decimal(amt)))
            elif k.startswith('--'):
                a[k[2:]] = next(it)
            else:
                raise ValueError(k)
        if not sets or not events or 'fund' not in a:
            raise ValueError('needs --set, --fund and --event')
        blocks = run(sets, a['fund'], events, a['root'], a.get('ledger'), bool(a.get('direct')), read_csv(a.get('named')),
                     read_csv(a.get('activity-shares')))
    except Refused as e:
        print(f'REFUSED: {e}'); return 2
    except (ValueError, StopIteration) as e:
        print(f'usage: {e}\n' + __doc__.split('\n\n')[1]); return 2
    for b in blocks:
        print('\n'.join(b))
    if a.get('book'):
        book(a['book'], blocks)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
