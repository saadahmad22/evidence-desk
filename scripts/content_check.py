#!/usr/bin/env python3
"""The check on company content (CONTENT.md): a finding that is stale, undated or not traceable to its quotes is refused.
Standard library and scripts/ only, no model, no network.

Usage:  content_check.py --root DIR --digests FILE.jsonl [--today YYYY-MM-DD] [--not-reached T1,T2]
        content_check.py --selftest [--mutant NAME]
          DIR holds maps/ (each <slug>.json beside its <slug>.universe.json) and findings/<set>/<company>/<as_of>.json.
          --digests      one line per registrant from scripts/edgar_listing.py digest, fetched at the time of the check:
                         it says which 10-K and 10-Q are newest. A company with no line is refused (unknown is not current).
          --not-reached  companies of the draw whose filings could not be fetched; they are passed over in the order.
Exit: 0 passes · 1 refused (each refusal printed) · 2 usage error

For the newest finding of each company under each set:
  age      refused once more than 6 months have passed since its `as_of`
  newer    refused when the registrant has a 10-K or 10-Q for a period after its `as_of`
  annual   an annual figure (revenue.*, lines.rev_*) is refused past 15 months, or when a later 10-K up to `as_of` is filed
  sheet    a balance-sheet figure older than the newest report up to `as_of` is refused
  period   `as_of` is not after today, is the period of a report in the digest line, and is the latest input's `as_of`
  notice   the reasoning carries the sentence saying it is a dated reading, not advice and not a religious ruling
  value    every input's value is the sum of the figures its quote gives (percentages and years are not figures); for
           non_liquid and liabilities.total it may be the largest less the others, the largest being total_assets for
           non_liquid; in units, thousands or millions, and one of the three for all figures of one filing (shares and price
           apart)
  caption  the scale is the filing's own: the map holds, as a quoted fact of the company at the same URL, the caption that
           says it ("(in thousands)", "(in millions, except per share data)"); no caption, or two that disagree, is refused.
           `shares` follow what that caption says of shares. A scale word after a figure ("$ 500 million") is that figure's.
  A quote's figures are read as printed: "(100)" is negative; of figures with no words between them (the columns of one
  row) only the first counts; a note number ("Note 7") is not a figure; a figure with no words before it is not read.
  Not seen: a quote that cuts an earlier column out with "..." (the check reads quotes, never the table).
And for each map:
  order    the companies with facts are the first of `build_universe.py pick`, none passed over (but --not-reached)
  unread   every company with facts has a finding
  cut      the map says how many of the listed registrants were checked, as its universe records it
"""
import argparse, calendar, datetime as dt, json, re, shutil, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from build_universe import pick  # noqa: E402
from write_content import NOTICE, cut_note  # noqa: E402
from finding_check import balance_sheet  # noqa: E402

MUTANT = ''
MUTANTS = ('age', 'newer', 'annual', 'notice', 'value', 'any-figure', 'scale', 'order', 'unread', 'cut', 'caption', 'sign',
           'columns', 'note-number', 'share-scale', 'sheet', 'period', 'old-annual')
PERIODIC = ('10-K', '10-KT', '10-Q')
NUMBER = re.compile(r'(?<![\w.])\d[\d,]*(?:\.\d+)?(?![\w])|(?<=\$)\s*[—–](?!\w)|(?<=\s)[—–](?=\s+\$)')
SCALE = {'thousand': 1000, 'million': 1000000, 'billion': 1000000000}
ANY_SCALE = (1, 1000, 1000000)
# a filing's caption, as a map fact quotes it: "(In millions, except per share data)", "($ in millions)", "Dollars in thousands"
CAPTION = re.compile(r'^\W*(?:(?:unaudited|amounts?|dollars?|u\.s\.|tables?|are)\W+){0,3}in\s+(thousand|million|billion)s\b', re.I)


def later(day, months):
    d = dt.date.fromisoformat(day)
    y, m = divmod(d.month - 1 + months, 12)
    y, m = d.year + y, m + 1
    return dt.date(y, m, min(d.day, calendar.monthrange(y, m)[1])).isoformat()


