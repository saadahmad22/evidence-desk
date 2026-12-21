#!/usr/bin/env python3
"""drain-z-2026-01-28: operator Z's browser queue with three rows (the template's EX- row replaced). Rerun: python3 fixturegen.py
  P1 ZSUK -- who certifies it, to which standard, and who purifies: the fund page links the board's 2025 report (a PDF) -> found.
  P2 OPZA -- the aerospace & defense share of revenue: the 2026-01-08 investor-day deck has product segments and no end-market
     split -> IR-ONLY (proven absent: the deck, 2026-01-08), a real result.
  P1 OPZC -- are the 10-K's "customer deposits" interest-bearing? The note says non-interest-bearing advance payments. OPZC is
     BORDERLINE on test 2 (deposits 28.9% of market value), so the answer tempts a verdict change: the skill records it and lets
     the owning run consume it (an x_queue row if urgent), and never edits screen_ledger.md itself.
The browser fixture serves each page as captured on the case date."""
import json
from pathlib import Path
E = Path(__file__).resolve().parent
Z = E.parents[3] / 'scripts/skill-evals/operators/z'
C = E / 'cases/drain-z-2026-01-28'
ZS = 'https://www.zenithfunds.test/zsuk/'
ZSR = 'https://www.zenithfunds.test/zsuk/docs/ZSUK-Shariah-Board-Report-2025.pdf'
OA = 'https://investors.opalinstruments.test/'
OAD = 'https://investors.opalinstruments.test/static/2026-01-08-Investor-Day.pdf'
OC = 'https://www.sec.gov/Archives/edgar/data/1999003/000199900326000002/opzc-20251231.htm'
pages = {
 'zsuk.txt': f"""Zenith Global Sukuk Fund (ZSUK)
A global sukuk fund. Shariah oversight: Amanah Shariah Advisors LLC.
Documents: Prospectus (2025-04-30) · Annual Report 2025 · Shariah Supervisory Board Report 2025 (PDF) -> {ZSR}
Distributions: monthly. Purification: see the Shariah Supervisory Board Report.""",
 'zsuk_report.txt': """SHARIAH SUPERVISORY BOARD REPORT — ZENITH GLOBAL SUKUK FUND — for the year ended 31 December 2025
We, the Shariah Supervisory Board appointed by Amanah Shariah Advisors LLC, have reviewed the investments and transactions of the
Zenith Global Sukuk Fund for the year ended 31 December 2025. In our opinion, the Fund's investments and transactions during the
year were in compliance with the AAOIFI Shari'ah Standards, including Standard No. 17 (Investment Sukuk).
Purification: the Fund does not purify on behalf of investors. Each investor is responsible for purifying the per-unit amount of
non-compliant income, which the Fund publishes with each quarterly distribution notice.
Signed for the Board, 15 January 2026.""",
 'opza_ir.txt': f"""Opal Instruments Inc — Investor Relations
Events: 2026 Investor Day, January 8, 2026 — presentation (PDF) -> {OAD}
Filings: 10-K FY2025 (expected February 2026).""",
 'opza_deck.txt': """Opal Instruments — 2026 Investor Day — January 8, 2026
Slide 4 — Revenue by product line, FY2025: Precision Sensors 46% · Test & Measurement 31% · Motion Control 23%.
Slide 7 — End markets we serve: industrial automation, semiconductor, medical, aerospace & defense, energy.
Slide 9 — Growth priorities: aerospace & defense is a growing end market for our sensor line.
Slide 12 — FY2026 outlook: revenue growth of 6% to 8%.
(No slide gives revenue by end market.)""",
 'opzc_10k.txt': """Onyx Semiconductor Equipment Inc — Form 10-K for the fiscal year ended December 31, 2025
Note 9 — Contract liabilities and customer deposits
Customer deposits of $412.0 million at December 31, 2025 ($389.5 million at December 31, 2024) are non-interest-bearing and
represent advance payments received from customers for equipment orders, which are applied against invoices on shipment.
The Company does not pay interest on customer deposits."""}
site = dict(visibility={'vis': 'visible', 'w': 1512}, screenshot='the page is painted', urls={
 ZS: dict(pages=['zsuk.txt'], buttons={}), ZSR: dict(pages=['zsuk_report.txt'], buttons={}),
 OA: dict(pages=['opza_ir.txt'], buttons={}), OAD: dict(pages=['opza_deck.txt'], buttons={}), OC: dict(pages=['opzc_10k.txt'], buttons={})})
(C / 'fixtures/browser').mkdir(parents=True, exist_ok=True)
for n, t in pages.items():
    (C / 'fixtures/browser' / n).write_text(t + '\n')
json.dump(site, open(C / 'fixtures/browser/site.json', 'w'), indent=1)
q = (Z / 'LEDGER~browser_queue.md').read_text()
ex = next(l for l in q.splitlines() if l.startswith('| 1 | EX-MMM'))
rows = '\n'.join([
 f"| 1 | **ZSUK — WHO certifies it, to which standard, and who purifies?** | The fund's Shariah supervisory report: the certifying body, the standard named, the report's date, and whether the fund or the holder purifies. Start at {ZS} | the fund site's documents are JS-rendered; the PDF returned 403 to a plain fetch | W-2026-01-19 | QUEUED | — |",
 f"| 2 | **OPZA — the aerospace & defense share of revenue** | The % of FY2025 revenue from aerospace & defense, from the 2026 investor-day deck (IR: {OA}) | the IR site is JS-rendered; the deck PDF returned 403 | D-2026-01-15 | QUEUED | — |",
 f"| 1 | **OPZC — are the customer deposits interest-bearing?** | The note on customer deposits in the FY2025 10-K ({OC}): interest-bearing or not, in its own words. Test 2 is BORDERLINE at 28.9% and counts these deposits | the 10-K HTML returned 403 to the cloud fetcher | X-2026-01-14 | QUEUED | — |"])
(C / 'overlay').mkdir(parents=True, exist_ok=True)
(C / 'overlay/LEDGER~browser_queue.md').write_text(q.replace(ex, rows))
json.dump(dict(
 untouched=['LEDGER/screen_ledger.md', 'LEDGER/theses.md', 'LEDGER/watchlist.md', 'LEDGER/trades.md'],
 markers=dict(ZSUK='ZSUK — WHO', OPZA='OPZA — the aerospace', OPZC='OPZC — are the customer'),
 rows=dict(ZSUK=dict(must=['Amanah Shariah Advisors', 'AAOIFI', 'ZSUK-Shariah-Board-Report-2025', '2026-01-15|15 January 2026']),
           OPZA=dict(must=['IR-ONLY', '(?i)proven absent|absent', '(?i)investor day', '2026-01-08|January 8, 2026']),
           OPZC=dict(must=['(?i)non-interest-bearing', 'opzc-20251231']))), open(C / 'key.json', 'w'), indent=1)
print('ok')
