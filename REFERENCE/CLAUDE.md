# REFERENCE — durable research, and worked research from the reference implementation

Two kinds of thing live here.

## 1 · Research you generate
Long-lived working that runs cite but do not regenerate weekly. **Dated filenames, never overwritten** — the
value is being able to see what was believed when.

| File | What it is |
|---|---|
| `lookthrough_<date>.md` | fund look-through: effective exposure from the issuers' own holdings files |
| `standard_research_<date>.md` | how you established what your standard actually says, with citations |
| `discovery_<date>.md` | a discovery run's full working when it outgrows the run report |

## 2 · Operating vocabulary — routines cite these
| File | What it is |
|---|---|
| `categories.md` | **Every status an instrument can carry**, on four separate axes, with what earns it and what moves it. A status not listed here is one a run invented. Includes the § Bound rule — the case where runs became stricter than their own standard. |
| `recurring_failures.md` | Failures seen in **three or more runs**, with status. Routines check it before spending a call (§B10). Includes the A/B candidates that are deliberately *not* implemented because they are guesses. |

## 3 · Shipped worked research — read these as method, not as advice
Six documents from the reference implementation, two with a citations file beside them. **Portfolio content has
been removed**; what remains is research about the public world. They are here because they show what the prompts
are *for* — the machinery in `PROMPTS/` produced these, and a template with no output is hard to judge.

| File | Lines | What it demonstrates |
|---|---|---|
| `fcna_ruleset_2026-09-02.md` | ~840 | Establishing what a standards body has **actually published**, with an evidence grade on every claim and an explicit list of the places an operational parameter had to be *supplied* because no body supplied one. Also a fund-agnostic checklist for testing any ETF against that standard. |
| `fcna_critique_2026-09-02.md` | ~135 | An **adversarial critique of the document above** — what it got wrong, what it over-claimed, what it left unresolved. Written to attack the work, not defend it. |
| `daruliftaa_chicago_standard_2026-09-03.md` | ~165 | Reconstructing a screen from a scholar's **complete published corpus** (1,513 rulings) when no single document states it. The valuable output is the map of what is *undefined*. |
| `daruliftaa_scholar_answers_2026-09-21.md` + `daruliftaa_scholar_citations.json` | ~55 | Sixteen screening questions answered from the same corpus, with the other worked standard's position beside each. Every quote is a URL + verbatim pair the citations file lets `scripts/verify_citations.py` re-fetch. |
| `daruliftaa_determinations_2026-10-11.md` + `daruliftaa_determinations_citations.json` | ~635 | **Deciding** the terms that map left undefined — leases, averaging, hybrids, deposits, defence, fractional shares, illiquid assets, gains — by a declared four-tier hierarchy (the standard's text → what it cites → its tradition → caution). Each determination names its sources at every tier, the split it resolves, what caution costs, and the text that would revise it. **The worked example of `INPUTS/standard.md` § Undefined terms.** Also: the three routes by which cash fails a screen, dated changes to the index methodologies, and corrections to the documents above. |
| `acm_discovery_2026-09-03.md` | ~875 | A discovery run: themes from primary research literature, second-order company mapping, screening, and an honest self-assessment that the run **failed its own diversification goal** because every theme traced to one macro driver. |

### What to take from them
- **`NOT FOUND` is a finding, not a gap in effort.** All of them use it as a first-class result. Most of the value
  in the standards work is the enumeration of what nobody has published.
- **Then decide what nobody published — by a declared order, out loud.** The determinations document does not
  park an undefined term until someone answers; it runs a fixed hierarchy, uses caution only where the sources
  genuinely split, and says what each caution costs. Before it, definitional questions sat for weeks as the
  operator's to-do while every affected holding was frozen at hold-never-add.
- **Check a quote exactly, not approximately.** A citation checker that matches a third of a quote's 6-word
  windows passed a spliced quote as verified (determinations, correction 1). Anything inside quotation marks also
  gets an exact-substring check.
- **Grade your evidence explicitly.** `VERIFIED` (primary document retrieved and quoted) / `REPORTED` (secondary,
  or one body characterising another) / `UNVERIFIED` / `NOT FOUND`. Ungraded research cannot be audited.
- **Critique your own output in a separate pass.** The critique document exists because the ruleset was
  believed when written; a cold adversarial read found real defects in it.
- **Report a run that failed its objective.** The discovery document says plainly that its own themes were all
  one factor. That admission is why the mandate now requires themes from outside the primary domain.

### Reading them as rulings would be a mistake
Five of these concern religious standards. They report what named bodies have published, with citations, and mark
every place a parameter had to be supplied. **They are not fatwas and not investment advice**, they may be stale,
and each one names the undefined terms its sources leave open. The
determinations document *decides* those terms only provisionally, so that a screen can run: a working rule,
labelled on every verdict that rests on it, never attributed to the issuing body, and superseded the day that
body rules. Use the *method*: declare your own hierarchy (`INPUTS/standard.md` § Undefined terms) and decide your
own terms; a ruling from the issuing body supersedes any determination.

## Rules
1. **Cite primary sources, quoted.** Research that summarises without quoting cannot be checked.
2. **Date every claim, and say when you last verified it still holds.** A standard's URL can change under you.
3. **When an earlier claim here turns out wrong, correct it in place and say so, with the date.** Two claims in
   the reference implementation — that several funds duplicated each other, and that a holding was
   double-counted — were confidently wrong and got repeated until someone checked them against holdings files.
   **The correction note is worth more than the original claim.**
4. **Nothing position-sized ships in a public fork.** Sizes, weights and holdings belong in `INPUTS/`, which is
   gitignored.
5. **A determination states the tier that decided it, what any caution costs, and what would revise it** — or it
   is an opinion dressed as a rule. Where an earlier document left a question open that a later one decides, the
   later one carries a dated pointer table; the earlier one keeps what was believed then.
