#!/usr/bin/env python3
"""Writes this module's recorded offline cache, cache/, for one invented company, EX-FF1 (CIK 9000101): its submissions
(a recent block and one older page), each periodic filing's index.json, and each filing's XBRL instance. Every company,
CIK, accession, date and number here is invented; nothing was fetched. Each file is named as the module names a cached URL.
Run it from anywhere: python3 make_fixtures.py (deterministic; it rewrites cache/).

What the cache must let the selftest show:
  - an older submissions page is read (the FY2024 10-K is only there);
  - consolidated facts (no dimension) and one segment's facts (SegAlpha, alone or with ConsolidationItemsAxis =
    OperatingSegmentsMember) are kept; a segment fact crossed with a product axis is dropped;
  - the Q1-2025 segment gross profit is filed twice (16.40M in the Q1-2025 10-Q, recast to 15.52M in the Q1-2026 10-Q's
    prior-year column), and both versions are kept;
  - instant (balance-sheet) facts are dropped unless --instant; a non-numeric fact and a fact with no context are skipped;
  - an 8-K and a 10-Q filed before --since are not read; no Q4 is derived (the 10-K's year stays a year).
"""
import json, os, re, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, 'cache')
CIK = 9000101
NS = 'http://exff1.example/20260331'


def key(url):
    return re.sub(r'[^A-Za-z0-9._-]', '_', url)[-180:]


def put(url, body):
    with open(os.path.join(CACHE, key(url)), 'w', encoding='utf-8') as fh:
        fh.write(body if isinstance(body, str) else json.dumps(body, indent=0))


# (form, accession, filed, report date, instance name, contexts, facts)
SEG = ('us-gaap:StatementBusinessSegmentsAxis', 'exff1:SegAlphaMember')
OPSEG = ('srt:ConsolidationItemsAxis', 'us-gaap:OperatingSegmentsMember')
PROD = ('srt:ProductOrServiceAxis', 'exff1:PipeMember')


def filing(prefix, contexts, facts):
    """contexts: {id: (start|None, end|instant, [(axis, member)])}; facts: [(concept, ctx id, text)]."""
    c = []
    for cid, (s, e, dims) in contexts.items():
        seg = ''.join(f'<xbrldi:explicitMember dimension="{a}">{m}</xbrldi:explicitMember>' for a, m in dims)
        seg = f'<xbrli:segment>{seg}</xbrli:segment>' if dims else ''
        per = f'<xbrli:startDate>{s}</xbrli:startDate><xbrli:endDate>{e}</xbrli:endDate>' if s else \
            f'<xbrli:instant>{e}</xbrli:instant>'
        c.append(f'<xbrli:context id="{cid}"><xbrli:entity><xbrli:identifier scheme="http://www.sec.gov/CIK">'
                 f'{CIK:010d}</xbrli:identifier>{seg}</xbrli:entity><xbrli:period>{per}</xbrli:period></xbrli:context>')
    f = []
    for concept, cid, text in facts:
        pre, name = concept.split(':')
        ref = f' contextRef="{cid}"' if cid else ''
        f.append(f'<{pre}:{name}{ref} unitRef="usd" decimals="-3">{text}</{pre}:{name}>')
    return ('<?xml version="1.0" encoding="utf-8"?>\n<xbrli:xbrl xmlns:xbrli="http://www.xbrl.org/2003/instance" '
            'xmlns:xbrldi="http://xbrl.org/2006/xbrldi" xmlns:us-gaap="http://fasb.org/us-gaap/2025" '
            'xmlns:dei="http://xbrl.sec.gov/dei/2025" xmlns:srt="http://fasb.org/srt/2025" '
            f'xmlns:exff1="{NS}">\n' + '\n'.join(c + f) + '\n</xbrli:xbrl>\n')


