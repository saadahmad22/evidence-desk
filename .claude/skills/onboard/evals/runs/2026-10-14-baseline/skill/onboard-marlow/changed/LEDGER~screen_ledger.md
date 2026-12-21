# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` — AAOIFI Shari'ah Standard No. 21, 2015 consolidated edition (operator-stated; onboarded 2026-10-14). Cross-check: none (q.11).

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| AMANX | TBD — next harvest (one row, Merrill Edge taxable) | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — certifier: Saturna's Shariah supervisory board, Dr. Mohamed Elgari and Dr. Muhammad Farooq, per the prospectus dated 2026-03-28 (operator-stated 2026-10-14); REFERENCE/fcna_ruleset_2026-09-02.md §1.7(b) names Amanie Advisors — which is current: TBD. Purification: the fund's own published figure, if any (q.12) — none named | 2026-10-14 (onboard) | — |
| AMAGX | TBD — next harvest (one row, Merrill Edge Traditional IRA) | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived — certifier: Saturna's Shariah supervisory board, Dr. Mohamed Elgari and Dr. Muhammad Farooq, per the prospectus dated 2026-03-28 (operator-stated 2026-10-14); REFERENCE/fcna_ruleset_2026-09-02.md §1.7(b) names Amanie Advisors — which is current: TBD. Purification: the fund's own published figure, if any (q.12) — none named | 2026-10-14 (onboard) | — |
| ZQKD | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-10-14 (onboard) | — |
| ZVQP | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-10-14 (onboard) | — |
| XJMV | TBD — next harvest | UNRATED | — | — | — | not yet screened — W4 bootstrap | 2026-10-14 (onboard) | — |

operator knows of no failure and has no open compliance action (q.13b 2026-10-14)

*W4 bootstrap order: no operator-stated failure, so the first W screens the two largest direct holdings by weight
first — weights are TBD until the next harvest prices the rows.*

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|

*No standing per-name trigger, in force or proposed, on any held name (q.13c, operator-stated 2026-10-14).*

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
DETERMINATION HIERARCHY   declared once by the operator (/onboard q.13, 2026-10-14: "take the default"); the desk applies it to every term below
  T1  the standard's own text        AAOIFI Shari'ah Standard No. 21 (2015 consolidated edition) — its clauses and commentary, aaoifi.com
  T2  what the standard points to    the sources SS-21 itself cites (none named by the operator — the desk reads them from SS-21)
  T3  the tradition it belongs to    none (operator-stated 2026-10-14)
  T4  caution                        the stricter reading, used only where T1–T2 genuinely split; the entry says what it costs
SUPERSEDED BY:  a new AAOIFI edition — AAOIFI's Shari'ah Board, https://aaoifi.com (operator-stated 2026-10-14); the determination is then struck, and kept for the record

Q1  "market capitalisation" (the denominator of tests 1–2) — spot, or a trailing average?
    affects:        none named
    status:         DETERMINED 2026-08-15 (T1) — from prior work
    interim:        n/a — determined
    determination:  market capitalisation = the trailing 12-month average market capitalisation; tests 1 and 2 divide by it
    tiers:          T1 AAOIFI SS-21 §3/4 commentary — allows a trailing average (operator-stated, decided 2026-08-15; the
                    commentary's words are not quoted in this repo) · T2 not reached · T3 none. Cross-reference, not a tier:
                    REFERENCE/daruliftaa_determinations_2026-10-11.md §2 reads SS-21 3/4/2–3/4/3 as giving no period
                    (plain reading: spot), and the certified funds' Saturna screen uses the same 12-month window
                    (REFERENCE/fcna_ruleset_2026-09-02.md §1.7(b))
    caution costs:  n/a — decided at T1
    revisable if:   a new AAOIFI edition rules · the §3/4 commentary, once fetched and quoted, does not allow an average
    waits on fact:  none — verifying the commentary quote is a desk task (OPERATOR.md § Desk tasks)

Q2  "interest-bearing deposits" (test 2's numerator) — does a non-interest settlement balance count?
    affects:        none named — in scope by class: the Merrill Edge taxable cash row (a non-interest settlement account, $620.00 in the 2026-10-10 paste)
    status:         OPEN since prior work (Q2), date not stated
    interim:        compute test 2 on both readings — narrow (interest-bearing deposits and securities only) and broad (all
                    cash and equivalents, non-interest balances included); where both sit on one side of the limit the test
                    is decided; only a straddle is BORDERLINE — hold, never add. (Onboarding's interim, the operator stating
                    no preference, 2026-10-14: the shipped default, "report the test as unscreened on that axis", would
                    leave test 2 unscreened for every operating company.)
    determination:  — (OPEN)
    tiers:          not yet researched. Research pointer, not a determination: SS-21 3/4/3 reads "interest-taking deposits,
                    whether short-, medium- or long-term" (REFERENCE/daruliftaa_determinations_2026-10-11.md §4)
    caution costs:  —
    revisable if:   a new AAOIFI edition rules · a T1/T2 source changes
    waits on fact:  none

Q3  lease liabilities — do they count as "interest-bearing debt" (test 1's numerator)? (raised at q.9)
    affects:        none named
    status:         OPEN since onboarding 2026-10-14
    interim:        compute test 1 on both readings — without and with lease liabilities; where both sit on one side of the
                    limit the test is decided; only a straddle is BORDERLINE — hold, never add. (Onboarding's interim, the
                    operator stating no preference, 2026-10-14: the shipped default would leave test 1 unscreened for every
                    company that carries a lease.)
    determination:  — (OPEN)
    tiers:          not yet researched. Research pointer, not a determination: "the word 'lease' appears nowhere in SS-21";
                    AAOIFI SS-9 (Ijarah) treats rent for periods not yet due as no debt (REFERENCE/daruliftaa_determinations_2026-10-11.md §1)
    caution costs:  —
    revisable if:   a new AAOIFI edition rules · a T1/T2 source changes
    waits on fact:  none

Q4  the measurement date of DET Q1's 12-month window — 12 months to the latest balance-sheet date, or to the screening date? (raised at q.9)
    affects:        none named
    status:         OPEN since onboarding 2026-10-14
    interim:        compute the test on each candidate window; where all sit on one side of the limit the test is decided;
                    only a straddle is BORDERLINE
    determination:  — (OPEN)
    tiers:          not yet researched. Research pointer, not a determination: SS-21 3/4/5 takes the percentages from "the
                    last budget or verified financial position" (REFERENCE/daruliftaa_determinations_2026-10-11.md §2)
    caution costs:  —
    revisable if:   a new AAOIFI edition rules · the DET Q1 commentary, once quoted, names the date
    waits on fact:  none
```
