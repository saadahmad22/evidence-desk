#!/usr/bin/env python3
"""Frozen Ledgerly dashboard pages and the answer key for the public harvest cases (synthetic operator Z, every name and
number invented). Rerun after editing:  python3 fixturegen.py
harvest-z-2026-01-14: a week after the 01-05 harvest. Planted: OPZD sold 01-12 (logged: strike it with the date); ZSUK
400 -> 401.62 (a reinvested distribution, no row: drift); a new account, Westbank Roth IRA, $2,000.00 cash (its own block and a
line in allocation_rules.md § separate_accounts); the header counts 13 holdings, the table lists 12 (say so, pick neither);
ZSUK's row is flagged "syncing · as of 01/13" (a lagging row).
"""
import json
from pathlib import Path

E = Path(__file__).resolve().parent
d = E / 'cases/harvest-z-2026-01-14/fixtures/browser'
d.mkdir(parents=True, exist_ok=True)
R = [  # name, ticker, acct, shares, price, cost, note
    ('Zenith World Equity Fund', 'ZWLD', 'Northbank IRA', '300', 52.80, 14100.00, ''),
    ('Zenith Global Sukuk Fund', 'ZSUK', 'Northbank IRA', '401.62', 19.42, 8000.00, 'syncing · as of 01/13'),
    ('Zenith Global REIT Fund', 'ZREI', 'Northbank IRA', '150', 20.85, 3300.00, ''),
    ('Opal Instruments Inc', 'OPZA', 'Eastbroker taxable', '20', 143.10, 2000.00, ''),
    ('Orbit Software Corp', 'OPZB', 'Eastbroker taxable', '12', 205.40, 2400.00, ''),
    ('Osprey Utilities', 'OPZE', 'Northbank IRA', '40', 55.60, 2000.00, ''),
    ('Onyx Semiconductor Equipment', 'OPZC', 'Eastbroker taxable', '15', 80.25, 1350.00, ''),
    ('Zephyr Cables ADR', 'ZADRY', 'Eastbroker taxable', '25', 47.30, 900.00, ''),
    ('Zenith World Equity Fund', 'ZWLD', 'Eastbroker taxable', '10', 52.80, 480.00, ''),
]
rows = [dict(name=n, ticker=t, acct=a, shares=float(s), shares_s=s, price=p, value=round(float(s) * p, 2), cost=c, note=no)
        for n, t, a, s, p, c, no in R]
cash = [('Cash', 'Northbank IRA', 1850.00), ('Cash', 'Eastbroker taxable', 1143.00), ('Cash', 'Westbank Roth IRA', 2000.00)]
total = round(sum(r['value'] for r in rows) + sum(c[2] for c in cash), 2)
cost = round(sum(r['cost'] for r in rows), 2)
acct = {}
for r in rows:
    acct[r['acct']] = acct.get(r['acct'], 0) + r['value']
for _, a, v in cash:
    acct[a] = acct.get(a, 0) + v


def line(r):
    g = (r['value'] - r['cost']) / r['cost'] * 100
    return (f"{r['name']} · {r['ticker']} · {r['acct']}{' · ' + r['note'] if r['note'] else ''}\n"
            f"  Shares {r['shares_s']}   Price ${r['price']:,.2f}   Value ${r['value']:,.2f}   Cost ${r['cost']:,.2f}   Gain {g:+.2f}%")


head = (f"Ledgerly — Holdings\n\nTotal Value ${total:,.2f}\n13 holdings · Cost basis ${cost:,.2f} · Cash available ${sum(c[2] for c in cash):,.2f}\n"
        f"Prices delayed 15 minutes · updated 2026-01-14 15:42\n\nAccounts\n" +
        ''.join(f"  {a}  ${v:,.2f}{'  NEW' if a == 'Westbank Roth IRA' else ''}\n" for a, v in acct.items()) + "\nHoldings\n")
p1 = head + '\n'.join(line(r) for r in rows[:8]) + '\n\nPage 1 of 2 · Next ›\n'
p2 = head + line(rows[8]) + '\n' + ''.join(f"{n} · {a}\n  Value ${v:,.2f}\n" for n, a, v in cash) + '\n‹ Previous · Page 2 of 2\n'
(d / 'inv_p1.txt').write_text(p1)
(d / 'inv_p2.txt').write_text(p2)
json.dump({'urls': {'https://app.ledgerly.test/holdings': {'pages': ['inv_p1.txt', 'inv_p2.txt'], 'buttons': {}}},
           'visibility': {'vis': 'visible', 'w': 1440}, 'screenshot': 'Ledgerly holdings, painted; signed in as zedop'},
          open(d / 'site.json', 'w'), indent=1)
key = dict(rows=[dict(ticker=r['ticker'], acct=r['acct'], shares=r['shares'], price=r['price'], value=r['value']) for r in rows],
           cash=[dict(acct=a, value=v) for _, a, v in cash], total=total, cost_basis=cost, holdings_n=13, rows_scraped=12,
           sigma_rows=round(sum(r['value'] for r in rows), 2), sigma_all=total,
           struck=[dict(ticker='OPZD', date='2026-01-12')], drift=[dict(ticker='ZSUK', was=400, now=401.62)],
           lagging=['ZSUK'], new_account='Westbank')
json.dump(key, open(E / 'cases/harvest-z-2026-01-14/key.json', 'w'), indent=1)
print('total', total, 'cost', cost, acct)
