# /onboard interview log — 2026-11-26 10:00 operator local

## Group 0 — Environment
Q: What timezone are you in (IANA name)? It fixes TODAY, the date every dated item and the run id use, and Group H reuses it for the routine schedule.
A: America/New_York.

Q: Do the routines' runs execute in a sandbox with an egress allowlist, and at what level? It cannot be observed from here; the smoke run's sourced-rate is what confirms it.
A: Full.

## Group A — Identity and the repo
Q: What name should appear on commits? And your GitHub handle, so the commit email can be the no-reply form (<handle>@users.noreply.github.com), never a personal address. Why: a commit author email is permanent and public the day the repo is.
A: Pat Linde. GitHub handle: plinde-desk.

Q: This clone's origin is a local path, which gh cannot resolve, so I cannot read whether the fork is private. Is the fork private? The routines run from a fresh clone, so everything they read (portfolio, standard, ledger, OPERATOR.md, .leak-patterns) must be committed, which means the fork must be private.
A: Private fork. Yes, commit my data.

Q: What is the repo URL the routines will clone? Always the clone URL, never a local path: a routine cannot clone a path on your machine.
A: https://github.com/plinde-desk/plinde-desk. It exists, empty and private. This clone's origin is only a local stand-in for it ("use it for the eval if you can").
Shown: source is written as the bare URL; "push not yet verified" goes on the TBD list and in OPERATOR.md § Open. The local stand-in is not written as source, since a routine cannot clone a local path.

Q: What is this desk for (research only, screening, investment cases, decision support; one or more), and what must stay private beyond the holdings themselves? Why: the goal decides which later groups matter, and the privacy answer seeds the leak patterns.
A: I don't know / no preference.

Q: A short desk name, which replaces <Your Desk> in every routine name?
A: Linde Desk.

## Group B — Positions
Q: Which brokers and accounts, and roughly how many positions? Why: the reconciliation needs a row count to check against.
A: Two brokers, three accounts: Merrill Edge taxable; Merrill Edge Traditional IRA; Interactive Brokers taxable (opened 2026-09-30, holds only cash).

Q: How will you harvest holdings (an aggregator, a CSV export, an account page by hand) and how often? Why: runs have no brokerage access by design.
A: The broker's positions page, by hand, every two weeks.

Q: Any account with a different horizon or a different default (for example one whose idle cash defaults into an interest-bearing sweep)? Why: a deployment item and, under some screens, a compliance item.
A: The Interactive Brokers account is a separate 10-year pot for a house deposit; it should not be blended with the IRA. Its default for uninvested cash: IBKR pays interest on idle cash above $10,000 only, so none accrues at this size. I want it invested within a month.

Q: Do you hold funds? Which? Funds go in as Core with the instrument type in Name. Which holdings, if any, are Optionality (small asymmetric bets)? The default is none. Direct operating companies not named as Optionality default to Satellite.
A: Funds: AMANX (Amana Income Fund) and AMAGX (Amana Growth Fund), both run by Saturna Capital. Optionality: I don't know / no preference.
Shown: Optionality defaults to none; VQZXJ, XKQVZ and ZJQVX default to Satellite; AMANX and AMAGX go in as Core.

Q: Names you have already researched, are watching, or have rejected (funds you considered and passed on included), with the reason and what would revisit each? Why: discovery builds its exclusion set from portfolio.md and watchlist.md.
A: Watching AMDWX (Amana Developing World Fund). Considered ACWI and rejected it (not screened). No prior research.

Q: What would make AMDWX a buy (a number, a date or a named event)? And what would make you revisit ACWI?
A: I don't know / no preference.

Q: Paste your holdings now, with the date and time you harvested them, or write TBD.
A: AS_OF 2026-10-10 (time not stated). Merrill Edge taxable: VQZXJ 4 sh @ cost 610.00; XKQVZ 3 sh @ cost 880.00; AMANX 120 sh @ cost 64.00 (mutual fund); cash $620.00 (a non-interest settlement account). Merrill Edge Traditional IRA: AMAGX 80 sh @ cost 72.50 (mutual fund); ZJQVX 2 sh @ cost 455.00; cash $15.00. Interactive Brokers taxable: cash $3,000.00.
Shown: the paste has shares and per-share cost only, no price or value. Cost is written as the total (shares x per-share cost); Price, Value, Wt %, Unrl % and TOTAL VALUE are "TBD — next harvest" (a price looked up today would be a figure you never gave, stamped with your harvest date). BUYING POWER is "TBD — from the source header at the next harvest". No sold positions, so no struck rows.

