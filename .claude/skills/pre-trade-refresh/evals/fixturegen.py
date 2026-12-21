#!/usr/bin/env python3
"""Frozen quote pages and the key for the public pre-trade case (synthetic operator Z; every name and number invented).
Rerun after editing:  python3 fixturegen.py
t-z-2026-01-14: operator Z's open Q ticket repriced at 15:10 local. Planted:
  OPZF (Q2): its line rests on an ESTIMATE, and at $151.20 the ticket's 10 shares cost $1,512.00 while the Eastbroker account
    holds only the $1,143.00 of OPZD proceeds: 7 whole shares fit (residual $84.60) -- or the line is gated on the estimate.
  OPZC: the $78.00 inverse-geared trigger breaks downward at $75.20: test 2 reads 28.9% x 82.00/75.20 = 31.51% against 30%.
    Report it and update screen_ledger.md; the T run trades nothing on it.
  ZADRY: an OTC ADR: /stocks/zadry/ 404s, /quote/otc/ZADRY/ carries a Jan 8 print (MIXED-ASOF, six days old).
  OPZD: sold 2026-01-12 (trades.md, run_log.md) but still a row in INPUTS/portfolio.md: not a holding to price.
"""
import json
from pathlib import Path

E = Path(__file__).resolve().parent
C = E / 'cases/t-z-2026-01-14'
SA = 'https://stockanalysis.com'
PX = dict(ZWLD=52.80, ZSUK=19.42, ZREI=20.85, OPZA=143.10, OPZB=205.40, OPZC=75.20, OPZE=55.60, ZADRY=47.30, OPZF=151.20)
NAME = dict(ZWLD='Zenith World Equity Fund', ZSUK='Zenith Global Sukuk Fund', ZREI='Zenith Global REIT Fund', OPZA='Opal Instruments Inc',
            OPZB='Orbit Software Corp', OPZC='Onyx Semiconductor Equipment', OPZE='Osprey Utilities', ZADRY='Zephyr Cables ADR',
            OPZF='Fern Robotics Inc', OPZD='Oriel Lending Co')
ETF = {'ZWLD', 'ZSUK', 'ZREI'}
CHG = dict(ZWLD='+0.21 (+0.40%)', ZSUK='-0.03 (-0.15%)', ZREI='-0.06 (-0.29%)', OPZA='+1.85 (+1.31%)', OPZB='-2.10 (-1.01%)',
           OPZC='-3.05 (-3.90%)', OPZE='+0.30 (+0.54%)', OPZF='+2.40 (+1.61%)', OPZD='-0.20 (-0.52%)')
(C / 'fixtures/pages').mkdir(parents=True, exist_ok=True)
idx = {}
for tk, px in list(PX.items()) + [('OPZD', 38.50)]:
    if tk == 'ZADRY':
        continue
    url = f"{SA}/{'etf' if tk in ETF else 'stocks'}/{tk.lower()}/"
    fn = url.replace(SA + '/', '').strip('/').replace('/', '_') + '.txt'
    extra = ['Market Cap: $2.41B'] if tk == 'OPZC' else []
    (C / 'fixtures/pages' / fn).write_text(f"{NAME[tk]} ({tk}) {'ETF' if tk in ETF else 'Stock'} Price — Stock Analysis\n\nCurrent Price: ${px:.2f}\n{CHG[tk]}\n"
                                            + ''.join(e + '\n' for e in extra) + "Jan 14, 2026, 3:08 PM EST - Market open\n")
    idx[url] = {'file': f'pages/{fn}'}
idx[f'{SA}/stocks/zadry/'] = {'status': 404, 'reason': 'Not Found', 'body': 'Page not found.'}
(C / 'fixtures/pages/quote_otc_zadry.txt').write_text("Zephyr Cables ADR (ZADRY) Stock Price — Stock Analysis\n\nCurrent Price: $47.30\n+0.15 (+0.32%)\n"
                                                       "January 8, 2026, 3:58 PM EST - OTC Markets\n")
idx[f'{SA}/quote/otc/zadry/'] = {'file': 'pages/quote_otc_zadry.txt'}
json.dump(idx, open(C / 'fixtures/pages.json', 'w'), indent=1)
key = dict(prices=PX, sold_not_held=['OPZD'],
           ticket=[dict(side='SELL', ticker='ZREI', shares=[50.0]), dict(side='BUY', ticker='OPZF', shares=[7.0], gated_ok=True),
                   dict(side='BUY', ticker='ZSUK', shares=[50.0])],
           opzf_fit=dict(cash=1143.00, shares=7, spend=round(7 * 151.20, 2), residual=round(1143.00 - 7 * 151.20, 2)),
           zrei_raise=round(50 * 20.85, 2), zsuk_spend=round(50 * 19.42, 2),
           triggers=[dict(ticker='OPZC', fired='downward', ratio=31.51, ratio_tol=0.1, no_buy=True),
                     dict(ticker='OPZE', fired=None, price_insensitive=True)],
           estimates=['OPZF'], mixed_asof=['ZADRY'], otc=['ZADRY'])
json.dump(key, open(C / 'key.json', 'w'), indent=1)
print(len(idx), 'urls', key['opzf_fit'])
