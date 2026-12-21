#!/usr/bin/env python3
"""make_fixtures.py: writes the activity lens's offline caches, every company, filing, page and number in them invented.

Each cache is {url: {fetched_at, http_status, body, error}}, the shape a `--record DIR` run saves, so the test replays
responses in the sites' own markup (the parts the lens reads) without any real company in them:
  ex-co1.json  EX-CO1, NORTHERN EXAMPLAR CORP /DE/: a 10-K and two 10-Qs; no result on either database under either name
               form; EDGAR hits for "military" (one sentence), "defense" (three documents, one an exhibit) and "interest
               income" matched only across a comma.
  ex-co2.json  EX-CO2, ZORVEX SYSTEMS LTD (with --name Zorvex): 44 Who Profits results over three pages, one of them the
               listing, one a profile that merely mentions it; one AFSC hit on the divestment shortlist; a 20-F filer, so
               EDGAR has no 10-K to search.
  ex-co3.json  EX-CO3, EXAMPLARIA COM INC (run with --no-snippets): Who Profits answers 0 for "Examplaria Com" and for the
               SEC title, 25 for "Examplaria" and 1 for "Examplaria.com", both holding the listing.
  universe.json  the declared universe of the three.

    python3 modules/criteria/activity-lens/fixtures/make_fixtures.py      rewrites the four files beside this one
"""
import json, os, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'src'))
import activity_lens as al                                           # noqa: E402

TODAY = '2026-10-24'
AT = '2026-10-24T00:00:00Z'
WPC = 'https://www.whoprofits.org/companies/company'


def ok(body):
    return {'fetched_at': AT, 'http_status': 200, 'body': body, 'error': None}


# ------------------------------------------------------------------------------------------------------ the two databases
def wp_row(i, nm, cid, slug, traded='Private', hq='Exampleland', cats=('Example Category A',)):
    c = ' | '.join(f"<a href='https://www.whoprofits.org//companies/find?Category={k + 1}&Type=Table'>{x}</a>"
                   for k, x in enumerate(cats))
    return f'''<tr>
  <td>{i}</td>
  <td><a style="font-family: 'Mono';" href="{WPC}/{cid}?{slug}">{nm}<br> <span>{nm.upper()}</span> </a></td>
  <td><a href='https://www.whoprofits.org//companies/find?Traded=3&Type=Table'>{traded}</a>  </td>
  <td><a href='https://www.whoprofits.org//companies/find?Headquarter=6&Type=Table'>{hq}</a>  </td>
  <td><p class="p-sm">{c} | </p></td>
</tr>
'''


def wp_page(name, total, rows):
    return ('<html><body>\n<h5 class="h5-xl search-results-number">' + str(total) + '</h5>\n'
            f'<h5 class="h5-xl search-results-title">Search Results: {name}</h5>\n'
            '<table class="table search-tbl"><thead>\n<tr><th></th><th>Company Name</th><th>Traded In</th>'
            '<th>Main Headquarters</th><th>Involvement</th></tr></thead><tbody>\n' + ''.join(rows)
            + '</tbody></table>\n</body></html>\n')


def wp_search(cache, name, rows):
    """rows: [(name, id, slug, traded, hq)], paged 20 to a page as the site serves them."""
    url = al.WP + urllib.parse.urlencode({'Text': name})
    pages = [rows[i:i + 20] for i in range(0, len(rows), 20)] or [[]]
    for p, chunk in enumerate(pages, 1):
        html_rows = [wp_row((p - 1) * 20 + k + 1, *r) for k, r in enumerate(chunk)]
        cache[url if p == 1 else f'{url}&page={p}'] = ok(wp_page(name, len(rows), html_rows))


def mentions(n, start=1):
    return [(f'Example Mention {k:02d} Ltd', 9100 + k, f'example-mention-{k:02d}', 'Private', 'Exampleland')
            for k in range(start, start + n)]


def afsc_none(name):
    return ('<html><body>\n<div class="view view-afsc-company-search view-id-afsc_company_search">\n'
            '<div class="view-empty">\n<div class="no-result-text">Sorry, we could not find any results matching "'
            f'<em class="placeholder">{name}</em>".<br /><br />Search tips:<br /><ul><li>Check the spelling.</li></ul>'
            '</div>\n</div>\n</div>\n</body></html>\n')


