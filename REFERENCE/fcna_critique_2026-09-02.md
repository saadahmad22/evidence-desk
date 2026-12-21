# COMPLETENESS CRITIQUE

*Standing caveat on my own output: every factual pointer I make below about bodies or products the document did not research (SC Malaysia, IIFA/MWL resolutions, lease accounting) is an **unverified research lead**, not a claim. Do not promote any of them into the ruleset without primary retrieval. The one thing I am confident about is what is absent from the document itself.*

---

## 1. WHAT IS MISSING

### 1a. The brokerage account layer is entirely absent — and it is where the fatwa most likely breaks

The ruleset screens *securities*. It never screens the *account* the securities sit in. FCNA's own conditions 5–6 are conduct rules, and the most common retail violations of them happen at the account level, not the issuer level:

- **Securities lending.** FCNA verbatim prohibits *"lending (iqrāḍ) or leasing (ījār) shares for a fee."* A standard margin account permits broker hypothecation and re-lending of customer shares; "fully paid securities lending" programs (offered by several large US retail brokers) pay the customer a fee to lend shares. That is not an edge case — it is a plausible **direct, checkable violation of a verbatim FCNA condition by a large fraction of the intended readership**, and it appears nowhere in the ruleset's conduct rules (§3) or its scholar questions (§5).
- **Fund-level securities lending.** A fund's SAI states whether it lends portfolio securities, and its annual report shows what it earns. The ruleset never asks the question, nor whether a fund holds derivative authority. If a fund lends, a holder following FCNA is an indirect lender for a fee. This is cheap to check.
- **Cash sweep interest**, margin agreements signed by default, payment for order flow, and **fractional shares** (a beneficial interest in a broker-held share, not "the actual shares" — FCNA says *"spot trading of the actual shares only"*).
- **T+1 settlement vs. "spot"** is never interrogated.

### 1b. The two bodies FCNA itself names as the basis of its default ruling were never researched

The fatwa's foundational sentence — quoted in the document — is: *"The default ruling… is prohibition, as decided by the International Islamic Fiqh Academy and the Islamic Fiqh Council of the Muslim World League."* Neither IIFA nor MWL is in the comparison table. Neither resolution was retrieved. The document builds an authority ladder whose top rung cites two bodies it never opened. IIFA appears exactly once, secondhand, via AMJA, on options.

### 1c. Bodies missing from §2 that a North American investor will actually meet

- **Shariah Advisory Council of the Securities Commission Malaysia** — directly load-bearing, because the document quotes S&P conceding i-REITs are *"considered Shariah-compliant… regardless of whether they meet the specific thresholds."* A global Shariah REIT index can therefore admit holdings on an unexamined foreign standard; the document flags the carve-in and then never asks what standard such constituents *did* meet.
- **Mufti Taqi Usmani's own criteria**, the most-cited individual position in this field and the acknowledged upstream of the DJIM/AAOIFI screens.
- **Amanie Advisors** — named as Saturna's current certifier; its criteria never retrieved, so the "33%/45%" screen is left ownerless.
- **The scholar panels behind Zoya, Musaffa, and IdealRatings** — the document leans on Zoya/Musaffa denominators in a binding conflict rule (`vendor_verdicts_are_not_evidence_about_fcna`) without naming a single scholar on any of them.

### 1d. Ratios and numerators never pinned down

The document treats "the denominator" as the one big gap. There are at least six others, none flagged:

1. **Does the debt numerator include capitalized lease liabilities (ASC 842 / IFRS 16)?** Post-2019 these sit on the balance sheet as liabilities with an interest component. This single question flips pass/fail for retailers, airlines, restaurants — and for REITs as a class. Not raised anywhere.
2. **Are sukuk / Islamic financing excluded from the numerator?** IdealRatings and others carve them out. FCNA says "interest-bearing loans," which arguably self-excludes — but the ruleset never says so.
3. **"Loans" vs. "total debt."** §3 silently defines the numerator as *"total interest-bearing loans / debt, long-term and short-term."* FCNA said **loans**. Bonds, notes payable, and commercial paper are not obviously "loans." This expansion carries **no `fcna_silent` flag and no `scholar_signoff_required`** — it is presented as FCNA's numerator. It is an index-practice convention.
4. **"Deposits" read narrowly makes condition 3 a near-nullity.** The document insists (correctly, textually) that the numerator is deposit *balances* only, not cash + securities. But under that read, a company holding $150bn in marketable securities and T-bills has ~zero "interest-bearing deposits," and condition 3 almost never binds for any non-financial issuer. That the strict textual read renders a condition inoperative is itself evidence the read may be wrong — and the document never notices the problem.
5. **Shares outstanding for the purification per-share base**: basic, diluted, period-end, or weighted-average? The formula uses a bare `shares_outstanding`. Splits, buybacks, and issuance during the period are not addressed.
6. **Multi-class equity.** "Market value" of which class? And is non-voting Class C stock a "common share" under a rule whose stated rationale for banning preferred is loss-bearing?
7. **FX.** Any non-US holding: market cap in spot FX against a balance sheet in period-end FX, and unlawful revenue in a foreign currency for purification. Not raised.

### 1e. Fund holdings never tested

**No fund's holdings are tested against FCNA.** The document observes that an index screen does not test FCNA's 30/30/5 on its constituents, and then stops. It quotes S&P's own paper saying REITs *"often fail the leverage ratio requirement"* at 33% on a 36-month average — and does not take the obvious next step of computing any REIT's leverage at **30% on spot**, the stricter test on the more volatile denominator. The Amana funds, discussed at length historically, are **never once screened against FCNA's 30/30/5** either. Nor does the document ask whether sukuk are in scope of an equity fatwa at all. A document whose entire purpose is a deterministic FCNA screen contains **zero worked examples and zero test vectors.**

### 1f. Questions never asked

- **The accrual-vs-lag problem.** A days-held accrual over "the financial period," combined with "the latest available financial statements," is incoherent in real time: on 2026-09-02 you are accruing days in FY2026 against FY2025 unlawful revenue that will be superseded. Do you accrue provisionally and true up? Do you owe nothing until the statements publish? This is *the* core implementation question of FCNA's one distinctive rule and it is not in the 18 scholar questions.
- **What to do when a held position goes offside.** Forced sale? On what timeline? Is the gain over the non-compliant period purified? Q15 asks about buffers; nothing asks about disposal.
- **Retirement accounts.** The most common real-world constraint for a US Muslim investor — a 401(k) with no compliant option, employer match, ḍarūra/ʻumūm al-balwā. FCNA's *Zakat on Retirement Accounts* fatwa is listed in §1.6 and then never mined.
- **Is an ETF unit within the fatwa's scope at all?** Q9 asks about purification through the wrapper. Nobody asks whether a trust unit satisfies "common shares only" in a fatwa framed around *shirkah al-ʻinān*.
- **Reception.** Nearly two years have passed since 2024-10-27. Has AMJA, Darul Qasim, Qalam, or any North American scholar endorsed, criticized, or diverged from this fatwa? Zero reception research. The investor is told what FCNA said and nothing about whether FCNA is the body their own community follows.
- **FCNA was never asked.** §5 gives `fiqh@fiqhcouncil.org` and the Ask form, lists 18 questions, and there is no evidence a single one was sent. That is the cheapest unexecuted step in the entire project.

---

## 2. OVERCONFIDENCE — QUOTED

**(a)** > *"each verified by exhaustive enumeration rather than by a failed keyword search"*

An 84-URL sitemap crawl and a 75-post corpus scan of `fiqhcouncil.org` is exhaustive of **the current website**, not of FCNA's output. FCNA has existed since the 1980s and has published through ISNA proceedings, conference papers, and PDFs not in a WordPress sitemap. The claim that *"the pre-2021 'Fatwa Bank' held 2 items, both on terrorism"* should have been read as evidence the **archive is incomplete**, not that the Council ruled on almost nothing for thirty-five years. Every "FCNA does NOT have" row should read "not published on fiqhcouncil.org as of 2026-09-02."

**(b)** > *"Tier: Council Fatwa — structurally confirmed, not inferred: post classes `category-council category-fatwa`"*

A WordPress taxonomy term is a webmaster's classification. The document elsewhere concedes **"NOT FOUND: Meeting minutes or a vote record for the fatwa."** "Unanimously approved by all members" is a *category description on a CMS*, not a verified fact about a deliberation. This should be graded REPORTED (the site asserts it), and the word "structurally confirmed" is doing work the evidence cannot bear.

