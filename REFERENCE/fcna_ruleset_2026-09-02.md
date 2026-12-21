# DETERMINISTIC HALAL SCREENING RULESET — FCNA BASIS
### Synthesis of primary-source research, adversarially verified. Compiled 2026-09-02.

> **Not investment advice, and not a fatwa.** This document reports what named bodies have published, marks how strongly each claim is evidenced, and flags every place where an operational parameter had to be supplied because no body supplied it. Every flagged substitution needs a qualified scholar's sign-off before it governs real money.

**Evidence grades used throughout:**
- **VERIFIED** — primary document retrieved, text quoted, URL given.
- **REPORTED** — a secondary source, or one body's characterization of another body.
- **UNVERIFIED** — widely circulated, no primary source obtained in this research.
- **NOT FOUND** — searched for and not located. This is a finding, not a gap in effort.

---

## 1. WHAT FCNA ACTUALLY SAYS

### 1.0 Plainly, at the top

**FCNA does have a published equity-screening threshold set.** It is not a myth, and it is not borrowed from a vendor. There is exactly **one** governing document, it is a **Council Fatwa** (FCNA's highest tier, "unanimously approved by all members"), and it is dated **October 27, 2024**.

Equally plainly, here is what FCNA does **not** have, each verified by exhaustive enumeration rather than by a failed keyword search:

| FCNA does NOT have | Basis for the negative |
|---|---|
| A numbered resolution series (there is no "FCNA Resolution No. X") | `/council/` enumerated: exactly 30 items, all question/topic-form. `/individual/`: 6 items. |
| Any equity-screening ruling before 2024-10-27 | Wayback CDX sweep of 28,101 archived fiqhcouncil.org URLs; the pre-2021 "Fatwa Bank" held 2 items, both on terrorism. |
| A receivables, liquidity, or cash ratio | Full-site crawl (84 URLs from sitemap) grepped for `receivable`, `liquid`, `total assets`. Only two pages carry any screening ratio: the fatwa and one bylined article. |
| An averaging window on the denominator | Zero occurrences of any trailing/average language in the fatwa. |
| Any sector rule on tobacco, weapons/defense, entertainment, media, or advertising | 75-post corpus scan. Only `insurance`/`pornography` hits are inside the fatwa itself. |
| An operational definition of "market value" | Not defined anywhere in the corpus. |
| A capital-gains purification rule | The document does not raise the question. |
| A stated recipient for purified money | FCNA's own Opinion section is silent on this. |
| Any endorsement of a fund, index, screener, or vendor for **screening** purposes | One exception, for zakat only — see §1.5. |
| The number "33%" as a threshold, anywhere on its website | `33%` appears on exactly one page, and only inside the parenthetical "one-third (33.33%)". |

### 1.1 The governing document — VERIFIED

**"What is the Islamic ruling on investing in stocks?"**

| Field | Value |
|---|---|
| HTML | https://fiqhcouncil.org/investing-in-stocks/ |
| PDF (4pp, substantively identical) | https://fiqhcouncil.org/wp-content/uploads/2024/11/Investing-in-the-Stock-Market.pdf |
| Published | **2024-10-27** (`article:published_time` = `2024-10-27T05:55:01+00:00`) |
| Modified stamp | `2026-08-13` on the live page — a **site-wide migration timestamp**: 76 of 76 sampled posts carry the identical date. The Dec-2024 archive capture carried `2024-11-27`. |
| Substantive change since publication | **None.** The ruling body was diffed line-by-line against `web.archive.org/web/20241201094511/…`: 30 lines vs 30 lines, zero differences. |
| Tier | **Council Fatwa** — structurally confirmed, not inferred: post classes `category-council category-fatwa`; WordPress category 34's own description reads *"These are answers unanimously approved by all members of the Fiqh Council of North America."* |
| Byline | *"Prepared by Dr. Abdulbari Mashal and Sh. Umer Khan, approved by the Fiqh Council of North America"* |
| Resolution number | None. FCNA does not assign them. |

### 1.2 FCNA's operative ruling — VERIFIED, quoted verbatim

From the section headed **"Opinion:"** — this, and only this, is FCNA's own ruling:

> "The Fiqh Council concluded that it is permissible to deal in the shares of mixed companies by way of exception, under the following conditions:
> - The company's main activity should not be impermissible, such as dealing with alcohol, gambling, pork products, conventional financial services (bank, insurance, etc), pornography, etc.
> - The company's interest-bearing loans must be less than 30% of the company's market value.
> - The company's interest-bearing deposits must be less than 30% of the company's market value.
> - The company's unlawful income from forbidden sales and interest and should not exceed 5% of the company's total revenue.
> - Transactions should be limited to common shares only, and not preferred shares.
> - Transactions should be limited to spot trading of the actual shares only. Contracts for Differences (CFDs), margin trading, short selling, futures, forwards, options, and other derivatives are not permissible. The shareholder must purify the unlawful income for the number of days the share was owned. Unlike the AAOIFI standard, which requires purification only if the share is owned at the time of issuance of financial statements, our council has determined that purification is required by whoever owned the share at any time during the financial period, prorating and disposing of the unlawful revenue per share based on the number of days of ownership.
> - The latest available financial statements of the company should be used to apply these rulings."

*(The ungrammatical "and interest and should not exceed" is in the original. Its faithful reproduction across three independent extractions is itself evidence of genuine quotation rather than reconstruction. The purification sentences are physically inside the sixth bullet in both HTML and PDF — a formatting artifact, not a scoping limitation.)*

**Other verbatim holdings from the same fatwa — VERIFIED:**

- **Default is prohibition.** *"The default ruling of dealing in the shares of mixed companies is prohibition, as decided by the International Islamic Fiqh Academy and the Islamic Fiqh Council of the Muslim World League."* Permissibility is framed throughout as an **exception**.
- **Preferred shares.** *"Common shares participate in both profit and loss and are permissible. Preferred shares participate only in profit and do not bear loss, and they are impermissible."*
- **Share lending/leasing.** *"Another impermissible transaction is lending (iqrāḍ) or leasing (ījār) shares for a fee."*
- **Intent is irrelevant.** *"Shares may be purchased for capital appreciation… Or, the investor's primary intent may be to benefit from distribution of profits such as dividends. **The rules mentioned in this Fatwā will apply to both.**"*
- **Liquidity handled qualitatively, at an absolute limit — not by percentage.** *"The fact that companies may hold cash or debt as a part of their assets generally does not affect the permissibility… as these are secondary activities. … However, if **all** the assets of the company become debts, then the rulings of selling debts must be adhered to. Similarly, if **all** the assets of the company become cash, … the rules for currency exchange must be followed."*
- **Structure.** Joint-stock companies are treated as *shirkah al-ʻinān*.

### 1.3 Attribution: FCNA's numbers are AAOIFI's, and FCNA says so — VERIFIED

This is the finding that cuts against the usual framing, and it comes from the document itself, not from inference. Before the "Opinion" section, FCNA **describes** AAOIFI's exception, verbatim:

> "The Shariah Board of the Accounting and Auditing Organization for Islamic Financial Institutions (AAOIFI) has ruled an exception to this prohibition under certain conditions: … a) The amount borrowed on interest should not exceed 30% of the company's market value. b) The amount deposited earning interest should not exceed 30% of the company's market value. c) The revenue from unlawful transactions … should not exceed 5% of the company's total revenue."

So:
- **"FCNA uses 30/30/5" is CORRECT.** The numbers appear in FCNA's own Opinion, in FCNA's own words.
- **"These are FCNA's independently derived thresholds" is WRONG.** They originate with AAOIFI (and behind AAOIFI, the 1998 Dow Jones Islamic Market Index board).
- FCNA arrives at the same numbers in its own numbered conditions. It does **not** incorporate AAOIFI by reference. If AAOIFI revises SS-21, FCNA's ruling does not automatically move.

**Structural warning for anyone reading the source.** The document has two parts and nearly all conflation happens at the boundary:

```
"Rulings of Investing in Mixed Companies", items 1–2   →  FCNA DESCRIBING other bodies
    item 2       = the AAOIFI exception
    item 2(b)    = the 30/30/5 ratios, as AAOIFI's
    item 2(c)    = the full purification paragraph, incl. "charity without
                   expectation of reward" and the per-share formula
--------------------------------------------------------------------------
"Opinion:" + 7 numbered conditions                     →  FCNA'S OWN RULING
```

Anything quoted from item 2(c) is FCNA reporting AAOIFI, not FCNA ruling. *(Note: the PDF preserves this nesting; the HTML flattens it so the letter "c)" lands on the 5% item instead. **Cite the PDF for sub-item structure.**)*

### 1.4 FCNA's one genuine divergence from AAOIFI — VERIFIED

> "Unlike the AAOIFI standard, which requires purification only if the share is owned at the time of issuance of financial statements, our council has determined that purification is required by whoever owned the share at any time during the financial period, prorating and disposing of the unlawful revenue per share based on the number of days of ownership."

**This is the single most implementation-critical sentence in the document.** It converts purification from a point-in-time snapshot into a **per-trade, days-held accrual**. A position opened and closed entirely mid-period owes nothing under AAOIFI and owes a pro-rated amount under FCNA.

**Caveat on FCNA's characterization of AAOIFI (VERIFIED against AAOIFI's own text).** AAOIFI SS-21 clause 3/4/6/1 actually reads: purification is obligatory on the owner *"at the **end of the financial period**, even if the payment is due at the time of issuance of the final financial statements."* The trigger is period-end, not statement-issuance. FCNA's paraphrase is imprecise, and FCNA restates it two different ways within its own document. **FCNA's own rule is unambiguous; do not infer AAOIFI's rule from FCNA's paraphrase of it.**