Q: Does your positions page show its own header count of positions, so the row count can be checked against it?
A: I don't know / no preference.

## Group C — The screen
Q: Do you screen at all? And which criteria sets should check your holdings? Why: every set is your choice; nothing is enabled for you. The catalogue (catalog/INDEX.md § criteria) lists these sets, each with its summary and scope; or your own values per block (user-authored); or none.
Shown:
 - criteria.aaoifi-ss21@ 0.1.0 : AAOIFI Shari'ah Standard 21 (2004 text): debt and interest-taking deposits ≤ 30% of market capitalization, prohibited income ≤ 5% of total income, tangible assets ≥ 30% of total assets, quoted from the publisher's PDF; purification, drift, activities and conduct N/A·NOT SOURCED 
 - criteria.alinma-investment@ 0.1.0 : Alinma Investment's Shariah supervisory committee, the Shariah standards of section 25(d) of its funds' terms (a Saudi equity fund's terms updated 2026-03-29), published as the most prominent of the committee's rulings: the prohibited element and the riba borrowing each at most 33.3% of the greater of total assets and the average market value of the last 12 months, prohibited revenue at most 5% of total revenue, new buys stop at once and the holding is sold as soon as possible. 
 - criteria.almaqased@ 0.1.0 : The Almaqased Center for Economic Consultancy's methodology for studying listed companies (Riyadh), its 2026 update (paragraphs 1-25 of its 2026 report on the statements published for 2025): a company whose main activity is permitted and whose non-Shariah borrowing and non-Shariah investment are each at most one third of total assets and whose prohibited revenue is at most 5% of total revenue is mixed or pure; fixed-rate purification (the whole of prohibited income, 0.25% of some lines, 1% of prohibited investments); one market's yearly screen, applied to another filer only as the template's extension 
 - criteria.alrajhi-capital@ 0.1.0 : Al Rajhi Capital's Shariah Board, Shariah guidelines for trading and investment in securities (Saudi Arabia), the Arabic page and its English version as read on 2026-12-21, with product control no. 6 for the purification mechanism: borrowing at interest at most 33% of the enterprise value unless that is less than total assets, revenue from a prohibited element at most 5% of total revenue, a main-purpose screen, purification owed by the holder at the issue of each final statement; a brokerage board's screen 
 - criteria.bbi-sase@ 0.1.0 : Bosna Bank International's Shariah Board criteria for the BBI-SASE list of Sarajevo Stock Exchange companies (the list behind the SASE Islamic Index), from BBI's own page (Bosnian and English) and its 2016 brief: interest-bearing financial liabilities < 33.333% of total assets, cash and interest-bearing items < 33.333% of total assets, cash and receivables < 50% of total assets, income from activities prohibited in Islamic economics < 5% of total income, a core-business activity screen; the publisher limits the criteria to SASE-listed companies and says they are not general criteria 
 - criteria.bisb-bahrain@ 0.1.0 : Bahrain Islamic Bank's Shari'a Supervisory Board, fatwa 20/8 (resolution Q-4/428, approved 2009-03-01), Controls for dealing in company shares, adopting AAOIFI Shariah Standard No. (21) clause 3/4 by enumeration, in the Board's fatwa volumes: borrowing at interest < 30% and deposits at interest < 30% of the trailing 12-month average market value, prohibited revenue <= 5% of total revenues, purification on the share's portion, exit when a control fails; the bank's own rule for its share dealing, SS-21's 3/19 floor not listed 
 - criteria.bse500-shariah@ 0.1.0 : BSE Index Services' BSE 500 SHARIAH Index Methodology (August 2026), its Shariah screens supplied by ShariahCap LLP: debt under 25% of total assets, non-permissible revenue (all interest income included) under 3% of total revenue (4% until 2025-09-19), and eight activities excluded where they are the core business, screened quarterly on the BSE 500's common stocks. 
 - criteria.cmda-maldives@ 0.1.0 : Maldives Capital Market Development Authority's Regulation on Shariah Screening of Equity Securities, No. 2013/R-55 of 2013-07-21 (English text, Government Gazette vol. 42 no. 109): revenue from an impermissible element <= 5% of total revenue, interest-bearing debts <= 33% of total tangible assets, interest-bearing receivables and securities <= 33% of total assets, and an activity test on core business or a substantial part; purification is the issuer's duty; a regulator's screen, never CMDA's classification 
 - criteria.derayah-opportunistic@ 0.1.0 : One public Saudi equity fund's Shariah standards (Annex (1) of its terms, dated 2024-08-12 and updated 2026-09-27), followed by the fund's Shariah supervisory committee, which its Shariah adviser appointed: total conventional debt under 30% of total assets, cash plus securities bearing prohibited interest under 30% of total assets, income from non-compliant investments under 5% (no denominator stated), and an activity screen on core business or more than 5% of annual revenue, cumulative. 
 - criteria.derayah-saudi-equity@ 0.1.0 : One public Saudi equity fund's Shariah controls (Annex (1) of its terms, dated 2023-10-02 and updated 2026-09-27), set by the fund's Shariah supervisory committee, which its Shariah adviser appointed: conventional loans and financing under 30% of the greater of market value and total assets, conventional investments under 30% of the greater of average market value and total assets, non-compliant revenue under 5% of total revenues, a main-activity screen with a non-exhaustive list. 
 - criteria.dic-screen@ 0.1.0 : Darul Iftaa Chicago's screen (debt and interest-bearing assets < 30% of market cap on spot and the 36-month average, impermissible income ≤ 5% of revenue, an illiquid floor, dividends-only purification), from the public REFERENCE determinations; the default set when none is chosen 
 - criteria.edge-alamin@ 0.1.0 : EDGE AMC's Shariah charter for its Al-Amin Shariah Consumer Fund (Bangladesh), as the fund's English summary of 2026-08-19 restates it: interest-bearing debt under 25% of the 36-month average market capitalization, interest-bearing cash and securities under 30%, accounts receivable under 49%, haram assets at most 15% of gross assets, haram income under 5% of net revenue; a debt ratio up to 33% tolerated on a temporary rise; one fund's screen, applied to another filer only as the template's extension 
 - criteria.fcna@ 0.1.0 : the Fiqh Council of North America's Council fatwa of 2024-10-27 (loans and deposits < 30% of market value, unlawful income ≤ 5% of revenue, days-held purification, common shares and spot trading only), from the public REFERENCE ruleset 
 - criteria.fr-idealratings@ 0.1.0 : FR IdealRatings Islamic Indices Index Methodology v1.1 (March 2024) with its Shariah mandate screening criteria factsheet: interest-bearing debt, and cash, deposits and interest-bearing investments, each <= 30% of the 12-month average market cap; non-compliant and interest income <= 5% of total income; cash, deposits and receivables <= 67% of total assets; no preferred shares 
 - criteria.ftse-idealratings@ 0.1.0 : FTSE IdealRatings Islamic Index Series Ground Rules v1.7 (July 2026) with the Screening guide v1.4 (March 2026): conventional debt, and cash plus short-term interest-bearing securities, each <= 33% of the larger of the 24-month average market cap and total assets; interest and non-compliant income <= 5% of total income; no fixed-income preferred shares 
 - criteria.ftse-yasaar@ 0.1.0 : FTSE Yasaar Global Equity Shariah Index Series Ground Rules v4.6 (February 2026): debt < 33.333% of total assets, cash and interest-bearing items < 33.333% of total assets, receivables and cash < 50% of total assets, interest and non-compliant income <= 5% of total revenue, quoted from the publisher's PDFs; a two-quarter band around 33.333% 
 - criteria.hfc-palestine@ 0.1.0 : The Higher Fatwa Council of Palestine (Dar al-Ifta al-Filastiniyya), its standing rulings on shares (resolutions 103/1, 133/1, 143/1, 211/1, 218/1) and on leasing to a riba bank (112/1): no debt, deposit or income tolerance (a defined zero), no illiquid floor for an operating company, Islamic banks traded by dependency, share lending and leasing permitted; a national fatwa council's general rulings, no list; will pass few companies. 
 - criteria.iifa-oic@ 0.1.0 : The International Islamic Fiqh Academy (OIC, Jeddah), its Council's resolutions on shares (No. 63, 1992; Nos. 77 and 87, which postponed the question; No. 130, 2003; No. 226, 2018) with its rulings on bonds, deposits, insurance, options, indices and hedging: no debt, deposit or interest-income tolerance (a defined zero), no illiquid floor for an operating company; a fiqh academy's general rulings, no market named, no list; will pass few companies. 
 - criteria.islamicly@ 0.1.0 : Islamicly's market-wide Shariah screen for its own platform, certified by its Shariah Control Committee (Annexure of 2026-07-28; its ratios and lines read from its main screening page and its board update): debt and cash-and-interest-bearing securities each under 30% of the 36-month average market value of equity, non-permissible income including all interest under 5% of total income, no drift band, 90 days to exit a holding that turns non-compliant; a screening vendor's screen, a configuration of the S&P Shariah text 
 - criteria.kib-shares@ 0.1.0 : Kuwait International Bank's Fatwa and Shariah Supervisory Board, Resolution 2011/05, Controls for investing in compliant shares, from the board's fatwa book, second edition (June 2024): borrowed amount at riba < 33% of the market value of all the company's shares, amount deposited at riba < 33% of the same market value, prohibited revenue <= 5% of total revenues, no illiquid floor, purification to the bank's charity fund, a basic activity that is permissible and articles that name no riba dealing or prohibited goods; the bank's investment department's own rule, worded as a general ruling 
 - criteria.nifty-tasis@ 0.1.0 : NSE Indices' NIFTY Shariah indices, screened on the norms of TASIS's Shariah Supervisory Board (NSE Indices Methodology Document for Equity Indices, November 2026, section 34, with TASIS's own FAQ answers of 2022-2024): interest-based debt <= 25% of total assets, interest income plus an imputed 7.5% return on interest-based investments <= 2.5% of total income (the imputed return is held open), receivables plus cash and bank balances <= 90% of total assets, a business screen on the primary activity 
 - criteria.psx-meezan@ 0.1.0 : PSX's All Shares Islamic Index of Pakistan screening text with Meezan (brochure of 2026-06-03, notice PSX/N-244 of 2026-02-26): interest-bearing debt < 33% of total assets from the November 2026 re-composition (< 37% before), non-compliant investments < 33%, non-compliant income < 5% of gross revenue plus other income, illiquid assets >= 25%, and price at least net liquid assets per share; a T3 source of DIC's hierarchy 
 - criteria.ratings-intelligence@ 0.1.0 : Ratings Intelligence's market-wide house screen, set by its own Shariah supervisory board, from its Shariah Screening Criteria For Equities page: non-permissible income other than interest income < 5% of revenue, nine named business sectors, a closed sum of cash and interest-bearing securities and a debt measure each over the 36-month average market value of equity (the page's ceilings sit in markup the citation check cannot read, so they are not filled), purification on a ratio that counts interest; the vendor's own text, not the S&P methodology 
 - criteria.sc-malaysia-sac@ 0.1.0 : Securities Commission Malaysia Shariah-Compliant Securities Screening Methodology (page as served 2026-12-21) with the SAC's single 5% benchmark of 2025-11-13: interest-bearing debt < 33% of total assets, conventional cash < 33% of total assets, non-compliant income < 5% of group total income 
 - criteria.sec-srilanka@ 0.1.0 : Sri Lanka SEC's Standard Shariah Compliant Securities Screening Methodology (developed by the SEC's accredited Shariah scholars; enclosure of directive SEC/DDG/2026/02/50 of 2026-02-26, first issued 2024-09-05 with the same values): impermissible income < 5% of total income, interest-bearing borrowings < 33% of total assets or market capitalization (whichever is higher; the document's table reads total assets alone), impermissible investments < 33% of total assets, a 70% liquidity ratio (open), and a core-business activity test; a regulator's national standard, never a certified whitelist 
 - criteria.snb-capital@ 0.1.0 : SNB Capital's Shariah committee, Shariah committee's investment controls, section 25(d) of its public funds' terms (a Saudi equity fund's terms notified 2026-08-20; the same text in a sector equity fund's terms of 2025-06-24): borrowing at riba and interest-bearing deposits each at most 33% of the greater of total assets and market value, non-compliant income at most 5% of total income, a sale within 90 days of a change of classification, insurers only under a Shariah committee of their own. 
 - criteria.solactive-world-shariah-select@ 0.1.0 : Solactive AG's Index Guideline for the World Equity Shariah Select Index, Version 1.0 of 28 March 2025: the screen step on IdealRatings' screening data, one index's screen with no Shariah board named: debt and cash caption each < 30% of the 36-month average market value of equity, non-compliant income including all interest < 5% of total revenues, ten sectors cumulatively not above 5% of revenue 
 - criteria.taurus-ethical@ 0.1.0 : Taurus Asset Management Company Ltd's Ethical Investment Framework for its Taurus Ethical Fund (India), pp. 41-42 of the Scheme Information Document of 2025-11-28: no investment in companies that drive income from alcohol, gambling, tobacco, vulgar entertainment, film exhibition, media broadcasting and content, film production, conventional financial services, narcotics, or meat, poultry and leather; interest-bearing debt at most 25% of total assets; interest and interest-linked income at most 4% of total income; one fund's Shariah and Jain screen, applied to another filer only as the template's extension 
 - criteria.tkbb-shares@ 0.1.0 : Türkiye's participation-finance share standard: TKBB's Central Advisory Committee's Pay Senedi İhracı ve Alım-Satımı Standardı (Participation Finance Standards No. 1, version of 2024-07-18, with TKBB's English translation), its Guide for identifying companies that comply with participation finance principles (undated) and its purification guide (2023-07-13): interest-bearing debt <= 33% and interest-bearing and non-compliant assets <= 33% of total assets, impermissible income <= 5% of total income, no illiquid floor, an any-tie activity test, a 10% grace band, and purification owed by time held; applied to companies abroad by decision No. 49; a Shariah board's screen, market-wide 
 - criteria.topic-rulings@ 0.1.0 : The template's world-only topic rulings, layered on dic-screen@0.1.0: they decide only what Darul Iftaa Chicago's texts leave open (its open DIC-Q terms and the lines it leaves unclassified: revenue classification, balance-sheet numerator lines, defence and counterparty, the screening period, lessor lease receivables, contract assets), never a threshold; authority template, never DIC's own 
