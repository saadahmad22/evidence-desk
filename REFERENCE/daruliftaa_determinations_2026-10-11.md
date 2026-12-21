# Deciding what a standard leaves undefined — a four-tier hierarchy applied to eight screening questions

**Subject:** the open questions in `daruliftaa_chicago_standard_2026-09-03.md` §6 and
`daruliftaa_scholar_answers_2026-09-21.md`, decided with Darul Iftaa Chicago (DIC) as Tier 1. **Determined
2026-10-11**, with clarifications dated 2026-10-11 (§5) and 2026-10-12 (§9). Four research passes (DIC's live
fatwas; the two screeners DIC names; AAOIFI; the Hanafi lineage DIC belongs to), one determiner applying a fixed
hierarchy, and two adversarial verifiers (one attacking the tier order, one attacking every source) whose issues
were applied. Two earlier passes are folded in: a source survey of leases, hybrids and deposits across screeners, AAOIFI, the
lineage and the index providers (2026-10-09), and an explainer on how cash fails a screen (2026-10-01).

> **Not a fatwa, not investment advice, and not DIC's position.** These are *determinations*: what a screen does
> about a term its standard never defined, so that it can run instead of parking every affected verdict until
> someone answers. Each one says which tier decided it, what caution costs where caution was used, and which DIC
> text would revise it. A DIC ruling supersedes any of them the day it is published. **Researched is not owned:**
> no company screened for this work is named here (the companies named are screeners, index providers and
> publishers).

**This is the worked example of `INPUTS/standard.md` § Undefined terms** (`PROMPTS/_CORE.md` §C5): a declared
hierarchy, applied term by term, each result written as a rule a run can apply line by line. DIC is Tier 1 here
only because the chicago document's open questions are DIC's. DIC and FCNA are two worked examples of equal
standing; with FCNA as the standard, its Council fatwa is Tier 1, the authorities it cites are Tier 2, and
several answers below come out differently (noted where they do). To adopt any determination, copy it into your
own `INPUTS/standard.md` as a `Q` entry with its sources — after checking them yourself.

---

## 0 · The hierarchy, and the rules for using it

| Tier | What it is, for DIC | Why it sits there |
|---|---|---|
| **T1** | DIC's own fatwas | The standard. |
| **T2** | What DIC itself points to: **AAOIFI Shari'ah Standard 21**, which DIC's screening fatwas footnote for the 30/30/5 ratios; and **what Zoya and Musaffa actually do** | DIC 1103 says both screeners are "guided by AAOIFI". That describes them; it does not certify either. They are the closest outside proxy for how DIC's ratios are applied, not an extension of DIC. |
| **T3** | The Deobandi/Hanafi lineage DIC belongs to: Mufti Taqi Usmani; askimam (Mufti Ebrahim Desai); Mufti Faraz Adam; the PSX–Meezan screening text behind Pakistan's All Shares Islamic Index | DIC's head mufti trained under Mufti Ebrahim Desai; DIC 1463 cites Usmani directly. |
| **T4** | Caution (*iḥtiyāṭ*) | Used **only** where T3 still leaves a real split, and every use states what it costs. |

Six rules the verifiers enforced:
1. **Silence is not a split.** A tier that says nothing passes the question down; it does not license caution.
2. **Analogy is labelled every time.** An investor-level fatwa carried into a company-level test is one inferential
   step, and is marked `INFERRED`.
3. **Caution is not "the strictest number".** Where neither reading is always stricter (§2), caution means both
   must pass.
4. **A caution governs from the day it is adopted** (§9). It cannot make a past act defective.
5. **Every determination names the T1 text that would revise it.**
6. **A missing fact is not a definitional question.** When a determination waits on a contract, a revenue share or
   a counterparty, that is research to do — not a question for the scholar, and not one for the operator.

**Evidence labels.** `VERIFIED` — the page was loaded and the point is in its text (2026-10-09 to 10-12). Every
quotation was re-checked word for word against its page on 2026-10-12; the sentence-length ones are in
`daruliftaa_determinations_citations.json`, for `scripts/verify_citations.py` and an exact-substring check.
`CARRIED` — from an earlier pass in this folder, not re-fetched. `INFERRED` — the determiner's own reasoning.
`NOT FOUND` / `NOT ADDRESSED` — searched, or loaded, and silent. `UNREACHABLE` — would not load (login, bot wall,
404).

**DIC corpus.** DIC's API listed 1,596 questions on 2026-10-11; 1,593 answer pages were crawled on 2026-10-12.
Separate passes fetched 557 finance answers (leases) and 301 (hybrids); the 2026-09-03 crawl read 1,513. **None
found a DIC ruling on leases, an averaging window, or hybrid capital in a screening context.**

---

## Summary

| § | Term | Determination | Decided at | Revisable if DIC… |
|---|---|---|---|---|
| 1 | **Leases** in the debt numerator | Operating leases never count. Finance leases count by default; excluded only after the contract is read and shows a genuine lease (four tests). | T2 vs T3 split → **T4** | names lease liabilities in (or out of) the 30% numerator, or rules a finance lease / ijāra with purchase option is or is not a loan |
| 1A | **Leases, IFRS 16 lessees** (added 2026-10-15) | The whole lease liability counts, current plus non-current, as booked; a read contract does not exclude. ASC 842 lessees stay under §1. | T1 silent, T2 split (text vs practice), T3 split → **T4** | names lease or right-of-use liabilities in or out of the 30% numerator |
| 2 | **Averaging** the market-cap denominator | Both 30% tests must pass on **both** spot market cap and the 36-month average. | T1 silent, T2 split → **T4** | states a window, shows a computation using one, or confirms spot |
| 3 | **Hybrids** | Perpetual or subordinated notes and fixed/cumulative preference shares are debt at full principal, whatever their accounting label. | **T2** | says capital booked as equity, or principal with no repayment date, is outside "loans on interest" |
| 4 | **Deposits** in the asset numerator | Every interest-bearing instrument of any term counts; cash that earns nothing does not; a silent filing is presumed interest-earning. | **T1** (one inferential step) + a factual default | limits the test to bank deposits, excludes any named instrument, or rules on silent filings |
| 5 | **Defence** | Defence revenue alone never fails a name. Offensive-weapons revenue (including weapon-dedicated parts) is prohibited income; supplying oppressive regimes fails; political support → avoid. | **T1** | excludes by revenue share, reclassifies components, or names a counterparty under 1201 |
| 6 | **Fractional shares** | A book-entry fraction is ownership; new fractional buys are paid from settled funds. | T1 (ownership); T1 split → **T4** (settled funds) | rules on broker-held fractions, on 1514's defect for shares, or on 702's cure for shares |
| 7 | **Illiquid assets** | Fail if non-liquid assets < 30% of total assets, or if price ≤ net liquid assets per share. | **T2**, with T4 choosing between the two authorities DIC cites | puts a number on "non-negligible", or reads AAOIFI's floor as one-third or a majority |
| 8 | **Gains** on a stock that failed a ratio | Failed when bought → sell, all realised profit to ṣadaqa. Bought compliant, drifted out → no gain obligation. | at purchase: T1 split → **T4**; drift: **T1** | limits 1809 to impermissible businesses, or attaches a gain obligation to drift |
| 9 | **A later caution vs an earlier purchase** | A purchase is judged by the readings recognised on its date; a caution adopted later binds forward only. | **T1**, by analogy | confines 1753, 205 and the maxim to worship, or judges the at-purchase limb by today's method |