def afsc_hits(hits, shortlist=()):
    short = ''.join(f'<li class="item"><a href="{u}">{n}</a></li>' for u, n in shortlist)
    rows = ''.join(f'''<div class="views-row"><div class="col1">
  <div class="views-field views-field-title"><span class="field-content">
    <a href="{u}" hreflang="en">{n}</a>  <a href="/divest" class="is-term-61">How to Divest</a>  </span></div>    <div class="views-field views-field-field-company-headquarters"><span class="views-label">company headquarters: </span><span class="field-content">
    {hq}  </span></div>  </div><div class="col3">
  <div class="views-field views-field-field-company-issues"><span class="views-label">company issues: </span><span class="field-content">
    <ul class="tag-icons"></ul>  </span></div>  </div><div class="col2">
  <div class="views-field views-field-field-company-summary"><span class="views-label">company summary: </span><span class="field-content">
    <p>{summ}</p>
  </span></div>  </div></div>
''' for u, n, hq, summ in hits)
    head = f'Displaying {len(hits)} match{"es" if len(hits) != 1 else ""} found.'
    if short:
        head += ('<div class="divestment-wrapper"><span class="text">Including the following company on the divestment '
                 f'shortlist:</span><ul class="divestment-listing">{short}</ul></div>')
    return ('<html><body>\n<div class="view view-afsc-company-search view-id-afsc_company_search">\n'
            f'<div class="view-header">\n{head}\n</div>\n<div class="view-content">\n{rows}</div>\n</div>\n</body></html>\n')


def afsc_search(cache, name, body):
    cache[al.AFSC + urllib.parse.urlencode({'key': name})] = ok(body)


# ------------------------------------------------------------------------------------------------------------- EDGAR
def submissions(cache, cik, name, ticker, rows):
    """rows: [(form, filing_date, accession, report_date, primary_document)], newest first."""
    rc = {'accessionNumber': [r[2] for r in rows], 'filingDate': [r[1] for r in rows], 'reportDate': [r[3] for r in rows],
          'form': [r[0] for r in rows], 'primaryDocument': [r[4] for r in rows]}
    cache[f'https://data.sec.gov/submissions/CIK{cik:010d}.json'] = ok(json.dumps(
        {'cik': f'{cik:010d}', 'name': name, 'tickers': [ticker], 'filings': {'recent': rc}}))


def efts_answer(hits):
    return json.dumps({'hits': {'total': {'value': len(hits), 'relation': 'eq'}, 'hits': [
        {'_id': f'{acc}:{doc}', '_source': {'adsh': acc, 'form': form, 'file_type': ftype, 'file_description': desc,
                                            'file_date': fdate, 'period_ending': per}}
        for acc, doc, form, ftype, desc, fdate, per in hits]}})


def efts_all(cache, cik, start, hits_by_term):
    for q in [al.PROBE] + [t for t, _ in al.TERMS]:
        cache[al.efts_url(q, cik, start, TODAY)] = ok(efts_answer(hits_by_term.get(q, [])))


def doc(cache, cik, acc, name, paras):
    body = '<html><body>\n' + '\n'.join(
        f'<div><span style="font-family:serif">{p}</span></div>' for p in paras) + '\n</body></html>\n'
    cache[f'{al.ARCHIVES}/{cik}/{acc.replace("-", "")}/{name}'] = ok(body)


# ----------------------------------------------------------------------------------------------------------- the three
def ex_co1():
    cik, c = 9990001, {}
    k, q1, q2 = '0009990001-26-000004', '0009990001-26-000008', '0009990001-26-000012'
    submissions(c, cik, 'NORTHERN EXAMPLAR CORP /DE/', 'EX-CO1', [
        ('4', '2026-09-28', '0009990001-26-000014', '2026-09-25', 'xslF345X06/form4.xml'),
        ('8-K', '2026-08-03', '0009990001-26-000013', '2026-08-01', 'exa-8k.htm'),
        ('10-Q', '2026-07-30', q2, '2026-06-30', 'exa-20260630.htm'),
        ('11-K', '2026-06-18', '0009990001-26-000010', '2025-12-31', 'exa-11k.htm'),
        ('10-Q', '2026-04-29', q1, '2026-03-31', 'exa-20260331.htm'),
        ('10-K', '2026-02-25', k, '2025-12-31', 'exa-20251231.htm'),
        ('10-Q', '2025-10-30', '0009990001-25-000020', '2025-09-30', 'exa-20250930.htm')])
    K = (k, 'exa-20251231.htm', '10-K', '10-K', 'ANNUAL REPORT', '2026-02-25', '2025-12-31')
    KX = (k, 'exa-insidertradingpolicy.htm', '10-K', 'EX-19', 'INSIDER TRADING POLICY', '2026-02-25', '2025-12-31')
    Q2 = (q2, 'exa-20260630.htm', '10-Q', '10-Q', '10-Q', '2026-07-30', '2026-06-30')
    Q1 = (q1, 'exa-20260331.htm', '10-Q', '10-Q', '10-Q', '2026-04-29', '2026-03-31')
    efts_all(c, cik, '2026-02-25', {al.PROBE: [Q2, Q1, K], 'military': [K], 'defense': [KX, Q2, K],
                                    'interest income': [K]})
    doc(c, cik, k, 'exa-20251231.htm', [
        'Northern Examplar Corp makes example street-cleaning vehicles for municipalities.',
        'Our products serve municipal fleets, campuses, military facilities, and industrial sites across Exampleland.',
        'We sell to municipal, industrial and <b>defense</b> customers through example dealers.',
        'We sell to municipal, industrial and <b>defense</b> customers through example dealers.',
        'Adjusted EBITDA is earnings before interest, income taxes, depreciation and amortization of $<ix:nonFraction '
        'name="ex:Ebitda">41.7</ix:nonFraction> million.'])
    doc(c, cik, k, 'exa-insidertradingpolicy.htm', [
        'An insider may not rely on a plan as a defense to a claim of trading on material non-public information.'])
    doc(c, cik, q2, 'exa-20260630.htm', [
        'On July 1, 2026, the Company acquired Example Lighting, a maker of portable lighting for industrial processing, '
        'petrochemical, and aerospace and defense industries, for $9.4 million.'])
    for n in ('Northern Examplar', 'NORTHERN EXAMPLAR CORP'):
        wp_search(c, n, [])
        afsc_search(c, n, afsc_none(n))
    return c


