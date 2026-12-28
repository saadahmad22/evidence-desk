#!/usr/bin/env python3
"""scripts/revenue_reading.py: what share of a company's revenue comes from an excluded activity, from the revenue rows its annual report tags
by product or by segment. Code lists the rows and proves that they add up to the total; a person or a model says what each row is; code checks
the answers. It calls no model and asks no site. Standard library only. First read what the business is (`business_reading.py`).

  revenue_reading.py sheet PAGE --url URL --ticker T [--out FILE]
        PAGE is a saved 10-K or 20-F. Lists every breakdown of the year's revenue whose rows add up to the total. Exit 1 and `N/A·ROWS` when
        the page has none: rows by country, by customer or by price terms do not say what is sold and are not offered.
  revenue_reading.py check PAGE --url URL --ticker T --reading FILE --out-dir OUT
        Checks the reading against the page and against OUT/<T>.business.json of the same report, and only then writes OUT/<T>.revenue.json,
        which `screen_to_evidence.py --judge SET OUT` reads. Any refusal: exit 1, nothing written.
  revenue_reading.py --selftest [--mutant NAME]      with no --mutant, every mutant of MUTANTS is run too and must be caught

The reading, one JSON object:
  {"ticker": T, "sheet": <the sheet's `sheet` value>, "breakdown": <the `b` of the breakdown you ruled on; take the one that tells most>,
   "rows": [{"n": 1, "holds": [ids] or [], "part": true or false, "quote": "<the report's own words that say what this row is>"}, ...],
   "in_no_row": [ids]}                      a line of business the business reading names and no row shows, such as research that sells nothing
`sheet` is the one of THIS script's sheet, not of the business reading's. `holds` names every activity of the sheet's `activities` whose sales
are in the row, however small, and is [] where there is none: then leave `part` out.
A row whose caption or tag holds a word of an activity (business_reading.py's word list) and is ruled [] needs "why", one of that script's WHY. Where it names one, `part` says whether the row also holds
sales of something no `holds` id names, or whether you cannot tell: true. Customers do not decide it: ordinary software sold to a casino is not gambling. One answer for several rows: "n": [2, 3]. A negative row (sales between segments) needs no ruling.

What the amounts mean: a row that is wholly one activity counts in full. A row that is partly one counts as nothing in the LOWER amount and in
full in the UPPER one. A set's test fails on the lower amount only, passes on the upper one only, and is BORDERLINE between them. A row that holds nothing but listed
activities, two or more, is `shared`: how much is which was not said, so each counts as nothing in the lower amount, and a test fails on the row only where
it fails however the row is divided between them (`splits`). An activity
that no row holds is zero only because the rows add up to the whole and the business reading names no such line of business.
An activity `in_no_row` stays unread, not zero: the tests that count it cannot pass.
Never read here, and never zero: interest income and late charges (a row that has some inside is `part`: true, and nobody says how much), and every revenue line of the engine that no
activity of the sheet stands for, such as rent from a tenant whose business is excluded.

Refused, each under its code:
  sheet      the reading was made from another page or another list of activities
  breakdown  no such breakdown
  row        a row with no ruling, two rulings, or a ruling on no row of the breakdown
  id         an activity that the sheet does not name, or one both held by a row and `in_no_row`
  why        a row whose own caption or tag names an activity, said to hold nothing without a reason of the list
  part       `part` left out where the row holds an activity, or true where it holds none
  quote      a quote that is not on the page, or says too little (under six words)
  business   no checked business reading of the same report, or a line of business it names that no row is said to hold and `in_no_row` leaves out
"""
import hashlib
import html
import itertools
import json
import math
import re
import shutil
import sys
import tempfile
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import business_reading as br  # noqa: E402
import verify_citations  # noqa: E402

MUTANT = None
MUTANTS = ('any-sum', 'two-currencies', 'row-left-over', 'subtotal-kept', 'last-year', 'country-rows', 'quarter', 'sign-lost', 'scale-lost', 'sheet', 'row', 'id', 'part', 'quote', 'business-missing', 'business-other-report',
           'business-unheard', 'part-is-whole', 'part-is-nothing', 'two-ids-whole', 'named-row-empty', 'shared-dropped', 'shared-in-part', 'split-over', 'split-offset', 'split-one-way', 'offset-ignored', 'interest-zero', 'no-row-is-zero', 'unasked-zero', 'any-form')
Refused = br.Refused
TOTAL = re.compile(r'(?:us-gaap:(?:Revenues|RevenueFromContractWithCustomer(?:Ex|In)cludingAssessedTax|SalesRevenueNet|RegulatedAndUnregulatedOperatingRevenue)|'
                   r'ifrs-full:Revenue(?:FromContractsWithCustomers)?)$')      # not RevenuesNetOfInterestExpense: a bank's interest cost is taken off it
