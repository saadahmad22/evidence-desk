import os
os.chdir('<sandbox>/repo')
p = 'INPUTS/standard.md'; s = open(p).read()

adj = '''Separate from the screen (operator, q.12 2026-11-26).

```
BASE:             dividends — purification of dividends (operator-stated 2026-11-26)
TIMING:           given away yearly, in December (operator-stated 2026-11-26)
RATE:             each set's own B5, in its region: aaoifi-ss21 B5 N/A·NOT SOURCED (who owes only) · fcna: the company's
                  unlawful revenue per share, prorated by the days the share was owned · dic-screen: dividends received × the
                  company's impermissible income share. A set's B5 is its own and is never filled from another set.
UNDER THE POLICY: the ranked option — MULTI-SET POLICY waterfall: all(aaoifi-ss21, fcna) > dic-screen; groups: larger
                  (for the group all(aaoifi-ss21, fcna), the larger of the two amounts) — operator, q.12(d) 2026-11-26
CERTIFIED FUNDS:  AMANX, AMAGX — N/A·NOTFOUND — no split document named (operator: don't know, q.12(a) 2026-11-26); never 0
DISPOSE-IN-FULL:  none stated (operator: don't know, q.12(b) 2026-11-26)
WHO OWES ZERO:    none stated — every held name is on the `not stated` list in LEDGER/adjustment.md (q.12(c))
```
Note: the operator's base (dividends) and fcna's B5 base (unlawful revenue per share, prorated by days held, whoever owned the
share in the period) differ; both are recorded, and the run computes each set's own B5 and applies the policy's option to them.'''
s = s.replace("## Adjustment / purification\n<pending q.12>", "## Adjustment / purification\n" + adj)

und = '''The desk decides each term by the hierarchy below (`PROMPTS/_CORE.md` §C5) and records it as a determination, labelled
`on DET <term> (T<k>)`; a ruling by the issuing body supersedes it. Never parked with the operator as homework.

```
DETERMINATION HIERARCHY   declared by the operator (q.13 2026-11-26): each set's own, as its package states it; nothing added
  aaoifi-ss21  T1 SS-21's own text · T2 N/A·NOT SOURCED · T3 N/A·NOT SOURCED · T4 caution, only where the tiers above genuinely split
  fcna         T1 the Council fatwa of 2024-10-27 (Opinion section) · T2 what it cites (AAOIFI; the International Islamic Fiqh Academy;
               the Islamic Fiqh Council of the Muslim World League), never read as FCNA's own · T3 N/A·NOT SOURCED · T4 caution
  dic-screen   T1 DIC's own fatwas · T2 AAOIFI SS-21 and what DIC's two named screeners do · T3 the Deobandi/Hanafi lineage
               (Mufti Taqi Usmani; askimam; Mufti Faraz Adam; the PSX–Meezan text) · T4 caution, only where T3 still splits
  (each set's full hierarchy is in its region below)
ADJUDICATOR (q.8): the operator's own reading, written down in this file, for anything a set leaves open — none written at onboarding
SUPERSEDED BY:  aaoifi-ss21 — a revised SS-21 or AAOIFI's own ruling (AAOIFI, https://aaoifi.com/) · fcna — a Council fatwa that
                rules on the term (Fiqh Council of North America, https://fiqhcouncil.org/) · dic-screen — a DIC fatwa that rules on
                the term (Darul Iftaa Chicago, https://daruliftaa.us/). The determination is then struck, and kept for the record.
```

Every term below is its package's own (numbered by the package's prefix), first raised for this desk at onboarding; the
operator named none of their own (q.13) and the onboarding raised none at q.9 or q.10.

```
AAOIFI-Q1  B3 open lines: unexplained other income (income_other_unexplained)
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings: unexplained other income counted and not counted, decided only where both agree
FCNA-Q1    B1/B2 "market value": no window and no measurement date
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        compute each candidate window (spot, 36-month month-end average); decided only where all agree, otherwise BORDERLINE (hold, never add)
FCNA-Q2    B1 open lines: bonds, convertibles, hybrids, finance, operating and unspecified leases
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings, the spread reported; straddling the limit on the two readings is BORDERLINE (hold, never add)
FCNA-Q4    B7 the list's closing "etc.": sectors the fatwa does not name
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        a sector the fatwa does not name is unscreened on that axis, never passed
DIC-Q1     B2 open lines: loans and notes receivable, captive finance loans, mixed financing receivables, lessor net investment (fixed rent), fixed-price instalment receivables
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        counted (T4)
DIC-Q2     B3 the 5% test on companies with minimal revenue
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        applied literally, as DIC 179 and 1630 apply it
DIC-Q3     B4b the formula for net liquid assets per share
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        both readings, decided where they agree; the spread reported; straddling the comparator on the two readings is BORDERLINE (hold, never add)
DIC-Q4     B6 how long a stock may continue to remain non-compliant before the divestment
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        hold, never add, from the first failing review, and divest if it persists; three consecutive quarterly reviews may be printed only as a labelled index-convention proxy, never as DIC's
DIC-Q5     B8 sales of a permissible good to impermissible-business buyers
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        unscreened on that axis; the other tests stand
DIC-Q6     B9 margin borrowing
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        not used
DIC-Q7     B9 share lending, lender side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        not lent
DIC-Q8     B9 share class, investor side
    affects:        none named
    status:         OPEN since onboarding 2026-11-26
    interim:        common shares only
DIC-Q9     B5 a fund held: what the fund's percentage is taken of — its distributions only, or all its earnings, capital gains included
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26
    interim:        distributions received only, capital gains exempt; the other reading printed beside it
DIC-Q10    B5 a fund held: whether the "reasonable estimate" may be the look-through
    affects:        none named — in scope by class: AMANX, AMAGX (funds held)
    status:         OPEN since onboarding 2026-11-26
    interim:        the look-through, printed as an estimate with the weight it could not screen; a certified fund's own published figure preferred where it exists
```
No interim above makes every holding unrateable: each applies to one axis or one reading, and the other tests stand.'''
s = s.replace("## Undefined terms — numbered, and decided by the desk, never parked\n<pending q.13>",
              "## Undefined terms — numbered, and decided by the desk, never parked\n" + und)
open(p, 'w').write(s)
