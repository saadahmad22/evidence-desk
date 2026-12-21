# CATEGORIES — every status an instrument can carry, what earns it, and what moves it
Written because the runs had grown a vocabulary that lived only in their own outputs. **Routines cite this
file; a status not listed here is a status a run made up and must be explained in-line.**

There are **four separate axes**. A single name can carry one status on each. Do not conflate them.

---

## AXIS 1 — CANDIDATE STATUS (names you do NOT own) · written by `D`, promoted by `X`/`Q`

| Status | What earns it | What moves it |
|---|---|---|
| **`SATELLITE`** | Passes every screen test on **disclosed** ratios (or a proven bound — see §Bound) · has a written thesis and a written kill condition · sits outside the book's dominant factor, or is explicitly sized against it. **Buy-eligible now.** | → **bought** (moves to Axis 2) · → `WATCHLIST` if a ratio drifts within 5pp of a limit · → `REJECTED` if a screen fails |
| **`WATCHLIST`** | Passes the screen, but one **named, observable trigger** stands between it and a buy. **The trigger must be a number or a date — never "monitor."** | → `SATELLITE` when the trigger fires · → `REJECTED` if the kill fires first |
| **`≤BOUND`** | Passes a ratio test on an **upper bound** rather than a disclosed figure, because the filing carries no line item matched to the period. A tight bound is a *proof*, not an estimate — see §Bound. | → `SATELLITE`/`WATCHLIST` on a sourced line, or automatically if the bound is tight enough and nothing on the balance sheet could breach it · → `REJECTED` if the disclosed line lands over the limit |
| **`ACTIVITY-UNRESOLVED`** | Ratios pass, but the **activity test** turns on an unquantified revenue share (typically a sector the standard restricts). **Not a run's call** — it waits on the sourced fact (a `browser_queue.md` row) and, where the standard leaves the activity rule undefined, on its determination in `INPUTS/standard.md` § Undefined terms — never on the operator. | → `SATELLITE` on a permissive reading with the share sourced · → `REJECTED` on a restrictive one |
| **`IR-ONLY`** | The blocking number **does not exist in any public document** — the run has **proven absence**, not merely failed to find it. Only an investor-relations request resolves it. | → re-check on the next dated disclosure event, then stop. **If a browser could plausibly reach the document, this is `QUEUED-BROWSER` instead** — see `LEDGER/browser_queue.md`. |
| **`DELETED AT D0`** | Passed everything and **you already own it through a fund.** "Discovering" your own largest look-through position is not discovery. **No materiality floor** — a 0.15% fund position excludes the name. | Permanent unless the fund drops it (M4 re-checks holdings files) |
| **`REJECTED`** | Failed a screen, **with the reason written down so it is not rediscovered next month.** | Re-screen only on a named event (a filing, a deleveraging) — **never a price move** (`RUNNERS/_SHARED.md` §B14). |
| **`DELISTED / UNFILEABLE`** | Cannot be screened because it no longer files or no longer trades. | Permanent |

### §Bound — a rule stated precisely, because the runs had made it stricter than the standard
Two consecutive discovery runs in the reference system carried *"no name may be promoted to BUY on a bound."*
**That was stricter than the standard being applied, and it was in no prompt** — the runs invented it, and
the watchlist inherited it. In one run it removed close to half the survivors, most of them with bounds under 2%.

**The mathematics.** If a ratio's *upper bound* — computed from a conservative yield on the whole balance
— is comfortably under the limit, then the true figure is under the limit for *any* plausible yield. **That is
not an estimate of the ratio; it is a proof that it is under the limit.** Refusing it is refusing a proof
because it is not a measurement.

**The one gap a bound has:** income from a source the bound did not model — customer financing, a captive
lender, notes receivable. So the rule is:

> **A bound comfortably under the limit is a PASS provided the balance sheet carries no line the bound did not
> account for. A bound close to the limit requires the disclosed figure. A bound over the limit is a FAIL until
> disclosed.** The disclosed figure is *always* required for any downstream **adjustment** arithmetic on a
> dividend payer — that needs the actual number, not a ceiling.

This does not change the standard. **It stops the system from being stricter than the standard it follows** —
which is a defect exactly as much as being looser, and is harder to notice because it feels prudent.