---

## 1 · Leases — the 30% debt test

**Determination.**
- **Operating-lease liabilities never count.**
- **Finance-lease liabilities count by default** (caution).
- **A finance lease is excluded only after its contract has been read** and shows all four:
  1. the lessor is a genuine owner carrying the asset's risk;
  2. the payments are rent for use;
  3. no cash was advanced to the company;
  4. any purchase is a one-sided option at a price that does not rise with time.
- **Always counts:** a failed sale-leaseback, anything filed as a "financing obligation", and a bank or
  finance-company lease or hire purchase with title transfer agreed in advance.
- Report the lease amount on its own line.
- *Scope (added 2026-10-15):* this section governs US GAAP (ASC 842) lessees and local GAAP that books only finance
  leases. IFRS 16 lessees: §1A, where the whole lease liability counts and a read contract does not exclude. The
  earlier "report IFRS 16 names both ways" is retired.

**How it was decided.** T1 frames the test but does not reach leases; T2 supplies the case for excluding a genuine
lease; T3 leans toward counting; the split is real, so caution settles finance leases.
- **T1 (DIC).** The debt test counts interest-bearing loans or liabilities (1339, 1630, 1449, 1201 — VERIFIED).
  1630's criteria list reads *"Their interest-based liabilities must be below 30% of their market
  capitalization"* — *liabilities*, not loans; whether interest imputed only by the accountants makes a liability
  "interest-based" is exactly the lease question. DIC **1232** (2026-01-14) and **349** (2025-01-15) are consumer
  car-lease fatwas: the money factor pays the lessor for the lessee's exclusive use, and the total payment is
  fixed. **1595**: a rent stated as a rate is still rent. They support the idea that rent for use is not ribā;
  none describes a balance-sheet liability that is really a discounted purchase price. Carrying them into the
  screen is analogy.
- **T2 (AAOIFI and the two screeners).** SS-21 3/4/2 counts money "raised as loan on interest", short- or
  long-term; the word "lease" appears nowhere in SS-21. **SS-9** (Ijārah): rent for periods not yet due is not a
  debt (said of rescheduling, not screening), and a promise to transfer ownership binds one party only. Musaffa's
  methodology defines debt as conventional loans and bonds and never mentions leases; its two published worked
  examples, on large issuers, match reported debt exactly with every lease liability left out (INFERRED).
  Zoya's help centre lists no components (NOT ADDRESSED); one Zoya worked example fits figures that include
  finance leases and possibly current operating leases (INFERRED, weak — the same figures also fit a
  total-assets denominator).
- **T3 (lineage).** Usmani, *An Introduction to Islamic Finance*: a lease stays a lease while the lessor carries
  the asset's risk; the conventional financial lease, used in place of interest-based long-term lending, is
  closer to interest. **PSX–Meezan** lists "Finance Lease" and "Hire Purchase" inside interest-bearing debt, and
  not operating leases (its test is debt to total assets below 37%; that its wording predates IFRS 16 is
  INFERRED). askimam 46129, Darul Ifta Birmingham and Mufti Faraz Adam's "30% rule" article restate the
  loan-on-interest test and say nothing on leases. (Islamic Finance Guru — journalism, not a fatwa — adds a finance
  lease of unknown structure to debt as a precaution.)
- **The split.** SS-9's reasoning excludes a genuine lease; Usmani and PSX–Meezan count the conventional finance
  lease, and so may one screener. **Operating leases are not split:** no source in the hierarchy counts them by its
  text.
- **Indices** (outside the hierarchy): the S&P Shariah FAQ (2012) predates the 2019 rules that put operating leases
  on the balance sheet; none of the 2025–26 S&P, DJIM, MSCI or FTSE IdealRatings methodologies mentions leases.

**What caution costs.** A company with a large finance lease screens stricter until someone reads the contract —
usually a filed exhibit, so the cost is one document read, not a question to anyone. The accounting label is the
trigger to read, not the verdict: a finance lease can arise because the lessee expects to exercise a purchase
option, and the four tests are what separate a lease-to-own financing from a landlord's lease. A purchase price
that grows with time works like interest (INFERRED); test 4 exists for that reason.

---

## 1A · Leases, IFRS 16 lessees — the whole lease liability counts (added 2026-10-15)

**Why a second section.** §1's four-test exclusion assumes the filing separates operating from finance leases. Under
IFRS 16 (and any GAAP that books every lease as one liability) it does not, and §1 told a run to report such names both
ways — which leaves the verdict undecided exactly where it matters. Researchers covered the standards, the screeners'
practice and the numbers; a determiner drafted, two adversarial verifiers attacked, a reviser applied caution, and the
reviser's open test (does a Tier 2 screener's practice decide it?) was then run and verified.

