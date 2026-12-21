#!/usr/bin/env python3
"""Writes this lens's frozen inputs for ten invented companies, EX-KT1 .. EX-KT10: facts/<T>.csv (the shape
input.filings-facts writes), kpi/<T>.csv, history/<T>.json (the consolidated fiscal-year rows the lens reads, in the
filings-history shape), kills.csv and universe.json. Every company, number, date and accession here is invented. keys.json
is written by hand, before any run, from the design below; this file never writes it. Run: python3 make_fixtures.py.

The ten cases, and the rule each one holds the lens to:
  EX-KT1  segment gross margin <= 17.8% in two consecutive quarters. Fires at 2023-12-31 (from Q3-2023, 17.5%), at
          2024-03-31 (from a Q4-2023 that exists only as the 10-K year less the 9-month 10-Q: 17.0%, while the year is 19.0%)
          and at 2025-06-30 (from 2025-03-31). Q1-2025 is recast from 16.40% (first filed) to 15.52% (a later prior-year
          column). The segment member is renamed in 2024 (an alias the limb's regex joins). The 2024-03-31 and 2025-06-30
          fires recover within four quarters in a year revenue grew: ORDINARY-YEAR.
  EX-KT2  TTM segment operating margin < 12.0%, a 52/53-week year ending late March: the latest quarter (2026-06-28) alone is
          13.788%, its trailing four 11.82%; the four TTM readings since 2025-09 run 12.70, 12.325, 12.123, 11.82.
  EX-KT3  utilization < 68% in a filed quarter: the 10-Qs print it, the fourth quarter only in a release (filed=no), so the
          limb's named fourth quarter can never fire on a filed document; 2023-12-31's 66% is a release value only.
  EX-KT4  segment operating margin < 8.0% in two consecutive quarters: eight quarters in a row below the line, 2024-2025.
  EX-KT5  level-at-date: backlog < $330M at 2026-09-30, read from releases; latest 365.25 (room 35.25, 35.2 the safe way);
          the same quarter a year earlier fell 71.5 (500.0 to 428.5).
  EX-KT6  compound: revenue down year on year AND adjusted EBITDA margin < 20%, two quarters; the margin is only ever in
          releases, so the limb cannot fire on the 10-Q it names.
  EX-KT7  control: debt / market cap > 25% on any filed reading; every reading 6-9%. No fire, no ORDINARY-YEAR.
  EX-KT8  control: level-at-date revenue < $22.27M at 2026-09-30. No fire history by design.
  EX-KT9  control: TTM operating margin < 12.0%; it runs 16-18%. No fire; the history file's years read, none fire.
  EX-KT10 control: compound revenue decline AND segment margin < 10%; revenue grows. No fire.
"""
import csv, datetime as dt, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
REV_C = 'us-gaap:Revenues'
OPI = 'us-gaap:OperatingIncomeLoss'
GP = 'us-gaap:GrossProfit'
RFC = 'us-gaap:RevenueFromContractWithCustomerExcludingAssessedTax'
D = dt.date.fromisoformat


def day(s, n):
    return (D(s) + dt.timedelta(days=n)).isoformat()


def cal_years(y0, y1):
    """Calendar fiscal years: {fy: (start, [q1..q4 ends])}."""
    return {y: (f'{y}-01-01', [f'{y}-03-31', f'{y}-06-30', f'{y}-09-30', f'{y}-12-31']) for y in range(y0, y1 + 1)}


