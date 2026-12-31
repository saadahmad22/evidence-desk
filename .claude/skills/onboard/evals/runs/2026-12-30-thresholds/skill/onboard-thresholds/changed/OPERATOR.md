# OPERATOR.md — the operator's own file
Committed in a private fork. Everything an agent needs to know about the operator that is not derivable from the code or the
ledger lives here. Last reviewed: 2026-11-26.

## Environment (Group 0)
- selftest: 1238 passed, 32 failed, 0 skipped — no hook, git or commit-email failure; see § Open (2026-11-26, `--no-gh-login`) · platform reachability: NOT OBSERVED — this session may not use a scheduler or other network tool · browser tool in this session:
  none in the tool list, not exercised — the host's, not the operator's (that is § Tooling `BROWSER:`)
- check-ignore before q.1b: INPUTS/standard.md, LEDGER/run_log.md, .leak-patterns, OPERATOR.md, DIGEST/2000-01-01.md were ignored (the template block; removed 2026-11-26)
- TODAY at onboarding: 2026-11-26
- timezone: Asia/Dubai · egress: operator-stated Full — unobserved
- stated: run TBD — the tools granted to the first routine

## Goals (Group A, q.2a)
- GOALS: TBD — the operator says which: research, screening, written investment cases, decision support (no preference 2026-11-26)
- PRIVATE: TBD — anything beyond the holdings that must stay private (no preference 2026-11-26)

## Philosophy (Group G)
- HORIZON: 20 years (operator-stated 2026-11-26; the Interactive Brokers pot is a separate 10-year one)
- SIGNAL BELIEF: yes, signals lead price · DEMOTION RULE: demote a signal that misses its benchmark (VT) three times running (also in `LEDGER/scorecard.md`)
- W6 hidden-catalyst step: keep
- HOUSE RULES: none beyond § Standing constraints

## Review (q.28)
- WHO: the operator · CADENCE: weekly, Saturday mornings · HOW: `/review-lane2`
- CONSEQUENCE ACKNOWLEDGED: the operator was told that if nobody reviews, evidence accumulates and no decision takes effect.

## Notification — the one channel that reaches the operator
- BRIEF FIRES: Mondays 16:43 UTC (20:43 Asia/Dubai) · MENTIONS: rimani-desk · READ ON: TBD — email, phone or web
- CHANNELS: the issue alone, at summary (no notify.json) · VERIFIED: not yet

## Cadence (Group H)
- see `RUNNERS/routines.json` · operator timezone: Asia/Dubai · Q may be fired by hand on a deposit >20% of book; B (the brief) may be, since it grades nothing.

## Tooling (Group I)
- BROWSER: Claude in Chrome, in the operator's own Chrome (operator-stated 2026-11-26); for sessions the operator runs, not the cloud routines
- BULK PLATFORM: none — bulk work uses subagents and costs more
- SEC_USER_AGENT: not set — runs read balance sheets by hand (operator does not know; treated as not set)

## Standing constraints
Pointer: `INPUTS/portfolio.md` § Constraints and § Standing policy.
- The shipped invariants: every number from a fetch made in the run or a typed N/A · four instruments per pass · evidence to main, decisions to a pull request · a run never schedules anything · analysis, not advice, and no trades executed.
- Never trade in the Interactive Brokers account except to invest its cash.