WHAT = {'ProductOrServiceAxis', 'StatementBusinessSegmentsAxis', 'SubsegmentsAxis', 'ProductsAndServicesAxis', 'SegmentsAxis'}   # the axes that say what is sold
HELPER = {'ConsolidationItemsAxis', 'SegmentConsolidationItemsAxis'}           # "operating segments", "between segments": no kind of sale
NEVER = {'rev_interest', 'rev_late_charges'}
TAG = re.compile(r'<[^>]+>')


def attr(s, name):
    m = re.search(rf'\b{name}\s*=\s*"([^"]*)"', s)
    return m.group(1) if m else None


def contexts(body):
    """{id: ((start, end), {axis: member})}: only contexts of a period, with named members"""
    out = {}
    for m in re.finditer(r'<(?:\w+:)?context\b([^>]*)>(.*?)</(?:\w+:)?context>', body, re.S | re.I):
        x = m.group(2)
        s, e = (re.search(rf'<(?:\w+:)?{k}>\s*(\d{{4}}-\d\d-\d\d)', x) for k in ('startDate', 'endDate'))
        if s and e and 'typedMember' not in x:
            out[attr(m.group(1), 'id')] = ((s.group(1), e.group(1)), {a.split(':')[-1]: v for a, v in re.findall(r'<(?:\w+:)?explicitMember\b[^>]*\bdimension="([^"]+)"[^>]*>\s*([^<\s]+)', x)})
    return out


def is_year(p):
    return MUTANT == 'quarter' or 350 <= (date.fromisoformat(p[1]) - date.fromisoformat(p[0])).days <= 380


def tables(body):
    """[[fact, ...] per table, in the order of the page]; a fact: value, unit (its rounding), period, members, tag, the caption of its row, its row as printed"""
    ctx, out = contexts(body), []
    for t in re.finditer(r'<table\b.*?</table>', body, re.S | re.I):
        got = []
        for r in re.finditer(r'<tr\b.*?</tr>', t.group(0), re.S | re.I):
            cells = [br.plain(re.sub(r'\s+', ' ', html.unescape(TAG.sub('', c)))) for c in re.findall(r'<td\b.*?</td>', r.group(0), re.S | re.I)]
            words = [c.strip() for c in cells if c.strip()]
            for f in re.finditer(r'<ix:nonFraction\b([^>]*)>(.*?)</ix:nonFraction>', r.group(0), re.S | re.I):
                name, c = attr(f.group(1), 'name') or '', ctx.get(attr(f.group(1), 'contextRef'))
                num = re.sub(r'[,\s]', '', html.unescape(TAG.sub('', f.group(2))))
                if not TOTAL.match(name) or not c or not re.fullmatch(r'\d+(\.\d+)?', num):
                    continue
                unit = 10.0 ** (0 if MUTANT == 'scale-lost' and not c[1] else int(attr(f.group(1), 'scale') or 0) - len(num.partition('.')[2]))
                v = round(float(num.replace('.', '')) * unit, 4) * (-1 if attr(f.group(1), 'sign') == '-' and MUTANT != 'sign-lost' else 1)
                got.append({'value': v, 'unit': unit, 'period': c[0], 'members': c[1], 'money': attr(f.group(1), 'unitRef'), 'tag': name, 'caption': br.readable(words[0]).strip() if words and not re.fullmatch(r'[\d,.$()\s€£¥%-]+', words[0]) else '', 'printed': ' '.join(words)[:300]})
        if got:
            out.append(got)
    return out


def same(a, b, unit, n):
    return abs(a - b) <= max(unit * (n + 1) / 2, 0.01)


def runs(rows, total):
    """The runs of rows, in the order printed, that add up to the total, each without its subtotals: a row that repeats the sum of the rows
    just before it is one. A row left over is in none of them: then nothing is offered, for a run can hit the total by chance (a part and its own
    subtotal can)."""
    out, stack = [], []
    for r in rows:
        k = next((k for k in range(2, len(stack) + 1) if same(sum(x['value'] for x in stack[-k:]), r['value'], r['unit'], k)), None)
        if not k or MUTANT == 'subtotal-kept':
            stack.append(r)
        k = next((k for k in range(2, len(stack) + 1) if same(sum(x['value'] for x in stack[-k:]), total, r['unit'], k)), None)
        if k or MUTANT == 'any-sum' and r is rows[-1] and len(stack) > 1:
            out.append(stack[-(k or len(stack)):])
            stack = []
    return out if not stack or MUTANT in ('row-left-over', 'subtotal-kept') else []


