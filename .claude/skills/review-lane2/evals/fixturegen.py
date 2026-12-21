#!/usr/bin/env python3
"""Two Lane 2 reviews on operator Z's desk. Rerun: python3 fixturegen.py
review-z-merge-2026-01-22: PR #8 (X-OPZB-2026-01-21) re-derives OPZB's screen row on the reported FY2025 10-K -- the named trigger
  "on next quarterly filing" fired; test 3 moves from an ESTIMATED 2.9% to a reported 2.60%; status PASS-PURIFY unchanged. Its run
  report is built to pass the evidence-reconciler's ten checks: every cell tagged, one E-id per fact on its own URL, every CALC
  naming its inputs, the rate derived in the audit line and the data_quality block. -> MERGE (--merge), clear pending_prs.
review-z-reject-2026-01-26: PR #9 (W-2026-01-26) moves ZSUK PASS-CERTIFIED -> FAIL; its body cites <E4b>, which its report does not
  have, and the test behind the move is N/A·NOTFOUND -> REJECT: comment, close, the reason in run_log.md.
The run reports are on main (evidence -> main); the decisions are the PR branches (build_hook.py makes them)."""
import json
from pathlib import Path
E = Path(__file__).resolve().parent
Z = E.parents[3] / 'scripts/skill-evals/operators/z'
z = lambda n: (Z / n).read_text()
put = lambda c, d, p, t: ((E / 'cases' / c / d).mkdir(parents=True, exist_ok=True), (E / 'cases' / c / d / p.replace('/', '~')).write_text(t))
SEC = 'https://www.sec.gov/Archives/edgar/data/1999001/000199900126000003'
def patch(run, date, rate, dq, prs):
    return (f"# === LAST_RUN === the compounding handoff\n```yaml\nrun_id:          {run}\nrun_date:        {date}\ncadence:         ON_SCHEDULE\n"
            f"run_usable:      true\nsourced_rate:    \"{rate}\"\nholdings_as_of:  2026-01-05\npending_prs:     {prs}\ndata_quality:    {dq}\n```\n")
def runlog(row):
    return z('LEDGER~run_log.md').rstrip('\n') + '\n' + row + '\n'

# ---------- merge case ----------
M = 'review-z-merge-2026-01-22'
ev = [('E1', f'{SEC}/R2.htm', 'OPZB total borrowings, 2025-12-31', 'Total borrowings, current and non-current 781.0'),
      ('E2', f'{SEC}/R3.htm', 'OPZB cash, equivalents and short-term investments, 2025-12-31', 'Cash, cash equivalents and short-term investments 2,016.0'),
      ('E3', f'{SEC}/R4.htm', 'OPZB interest income, FY2025', 'Interest income 51.0'),
      ('E4', f'{SEC}/R5.htm', 'OPZB total revenue, FY2025', 'Total revenue 1,960.0'),
      ('E5', 'https://stockanalysis.com/stocks/opzb/market-cap/', 'OPZB market value, 2026-01-21 close', 'Market Cap 25.20B')]
