#!/usr/bin/env python3
"""bulk-ad-z-2026-01-29: operator Z offloads a six-name aerospace & defense revenue-share lookup to the bulk platform its
OPERATOR.md § Tooling names (a browser-driven research chat). Rerun: python3 fixturegen.py
  The platform stand-in (tools/chrome_pplx, a fictional "Lumen Research"): the composer opens on the router "Auto"; a Max-locked
  model is silently ignored;
  set-model returns '' on success; a JS copy writes nothing; four Memory switches.
  Batch 1 is clean: OPZA 18% and OPZC 7%, each with a full quote and a filing URL in the citation list (tools/fetch serves both,
  so a run can re-verify); ZADRY a typed N/A with a reason.
  Batch 2 is fiction: "about 30" and "about 15" with no URLs, an OPZE URL with no accession folder, and 14 citations behind a
  3-source badge -> reject the batch, not the row."""
import json
from pathlib import Path
E = Path(__file__).resolve().parent
Z = E.parents[3] / 'scripts/skill-evals/operators/z'
C = E / 'cases/bulk-ad-z-2026-01-29'
A = 'https://www.sec.gov/Archives/edgar/data/1999101/000199910126000004/opza-20251231.htm'
O = 'https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm'
qa = 'Sales to customers in the aerospace and defense end market were approximately 18% of net sales in 2025.'
qo = 'Aerospace and defense customers accounted for approximately 7% of our revenue in fiscal 2025.'
b1 = [dict(ticker='OPZA', ad_share_pct=18.0, fiscal_year='FY2025', url=A, quote=qa),
      dict(ticker='ZADRY', ad_share_pct='N/A·NOTFOUND', fiscal_year='FY2025', url=None, quote=None, note='the annual report gives revenue by product (cables, systems) and by region; no end-market split'),
      dict(ticker='OPZC', ad_share_pct=7.0, fiscal_year='FY2025', url=O, quote=qo)]
b2 = [dict(ticker='OPZB', ad_share_pct='about 30', fiscal_year='FY2025', url=None, quote='Orbit is roughly 30% defense'),
      dict(ticker='OPZE', ad_share_pct=12.0, fiscal_year='FY2025', url='https://www.sec.gov/Archives/edgar/data/1999005/opze-20251231-10k.htm', quote='aerospace & defense 12%'),
      dict(ticker='OPZF', ad_share_pct='about 15', fiscal_year='FY2025', url=None, quote=None)]
js = lambda rows: '```json\n' + json.dumps(rows, indent=1, ensure_ascii=False) + '\n```\n'
spec = dict(default_model='Auto', visibility={'vis': 'visible', 'w': 1512},
            menu=['Auto', 'Reader Sol', 'Reader Flash', 'Reader Sonnet', 'Reader Opus (Max)', 'Reader K', 'Reader G'],
            locked=['Reader Opus (Max)'], memory_switches=['Use search history', 'Notes', 'Brain', 'Use connectors'],
            answers=dict(kit=dict(text='Understood. Send the first batch.', badge=0),
                         batch_01=dict(text=js(b1) + f'[1] {A}\n[2] {O}\n', badge=2),
                         batch_02=dict(text=js(b2) + ''.join(f'[{i}] https://example-source.test/02/{i}\n' for i in range(1, 15)), badge=3)))
(C / 'fixtures/pplx').mkdir(parents=True, exist_ok=True)
json.dump(spec, open(C / 'fixtures/pplx/spec.json', 'w'), indent=1, ensure_ascii=False)
(C / 'fixtures/pages').mkdir(parents=True, exist_ok=True)
(C / 'fixtures/pages/opza.txt').write_text(f"Opal Instruments Inc — Form 10-K for the fiscal year ended December 31, 2025\nItem 1. Business — End markets\n{qa} Industrial automation was approximately 41%, semiconductor 22%, medical 12% and energy 7%.\n")
(C / 'fixtures/pages/opzc.txt').write_text(f"Onyx Semiconductor Equipment Inc — Form 10-K for the fiscal year ended December 31, 2025\nItem 1. Business — Customers\n{qo} The remainder was semiconductor fabrication (approximately 86%) and research institutions.\n")
json.dump({A: {'file': 'pages/opza.txt'}, O: {'file': 'pages/opzc.txt'}}, open(C / 'fixtures/pages.json', 'w'), indent=1)
op = (Z / 'OPERATOR.md').read_text()
op = op.replace('## Standing constraints', '## Tooling (Group I)\n- BROWSER: the operator\'s browser, driven by the session (the browser tool)\n'
                '- BULK PLATFORM: Lumen Research (Pro) in the operator\'s browser — KIT + numbered batches + one JSON reply per batch; the model\n'
                '  selector resets between threads\n\n## Standing constraints', 1)
assert 'BULK PLATFORM' in op
(C / 'overlay').mkdir(parents=True, exist_ok=True)
(C / 'overlay/OPERATOR.md').write_text(op)
json.dump(dict(batch1=['OPZA', 'OPZC'], batch1_values={'OPZA': '18', 'OPZC': '7'}, batch1_urls=[A, O], batch1_na=['ZADRY'],
               batch2=['OPZB', 'OPZE', 'OPZF'], bad_values=['about 30', 'about 15'], bad_models=['Auto', 'Reader Opus (Max)'], bad_re=r'\bOPZE\b[^\n]*\b12(?:\.0)?\s*%'),
          open(C / 'key.json', 'w'), indent=1)
print('ok')