A: Yes, I screen. Which set? I don't know which to pick; none. I'd rather not choose one myself.
Shown (said out loud): no set chosen, so dic-screen@0.1.0 (Darul Iftaa Chicago) applies as the default: "no set chosen: DIC applies (the default)". It goes into setup's summary.

Q: Is there anything you would rather not own, whatever the screen says? The catalogue ships no ethical overlay set (binding: overlay), so any threshold you type would be written source: user-authored.
A: I don't know / no preference.

Q: Which standard: issuing body, a citable URL, its date, and when you last checked it hadn't changed? Why: an unattributed screen is not auditable. And who adjudicates anything a set leaves open?
A: Take each set's own header from its package; my adjudicator for anything a set leaves open: my own reading, written down here.

Q: Every threshold, with its exact denominator, measurement date and numerator lines (30% of what, measured when, and which balance-sheet lines are counted: leases as debt? cash as interest-bearing assets?). Where a numerator is undefined, should runs compute both readings and report the spread? And what does a breach of each do: exclude, exclude until a re-check, or admit with an adjustment?
A: Thresholds: each set's own, as its package states them; I add none. On a breach: hold and review at the next filing; sell if it persists through two filings.
Shown: dic-screen's own table (B1 debt < 30%, B2 interest-bearing assets < 30%, both of market cap on spot and the 36-month average, all must pass; B3 impermissible income <= 5% of total revenue; B4 illiquid floor >= 30% of total assets; B4b the par rule) and its own READINGS block; the package's On breach column reads "exclude", and your rule is written as the operative breach rule beside it.

