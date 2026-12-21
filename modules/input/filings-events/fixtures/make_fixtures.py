#!/usr/bin/env python3
"""Writes this module's recorded offline cache: sec.json (EDGAR responses keyed by URL) and universe.json, for three invented
companies, EX-EV1, EX-EV2 and EX-EV3. Every company, CIK, accession, date and document name here is invented; no response
was fetched. Run it from anywhere: python3 make_fixtures.py (it writes beside itself, and is deterministic).

What the cache must let the selftest show:
  EX-EV1  an 8-K with Item 1.01 filed 2026-07-09 behind 45 newer filings (a poll since 07-01 reaches it), an 8-K Item 5.02
          on 2026-09-10, a 10-Q, and Form 4s (not material)
  EX-EV2  8-Ks with Item 2.05 (2026-09-08) and Item 2.06 (2026-09-30); a 5.07-only 8-K (routine)
  EX-EV3  re-registered: the ticker list names CIK 9000003, an older CIK 9000033 no longer matches; an 8-K tagged 9.01 only
          carrying an EX-99.1 release (2026-10-22, a release filed without Item 2.02); an 8.01 8-K with no EX-99 (routine)
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
TICKERS = {'0': {'cik_str': 9000001, 'ticker': 'EX-EV1', 'title': 'Example Events One Inc.'},
           '1': {'cik_str': 9000002, 'ticker': 'EX-EV2', 'title': 'Example Events Two Corp.'},
           '2': {'cik_str': 9000003, 'ticker': 'EX-EV3', 'title': 'Example Events Three Ltd.'}}


def acc(cik, n):
    return f'{cik:010d}-26-{n:06d}'


def block(cik, rows):
    """rows: (filed, hh:mm:ss, form, items, doc), any order; written newest first as EDGAR does."""
    rows = sorted(rows, key=lambda r: (r[0], r[1]), reverse=True)
    n = len(rows)
    return {'filings': {'files': [], 'recent': {
        'acceptanceDateTime': [f'{r[0]}T{r[1]}.000Z' for r in rows],
        'accessionNumber': [acc(cik, n - i) for i in range(n)],
        'filingDate': [r[0] for r in rows],
        'form': [r[2] for r in rows],
        'items': [r[3] for r in rows],
        'primaryDocument': [r[4] for r in rows]}}}


def ev1():
    rows = [('2026-07-09', '18:56:51', '8-K', '1.01,9.01', 'exev1-8k-20260709.htm'),
            ('2026-08-07', '20:05:28', '10-Q', '', 'exev1-20260630.htm'),
            ('2026-09-10', '16:30:00', '8-K', '5.02', 'exev1-8k-20260910.htm'),
            ('2026-05-04', '21:24:58', '10-Q', '', 'exev1-20260331.htm')]
    # 45 Form 4s after the 1.01 8-K: the newest 15 filings never reach it
    for i in range(45):
        day = 10 + i % 18
        month = 7 + i // 18
        rows.append((f'2026-{month:02d}-{day:02d}', f'{12 + i % 8:02d}:{i:02d}:00', '4', '', f'xslF345X05/form4-{i:02d}.xml'))
    return block(9000001, rows)


def ev2():
    return block(9000002, [('2026-09-08', '21:05:29', '8-K', '2.05', 'exev2-8k-20260908.htm'),
                           ('2026-09-30', '20:00:49', '8-K', '2.06', 'exev2-8k-20260930.htm'),
                           ('2026-06-12', '16:10:00', '8-K', '5.07', 'exev2-8k-20260612.htm'),
                           ('2026-08-05', '20:15:00', '10-Q', '', 'exev2-20260630.htm'),
                           ('2026-08-20', '13:00:00', '4', '', 'xslF345X05/form4.xml')])


EV3 = [('2026-10-22', '20:05:00', '8-K', '9.01', 'exev3-8k-20261022.htm'),
       ('2026-10-01', '13:00:00', '8-K', '8.01', 'exev3-8k-20261001.htm'),
       ('2026-08-11', '20:30:00', '10-Q', '', 'exev3-20260630.htm'),
       ('2026-07-15', '12:00:00', 'SC 13G/A', '', 'exev3-13ga.htm')]


def index_html(rows):
    cells = ''.join(f'<tr><td>{i}</td><td>{d}</td><td>{t}</td></tr>' for i, (d, t) in enumerate(rows, 1))
    return f'<html><body><table class="tableFile">{cells}</table></body></html>'


def main():
    ev3 = block(9000003, EV3)
    fx = {'https://www.sec.gov/files/company_tickers.json': TICKERS,
          'https://data.sec.gov/submissions/CIK0009000001.json': ev1(),
          'https://data.sec.gov/submissions/CIK0009000002.json': ev2(),
          'https://data.sec.gov/submissions/CIK0009000003.json': ev3}
    for cik in (9000001, 9000002, 9000003):          # every 8-K's exhibit index: only EX-EV3's 9.01 release carries an EX-99
        r = fx[f'https://data.sec.gov/submissions/CIK{cik:010d}.json']['filings']['recent']
        for i, form in enumerate(r['form']):
            if form != '8-K':
                continue
            a = r['accessionNumber'][i]
            doc = r['primaryDocument'][i]
            ex = [(doc, '8-K'), ('exev3-ex991.htm', 'EX-99.1'), ('exev3-20261022.xsd', 'EX-101.SCH')] \
                if cik == 9000003 and r['items'][i] == '9.01' else [(doc, '8-K'), (doc.replace('.htm', '-ex101.htm'), 'EX-10.1')]
            fx[f'https://www.sec.gov/Archives/edgar/data/{cik}/{a.replace("-", "")}/{a}-index.htm'] = index_html(ex)
    with open(os.path.join(HERE, 'sec.json'), 'w', encoding='utf-8') as fh:
        json.dump(fx, fh, indent=0, sort_keys=True)
        fh.write('\n')
    uni = {'about': 'the declared universe of the selftest: invented companies only',
           'universe': [{'ticker': v['ticker'], 'cik': v['cik_str']} for v in TICKERS.values()]}
    with open(os.path.join(HERE, 'universe.json'), 'w', encoding='utf-8') as fh:
        json.dump(uni, fh, indent=1)
        fh.write('\n')


if __name__ == '__main__':
    main()