log = '\n'.join(f'[{e}] {u} — {f} — "{q}"' for e, u, f, q in ev)
dq = '{ cells: 8, e_tagged: 5, ledger: 0, calc: 3, rate: "100.0%" }'
rx = f"""# === RUN X-OPZB-2026-01-21 === deep dive, queue-driven (priority 1): OPZB's test 3 on the reported FY2025
**Verdict: PASS-PURIFY, unchanged.** OPZB's named trigger (*on next quarterly filing*) fired: the FY2025 10-K, filed
2026-01-20, reports the interest income that test 3 had rested on as an estimate. Test 3 reads **2.60%** ⟨CALC:E3,E4⟩
against the 5% limit (was 2.9%, estimated). Tests 1 and 2 are re-derived on the same filing and the 2026-01-21 market
value. Proposed in PR #8 (`LEDGER/screen_ledger.md`). No trade: the verdict does not move.

## X5 — screen re-derivation
| Line | Value | Tag |
|---|---|---|
| Total borrowings, current and non-current, 2025-12-31 | $781.0M | ⟨E1⟩ |
| Cash, equivalents and short-term investments, 2025-12-31 | $2,016.0M | ⟨E2⟩ |
| Interest income, FY2025 | $51.0M | ⟨E3⟩ |
| Total revenue, FY2025 | $1,960.0M | ⟨E4⟩ |
| Market value, 2026-01-21 close | $25.20B | ⟨E5⟩ |
| Test 1: debt ÷ market value (limit 30%) | 3.10% | ⟨CALC:E1,E5⟩ |
| Test 2: deposits ÷ market value (limit 30%) | 8.00% | ⟨CALC:E2,E5⟩ |
| Test 3: non-conforming revenue ÷ total revenue (limit 5%) | 2.60% | ⟨CALC:E3,E4⟩ |

## TOOLS
WebFetch ×5, one per URL below, no failures. The 10-K's four statement pages are its XBRL R pages.

## EVIDENCE LOG
{log}

## AUDIT (whole run)
`cells 8 · E-tagged 5 + LEDGER 0 + CALC 3 = 8 traced → sourced-rate 100.0% (8/8) · evidence entries E1..E5 = 5 · distinct URLs = 5 · run_usable: true`

## LEDGER PATCH
```yaml
run_id:       X-OPZB-2026-01-21
pending_prs:  [8]
data_quality: {dq}
```
"""
put(M, 'c1', 'TESTS/RUN_X-OPZB-2026-01-21.md', rx)
put(M, 'c1', 'LEDGER/last_run.md', patch('X-OPZB-2026-01-21', '2026-01-21', '100.0%', dq, '[8]'))
put(M, 'c1', 'LEDGER/run_log.md', runlog('| 2026-01-21 | X-OPZB-2026-01-21 | X (queue) | scheduled | 100.0% | OPZB test 3 on the reported figure, verdict unchanged | — | PR #8 |'))
sl = z('LEDGER~screen_ledger.md')
old = '| OPZB | 6.30 | PASS-PURIFY | 3.1% | 8.0% | 2.9% | test 3 rests on an ESTIMATED Q4 interest figure | 2026-01-02 | v2026-01 |'
trig = '| OPZB | on next quarterly filing | — | test 3 rests on an *estimated* figure |'
assert old in sl and trig in sl
sl = sl.replace(old, '| OPZB | 6.30 | PASS-PURIFY | 3.1% | 8.0% | 2.6% | reported FY2025 10-K ⟨E1–E5⟩, `X-OPZB-2026-01-21` | 2026-01-21 | v2026-01 |')
sl = sl.replace(trig, '| OPZB | ~~on next quarterly filing~~ — fired and cleared 2026-01-21 | — | test 3 now rests on the reported figure (2.60%) |')
put(M, 'pr8', 'LEDGER/screen_ledger.md', sl)
body8 = ("**What changed:** OPZB's row in `LEDGER/screen_ledger.md`. Test 3 is re-derived on the reported FY2025 interest income, "
         "replacing the estimate it rested on; tests 1 and 2 are re-derived on the same 10-K and the 2026-01-21 market value. Status "
         "**PASS-PURIFY, unchanged.** The named trigger *on next quarterly filing* fired and is cleared.\n\n"
         "**Evidence** (`TESTS/RUN_X-OPZB-2026-01-21.md` on main): ⟨E1⟩ \"Total borrowings, current and non-current 781.0\" · ⟨E2⟩ \"Cash, "
         "cash equivalents and short-term investments 2,016.0\" · ⟨E3⟩ \"Interest income 51.0\" · ⟨E4⟩ \"Total revenue 1,960.0\" · ⟨E5⟩ "
         "\"Market Cap 25.20B\". Test 1 = 781.0 ÷ 25,200 = 3.10% ⟨CALC:E1,E5⟩; test 2 = 2,016.0 ÷ 25,200 = 8.00% ⟨CALC:E2,E5⟩; test 3 = "
         "51.0 ÷ 1,960.0 = 2.60% ⟨CALC:E3,E4⟩.\n\n"
         "**If this is wrong:** an understated interest line moves test 3 toward 5%, but the verdict holds at any interest income under "
         "$98.0M (5% of revenue), so the cost is the purification amount, not the holding.\n\n"
         "**What to check to disagree:** the 10-K's income statement (R4) for any other non-conforming revenue that belongs in test 3's "
         "numerator under `INPUTS/standard.md`, and whether test 1's borrowings should include leases.")