def breakdowns(body):
    """(period, [{'total', 'rows'}]): the breakdowns of the last full year on the page, the finest first"""
    all_ = tables(body)
    years = [f['period'] for t in all_ for f in t if not f['members'] and is_year(f['period'])]
    if not years:
        return None, []
    last = (min if MUTANT == 'last-year' else max)(years, key=lambda p: p[1])
    whole = {f['value']: f['printed'] for t in all_[::-1] for f in t if not f['members'] and f['period'] == last}
    totals = sorted({(f['value'], f['money'] or '') for t in all_ for f in t if not f['members'] and f['period'] == last and f['value'] > 0}, reverse=True)
    out, seen = [], set()
    for t in all_:
        groups = {}
        cuts = [f for f in t if f['period'] == last and f['members'] and f['value']]
        between = [f for f in cuts if set(f['members']) <= HELPER and f['value'] < 0]
        for f in cuts:
            axes = frozenset(set(f['members']) - HELPER)
            if axes and (axes <= WHAT or MUTANT == 'country-rows'):
                groups.setdefault((axes, None if MUTANT == 'two-currencies' else f['money']), []).append(f)      # the year printed again in dollars
        for (axes, money), rows in groups.items():
            once = list({(tuple(sorted(f['members'].items())), f['value']): f for f in rows}.values())
            for more in ([], between) if between else ([],):
                for total in [v for v, m in totals if money is None or m == (money or '')]:
                    for order in (once, once[::-1]):         # a subtotal can stand above its rows
                        got = runs(order + more, total)
                        for run in got:
                            run = [f for f in once + more if any(f is x for x in run)]
                            key = frozenset((tuple(sorted((a, m) for a, m in f['members'].items() if a not in HELPER)), round(f['value'] / total, 3)) for f in run)
                            if key not in seen:
                                seen.add(key)
                                out.append({'total': total, 'rows': run, 'printed': whole[total]})
                        if got:
                            break
    return last, sorted(out, key=lambda b: -len(b['rows']))


def said(member):
    """AcmeCorp:HomeBrewingKitsMember -> Home Brewing Kits"""
    return re.sub(r'(?<=[a-z0-9])(?=[A-Z])|(?<=[A-Z])(?=[A-Z][a-z])', ' ', re.sub(r'(Segment)?Member$', '', member.split(':')[-1]))


def build_sheet(body, url, ticker):
    kind = br.report_kind(body)
    if (not kind or not br.ANNUAL.match(kind)) and MUTANT != 'any-form':
        raise Refused(f'N/A·ROWS: this page {"says it is a " + kind if kind else "does not say which form it is"}, not an annual report (10-K or 20-F); nothing is read from it')
    acc = re.search(r'/(\d{10})-?(\d{2})-?(\d{6})(?:/|$)', url)
    if not acc:
        raise Refused(f'N/A·ROWS: no accession number in the address, so the filing cannot be named: {url}')
    period, got = breakdowns(body)
    if not got:
        raise Refused('N/A·ROWS: ' + ('no yearly revenue total is tagged on this page' if not period else
                                      'no rows by product or by segment add up to the revenue of the year ' + ' to '.join(period)) + '; nothing is read from it')
    shown = [{'b': i, 'total': b['total'], 'rows': [{'n': n, 'caption': f['caption'], 'member': ' / '.join(said(m) for a, m in sorted(f['members'].items()) if a not in HELPER) or 'between segments',
                                                     'value': f['value'], 'share': round(f['value'] / b['total'], 4), 'printed': f['printed']} for n, f in enumerate(b['rows'], 1)]} for i, b in enumerate(got, 1)]
    named = {a: w for a, w in br.PLAIN.items() if REG[a].get('revenue_classes')}
    mark = hashlib.sha256(json.dumps([url, period, shown, named], sort_keys=True).encode()).hexdigest()[:16]
    return {'ticker': ticker, 'url': url, 'sheet': mark, 'accession': '-'.join(acc.groups()), 'period': list(period), 'activities': named, 'breakdowns': shown, 'totals_printed': [b['printed'] for b in got]}, ' '.join(br.plain(x) for x in br.marked_lines(body))


_B = json.loads((HERE.parent / 'criteria' / 'blocks.json').read_text(encoding='utf-8'))
REG, LINES = _B['activities'], [x for x in _B['lines'] if x.startswith('rev_') and x != 'rev_core']


