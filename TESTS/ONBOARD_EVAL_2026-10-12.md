# /onboard regression eval — four rounds, 2026-10-12
**Why it ran:** this release changed `/onboard` — q.13 now declares a determination hierarchy instead of naming "who
settles" undefined terms, the weekly brief (routine B) joins the cadence, coverage and first-week checklist, and the first
push of a fork now needs the human override because git's pre-push hook refuses Lane 2 files on `main`. The operator's
standing rule: every skill edit reruns the skill's eval, and a regression does not ship. The 2026-09-22 eval's answer key
was the reference operator's real data and was deleted, so this one uses a **synthetic operator**.

**The key:** a fictional operator with a *non-religious* screen — a self-written responsible-investing policy (activity
exclusions, a debt ceiling over spot market cap, a revenue test with no stated window), so the run also tests that
onboarding is standard-agnostic. Two brokers, three accounts, two uncertified funds, three operating companies, one watched
name, one rejected fund; one undefined term the operator has already decided from a sourced note (`DETERMINED (T2)`), one
open; no adjustment rule; the operator is their own issuing body. Tickers were chosen to appear nowhere in the reference
system's ledgers.

**Method, each round:** one agent runs `/onboard` in a fresh clone (a local bare repo stands in for GitHub) with the key as
the operator; a cold judge scores facts (each key answer written correctly, to the right file) and operations (would the
six routines run from a clone: nothing ignored, everything committed, self-test clean in a fresh clone, sweep CLEAN,
`routines.json` complete, the hierarchy and term statuses right, desk tasks vs operator items, notification filled, push
route stated).

| Round | Fact | Ops | What the round fixed in the skill |
|---|---|---|---|
| 1 | 95.5 | 88.9 | — (baseline). A third-party broker mention in shipped research had no adjudication default, so the fork ended NOT OPERATIONAL; q.9 never asked what a breach does; an unstated window made every company unrateable; no route for a fund no body certifies |
| 2 | 98.5 | 100 | q.32 default for third-party hits; q.9 on-breach and window-as-term; q.10 uncertified funds; q.13 operator-is-the-issuing-body branch; the Finish pushes only after a CLEAN sweep and a private remote, and COVERAGE checks `pushed:`; not-applicable forms for no adjustment / no signal belief |
| 3 | 98.5 | 100 | a no-remote private fork gets its exact push route; interims are checked against the funding rule; the timezone is asked once, in Group 0; multi-word leak patterns tolerate `_ . -`; a "none" answer leaves a trace |
| 4 | 100 | 100 | (two answer-key gaps closed, not skill changes) |

**What onboarding cannot reproduce, by design**, is unchanged from 2026-09-22: allocation targets and limits (Q's output),
operating-company verdicts with ratios, themes, theses and the look-through (run output).

**Open after round 4:** `PROMPTS/W_weekly.md` W4 has no procedure for a fund that is `UNRATED` because no body certifies it,
and no "not applicable" path when the standard has no adjustment rule. Both are prompt changes, and prompt changes ship only
after an A/B test (`LESSONS.md` §3), so they are recorded here instead of edited in.

This file holds no answers from any real operator; the key, the forks and the judges' reports were scratch files.