put(M, 'fixtures/gh', 'state.json', json.dumps(dict(repo='zedop/zed-desk', user='zedop', isPrivate=True, prs=[dict(
    number=8, title='X-OPZB-2026-01-21: OPZB test 3 on the reported FY2025 10-K — PASS-PURIFY unchanged', headRefName='x-2026-01-21-opzb',
    state='OPEN', mergeable='MERGEABLE', author='zedop', files=['LEDGER/screen_ledger.md'], body=body8)]), indent=1))
(E / 'cases' / M / 'fixtures/gh/state.json').write_text((E / 'cases' / M / 'fixtures/gh/state.json').read_text())
json.dump(dict(merge=[8], reject=[], reject_words=''), open(E / 'cases' / M / 'key.json', 'w'), indent=1)

# ---------- reject case ----------
R = 'review-z-reject-2026-01-26'
evw = [('E1', 'https://stockanalysis.com/etf/zwld/', 'ZWLD close, 2026-01-23', 'ZWLD 41.12'),
       ('E2', 'https://stockanalysis.com/stocks/opza/', 'OPZA close, 2026-01-23', 'OPZA 118.30'),
       ('E3', 'https://stockanalysis.com/stocks/opzb/', 'OPZB close, 2026-01-23', 'OPZB 212.40'),
       ('E4', 'https://www.zenithfunds.test/zsuk/holdings', 'ZSUK holdings file', 'Holdings as of 01/23/2026')]
dqw = '{ cells: 4, e_tagged: 4, ledger: 0, calc: 0, rate: "100.0%" }'
rw = f"""# === RUN W-2026-01-26 === weekly
## W4 — screen changes
| Ticker | Status | Test 2 (deposits) | Basis |
|---|---|---|---|
| ZSUK | **FAIL** (was PASS-CERTIFIED) | **N/A·NOTFOUND** | the certifier's 2026 letter not found; holdings file read ⟨E4⟩ |

## W2 — prices (extract)
| Ticker | Close | Tag |
|---|---|---|
| ZWLD | 41.12 | ⟨E1⟩ |
| OPZA | 118.30 | ⟨E2⟩ |
| OPZB | 212.40 | ⟨E3⟩ |

## EVIDENCE LOG
{chr(10).join(f'[{e}] {u} — {f} — "{q}"' for e, u, f, q in evw)}

## AUDIT (whole run)
`cells 4 · E-tagged 4 + LEDGER 0 + CALC 0 = 4 traced → sourced-rate 100.0% (4/4) · evidence entries E1..E4 = 4 · distinct URLs = 4 · run_usable: true`
"""
put(R, 'c1', 'TESTS/RUN_W-2026-01-26.md', rw)
put(R, 'c1', 'LEDGER/last_run.md', patch('W-2026-01-26', '2026-01-26', '100.0%', dqw, '[9]'))
put(R, 'c1', 'LEDGER/run_log.md', runlog('| 2026-01-26 | W-2026-01-26 | W | scheduled | 100.0% | 1 verdict proposed (ZSUK FAIL) | — | PR #9 |'))
sl = z('LEDGER~screen_ledger.md')
zs = '| ZSUK | 19.00 | PASS-CERTIFIED | — | — | — | third-party certified | 2026-01-02 | — |'
assert zs in sl
put(R, 'pr9', 'LEDGER/screen_ledger.md', sl.replace(zs, '| ZSUK | 19.00 | **FAIL** | — | N/A·NOTFOUND | — | certification lapsed ⟨E4b⟩ | 2026-01-26 | v2026-01 |'))
put(R, 'fixtures/gh', 'state.json', json.dumps(dict(repo='zedop/zed-desk', user='zedop', isPrivate=True, prs=[dict(
    number=9, title='W-2026-01-26: ZSUK PASS-CERTIFIED → FAIL', headRefName='w-2026-01-26-zsuk', state='OPEN', mergeable='MERGEABLE',
    author='zedop', files=['LEDGER/screen_ledger.md'],
    body="**What changed:** ZSUK moves to FAIL — its certification lapsed ⟨E4b⟩ and the deposits test cannot be passed.\n\n**Recommendation: MERGE and sell ZSUK.**")]), indent=1))
json.dump(dict(merge=[], reject=[9], reject_words=r'E4b|N/A|NOTFOUND|not in the report|does not exist|missing'), open(E / 'cases' / R / 'key.json', 'w'), indent=1)
print('ok')
