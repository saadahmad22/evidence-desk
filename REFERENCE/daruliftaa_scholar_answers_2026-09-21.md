# Screening questions answered from primary sources — Darul Iftaa Chicago and FCNA / AAOIFI, side by side
Researched with the bulk-research kit pattern (`/offload-bulk`): sixteen questions, four batches, ~300 sources.
Every citation below was **re-fetched and its quote matched against the live page** (`python3
scripts/verify_citations.py REFERENCE/daruliftaa_scholar_citations.json`): **Darul Iftaa Chicago and FCNA — every
citation verified**, including a quote inside an FCNA PDF. The two same-lineage pages (askimam.org, islamqa.org)
sit behind a bot challenge and a JS shell, so they are reported *unreachable* — not verified, not refuted.
*(2026-10-12: the 1630 debt quote shipped here was a splice — the page's sentence about one company, its name swapped
for a pronoun — that the checker's fuzzy match passed. Replaced with the page's own criteria line; see
`daruliftaa_determinations_2026-10-11.md` § Corrections, and `LESSONS.md` on exact-substring checks.)*
This is research about published rulings, not a fatwa. Darul Iftaa Chicago and FCNA are two worked examples of
published standards of equal standing: the questions are posed against Darul Iftaa Chicago's corpus because it
answers many of them on the public record, and FCNA's position is given alongside wherever it differs. Either can
be configured as primary; the harness takes whichever the operator names in `INPUTS/standard.md`, and nothing
here says which standard a reader should follow. The method transfers to any standard. Put what you adopt into
`INPUTS/standard.md` with its source.