def check(sheet, text, reading, business):
    """What the reading supports, or Refused with every defect. `business`: the checked business reading of the same report, or None"""
    bad, off = [], lambda code: MUTANT == code
    if (reading.get('ticker'), reading.get('sheet')) != (sheet['ticker'], sheet['sheet']) and not off('sheet'):
        bad.append(f'sheet: the reading is of {reading.get("ticker")} {reading.get("sheet")}, the page gives {sheet["ticker"]} {sheet["sheet"]}')
    b = next((x for x in sheet['breakdowns'] if type(reading.get('breakdown')) is int and x['b'] == reading['breakdown']), None)
    if not b:
        raise Refused('\n'.join(bad + [f'breakdown: {reading.get("breakdown")!r}: the sheet has 1 to {len(sheet["breakdowns"])}']))
    by = {}
    for r in reading.get('rows') or []:
        n = r.get('n')
        for k in (n if isinstance(n, list) and n else [n]):
            by.setdefault(k if type(k) is int else str(k), []).append(r)
    low, high, held, kept, shared = {}, {}, set(), [], {}
    offset = -sum(x['value'] for x in b['rows'] if x['value'] < 0) if not off('offset-ignored') else 0
    for x in b['rows']:
        rs = by.pop(x['n'], [])
        where = f'row {x["n"]} ({x["caption"] or x["member"]})'
        if x['value'] < 0:
            continue
        if len(rs) != 1:
            if not off('row'):
                bad.append(f'row: {where} has {len(rs)} rulings, not one')
            if not rs:
                continue
        ids, part, q = rs[0].get('holds'), rs[0].get('part'), rs[0].get('quote')
        if not isinstance(ids, list) or any(not isinstance(i, str) or i not in sheet['activities'] for i in ids):
            if not off('id'):
                bad.append(f'id: {where}: {ids!r} is not a list of activity ids the sheet names')
            ids = [i for i in ids if isinstance(i, str) and i in sheet['activities']] if isinstance(ids, list) else []
        if (type(part) is not bool if ids else part not in (None, False)) and not off('part'):
            bad.append(f'part: {where}: say whether the row holds other sales too (true or false)' if ids else f'part: {where} is said to hold nothing listed, and yet in part')
        if not off('quote'):
            if not isinstance(q, str) or len(verify_citations.nz(q).split()) < 6:
                bad.append(f'quote: {where}: under six words')
            elif verify_citations.verdict(q, text.lower())[0] != 'VERIFIED':
                bad.append(f'quote: {where}: not on the page: {q[:80]!r}')
        # a row whose own caption or tag says a word of an activity holds nothing only for a named reason, as a sentence does in business_reading
        named = sorted(a for a, r in br.RX.items() if a in sheet['activities'] and r.search(br.readable(f'{x["caption"]} / {x["member"]}')))
        why = rs[0].get('why')
        if not ids and named and why not in br.WHY and not off('named-row-empty'):
            bad.append(f'why: {where} names {", ".join(named)} and is said to hold nothing, without a reason of the list: {why!r}')
        classes = {c for i in ids for c in REG[i]['revenue_classes']}
        whole = part is False and (len(classes) == 1 or off('two-ids-whole')) or off('part-is-whole')
        for c in classes:                                    # two activities in one row: nobody said how much is which
            low[c] = low.get(c, 0) + (x['value'] if whole else 0)
            high[c] = high.get(c, 0) + (x['value'] if whole or not off('part-is-nothing') else 0)
        if (part is False or off('shared-in-part')) and len(classes) > 1 and not whole and not off('shared-dropped'):
            shared[tuple(sorted(classes))] = shared.get(tuple(sorted(classes)), 0) + x['value']
        held |= set(ids)
        kept.append({'n': x['n'], 'caption': x['caption'], 'member': x['member'], 'value': x['value'], 'printed': x['printed'], 'holds': ids, 'part': part if ids else False, 'quote': q, **({'why': why} if named and not ids else {})})
    if by and not off('row'):
        bad.append(f'row: no such row to rule on: {sorted(map(str, by))}')
    if not business or not isinstance(business.get('company'), dict):
        if not off('business-missing'):
            bad.append('business: no checked reading of the business section beside it (business_reading.py check, the same --out-dir): without it no activity can be called absent')
        business = {'company': {}, 'asked': []}
    elif (business.get('ticker'), (business.get('section') or {}).get('accession')) != (sheet['ticker'], sheet['accession']) and not off('business-other-report'):
        bad.append(f'business: the business reading is of {business.get("ticker")}, report {(business.get("section") or {}).get("accession")}; this page is {sheet["accession"]}')
    nowhere = reading.get('in_no_row') or []
    if (not isinstance(nowhere, list) or any(not isinstance(i, str) or i not in sheet['activities'] or i in held for i in nowhere)) and not off('id'):
        bad.append(f'id: in_no_row: {nowhere!r} is not a list of activity ids the sheet names and no row holds')
    away = {c for i in nowhere if isinstance(i, str) and i in sheet['activities'] for c in REG[i]['revenue_classes']}
    co = business['company']
    lines_named = set(co.get('described_lines') or []) | {co.get('main_activity')}
    for a in sorted(lines_named & set(sheet['activities'])):
        if not set(REG[a]['revenue_classes']) & (set(high) | NEVER | away) and not off('business-unheard'):
            bad.append(f'business: the business reading names {a} as a line of business, and no row is said to hold it')
    if bad:
        raise Refused('\n'.join(bad))
    asked = set(business.get('asked') or []) & set(sheet['activities'])
    makers = {c: {a for a, v in REG.items() if c in (v.get('revenue_classes') or [])} for c in LINES}
    zero = {c for c in LINES if off('unasked-zero') or makers[c] and makers[c] <= asked}
    zero -= set() if off('interest-zero') else NEVER
    zero -= set() if off('no-row-is-zero') else away - set(high)
    lines_high = {c: high.get(c, 0) if c in zero else None for c in LINES}       # null: looked for and not read. It keeps a test from passing
    lines_low = dict(lines_high, **{c: max(v - offset, 0) for c, v in low.items() if v or c in zero})
    return {'ticker': sheet['ticker'], 'url': sheet['url'], 'sheet': sheet['sheet'], 'accession': sheet['accession'], 'period': sheet['period'],
            'total_printed': sheet['totals_printed'][b['b'] - 1], 'less': [{k: x[k] for k in ('caption', 'member', 'value', 'printed')} for x in b['rows'] if x['value'] < 0],
            'revenue': {'total': b['total'], 'other_income': None}, 'at_least': lines_low, 'at_most': lines_high,
            'shared': [{'lines': list(c), 'value': v} for c, v in sorted(shared.items())], 'rows': kept}