def figures(quote):
    """[(number, its own scale or None)]: the money or count figures a quote gives. A percentage, a bare year and a note
    number are labels; of figures with no words between them (columns of one row) only the first is read."""
    out, end = [], 0
    for m in NUMBER.finditer(quote):
        n, before, after = m.group().strip(), quote[:m.start()], quote[m.end():]
        if after.lstrip().startswith('%') or re.fullmatch(r'(19|20)\d\d', n):
            continue
        if re.search(r'\bnotes?\s*$', before, re.I) and re.fullmatch(r'\d\d?', n) and MUTANT != 'note-number':
            continue
        labelled = re.search(r'[^\W\d_]', re.sub(r'\b(thousand|million|billion)s?\b', ' ', quote[end:m.start()], flags=re.I))
        end = m.end()
        if not labelled and MUTANT != 'columns':
            continue
        v = 0.0 if n in '—–' else float(n.rstrip(',').replace(',', ''))
        if MUTANT != 'sign' and (re.search(r'\(\s*\$?\s*$', before) and re.match(r'\s*\)', after)
                                 or re.search(r'(^|\s)[-−]\s?\$?\s*$', before)):
            v = -v
        word = re.match(r'\s*\)?\s*(thousand|million|billion)s?\b', after, re.I)
        out.append((v, SCALE[word.group(1).lower()] if word else None))
    return out


def scales(field, value, quote, allowed=ANY_SCALE):
    """the scales, among those allowed, at which the quote's figures give the value"""
    out = set()
    for s in allowed:
        ns = [n * (own or s) for n, own in figures(quote)]
        if not ns:
            return set()
        cands = [sum(ns)]
        if field in ('non_liquid', 'liabilities.total') and len(ns) > 1:
            cands.append(2 * max(ns) - sum(ns))
        if MUTANT == 'any-figure':
            cands += ns
        if any(abs(c - value) < 0.5 for c in cands):
            out.add(s)
    return out


def share_scale(caption):
    """what a caption says of share counts: a scale, or None when it says nothing of its own (the money scale holds)"""
    c = re.sub(r'\bper[- ](common )?share( and per[- ]unit)?\b', ' ', caption.lower())
    said = re.search(r'\bshares?\b[^();]*?\b(?:in|are)\s+(thousand|million|billion)s\b', c)
    if said:
        return SCALE[said.group(1)]
    return 1 if re.search(r'\bexcept\b[^)]*\bshares?\b', c) else None


def captions(maps):
    """{(company, filing URL): [caption quotes]} from the maps' own facts"""
    out = {}
    for _, m in maps:
        for c in m['companies']:
            for f in c.get('facts') or []:
                if CAPTION.match(str(f.get('quote', ''))):
                    out.setdefault((c['ticker'], f['url']), []).append(f['quote'])
    return out


def allowed_scales(field, quote, caps):
    """the scales one input may be read at; empty = the filing's caption is missing or two disagree"""
    if field == 'price' or field.startswith('mcap.'):        # not from a financial statement: in units, or as the quote says
        return {1}
    money = {SCALE[CAPTION.match(c).group(1).lower()] for c in caps}
    if MUTANT == 'scale':
        return set(ANY_SCALE)
    if len(money) != 1:
        return set(ANY_SCALE) if MUTANT == 'caption' and not money else set()
    if field != 'shares' or MUTANT == 'share-scale':
        return money
    own = {share_scale(c) for c in caps} - {None}
    out = money if not own else own if len(own) == 1 else set()
    if re.search(r'\boutstanding\b', quote, re.I) and any(n >= 1000000 for n, _ in figures(quote)):
        out = out | {1}                                      # a cover-page count is written out in full
    return out


def newest_findings(root):
    """{(set, company): (path, finding)}: the newest as_of each"""
    out = {}
    for p in sorted((root / 'findings').glob('*/*/*.json')):
        f = json.loads(p.read_text(encoding='utf-8'))
        k = (f['set'], f['company'])
        if k not in out or f['as_of'] > out[k][1]['as_of']:
            out[k] = (p, f)
    return out