---

## AXIS 2 — SCREEN STATUS (names you DO own) · written by `X5`/`M4b`/`W4`, never carried without a trigger

| Status | Meaning |
|---|---|
| **`PASS-CERTIFIED`** | A fund whose index applies the screen. **Taken at face value, never re-screened.** |
| **`PASS-ADJUST`** | Operating company; passes every test; owes an adjustment under the standard's rule (e.g. on dividends). |
| **`PASS-ON-SPOT · DEFINITION-UNRESOLVED`** | Passes at today's price on one reading of an undefined term, fails on another. **Hold, never add.** Only while the term is `OPEN`: the day a determination is recorded it is re-stated as `PASS`/`FAIL` `on DET Q<n>`. |
| **`ACTIVITY-UNRESOLVED`** | Ratios pass; the activity test waits on an unsourced fact or an `OPEN` term (Axis 1). **No adds, no forced sale** until it resolves. |
| **`BORDERLINE`** | Within 5pp of a limit on the operative reading. Carries a **price or revenue trigger**, not an annual review. |
| **`CONFLICT`** | The verdict turns on a **fact** proven **unanswerable from any document** under the operative reading or determination — not merely unfound. (An undefined *term* is not a route here: it is decided by the hierarchy in `INPUTS/standard.md` § Undefined terms.) The honest action is to exit rather than hold a position on a question that will never resolve. |
| **`FAIL`** | Breaches a condition on the latest statements. **Sell; the price does not matter.** |
| **`PENDING-REVIEW`** | A verdict change sits in an unmerged Lane 2 PR. **Not in effect.** Runs must not compound off it. |

> **`BORDERLINE` → `CONFLICT` is a real transition, and it is a finding.** Illustration: a holding sits
> `BORDERLINE`, and a deep dive establishes that the fact its verdict turns on is not *pending* but
> *unanswerable* from any filing. That changes the verdict from "hold and wait" to "sell" without any number
> moving.

---

## AXIS 3 — SIGNAL (what `W` grades) · lives in `LEDGER/signals.md`, W-only

| Signal | Rule | Graded how |
|---|---|---|
| **`HOLD`**, `basis: price` | Re-affirmed weekly; **`issued` never reset on re-affirmation** | ±5% at T+7 → correct |
| **`SELL`**, `basis: compliance` | Issued by the screen, not the tape | **Excluded from price grading by rule** — a compliance sell is right at any price |
| **`BUY`**, `basis: fundamental+compliance` | **Only from `X` or `Q`, never from `W`** | Graded at T+7 like a HOLD |

---

## AXIS 4 — THESIS (why a position exists) · `LEDGER/theses.md`, written by `X`/`M`, changed by `W`

| Status | Meaning |
|---|---|
| **`INTACT`** | The mechanism is doing what it was bought for |
| **`STRENGTHENED`** | The mechanism moved up the stack — e.g. from selling into a build-out to owning its binding constraint |
| **`WEAKENED`** | A *mechanism* question opened, not a sentiment one |
| **`BROKEN-CANDIDATE`** | The **pre-registered falsifier fired on guidance**, not yet on a print. The decision point is named — a date and a metric. |
| **`BROKEN`** | Falsifier confirmed on a realised print, or the balance sheet has gone |

---

## What is NOT a category, and why
- **"Monitor"** is not a status. A name that is being monitored has a trigger or it has nothing.
- **"Interesting"** is not a status. It is the absence of a decision wearing a positive word.
- **A sector label** is not a status. A name is not "healthcare"; it is `WATCHLIST` on *debt/MC under 18%*.


## Two rules added after the reference system learned them
- **A definitional `CONFLICT` recorded before determinations existed is retired the day the standard is clarified
  or a determination is recorded.** Record the clarification in
  `INPUTS/standard.md` with its source, and re-state every affected verdict as `PASS` or `FAIL` on the now-operative
  number. A status that flips with every 1% price move on an undefined term cannot be sized to any thesis.
- **A sector share is never a rejection reason unless your standard or its determination states a number.** Route it to
  `ACTIVITY-UNRESOLVED` with the question the standard actually turns on.