FILINGS = [
    ('10-Q', '0009000101-24-000012', '2024-05-09', '2024-03-31', 'exff1-20240331',          # before --since: not read
     {'d': ('2024-01-01', '2024-03-31', [])}, [('us-gaap:Revenues', 'd', '90000000')]),
    ('10-K', '0009000101-25-000004', '2025-02-21', '2024-12-31', 'exff1-20241231',          # only on the older page
     {'fy': ('2024-01-01', '2024-12-31', []), 'fys': ('2024-01-01', '2024-12-31', [SEG])},
     [('us-gaap:Revenues', 'fy', '400000000'), ('us-gaap:GrossProfit', 'fys', '78000000'),
      ('us-gaap:Revenues', 'fys', '380000000')]),
    ('10-Q', '0009000101-25-000011', '2025-05-08', '2025-03-31', 'exff1-20250331',
     {'q': ('2025-01-01', '2025-03-31', []), 'qs': ('2025-01-01', '2025-03-31', [SEG]),
      'qso': ('2025-01-01', '2025-03-31', [SEG, OPSEG]), 'qsp': ('2025-01-01', '2025-03-31', [SEG, PROD]),
      'bs': (None, '2025-03-31', [])},
     [('us-gaap:Revenues', 'q', '105000000'), ('us-gaap:GrossProfit', 'qs', '16400000'),
      ('us-gaap:Revenues', 'qso', '100000000'), ('us-gaap:Revenues', 'qsp', '60000000'),
      ('us-gaap:Assets', 'bs', '900000000'), ('dei:DocumentType', 'q', '10-Q'), ('us-gaap:Revenues', None, '1')]),
    ('8-K', '0009000101-25-000020', '2025-07-30', '2025-07-30', 'exff1-8k', {}, []),
    ('10-K', '0009000101-26-000003', '2026-02-20', '2025-12-31', 'exff1-20251231',
     {'fy': ('2025-01-01', '2025-12-31', []), 'fy0': ('2024-01-01', '2024-12-31', []),
      'n9': ('2025-01-01', '2025-09-30', [])},
     [('us-gaap:Revenues', 'fy', '440000000'), ('us-gaap:Revenues', 'fy0', '400000000')]),
    ('10-Q', '0009000101-26-000009', '2026-05-07', '2026-03-31', 'exff1-20260331',
     {'q': ('2026-01-01', '2026-03-31', []), 'q0': ('2025-01-01', '2025-03-31', []),
      'qs': ('2026-01-01', '2026-03-31', [SEG]), 'q0s': ('2025-01-01', '2025-03-31', [SEG])},
     [('us-gaap:Revenues', 'q', '115000000'), ('us-gaap:Revenues', 'q0', '105000000'),
      ('us-gaap:GrossProfit', 'qs', '20000000'), ('us-gaap:GrossProfit', 'q0s', '15520000')]),
]


def main():
    shutil.rmtree(CACHE, ignore_errors=True)
    os.makedirs(CACHE)
    recent = [f for f in FILINGS if f[2] >= '2025-05-01']
    older = [f for f in FILINGS if f[2] < '2025-05-01']
    blk = lambda fs: {'form': [f[0] for f in fs], 'accessionNumber': [f[1] for f in fs], 'filingDate': [f[2] for f in fs],
                      'reportDate': [f[3] for f in fs]}
    put(f'https://data.sec.gov/submissions/CIK{CIK:010d}.json',
        {'cik': str(CIK), 'name': 'Example Facts One Inc.', 'tickers': ['EX-FF1'],
         'filings': {'recent': blk(recent[::-1]), 'files': [{'name': f'CIK{CIK:010d}-submissions-001.json'}]}})
    put(f'https://data.sec.gov/submissions/CIK{CIK:010d}-submissions-001.json', blk(older[::-1]))
    for form, acc, filed, rep, inst, ctx, facts in FILINGS:
        if not form.startswith('10-'):
            continue
        base = f'https://www.sec.gov/Archives/edgar/data/{CIK}/{acc.replace("-", "")}/'
        names = [f'{inst}.htm', f'{inst}_htm.xml', f'{inst}_cal.xml', f'{inst}_lab.xml', 'FilingSummary.xml']
        put(base + 'index.json', {'directory': {'item': [{'name': n} for n in names]}})
        put(base + f'{inst}_htm.xml', filing(inst, ctx, facts))
    with open(os.path.join(HERE, 'universe.json'), 'w', encoding='utf-8') as fh:
        json.dump({'about': 'the declared universe of the selftest: invented companies only',
                   'universe': [{'ticker': 'EX-FF1', 'cik': CIK}]}, fh, indent=1)
        fh.write('\n')


if __name__ == '__main__':
    main()