**(c)** > *"byte-identical PDF checksums across sessions"* (§ "Where the evidence is strong")

Downloading the same file twice and getting the same hash proves the CDN is stable. It proves nothing about textual authenticity or about HTML/PDF agreement. And it sits three paragraphs from the admission that *"the PDF preserves this nesting; the HTML flattens it"* — an acknowledged divergence, against §1.1's *"substantively identical."*

**(d)** > *"(4) Spot is more volatile than an average and will therefore produce MORE failures in a drawdown. That is the conservative direction."*

**This is analytically wrong and it is load-bearing.** Spot produces more failures in a drawdown and **fewer failures in a rally**. Equity markets rise more often than they fall, so a spot denominator is, most of the time, the **looser** choice versus a trailing average. The document picks a default, justifies it with a one-regime argument, and labels the result "conservative." The textual argument for spot ((1)–(3)) is sound on its own; argument (4) should be struck, and the honest statement is "spot is not systematically stricter — it is more volatile, and it is looser than a trailing average in a rising market."

**(e)** Treating a matching *number* as a matching *threshold*.

A number matched on a different denominator is not a matched threshold. An IdealRatings-style 30% (§2.2) runs on a **12-month average market cap**; FCNA's runs on an undefined, defaulted-to-spot value. Worse, a **≤30%** comparator is looser than §3's `boundary_handling`, which sets FCNA at **<30%, exactly 30.00% FAILS**. Such a screen is looser than FCNA at the boundary, on a lagged denominator — and a bolded **"30%"** in any comparison table invites exactly the equivalence the document elsewhere spends 8,000 words preventing.

**(f)** Calling a broader cash numerator "stricter on that axis."

A broader numerator on a **12-month averaged** denominator is not unambiguously stricter. Two changes in opposite directions do not net out to a direction you can assert.

**(g)** > *"They originate with AAOIFI (and behind AAOIFI, the 1998 Dow Jones Islamic Market Index board)."*

Ungraded, unsourced, and in tension with §2.3.1's own finding that **"AAOIFI has never used 33%."** If AAOIFI's numbers descend from a board that set 33%, why are they 30%? The only support anywhere in the document is the *bylined article's* phrase *"developed from the original Dow Jones fatwa"* — which the document itself instructs the reader never to cite for FCNA's thresholds. A genealogical claim presented as fact in a document about conflation is precisely the wrong place to relax.

**(h)** `data_basis.annual_vs_quarterly: operational_default: "ANNUAL statements (10-K) for both screening and purification"`

This conflates two different questions and answers both with one default in the **looser** direction for one of them. FCNA's condition 7 — *"the latest available financial statements"* — governs **the ratios**. Defaulting screening to the 10-K makes a US issuer's screen up to twelve months stale, against the plain text. The 4x purification argument is a good reason to choose annual **for purification**; it is not a reason to ignore a 10-Q for **screening**. It also directly contradicts the adjacent `rescreen_trigger: "on each new filing of the issuer's financial statements."`

**(i)** The `fail_closed` rule — *"unclassifiable revenue line… => FAIL"* — combined with a numerator of *"ALL interest income (operating and non-operating)"* is very likely **unimplementable**. Most non-financial US issuers do not separately disclose interest income; it is buried in "other income, net." Applied literally, this ruleset fails most of the S&P 500 for missing data. The document never confronts that its own ruleset may be undeployable, which is a finding a real implementer needs on page one.

---

## 3. AAOIFI/DJIM NUMBERS WEARING AN FCNA LABEL

The document's discipline here is genuinely good — better than anything else I have seen in this space. Three leaks survive anyway, and they all run through the same door: **"corroborated by."**