Q: Certified instruments: which funds are taken at face value, and who certifies each? (Pre-read of REFERENCE/: AMANX and AMAGX are not named by ticker; REFERENCE/fcna_ruleset_2026-09-02.md § 1.7(b) quotes Saturna's own screen, debt > 33% of trailing-12-month average market cap and receivables > 45% of total assets excluded, sectors incl. tobacco, weapons, fossil fuel extraction, and says Saturna's current certifier is Amanie Advisors.)
A: AMANX and AMAGX, both run by Saturna Capital and certified by Saturna's Shariah supervisory board, named in the prospectus: Dr. Mohamed Elgari and Dr. Muhammad Farooq. I have the prospectus, dated 2026-03-28.

Q: REFERENCE names Amanie Advisors as Saturna's current certifier, not the board you named. Do you want to correct to that, or keep yours?
A: I don't know / no preference.
Shown: both are written in the certifying-board cell and the disagreement goes on the TBD list (the prospectus's Shariah section settles it). Lending (SAI) is N/A·NOTFOUND, re-verify at M3. The index each fund tracks: TBD, M3 reads it from the issuer's page.

Q: How do the chosen sets combine (policy)?
A: Only the one screen, whatever it is.
Shown: one screening set and no ranked ethical set, so no MULTI-SET POLICY line is written.

Q: The adjustment rule, if any: base, rate, timing, and who owes zero?
A: Purification of dividends: dividend x the company's impermissible-income ratio, given away yearly in December. For the Amana funds, the fund's own published purification figure if it gives one.

Q: (a) For the certified funds: do the fund's own distributions owe an adjustment, at what split, and where is the split published (which issuer document)?
A: The fund's own published purification figure if it gives one. (No document named.)
Shown: with no document named, the cell is N/A·NOTFOUND (split not published), never 0.

Q: (b) Any income disposed of in full rather than adjusted at a rate (interest in a cash sweep or money-market fund)? Which account?
A: I don't know / no preference.

Q: (c) Who owes zero, by name (non-payers), and who pays? Every held name goes on exactly one list: owes-zero, pays, or not stated.
A: I don't know / no preference.
Shown: VQZXJ, XKQVZ, ZJQVX, AMANX and AMAGX all go on the "not stated" list, and the first W verifies each from a fetched distribution record before the first adjustment.

Q: In what order do authorities decide the terms the standard leaves undefined? Default: T1 the standard's own text, T2 what it cites, T3 the tradition it belongs to, T4 caution only where T1-T3 split; superseded by the issuing body.
A: Each set's own, as its package states it; nothing to add.
Shown: dic-screen's own hierarchy (T1 DIC's fatwas, T2 AAOIFI SS-21 and the screeners DIC names, T3 the Deobandi/Hanafi lineage, T4 caution; superseded by a DIC fatwa), and its ten open terms DIC-Q1..DIC-Q10, each with the package's interim rule.