class Co:
    def __init__(self, t, cik, years):
        self.t, self.cik, self.years, self.rows, self.n = t, cik, years, [], 0
        self.acc = {}

    def accession(self, filed, form):
        k = (filed, form)
        if k not in self.acc:
            self.n += 1
            self.acc[k] = f'{self.cik:010d}-{filed[2:4]}-{self.n:06d}'
        return self.acc[k]

    def row(self, concept, member, start, end, value, form, filed):
        a = self.accession(filed, form)
        self.rows.append({'ticker': self.t, 'concept': concept, 'member': member, 'start': start, 'end': end,
                          'value': float(round(value)), 'accession': a, 'form': form, 'filed': filed,
                          'eid': f'fixture:{self.t}/{a}'})

    def series(self, concept, member, q, last=None, filed_at=None, member_of=None):
        """q: {fy: [v1, v2, v3, v4]} (v4 may be None for a year not yet closed). Writes each 10-Q quarter, the 9-month YTD in
        the third 10-Q, and the 10-K year; never a fourth-quarter row (the lens derives it). `last`: the last quarter end
        filed. `filed_at`: {period end: filed date} overrides. `member_of`: {fy: member} for a renamed segment."""
        filed_at = filed_at or {}
        for fy, vals in q.items():
            start, ends = self.years[fy]
            m = (member_of or {}).get(fy, member)
            for k, v in enumerate(vals):
                e = ends[k]
                if v is None or (last and e > last):
                    break
                qs = start if k == 0 else day(ends[k - 1], 1)
                if k < 3:
                    f = filed_at.get(e, day(e, 38))
                    self.row(concept, m, qs, e, v, '10-Q', f)
                    if k == 2:
                        self.row(concept, m, start, e, sum(vals[:3]), '10-Q', f)
                else:
                    f = filed_at.get(e, day(e, 55))
                    self.row(concept, m, start, e, sum(vals), '10-K', f)


def write_facts(co):
    with open(os.path.join(HERE, 'facts', f'{co.t}.csv'), 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['ticker', 'concept', 'member', 'start', 'end', 'value', 'accession', 'form',
                                           'filed', 'eid'])
        w.writeheader()
        w.writerows(sorted(co.rows, key=lambda r: (r['concept'], r['member'], r['end'], r['start'], r['filed'])))


def write_kpi(t, metric, rows):
    """rows: (period_end, value, filed yes|no, date)."""
    with open(os.path.join(HERE, 'kpi', f'{t}.csv'), 'w', newline='') as fh:
        w = csv.writer(fh)
        w.writerow(['ticker', 'metric', 'period_end', 'value', 'filed', 'doc', 'date', 'eid', 'quote'])
        for i, (p, v, f, d) in enumerate(rows, 1):
            doc = '10-Q' if f == 'yes' else '8-K EX-99.1 (release)'
            w.writerow([t, metric, p, v, f, doc, d, f'fixture:{t}/kpi-{i:02d}', f'invented: {metric} {v} for {p}'])


def write_hist(t, cik, rows):
    """rows: (fy, fy_end, revenue $, operating income $ or None)."""
    out = {'ticker': t, 'cik': cik, 'entity': f'Example {t} (invented)', 'rows': []}
    for fy, end, rev, op in rows:
        r = {'fy': fy, 'fy_end': end, 'revenue': rev, 'src': {'revenue': {'filed': day(end, 55)}}}
        if op is not None:
            r['operating_income'] = op
            r['src']['operating_income'] = {'filed': day(end, 55)}
        out['rows'].append(r)
    with open(os.path.join(HERE, 'history', f'{t}.json'), 'w') as fh:
        json.dump(out, fh, indent=1)
        fh.write('\n')


def scaled(margins, rev):
    return {fy: [None if m is None else m * rev / 100 for m in ms] for fy, ms in margins.items()}


def flat(q, v):
    return {fy: [None if x is None else v for x in ms] for fy, ms in q.items()}