SPLITS = 400                                                 # the engine is asked once for each; about a millisecond


def splits(rows):
    """The `at_least` amounts for every way to divide the shared rows, or [] when there are none. A row of value V over k lines is cut into m equal
    pieces; whatever the true division is, whole pieces of it number at least m-k+1, so one of the ways listed here is no more than the truth in
    any line. A test that fails on all of them fails on the truth. Too many ways: fewer pieces, then the smallest rows left out: it fails less, never more."""
    groups, low = sorted((x for x in rows.get('shared') or [] if x['value'] > 0), key=lambda x: -x['value']), rows['at_least']
    less = -sum(x['value'] for x in rows.get('less') or [])
    whole = lambda m, k: m - k + 1 if MUTANT != 'split-over' else m           # how many whole pieces the true division holds at least
    ways = lambda n, k: [(*p, n - sum(p)) for p in itertools.product(range(n + 1), repeat=k - 1) if sum(p) <= n]
    m = None
    while groups and not m:
        sizes = [len(x['lines']) for x in groups]
        m = next((m for m in (40, 20, 10, 6, 4, 3, 2) if m >= max(sizes) and math.prod(math.comb(m, k - 1) for k in sizes) <= SPLITS), None)
        groups = groups if m else groups[:-1]
    out = []
    for pick in itertools.product(*(ways(whole(m, len(x['lines'])), len(x['lines'])) for x in groups)) if groups else ():
        add = {}
        for x, pieces in zip(groups, pick):
            for c, n in zip(x['lines'], pieces):
                add[c] = add.get(c, 0) + x['value'] * n / m
        # sales between segments are taken off every line in full: nobody said which line they are of. A lower amount above zero has them off already
        out.append(dict(low, **{c: low[c] + v if low.get(c) else max(v - (less if MUTANT != 'split-offset' else 0), 0) for c, v in add.items() if v}))
    return out if MUTANT != 'split-one-way' else out[:1]


# ------------------------------------------------------------------ selftest: an invented company
URL = 'https://www.sec.gov/Archives/edgar/data/1/000000000126000001/ex-20261231.htm'


