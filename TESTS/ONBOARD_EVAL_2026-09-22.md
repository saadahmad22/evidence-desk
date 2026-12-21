# /onboard reproducibility eval — four rounds, 2026-09-21 → 22
**Question:** given a fresh fork and the operator's real answers as an answer key, does `/onboard` reproduce a
state equivalent to the operator's actual private repo — and if not, is the gap a missing question, a missing
instruction, or the harness?

**Method, each round:** one agent plays Claude running `/onboard` in a fresh clone with the key as the
operator; two cold comparators score the result against the private repo's real files — one fact-by-fact, one
by simulating each of the five routines against the onboarded inputs; one analyst turns gaps into edits.
Gaps classified `MISSING_QUESTION` · `ANSWERED_NOT_WRITTEN` · `WRONG_FILE` · `WRITTEN_WRONG` ·
`NOT_REPRODUCIBLE_BY_DESIGN` (run output) · `KEY_GAP` (the eval's own answer key was wrong or silent).

| Round | Fact | Ops | What still stopped a run | Whose defect |
|---|---|---|---|---|
| 1 | 78 | 60 | the template's `.gitignore` hid every file a fork's routines read; ledger-template placeholders (`AAA`, `DDD`, `MMM`) were real tickers a first run would act on; the leak guard could never reach CLEAN | harness design |
| 2 | 88 | 84 | q.1b committed the operator's data and q.32 swept it with the operator's own patterns — CLEAN unreachable by construction; `<Your Desk>` survived the Finish with a ✓ | harness design |
| 3 | 88 | 82 | the skill's own pattern-rule paragraph matched the patterns it told the operator to write; the first M's look-through file landed outside the sweep's data scope | skill text |
| 4 | 91 | 91 | q.6b over-filled the leak list, which then fired on ordinary text | skill text (a round-3 edit) |
| 4 + fix | — | — | none — verified on the round-4 artifact: sweep CLEAN, push guard passes, nothing ignored, real clone URL, no placeholder, selftest 20/0 | — |

**Finding.** The *interview* reproduced the operator's state from round 1 onward and did not change in kind
afterward; every gap that stopped a run was in the harness around it — what the skill did with the answers,
not what it asked. Reasoning about the harness produced four consecutive self-inflicted defects that only a
run against real data surfaced. That is the same lesson as `LESSONS.md` §3, one level up.

**Second finding.** Several MISLEADS in round 3 were the *answer key* being wrong (a value given in the wrong
field; a status given wrong; a certification asserted without a named board). The skill wrote what it was told. The fixes made it robust to a wrong answer, not only a missing
one: each such answer now needs a named source document, or stays unverified until the first W fetches one;
`PASS-CERTIFIED` requires a named board or it is `UNRATED` with a browser-queue row.

**What onboarding cannot reproduce, by design:** allocation targets, sleeve verdicts and limits (a Q run's
output); operating-company verdicts with ratios (screens); themes, theses, run history and the look-through
(run output). The Finish says so, and the first-week checklist sequences the runs that produce them.

Round scripts and the sanitized structure are the harness's own; the answer key and ground truth were the
operator's data and were deleted after the eval.