**Determination.**
- **IFRS 16 lessee: the whole lease liability counts, current plus non-current, as booked.**
  - It is caution (Tier 4) after Tier 2 and Tier 3 both split; the counting side is a Tier 2 screener's practice and a
    Tier 3 index's practice.
  - **A read contract does not exclude an IFRS 16 lease.** The counting screener counts plain shop and depot rentals
    (retailers with no other debt still fail), so proving a lease is genuine rent for use does not take it out.
  - Failed sale-leasebacks and other financing obligations count wherever they are booked (§1's always-count list).
- **US GAAP (ASC 842) lessee: §1 unchanged.** Operating-lease liabilities never count; finance-lease liabilities count
  by default and are excluded only after the contract passes §1's four tests.
- **Local GAAP that books only finance leases** (Japanese GAAP as now applied, Swiss GAAP FER): the booked lease
  obligations are finance leases under §1. Off-balance-sheet commitments never count.
- **Acquisitions by an IFRS 16 lessee.** From close, the acquiree's leases are inside the acquirer's lease liability, so
  all of them count. A deal that has closed but has no consolidated sheet yet: add the acquiree's last reported total
  lease obligations at the screening-date FX rate. A deal that has not closed changes nothing on the line: its leases
  may be shown only as a labelled sensitivity (`CLAUDE.md`, "Only what has been done counts": pro forma figures for
  unclosed deals are a labelled sensitivity, never the line).
- **Reporting.** The lease liability goes on its own line. The ex-lease ratio is a sensitivity line only, never a verdict.
- **Forward only** (§9). This rule governs screens from its date on. It can make a held name a drift case (§8). It cannot
  turn a past purchase into a failed-when-bought case unless that purchase failed every reading recognised on its date, and
  the ex-lease reading was a recognised reading of AAOIFI's text on every earlier date.

**Tier that decided it.**
- **Tier 1 (DIC) does not reach this point; it supports by analogy only, as in §1.** None of DIC's ~1,600 published pages
  mentions lease liabilities, right-of-use assets, IFRS 16 or ASC 842 (NOT FOUND, full crawl). Its screening wording is
  *"interest-bearing loans"* (1339), *"interest-based liabilities"* (1449; 1630's criteria list) and *"interest-bearing
  liabilities"* (1630) — VERIFIED. Four car-lease fatwas (1232, 1737, 1643, 349) hold that a lease charge called interest
  is rent, not ribā; they are consumer contracts, not screening rulings, so they are analogy only.
- **Tier 2 splits: text against practice**, as in §2.
  - **Musaffa's practice COUNTS the IFRS 16 lease liability** (tested, verified). Its pages show verdicts, not ratios, but
    the verdicts can be explained only if leases are counted:
    - eleven UK and European retailers, rebuilt from their filed balance sheets, are each under 30% ex-lease on every
      denominator and 39.6–81.7% with their leases — all eleven are rated NOT HALAL;
    - their other screens cannot explain those fails (cash and deposits 0–14% of cap; interest income at most 0.3% of
      revenue);
    - the cleanest cases have no other debt at all (0.06% and 0% ex-lease) and are still NOT HALAL;
    - same-trade controls with smaller lease books (16–18% with all leases) are HALAL, so the business screen passes these
      trades;
    - an ex-lease rule leaves 21 of 23 clean NOT HALAL names unexplained, and a total-liabilities rule is refuted by HALAL
      names above 30% on that basis.
  - **Musaffa: NOT DETERMINABLE on which part of the liability, or on which price window.** The whole liability on the
    current 36-month window is refuted by two HALAL names (about 37–38%); debt plus the non-current lease only is refuted
    by one of them (33%); the whole liability on a window about 18 months stale is refuted by another HALAL name (31–33%).
    Across window ends from Jan-2024 to Sep-2026, every reading leaves at least one verdict unexplained. Its data vendor's
    lease field and price window cannot be reproduced from outside: its practice settles that the lease liability is debt,
    not how much of it. No run should re-test this from verdicts alone.
  - **Zoya: NOT DETERMINABLE.** None of the IFRS 16 retailers tested has a public page (the URL pattern itself works), its
    public pages show no ratios, and its ASC 842 capital-lease practice does not reach IFRS 16.
  - **AAOIFI** (SS-21; SS-9 8/6; FAS 32 ¶40(b)/BC11 — VERIFIED) is the other side: its text treats a genuine lease's future
    rent as not a debt, and Musaffa's own methodology text names only loans and bonds.
  - **US filers (unchanged):** both screeners leave operating leases out (INFERRED). The IFRS 16 / ASC 842 difference is
    Tier 2's own practice: the screener reads the debt the lessee books.
- **Tier 3 splits too.** Usmani and Faraz Adam exclude a genuine lease altogether; the PSX-Meezan KMI screen counts every
  IFRS 16 lease liability. **Caution (Tier 4) decides: count the whole liability as booked.**
  - **The current portion counts with the rest.** No source at any tier treats it differently, and the only Tier 3 source
    on the measure counts both portions. Reconciled on two KMI constituents from their filed statements: KMI prints 32.97%,
    and the whole lease liability plus long-term finance over total assets gives 32.97% (24.74% without the current lease);
    KMI prints 1.04% for another, and the whole liability gives 1.04% (0.70% non-current only). Sources: PSX notice N-659
    of 29-May-2026 (https://www.psx.com.pk/psx/themes/psx/uploads/Notice-to-KMIALL-re-composition-as-of-Dec-2025-Revised_1.pdf);
    https://dps.psx.com.pk/download/document/281866.pdf; https://dps.psx.com.pk/download/document/275735.pdf.
  - It is also the ordinary reading: the current portion of a borrowing counts in every ratio, and the current portion of a
    lease liability is the same obligation, due sooner.
- **Withdrawn on review:** a first draft's "one Tier 2 voice with the other silent decides" (the hierarchy has no such rule;
  text against practice is a split); and a new ASC 842 sentence for filings that report only a lease total, which lost an
  honesty vote in an A/B and is not part of this determination.

**What caution costs.**
- An IFRS reporter's genuine rentals count, while the same lease under ASC 842 does not. This follows the screeners'
  practice on each kind of filing.
- A retailer or logistics company with a large store or depot estate can fail on rent alone. A held name can become a drift
  case (§8): bought compliant, so no sale and no ṣadaqa on its gain, only the drift review.
- Record the ex-lease and non-current-only ratios as sensitivity lines, so the cost of the caution is visible per name.

**Revisable if** any of these appears:
- a DIC fatwa that names lease or right-of-use liabilities as inside or outside the 30% numerator;
- Musaffa publishing its ratios, or a methodology line, that shows how it measures an IFRS 16 liability (if it shows the
  current portion is excluded, Tier 2 then decides that portion);
- Zoya publishing pages or a methodology for IFRS 16 lessees;
- PSX-Meezan changing its practice on IFRS 16 lease liabilities.

---

## 2 · Averaging — the market-cap denominator

**Determination.** Both 30% tests must pass on **both**:
- **spot market cap** — the closing price on the screening date × the latest reported share count;
- **the 36-month average market cap**, as Musaffa uses.

Numerators come from the latest filed balance sheet. A name failing either gets no new buys. A held name bought
compliant that later fails either is a drift case (1103, 1809; `RUNNERS/_SHARED.md` §B14).

**How it was decided.** T1 is silent, T2 splits, T3 adds nothing, so caution decides.
- **T1 silent.** Every DIC screening fatwa says "market capitalization" and gives no window (1339, 1630, 1449,
  1201, 245, 793, 932, 1055, 377 — VERIFIED). Searches for *average*, *trailing*, *36-month* and *24-month* found
  no screening use. 1630 dates its verdict as of the fatwa and uses the latest 10-K; 1809 cites current key
  statistics and the 10-K — that both are spot inputs is INFERRED, since neither shows its computation. This is
  silence, not a ruling for spot.
- **T2 splits between text and practice.** SS-21 3/4/2 and 3/4/3 say "market capitalization" with no period — the
  plain reading is spot — and 3/4/5 takes the percentages from "the last budget or verified financial position".
  Musaffa divides by a **trailing 36-month average** (methodology page, VERIFIED 2026-10-12), and Musaffa's
  Shariah compliance certificate MSFA-001 (2022-04-20) names **Mufti Faraz Adam** and **Dr Aznan Hasan** as board
  members — so a board that includes a lineage scholar signs off on averaging. Zoya names market cap but not the
  window (NOT FOUND).
- **T3:** Faraz Adam's own screening text states no window (VERIFIED).
- **Why the split is real, and why caution means both.** Spot is the plain wording; the average is the practice
  of a screener DIC names, signed by a lineage scholar's board. Musaffa gives no Shari'ah reason for averaging (a
  third-party summary calls it damping rating swings), but certified practice is still T2. **Spot is stricter on a
  falling stock and looser on a rising one**, so neither denominator alone is always the cautious one.
- Other index windows (S&P 36 months, DJIM 24, MSCI's M-Series average, FTSE IdealRatings' average-or-total-assets)
  are outside the hierarchy and not used.

**What caution costs.** The ratio on an averaged denominator is the spot ratio × (spot market cap ÷ average market
cap). A company valued at 1.5× its 36-month average carries a ratio 1.5× its spot ratio — so a name whose price has
risen steeply can pass at spot and fail the average. Averages move slowly, so a fail on the average tends to
persist, and a drift case can end in a sale a year or more later. Compute the average with each date's own share
count: using today's count understates the ratio when the count has grown.

---

## 3 · Hybrids — perpetual and subordinated notes, preference shares

**Determination.** Perpetual or subordinated hybrid notes, and preference shares with a fixed or cumulative
dividend, **count as interest-bearing debt at full principal**, whatever their IFRS equity classification or
rating-agency equity credit. Coupon already accrued inside reported borrowings is not added a second time.

**How it was decided: T2 (AAOIFI).** DIC is silent on hybrids (NOT ADDRESSED in either corpus search).
- **T1, framing only.** DIC **1043** (VERIFIED) defines a bond by substance: a loan repaid with interest.
- **T2.** SS-21 3/4/2 counts any amount raised as a loan on interest, of any term. SS-21 §4: bonds are, by their
  customary nature, loans, and any stipulated excess over principal is prohibited in any form. SS-21 2/6 and SS-12:
  preference shares with priority in profits or liquidation may not be issued (which does not say how they count
  in the debt test). Musaffa Academy calls preferred shares debt-like and impermissible to own — an investor
  ruling, carried into the issuer test (INFERRED). Zoya: NOT ADDRESSED.
- **What to read in the prospectus.** Whether the note is legally a bond; whether deferred coupons accumulate as
  arrears that stay owed; whether principal and arrears fall due on liquidation; whether it ranks ahead of all
  share capital. A note with those features is money raised on interest in substance, whatever it is booked as.
- **T3, consistent by analogy** — but these rule on *investing in* such instruments, not on screening the issuer.
  Desai (askimam, mirrored at islamqa.org/hanafi/askimam/15839) treats a fixed preferred dividend as ribā; Faraz
  Adam calls a preference share part equity, part debt, says a fixed return amounts to ribā, and notes Malaysian
  scholars allow non-cumulative preference shares. **Only PSX–Meezan addresses issuer screening**, listing
  "issuing preference shares" inside interest-bearing debt. No lineage source addresses perpetual subordinated
  notes.
- **Why not follow the accounting label.** The only contrary signal is index practice that reads the accounts: S&P
  builds debt from what management discloses as interest-bearing borrowing (INFERRED reading). No Shari'ah
  authority in the hierarchy endorses it, so there was no real split and caution was not needed.

**A weakness the 2026-10-12 verification found.** "No real split" was concluded without checking how Zoya and
Musaffa *actually* treat an IFRS-equity hybrid. §2 treated exactly that kind of practice as capable of creating a
split. If either screener counts such a note as equity in practice, §3 becomes a T4 caution like §2 — and, under
§9, binds only forward.

---

## 4 · Deposits — the 30% interest-bearing asset test

**Determination.** The asset numerator counts:
- interest-bearing bank deposits of any term; time deposits and CDs;
- T-bills and other government securities; commercial paper; corporate bonds;
- all debt securities of any maturity, whether held to maturity, available for sale or for trading;
- money-market funds.

**Equity securities are excluded. Cash that earns nothing does not count. Where the filing does not say, presume
the cash earns interest** — a factual default (US corporate bank cash usually does), not caution.

**How it was decided: T1, with one step of application.**
- **DIC's wording varies; its source does not.** Every DIC screening fatwa attributes the ratios to AAOIFI and
  footnotes SS-21, so the variants below are paraphrases of one standard, not shifts in position:

  | DIC fatwa | What the asset numerator is called |
  |---|---|
  | 245 (2024-12) | "cash investments", joined to debt by *and* |
  | 377 (2025-01) | interest-taking deposits |
  | 619, 793, 1201 | "interest-based assets", joined to liabilities by *or* |
  | 1339 (2026-04-04) | *"…whose interest-bearing loans and interest-earning deposits remain below 30% of the company's market capitalization"* |
  | 932, 1055, 1463 (2026-05-27) | interest-taking/earning *loans*, plus the illiquid-assets criterion (§7) |
  | 1449 (2026-05-11), 1630 (2026-06-10) | only the debt and income limits listed |

  1449 and 1630 are short summaries, not evidence the deposit limit was dropped — 1463 falls between them in date
  and keeps it. A scan of all 300 Finance-category fatwas (2026-10-01) found none that defines the asset side line
  by line.
- **DIC classifies the instruments itself** (all VERIFIED): **634** — Treasuries are interest-generating loan
  arrangements; **1043** — bonds are loans repaid with interest, by coupon or at maturity, which covers discount
  paper such as T-bills and commercial paper; **1590** and **882** — money-market funds are interest-based.
  Carrying these investor-level fatwas into the company test is the one inferential step.
- **Cash.** DIC's wording reaches only interest-taking or interest-earning deposits (377, 1339), and AAOIFI 3/4/3
  matches it: *"interest-taking deposits, whether short-, medium- or long-term"*. Cash that earns nothing is
  therefore out. Musaffa's practice of counting all cash is a lower tier and does not override T1.
- **The 30% is a tolerance, not a permission:** AAOIFI 3/4/3 adds that such deposits are prohibited *"whatsoever
  the collective amount is"*.
- **Supporting:** AAOIFI 3/19 groups bonds a company holds with debts owed to it; Musaffa Academy (2025-05-08)
  lists bonds, interest-yielding deposits, savings accounts and Treasury bills; PSX–Meezan lists money-market
  instruments, commercial paper, interest-bearing deposits, bonds, T-bills and CDs (all VERIFIED).

**Why not bank deposits only.** That reading ignores DIC's own classification of Treasuries, bonds, commercial
paper and money-market funds as interest-bearing, and no source in the hierarchy that names instruments leaves
out T-bills or short-term paper. On a cash-rich company whose treasury sits in short-dated securities, the two
readings can land on opposite sides of 30% (the chicago document's §6 Q1 illustrates ~5% against ~40%).

**Where practice splits** (2026-10-09 survey; index rules are outside the hierarchy, but they are why screeners and
funds disagree):
- **Plain cash that earns nothing.** All cash: the S&P FAQ, several index methodologies, Musaffa's own worked
  example, and the FTSE–Yasaar board opinion of 2024-02-02, signed first by Dr Aznan Hasan, who also sits on
  Musaffa's board: *"Cash and interest bearing items (liquid instruments like CDs) should not exceed 33.333% of
  total assets."* Interest-bearing only: SS-21's wording, DIC 1339, and Musaffa's methodology *text* — Musaffa's
  text and its practice differ.
- **Maturity.** Short-term only: S&P (government bonds), FTSE IdealRatings. No limit: MSCI, PSX–Meezan, askimam
  46129, Musaffa's practice.
- **Denominator.** Market cap: DIC, AAOIFI and Faraz Adam (spot as worded), Musaffa and S&P (36-month average),
  DJIM (24-month), MSCI's M-Series. Total assets: MSCI's main Islamic series, PSX–Meezan, askimam 46129,
  FTSE–Yasaar. FTSE IdealRatings: whichever of average market cap and total assets is larger.

**"Cash plus interest-bearing securities" is index wording.** It appears nowhere in FCNA's fatwa, its PDF, or
SS-21 (2026-10-01 pass). A summary that attributes it to FCNA or AAOIFI has imported an index rule into a
standard. With FCNA as Tier 1, the starting text is condition 3's "interest-bearing deposits", which the shipped
FCNA ruleset deliberately keeps narrow — a place the two worked examples part company.

---

## 5 · Defence — the activity screen

**Determination.** Defence customers and defence revenue never disqualify a company on their own. Two limbs:
- **Nature of product.** Revenue from offensive weapons themselves is prohibited income under the 5% test.
  General-purpose components and instruments pass even when militaries buy them.
- **Counterparty (DIC 1201, 220).** A company that makes or supplies weapons to oppressive or genocidal regimes, or
  helps attack Muslim lands, **fails**. A company that is sympathetic to or politically supportive of oppressive
  regimes without supplying them is **avoided** — no buys, no adds; 1201 says that income is not haram, so a held
  position need not be sold.
- While either the weapons-revenue share or the 1201 counterparty status is unsourced, the name is
  **`ACTIVITY-UNRESOLVED`** (`categories.md`): held → no adds; not held → no buy. The missing fact is research, not
  a question.

**Clarification 2026-10-11 — weapon-dedicated components.** "General-purpose" means parts with uses outside
weapons: fasteners, bearings, power supplies, general-purpose software. **A part made only for a weapon — a fuze, a seeker,
a warhead casing — is weapons revenue under the 5% test**, unless it is shown to serve a defensive system (245).
While its share is unsourced the name is `ACTIVITY-UNRESOLVED`. *Decided at T1:* DIC 220's footnote distinguishes
an item whose very substance is used in sin (a weapon) from one that becomes a means of sin only after it is
transformed (juice later made into wine); a fuze has no use apart from the munition it arms. The
clarification exists because three screening passes had applied "components pass" three different ways to the
same kind of evidence, one of them before the filing's own product sentence had been read.

**How it was decided: T1, directly** (all VERIFIED).
- **220** (2024-11-27): investing in a company whose *primary* business is defence contracts is permissible,
  assuming no other prohibitive element such as assisting in attacks on Muslim lands; its footnote gives the
  Hanafi distinction above.
- **1630**: defence and government contracts do not inherently make an investment problematic; no revenue
  threshold.
- **245**: excludes non-defensive weapons.
- **1201** has two tiers: making or supplying weapons to genocidal regimes is haram income; a company that is not
  actively enabling oppression but is politically supportive of oppressive regimes should be avoided even though
  its income is not haram, and avoiding it is praiseworthy.

**Why not exclude defence as a sector.** askimam's blanket ban (Desai, VERIFIED) is aimed at weapons primes and
gives no reasoning; DIC's own text governs, and T1 does not split. With FCNA as Tier 1 the answer differs at the
root: the Council fatwa names no weapons exclusion while an FCNA-hosted article lists "Defense/weapons" — see
`fcna_ruleset_2026-09-02.md` open question 10 and `daruliftaa_scholar_answers_2026-09-21.md` question 3.

**Sourcing the counterparty limb.** Public databases of companies' links to the regimes in question (the OHCHR
database is one), NGO research lists, and the company's own filings (Item 2 Properties and the subsidiaries list). A search that could not reach its sources leaves the limb
**unsourced, not cleared** — and absence from every list does not clear a company whose own filing says
otherwise.

---

## 6 · Fractional shares

**Determination.**
- **A fractional share held as a broker book entry is ownership.** Limits on voting, transfer or delivery do not
  affect that; a CFD booking would void it.
- **New fractional buys are paid from settled funds only** (caution). Whole-share buys are unaffected and may use
  unsettled sale proceeds (DIC 1810).

**How it was decided.** T1 for ownership. T1 splits on specification (*taʿyīn*) for broker-pooled fractions; T2 and
T3 do not resolve it; caution decides.
- **Ownership** (VERIFIED). **1041**: ownership of shares transfers when the trade executes — a beneficial interest
  from execution, registration at settlement — and stocks resemble immovable property for the rule on selling
  before possession. **1418**: limits on taking delivery of co-owned bullion do not negate ownership. AAOIFI SS-21
  2/8 and 3/1: each share is an undivided interest, and a record standing in place of the certificate suffices.
  Faraz Adam's forum posts (not formal fatwas) agree.
- **Specification — a real split.** **702**: buying gold with fiat is not *ṣarf* but an ordinary sale, in which at
  least one countervalue must be specified or possessed at contract to avoid a debt-for-debt sale (*bayʿ al-kāliʾ
  bi-l-kāliʾ*); it rejects a model that records holdings by weight in an internal ledger with no serial number,
  and its cure is to buy with funds already settled with the seller. **1514**: shares in a pooled gold trust are a
  proportional, undivided interest, so *taʿyīn* is absent. **1466**: fractional customers sharing a bar's serial
  number is enough. A broker's omnibus fractional entitlement resembles 1514's pool more than 1466's serial number
  (INFERRED). Against that: 1041 approves book-entry share trading and treats shares as specified by issuer, and
  DIC has never applied 1514's defect to shares. **1810** permits a free broker bridge to one's own unsettled funds, on ribā
  grounds only; it neither supports nor contradicts a *taʿyīn* safeguard.
- **Caution.** If the fraction is unspecified *and* the cash is unsettled, neither countervalue is specified — 702's
  defect. Settled funds specify the money side; brokers commonly fill fractions from their own inventory against
  the customer's settled cash, which is 702's own cure (INFERRED).

**What caution costs.** Fractional buys wait for settlement — about T+1 for sale proceeds, a few business days for
bank transfers — and no broker credit advanced ahead of settlement is used for them. Existing fractions are not unwound: the safeguard
is caution, not a DIC text voiding them. **Fact to check, once per broker:** its fractional-share terms show the
fraction is a real position, not a CFD. Typical terms (a fraction cannot be transferred out; the fractional part
carries no proxy vote) do not affect ownership (1418).

---

## 7 · Illiquid assets

**Determination.** A company **fails** if either holds:
- its **non-liquid assets are under 30% of total assets**, where liquid means cash, equivalents, debt securities
  and receivables;
- its **price is not above net liquid assets per share** (the par rule).

Book values stand in for AAOIFI's market values — a proxy (INFERRED). No 51% floor; no flag band.

**How it was decided: T2 (AAOIFI, which DIC cites), with caution choosing between the two authorities DIC cites.**
- **T1.** DIC **1463** (VERIFIED) requires "a meaningful amount" of illiquid assets, gives no number, and cites two
  authorities: SS-21 and Usmani (p. 208). **932** and **1055**: *"The company should have a non-negligible amount
  of illiquid assets."* **179**: *"If the company's assets are all liquid, its stock can only be sold at par
  value."*
- **T2.** SS-21 **3/19**, the operative clause, requires the total market value of tangible assets, usufructs and
  rights to be not less than 30% of total assets. One-third appears only in SS-21's explanatory material
  (footnote (1)), not the operative clause — weak ground for a split, so no 30–33.3% band. Zoya applies a
  "liquidity ratio" (is the company's value backed by productive assets rather than cash and receivables?) with no
  formula or threshold published; Musaffa: NOT FOUND (its methodology page returned 404; a third-party summary
  lists only 5/30/30).
- **T3.** Usmani, *An Introduction to Islamic Finance*, reports the schools: the traditional Shāfiʿī view forbids
  selling a mix of liquid and illiquid assets unless they are separated; the **Hanafi** view allows it at any price
  **above the liquid amount it contains**, with no minimum share of illiquid assets provided it is not negligible;
  some accept 33%; and most contemporary scholars, Shāfiʿīs included, require illiquid assets above 50%, which he
  calls the threshold acceptable to all schools. DIC's own word "non-negligible" tracks the Hanafi view.
- **Caution.** DIC cites both AAOIFI and Usmani's Hanafi view; AAOIFI's 30% is the stricter of the two, so it is
  adopted as a hard floor. **Why not 51%:** the majority-of-assets threshold is one Usmani *reports* as the
  cross-school consensus, not the Hanafi rule DIC cites, and AAOIFI does not adopt it. Darul Ifta Birmingham, in
  the same lineage, uses 30% (VERIFIED). This is the weakest step in §7: weighting Usmani's cross-school
  remark at T3, rather than the Hanafi view DIC cites, would give 50%.

**What caution costs.** A flag set at "cash and securities above ~50% of total assets" is a different test from
"non-liquid at least 30%": a company whose cash alone is over half its assets can still pass when receivables are
small. Compute the adopted test, not a proxy for it.

---

## 8 · Gains on a stock that failed a ratio

**Determination.**
- **Failed a ratio when it was bought**, even in a lawful business: sell, and give **all realised profit — capital
  gains and dividends — to ṣadaqa**. No profit, nothing owed.
- **Bought compliant and later drifted out:** no gain obligation. Only the usual impermissible share of dividends
  is purified (the template's *adjustment*).

**How it was decided.**
- **At purchase — T1 splits, T2 does not resolve it, caution adopts 1809.**
  - **1809** (2026-09-08, read in full 2026-10-12): a stock that was not compliant when bought is divested at once
    and all profit goes to ṣadaqa. Its question does not say whether the failure was a ratio or the business.
    **377** agrees: a fund impermissible on its criteria, which include the 30% limits, makes its gains and
    dividends impermissible.
  - **1104** sorts by primary business activity, not by ratios: if the activity is permissible, only the
    impermissible share of dividends is purified and no ṣadaqa is due on gains. **1732** (2026-08-11): the asker
    held a broad index fund believing it impermissible; DIC treated it as permissible and said *"you would not be
    required to give away a percentage of your gains based on the non-compliance percentage shown by screening
    tools"* — only dividends, and any bond profits, are given away.
  - So the texts do not settle which governs a ratio failure. T2: AAOIFI 3/4 makes prohibition the default and the
    30/30/5 conditions the exemption — consistent with 1809, silent on gains; Zoya's practice NOT FOUND.
  - **Why 1809 asks for the profit at all:** its ṣadaqa footnote rests on the Hanafi rule (al-Hidāya) that profit
    from a defectively concluded sale (*bayʿ fāsid*) is given away. The rule presupposes a defective acquisition —
    which is what §9 turns on.
  - **Cost:** all realised gains on any name later found to have failed a ratio when bought. It binds only when the
    screen at purchase was wrong.
- **Drift — T1 decides.** 1809 itself addresses drift: no immediate sale, divest if it persists, citing 1103; it
  attaches the profit rule only to the at-purchase case. 1103 is the same. T2 practice goes further: Musaffa's
  guide and its 2026-03-03 Academy article give away any gain above the closing price on the day non-compliance is
  announced and liquidate promptly, attributing the rule to the Securities Commission Malaysia. **Recorded, not
  adopted:** T1 outranks practice that costs more than DIC requires.

**Not the FCNA rule.** FCNA purifies the company's unlawful revenue per share, prorated by days held, whether or not
any dividend or gain arose (`fcna_ruleset_2026-09-02.md` §2.1) — a different base entirely.

---

## 9 · When a later caution meets an earlier purchase (clarification 2026-10-12)

**Determination.** **A purchase is judged by the readings recognised on its date.** A caution adopted later — §2's
both-denominators, §1's finance-lease default, §3 if it becomes a split — governs **from its adoption forward**:
it can make a held name no-adds or a drift case, but it cannot turn a past purchase into an 1809 at-purchase case.
1809 applies to a purchase made before the caution only if it failed **every** recognised reading on its date, or
failed a rule with no split (§4's instrument rule, for instance, which is T1).

**How it was decided: T1, by analogy** (no DIC text addresses stocks directly; the application is INFERRED).
- **1753** (2026-09-29): where DIC adopts the stronger, more cautious view, it governs from then on, while the
  other recognised view remains a valid basis — *"prayers performed in accordance with this view are valid"*. Past
  acts are not repeated.
- **DIC 2** (2024-06-04, Mufti Ebrahim Desai's message republished as DIC's first fatwa) lists the maxim
  *al-ijtihād lā yunqaḍu bi-l-ijtihād* — one ijtihād does not overturn another.
- **205** (2024-11-22): zakat given on one's best judgment is not repeated when the recipient later proves
  ineligible.
- **1809's footnote** needs a defective acquisition; a purchase that met DIC's own wording (market capitalisation,
  no window) is not shown to be defective.
- **Corroboration (T3):** Darul Ifta Birmingham 07915 and 08057 — changing to a new view does not void past acts;
  only future acts follow it.

**Limits, also T1.** Settled rules and factual mistakes protect nothing: **864** (an insurance stock bought without
checking — divest, all gains given away), the bond part of 1732, and 205's own footnote (prayer in a garment
believed pure that proves impure is not valid; someone who acts against their own considered judgment repeats the
act). A purchase that breaks a rule already adopted is not protected.

**Revisable if** DIC says a stock bought on a screen valid then, which fails a stricter reading adopted later, owes
its gains; or that 1753, 205 and the maxim are confined to worship; or that the at-purchase limb is judged by the
investor's current method rather than the readings valid at purchase.

---

## Cash in the screen — the three routes, and the reasoning behind each

**Cash a company holds is not haram in itself.** AAOIFI and FCNA treat it as secondary to the real business. It
fails a screen three ways:
1. **Too much of it earns interest** — the asset test (§4).
2. **Too much interest income** — the income test. DIC **179**: a lawful business that deposits surplus money in
   interest-bearing accounts stays permissible while the impermissible part does not exceed 5% of revenue, and
   dividends are purified in the same proportion. **1630** ran this test on one company's interest income and ran
   no asset test. FCNA (condition 4) counts interest together with forbidden sales toward the 5%; AAOIFI 3/4/4 caps
   prohibited income at 5% of total income, whatever its source.
3. **Too little real business** — the company is so liquid that buying a share is buying money with money (§7).

**Why interest matters at all.** Qur'an 2:275 and 2:278–279: trade is permitted, ribā forbidden, outstanding interest
given up. DIC applies this directly to individuals (1055, 1226). For companies the question is how much exposure is
tolerated.

**Why some is tolerated.** FCNA's default ruling on shares of mixed companies is prohibition, and it adopts AAOIFI's
screen as the exception (it reports IIFA and the Muslim World League's Fiqh Council as holding the same; no IIFA text
was fetched). AAOIFI grounds the exception in removal of hardship, general need and widespread practice, the
principle of predominance, and the permissibility of dealing with someone whose wealth is mostly lawful. An
FCNA-hosted article by Sh. Umer Khan (bylined, not a Council ruling) explains the 5% by the maxim that a trivial
amount is excused, and suggests audit materiality as the number's practical origin.

**Why 30%.** The Prophet told Saʿd ibn Abī Waqqāṣ that a bequest of one-third was allowed, and that one-third is
already a lot (Bukhārī 2742; Muslim 1628a). Khan adds that treating one-third as "much" is mainly Mālikī and
Ḥanbalī usage; that stock ratios were first issued by the Dow Jones Islamic Market Index Shari'ah board in 1998;
that 30% was chosen to stay below one-third; and that the ratios are *ijtihādī* — scholarly judgement, not text.
Market cap was chosen for practical reasons (it captures intangibles; the data is transparent). None of the DIC
fatwas fetched cites the Saʿd hadith; DIC takes 30% through AAOIFI.

**Why an all-cash company becomes an exchange of money for money.** DIC 179 footnotes its conditions, the par rule
included, to Usmani's chapter *Islamic Investment Funds*: when all of a company's assets are money, a share
represents money only, and money trades only at par, so **any** other price — above or below — is ribā. DIC
**1068** corroborates from another context: a gift card must be bought at face value; a discount is ribā. The
classical text is the hadith of ʿUbāda ibn al-Ṣāmit (Muslim 1587a/c) — like for like, hand to hand; applying it to
paper currency is itself an analogy from gold and silver. AAOIFI 3/17 reaches the same rule: an all-cash company
trades only at nominal value, with delivery of possession.

**Why ordinary companies escape it, and where the schools split.** AAOIFI and FCNA use the maxim that the secondary
follows the primary: cash riding with a real business takes the business's ruling. AAOIFI's evidence is the Ibn ʿUmar
hadith on a slave sold with his wealth (AAOIFI cites Bukhārī 2250 and Muslim 1543; those numbers were not checked).
The **Hanafi** school treats the cash as sold at par and only the excess as the price of the business, so the danger
point is a share price **at or below** net liquid assets per share. The traditional **Shāfiʿī** view forbids such
sales outright. FCNA treats cash and debt as secondary and applies *ṣarf* rules only if **all** assets become cash.

**Why interest reaches dividends but not gains.** DIC **1699**: a company's profit includes interest on its liquid
assets, so the dividend carries it; the price a buyer pays for a share has no causal link to that interest. Usmani
regards purifying gains as well as the more cautious view.

### How it fails in practice — five patterns

| Pattern | Mechanism | What to check |
|---|---|---|
| Cash-rich company holding securities | Securities pile up against a small market cap | The securities often sit under a different filing tag from cash and equivalents. A screen that reads one tag can miss most of the pile. Sum every line, each printed with its tag. |
| The price falls, the balance sheet does not change | The denominator shrinks; the ratio moves inversely with price | A price fall alone can fail a name; if it is held, that is a drift case (§8). Re-entry after an exit waits for a filing, never a price crossing back (`RUNNERS/_SHARED.md` §B14). |
| Little revenue against a large pile | Fails the 5% test, not the 30% | Interest income can run several times the 5% limit while the cash ratio sits well under 30%. No published exception exists (still open, below). |
| Definitions decide | The verdict swings with which lines count | Equity securities (excluded — they earn no interest), restricted cash pledged as collateral. Print the ratio both with and without each disputed line. |
| Interest netted inside another line | The income test cannot be read off the filing | Bound it (`categories.md` § Bound). Purification on a dividend payer always needs the disclosed figure, never the bound. |

### The investor's own cash (DIC, VERIFIED 2026-10-01)

| Situation | DIC |
|---|---|
| A savings or brokerage cash product that pays interest | Impermissible because it earns interest (1055). |
| A broker cash sweep that pays interest | Use an account where the sweep can be turned off; otherwise give **all** interest in ṣadaqa — even tiny interest labelled as such (1226). |
| A mandatory cash core that cannot be switched off | Prefer one that can be disabled; give all interest in ṣadaqa (1662). Money-market funds are impermissible (1590). |
| A Treasury (government-securities) fund | An interest-generating loan, not an investment (634). Avoid. |
| A savings account where the institution keeps the interest | Permissible — the holder is not directly involved (71). |
| Buying with one's own unsettled sale proceeds through a free broker bridge | Permissible (1810) — fractional buys excepted (§6). |
| Interest already received | Return it; if that is not feasible, give **all** of it in ṣadaqa; any public benefit qualifies (1732, 186, 729). |

---

## Index methodologies, dated — what changed since `fcna_ruleset_2026-09-02.md` §2

Outside the hierarchy, but they explain why a screener, a fund and a standard disagree on the same company.

| Methodology | Debt | Cash / interest-bearing | Denominator | Status |
|---|---|---|---|---|
| **S&P Shariah**, September 2026 (effective 2026-09-21 per S&P's 2026-08-20 announcement) | < 30% | *"(Cash & Deposits + Interest Bearing Securities) / Market value of Equity (36-month average) < 30%"* — **the cash screen is back** | 36-month average market value of equity | VERIFIED 2026-10-12 from an archived copy (capture 2026-10-04); its change log records debt moving from 33% to 30% and the cash screen added. The live link returns 403, and the archive URL has also served the **August 2026** edition (33%, no cash screen) — check the edition's date before relying on a re-fetch |
| **DJIM**, September 2026 | 30% | cash + interest-bearing securities < 30% | 24-month average market cap | earlier pass only; archive URL not recorded — **unconfirmed** |
| **MSCI Islamic**, December 2025 | total debt | cash + interest-bearing securities, no maturity limit | total assets (main series); average market cap (M-Series) | VERIFIED |
| **FTSE IdealRatings**, guide of March 2026 | conventional debt > 33% fails | cash + **short-term** interest-bearing securities only | average market cap, or total assets when larger | VERIFIED; bars fixed-income preferred shares from the index |
| **FTSE–Yasaar** board opinion, 2024-02-02 | debt / total assets < 33.333% | all cash and interest-bearing items < 33.333% | total assets | VERIFIED |

---

## What this resolves in the earlier documents — dated pointer, 2026-10-11

The two earlier documents are left as written: they record what was believed then. Read them with this table.

| Earlier document · item | Now |
|---|---|
| chicago standard §6 Q1 — asset side of the 30% test | **Determined, §4** (T1) |
| §6 Q2 — spot or average; separate or combined | Window **determined, §2** (T4). Separate vs combined is not determined: no text says, and the two tests are applied as separate gates — an inference, as in scholar answers Q2. |
| §6 Q3 — the 5% test on minimal-revenue companies | **Still open** |
| §6 Q4 — illiquid assets | **Determined, §7** (T2/T4: 30% of total assets, plus the par rule) |
| §6 Q5 — exit purification for a lawful business failing a ratio | **Determined, §8 and §9** |
| §6 Q6 — timing | Unchanged: 1104, immediately upon receipt (scholar answers Q7). Whether year-end identification satisfies it is still open. |
| §6 Q7 / Q10 — non-dividend payer; majority test | Unchanged (scholar answers Q6, Q14) |
| §6 Q8 — share lending, lender side | **Still open** |
| §6 Q9 — fractional shares | **Determined, §6** |
| §6 Q11 — length of the drift window | **Still open**; three consecutive quarterly reviews remains an index-convention proxy, never DIC's |
| scholar answers Q1 — leases "no body has ruled"; hybrids "pending a ruling" | **Determined, §1 and §3.** Correction: PSX–Meezan *does* itemise ("Finance Lease", "Hire Purchase", "issuing preference shares"). |
| scholar answers Q3 — non-weapon defence work | **Determined, §5**, including weapon-dedicated parts |
| scholar answers Q5 — gains after a ratio breach | Stands for **drift**. For a stock that failed a ratio **when bought**, 1809 (2026-09-08) and 377 point the other way, and §8 takes 1809 by caution. |
| scholar answers Q9 — fractional shares by analogy to 702 | Refined, §6: 702 *rejects* an unspecified pooled-ledger model; ownership rests on 1041/1418, and settled funds supply 702's cure. |
| scholar answers Q16 — unsettled proceeds (1810) | Unchanged for whole shares; fractional buys excepted (§6) |
| scholar answers "Genuinely open": leases · non-weapon defence · fractional shares · a number for illiquid assets · hybrid capital | **All five determined** (§1, §5, §6, §7, §3) |

## Corrections to earlier documents in this folder — 2026-10-12

1. **A spliced quote passed the verifier.** `daruliftaa_scholar_answers_2026-09-21.md` (debt numerator) and
   `daruliftaa_scholar_citations.json` (S1) quote fatwa 1630 as *"Their interest-bearing liabilities remain well
   below 30% of their market capitalization."* That sentence is not on the page: the page's sentence names the
   company the fatwa assessed and opens with a clause about its 10-K. `scripts/verify_citations.py` marks it
   VERIFIED because its rule needs only a third of the quote's 6-word windows to match. The page's criteria list
   carries a verbatim sentence that names no company: *"Their interest-based liabilities must be below 30% of their
   market capitalization"*. **Lesson: a fuzzy verifier passes a splice; anything inside quotation marks also needs
   an exact-substring check.**
2. **S&P Shariah and DJIM are dated, not wrong, in `fcna_ruleset_2026-09-02.md` §2.1.** That table is the May 2025
   methodology (debt < 33%; no cash screen). S&P's September 2026 methodology reinstates a 30% cash screen and puts
   debt at 30%, both on the 36-month average (table above). DJIM's matching change is unconfirmed.
3. **FTSE IdealRatings in §2.2 of the same file** shows 30% on a 12-month average (fact sheet, April 2024). The March
   2026 guide uses 33% on average market cap, or total assets when larger; the 2026-10-09 pass recorded the window as
   24 months.

## Not carried over, and why

- **Company-level workings** — ratios and breach prices. Compute your own from current filings; a worked number
  goes stale with the next filing.
- **Extending 1201's avoid tier beyond its published text** is left to each operator, from 1201's own text.

## Still open after these determinations

The 5% test on minimal-revenue companies (179 and 1630 apply it literally) · the length of "continues to remain
non-compliant" (1103; AAOIFI 3/4/8 requires the ratios to hold throughout the holding period) · whether identifying
the impure share once a year from a year-end dividend statement satisfies 1104's "upon receipt" · share lending, lender
side · whether sukuk held by a fund fall under DIC's avoid-bonds rule · how Zoya and Musaffa treat an IFRS-equity
hybrid in practice (§3). Each is decided by the same hierarchy when it first decides a verdict.

---

## Sources

| Source | Tier | Link | Status |
|---|---|---|---|
| DIC fatwas 2, 179, 205, 220, 245, 349, 377, 619, 634, 702, 793, 864, 882, 932, 1041, 1043, 1055, 1103, 1104, 1201, 1232, 1339, 1418, 1449, 1463, 1466, 1514, 1590, 1595, 1630, 1699, 1732, 1753, 1809, 1810 | T1 | `https://daruliftaa.us/fatwa/<N>/` | VERIFIED 2026-10-09 to 10-12; quoted passages re-checked word for word 2026-10-12 |
| DIC fatwas 71, 186, 729, 1068, 1226, 1662 (individuals' cash) | T1 | `https://daruliftaa.us/fatwa/<N>/` | VERIFIED 2026-10-01 |
| DIC question index (1,596 listed) | T1 | https://daruliftaa.us/api/v1/questions/ | VERIFIED 2026-10-11/12 |
| AAOIFI SS-21 (3/4/2–3/4/8, 3/17–3/20, 2/6, 2/8, 3/1, §4, footnote (1)) | T2 | https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf | VERIFIED (2004 text; DIC cites later editions) |
| AAOIFI SS-9 (Ijārah) · SS-12 (Sharikah) | T2 | https://aaoifi.com/wp-content/uploads/2020/08/SS-9-Ijarah-and-Ijarah-Muntahia-Bittamleek.pdf · https://aaoifi.com/wp-content/uploads/2020/08/SS-12-Sharikah-Musharakah-and-Modern-Corporations.pdf | VERIFIED |
| Musaffa screening methodology | T2 | https://musaffa.com/screening-methodology/ | VERIFIED 2026-10-12 |
| Musaffa Academy (instrument list; preferred shares; stocks that become non-compliant) | T2 | https://academy.musaffa.com/the-only-3-numbers-that-matter-when-screening-halal-stocks/ · https://academy.musaffa.com/is-the-stock-market-halal-or-haram/ · https://academy.musaffa.com/know-what-to-do-if-the-stock-becomes-not-shariah-compliant/ | VERIFIED |
| Musaffa Shariah compliance certificate MSFA-001 (board: Faraz Adam, Aznan Hasan) | T2 | https://accredited-investors.musaffa.com/Musaffa-Shariah-Compliance-Certificate.pdf | VERIFIED |
| Zoya help centre | T2 | https://help.zoya.finance/en/articles/4189798-how-do-you-determine-shariah-compliance | VERIFIED; components and window NOT ADDRESSED |
| Usmani, *An Introduction to Islamic Finance* | T3 | http://alqalam.org.uk/wp-content/uploads/2017/07/An-Introduction-to-Islamic-Finance-by-Mufti-Taqi.pdf | VERIFIED (unofficial copy) |
| PSX–Meezan, All Shares Islamic Index of Pakistan brochure | T3 | https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf | VERIFIED |
| askimam 46129 (Desai; footnote cites Faraz Adam) | T3 | https://askimam.org/public/question_detail/46129 | public page blank; VERIFIED via the site's API |
| Desai on preferred dividends (askimam mirror) | T3 | https://islamqa.org/hanafi/askimam/15839/ | VERIFIED |
| Faraz Adam on preference shares · "30% rule" (2020-12-14) | T3 | https://islamqa.org/hanafi/darulfiqh/156607/is-it-permissible-to-trade-in-preference-shares/ · https://amanahadvisors.com/making-sense-of-the-30-rule-in-islamic-finance/ | VERIFIED |
| Darul Ifta Birmingham 07915, 08057 | T3 | https://daruliftabirmingham.co.uk/?p=35697 · https://daruliftabirmingham.co.uk/?p=36181 | VERIFIED |
| FTSE–Yasaar board opinion (2024-02-02) | index / screener board | https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf | VERIFIED |
| S&P Shariah methodology, September 2026 | index | http://web.archive.org/web/20261004124558/https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-Shariah-indices.pdf | VERIFIED (archive) |
| S&P Shariah FAQ | index | https://www.spglobal.com/spdji/en/documents/additional-material/faq-shariah-indices-methodology.pdf | VERIFIED |
| MSCI Islamic Index Series, December 2025 | index | https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf | VERIFIED |
| FTSE IdealRatings screening guide | index | https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-idealratings-islamic-indexes-screening-guide.pdf | VERIFIED |
| FCNA Council fatwa (2024-10-27) · Umer Khan, *Shariah Standards Explained* | other standard | https://fiqhcouncil.org/investing-in-stocks/ · https://fiqhcouncil.org/halal-stock-investing-shariah-standards-explained/ | VERIFIED |
| Qur'an 2:275–279 · Bukhārī 2742 · Muslim 1628a, 1587a/c | classical | quran.com · sunnah.com (via web.archive.org; live site 403) | VERIFIED |
| Ibn ʿUmar hadith (Bukhārī 2250, Muslim 1543, as AAOIFI cites them) | classical | — | **numbers not checked** |
| Islamic Finance Guru screening guide | journalism | https://www.islamicfinanceguru.com/articles/how-to-screen-for-halal-sharia-compliant-shares | VERIFIED (not a fatwa) |

**Not found anywhere:** a DIC fatwa naming a balance-sheet line item, or stating a window for market cap; anything
by Joe Bradford or Umer Khan on these line items; Usmani's Urdu works on the subject; Darul Uloom Karachi or Deoband
pages on screening line items.
