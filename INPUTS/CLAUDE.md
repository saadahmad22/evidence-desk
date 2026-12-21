# The input layer — how to change what this system reads

**This is the directory most people need to modify, and the only one you should modify to make the system
yours.** Everything in `PROMPTS/` and `RUNNERS/` is written against the *interfaces* below, so if you change
an input correctly you do not have to touch a prompt.

There are exactly **four seams.** Nothing else is an input.

| Seam | File | Answers | Change it when |
|---|---|---|---|
| **1 · Positions** | `portfolio.md` | what do I hold, in what size, where | always — this is step one for everyone |
| **2 · Sources** | `sources.md` | which pages may a number come from | your vendor differs, or a fetch fails |
| **3 · Standard** | `standard.md` | what admits or excludes an instrument | you screen differently, or not at all |
| **4 · Mandate** | `sources.md` § Mandate | where do *new* candidates come from | the default universe is not yours |

Copy each `*.example.md` to the name without `.example` and edit. In this **template** the un-suffixed files (`INPUTS/portfolio.md`, `INPUTS/standard.md`, `INPUTS/sources.md`, `LEDGER/*.md`, `OPERATOR.md`, `.leak-patterns`) are gitignored so nobody's positions land here. **In your fork they must be committed** — the routines run from a clone of it and halt on a missing input — so your fork must be private, and `/onboard` (Group A q.1b) removes the marked block from `.gitignore`.
If a run finds `portfolio.md` missing it must stop and say so — it must never proceed against the example
file, whose numbers are fictional.

---

## Seam 1 · Positions — `portfolio.md`

The schema is in `portfolio.example.md`. Three rules that are not obvious:

- **This file is a hand-harvested snapshot and the runs know it.** It carries an `AS_OF` date; every routine
  prints its age and sets `holdings_stale: true` past 45 days. Do not remove that check to stop the warning.
- **It is authoritative for share counts, cost basis and account. It is NOT a price source.** Prices in it are
  historical by the time any run reads them. A run that quotes a price from this file has violated invariant 1.
- **Fund positions are not the exposure.** If you hold index funds, what you actually own is their holdings.
  See § *Look-through* below — this is the single most common way a portfolio is misunderstood.

### Automating the harvest
The default is a hand harvest from your broker's own holdings page, deliberately: **scheduled runs have no
brokerage connection**, and giving them one means giving a scheduled agent read access to your accounts.
If you automate it anyway, the contract is unchanged — the file must still carry a real `AS_OF`, and a
harvester that silently writes stale or partial holdings is worse than a human doing it monthly. Reconcile
row count *and* total value, and fail loudly on a mismatch rather than writing what you got.

### Look-through — do not skip this
If a fund is a meaningful part of the book, compute effective exposure from **the issuer's own daily holdings
file**, not a summary page. Look-through can change the answer completely: **the largest single position can
turn out to be a company never bought directly**, reaching the book only through funds — and a direct position
can be almost invisible, a rounding error next to the same name held through a large fund.
A monthly run that reasons from the visible rows is answering the wrong question. Store the working in
`REFERENCE/lookthrough_<date>.md` and cite it.

---

## Seam 2 · Sources — `sources.md`

An allowlist of page shapes, with what each one is good for and how it fails. Read that file before adding a
vendor. The rules that generalise:

- **A price and a period return are different fetches.** Weekly and YTD figures come from a *performance or
  history* page, never a spot quote, and are **never** derived by comparing today's spot to a remembered prior
  price. That derivation is how a run launders memory into a number that looks sourced.
- **Every source needs a stated failure mode.** "404 on this path shape", "403 to non-browsers",
  "paywalled" — a known failure produces a typed `N/A`, which is a *pass*. An unknown failure produces a
  guess. Write down the failures you hit; `sources.md` has the reference set.
- **One evidence id = one fact about one instrument.** Not one page. A page giving you price and market cap is
  two ids or one id cited twice, explicitly.
- **Prefer a second vendor over a judgment call.** When two figures for the same instrument conflict, fetch a
  third page. The reference runs resolved a same-vendor price conflict this way twice.

