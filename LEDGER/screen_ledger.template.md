# === SCREEN LEDGER === one verdict per instrument
**Lane 2 — changes here go through a pull request.** A verdict decides whether the operator may hold a thing.

Standard: `INPUTS/standard.md` <version date>. Sets: <SETS: line>. Policy: <MULTI-SET POLICY: line, or `single`>. In force since: <the day this ledger took up the sets, limits and policy named here>.

| Ticker | Wt % | Status | Test 1 | Test 2 | Test 3 | Basis | Screened | Standard |
|---|---|---|---|---|---|---|---|---|
| EX-FND1 | 40.00 | PASS-CERTIFIED | — | — | — | third-party certified; not re-derived | 2026-01-15 | — |
| EX-AAA | 5.00 | BORDERLINE | 10.0% | 20.0%–40.0% | 1.0% | test 2 turns on an undefined term — standard.md Q1 | 2026-01-15 | v2026-01 |
| EX-DDD | 5.00 | FAIL | 10.0% | 20.0% | 25.0% | fails test 3 — structural, not marginal | 2026-01-15 | v2026-01 |

## Two or more opted-in sets (`SETS:` in `INPUTS/standard.md`; `criteria/evaluate.py`, DESIGN.md §3.6-§3.7)
One column per opted-in set, overlays included, each set's verdict **alone**; `Combined` holds the policy's status token
(`SPLIT·<ids>` when the leads' classes differ); `Basis` each non-pass lead's deciding test, then each `DIFFERS` line;
`Sets` the editions now; `Sets at buy` the earliest lot's (with `+<n> lots` where a later lot's differ) and `Policy at buy`
the policy in force on that lot's date, in canonical form (`single`, `all`, `waterfall: ex-set-b > ex-set-a`, or a nested
line). Both are filled at a buy or add, never rewritten later. A pass under one set never washes into another.

| Ticker | Wt % | Combined | ex-set-a | ex-set-b | Basis | Screened | Sets | Sets at buy | Policy at buy |
|---|---|---|---|---|---|---|---|---|---|
| EX-CO4 | — | SPLIT·ex-set-a | FAIL | PASS | fails ex-set-a's illiquid floor (25.0% < 30%); ex-set-b has no such test | 2026-01-15 | ex-set-a@0.1.0 + ex-set-b@0.1.0 | — | — |
| EX-CO6 | 5.00 | PASS | FAIL | PASS | under `waterfall: ex-set-b > ex-set-a`: DIFFERS·ex-set-a:B2 (320 over 1,000 / 900 = 32.0% / 35.6%; both must be < 30%: FAIL) | 2026-01-15 | ex-set-b@0.1.0 + ex-set-a@0.1.0 | ex-set-b@0.1.0 + ex-set-a@0.1.0 | waterfall: ex-set-b > ex-set-a |

## Named triggers — the price at which a verdict flips
A ratio with market value in its denominator moves with price alone. Record the level, and **the direction**.

| Ticker | Trigger | Direction | Note |
|---|---|---|---|
| EX-CCC | $78.00 | **inverse-geared** — a *falling* price breaks it further | re-evaluate on any move; a rise repairs it |
| EX-BBB | on next quarterly filing | — | current ratio rests on an *estimated* figure |
| EX-FFF | revenue trigger, **price-insensitive** | — | a 10% revenue decline breaches test 3 at flat other income |

## Conduct rules — reportable, not verifiable
No filing settles these. From `INPUTS/portfolio.md` § Constraints, restated every run as unverified:
share class · spot vs derivative · margin · **share lending** · interest-bearing cash programs.

> **Treat ineligibility as a recurring check.** A program an account is ineligible for today can be offered
> later as the account changes. "Off because ineligible" is not the same as "off because declined."

## Undefined terms (carried from `INPUTS/standard.md`)
The desk decides each by the declared hierarchy (`PROMPTS/_CORE.md` §C5). **A question that stops being mentioned
stops being decided.**
```
Q1  <term>  affects: EX-AAA  readings span 20.0%–40.0%  status: OPEN since 2026-01-15 — interim: test 2 unscreened
Q2  <term>  affects: EX-BBB  readings span 12.0%–36.0%  status: DETERMINED 2026-01-20 (T4) — basis: test 1 on DET Q2 (T4); PASS without finance leases
```
