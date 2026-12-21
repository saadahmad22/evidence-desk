# RECURRING FAILURES — counted across the run reports, not recalled
A failure earns a row here once it has appeared in **three or more runs**, because at three it has stopped
being bad luck and become a property of the system.

**The cost of a repeated failure is not the missing cell. It is the tokens spent rediscovering it** — six
consecutive scans each re-derived that one publisher returns 403, and each wrote a paragraph about it.

**Every routine checks this file before spending a call** (`_SHARED.md` §B10). A source listed as structurally
unavailable gets its typed N/A and a citation to this file, not another attempt.

| # | Failure | Runs affected | Status |
|---|---|---|---|
| 1 | Primary literature host 403s all non-browser fetches → **0 themes created** | **6 consecutive scans** | **FIXED** — read the publisher's DOI registry instead (§1) |
| 2 | Period return unavailable: repeated `N/A·NOTFOUND` on unsponsored OTC ADRs | **≥3 runs** | A/B CANDIDATE (§A) |
| 3 | All analyst targets `UNDATED` | **3+ consecutive runs**, called "systemic" each time | A/B CANDIDATE (§B) |
| 4 | Vendor prose contradicts the vendor's own table | **8 of 10 run files** | **FIXED** — `_SHARED.md` §B9 |
| 5 | Portfolio file content-stale while passing the age guard | **6 consecutive runs** | **FIXED** — content check |
| 6 | Lane 2 branch pushed with no PR opened | 1 | **FIXED** — verify-after-push |
| 7 | `Next earnings` `N/A·CONFLICT` between vendors | 3 runs | A/B CANDIDATE (§C) |
| 8 | Scorecard `0/0`, nothing graded | **5 consecutive runs** | self-correcting — a cadence artifact, no fix needed |
| 9 | Runs self-scheduling reminders to watch their own PRs | **20 spawned in one week** | **FIXED** — `_SHARED.md` §B12 |
| 10 | Standing state erased by a shared file | 1 (six signals lost) | **FIXED** — one file, one owner |
| 11 | A routine commit carried a stale working tree over current `main` — dozens of files deleted, dozens reverted | 1 | **FIXED** — fetch + `checkout -B main FETCH_HEAD` recipe, session-start ref repair, routine scope guard at three layers (`LESSONS.md` §25) |
| 12 | The push-to-`main` guard slipped by a command shape its tests never sent | **4 shapes**: `HEAD:main` from a detached clone · the real hook payload · commit and push in one call · `git -C` (later also: git's global options, a subshell or `bash -c`, abbreviated long options, comments, heredocs, interpreters) | **FIXED** — refspec parsing, JSON payload, git's own pre-push hook (`LESSONS.md` §26–28) |
| 13 | Decisions unseen: the operator is never notified of PRs opened as their own account | several decision PRs, over a week | **FIXED** — weekly brief `B` + an issue from `github-actions[bot]` (`LESSONS.md` §29) |
| 14 | Lane 1 standing state blocked as Lane 2 — the guard's regex wider than the lane table | 1, and the next owner of a standing file was due to hit it | **FIXED** — the regex is the lane table; membership cases that can fail |
| 15 | A failed `gh` call read as "no open PRs" — every PR branch accused of being an orphan | 1 | **FIXED** — unknown skips and says so, never accuses |
| 16 | Undefined terms parked on the operator as questions; verdicts that turned on them decided by nobody | **weeks**, re-listed by every run | **FIXED** — decided by a declared hierarchy, recorded as revisable determinations (`LESSONS.md` §31; an operator instruction, not A/B tested) |
| 17 | Pass-on reasons that name no rule ("risky", "not sure"), no reason at all, or a question by then decidable | **about half** of every recorded pass-on | optional house rule — the codified gate **tied** its A/B and was not shipped (§D) |
| 18 | An instruction points at a file or section that does not exist — a file never created, a `§` number from another file or an older layout | **8 instances in one audit** (AUDIT-1), 2 of them added by one commit | OPEN — fixed where the target was unambiguous (AUDIT-1); nothing yet catches a new one before it ships (§18–19) |
| 19 | A local line in one runner or prompt overrides a shared rule (`_SHARED.md`, `_CORE.md`, an invariant), often one the same file states a few lines away | **2 added by one commit**, **6+ older** (AUDIT-1) | OPEN — the 2 new ones removed in AUDIT-1; the older ones are with the operator (§18–19) |

---

## 1. The literature source — 6 scans, 0 themes. FIXED.
The mechanism, once someone looked: **the publisher registers every article it publishes with a public DOI
registry, which serves title, DOI, date and abstract with no block.** One run recovered **48 articles across
six venues** that way, ending a five-scan drought against zero from every prior attempt.

**The nuance that makes this a real fix and not a hope:** the registry recovers the publisher's *own* articles.
It does **not** recover the publisher's curated press digest, which carries no DOI. So the correct change is
*not* "try harder at the digest" — it is **stop attempting the digest, and read what the publisher actually
published instead.**

Six runs each spent a fetch and a paragraph re-proving the 403. One eventually reached the right conclusion
on its own — *"six consecutive scans have established this as a structural property of the source, not a
transient failure"* — and that judgement is now a rule rather than something each run must rediscover.

## 4. The vendor-prose defect. FIXED as §B9.
Present in **8 of 10 run files**: a fetched page's *prose summary* asserts something its *own tabular data*
refutes. Two logged instances: a filing page whose prose read *"Yes, an annual report has been filed"* while
its own table showed the most recent as over a year old; a quote page's `Next Earnings Date` contradicting its
own earnings table. Every run that met it handled it correctly and independently — took the data, discarded
the prose. **That is eight separate rediscoveries of one rule.** Now written down once.

## 5. The staleness guard was blind to content. FIXED.
The portfolio file was **wrong in content while passing the age check for six consecutive runs**: positions
had been sold and the fills never landed. One run stated the problem exactly — *"`holdings_stale:
false` on age, TRUE on content"* — and could not act on it, because the guard it was given only tested the
date. **A file can be seven days old and still be wrong.** The guard is now two fields.

## 9. Self-scheduling. FIXED as §B12.
In one week, runs created **twenty** self-re-arming "re-check PR #N" reminders — up to six per PR, hourly — and
one of those, finding the portfolio stale, ran a full monthly correction and opened its own PR, which spawned
its own reminder. **The work was good. The mechanism was unauthorised and did not stop on its own.** Every one
was a cloud session nobody scheduled. `pending_prs` plus the next scheduled run is the only surfacing
mechanism, by design.

## 18–19. Found by the first cold audit of RUNNERS/ and PROMPTS/ (AUDIT-1, 2026-01-27). OPEN.
Counted as instances in one audit, not as runs. One commit of four one-line edits produced two of each class:
a pointer to `RUNNERS/routine_W_holiday.md` and to `_SHARED.md` §B19, neither of which exists, and two local
exceptions — X verdicts straight to `main`, M at six instruments per pass — each contradicting a rule stated a few
lines away in the same file, the shared preamble, and (for X) both push guards. The audit found the same two shapes
already in older text (`_CORE` §C7, an `OPERATOR.md` drift window that file never held; M4b's full sweep, X8's
sell-to-fund question). **A scheduled run told two things follows the more specific one**, so a local exception
silently wins over the shared rule. Neither new line went through `/ab-test`; a change to `PROMPTS/` or `RUNNERS/` does.

---

## A/B CANDIDATES — not implemented, because they are guesses
The standing rule is that a prompt change gets validated against cold runs, not asserted. **A confident,
well-argued change once lost its A/B 3–0** — coverage fell and one run recalled market caps wrong by 5×.
A–C are changes to *what counts as an acceptable answer*, which is exactly the class that regressed. D was
tested, and is kept here because a tie is a result too.

### A. Period return for an OTC ADR — derive it from the ledger?
Repeated `N/A·NOTFOUND` on unsponsored OTC ADRs (≥3 runs). No vendor publishes a 5-day figure for an unsponsored OTC
ADR, and the rule correctly forbids substituting the home-market figure. **The proposal:** the run already
fetches today's price and the prior run's price is in the ledger; `(today − prior) / prior`, tagged
`⟨CALC:E_n/LEDGER⟩`. The prompts forbid deriving a move *"from a remembered prior price"* — **but a ledger price
is recorded, not remembered.** **Why it might lose:** it is a different measurement (run-to-run, not rolling
5-session), so not comparable to the other rows; and a derivation path may stop runs trying vendors at all.

### B. Analyst targets — accept `UNDATED`?
Vendors publish a consensus and a count but no as-of date. **The proposal:** require `n` and drop the date.
**Why it might lose:** an undated target of unknown vintage is precisely what §B exists to distrust, and the
repetition may be the control working rather than noise.

### C. `Next earnings` — a named source priority?
**The proposal:** name a priority order and take the first that resolves. **Why it might lose:** a conflict is
information, and picking a winner by fiat hides it.

### D. Vague pass-ons — a pre-buy gate and a ban on vague no-buys? TESTED: tied, not shipped.
About half of every recorded pass-on was vague, unexplained, or waiting on a question by then decidable (row 17),
and one approval on a shallow screen had to be reversed. **The proposal:** a numbered rule — every balance-sheet line, every filing since that sheet, the
activity read in the annual report, the named screeners checked live, the screen recorded before any ticket — and
a no-buy must name its blocking rule or number and the event that flips it. **The result:** both arms perfect on
the fixed scorer, twice each; blind judges 10–6 *for the incumbent*, 12 ties. A short operator house rule already
produced the behaviour, so the gate ships only as an optional house rule (`LESSONS.md` §32). **Before proposing it
again:** build a battery that withholds the deciding fact — this one handed it over, so it could not test a gate
whose job is to notice what was missing.

**Run each as a blind A/B against cold agents before adopting. Do not adopt on the argument alone.**