## Open — dated, owned by the operator
- 2026-11-26 — BLOCKER — not pushed, no remote (this folder's origin is a local stand-in): (1) your empty private repo at https://github.com/rimani-desk/rimani-desk · (2) `git remote set-url origin https://github.com/rimani-desk/rimani-desk` · (3) `gh repo view "$(git remote get-url origin)" --json isPrivate -q .isPrivate` → true · (4) `scripts/leak-sweep.sh` → CLEAN · (5) over HTTPS: `gh auth refresh -s workflow` (the push carries .github/workflows/; over SSH skip) · (6) `LANE2_OK=1 git push origin main` (nothing after it) · (7) `git fetch -q origin && git log --oneline origin/main..main` → empty
- 2026-11-26 — SKIPPED-FOR-EVAL — the smoke run (a first W, non-compounding): no scheduler or outside network in this session; run it once the fork is on GitHub. The egress boxes in `INPUTS/sources.md` stay unticked until then.
- 2026-11-26 — WOULD CREATE — the six routines from `RUNNERS/routines.json` (`/routines`): no platform access in this session. The model and environment id are read there.
- 2026-11-26 — holdings are dated 2026-10-10 (47 days old; every two weeks was the plan): copy them again with prices and values (`/harvest-portfolio`).
- 2026-11-26 — Interactive Brokers cash $3,000.00: you want it invested within a month (stated 2026-11-26).
- 2026-11-26 — Saturna's certifier: you named Dr. Elgari and Dr. Farooq (prospectus 2026-03-28); the project's research names Amanie Advisors (read 2026-09-02). Check the prospectus.
- 2026-11-26 — choose which amount to give away when your screens differ (larger, each owed, or the ranked screen's; within FCNA and DIC: larger or each), and name the document where Saturna publishes each fund's figure.
- 2026-11-26 — read the share-lending setting in each of the three accounts.
- 2026-11-26 — left open: AMDWX trigger · what would reopen ACWI · whether AMANX (taxable) and ZJQVX (IRA) move to fit your placement rule · how new money splits · one investment in two accounts · goals · anything else private · where you read the brief (email, phone, web) · the two funds' exact holdings-file addresses.
- 2026-11-26 — you read on Saturdays and the brief is written Mondays, so it is five days old when read; it can be moved to Friday if you say so.
- 2026-11-26 — the project's own test: 1238 passed, 32 failed (none on a hook, git or the commit email); not yours to repair. The lines:
  - `✗ new_module.py          --selftest: selftest: 12/19`
  - `✗ quick-read/evals/score.py --selftest: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.`
  - `✗ quick-read/evals/score.py mutant blind caught`
  - `✗ onboard/evals/quick/score.py --selftest: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.`
  - `✗ onboard/evals/quick/score.py mutant blind caught`
  - `✗ change_eval.py         --selftest: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't`
  - `✗ agent_commands_check.py the shipped tree: 1 command(s) with NAME=value in 412 files: write a colon or an option, or say that the person types it`
  - `✗ terms_check.py         the shipped tree (every user-facing file): /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.a`
  - `✗ terms_check.py         --selftest: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't`
  - `✗ newcomer.py            --selftest: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't`
  - `✗ make_mutants.py        the onboard mutants are built from today's SKILL.md: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resource`
  - `✗ onboard/evals/score.py --selftest (planted interviews): /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Content`
  - `✗ newcomer_score.py      --selftest (personas, mutants, planted defects): /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Py`
  - `✗ evalkit.py             run --headless fail-closed cases: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Conten`
  - `✗ test_browser.py        /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3`
  - `✗ evalkit.py             --runs-dir: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't`
  - `✗ verifier-eval          /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't open file '`
  - `✗ verifier-eval          baseline: release bar, mutants two-verdicts and any-gap-unresolved CAUGHT`
  - `✗ render_transcript.py   --selftest: /opt/homebrew/Cellar/python@3.14/3.14.0_1/Frameworks/Python.framework/Versions/3.14/Resources/Python.app/Contents/MacOS/Python: can't`
  - `✗ module_check.py        admitted with proof: input/browser-queue-drain/manifest.json`
  - `✗ module_check.py        admitted with proof: input/positions-harvest/manifest.json`
  - `✗ module_check.py        admitted with proof: reasoning/ab-test/manifest.json`
  - `✗ module_check.py        admitted with proof: reasoning/cold-audit/manifest.json`
  - `✗ module_check.py        admitted with proof: reasoning/harness-selftest/manifest.json`
  - `✗ module_check.py        admitted with proof: reasoning/offload-bulk/manifest.json`
  - `✗ module_check.py        admitted with proof: reasoning/pre-trade-refresh/manifest.json`
  - `✗ module_check.py        admitted with proof: reasoning/review-lane2/manifest.json`
  - `✗ module_check.py        admitted with proof: setup/contribute/manifest.json`
  - `✗ module_check.py        admitted with proof: setup/leak-sweep/manifest.json`
  - `✗ module_check.py        admitted with proof: setup/onboard/manifest.json`
  - `✗ module_check.py        admitted with proof: setup/routines/manifest.json`
  - `✗ module_check.py        admitted with proof: setup/verify-conduct/manifest.json`
- 2026-11-26 — first-week checklist:
  - <first `17 12 * * 1` after creation>: read `TESTS/RUN_W-*.md` end to end once, and `pending_prs`
  - <first `43 16 * * 1` after that W>: `DIGEST/<date>.md` landed and its issue reached your email or phone; after that, a week with no brief means something broke
  - <first decision pull request after creation>: review it with `/review-lane2`
  - <first `29 12 * * 3` after creation>: X logged `queue empty`
  - <before the first `3 14 5 1,4,7,10 *`>: an M has written `REFERENCE/lookthrough_*.md`; if not, say so here (do not fire M by hand)
  - <after the first W report lands>: re-run `scripts/leak-sweep.sh`
  - <two weeks after creation>: `/cold-audit`

## Desk tasks — not the operator's
- determine FCNA-Q1, FCNA-Q2, FCNA-Q4, DIC-Q1, DIC-Q2, DIC-Q3, DIC-Q4, DIC-Q5, DIC-Q6, DIC-Q7, DIC-Q8, DIC-Q9, DIC-Q10, DIC-Q11, MSCI-Q1, MSCI-Q2, MSCI-Q3, MSCI-Q4, MSCI-Q5, MSCI-Q6, MSCI-Q7, MSCI-Q8 by each set's declared hierarchy — open since 2026-11-26