### 1.5 Internal inconsistencies within FCNA's own corpus — VERIFIED, and they matter

These were smoothed over in earlier drafts of this research and should not be:

| Point | The Council Fatwa (binding) | The FCNA-hosted article (not binding) |
|---|---|---|
| Impermissible-income denominator | *"5% of the company's **total revenue**"* | *"5% of the **total income** of the company"* |
| Debt denominator | *"the company's **market value**"* | *"30% of the **market cap of the total equity**"* |

Revenue ≠ income; "market value" and "market cap of total equity" are not obviously the same quantity. **The fatwa governs.** But a reader will encounter both, and the article is the more precise of the two — which is exactly why it is dangerous.

**The zakat/screening "30%" trap — VERIFIED.** FCNA's *Zakah on Stocks* fatwa states: *"a reasonable estimate is to assume that **30% of a company's market value** is zakātable, based on recent historical averages for the S&P 500."* Identical number, identical denominator wording, **completely unrelated obligation**. It will pollute any keyword search.

**A retrieval trap — VERIFIED.** `investing-in-stocks` is **not** tagged "Islamic Finance." Anyone browsing FCNA's finance content via that tag misses the governing equity fatwa entirely.

**The Zoya relationship — corrected.** FCNA's Council-approved *Zakah on Stocks* fatwa does recommend a Zoya tool by URL (*"it is highly recommended to use a free tool such as https://zoya.finance/zakat/"*), and **Sh. Umer Khan — co-author of the equity fatwa — is a listed Zoya Shariah advisor.** This is an institutional recommendation of a **zakat calculator**, not an endorsement of Zoya's **screening verdicts**, which run AAOIFI. Do not cite a Zoya pass/fail as FCNA's position.

### 1.6 Other FCNA Council fatwas relevant to an equity desk — VERIFIED

| Document | URL | Published | Tier |
|---|---|---|---|
| Zakah on Stocks | `fiqhcouncil.org/zakah-on-stocks/` | 2025-11-27 | Council (Khan, approved) |
| Zakat on Retirement Accounts | `fiqhcouncil.org/zakah-on-retirement-funds/` | 2024-02-26; carries *"Updated on February 26, 2026 based on the Zakah on Stocks fatwa"* | Council (Qadhi & Khan) |
| Islamic ruling on Bitcoins | `fiqhcouncil.org/regarding-the-islamic-ruling-on-bitcoins/` | Adopted Houston, 2019-09-02 | Council (Qadhi & Mashal) |
| CARES Act interest-bearing loan | `fiqhcouncil.org/is-an-interest-bearing-loan-…-cares-act-…/` | 2020-04-14 | Council |
| Zakah on Sukuk | `fiqhcouncil.org/zakah-on-sukuk/` | — | **Member fatwa — lower authority** |

*Zakah on Stocks* splits by holding intent (guideline threshold **365 days**): short-term traders pay *"2.5% zakāh on the market value"*; long-term investors pay *"2.5% of the book value of the zakātable assets (which are cash, receivables, and inventory)"*, pro-rated. It explicitly **rejects** the older dividends-vs-capital-gains test as *"outdated."* It contains **no business-activity screen and no prohibited-industry list.**

### 1.7 What is NOT an FCNA ruling — VERIFIED, and this is where most errors live

**(a) "Halal Stock Investing: Shariah Standards Explained"** — https://fiqhcouncil.org/halal-stock-investing-shariah-standards-explained/, **2024-01-18**, by Shaykh Umer Khan, *"Originally published in Aghaz Insights."* Post class: `category-article` only — **not** Council, **not** Fatwa. Published **nine months before** the Council's fatwa.

It lists a six-item business-activity screen **including "Defense/weapons"**, explicitly framed as *"The current **AAOIFI** financial screening criteria (developed from the original Dow Jones fatwa)."* When the Council spoke nine months later, **it did not adopt defense/weapons.**

The article is genuinely useful for *rationale* — it derives 30% from the ḥadīth of Saʻd b. Abī Waqqāṣ (*"wa-l-thuluth kathīr"*), verbatim: *"To keep some distance from 'one-third' (33.33%) and stay below it, 30% was selected for the first two financial ratios"*, and links the 5% to accounting materiality under IFRS 8, crediting Shaykh Joe Bradford. It concedes the thresholds are *"ijtihādī, and may vary from scholar to scholar."* **Cite it for reasoning, never for FCNA's thresholds.**

**(b) Saturna Capital / Amana Funds** — a real, documented, and now-terminated relationship, and the most likely source of "FCNA's 33% rule":