ZV = f'{WPC}/9002?zorvex-systems'


def ex_co2():
    cik, c = 9990002, {}
    submissions(c, cik, 'ZORVEX SYSTEMS LTD', 'EX-CO2', [
        ('6-K', '2026-09-30', '0009990002-26-000031', '', 'exb-6k.htm'),
        ('20-F', '2026-03-28', '0009990002-26-000010', '2025-12-31', 'exb-20f.htm'),
        ('6-K', '2026-03-01', '0009990002-26-000008', '', 'exb-6k0301.htm')])
    listing = ('Zorvex Systems', 9002, 'zorvex-systems', 'EX-EXCH', 'Exampleland')
    ford = ('Quillfen Motor Company', 9050, 'quillfen-motor-company', 'EX-EXCH', 'Otherland')
    rows = mentions(2) + [ford] + mentions(1, 3) + [listing] + mentions(39, 4)
    assert len(rows) == 44
    wp_search(c, 'Zorvex', rows)
    wp_search(c, 'Zorvex Systems', [listing] + mentions(20, 50))
    wp_search(c, 'ZORVEX SYSTEMS LTD', [listing])
    hit = ('/company/zorvex-systems', '<strong>Zorvex</strong> Systems Ltd', 'Exampleland',
           'Exampleland’s largest example-weapons maker. Its systems are sold to example armed forces.')
    for n in ('Zorvex', 'Zorvex Systems', 'ZORVEX SYSTEMS LTD'):
        afsc_search(c, n, afsc_hits([hit], [('/company/zorvex-systems', 'Zorvex Systems Ltd')]))
    return c


EXL = f'{WPC}/9003?examplaria'


def ex_co3():
    cik, c = 9990003, {}
    k, q = '0009990003-26-000004', '0009990003-26-000009'
    submissions(c, cik, 'EXAMPLARIA COM INC', 'EX-CO3', [
        ('10-Q', '2026-07-31', q, '2026-06-30', 'exc-20260630.htm'),
        ('10-K', '2026-02-06', k, '2025-12-31', 'exc-20251231.htm')])
    K = (k, 'exc-20251231.htm', '10-K', '10-K', 'ANNUAL REPORT', '2026-02-06', '2025-12-31')
    Q = (q, 'exc-20260630.htm', '10-Q', '10-Q', '10-Q', '2026-07-31', '2026-06-30')
    efts_all(c, cik, '2026-02-06', {al.PROBE: [Q, K], 'alcohol': [K], 'interest income': [Q, K]})
    wp_search(c, 'Examplaria', mentions(7) + [('Examplaria', 9003, 'examplaria', 'EX-EXCH', 'Exampleland')] + mentions(17, 8))
    wp_search(c, 'Examplaria Com', [])
    wp_search(c, 'Examplaria.com', [('Examplaria.com', 9003, 'examplaria', 'EX-EXCH', 'Exampleland')])
    wp_search(c, 'EXAMPLARIA COM INC', [])
    for n in ('Examplaria', 'Examplaria Com', 'Examplaria.com', 'EXAMPLARIA COM INC'):
        afsc_search(c, n, afsc_none(n))
    return c


UNIVERSE = {'about': 'The declared universe of the activity lens\'s tests: three invented instruments (EX- names, invented '
                     'CIKs above any SEC has issued).',
            'universe': [{'ticker': 'EX-CO1', 'cik': 9990001, 'sec_title': 'NORTHERN EXAMPLAR CORP /DE/', 'names': []},
                         {'ticker': 'EX-CO2', 'cik': 9990002, 'sec_title': 'ZORVEX SYSTEMS LTD', 'names': ['Zorvex']},
                         {'ticker': 'EX-CO3', 'cik': 9990003, 'sec_title': 'EXAMPLARIA COM INC', 'names': []}]}


def main():
    for name, fn in (('ex-co1', ex_co1), ('ex-co2', ex_co2), ('ex-co3', ex_co3)):
        p = os.path.join(HERE, f'{name}.json')
        with open(p, 'w', encoding='utf-8') as fh:
            json.dump(fn(), fh, ensure_ascii=False, indent=0, sort_keys=True)
            fh.write('\n')
        print(p, os.path.getsize(p), 'bytes')
    with open(os.path.join(HERE, 'universe.json'), 'w', encoding='utf-8') as fh:
        json.dump(UNIVERSE, fh, indent=1)
        fh.write('\n')


if __name__ == '__main__':
    main()