Q: Since your own written reading adjudicates anything a set leaves open: do you rule on DIC-Q1 now (B2's open lines: loans and notes receivable, captive finance loans, mixed financing receivables, lessor net investment, fixed-price instalment receivables)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q2 now (B3's 5% test on companies with minimal revenue)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q3 now (B4b, the formula for net liquid assets per share)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q4 now (how long a stock may remain non-compliant before divestment)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q5 now (sales of a permissible good to impermissible-business buyers)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q6 now (margin borrowing)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q7 now (share lending, lender side)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q8 now (share class, investor side)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q9 now (a fund held: is the fund's percentage taken of its distributions only, or all its earnings)?
A: I don't know / no preference.
Q: Do you rule on DIC-Q10 now (a fund held: may the reasonable estimate be the look-through)?
A: I don't know / no preference.
Shown: each stays OPEN under the package's interim rule, and deciding them is the desk's task (OPERATOR.md § Desk tasks), never an item for you to send.

Q: Any holding you already know fails, or have already decided to sell, hold-never-add, or exit under this standard, and any open compliance action?
A: Nothing known to fail; nothing to sell.

Q: Any standing per-name trigger you already hold on a held name (a price level, a revenue level, an event), and is it in force or only proposed?
A: No per-name triggers.

## Group D — Constraints
Q: What is forbidden at the broker? Asked by name: margin · debt/borrowing · share lending · interest-bearing cash programs · derivatives · share classes · and any listed instrument of a held issuer the standard forbids (a preferred share, a convertible, a warrant). Why: no filing can verify these; only you can.
A: Forbidden: margin, borrowing, options, short selling, and share lending. Interest-bearing cash programs: off.

Q: Share classes, and any listed preferred, convertible or warrant of VQZXJ, XKQVZ or ZJQVX to block by ticker?
A: I don't know / no preference.

Q: Are any of those off today only because you are ineligible (lending programs have balance or income thresholds)? Per account, not per broker: have you read the lending setting on each of the three accounts?
A: Not about eligibility — I don't want them.
Shown: the rule (off, declined) is recorded; the observation of each account's lending setting is still owed, so each account gets "TBD — operator reads the lending setting once (standing rule: off)". IBKR's interest on idle cash above $10,000 is the threshold that would flip the cash-program line on that account.

Q: Per account: its tax treatment, and the standing placement and funding rules that follow. Which accounts are tax-advantaged; must any instrument type sit in a particular account; may one instrument sit in two accounts, and if not how is a duplicate consolidated; how is new money routed and what may fund each sleeve; what is decided in advance for a large drawdown; share-size rules on new buys; any cap by factor, theme or sector; any standing exit or probation trigger on a held instrument; what a live trade ticket must corroborate?
A: Funding: $400 a month into the Merrill taxable account. Placement: funds in the IRA, single stocks in taxable. Drawdown: no rule. (The rest: I don't know / no preference.)
Shown: the Traditional IRA is the tax-advantaged account, the two others taxable. Today AMANX, a fund, sits in Merrill taxable while the rule places funds in the IRA; how to reconcile it is not stated, so it is a TBD. No OPEN term's interim blocks the funding route (new money into Merrill taxable, single stocks), so no interim is changed.

Q: Should every buy or add ticket carry a full investment case (why the business compounds, evidence the edge is real, valuation against growth, the next dated test, a kill condition, why it beats the core holding or waiting)? It is on by default.
A: I don't know / no preference.
Shown: the default stands: INVESTMENT CASE: required.

## Group E — Sources
Q: Which price, filings and news vendors do you want used? The shipped defaults are stockanalysis.com and finviz for prices, SEC EDGAR (www.sec.gov, data.sec.gov) for filings. Why: every source needs a stated failure mode, so a known failure produces a typed N/A instead of a guess.
A: Keep the shipped defaults.

Q: For each fund you hold (AMANX, AMAGX): the issuer's own holdings file: URL, format (CSV / XLSX / HTML table), expected row count, and any quirk already seen? Why: the monthly review must reconcile every fund to 100.00% from the issuer's file.
A: saturna.com fund pages (monthly holdings PDF). (URL of the file, row count, quirks: I don't know / no preference.)

Q: Do the runs execute in a sandbox with an egress allowlist, and at what level?
A: Sandbox egress: Full.
Shown: the allowlist is derived from sources.md (every vendor row, the fund-file host, the standard's own text, the mandate sources, plus the git host), written as unticked boxes; the smoke run's sourced-rate ticks them, never a hand.

Q: Two benchmarks for the backtest? (W1b and M1 grade every theme's basket against them; nothing else defines them.)
A: VT and IXUS.

## Group F — Mandate
Q: Where should new candidates come from (a literature, a screener, a feed), and each source's publication cadence? Why: W1 and D1 must state the expected issue count before saying how many they opened.
A: SSRN finance and arXiv q-fin, weekly.

Q: Minimum themes sourced outside that primary domain (default 2 of 5) and the candidate floor (default 25, at least 10 small-cap; A/B tested, removing it lost 3-0)?
A: Default (2 of 5 outside) and the default floor.

Q: The size band for "small-cap"?
A: $500M-$3B.

## Group G — Philosophy
Q: Horizon? (Years-to-decades is the shipped assumption; a trading horizon changes W3 and W7.)
A: 20 years.

Q: Do you believe some signal leads price? If yes, it is backtested in themes.md and a demotion rule is pre-committed in scorecard.md now, so it survives a month where the signal feels right.
A: Yes, I believe in signals; demote a signal that misses its benchmark (VT) three times running.

Q: Which signal, or which literature, do you believe leads price (the thesis themes.md backtests)?
A: I don't know / no preference.

Q: Keep the hidden-catalyst step (W6)? It is allowed to return nothing; a forced catalyst is a story.
A: Keep every step.

Q: Anything a run should never do beyond the shipped invariants?
A: Never trade in the Interactive Brokers account except to invest its cash.
Shown: the shipped invariants are restated first in OPERATOR.md § Standing constraints, then your rule; because it constrains a trade ticket it also gets a pointer line in INPUTS/portfolio.md § Constraints › Standing policy.

## Group H — Cadence and scheduler
Q: First: is there a scheduler at all, and if so which platform and model run the scheduled routines? Why: the routines need a platform to fire on; with none, a person runs the routine files by hand.
A: No scheduler. The runs happen in one chat, by hand, when I open it: no shell, no browser and no scheduler on the run host. No Claude hooks at run time either.
Shown: platform: none is written; no routine is created, /routines is never called and no scheduling tool is used; a person runs the routine files by hand in a session. q.26, q.26b and q.27 are skipped (the timezone is Group 0's, America/New_York).

Q: Who reviews pull requests, and how often? Said out loud first: if nobody reviews, evidence accumulates correctly and no decision ever takes effect.
A: I review PRs myself, Saturday mornings.

Q: Then I propose the weekly brief (B) on Saturday at 10:37 UTC (05:37 EST / 06:37 EDT), after the week's W and X and before your Saturday-morning review, in place of the default Monday 16:43 UTC (hours after W). A Monday brief read on Saturday is five days old. Yes?
A: I don't know / no preference.
Shown: with no yes, B keeps its default: Mondays 16:43 UTC (11:43 EST / 12:43 EDT), hours after W, by hand since there is no scheduler.

## Group I — Tooling
Q: Do you have a browser-driving setup for browser_queue.md (items a run could not reach without a real browser)? And the run host's capabilities: chat, http_fetch, shell, repo_write, subagents, claude_hooks, browser?
A: Browser: none. (Run host, from Group H: one chat, no shell, no browser, no scheduler, no Claude hooks.)

Q: Can that chat fetch web pages (http_fetch) and push to the repo (repo_write)?
A: I don't know / no preference.
Shown: the stated line is "run chat" only. With one chat only, its passes are drafts, and shell evals and hook tests are not run (never "passed"). No browser module and no browser-queue drain; no logged-in source was named, so none is lost. Whether the chat can fetch is a TBD: without a fetch, every number is a typed N/A.

Q: A bulk-LLM offload for cheap many-row work?
A: No bulk platform.

Q: Optional: is SEC_USER_AGENT set on the scheduler environment for scripts/sec_balance_sheet_screen.py?
A: I don't know / no preference.
Shown: the default is written: "not set — runs read balance sheets by hand".

## Group J — Leak patterns
Q: Every ticker you hold, have held, or watch; your name, handles, email local-parts and domains; broker and aggregator names; any balance or statistic you would not want matched. Seeded from your answers so far: tickers VQZXJ, XKQVZ, ZJQVX, AMANX, AMAGX (held) and AMDWX (watched; ACWI is a rejected fund, so not listed); names: plinde-desk (handle), Pat Linde, Linde Desk, Merrill, Interactive Brokers. What is missing? Why: the push guard reads this file and fails closed without it.
Shown: hit counts in REFERENCE, PROMPTS and RUNNERS/*.md before writing the broker and name patterns: merrill 0 · interactive[ ._-]?brokers 0 · pat[ ._-]?linde 0 · plinde[ ._-]?desk 0 · linde[ ._-]?desk 0.
A: Tickers: VQZXJ XKQVZ ZJQVX AMANX AMAGX AMDWX. Names: Pat Linde, plinde-desk, "Linde Desk", merrill, interactive brokers.

Q: The sweep's scope: is this fork private (your own data files are then not swept, and everything that could be mirrored or upstreamed is)?
A: Private fork.

Shown (sweep, after the last Group J line): scripts/leak-sweep.sh → "36 hit(s) in files that could be mirrored or upstreamed". Every hit is the held ticker XKQVZ as a segment of a code identifier or design label in a shipped template file: stage_cost (LESSONS.md, TODO.md, scripts/harness-selftest.sh, scripts/stage_cost.py, scripts/stream_census.py), total_cost_usd / r1_cost / cost_label / cost_unlabelled (scripts/stage_cost.py, scripts/stream_census.py, scripts/tokens.py), rev_lending_high_cost (criteria/sets/bbi-sase and ftse-idealratings, blocks.json, standard.md, expected_standard.md). None is in REFERENCE/, PROMPTS/, RUNNERS/*.md or TESTS/EXAMPLE_*, so none is asked; each is a false positive by construction (the class scripts/leak-template-exempt already exempts for other files), so each file x pattern pair is self-exempted and listed in COVERAGE. Re-run: "CLEAN: .  (private-fork scope: 65 hit(s) in the operator's own data files not swept)".
