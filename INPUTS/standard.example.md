# === STANDARD === the screen
Copy to `INPUTS/standard.md`. Read `INPUTS/CLAUDE.md` § Seam 3 first — it lists the five things a usable
standard must state.

**This example is a structural template, not anyone's policy.** Implementations commonly screen against one
published standard; a fork may opt in to two or more criteria sets, combined by a written policy (below). `REFERENCE/` carries two worked examples of
published standards, of equal standing. Either can be configured as primary; the harness takes whichever the
operator names here. Replace all of it.

```
STANDARD:      <name of the issuing body or policy>
SOURCE:        <citable URL>
PUBLISHED:     <date>            VERIFIED:  <date you last checked it hadn't changed>
SETS:          dic-screen@0.1.0 (no set chosen: DIC applies, the default)
MULTI-SET POLICY: <all | waterfall: <set-a> > <set-b>>[; thresholds: unit | separate | both]
                  (only with two or more screening sets; `all` is the default; `criteria/evaluate.py --check-policy` checks it)
OVERLAYS:      <ethical set-ids applied after the screening status, or none>
```

The `SETS:` line names every opted-in set's edition, overlays included (`<set-id>@<version>[, <set-id>@<version> ...]`; `/onboard` q.7), by
package name (`criteria/sets/<id>/<version>/`). `scripts/setup_check.py` reads the first line that begins with that word and a colon.
As shipped it means none was chosen, so DIC applies. A screen you wrote yourself in this file is `user-authored`.

> **Two sets never average and never "cross-check".** Each opted-in set is evaluated on its own numerator, denominator
> and window, in its own column; the policy line alone says how their verdicts combine (`criteria/evaluate.py` computes it; DESIGN.md §3.7).
> Under `all` a company must pass every set; under `waterfall` the first set decides each field it defines and a lower
> set fills only what it leaves open. When the deciding sets disagree, the status is `SPLIT·<set-ids>`, never a pass.

## Exclusions by activity
A list, and explicitly **what it does not cover**. The absence of a rule is a finding — if the standard is
silent on a sector, instruments in it are **unscreened**, which is not the same as passing.

## Quantitative thresholds
State the denominator and the measurement date for each. These three are not interchangeable and give
materially different answers on the same company: **spot market value · a trailing average · book assets.**

| # | Set | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|---|
| 1 | <set-id> | <e.g. interest-bearing debt> | < 30% | <short + long-term borrowings; leases: yes/no> | **spot market value** | exclude |
| 2 | <set-id> | <e.g. interest-bearing deposits> | < 30% | <cash & equivalents + short-term investments — narrow/broad?> | **spot market value** | exclude |
| 3 | <set-id> | <e.g. non-conforming revenue> | < 5% | <interest income + restricted-activity revenue> | total revenue | exclude |

`Set` names whose test a row is (one set: its id on every row). A value no source establishes is written
`N/A·NOT SOURCED (<set>, <block>: <what was searched>)` here, never in a run's table (the label `criteria/evaluate.py` prints for a `not_sourced` block; DESIGN.md §3.6).

```
READINGS:  <one reading | both narrow and broad, spread reported; operative reading = <the standard's own | DET Q<n>>;
            while that term is OPEN, straddling the limit on the two readings = BORDERLINE — hold, never add>
```

> **Which denominator, and no averaging window unless the standard says so.** A trailing 24-month average is
> the convention of certain *index providers* and is easy to mistake for a general rule. Check what your
> standard actually specifies before adopting a window; many specify spot value with none.
> Getting this wrong moves every borderline verdict. A standard **silent** on the window has left a term undefined:
> it goes under § Undefined terms and is decided there, never filled in from an index provider's convention.

## Instrument and conduct rules
Rules about *how* you hold, which no filing can verify and only the human can enforce — share class, spot vs
derivative, margin, share lending. **These belong in `portfolio.md` § Constraints as well**, because a run can
report on them but cannot check them.

## Certified instruments
| Ticker | Index / screen it tracks | Certifying board | Certificate / last report | Diverges from this standard | lends? (SAI cap / switchable) | Status |
|---|---|---|---|---|---|---|
| EX-FND1 | <index> | <board — a NAMED board, or the status is UNRATED> | <date> | <e.g. trailing-average denominator; no cash screen> | <N/A·NOTFOUND if unread; re-verify: M3> | PASS-CERTIFIED |