- **VERIFIED (SEC primary):** Amana Mutual Funds Trust Form 485BPOS, 2003-07-08: *"The Fiqh Council of North America (FCNA)… acts as the religious consultant to Saturna Capital… **under a sub-advisory agreement**… FCNA is paid for consulting services an annual fee of 0.10% of the average daily net asset value of each Fund."* Consulting Agreement effective **2000-01-01**.
- **VERIFIED:** By the 2015 prospectus the wording had softened to *"the adviser follows guidelines established by the Fiqh Council of North America."*
- **VERIFIED:** FCNA's last appearance in any SEC filing is **2015-07-14**. "Amanie Advisors" first appears **2015-09-28** (accession `0000766285-15-000025`). **The substitution happened in the September 2015 annual prospectus update — a ten-week window, not a ten-year one.**
- **VERIFIED (Saturna's own page):** *"greater than **33 percent** total debt as compared to their market capitalization (trailing 12 month average); greater than **45 percent** accounts receivable as compared to their total assets."* Excluded sectors include **tobacco, weapons, fossil fuel extraction** — none of which is on FCNA's list. Current certifier: **Amanie Advisors**, not FCNA.

**The accurate statement:** FCNA was a paid Shariah consultant (2000–2015) to the adviser of a fund family that published a 33%/45% screen. **FCNA's own published ruling is 30%, and "33%" appears nowhere on FCNA's website as a threshold.** Amana holdings should not be assumed to satisfy the FCNA fatwa.

**(c) A live, circulating misattribution — VERIFIED as a misattribution.** Paul Sperry, *"Sharia's Growing Influence on U.S. Finance,"* RealClearInvestigations, 2026-05-27, states that FCNA prohibits investing in *"the U.S. aerospace-defense industry,"* in *"entertainment,"* and in *"companies doing business with Israel,"* and describes AAOIFI as *"A formal governing body that works with FCNA."* **None of the three prohibitions is in the FCNA fatwa; the last appears nowhere in FCNA's corpus (all 75 posts scanned; "divest" does not appear); and the AAOIFI characterization is false.** The article's debt figure *is* right. Diagnostically: its phrase *"market cap of their total equity"* is verbatim the **FCNA-hosted article's** wording, not the fatwa's — the author is reading the article and reporting it as the Council's fatwa. That makes §1.7(a) more important, not less.

### 1.8 Claims about FCNA that could NOT be settled

- **UNVERIFIED:** Whether any commercial screener implements FCNA's day-count purification. None advertises it. Musaffa's purification is described as covering *"the period during which you hold the stock or ETF"* — holding-period based, closer to FCNA than to AAOIFI, but it does **not** say pro-rated by days and brands itself AAOIFI throughout. Partially characterized, not resolved.
- **NOT FOUND:** Any FCNA fatwa on disposal of ribā money generally, on insurance as a contract, or on any of: advertising revenue, streaming, defense segments, cloud services to impermissible customers.
- **NOT FOUND:** Any FCNA worked example, calculator, or endorsed screening tool for purification.
- **NOT FOUND:** Meeting minutes or a vote record for the fatwa.
- **NOT FOUND:** Any Arabic original or post-October-2024 clarification.

---

## 2. THE COMPARISON TABLE

Transposed (criteria as rows) so denominators stay attached to their thresholds. **Every cell is attributed to the body that actually published it.** A blank `—` means *the body has no such screen*; `UNKNOWN` means genuinely not established by this research.

### 2.1 The five bodies asked about

*2026-10-12: index methodologies have moved since this table — S&P Shariah's September 2026 edition sets debt at
30% and reinstates a cash screen on a 36-month average. The columns here describe the editions current on
2026-09-02; the dated changes are in `daruliftaa_determinations_2026-10-11.md` § Index methodologies.*

| | **FCNA** | **AAOIFI (SS-21)** | **Dow Jones Islamic Market** | **S&P Shariah** | **AMJA** |
|---|---|---|---|---|---|
| **Evidence grade** | VERIFIED | VERIFIED | VERIFIED | VERIFIED | **No numeric standard of its own** |
| **Operative document** | Council Fatwa, "Investing in Stocks" | Shari'ah Standard No. 21, *Financial Paper (Shares and Bonds)* | DJIM Indices Methodology | S&P Shariah Indices Methodology | 16th Imams' Conference *Recommendations* (non-final) |
| **Date** | **2024-10-27** | Issued **2004-05-20** (30 Rabi' I 1425); no revision found | **May 2025** | **May 2025** | **2019-03-01/03**, Houston |
| **Kind of instrument** | Fiqh ruling | Fiqh standard | Index inclusion filter | Index inclusion filter | Conference recommendation, self-disclaimed |
| **Activity screens** | **Five + "etc.":** alcohol, gambling, pork, conventional financial services (bank, insurance), pornography | Prohibited activity generally; not enumerated as a fixed list in the screening clauses | alcohol; tobacco & e-cigs; recreational cannabis; pork; conventional financial services; **weapons & defense**; entertainment (hotels, casinos/gambling, cinema, pornography, music) | advertising of prohibited goods; media & entertainment (news/sports/children's/educational exempt); alcohol; financial services (Islamic FIs exempt); gambling; pork; pornography; tobacco/vaping; recreational cannabis (**medical cannabis compliant**); gold/silver traded on deferred basis | "usury, wine-making, insurance, entertainment, gambling"; conference list adds **gambling casinos, nightclubs, tobacco** |
| **Weapons/defense excluded?** | **NO** | Not specified in screening clauses | **YES** (methodology itself concedes *"no universal consensus… on the prohibition of tobacco companies and the defense industry"*) | **NO** | **NO** |
| **Debt / leverage threshold** | **< 30%** (strict) | **≤ 30%** | **< 33%** | **< 33%** | ≤30% (attributed by AMJA to *others*) |
| **— DENOMINATOR** | **"the company's market value"** — **no averaging window, no measurement date, undefined** | **"market capitalization of the corporation"** (3/4/2) — no averaging | **trailing 24-month average market capitalization** | **Market Value of Equity, 36-month average** | "market capitalization" |
| **Deposits / cash threshold** | **< 30%**, on **interest-bearing deposits** (narrow numerator) | **≤ 30%**, on **interest-taking deposits** | **NONE** — removed effective **09/15/2023** | **NONE** — removed in the 2023 revisions | <30% on "interest-bearing **securities**" (broader) |
| **— DENOMINATOR** | "the company's market value" | **"market capitalization of total equity"** (3/4/3) — note AAOIFI's own English is inconsistent between 3/4/2 and 3/4/3 | *(n/a)* | *(n/a)* | market capitalization |
| **Receivables / liquidity ratio** | **NONE.** Handled qualitatively: rules change only if **ALL** assets become debts or **ALL** become cash | **NONE as a ceiling.** Instead 3/19 is a **FLOOR**: tangible assets/benefits/rights must be **≥30% of total assets** for free tradability. 3/18: all-debt assets → debt rules | **NONE** — removed effective **03/17/2023** | **NONE** — removed in the 2023 revisions | **NONE** |
| **Impermissible income threshold** | **≤ 5%** ("should not exceed") | **≤ 5%** | **< 5%** | **< 5%** | ≤5% |
| **— DENOMINATOR** | **"the company's total revenue"** | **"the total income of the corporation"** (3/4/4) | **Total Revenue** | **Revenue** | "total income" |
| **— interest income counted?** | **YES** — *"forbidden sales **and interest**"* | **YES** — *"irrespective of the income being generated by undertaking a prohibited activity, by ownership of a prohibited asset or in some other way"* | **YES, since 09/15/2023** (previously excluded non-operating interest income) | **YES**, explicitly: *"including all Interest Incomes"* | YES |
| **Impermissible EXPENSES ratio** | — | — | — | — | **≤5% of total expenses** — unique to AMJA's list; appears in no other body |
| **Share class restriction** | **Common only. Preferred impermissible.** | Not in the screening clauses | Not screened | Not screened | Not specified |
| **Instrument/conduct rules** | **Spot only.** No CFDs, margin, short selling, futures, forwards, options, other derivatives. **No share lending or leasing for a fee.** | — | *(Index; no conduct rules)* | *(Index; no conduct rules)* | Al-Sawy: **all options prohibited** (citing IIFA Jeddah 1992 res. 63) |
| **Data basis** | "latest available financial statements" | "last budget or verified financial position" (3/4/5) | quarterly review | latest statement | Not specified |
| **Tolerance / buffer** | **NONE** | **NONE** | **2 percentage points**; non-compliant only after **3 consecutive** evaluation periods | **Same: 2pp / 3 periods** | NONE |
| **Purification timing** | **Pro-rated by DAYS OF OWNERSHIP; anyone who held at any point in the financial period owes** | **Owner at the END of the financial period** (3/4/6/1) | Ratio published; *"is not a compliance ratio"* | `Dividends × (Non-Permissible Revenue / Total Revenue)`; *"is not a compliance ratio"* | "proportional to forbidden income"; no method |
| **Purification base** | Company's **unlawful revenue per share** (= unlawful revenue ÷ shares outstanding), **regardless of whether any dividend was paid or gain realized** | Same per-share mechanism; *"whether the company made profits or not, and whether it distributed profits or not"* | Dividend-based | Dividend-based | Unspecified |
| **Recipient** | **SILENT in the Opinion.** (Only *"charity without expectation of reward"* appears, inside FCNA's AAOIFI restatement — REPORTED) | *"given away as charity without expectation of reward"* | — | — | Unspecified |

### 2.2 Two additional bodies you will meet, kept separate to prevent conflation

Included because IdealRatings, FTSE's Shariah series and MSCI each underlie widely used halal indices, and MSCI is the single most conflation-prone denominator in the field.

| | **MSCI Islamic Index Series** | **MSCI Islamic M-Series** | **FTSE/IdealRatings Islamic** | **FTSE–Yasaar Global Equity Shariah** |
|---|---|---|---|---|
| Grade | VERIFIED (Oct 2024) | VERIFIED (Oct 2024) | VERIFIED (fact sheet, "FTSE Russell as on April 2024") | VERIFIED (ground rules) |
| **DENOMINATOR** | **TOTAL ASSETS** | **36-month average market cap** | **12-month average market cap** (first two); **total assets** (third) | **TOTAL ASSETS** (all) |
| Debt | ≤33.33% (30.00% to enter) | ≤33.33% (30.00% to enter) | ≤30% | <33.333% |
| Cash + interest-bearing | ≤33.33% | ≤33.33% | ≤30% | <33.333% |
| Receivables | ≤33.33% (**receivables + cash**) | ≤**49.00%** (recv.+cash; 46.00% to enter) | ≤**67%** (cash+deposits+receivables) | <**50%** (receivables + cash) |
| Revenue | ≤5% incl. interest | ≤5% | ≤5% incl. interest | ≤5% |

**MSCI's dual-threshold design is unique:** the table above is the *exit* test for existing constituents; *new inclusions* must clear the stricter 30.00% gates, "in order to manage index turnover."

### 2.3 The conflations this table is built to prevent

1. **FCNA is 30%, not 33%.** 33% is DJIM, S&P, MSCI, FTSE-Yasaar, and Saturna. **AAOIFI has never used 33%** — AAOIFI's own Secretary-General's slides contain a "Debt Ratio – Comparison" slide reading **"FTSE, DJ and S&P 33%"** against **"AAOIFI 30%."**
2. **"33% of total assets" is MSCI and FTSE, never DJIM or S&P.** Both S&P families are market-value denominated. A "total debt / total assets 33% + receivables / total assets 49%" pairing — the single most common hybrid returned by search engines under an FCNA label — **belongs to no body at all.**
3. **DJIM ≠ S&P Shariah**, even though both are S&P Dow Jones Indices products: **24-month** vs **36-month** averaging, and **DJIM excludes defense while S&P Shariah does not.**
4. **AAOIFI's 3/19 (≥30% tangible assets) is a FLOOR, not a fourth ceiling.** Reporting it alongside the debt cap as if it were a cap is a conflation that runs in the opposite direction.
5. **AMJA's numbers are two removes out.** AMJA attributes them to *"Some of the Shareeah Advisory Boards"* inside a document whose own preamble says *"these recommendations are **not the final resolutions of AMJA**."* A widely circulated attribution of the full 30/30/5/5 set to **AMJA fatwa 2066** is **fabricated** — fatwa 2066 is two sentences about Azzad and contains no numbers.
6. **The 5% numerator itself varies.** FCNA, AAOIFI, FTSE, and (since 09/15/2023) DJIM and S&P **include** all interest income. Pre-2023 DJIM and S&P **excluded** non-operating interest income. Any vendor still running a pre-2023 ruleset is more permissive on the revenue test than FCNA, independent of the ratio question.

### 2.4 Currency and retrieval caveats

- **`spglobal.com` returns HTTP 403 to automated retrieval.** Both S&P methodologies were obtained via Internet Archive (DJIM: `web.archive.org/web/20250620061339/…`; S&P Shariah: `web.archive.org/web/20250713221538/…`) and the January 2015 S&P methodology via S&P's own alternate host `spice-indices.com`. Wayback CDX shows **no 2026 capture** of either; earlier speculation that a "February 2026 / January 2026 edition exists" rests only on a search-result title and is **UNVERIFIED**.
- **S&P's exact removal date for the cash and receivables screens is UNRESOLVED** between the 03/17/2023 and 09/15/2023 change-log entries; sources within this research disagree. That they are **gone as of the May 2025 methodology is VERIFIED.**
- **AAOIFI SS-21 retrieval is inconsistent.** One attempt returned HTTP 200 from `https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf` with a byte-verified md5 and the clause text quoted above; a separate attempt found it paywalled. Treat the clause quotations as **VERIFIED** but expect retrieval to fail intermittently.
- **AAOIFI SS-59:** a secondary claim that a liquidity constraint "was removed in the subsequent Standard 59" is **UNVERIFIED** — the file retrieved under that name was an Arabic HTML error page. Do not rely on it.
- **AMJA's Arabic fatwa bank was not searched.** The finding is "not found in AMJA's English published fatwas and declarations," not "does not exist." AMJA's declarations index runs through the **20th** conference (2024); none is a financial-screening resolution.

---

## 3. THE OPERATIONAL RULESET

Every parameter is tagged `source:`. Where FCNA is silent, the parameter carries `fcna_silent: true`, a named `fallback_source:`, a `why:`, and `scholar_signoff_required: true`. **Nothing in this block should go live until every `scholar_signoff_required: true` item has been answered by a qualified person.**

```yaml
ruleset:
  name: fcna_equity_screen
  version: "2026-09-02"
  primary_authority:
    body: "Fiqh Council of North America"
    document: "What is the Islamic ruling on investing in stocks?"
    tier: "Council Fatwa (unanimously approved)"
    published: "2024-10-27"
    url_html: "https://fiqhcouncil.org/investing-in-stocks/"
    url_pdf: "https://fiqhcouncil.org/wp-content/uploads/2024/11/Investing-in-the-Stock-Market.pdf"
    binding_section: "the section headed 'Opinion:' ONLY"
    note: >
      FCNA's numbers (30/30/5) originate with AAOIFI and FCNA says so in the
      same document. FCNA adopts them in its own words; it does not incorporate
      AAOIFI by reference. If AAOIFI revises SS-21, this ruleset does not move.

  posture:
    default_ruling: "PROHIBITED"
    source: "FCNA Opinion — permissibility is explicitly 'by way of exception'"
    implication: "Fail closed. A missing input is a FAIL, never a PASS."

# ---------------------------------------------------------------------------
# 1. ACTIVITY EXCLUSIONS
# ---------------------------------------------------------------------------
activity_exclusions:
  rule: "The company's MAIN ACTIVITY must not be impermissible."
  source: "FCNA Opinion, condition 1 — VERIFIED"
  enumerated_by_fcna:
    - alcohol
    - gambling
    - pork_products
    - conventional_financial_services   # FCNA names: "bank, insurance, etc"
    - pornography
  list_is_open_ended: true
  open_ended_note: >
    FCNA's list ends with "etc." It is illustrative, not exhaustive. The system
    must not silently treat the five as a closed universe.

  NOT_excluded_by_fcna:
    # Each of these appears in OTHER bodies' lists and NOT in FCNA's fatwa.
    # Verified absent by full-corpus scan of all 75 FCNA posts.
    - tobacco                  # in DJIM, S&P, MSCI, Saturna, AMJA-2019
    - weapons_and_defense      # in DJIM, MSCI, Saturna; NOT in S&P Shariah
    - entertainment_media      # in DJIM, S&P, MSCI
    - music                    # in DJIM, MSCI
    - hotels                   # in DJIM, MSCI
    - advertising_revenue      # in S&P (advertising OF prohibited goods)
    - fossil_fuel_extraction   # Saturna only
    - boycott_lists            # in NO body; a live misattribution to FCNA
  fcna_silent: true
  operational_default: "Do NOT exclude these sectors on FCNA's authority."
  fallback_source: "none applied — FCNA's silence is respected as-is"
  why: >
    Adding a sector FCNA did not name would be substituting another body's
    ruling under an FCNA label. The FCNA-hosted ARTICLE (2024-01-18, bylined,
    category-article) does list Defense/weapons — but it explicitly describes
    AAOIFI/DJIM criteria, and the Council did NOT adopt them nine months later.
  scholar_signoff_required: true
  scholar_question: "Does FCNA's 'etc.' extend to tobacco, weapons, or entertainment?"

  # Look-through / segment questions FCNA has never addressed.
  unaddressed_by_any_north_american_body:
    - id: ad_supported_tech
      question: "Does ad revenue from impermissible advertisers enter the 5% numerator?"
      fcna: "SILENT"
      nearest_evidence: >
        AMJA is SPLIT. Al-Sawy #76345 (2008): marketing halal products for a
        partly-haram site is permissible, "it would be their own, personal
        responsibility." Against: Al-Qudah #78952 (2009) requires research into
        what advertisers sell; al-Haj #2151 (2006) finds an ad agency's income
        largely haram. All are EMPLOYMENT/marketing rulings, not equity screens.
      operational_default: "Not a sector bar. Enters the 5% test only if reported as such in the financial statements."
      scholar_signoff_required: true
    - id: streaming_entertainment_segment
      fcna: "SILENT"
      note: "AMJA's Al-Sawy #79979 bars companies whose MAIN activities are entertainment — silent on diversified firms with a segment."
      operational_default: "Not a sector bar; segment revenue enters the 5% test if reported."
      scholar_signoff_required: true
    - id: defense_segment
      fcna: "SILENT"
      note: >
        AMJA HAS ruled adjacent: #85572 (Defense Work, 2011) and #80966
        (sister company in defense, 2010) both permit EMPLOYMENT, on a
        non-taint rationale. Neither is an equity screen.
        DJIM's own methodology concedes there is no consensus on defense.
      operational_default: "Not a sector bar; segment revenue enters the 5% test if reported."
      scholar_signoff_required: true
    - id: cloud_infrastructure_serving_haram_customers
      fcna: "SILENT"
      note: >
        Genuinely unresolved. Non-taint: AMJA Al-Qudah (2011) — "Working for an
        IT company is allowed, even if some of your clients have a Haram core
        business." Look-through: AMJA's 2022 18th-Conference technology
        resolutions impose a look-through duty on crypto miners — "it is
        obligatory upon the miner to research the surrounding evidence... by
        looking at the projects that the platform being mined for are involved
        in." Saturna also applies look-through in practice ("A computer software
        company may write programs used in gambling").
      operational_default: "No customer look-through applied."
      scholar_signoff_required: true

  conventional_insurance:
    fcna_treatment: "PRIMARY-ACTIVITY disqualifier only ('bank, insurance, etc')"
    minority_segment_rule: "NONE — falls to the generic 5% revenue test"
    source: "FCNA Opinion, condition 1 — VERIFIED"
    note: >
      AMJA (Al-Qudah #85651, 2011) grades insurance as LESS prohibited than
      conventional banking. FCNA draws no such gradation — it lists bank and
      insurance together. Do not import AMJA's gradation.

# ---------------------------------------------------------------------------
# 2. FINANCIAL RATIOS
# ---------------------------------------------------------------------------
ratios:

  - id: interest_bearing_loans
    source: "FCNA Opinion, condition 2 — VERIFIED"
    fcna_text: "The company's interest-bearing loans must be less than 30% of the company's market value."
    numerator: "total interest-bearing loans / debt, long-term and short-term"
    threshold: 0.30
    comparator: "<"           # see boundary_handling below
    denominator: MARKET_VALUE  # resolved in market_value_definition
    fail_action: EXCLUDE

  - id: interest_bearing_deposits
    source: "FCNA Opinion, condition 3 — VERIFIED"
    fcna_text: "The company's interest-bearing deposits must be less than 30% of the company's market value."
    numerator: "interest-bearing DEPOSIT BALANCES"
    numerator_note: >
      FCNA screens the deposit BALANCE, not interest income, and not
      "cash + interest-bearing securities" (which is MSCI's and pre-2023 DJIM's
      broader numerator). Do not widen it.
    threshold: 0.30
    comparator: "<"
    denominator: MARKET_VALUE
    fail_action: EXCLUDE

  - id: impermissible_income
    source: "FCNA Opinion, condition 4 — VERIFIED"
    fcna_text: "The company's unlawful income from forbidden sales and interest and should not exceed 5% of the company's total revenue."
    numerator: "revenue from forbidden sales + ALL interest income"
    numerator_includes_interest: true      # FCNA's text names interest explicitly
    threshold: 0.05
    comparator: "<="                        # "should not exceed"
    denominator: TOTAL_REVENUE
    denominator_note: >
      FCNA's binding text says REVENUE. The FCNA-hosted ARTICLE says "total
      income," and AAOIFI 3/4/4 says "total income." These are different
      quantities. The fatwa governs.
    fail_action: EXCLUDE

  - id: receivables_or_liquidity
    status: NOT_APPLICABLE
    source: "FCNA — VERIFIED ABSENT (full-site crawl, 84 URLs)"
    rule: "DO NOT IMPLEMENT ANY RECEIVABLES OR LIQUIDITY PERCENTAGE."
    why: >
      FCNA handles liquidity qualitatively at an absolute limit, not by
      percentage: rules change only if ALL assets become debts, or ALL become
      cash. Every receivables number in circulation (33.33% MSCI, 49% S&P
      legacy / MSCI M-Series, 45% Saturna / DJIM-2003, 50% FTSE-Yasaar,
      67% IdealRatings) belongs to an index provider. Borrowing one and
      labelling it FCNA is the exact error this ruleset exists to prevent.
    optional_conservative_overlay:
      rule: "tangible assets + benefits + rights >= 30% of total assets"
      fallback_source: "AAOIFI SS-21 clause 3/19 (a FLOOR, for tradability)"
      default: DISABLED
      why_disabled: >
        FCNA omitted AAOIFI's tradability filter from both its AAOIFI
        restatement and its own Opinion. Enabling it is a SUBSTITUTION.
      scholar_signoff_required: true

  edge_cases:
    - condition: "ALL of the company's assets are debts"
      action: "Apply the rulings for SELLING DEBTS (not the ordinary equity screen)"
      source: "FCNA fatwa §5 — VERIFIED verbatim"
    - condition: "ALL of the company's assets are cash"
      action: "Apply the rules for CURRENCY EXCHANGE (sarf)"
      source: "FCNA fatwa §5 — VERIFIED verbatim"

# ---------------------------------------------------------------------------
# 3. THE DENOMINATOR — FCNA'S LARGEST OPERATIONAL GAP
# ---------------------------------------------------------------------------
market_value_definition:
  fcna_text: "the company's market value"
  fcna_specifies: "NOTHING FURTHER"
  fcna_silent: true
  what_fcna_does_NOT_say:
    - "market capitalization of common equity vs. enterprise value"
    - "a measurement date"
    - "spot value vs. an average"
    - "any averaging window whatsoever"
  operational_default:
    measure: "spot market capitalization of common equity"
    measurement_date: "the balance-sheet date of the financial statements used for the numerator"
    averaging_window: NONE
  fallback_source: "FCNA's own silence, read literally; corroborated by AAOIFI SS-21, which likewise says 'market capitalization' with no averaging"
  why: >
    (1) FCNA specifies no averaging window, and zero trailing/average language
        appears anywhere in the fatwa. Reading in an average would ADD a rule.
    (2) Every averaging window in circulation is an index-provider device for
        managing turnover, not a fiqh requirement: DJIM 24-month, S&P 36-month,
        MSCI M-Series 36-month, IdealRatings 12-month, Saturna 12-month,
        DJIM-2003 12-month. Their diversity is itself evidence they are
        engineering choices.
    (3) FCNA's only timing instruction — "the latest available financial
        statements" — governs the NUMERATOR, so pairing it with a spot
        denominator on the same date is the most internally consistent read.
    (4) Spot is more volatile than an average and will therefore produce
        MORE failures in a drawdown. That is the conservative direction.
  known_corpus_inconsistency: >
    The FCNA-hosted ARTICLE renders the denominator "market cap of the total
    equity" — arguably narrower and more precise than "market value." The
    article also contains a section headed "Why Market Cap?" arguing for market
    cap over "book value or assets" because it captures intangibles. This is
    the best available gloss on FCNA's intent, but it is a bylined article,
    not the Council's ruling.
  scholar_signoff_required: true
  scholar_question: >
    Does "market value" mean spot market capitalization of common equity on the
    statement date? Or an average? Or enterprise value?

boundary_handling:
  status: UNVERIFIED_INFERENCE
  fcna_silent: true
  operational_default:
    at_exactly_30_00_percent: FAIL     # strict "<", per the Opinion's literal words
    at_exactly_5_00_percent:  PASS     # non-strict "<=", per "should not exceed"
  why: >
    The Opinion says "must be LESS THAN 30%" and "should NOT EXCEED 5%."
    Implementing each literally is both faithful to the binding text and the
    stricter of the two available readings for the 30% ratios.
  do_not_over-rely: >
    FCNA's own document uses BOTH phrasings for the same 30% threshold —
    "should not exceed 30%" in its AAOIFI restatement, "must be less than 30%"
    in its Opinion. That is a drafting artifact, not a considered boundary
    rule. No FCNA text addresses the boundary case. Log any security that
    lands within 0.1pp of a threshold for manual review rather than
    letting the comparator silently decide it.
  scholar_signoff_required: true

tolerance_buffer:
  enabled: false
  source: "FCNA — no buffer provision exists"
  why_not: >
    2pp buffers with 3-consecutive-period grace are S&P and DJIM index
    constructs for managing index turnover; MSCI uses dual entry/exit
    thresholds for the same reason. FCNA provides no tolerance for drift.
    Importing one would make the screen materially looser (effective ~35%
    for up to two periods under the S&P/DJIM design).

# ---------------------------------------------------------------------------
# 4. INSTRUMENT AND CONDUCT RULES  (indices have no analogue for these)
# ---------------------------------------------------------------------------
instrument_rules:
  source: "FCNA Opinion, conditions 5-6 — VERIFIED"
  permitted:
    - common_shares
    - spot_settlement_of_actual_shares
  prohibited:
    - preferred_shares      # "participate only in profit and do not bear loss"
    - contracts_for_difference
    - margin_trading
    - short_selling
    - futures
    - forwards
    - options
    - other_derivatives
    - share_lending_for_a_fee     # iqrad
    - share_leasing_for_a_fee     # ijar
  applies_regardless_of_intent: true
  intent_note: "FCNA: 'The rules mentioned in this Fatwā will apply to both' capital appreciation and dividend intent."
  corroboration: "AMJA (Al-Sawy #79979) independently prohibits ALL options, citing IIFA Jeddah 1992 resolution 63."

data_basis:
  source: "FCNA Opinion, condition 7 — VERIFIED"
  fcna_text: "The latest available financial statements of the company should be used to apply these rulings."
  rescreen_trigger: "on each new filing of the issuer's financial statements"
  rescreen_calendar: NONE
  note: >
    FCNA gives no rebalance calendar. Do not import an index provider's
    quarterly/monthly review cadence — those are index-maintenance schedules.
  annual_vs_quarterly:
    fcna_silent: true
    operational_default: "ANNUAL statements (10-K) for both screening and purification"
    fallback_source: "FCNA's own phrase 'the financial period' (singular), read with the pro-rating rule"
    why: >
      "Latest available financial statements" could mean a 10-Q for a US
      issuer. But the purification rule pro-rates over "the financial period"
      and divides "the unlawful revenue by the number of shares," which reads
      naturally as one annual cycle. Applying it per-quarter without careful
      deduplication would multiply the obligation roughly 4x.
      MAGNITUDE OF THE AMBIGUITY: ~4x. This is not a rounding question.
    scholar_signoff_required: true

# ---------------------------------------------------------------------------
# 5. PURIFICATION — FCNA'S ONE DELIBERATE DEPARTURE FROM AAOIFI
# ---------------------------------------------------------------------------
purification:
  required: true
  source: "FCNA Opinion, condition 6 — VERIFIED verbatim"
  fcna_text: >
    "The shareholder must purify the unlawful income for the number of days the
    share was owned. Unlike the AAOIFI standard, which requires purification
    only if the share is owned at the time of issuance of financial statements,
    our council has determined that purification is required by whoever owned
    the share at any time during the financial period, prorating and disposing
    of the unlawful revenue per share based on the number of days of ownership."

  model: DAYS_HELD_ACCRUAL          # NOT a dividend tax, NOT a point-in-time snapshot
  triggered_by_dividend: false
  triggered_by_realized_gain: false
  owed_even_if_zero_dividends_received: true
  owed_even_if_position_closed_before_period_end: true
  rationale_source: >
    The base is the COMPANY's unlawful revenue per share. FCNA's document
    (restating AAOIFI, and adopting the mechanism): purification is owed
    "whether the company made profits or not, and whether it distributed
    profits or not."

  formula:
    expression: >
      owed = (company_unlawful_revenue / shares_outstanding)
             * shares_held
             * (days_held / days_in_financial_period)
    per_share_base_source: >
      "The unlawful revenue per share is calculated by dividing the unlawful
      revenue by the number of shares of the company's capital, as shown in the
      latest financial statements of the company." — this definition sits in
      FCNA's AAOIFI-restatement section, but FCNA's Opinion uses the exact term
      "unlawful revenue per share," so it is the only definition the document
      supplies. Grade: REPORTED, adopted.
    status: >
      DERIVED. FCNA states the PRINCIPLE and never the arithmetic. Any
      calculator producing a precise "FCNA number" is making the choices below
      on its own authority.

  parameters_fcna_does_not_specify:
    - id: day_weighting_denominator
      operational_default: "days in the issuer's financial reporting period (365/366 for an annual period)"
      fallback_source: "FCNA's own phrase 'during the financial period'"
      why: "The fatwa pro-rates within 'the financial period,' so the period's own length is the natural denominator."
      scholar_signoff_required: true
    - id: tranche_handling
      operational_default: "compute per lot; sum across lots; a partial sale closes only that lot's accrual"
      fallback_source: "none — pure engineering choice"
      why: "Lot-level accounting is the only construction that satisfies 'the number of days the share was owned' for a position built or trimmed in pieces."
      scholar_signoff_required: true
    - id: unlawful_revenue_line_items
      operational_default: >
        ALL interest income (operating and non-operating) + revenue from
        prohibited activities as separately reported in the financial statements
      fallback_source: >
        FCNA's own words "forbidden sales and interest"; corroborated by the
        post-2023 convergence of DJIM, S&P, MSCI and FTSE on including all
        interest income
      why: >
        FCNA names interest explicitly, so excluding non-operating interest
        (the pre-2023 DJIM/S&P convention) would be looser than FCNA's text.
        The FCNA-hosted article ties the 5% to IFRS 8 segment materiality,
        which implies the test operates on REPORTED financial-statement lines
        — advertiser-by-advertiser or customer-by-customer content is not a
        reportable segment and so would not enter the numerator on a literal
        reading. FCNA HAS NOT SAID THIS. It is an inference, not a permission.
      scholar_signoff_required: true

  capital_gains_purification:
    fcna_position: SILENT
    operational_default: "NOT IMPLEMENTED"
    why: >
      FCNA's document contains no provision for purifying the portion of a
      capital gain attributable to impermissible retained earnings or leverage,
      and does not raise the question. Some scholars do impose such a rule.
      Silence is neither permission nor exemption.
    scholar_signoff_required: true

  recipient:
    fcna_opinion: SILENT
    only_recipient_language_in_document: >
      "The unlawful revenue is to be disposed of by giving it away as charity
      without expectation of reward." — located INSIDE FCNA's description of
      AAOIFI, NOT restated as one of FCNA's own seven conditions.
    grade: REPORTED
    grade_note: >
      FCNA reproduced this approvingly in a unanimously approved fatwa and
      adopted the surrounding machinery, so reading FCNA as accepting it is
      reasonable. But FCNA did not make it a condition, and no FCNA text
      specifies it independently.
    operational_default:
      action: "give away as charity"
      claim_tax_deduction: false
      count_toward_zakat: false
      expect_reward: false
    fallback_source: "AAOIFI, via FCNA's approving restatement"
    why: >
      "Without expectation of reward" (la yaqsid bihi al-thawab) is the
      standard formulation meaning the giver earns no spiritual credit — it is
      DISPOSAL, not sadaqah. FCNA does not gloss it further and specifies NO
      recipient categories, NO tax treatment, and NO zakat interaction.
      Not claiming a deduction and not counting it toward zakat are the
      conservative defaults, not FCNA rulings.
    scholar_signoff_required: true

  methods_that_are_NOT_fcna:
    - id: percent_of_dividends
      description: "Purify X% of the dividends you received."
      actual_owner: >
        S&P Shariah's Dividend Purification Ratio:
        Dividends x (Non-Permissible Revenue / Total Revenue) — and S&P's own
        methodology marks it "provided to investors for purification purposes
        and IS NOT A COMPLIANCE RATIO." A fund-published purification factor
        stated as a percentage of the dividend follows this model (see §4.4).
      why_not_fcna: "FCNA's base is company revenue per share; a holder who received zero dividends still owes."
    - id: percent_of_your_profits
      description: "Give away the share of YOUR profits generated by the haram segment."
      actual_owner: "daytrading.com/halal — attributed to no body"
      hazard: >
        On that page FCNA is named in the sentence IMMEDIATELY PRECEDING this
        method, with no intervening change of attribution. This is an on-page
        conflation, not merely a search-summarizer artifact.
      why_not_fcna: >
        FCNA's base is the COMPANY's revenue per share, not the investor's
        profits. NOTE: the objection is that the METHOD is wrong, not that the
        number is impossible — a 4%-of-revenue impermissible segment at high
        margin can easily be 10% of profits while passing FCNA's 5% revenue test.
    - id: hold_less_than_a_quarter_then_skip
      description: "No purification if held under one quarter."
      actual_owner: "MuslimXchange"
      why_not_fcna: "FCNA requires pro-rata purification for ANY number of days held. This rule is foreclosed by the fatwa."

# ---------------------------------------------------------------------------
# 6. CONFLICT PROTOCOL
# ---------------------------------------------------------------------------
conflict_protocol:

  authority_ladder:
    1: "FCNA Council Fatwa, 'Opinion:' section — BINDING"
    2: "FCNA Council Fatwa, other sections (Fundamental Rulings, §5 edge cases) — binding where the Opinion is silent and they do not conflict with it"
    3: "FCNA Council Fatwa, its RESTATEMENT of AAOIFI — DESCRIPTIVE ONLY, not binding; use for definitions the Opinion presupposes (e.g. 'unlawful revenue per share') and mark them REPORTED"
    4: "FCNA Member fatwas (category-individual) — lower authority"
    5: "FCNA-hosted bylined ARTICLES (category-article) — NOT rulings. Cite for rationale only."
    6: "Everything else — evidence about that body, never about FCNA"

  rules:
    - id: fatwa_beats_article
      rule: >
        Where the fatwa and the FCNA-hosted article conflict, the fatwa governs.
        Known conflicts: total REVENUE (fatwa) vs total INCOME (article);
        "market value" (fatwa) vs "market cap of the total equity" (article);
        five sectors (fatwa) vs six including Defense/weapons (article).

    - id: no_hybrid_rulesets
      rule: >
        NEVER combine ratios from different bodies into one screen. A body's
        thresholds are calibrated to its own denominators, numerators, buffers,
        and averaging windows. The most common failure in this field is a
        "33% debt / total assets + 49% receivables / total assets" hybrid that
        belongs to NO body.

    - id: silence_is_not_a_gap_to_fill
      rule: >
        Where FCNA is silent, do NOT substitute another body's number under an
        FCNA label. Either apply no rule, or apply a NAMED substitution that is
        logged with source + reason + scholar-signoff status. Every such
        substitution in this file carries scholar_signoff_required: true.

    - id: vendor_verdicts_are_not_evidence_about_fcna
      rule: >
        A screener's PASS/FAIL is evidence about that screener's ruleset.
        VERIFIED: zero surveyed screeners (Musaffa, Zoya, Islamicly,
        MuslimXchange, Practical Islamic Finance) offer an FCNA-labelled screen.
        Before treating any AAOIFI-branded screen as an FCNA proxy, check TWO
        things per product:
          (a) is the market-value denominator SPOT or AVERAGED?
              Musaffa's published formula is a TRAILING 36-MONTH AVERAGE
              despite its prose saying "market cap" — so it is NOT an FCNA proxy.
          (b) does the 5% test INCLUDE interest income?
        Zoya's AAOIFI default is the only one described in FCNA-compatible
        terms, and even that is unconfirmed on spot-vs-average.

    - id: purification_is_never_outsourced
      rule: >
        No surveyed screener implements FCNA's days-held pro-rata rule, and a
        dividend-based fund factor is a different model (§4.4). Purification
        must be computed in-house from trade-level lot data, regardless of
        which vendor or fund performs the pass/fail screen.

    - id: fail_closed
      rule: >
        Missing denominator, missing statement, unclassifiable revenue line, or
        an unresolved sector question => FAIL, quarantine, and route to review.
        FCNA's stated default is prohibition; the screen is an exception, and an
        exception cannot be claimed on incomplete data.

    - id: log_the_provenance_of_every_number
      rule: >
        Every threshold applied must carry its issuing body in the audit record.
        A screen result that cannot name the body behind each of its numbers is
        not auditable and should not be relied on.

  disagreement_escalation:
    - "FCNA text vs FCNA text (fatwa vs article, or Opinion vs restatement) -> apply the ladder above; log the conflict."
    - "FCNA silent, two bodies disagree -> apply no rule; log; escalate to scholar. Do NOT pick the middle."
    - "FCNA vs a fund's own certification -> they are different questions. A fund certified under AAOIFI has not been certified under FCNA. Record both."
```

---

## 4. Applying the standard to an ETF — what to check

**Scope.** A fund's "halal" or "Shariah" label is a claim made by up to two parties — an **index provider** that screens, and a **fund-level** adviser or board that certifies — and neither is FCNA unless a document says so. This section is a checklist for testing any fund against §3. It names no fund and is not a recommendation. Grade every answer with the conventions at the top of this file (VERIFIED / REPORTED / UNVERIFIED / NOT FOUND), and record the document and date each answer came from.

### 4.1 Whose screen does the index apply, and on what denominator?

- **Identify the index and who owns and administers it.** The index provider's *current* methodology is the screen that actually governs the holdings. The fund's prospectus, SAI and website are fund-issued paraphrases of it and can lag or misstate it; where they disagree, the methodology governs. Compare dates, the number of ratios, and the denominator wording. A description that lists cash and receivables screens on a DJIM or S&P Shariah index matches the **pre-2023** regime (§2.1), and is stale.
- **Debt threshold and denominator.** Record the number *and* what it is divided by: spot market value (FCNA's text, §3 default), a trailing average of market cap (DJIM 24 months, S&P 36, IdealRatings 12 — §2.1–2.2), or **total assets** (MSCI Islamic, FTSE–Yasaar). A matching number on a different denominator is not a matching threshold; a total-assets test is neither uniformly looser nor uniformly stricter than FCNA's, because it depends on each company's price-to-book. Check the comparator too: `≤30%` is looser than §3's `<30%` at the boundary.
- **Deposits screen.** FCNA condition 3 screens interest-bearing deposits at <30% of market value. The current DJIM and S&P Shariah methodologies have **no** cash or deposits screen (VERIFIED, §2.1), so an index from those families omits FCNA condition 3 entirely. A broader cash numerator on an averaged denominator is not unambiguously stricter.
- **Receivables screen.** FCNA has none (§3 `receivables_or_liquidity`). An index that adds one is adding strictness, not conflicting — but it is not FCNA's rule.
- **Buffer, grace and cadence.** Index-maintenance devices (2pp buffers, 3-period grace, monthly/quarterly/annual reviews, a window for selling non-compliant holdings) decide how long a failing holding stays in the fund. FCNA provides none (§3 `tolerance_buffer`).
- **Sector list.** Compare to FCNA's five plus "etc." (§3 `activity_exclusions`). Extra sectors (defense, entertainment, tobacco, any GICS overlay) are the index's choice, not FCNA's.
- **Index fund or not?** Check the stated objective. A fund whose adviser may hold securities outside the index "when more consistent with Shariah" is actively managed: the *index* is certified, and the fund may deviate from it.

### 4.2 Is the certifier named?

- **Index level.** Does the methodology name the scholars on its Shariah board, or only that a board exists? An unnamed board is NOT FOUND, not VERIFIED.
- **Fund level.** Is there a certificate, and does it name and carry the signatures of individual scholars? Record whether it is a single signatory or a multi-scholar board, its date, its conditions (many are conditional on an annual Shariah audit or compliance report), and the date and lag of the latest annual report.
- **What the certificate certifies against.** "In accordance with AAOIFI standards" means the certifier *applies* AAOIFI; it is not AAOIFI certifying the fund, and it is not FCNA. Record each certification separately (§3 `disagreement_escalation`).

### 4.3 Does the fund lend its securities?

FCNA verbatim prohibits *"lending (iqrāḍ) or leasing (ījār) shares for a fee"* (§1.2). The SAI states whether a fund may lend portfolio securities; the annual report's statement of operations shows whether it did and what it earned. If it lends, a holder following FCNA is an indirect lender for a fee. Check derivatives authority in the same pass — FCNA bars all derivatives (§3 `instrument_rules`). The same question applies to the holder's own brokerage account (margin agreements, fully-paid lending programs).

### 4.4 How is purification handled — fund level or holder?

- Does the fund purify inside the fund (deducted or paid out by the adviser), or publish a factor for the holder to apply? If the holder: how often, where, and has anything actually been published yet?
- What is the model? A holding-specific computed percentage of the dividend (S&P's ratio, §3 `methods_that_are_NOT_fcna`), a flat rule-of-thumb percentage of the dividend, or nothing. Check the published figures against the stated policy (frequency, who computes it).
- **No dividend-based factor is FCNA's rule.** FCNA's base is the company's unlawful revenue per share, accrued by days held, owed even with zero dividends (§3 `purification`). Compute it separately from lot-level trade data whatever the fund publishes. Whether the obligation follows the investor through a fund wrapper at all is open (§5, Q9).

### 4.5 Is there a holdings file for look-through?

The only way to learn whether a fund that is not FCNA-screened is mostly FCNA-clean is to recompute §3 on each holding. That needs a full holdings file (identifiers, shares or weights, and an as-of date), not a top-ten list. Record its frequency and date, apply the §3 ratios to each holding on that holding's own latest statements, aggregate by weight, and treat missing data as FAIL (§3 `fail_closed`).

### 4.6 FX and REIT structure (general caveats)

- **FX.** For any non-US holding, the balance-sheet numerators are in the issuer's reporting currency at the statement date, while market value moves with the exchange rate. Convert both sides at the same date, state which rate was used, and do the same for unlawful revenue in purification. A USD-listed fund of foreign issuers still carries the underlying currency exposure.
- **REITs.** S&P DJI screens REITs with *"the same, globally consistent methodology utilized to screen all equity securities"* and notes that many REITs *"often fail the leverage ratio requirement"* (Orzano, *"Indexing Islamic REITs,"* S&P DJI, Aug 2022 — VERIFIED). Passing a market-value leverage screen caps debt relative to valuation; it does not require Islamic financing, so a REIT index is a screen, not a structure. The same paper notes that some jurisdictions (e.g. Malaysia) designate **i-REITs** that are *"considered Shariah-compliant… regardless of whether they meet the specific thresholds"* — record which standard such a holding actually met. Any split of a REIT fund into "Islamic-structured" and "conventionally financed" holdings is the reader's own classification, not the provider's; say so. Capitalised lease liabilities (ASC 842 / IFRS 16) and tenant income are open questions for REITs in particular.

### 4.7 The default reading

Unless a fund's own documents name FCNA's fatwa *and* its screen applies 30/30/5 with FCNA's denominators and a deposits screen, treat it as **not FCNA-screened** — a fact about certification, not a ruling on permissibility. Record the fund's own certification alongside, and compute FCNA purification separately in every case.

---

## 5. OPEN QUESTIONS FOR A SCHOLAR

Phrased so they can be taken directly to a qualified person. FCNA accepts questions at **fiqh@fiqhcouncil.org** / **https://fiqhcouncil.org/ask/**.

### On the denominator — the single largest gap

1. **What does "the company's market value" mean operationally?** Market capitalization of common equity, or enterprise value? Measured on what date? **Spot, or an average?** The fatwa specifies no averaging window; every index provider uses a different one (DJIM 24 months, S&P 36, IdealRatings 12). *Consequence: a company can pass on a 36-month average and fail on spot, or the reverse, on the same balance sheet.*

2. **The fatwa says "the latest available financial statements" — does that mean the annual report, or the most recent quarterly filing?** *Consequence: applying the purification rule per-quarter rather than per-year changes the amount owed by roughly 4x.*

3. **At exactly 30.00%, does the company pass or fail?** FCNA's Opinion says "must be less than 30%"; its own restatement of AAOIFI two paragraphs earlier says "should not exceed 30%." Which governs the boundary case?

### On purification — where FCNA's rule is distinctive and most likely to be implemented wrong

4. **What is the denominator of the day-weighting?** Days in the issuer's financial reporting period, or a fixed 365? What if the issuer's fiscal year is not 365 days?

5. **For a position built and trimmed in multiple tranches across the period, is the obligation computed lot-by-lot and summed?** Or on some average holding?

6. **Which financial-statement line items count as "unlawful revenue"?** All interest income including non-operating? Only separately reported prohibited-segment revenue? Gross or net?

7. **Is any purification owed on a capital gain** attributable to impermissible retained earnings or leverage? FCNA's fatwa does not raise the question. Some scholars impose such a rule; FCNA is silent, and silence is neither permission nor exemption.

8. **Who may receive purified money?** FCNA's Opinion says nothing. May it go to a masjid, an Islamic school, a da'wah organization — or must it go to the poor and needy? **May a US tax deduction be claimed on it? Does it count toward zakāh?** The only recipient language in the whole document ("charity without expectation of reward") sits inside FCNA's *description of AAOIFI*, not in its own conditions.

9. **Does the obligation follow the investor through an ETF wrapper?** FCNA's fatwa addresses company shares. Where an investor holds a screened *fund* rather than the shares directly, does the purification obligation follow them through the wrapper? NOT FOUND.

### On sectors — where FCNA has said nothing at all

10. **Does FCNA's "etc." extend to tobacco, weapons/defense, and entertainment?** All three are on AAOIFI's, DJIM's, MSCI's, and Saturna's lists. **None is on FCNA's.** An FCNA-hosted *article* by the fatwa's own co-author does list Defense/weapons — but it describes AAOIFI's screen, and the Council did not adopt it nine months later. Was that omission deliberate?

11. **Does revenue from advertising by impermissible advertisers enter the 5% numerator?** The IFRS-8 segment-materiality rationale FCNA's own article gives for the 5% implies the test runs on *reported* financial-statement lines, which would exclude advertiser-level content. **FCNA has not said this.** Is that reading correct?

12. **Does a cloud or infrastructure provider inherit its customers' impermissibility?** AMJA's 2011 employment fatwa says no ("having some clients with Haram products or services does not render your business to be a Haram one"); AMJA's 2022 technology resolutions impose a look-through duty on crypto miners; Saturna applies look-through in practice. **No North American body has ruled on this for equity screening.**

13. **Does a minority conventional-insurance segment disqualify a company?** FCNA lists insurance alongside banking as a *primary-activity* bar and gives no rule for a segment. AMJA grades insurance as *less* prohibited than conventional banking; FCNA draws no such gradation.

### On the standard itself

14. **Should a receivables or liquidity ratio be applied at all?** FCNA has none, and handles liquidity qualitatively at an absolute limit ("if **all** the assets… become debts"). Every number in circulation belongs to an index provider. **Should AAOIFI's 3/19 tangible-assets floor (≥30% of total assets) be added as a conservative overlay, or did FCNA deliberately omit it?**

15. **Is a tolerance buffer permissible?** FCNA provides none. Index providers use a 2-percentage-point buffer with a 3-consecutive-period grace — effectively permitting ~35% leverage for up to two periods. Should a real portfolio have any grace at all when a holding drifts over 30%, or must it be sold immediately?

16. **The fatwa's binding text says "5% of total **revenue**"; the FCNA-hosted article says "5% of total **income**"; AAOIFI SS-21 says "total income."** Which does FCNA intend? These are materially different denominators.

17. **May an AAOIFI-branded screener be used as an FCNA proxy for pass/fail?** The ratio *numbers* are the same, but the vendors' denominators are not: Musaffa's published formula uses a **trailing 36-month average**, not spot. And FCNA's purification rule is not implemented by any of them. Is a vendor's AAOIFI verdict acceptable evidence for FCNA compliance, or must the ratios be recomputed?

18. **Given that FCNA's fatwa states the default ruling on mixed companies is prohibition (per IIFA and the Muslim World League) and that permissibility is "by way of exception" —** how should that framing bear on portfolio construction? Should the exception be minimized (prefer fully compliant instruments where available, as AMJA's al-Haj argues: *"When investment in the first tier is possible, then one must do so"*), or applied freely to anything that clears the screen?

---

### Where the evidence is strong, and where it is thin

**Strong — build on this.** The FCNA fatwa itself. Its text, tier, date, authorship, and stability were verified independently multiple times: byte-identical PDF checksums across sessions, a line-by-line archive diff showing zero changes since publication, structural confirmation of Council tier via WordPress category metadata, and faithful reproduction of the source's own grammatical error across three separate extractions. The thresholds (30/30/5), the market-value denominator, common-shares-only, spot-only, the days-held purification rule, and the AAOIFI-origin attribution all survive adversarial attack. The negative findings — no receivables ratio, no pre-2024 ruling, no sector rule on defense/entertainment/tobacco/advertising — rest on exhaustive enumeration (84-URL sitemap crawls, a 28,101-URL Wayback CDX sweep, WordPress REST API searches), not on keyword luck. AAOIFI SS-21, the current DJIM and S&P methodologies, MSCI, and FTSE were verified against primary documents.

**Thin — verify before relying.** The operational meaning of "market value" (genuinely undefined by FCNA, and the fallback in §3 is a reasoned inference, not a ruling). The purification arithmetic (FCNA gives the principle, never the formula — every number in §3's `formula` block beyond the per-share base is derived). The recipient of purified money (REPORTED only, from FCNA's restatement of AAOIFI). The boundary case at exactly 30.00% (FCNA's corpus is internally inconsistent). S&P's exact 2023 removal date for its cash and receivables screens. AAOIFI SS-21's current status (no revision found, but that is absence of evidence — retrieval is intermittent and SS-59 could not be obtained). And any fund's own prospectus description of its own screen: a fund-issued paraphrase can lag or misstate the index methodology that actually governs it, so check it against the methodology (§4.1).