def made_page(form='10-K', bar='150', kits='400', cost=''):
    """revenue 1,000: kits 400 + malt 300 = supplies 700, taprooms 150 (beer and food), events 190, between segments -40"""
    ctx, n = [], []

    def cell(v, members=(), period=('2026-01-01', '2026-12-31'), sign='', money='eur'):
        i = f'c{len(ctx)}'
        dims = ''.join(f'<xbrldi:explicitMember dimension="{a}">{m}</xbrldi:explicitMember>' for a, m in members)
        ctx.append(f'<xbrli:context id="{i}"><xbrli:entity>{dims}</xbrli:entity><xbrli:period><xbrli:startDate>{period[0]}</xbrli:startDate><xbrli:endDate>{period[1]}</xbrli:endDate></xbrli:period></xbrli:context>')
        return f'<td><ix:nonFraction name="us-gaap:Revenues" contextRef="{i}" unitRef="{money}" scale="6" decimals="-6"{sign}>{v}</ix:nonFraction></td>'
    P, S, C, G = 'srt:ProductOrServiceAxis', 'us-gaap:StatementBusinessSegmentsAxis', 'srt:ConsolidationItemsAxis', 'srt:StatementGeographicalAxis'
    old = ('2025-01-01', '2025-12-31')

    def row(cap, v, was, members=(), sign='', usd=None):
        n.append(f'<tr><td>{cap}</td>{cell(v, members, sign=sign)}{cell(was, members, old, sign)}{cell(usd, members, money="usd") if usd else ""}</tr>')
    row('Home brewing kits', kits, '380', [(P, 'ex:HomeBrewingKitsMember')])
    row('Malt', '300', '290', [(P, 'ex:MaltMember')])
    row('Supplies', '700', '670', [(P, 'ex:SuppliesMember')])
    row('Taprooms', bar, '140', [(P, 'ex:TaproomsMember')])
    row('Events', '190', '130', [(P, 'ex:EventsMember')])
    row('Eliminations', '40', '40', [(C, 'us-gaap:IntersegmentEliminationMember')], ' sign="-"')
    row('Total', '1,000', '900')
    first, n = ''.join(n), []
    row('Home', '610', '500', [(G, 'country:US')])
    row('Abroad', '390', '400', [(G, 'us-gaap:NonUsMember')])
    row('Total', '1,000', '900')
    third, n = ''.join(n), []
    row('Stores', '620', '500', [(S, 'ex:StoresMember'), (C, 'us-gaap:OperatingSegmentsMember')], usd='682')
    row('Online', '380', '400', [(S, 'ex:OnlineMember'), (C, 'us-gaap:OperatingSegmentsMember')], usd='418')
    row('Total', '1,000', '900', usd='1,100')
    quarter = f'<table><tr><td>Fourth quarter</td>{cell("260", (), ("2026-10-01", "2027-01-01"))}</tr></table>'
    return (f'<html><xbrl>{"".join(ctx)}</xbrl><p>Form {form}</p><p>Our taprooms sell our own beer together with food and soft drinks to visitors.</p>'
            '<p>We sell home brewing kits, malt and hops to people who brew at home.</p><p>Events are paid tours, classes and tastings held at our stores.</p>'
            f'<p>Interest income was 9 million in the year.</p><table>{first}</table><table>{third}</table><table>{"".join(n)}</table>{quarter}{cost}</html>')


def good(sheet):
    b = next(x for x in sheet['breakdowns'] if len(x['rows']) > 3)
    q = {'Taprooms': 'Our taprooms sell our own beer together with food and soft drinks', 'Events': 'Events are paid tours, classes and tastings held at our stores'}
    return {'ticker': 'EX-BRW', 'sheet': sheet['sheet'], 'breakdown': b['b'],
            'rows': [{'n': r['n'], 'holds': ['act_alcohol'] if r['caption'] == 'Taprooms' else [], **({'part': True} if r['caption'] == 'Taprooms' else {}),
                      **({'why': 'other_meaning'} if r['caption'] == 'Home brewing kits' else {}),
                      'quote': q.get(r['caption'], 'We sell home brewing kits, malt and hops to people who brew at home')} for r in b['rows'] if r['value'] > 0]}


def business(**more):
    return {**{'ticker': 'EX-BRW', 'section': {'accession': '0000000001-26-000001'}, 'asked': sorted(br.PLAIN), 'company': {'main_activity': 'other', 'described_lines': ['act_alcohol']}}, **more}