### If your runs execute in a sandbox with an egress allowlist
Every domain in `sources.md` must be on it. A missing allowlist entry does not look like a network error to a
model — it looks like a page that would not load, and a run that treats it that way will keep going and fill
the gaps. In the reference system this produced a run at **32% sourced** with an entirely plausible-looking
report; fixing the allowlist alone took the identical prompt to **88%**. If your sourced-rate is mysteriously
low, suspect egress before you suspect the prompt.

---

## Seam 3 · Standard — `standard.md`

The screen. **This is a policy document, not code, and the system does not interpret it beyond what you let
it:** the terms it leaves undefined are decided by the hierarchy you declare (item 5) and labelled as
determinations, never as the standard's own text. It must state, unambiguously:

1. **Who issued it**, with a citable URL and a date. An unattributed screen is not auditable.
2. **Every threshold, and the exact denominator.** "Debt under 30%" is not a rule. *30% of what,
   measured when?* Spot market value, a trailing average, book assets and total assets give materially
   different answers on the same company.
3. **What each threshold does when breached** — exclude, exclude-until-recheck, or admit-with-adjustment.
4. **What the standard does NOT cover.** The absence of a rule is a finding. If your standard has no rule on
   a sector, the system must report that as unscreened rather than silently passing it.
5. **Where its terms are undefined — and the order of authorities that decides them.** Number each undefined
   term, and declare once the **determination hierarchy**: the standard's own text → what it cites → the
   tradition it belongs to → caution where those genuinely split. The desk decides each term by that order and
   records it as a **determination** — sourced at every tier, labelled on every verdict that rests on it
   (`on DET Q<n>`), revisable the day the issuing body rules. Until then the term is `OPEN`, an interim rule
   applies, and an affected holding sits `BORDERLINE` — hold, never add. **A definitional question is never the
   operator's homework:** a standard can leave a term undefined across many rulings, and a question parked with a
   human leaves the holding `BORDERLINE` indefinitely on a definition rather than on arithmetic. Format and
   labelling: `standard.example.md` § Undefined terms; what a run does with each status: `PROMPTS/_CORE.md` §C5.

### Rules for any standard
- **A verdict needs its ratios.** `PASS` with `N/A` ratios is forbidden — that is the failure the whole
  contract exists to prevent. The verdict is `N/A·NOFILING`, which is not a pass.
- **Ratios computed from a price are geared to price.** If a threshold has market value in the denominator, a
  price move alone flips the verdict with no news. Say which direction, record a **named price trigger**, and
  re-evaluate on a move. A holding near the line can fail at one day's close and pass on the next day's tape;
  both readings are correct and the run reports both.
- **Certified instruments are taken at face value, not re-screened.** If a third party certifies a fund
  against your standard, screening its holdings yourself is duplicated work and invites disagreeing with a
  certification you have chosen to rely on. Mark them and move on.
- **Separate the screen from the adjustment.** Whether you may hold a thing, and what you owe if you do, are
  different questions with different rules and often different sources.

**Swapping the standard is a supported operation.** Replace `standard.md`, then grep `PROMPTS/` and
`RUNNERS/` for `standard.md` — the citing sites are few and each is a pointer, not a copy. **The shipped example
is a structural skeleton with no policy in it.** A faith-based screen, an ESG exclusion list, a mandate
restriction, or a one-line "no screen, admit everything" all satisfy the same interface. **If you have no screen, say so explicitly in `standard.md`**
rather than deleting the file — the prompts check for it, and a missing file reads as a setup error.

---

## Seam 4 · Mandate — where new candidates come from

`sources.md` § Mandate names the literature or screener the discovery prompt reads. The reference setup reads
a computing-research news feed, on an explicit thesis that research coverage leads price.

**The failure to avoid:** a discovery run can return candidates from several themes that are all downstream
of *the same* macro build-out, so every name correlates with whatever the book already holds in that build-out
and diversification measured as effective factor count barely moves. **A mandate that samples one
literature returns one factor** — so the mandate now requires a stated minimum of themes sourced outside the
core domain, and a run that cannot find them must say where it looked instead of quietly returning more of
the same. Keep that constraint when you swap the mandate; it is not about computing.

Also state your **exclusion set** — everything owned *or* watched, **including fund look-through names**.
"Discovering" a company you already own through an index fund is the most embarrassing possible output.