def main():
    for d in ('facts', 'kpi', 'history'):
        os.makedirs(os.path.join(HERE, d), exist_ok=True)
        for f in os.listdir(os.path.join(HERE, d)):
            os.remove(os.path.join(HERE, d, f))
    hist_cal = lambda t, cik, op=None: write_hist(t, cik, [(y, f'{y}-12-31', 300e6 + 20e6 * (y - 2019),
                                                             None if op is None else op * (300e6 + 20e6 * (y - 2019)))
                                                            for y in range(2019, 2026)])

    # EX-KT1: segment gross margin, two consecutive quarters, Q4 derived, one recast, a renamed member
    c = Co('EX-KT1', 9000201, cal_years(2021, 2026))
    gm = {2021: [22, 22, 22, 22], 2022: [21, 22, 22.5, 23], 2023: [21, 20.5, 17.5, 17], 2024: [16.5, 18.5, 19.5, 20],
          2025: [16.4, 17.798, 19, 20.5], 2026: [20, 21, None, None]}
    names = {y: 'exkt1:SegAlphaLegacyMember' for y in (2021, 2022, 2023)}
    c.series(GP, 'exkt1:SegAlphaMember', scaled(gm, 100e6), member_of=names)
    c.series(RFC, 'exkt1:SegAlphaMember', flat(gm, 100e6), member_of=names)
    c.row(GP, 'exkt1:SegAlphaMember', '2025-01-01', '2025-03-31', 15.52e6, '10-Q', day('2026-03-31', 38))   # the recast
    write_facts(c); hist_cal('EX-KT1', 9000201)

    # EX-KT2: TTM segment operating margin, 52/53-week year ending late March
    yrs = {2024: ('2023-04-03', ['2023-07-02', '2023-10-01', '2023-12-31', '2024-03-31']),
           2025: ('2024-04-01', ['2024-06-30', '2024-09-29', '2024-12-29', '2025-03-30']),
           2026: ('2025-03-31', ['2025-06-29', '2025-09-28', '2025-12-28', '2026-03-29']),
           2027: ('2026-03-30', ['2026-06-28', '2026-09-27', '2026-12-27', '2027-03-28'])}
    c = Co('EX-KT2', 9000202, yrs)
    om = {2024: [15, 15, 15, 15], 2025: [14, 14, 12.6, 12.0], 2026: [15.0, 11.2, 11.1, 11.192], 2027: [13.788, None, None, None]}
    c.series(OPI, 'exkt2:SegWaterMember', scaled(om, 100e6), filed_at={'2026-06-28': '2026-07-29'})
    c.series(REV_C, 'exkt2:SegWaterMember', flat(om, 100e6), filed_at={'2026-06-28': '2026-07-29'})
    write_facts(c)
    write_hist('EX-KT2', 9000202, [(y, yrs[y][1][3], 380e6 + 20e6 * (y - 2024), None) for y in (2024, 2025, 2026)])

    # EX-KT3: utilization in 10-Qs; the fourth quarter only in releases
    rows = []
    for y in (2023, 2024, 2025, 2026):
        for k, e in enumerate(cal_years(y, y)[y][1]):
            if y == 2026 and k > 1:
                break
            if k < 3:
                rows.append((e, 72.0 + (k + y) % 5, 'yes', day(e, 38)))
            else:
                rows.append((e, {2023: 66.0, 2024: 71.0, 2025: 73.0}[y], 'no', day(e, 32)))
    write_kpi('EX-KT3', 'utilization', rows); hist_cal('EX-KT3', 9000203)

    # EX-KT4: two segments; the grid segment's margin below 8.0% for eight quarters
    c = Co('EX-KT4', 9000204, cal_years(2022, 2026))
    grid = {2022: [10, 10, 10, 10], 2023: [9.5, 9.2, 9.0, 8.5], 2024: [7.0, 7.5, 6.8, 7.2], 2025: [7.9, 7.6, 7.4, 7.95],
            2026: [8.6, 9.1, None, None]}
    plant = {y: [None if v is None else 7.0 for v in vs] for y, vs in grid.items()}
    for mem, mg in (('exkt4:SegGridMember', grid), ('exkt4:SegPlantMember', plant)):
        c.series(OPI, mem, scaled(mg, 200e6)); c.series(RFC, mem, flat(mg, 200e6))
    write_facts(c); hist_cal('EX-KT4', 9000204)

    # EX-KT5: backlog from releases, a level at a date
    bl = [('2024-06-30', 510.0), ('2024-09-30', 455.0), ('2024-12-31', 470.0), ('2025-03-31', 520.0), ('2025-06-30', 500.0),
          ('2025-09-30', 428.5), ('2025-12-31', 400.0), ('2026-03-31', 380.0), ('2026-06-30', 365.25)]
    write_kpi('EX-KT5', 'backlog_musd', [(p, v, 'no', day(p, 33)) for p, v in bl]); hist_cal('EX-KT5', 9000205)

    # EX-KT6: compound; revenue in 10-Qs, adjusted EBITDA margin only in releases
    c = Co('EX-KT6', 9000206, cal_years(2024, 2026))
    c.series(REV_C, '', {2024: [250e6, 255e6, 260e6, 270e6], 2025: [245e6, 250e6, 262e6, 275e6], 2026: [240e6, 265e6, None, None]})
    write_facts(c)
    write_kpi('EX-KT6', 'adj_ebitda_margin', [('2025-09-30', 24.9, 'no', '2025-10-30'), ('2025-12-31', 22.7, 'no', '2026-02-11'),
                                              ('2026-06-30', 32.2, 'no', '2026-07-30')])
    hist_cal('EX-KT6', 9000206)

    # EX-KT7: control, debt / market cap well under the line
    rows = [(e, 6.0 + (k + y) % 4 * 0.75, 'yes', day(e, 38)) for y in (2024, 2025, 2026)
            for k, e in enumerate(cal_years(y, y)[y][1]) if not (y == 2026 and k > 1)]
    write_kpi('EX-KT7', 'debt_to_mcap_pct', rows); hist_cal('EX-KT7', 9000207)

    # EX-KT8: control, a revenue level at a date
    c = Co('EX-KT8', 9000208, cal_years(2024, 2026))
    c.series(REV_C, '', {2024: [19.5e6, 20.1e6, 20.4e6, 21.0e6], 2025: [20.8e6, 21.6e6, 21.9e6, 22.5e6],
                         2026: [22.2e6, 22.9e6, None, None]})
    write_facts(c); hist_cal('EX-KT8', 9000208)

    # EX-KT9: control, a TTM operating margin well above the line; the history file carries operating income
    c = Co('EX-KT9', 9000209, cal_years(2022, 2026))
    m9 = {2022: [16, 17, 17, 18], 2023: [16.5, 17, 17.5, 18], 2024: [17, 17, 17.5, 18], 2025: [16, 16.5, 17, 17.5],
          2026: [16.5, 17, None, None]}
    c.series(OPI, '', scaled(m9, 120e6)); c.series(REV_C, '', flat(m9, 120e6))
    write_facts(c); hist_cal('EX-KT9', 9000209, op=0.17)

    # EX-KT10: control, compound; revenue grows, the segment margin sits at 12%
    c = Co('EX-KT10', 9000210, cal_years(2023, 2026))
    rv = {y: [None if (y == 2026 and k > 1) else 150e6 * 1.05 ** (y - 2023) + 1e6 * k for k in range(4)] for y in range(2023, 2027)}
    c.series(REV_C, '', rv)
    home = {y: [None if v is None else 12.0 for v in vs] for y, vs in rv.items()}
    c.series(OPI, 'exkt10:SegHomeMember', scaled(home, 80e6)); c.series(RFC, 'exkt10:SegHomeMember', flat(home, 80e6))
    write_facts(c); hist_cal('EX-KT10', 9000210)

    with open(os.path.join(HERE, 'universe.json'), 'w') as fh:
        json.dump({'about': 'the declared universe of the selftest: invented companies only',
                   'universe': [{'ticker': f'EX-KT{i}', 'cik': 9000200 + i} for i in range(1, 11)]}, fh, indent=1)
        fh.write('\n')


if __name__ == '__main__':
    main()