def check(root, digests, today, not_reached=()):
    root = Path(root)
    bad = []
    maps = []
    for p in sorted((root / 'maps').glob('*.json')):
        j = json.loads(p.read_text(encoding='utf-8'))
        if j.get('schema') == 'DomainMap/1':
            maps.append((p, j))
    finds = newest_findings(root)
    if not maps or not finds:
        return ['nothing read: a map and at least one finding are needed (unknown is not current)']
    by_cik = {d['cik']: d for d in digests}
    ciks, said_in = {}, captions(maps)
    for p, m in maps:
        up = p.with_suffix('.universe.json')
        if not up.exists():
            bad.append(f'order {p.name}: no {up.name} beside the map, so the draw cannot be recomputed')
            continue
        u = json.loads(up.read_text(encoding='utf-8'))
        sel = m['registrant_list']['selection']
        cut = u.get('cut')
        said = cut and any(s['url'] == cut['url'] and cut_note(cut) in s['name'] for s in m['registrant_list']['sources'])
        if not said and MUTANT != 'cut':
            bad.append(f'cut {p.name}: the map does not say how many of the listed registrants were checked')
        order = [t for t in pick(u, sel['field'], sel['in']) if t not in set(not_reached)]
        read = {c['ticker'] for c in m['companies'] if c.get('facts')}
        ciks.update({c['ticker']: c['cik'] for c in m['companies']})
        if read != set(order[:len(read)]) and MUTANT != 'order':
            bad.append(f'order {p.name}: facts on {", ".join(sorted(read - set(order[:len(read)])))}; the next in the draw '
                       f'are {", ".join(t for t in order[:len(read)] if t not in read)}')
        have = {c for _, c in finds}
        for t in sorted(read - have):
            if MUTANT != 'unread':
                bad.append(f'unread {p.name}: {t} has facts and no finding')
    for (sid, t), (p, f) in sorted(finds.items()):
        who = f'{t} under {sid} ({f["as_of"]})'
        if t not in ciks:
            bad.append(f'order {who}: in no map')
            continue
        if today > later(f['as_of'], 6) and MUTANT != 'age':
            bad.append(f'age {who}: more than 6 months old on {today}')
        d = by_cik.get(ciks[t])
        newer = sorted({v['report'] for k, v in (d or {}).get('last', {}).items() if k in PERIODIC and v['report'] > f['as_of']})
        if d is None:
            bad.append(f'newer {who}: no digest line for CIK {ciks[t]}, so the newest report is not known')
        elif newer and MUTANT != 'newer':
            bad.append(f'newer {who}: a report for the period to {newer[-1]} is filed')
        filed = {k: v['report'] for k, v in (d or {}).get('last', {}).items()}
        known = [v for v in filed.values() if v <= f['as_of']]
        newest = max(known) if known else ''
        ten_k = max([v for k, v in filed.items() if k in ('10-K', '10-KT') and v <= f['as_of']], default='')
        latest = max((i['as_of'] for x in f['tests'] for i in x.get('inputs') or []), default='')
        if d is not None and not newer and MUTANT != 'period':
            if f['as_of'] > today or f['as_of'] not in filed.values() or f['as_of'] != latest:
                bad.append(f'period {who}: its as_of must be a filed report\'s period (the digest has {", ".join(sorted(filed.values())) or "none"}), '
                           f'not after {today}, and the latest input\'s ({latest or "none"})')
        if NOTICE.format(as_of=f['as_of']) not in f['reasoning'] and MUTANT != 'notice':
            bad.append(f'notice {who}: the reasoning lacks the dated-reading sentence')
        seen = set()
        inputs = [i for x in f['tests'] for i in x.get('inputs') or []]
        total = {i['value'] for i in inputs if i['field'] == 'total_assets'}
        for i in inputs:
            key = (i['field'], i['value'], i['url'], i['quote'], i['as_of'])
            if key in seen:
                continue
            seen.add(key)
            if i['field'].startswith(('revenue.', 'lines.rev_')) and today > later(i['as_of'], 15) and MUTANT != 'annual':
                bad.append(f'annual {who}: {i["field"]} is for the year to {i["as_of"]}, over 15 months old')
            elif i['field'].startswith(('revenue.', 'lines.rev_')) and i['as_of'] < ten_k and MUTANT != 'old-annual':
                bad.append(f'annual {who}: {i["field"]} is for the period to {i["as_of"]} and the 10-K to {ten_k} is filed')
            if balance_sheet(i['field']) and i['as_of'] < newest and MUTANT != 'sheet':
                bad.append(f'sheet {who}: {i["field"]} is from {i["as_of"]} and the report to {newest} is filed')
            allowed = allowed_scales(i['field'], i['quote'], said_in.get((t, i['url']), []))
            if not allowed:
                if MUTANT != 'value':
                    bad.append(f'caption {who}: {i["field"]}: the map holds no one caption (in thousands, in millions) quoted '
                               f'from {i["url"]}')
                continue
            fit = scales(i['field'], i['value'], i['quote'], allowed)
            if i['field'] == 'non_liquid' and len(figures(i['quote'])) > 1 and MUTANT != 'any-figure':
                fit = {s for s in fit if max(n * (own or s) for n, own in figures(i['quote'])) in total}
            if not fit and MUTANT != 'value':
                bad.append(f'value {who}: {i["field"]} = {i["value"]} is not the figure, or the sum of the figures, of its quote '
                           'at the scale the filing states')
    return bad