1. **The entire purification arithmetic is AAOIFI's.** The `formula.expression` block — the only arithmetic in the document, the thing that determines how much money changes hands — rests on a per-share base the document itself grades **"REPORTED, adopted,"** lifted from FCNA's *description of AAOIFI*. The document is honest about this in the `per_share_base_source` note and then presents the formula in a `ruleset:` YAML block that reads as operational. **The single most important number an investor will compute from this document is AAOIFI's mechanism under an FCNA heading.** That should be stated at the top of §5, not buried in a sub-key.
2. **`market_value_definition.fallback_source`**: *"corroborated by AAOIFI SS-21, which likewise says 'market capitalization' with no averaging."* This is AAOIFI resolving an FCNA silence — the exact move `silence_is_not_a_gap_to_fill` forbids. It is flagged for signoff, so it is honest; but "corroborated by" is doing substitution work in softer clothing.
3. **`unlawful_revenue_line_items`**: *"corroborated by the post-2023 convergence of DJIM, S&P, MSCI and FTSE on including all interest income."* Five index providers used to define an FCNA numerator. Again flagged, again the same drift direction.
4. **Unflagged:** the debt numerator's silent expansion from FCNA's "loans" to index practice's "total debt, long-term and short-term" (§1d.3). This one carries no flag at all.

---

## 4. WHAT A CAREFUL MUSLIM INVESTOR STILL DOES NOT KNOW

After 8,000 words, they cannot answer any of the following:

1. **Does any given stock pass?** No worked example exists anywhere in the source material.
2. **How much do I owe, in dollars, this year?** The formula's inputs (unlawful revenue, shares outstanding, days) are never once populated with real numbers.
3. **Where do I send it, and can I deduct it?** SILENT, and the only language available is AAOIFI's via restatement.
4. **May I buy a halal ETF that is not FCNA-screened, or not?** "Not FCNA-screened" is a fact about certification, not a ruling about permissibility. Whether a fund whose *holdings* mostly clear 30/30/5 is permissible to hold is never addressed.
5. **Is my brokerage account itself a problem?** (Margin agreement, share lending, cash sweep, fractional shares.) Never raised.
6. **What do I do in my 401(k)?**
7. **What does a holder do when a position crosses 30% after purchase?**
8. **Is an ETF unit even a "common share"?**
9. **Does anyone besides FCNA think this fatwa is right?** Zero reception research.
10. **What did FCNA say when asked?** Nobody asked.

---

## 5. THE THREE HIGHEST-VALUE FOLLOW-UPS

**1. Send the questions to FCNA and report what comes back — including silence.**
`fiqh@fiqhcouncil.org` / `fiqhcouncil.org/ask/`. Prioritize four: (a) does "market value" mean spot market cap of common equity on the statement date, or an average; (b) annual or quarterly statements for *screening*, and separately for *purification*; (c) who may receive purified money, and does it interact with zakāh or a US tax deduction; (d) the real-time accrual question — what do I owe for days held in a period whose statements have not published. Every one of these currently sits behind `scholar_signoff_required: true`, and this is the only step that can convert an inference into a primary source. A non-response after a stated interval is itself a reportable finding.

**2. Run the actual FCNA screen — 30/30/5, spot denominator, statement-date numerators — over every holding of a fund, and publish the pass/fail roster with the arithmetic shown.**
This converts the ruleset from a specification into a decision, and it is the only way to learn whether "not FCNA-certified" means "mostly fine anyway" or "materially non-compliant." Start with a REIT index, where S&P's own paper concedes REITs *"often fail the leverage ratio"* at the **looser** 33%/36-month test. Do it twice — once on spot, once on the index's own averaging window — and report how many holdings the denominator choice alone flips. That number is the honest measure of how large the §3 denominator gap actually is. Resolve the ASC 842 lease-liability question first, since it determines the answer for REITs, and produce at least one fully worked purification calculation on a real ticker with real days-held.

**3. Audit the conduct conditions at the fund and account layer — the FCNA rules nobody has checked.**
Pull each fund's SAI for **securities lending** and derivatives authority; pull the major retail brokers' margin agreements, fully-paid-lending programs, cash sweep terms, and fractional-share structures. FCNA verbatim prohibits lending or leasing shares for a fee, margin, and all derivatives. These are binary, cheaply verifiable, and — unlike the ratio questions — capable of invalidating a portfolio outright rather than adjusting it at the margin. Every other line of research in this document concerns *which companies* to own; this concerns *whether the way you own them* satisfies conditions FCNA stated in plain words.

*Runners-up, in order:* retrieve the IIFA and MWL resolutions FCNA cites as the basis for its default prohibition; research reception of the Oct-2024 fatwa across North American bodies; screen the Amana funds' holdings against 30/30/5; retrieve SC Malaysia's i-REIT standard, since a global Shariah REIT index can admit i-REITs on it.