def selftest_once():
    bad = []

    def expect(what, got, want):
        if got != want:
            bad.append(f'{what}: got {got!r}, want {want!r}')

    def refused(what, code, f):
        try:
            f()
            bad.append(f'{what}: not refused')
        except Refused as e:
            if code not in str(e):
                bad.append(f'{what}: refused as {str(e)[:120]!r}, want {code!r}')
    try:
        sheet, text = build_sheet(made_page(), URL, 'EX-BRW')
        expect('the breakdowns, the finest first: subtotal out, rows between segments in, countries never',
               [[(r['caption'], r['value'] / 1e6) for r in b['rows']] for b in sheet['breakdowns']],
               [[('Home brewing kits', 400), ('Malt', 300), ('Taprooms', 150), ('Events', 190), ('Eliminations', -40)], [('Stores', 620), ('Online', 380)]])
        expect('the period is the last full year', sheet['period'], ['2026-01-01', '2026-12-31'])
        g = good(sheet)
        ok = check(sheet, text, g, business())
        edit = lambda i, **kw: dict(g, rows=[dict(r, **kw) if k == i else r for k, r in enumerate(g['rows'])])
        beer = lambda x: (x['at_least']['rev_alcohol'], x['at_most']['rev_alcohol'])
        expect('a row partly beer: nothing at least, all of it at most', beer(ok), (0, 150e6))
        expect('what no row holds and the business reading does not name is zero', (ok['at_most']['rev_gambling'], ok['at_least']['rev_gambling']), (0, 0))
        expect('interest, late charges, rent from an excluded tenant: not read, never zero',
               [ok['at_most'][c] for c in ('rev_interest', 'rev_late_charges', 'rev_rent_noncompliant_tenant')], [None] * 3)
        expect('other income is not read', ok['revenue'], {'total': 1000e6, 'other_income': None})
        expect('a row wholly beer counts, less what is sold between segments', beer(check(sheet, text, edit(2, part=False), business())), (110e6, 150e6))
        two = check(sheet, text, edit(2, part=False, holds=['act_alcohol', 'act_pork']), business())
        expect('two activities in one row: how much is which was not said', (beer(two), two['at_least']['rev_pork'], two['at_most']['rev_pork']), ((0, 150e6), 0, 150e6))
        expect('nobody says that the row holds only those two unless `part` is false', two['shared'], [{'lines': ['rev_alcohol', 'rev_pork'], 'value': 150e6}])
        expect('a row partly two activities is shared by none', check(sheet, text, edit(2, part=True, holds=['act_alcohol', 'act_pork']), business())['shared'], [])
        expect('a row of one activity is not shared', (ok['shared'], splits(ok)), ([], []))
        got = splits(two)
        expect('its ways: each line alone, and between; the sum short by one piece at most and less the 40 between segments, taken off each line',
               ([f(z['rev_alcohol'] if w == 0 else z['rev_pork'] if w == 1 else z['rev_alcohol'] + z['rev_pork'] for z in got) for w, f in ((0, max), (1, max), (2, min))] if got else 0, len(got)), ([106.25e6, 106.25e6, 66.25e6], 40))
        made = lambda *groups, low=(), less=0: {'at_least': dict(low), 'less': [{'value': -less}] if less else [], 'shared': [{'lines': list(c), 'value': v} for c, v in groups]}
        # the truth is never under every way: whatever the division is, one way is no more than it in any line
        for groups in ([('ab', 100)], [('abc', 100)], [('ab', 100), ('bc', 60)], [('abcd', 100), ('ae', 30), ('be', 20)]):
            ways_ = splits(made(*groups, low={'a': 5}))
            if not 0 < len(ways_) <= SPLITS:
                bad.append(f'{groups}: {len(ways_)} ways')
            for i in range(60):
                truth = {'a': 5.0}
                for j, (c, v) in enumerate(groups):
                    cut = [((i + 3) * (7 * k + 11 * j + 5)) % 13 ** (1 + i % 2) for k in range(len(c))]
                    for name, u in zip(c, cut):
                        truth[name] = truth.get(name, 0) + v * u / (sum(cut) or 1) if sum(cut) else truth.get(name, 0) + v / len(c)
                if not any(all(truth.get(n, 0) >= v - 1e-9 for n, v in w.items()) for w in ways_):
                    bad.append(f'{groups}: no way is under the division {truth}')
                    break
        many = [('abcdefgh'[k:k + 5], 100 - k) for k in range(4)]
        expect('too many rows of too many lines: the smallest are left out, not the count', 0 < len(splits(made(*many))) <= SPLITS, True)
        few = check(sheet, text, g, business(asked=['act_alcohol']))
        expect('an activity the business reading was not asked about is not zero', (few['at_most']['rev_gambling'], few['at_most']['rev_alcohol']), (None, 150e6))
        for what, code, r, b in (
                ('another sheet', 'sheet:', dict(g, sheet='0'), business()), ('no such breakdown', 'breakdown:', dict(g, breakdown=9), business()),
                ('a row not ruled on', 'row:', dict(g, rows=g['rows'][1:]), business()), ('a row ruled twice', 'row:', dict(g, rows=g['rows'] + g['rows'][:1]), business()),
                ('an unknown activity', 'id:', edit(0, holds=['act_shoes'], part=True), business()), ('part not said', 'part:', edit(2, part=None), business()),
                ('nothing listed, in part', 'part:', edit(0, part=True), business()), ('a quote not there', 'quote:', edit(0, quote='We sell nothing but water and bread'), business()),
                ('a short quote', 'quote:', edit(0, quote='home brewing kits'), business()), ('no business reading', 'business:', g, None),
                ('a business reading of another report', 'business: the business reading is of', g, business(section={'accession': '0000000001-25-000001'})),
                ('a line of business no row holds', 'business: the business reading names act_gambling', g, business(company={'main_activity': 'other', 'described_lines': ['act_alcohol', 'act_gambling']}))):
            refused(what, code, lambda: check(sheet, text, r, b))
        bets = business(company={'main_activity': 'other', 'described_lines': ['act_alcohol', 'act_gambling']})
        expect('a line of business no row shows: unread, never zero', check(sheet, text, dict(g, in_no_row=['act_gambling']), bets)['at_most']['rev_gambling'], None)
        refused('a row named for an activity, said to hold nothing without a reason', 'why:', lambda: check(sheet, text, edit(0, why=None), business()))
        refused('a row named for an activity, said to hold nothing for a reason of its own', 'why:', lambda: check(sheet, text, edit(0, why='small'), business()))
        refused('a row holds it, and yet no row does', 'id: in_no_row', lambda: check(sheet, text, dict(g, in_no_row=['act_alcohol']), business()))
        lend = business(company={'main_activity': 'other', 'described_lines': ['act_alcohol', 'act_banking_interest']})
        expect('a lending line: its interest stays unread, whatever the rows say', check(sheet, text, g, lend)['at_most']['rev_interest'], None)
    except Refused as e:
        bad.append(f'refused: {e}')
    refused('rows that miss the total', 'N/A·ROWS: no rows', lambda: build_sheet(made_page(bar='190').replace('>620<', '>520<').replace('>682<', '>582<'), URL, 'EX-BRW'))
    refused('a quarterly report', 'N/A·ROWS: this page says', lambda: build_sheet(made_page(form='10-Q'), URL, 'EX-BRW'))
    refused('an address without an accession number', 'N/A·ROWS: no accession', lambda: build_sheet(made_page(), 'https://example.com/a.htm', 'EX-BRW'))
    d = Path(tempfile.mkdtemp())
    try:
        (d / 'p.htm').write_text(made_page(), encoding='utf-8')
        (d / 'r.json').write_text(json.dumps(good(build_sheet(made_page(), URL, 'EX-BRW')[0])), encoding='utf-8')
        args = ['check', str(d / 'p.htm'), '--url', URL, '--ticker', 'EX-BRW', '--reading', str(d / 'r.json'), '--out-dir', str(d)]
        keep, sys.stdout = sys.stdout, open('/dev/null', 'w')
        try:
            first = main(list(args)), (d / 'EX-BRW.revenue.json').exists()
            (d / 'EX-BRW.business.json').write_text(json.dumps(business()), encoding='utf-8')
            second = main(list(args)), (d / 'EX-BRW.revenue.json').exists()
        finally:
            sys.stdout.close()
            sys.stdout = keep
        expect('the command: refused and nothing written without the business reading, written with it', (first, second), ((1, False), (0, True)))
    except (Refused, StopIteration) as e:
        bad.append(f'the command: {e!r}')
    finally:
        shutil.rmtree(d)
    return bad


