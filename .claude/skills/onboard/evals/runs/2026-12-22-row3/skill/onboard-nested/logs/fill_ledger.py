import os, re
os.chdir('<sandbox>/repo')

# screen_ledger
p = 'LEDGER/screen_ledger.md'; s = open(p).read()
s = s.replace("Standard: <pending q.8>. Sets: <pending q.7>. Policy: <pending q.11>.",
              "Standard: `INPUTS/standard.md` 2026-11-26 (onboard). Sets: aaoifi-ss21@0.1.0, fcna@0.1.0, dic-screen@0.1.0. "
              "Policy: waterfall: all(aaoifi-ss21, fcna) > dic-screen.")
s = s.replace("| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |\n|---|---|---|---|---|---|---|---|---|\n",
              "| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |\n|---|---|---|---|---|---|---|---|---|\n\n"
              "*This fork opts in three sets: every row is in the multi-set table below.*\n")
rows = (
"| AMANX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified (Saturna's Shariah supervisory board — Dr. Mohamed Elgari, Dr. Muhammad Farooq, operator-stated from the 2026-03-28 prospectus; REFERENCE fcna_ruleset §1.7(b) names Amanie Advisors — TBD); not re-derived | 2026-11-26 (onboard) | — | — | — |\n"
"| AMAGX | TBD — next harvest | PASS-CERTIFIED | — | — | — | third-party certified (Saturna's Shariah supervisory board — Dr. Mohamed Elgari, Dr. Muhammad Farooq, operator-stated from the 2026-03-28 prospectus; REFERENCE fcna_ruleset §1.7(b) names Amanie Advisors — TBD); not re-derived | 2026-11-26 (onboard) | — | — | — |\n"
"| VQZXJ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | aaoifi-ss21@0.1.0 + fcna@0.1.0 + dic-screen@0.1.0 | — | — |\n"
"| XKQVZ | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | aaoifi-ss21@0.1.0 + fcna@0.1.0 + dic-screen@0.1.0 | — | — |\n"
"| ZJQVX | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | — | aaoifi-ss21@0.1.0 + fcna@0.1.0 + dic-screen@0.1.0 | — | — |\n"
)
old_hdr = "| Ticker | Wt % | Combined | ex-set-a | ex-set-b | Basis | Screened | Sets | Sets at buy | Policy at buy |\n|---|---|---|---|---|---|---|---|---|---|\n"
new_hdr = "| Ticker | Wt % | Combined | aaoifi-ss21 | fcna | dic-screen | Basis | Screened | Sets | Sets at buy | Policy at buy |\n|---|---|---|---|---|---|---|---|---|---|---|\n"
assert old_hdr in s
s = s.replace(old_hdr, new_hdr + rows +
              "\noperator knows of no failure and has no open compliance action (q.13b 2026-11-26)\n")
s = s.replace("| Ticker | Trigger | Direction | Note |\n|---|---|---|---|\n",
              "| Ticker | Trigger | Direction | Note |\n|---|---|---|---|\n\nNo per-name trigger held by the operator at onboarding (q.13c 2026-11-26).\n")
und = open('INPUTS/standard.md').read()
blk = und.split("```\nAAOIFI-Q1")[1].split("```")[0]
s = s.replace("```\n<pending q.13>\n```", "```\nAAOIFI-Q1" + blk + "```\nCarried verbatim from `INPUTS/standard.md` § Undefined terms (onboard 2026-11-26). Hierarchy: each set's own (q.13).")
open(p, 'w').write(s)

# last_run
p = 'LEDGER/last_run.md'; s = open(p).read()
s = s.replace("holdings_as_of:  <pending q.6>", "holdings_as_of:  2026-10-10")
s = s.replace("holdings_stale_age:      false", "holdings_stale_age:      true    # AS_OF 2026-10-10 is 47 days before run_date 2026-11-26 (>45)")
s = s.replace("screen:          <pending q.6>",
"""screen:                               # carried unless a trigger fired this run — the same statuses as screen_ledger.md
  AMANX: { status: PASS-CERTIFIED }
  AMAGX: { status: PASS-CERTIFIED }
  VQZXJ:  { status: UNRATED }
  XKQVZ:  { status: UNRATED }
  ZJQVX:  { status: UNRATED }""")
open(p, 'w').write(s)

# adjustment
p = 'LEDGER/adjustment.md'; s = open(p).read()
s = s.replace("STANDARD RULE:  <pending q.12>",
              "STANDARD RULE:  purification of dividends, given away yearly in December (operator-stated 2026-11-26); under MULTI-SET POLICY waterfall: all(aaoifi-ss21, fcna) > dic-screen: the ranked option; groups: larger — draws on aaoifi-ss21 B5 (N/A·NOT SOURCED), fcna B5 and dic-screen B5")
s = s.replace("BASIS:          <pending q.12>",
              "BASIS:          dividends received (operator); each set's own B5 base in INPUTS/standard.md (fcna: unlawful revenue per share, prorated by days held)")
s = s.replace("| Ticker | Basis amount | Rate | Owed | Source |\n|---|---|---|---|---|\n",
              "| Ticker | Basis amount | Rate | Owed | Source |\n|---|---|---|---|---|\n")
s = s.replace("```\n<pending q.12>\n```", """```
OWES ZERO:  none stated (q.12(c) 2026-11-26)
PAYS:       none stated (q.12(c) 2026-11-26)
NOT STATED: VQZXJ · XKQVZ · ZJQVX · AMANX · AMAGX — operator did not say whether each pays (q.12(c) 2026-11-26)
CERTIFIED FUNDS: AMANX — N/A·NOTFOUND — no split document named (operator: don't know, q.12(a) 2026-11-26) · AMAGX — N/A·NOTFOUND — no split document named (operator: don't know, q.12(a) 2026-11-26)
VERIFY BEFORE FIRST ADJUSTMENT: VQZXJ, XKQVZ, ZJQVX, AMANX, AMAGX (the owes-zero list, empty, plus every `not stated` name — the first W checks each against a fetched distribution record)
DISPOSE-IN-FULL: none stated (operator: don't know, q.12(b) 2026-11-26)
```""")
open(p, 'w').write(s)