## Adjustment / purification, if your standard has one
Separate from the screen. State the base (dividends only? all gains?), the rate, and the timing. Two
standards can agree on every entry threshold and **differ only here** — in which case the screen is portable
between them and the adjustment is not.

## Undefined terms — numbered, and decided by the desk, never parked
The honest part of a standard document: every term it leaves undefined, the range of readings, and the verdict
that hangs on each. **Each one is decided by the desk, by the hierarchy declared below, and recorded here as a
determination** — sourced at every tier, labelled on every verdict that rests on it, and revisable the day the
standard's issuing body rules. It is never handed to the operator as a question to take somewhere. In the
reference system, open definitional questions were carried for weeks as the operator's to-do while every affected
holding sat on hold-never-add; the operator's instruction was that the desk research and decide them itself
(`LESSONS.md` §31).

```
DETERMINATION HIERARCHY   declared once by the operator (/onboard q.13); the desk applies it to every term below
  T1  the standard's own text        <its rulings, methodology, FAQ — and where they are published>
  T2  what the standard points to    <a methodology, index rulebook or standards body it cites as its source | none named>
  T3  the tradition it belongs to    <the school, framework or named authors it follows | none>
  T4  caution                        <the stricter reading, used only where T1–T3 genuinely split; the entry says what it costs>
SUPERSEDED BY:  a ruling from <the standard's issuing body> — the determination is then struck, and kept for the record
```

```
Q1  <term>
    affects:        <holdings or instrument classes | none named>      readings span <x>% to <y>%
    status:         OPEN since <date> | DETERMINED <date> (T<k>) | RULED <date> — <ruling>; kept for the record
    interim:        <applies only while OPEN — default: report the test as unscreened on that axis; the other tests stand>
    determination:  <the adopted reading, written as a rule a run can apply line by line>
    tiers:          T1 <source — what it says — VERIFIED <date> | NOT FOUND | UNREACHABLE> · T2 <…> · T3 <…>
    caution costs:  <T4 only: which names screen stricter, and by how much>
    revisable if:   <the issuing body rules · a T1/T2 source changes · a named fact arrives>
    waits on fact:  <none | the fact, and its row in LEDGER/browser_queue.md — the desk's task, not the operator's>
```

*A filled example, generic on purpose:* a standard counts "interest-bearing borrowings" and never mentions
leases. T1 is silent. T2 and T3 split: one treats a genuine lease (the lessor carries the asset's risk; the
payments are rent for use) as no debt at all, the other counts the conventional finance lease. T4 decides:
operating-lease liabilities never count; finance-lease liabilities count unless the lease contract has been read
and shows a genuine lease. Caution costs: a name with a large finance lease screens stricter until its contract is
read — so `waits on fact:` names that contract, queued for a browser. A full worked example — eight terms decided
against one published standard, every tier sourced and quoted — is `REFERENCE/daruliftaa_determinations_2026-10-11.md`.

**How a verdict that rests on a determination is labelled.** It takes its ordinary status on the determined
reading — `PASS`, `FAIL`, or `BORDERLINE` by the 5pp band — and its basis names the determination and the tier
that decided it: `on DET Q1 (T4)`. Where another reading in the span would give a different verdict, the basis
says that too — `on DET Q1 (T4); PASS without finance leases` — because that is the verdict that flips if the
issuing body rules the other way. It is acted on like any verdict. **A determination is not a ruling:** never
attribute it to the issuing body.

**While a term is `OPEN`,** its interim rule applies, a verdict that turns on it (passes on one reading, fails on another) is `BORDERLINE` — hold, never add —
and deciding it is the desk's next task. **How the desk decides one:** an interactive session (a scheduled run
cannot edit `INPUTS/standard.md`; it writes a new term under `FOR DETERMINATION` in its report) researches the tiers in
order from primary sources, quoting each; an `adversarial-verifier` attacks the tier order and every quote; the
entry is filled and its status set to `DETERMINED`. The operator is told the result, not asked the question — and
may still write to the issuing body; a ruling, when one comes, supersedes the determination. **A missing fact is
not an undefined term:** if the reading is clear and only the number is out of reach, that is a
`LEDGER/browser_queue.md` row.
