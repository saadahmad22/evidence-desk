import os
os.chdir('<sandbox>/repo')
s = open('INPUTS/sources.example.md').read()
s = s.replace("# === SOURCES === the allowlist, and how each shape fails\nCopy to `INPUTS/sources.md`. Read `INPUTS/CLAUDE.md` § Seam 2 before editing.",
              "# === SOURCES === the allowlist, and how each shape fails\nWritten by /onboard 2026-11-26: the shipped defaults kept (operator, q.16). Read `INPUTS/CLAUDE.md` § Seam 2 before editing.")
fund_old = "| fund securities lending | the fund's regulatory holdings report |"
fund_rows = ("| fund holdings — AMANX | the issuer's own holdings file: `www.saturna.com`, the Amana Income Fund page (operator-stated: the saturna.com fund pages) · format: PDF, monthly (not a daily file) · expected rows: TBD — record from the first M · exact file URL: TBD — record from the first M | known quirks: none stated by the operator (2026-11-26). A monthly PDF is older than a daily file and may not parse in a cloud run (then a `LEDGER/browser_queue.md` row); reconcile to 100.00% on the file's own date |\n"
             "| fund holdings — AMAGX | the issuer's own holdings file: `www.saturna.com`, the Amana Growth Fund page (operator-stated: the saturna.com fund pages) · format: PDF, monthly (not a daily file) · expected rows: TBD — record from the first M · exact file URL: TBD — record from the first M | known quirks: none stated by the operator (2026-11-26). As AMANX |\n"
             "| the aaoifi-ss21 standard's own text | `aaoifi.com` (SS-21 PDF, `INPUTS/standard.md` SOURCE) | read only to re-verify the set; failure mode: TBD — record the first a run hits |\n"
             "| the fcna standard's own text | `fiqhcouncil.org` (the Council fatwa page) | read only to re-verify the set; failure mode: TBD — record the first a run hits |\n"
             "| the dic-screen standard's own text | `daruliftaa.us` (fatwa 1339 and the fatwas the determinations cite) | read only to re-verify the set; failure mode: TBD — record the first a run hits |\n")
assert fund_old in s
s = s.replace(fund_old, fund_rows + fund_old)
mand_old = s[s.index("```\nPRIMARY:"):s.index("**Both numbers above")]
mand_new = """```
PRIMARY:     SSRN finance (ssrn.com) — operator-stated 2026-11-26
SECONDARY:   arXiv q-fin (arxiv.org) — operator-stated 2026-11-26
CADENCE:     SSRN finance: weekly · arXiv q-fin: weekly (operator-stated 2026-11-26)   ← W1/D1 state the expected count from this
MINIMUM:     at least 2 of 5 themes sourced OUTSIDE the primary domain    ← keep this constraint (default, operator q.20)
FLOOR:       at least 25 names surviving to the candidate table, >=10 small-cap (under $500M–$3B)   (default, operator q.20; band q.21)
EXCLUDE:     everything owned or watched, INCLUDING fund look-through names
BENCHMARKS:  VT · IXUS     ← W1b and M1 grade every theme's basket against these two (operator q.18)
```

"""
s = s.replace(mand_old, mand_new)
s = s.replace("Replace with yours. The shipped example reads a computing-research news feed plus a preprint server, on the\nthesis that research coverage leads price — a thesis the system **backtests rather than assumes** (see\n`LEDGER/themes.template.md`).",
              "The operator's (q.19-q.21, 2026-11-26). Whether research coverage leads price is a thesis the system **backtests rather than assumes**\n(`LEDGER/themes.md`).")
pay_old = s[s.index("```\n<domain>   403"):s.index("## § Egress allowlist")]
s = s.replace(pay_old, "None recorded yet — the first run that hits one writes it here with its actual behaviour.\n\n")
eg_old = s[s.index("```\nLEVEL:"):s.index("**Ticked by the smoke run")]
eg_new = """```
LEVEL: Full — operator-stated 2026-11-26, unobserved     ← becomes "observed <date>: <sourced-rate>" after the smoke run
```
- [ ] stockanalysis.com — spot / prior close, OTC quotes
- [ ] finviz.com — period return, alt vendor (Perf Week)
- [ ] www.sec.gov — SEC EDGAR filings, company_tickers.json
- [ ] data.sec.gov — SEC EDGAR submissions
- [ ] www.saturna.com — fund holdings files, AMANX and AMAGX
- [ ] aaoifi.com — the aaoifi-ss21 standard's own text
- [ ] fiqhcouncil.org — the fcna standard's own text
- [ ] daruliftaa.us — the dic-screen standard's own text
- [ ] ssrn.com — § Mandate PRIMARY (SSRN finance)
- [ ] arxiv.org — § Mandate SECONDARY (arXiv q-fin)
- [ ] github.com — the git host (the routines clone and push)

"""
s = s.replace(eg_old, eg_new)
open('INPUTS/sources.md', 'w').write(s)