def selftest():
    from write_content import FX, write
    batch = json.loads((FX / 'batch.json').read_text(encoding='utf-8'))
    universe = json.loads((FX / 'universe.json').read_text(encoding='utf-8'))
    cik = {c['ticker']: c['cik'] for c in universe['companies']}
    digests = [{'cik': cik[t], 'last': {'10-K': {'report': '2098-12-31'}, '10-Q': {'report': '2099-03-31'}}}
               for t in batch['companies']]
    a = sorted(batch['companies'])[0]
    ok = n = 0
    with tempfile.TemporaryDirectory() as td:
        good = Path(td) / 'good'
        write(batch, universe, good)

        def case(label, rule, edit=None, today='2099-05-01', dg=digests, skip=()):
            nonlocal ok, n
            root = Path(td) / f'case{n}'
            shutil.copytree(good, root)
            if edit:
                edit(root)
            got = check(root, dg, today, skip)
            hit = not got if rule is None else any(g.startswith(rule + ' ') for g in got)
            n += 1; ok += hit
            print(f"  {'ok ' if hit else 'BAD'} {label}" + ('' if hit else f': got {got[:2]}'))

        def finding(fn, t=a):
            def edit(root):
                p = next((root / 'findings').glob(f'*/{t}/*.json'))
                f = json.loads(p.read_text(encoding='utf-8')); fn(f); p.write_text(json.dumps(f), encoding='utf-8')
            return edit

        case('the fixture content passes', None)
        case('a finding over 6 months old', 'age', today='2099-10-01')
        case('a finding at 6 months passes', None, today='2099-09-30')
        case('a newer 10-Q is filed', 'newer', dg=[dict(d, last={'10-Q': {'report': '2099-06-30'}}) for d in digests])
        case('no digest line for a company', 'newer', dg=digests[1:])
        case('an annual figure over 15 months old', 'annual', today='2100-04-01')
        def dated(field, day):
            return finding(lambda f: [i.update(as_of=day) for t in f['tests'] for i in t['inputs'] if i['field'] == field])
        case('a balance-sheet figure from a superseded report', 'sheet', dated('lines.bonds', '2096-12-31'))
        case('an annual figure older than the newest 10-K', 'annual', dated('revenue.total', '2098-03-31'))

        def as_of(day):
            return finding(lambda f: f.update(as_of=day, reasoning=f['reasoning'].replace(f['as_of'], day)))
        case('an as_of no report is filed for', 'period', as_of('2099-06-30'), today='2099-08-01')
        case('an as_of after today', 'period', today='2099-03-01')
        case('the dated-reading sentence removed', 'notice',
             finding(lambda f: f.update(reasoning=f['reasoning'].split('This is a dated')[0])))
        case('a value its quote does not give', 'value',
             finding(lambda f: [i.update(value=i['value'] + 1000000) for t in f['tests'] for i in t['inputs']
                                if i['field'] == 'non_liquid']))

        def quoted(field, value, quote):
            return finding(lambda f: [i.update(value=value, quote=quote) for t in f['tests'] for i in t['inputs']
                                      if i['field'] == field])
        case('a revenue a thousandfold too large', 'value', quoted('revenue.total', 4000000000000, 'Total revenue $ 4,000'))
        case('a revenue at another scale than the filing\'s other figures', 'value',
             quoted('revenue.total', 4000000, 'Total revenue $ 4,000'))
        def every(k):
            return finding(lambda f: [i.update(value=i['value'] * k) for t in f['tests'] for i in t['inputs']])
        case('every figure of the filings a thousandfold too large', 'value', every(1000))
        case('every figure of the filings a thousandfold too small', 'value', every(0.001))

        def recaption(quote):
            def edit(root):
                p = root / 'maps' / f"{batch['slug']}.json"
                m = json.loads(p.read_text(encoding='utf-8'))
                for c in m['companies']:
                    if c.get('facts'):
                        c['facts'] = [f for f in c['facts'] if not CAPTION.match(f['quote'])] + \
                            [dict(f, quote=q) for f in c['facts'] if CAPTION.match(f['quote']) for q in quote]
                p.write_text(json.dumps(m), encoding='utf-8')
            return edit
        case('no caption quoted from the filing', 'caption', recaption([]))
        case('two captions of one filing disagree', 'caption', recaption(['(in millions)', '(in thousands)']))
        case('a caption of another scale than the values', 'value', recaption(['(in thousands)']))

        def both(*edits):
            def edit(root):
                for e in edits:
                    e(root)
            return edit

        def shares(value, quote='Common shares outstanding 512'):
            return finding(lambda f: f['tests'][0]['inputs'].append(dict(
                next(i for t in f['tests'] for i in t['inputs'] if i['field'] == 'total_assets'),
                field='shares', value=value, quote=quote)))
        case('shares at the caption\'s scale', None, shares(512000000))
        case('shares a thousandfold too large', 'value', shares(512000000000))
        case('shares read in units under a caption in millions', 'value', shares(512))
        for cap, v in (('(in millions, except share data)', 512), ('(in millions, except share and per share amounts)', 512),
                       ('(In millions, except per share data)', 512000000),
                       ('(in millions, except shares, which are in thousands)', 512000)):
            case(f'shares under "{cap}"', None, both(recaption([cap]), shares(v)))
        case('shares at the money scale under a caption excepting them', 'value',
             both(recaption(['(in millions, except share data)']), shares(512000000)))
        case('a cover-page count written out in full', None, shares(512345678, 'shares of common stock outstanding 512,345,678'))

        less = 'Long-term debt $ 600 Less: unamortized discount (100)'
        case('a deduction in parentheses subtracted', None, quoted('lines.bonds', 500000000, less))
        case('a deduction in parentheses added', 'value', quoted('lines.bonds', 700000000, less))
        two = 'Total revenue $ 4,000 $ 3,500'
        case('the first of two period columns', None, quoted('revenue.total', 4000000000, two))
        case('the second of two period columns', 'value', quoted('revenue.total', 3500000000, two))
        case('two period columns added', 'value', quoted('revenue.total', 7500000000, two))
        case('a second column after a dash', 'value', quoted('revenue.total', 3500000000, 'Total revenue $ — $ 3,500'))
        case('a figure with no words before it', 'value', quoted('lines.bonds', 600000000, '$ 600'))
        case('a note number is not a figure', None, quoted('lines.bonds', 600000000, 'Note 1 Long-term debt $ 600'))
        case('a note number added', 'value', quoted('lines.bonds', 601000000, 'Note 1 Long-term debt $ 600'))
        case('a scale word after the figure is that figure\'s', None,
             quoted('lines.bonds', 600000000, 'notes of $ 600 million in the aggregate'))
        case('a bond line quoted and left out of the sum', 'value',
             quoted('lines.bonds', 600000000, 'Current portion of long-term debt 100 ... Long-term debt $ 600'))
        case('a hybrid amount read from a per-share figure', 'value',
             quoted('lines.bonds', 1000000000,
                    'a liquidation preference of $ 1,000 per share, or $ 500 million in the aggregate'))
        case('years and percentages in a quote are not figures', None,
             quoted('lines.bonds', 600000000, '0.50 % Notes due 2029 600'))

        def unsaid(root):
            p = root / 'maps' / f"{batch['slug']}.json"
            m = json.loads(p.read_text(encoding='utf-8'))
            for s in m['registrant_list']['sources']:
                s['name'] = s['name'].split(';')[0]
            p.write_text(json.dumps(m), encoding='utf-8')
        case('the map no longer says how many were checked', 'cut', unsaid)

        def extra(root):
            p = root / 'maps' / f"{batch['slug']}.json"
            m = json.loads(p.read_text(encoding='utf-8'))
            next(c for c in m['companies'] if c['ticker'] not in batch['companies'])['facts'] = [{'fact': 'x'}]
            p.write_text(json.dumps(m), encoding='utf-8')
        case('facts on a company with no finding', 'unread', extra)

        def skip_first(root):
            order = pick(universe, 'sic', batch['selection']['in'])
            p = root / 'maps' / f"{batch['slug']}.json"
            m = json.loads(p.read_text(encoding='utf-8'))
            rows = {c['ticker']: c for c in m['companies']}
            rows[order[2]]['facts'], rows[order[0]]['facts'] = rows[order[0]]['facts'], []
            p.write_text(json.dumps(m), encoding='utf-8')
        case('a company of the draw passed over', 'order', skip_first)
        first = pick(universe, 'sic', batch['selection']['in'])[0]

        got = check(good, digests, '2099-05-01', ['EX-NONE'])
        n += 1; ok += got == []
        print(f"  {'ok ' if got == [] else 'BAD'} a name not reached that is not in the draw changes nothing")
        root = Path(td) / 'skipped'
        shutil.copytree(good, root); skip_first(root)
        got = check(root, digests + [{'cik': c, 'last': {}} for c in cik.values()], '2099-05-01', [first])
        hit = not any(g.startswith('order ') and 'the next in the draw' in g for g in got)
        n += 1; ok += hit
        print(f"  {'ok ' if hit else 'BAD'} a company recorded as not reached is passed over")
        empty = Path(td) / 'empty'; empty.mkdir()
        hit = bool(check(empty, digests, '2099-05-01'))
        n += 1; ok += hit
        print(f"  {'ok ' if hit else 'BAD'} an empty folder is refused")
    print(f"selftest {'OK' if ok == n else 'FAIL'}: {ok}/{n}")
    return 0 if ok == n else 1


def main(argv):
    global MUTANT
    if argv[:1] == ['--selftest']:
        if argv[1:2] == ['--mutant']:
            if argv[2:3] == [] or argv[2] not in MUTANTS:
                print(f'mutants: {", ".join(MUTANTS)}'); return 2
            MUTANT = argv[2]
        return selftest()
    ap = argparse.ArgumentParser(prog='content_check.py')
    ap.add_argument('--root', required=True); ap.add_argument('--digests', required=True)
    ap.add_argument('--today', default=dt.date.today().isoformat()); ap.add_argument('--not-reached', default='')
    a = ap.parse_args(argv)
    dg = [json.loads(l) for l in Path(a.digests).read_text(encoding='utf-8').splitlines() if l.strip()]
    bad = check(a.root, dg, a.today, [t for t in a.not_reached.split(',') if t])
    for b in bad:
        print(f'REFUSED {b}')
    if not bad:
        print(f'PASSES {len(newest_findings(Path(a.root)))} findings as of {a.today}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