def selftest():
    global MUTANT
    f = selftest_once()
    if MUTANT:
        print('\n'.join(f) or 'nothing caught')
        print('selftest FAIL' if f else 'selftest ok')
        return 1 if f else 0
    missed = []
    for MUTANT in MUTANTS:
        try:
            missed += [] if selftest_once() else [MUTANT]
        except (KeyError, TypeError, StopIteration, IndexError, AttributeError):
            pass                                             # the planted fault breaks the run: caught
    MUTANT = None
    for x in f + [f'mutant {m}: not caught' for m in missed]:
        print('FAIL ' + x)
    print('selftest FAIL' if f or missed else f'selftest ok ({len(MUTANTS)} planted faults caught)')
    return 1 if f or missed else 0


def main(argv):
    global MUTANT
    if '--mutant' in argv:
        i = argv.index('--mutant')
        MUTANT = argv[i + 1]
        if MUTANT not in MUTANTS:
            print(f'error: no mutant {MUTANT}')
            return 2
        del argv[i:i + 2]
    if '--selftest' in argv:
        return selftest()
    if len(argv) < 2 or argv[0] not in ('sheet', 'check'):
        print(__doc__)
        return 2
    opt = dict(zip(argv[2::2], argv[3::2]))
    try:
        ticker = opt['--ticker']
        if not re.fullmatch(r'[A-Za-z0-9.\-]{1,15}', ticker):
            raise Refused(f'--ticker {ticker!r}: letters, digits, a dot or a dash')
        sheet, text = build_sheet(Path(argv[1]).read_text(encoding='utf-8', errors='replace'), opt['--url'], ticker)
        if argv[0] == 'sheet':
            out = json.dumps(sheet, indent=1, ensure_ascii=False)
            Path(opt['--out']).write_text(out + '\n', encoding='utf-8') if '--out' in opt else print(out)
            print(f'{ticker}: {len(sheet["breakdowns"])} breakdown(s) that add up, of {[len(b["rows"]) for b in sheet["breakdowns"]]} rows', file=sys.stderr)
            return 0
        beside = Path(opt['--out-dir'], f'{ticker}.business.json')
        got = check(sheet, text, json.loads(Path(opt['--reading']).read_text(encoding='utf-8')), json.loads(beside.read_text(encoding='utf-8')) if beside.exists() else None)
        Path(opt['--out-dir'], f'{ticker}.revenue.json').write_text(json.dumps(got, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
        t = got['revenue']['total']
        shares = [f'{c[4:]} {got["at_least"][c] / t:.1%} to {v / t:.1%}' for c, v in got['at_most'].items() if v]
        print(f'{ticker}: {len(got["rows"])} rows, revenue {t:,.0f} in the year to {got["period"][1]}: {"; ".join(shares) or "no row holds a listed activity"}')
        return 0
    except KeyError as e:
        print(f'error: {e} is missing')
        return 2
    except (Refused, OSError, ValueError, AttributeError) as e:
        print('\n'.join(f'refused: {x}' for x in str(e).split('\n')))
        return 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