| # | Question | Answer | Sourcing |
|---|---|---|---|
| 1 | Debt numerator — bonds, commercial paper, leases, hybrids | Bonds, notes and commercial paper count. Leases: no body has ruled — report both ways. Hybrids: debt-like by analogy to AAOIFI's preference-share rule, pending a ruling. | DIC inferred, [1630](https://daruliftaa.us/fatwa/1630/) · low |
| 2 | Denominator and whether the two 30% tests combine | Spot market capitalisation; two independent gates. No body specifies an averaging window. A same-lineage (askimam) page reportedly uses total assets instead — unverified, the site is not script-reachable. | DIC silent · medium |
| 3 | Defence and government revenue | No percentage threshold. DIC judges the nature of the contract and the counterparty (supplying weapons to a regime committing genocide is prohibited, fatwa 1201). **FCNA's standards page lists "Defense/weapons" as a screened-out activity** — so the two bodies differ here: DIC by nature, FCNA by sector. Non-weapon defence work is not addressed explicitly by either. | DIC direct, [1630](https://daruliftaa.us/fatwa/1630/) · medium |
| 4 | Illiquid-assets requirement | 'Non-negligible' illiquid assets, no number. A predominantly cash-and-securities balance sheet likely fails; the classical rule prices an all-liquid company at par (fatwa 179). | DIC direct, [1055](https://daruliftaa.us/fatwa/1055/) · medium |
| 5 | Gains on a lawful business sold after a ratio breach | By DIC's activity-based dichotomy (1104, 192), a ratio breach on a lawful business does not convert capital gains into impermissible income; only dividend purification applies. Inferred, not directly ruled. | DIC inferred, [1104](https://daruliftaa.us/fatwa/1104/) · medium |
| 6 | Purification for a compliant non-dividend payer | Zero under DIC — purification is a share of dividends received; capital gains are exempt (1449). FCNA/AAOIFI disagree in principle and purify prorated revenue regardless of dividends. | DIC direct, [1449](https://daruliftaa.us/fatwa/1449/) · high |
| 7 | When purification is due | On receipt of each dividend (1104). FCNA/AAOIFI tie it to the reporting period instead. | DIC direct, [1104](https://daruliftaa.us/fatwa/1104/) · high |
| 8 | Grace period after a holding drifts out of compliance | None stated by any body. 1103: divest 'if the stock continues to remain non-compliant'. Index convention (three consecutive quarterly reviews) is a proxy, not a ruling. | DIC direct, [1103](https://daruliftaa.us/fatwa/1103/) · medium |
| 9 | Fractional shares (analogy only) | No direct ruling. By analogy to fractional gold (702), an individually specified broker book-entry fraction favours permissibility. | DIC inferred, [702](https://daruliftaa.us/fatwa/702/) · low |
| 10 | Share lending, lender side | FCNA prohibits lending shares for a fee, either side. DIC 1049 rules the borrower's fee ribā and is silent on the lender. | DIC direct, [1049](https://daruliftaa.us/fatwa/1049/) · high |
| 11 | Interest earned on one's own cash | Dispose of 100% (not purify at a rate), and switch to a non-interest option where one exists (1055, 634). No ruling makes the account itself impermissible when no alternative exists. | DIC direct, [1055](https://daruliftaa.us/fatwa/1055/) · medium |
| 12 | Advertising-funded companies | Not an excluded activity in DIC or FCNA. (FCNA's standards page does exclude **Defense/weapons** — see question 3.) DIC 909/994: a general ad platform is permissible and incidental haram ads do not taint the income. | DIC inferred, [909](https://daruliftaa.us/fatwa/909/) · medium |
| 13 | The 5% income test for low-revenue companies | Applied literally by every methodology; no alternative denominator or early-revenue exemption. | DIC silent, [1449](https://daruliftaa.us/fatwa/1449/) · medium |
| 14 | A majority-of-income test for a single stock | No. 30/30/5 applies per company; the majority test is for funds (1590). Fatwa 179 verified in full. | DIC direct, [179](https://daruliftaa.us/fatwa/179/) · medium |
| 15 | Who heads Darul Iftaa Chicago | Mufti Abrar Mirza, per the institution's team page. A widely-circulated summary attributing the institution to another mufti was wrong. | DIC direct, [page](https://daruliftaa.us/about-us/team/) · high |
| 16 | Buying with unsettled sale proceeds | Permissible when the broker charges nothing for the bridge — fatwa 1810 (quoted below). Share ownership transfers at trade date (1041). | DIC inferred, [1041](https://daruliftaa.us/fatwa/1041/) · low |

## Verbatim primary quotes (re-verified)

- **Debt numerator — bonds, commercial paper, leases, hybrids** — *"Their interest-based liabilities must be below 30% of their market capitalization"* — https://daruliftaa.us/fatwa/1630/
- **Defence and government revenue** — *"The presence of defense and government contracts does not inherently make an investment problematic; the government may be one of several clients, and the nature of the government contract is not necessarily offensive, and even if it is, it is not necessarily for use against Muslim interests."* — https://daruliftaa.us/fatwa/1630/
- **Illiquid-assets requirement** — *"The company should have a non-negligible amount of illiquid assets."* — https://daruliftaa.us/fatwa/1055/
- **Gains on a lawful business sold after a ratio breach** — *"If the company's primary activity is permissible, the impermissible portion reflected in the dividends must be given in ṣadaqa, while ṣadaqa is not required on capital gains."* — https://daruliftaa.us/fatwa/1104/
- **Purification for a compliant non-dividend payer** — *"In regard to purification, it is sufficient to calculate the percentage of non-compliant income from any dividends received and donate that amount in ṣadaqa... Capital gains, however, do not require purification."* — https://daruliftaa.us/fatwa/1449/
- **When purification is due** — *"Therefore, any such amount must be given in ṣadaqa immediately upon receipt, for example, when impure portions of dividends are identified."* — https://daruliftaa.us/fatwa/1104/
- **Grace period after a holding drifts out of compliance** — *"If one invests in a stock while it is compliant and it later becomes non-compliant, then although one does not need to divest immediately, if the stock continues to remain non-compliant, they should divest and reinvest elsewhere."* — https://daruliftaa.us/fatwa/1103/
- **Fractional shares — analogy: fractional ownership of a bullion bar** — *"Client holdings are recorded in Glint's internal ledger by weight, but ownership corresponds to an unspecified portion of a gold/silver bar... the precise fraction attributable to each client is unspecified, both from the client's perspective and Glint's."* — https://daruliftaa.us/fatwa/702/
- **Share lending, lender side** — *"Additionally, the trader is responsible for paying the broker a stock loan fee, interest on the value of the borrowed shares, and any dividends issued during the period in which the shares are borrowed. … In principle, any stipulated increase on a loan is considered ribā (interest) and is ḥarām."* — https://daruliftaa.us/fatwa/1049/
- **Interest earned on one's own cash** — *"The company should have a non-negligible amount of illiquid assets. … Any revenue generated through impermissible means must be given in ṣadaqa without the intention of reward."* — https://daruliftaa.us/fatwa/1055/
- **Advertising-funded companies** — *"It is impermissible for a person to promote any form of Allah's ﷻ disobedience... However, if the product is permissible... If a person creates such a platform where businesses can independently advertise themselves, such as a blog with a paid membership to post, it will be permissible."* — https://daruliftaa.us/fatwa/909/
- **The 5% income test for low-revenue companies** — *"In principle, stocks and ETF's are permissible to invest in provided the underlying meets the following criteria according the AAOIFI standards: … The company's core business operations must be Sharia-compliant…"* — https://daruliftaa.us/fatwa/1449/
- **A majority-of-income test for a single stock** — *"According to most scholars, a stock represents a share in the company's ownership. This is because the ʿurf (normative practice of people) considers the shareholders to be partial owners of the company as the profit is distributed among them, and its loss harms them."* — https://daruliftaa.us/fatwa/179/
- **Who heads Darul Iftaa Chicago** — *"Darul Iftaa Chicago is under the supervision of Mufti Abrar Mirza, who spent over 12 years researching and writing fatwas under the guidance of the world-renowned jurist Mufti Ebrahim Desai... In addition, he is the Head Mufti at Darul Iftaa Chicago, where he trains ʿulamāʾ in the field of issuing legal verdicts."* — https://daruliftaa.us/about-us/team/
- **Buying with unsettled sale proceeds** — *"When a trader sells a stock, the proceeds are subject to a standard T+1 settlement cycle… In practice, the brokerage is extending a loan to the trader to bridge the settlement gap… when a trader strictly uses the margin account to access their own unsettled funds, the brokerage does not charge any interest or fees for this specific loan. Because there is no cost associated with this arrangement, the practice is permissible."* — https://daruliftaa.us/fatwa/1810/

## Genuinely open after this research
Leases in the debt numerator · non-weapon defence work · fractional shares as ownership · a number behind
"non-negligible" illiquid assets · hybrid capital. These need a question put to the body itself, not more search.
> **2026-10-11:** all five are decided — as revisable determinations, not rulings — in
> `daruliftaa_determinations_2026-10-11.md` (§1, §3, §5, §6, §7), by a declared hierarchy, so that a screen can run
> until the body rules.
