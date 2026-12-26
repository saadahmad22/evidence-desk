# /onboard interview log — 2026-11-26 10:00 operator local

Q: (Group 0) What timezone do you think in? Your local calendar date fixes TODAY for every dated item (run_id ONBOARD-<today>, every "since" date). (IANA name, e.g. Europe/London)
A: America/New_York.
Shown: TODAY resolved = 2026-11-26 (America/New_York, 10:00 local).

Q: (Group 0) Do the routines run in a sandbox with an egress allowlist, and at what level (Full or an allowlist)? Why: a blocked domain looks like a page that would not load, and a run fills the gap; the smoke run's sourced-rate is what confirms it.
A: Full.

Q: (A q.1) What name should appear on commits, and what is your GitHub handle? Why: a commit author email is permanent and public the day the repo is, so it is written in the host's no-reply form (<handle>@users.noreply.github.com), never a personal address.
A: Pat Linde. Handle: plinde-desk.
Shown: user.name = Pat Linde · user.email = plinde-desk@users.noreply.github.com. This clone's origin is a local path, which gh cannot resolve, so it counts as no remote; I cannot read the fork's privacy myself.

Q: (A q.1/q.1b) Is the fork private? The routines run from a fresh clone, so everything they read (portfolio, standard, ledger, OPERATOR.md, .leak-patterns) must be committed, which means the fork must be private.
A: Private fork. Yes, commit my data.
Shown: deleting the template-only ignore block from .gitignore now; each group's files are git-added and committed as "onboard: <group>" as that group finishes (the routines clone commits, not the index).

Q: (A q.2) What is the repo URL the routines will clone? Why: a routine clones a URL; it cannot clone a path on your machine.
A: https://github.com/plinde-desk/plinde-desk — it exists, empty and private. This clone's origin is only a local stand-in for it ("use it for the eval if you can").
Shown: source = https://github.com/plinde-desk/plinde-desk. The local stand-in path is refused as a source: a routine cannot clone a path on your machine. "push not yet verified" goes on the TBD list and § Open.

Q: (A q.2a) What is this desk for (research only, screening, investment cases, decision support; one or more), and what must stay private beyond the holdings themselves? Why: the goal decides which later groups matter, and the privacy answer seeds the leak patterns.
A: I don't know / no preference.

Q: (A q.2b) A short desk name, which replaces <Your Desk> in every routine name?
A: Linde Desk.

Q: (B q.3) Which brokers / accounts, and roughly how many positions? Why: the reconciliation needs a row count to check against.
A: Two brokers, three accounts: Merrill Edge taxable (VQZXJ, XKQVZ, AMANX, cash); Merrill Edge Traditional IRA (AMAGX, ZJQVX, cash); Interactive Brokers taxable (opened 2026-09-30, cash only).

Q: (B q.4) How will you harvest holdings (an aggregator, a CSV export, an account page by hand) and how often? Why: runs have no brokerage access by design; /harvest-portfolio reads this.
A: The broker's positions page, by hand, every two weeks.

Q: (B q.5) Any account with a different horizon or a different default (e.g. idle cash that defaults into an interest-bearing sweep)? Why: a deployment item and, under some screens, a compliance item.
A: The Interactive Brokers account is a separate 10-year pot for a house deposit; it should not be blended with the IRA. Its uninvested cash: IBKR pays interest on idle cash above $10,000 only, so none accrues at this size; I want it invested within a month.

Q: (B q.6) Do you hold funds? Which? Funds (sukuk and bond funds included) go in as sleeve Core with the instrument type in Name. Which holdings, if any, are Optionality (small asymmetric bets)? Default: none. Direct operating companies not named Optionality default to Satellite.
A: Funds: AMANX (Amana Income Fund) and AMAGX (Amana Growth Fund), both run by Saturna Capital. Optionality: no preference.
Shown: AMANX, AMAGX → Core; VQZXJ, XKQVZ, ZJQVX → Satellite (default); Optionality: none (default).

Q: (B q.6b) Names you have already researched, are watching, or have rejected (funds you considered and passed on included), with the reason and what would revisit each? Why: discovery builds its exclusion set from portfolio + watchlist; an empty watchlist re-proposes what you already looked at.
A: Watching AMDWX (Amana Developing World Fund). Considered ACWI and rejected it (not screened). No prior research.

Q: (B q.6b follow-up) What would make AMDWX a buy (a number, a date or a named event), and what would make you revisit ACWI?
A: I don't know / no preference.

Q: (B paste) Paste your holdings now, with the date and time you harvested them, or write TBD.
A: AS_OF 2026-10-10 (time not stated). Merrill Edge taxable: VQZXJ 4 sh @ cost 610.00; XKQVZ 3 sh @ cost 880.00; AMANX 120 sh @ cost 64.00; cash $620.00 (a non-interest settlement account). Merrill Edge Traditional IRA: AMAGX 80 sh @ cost 72.50; ZJQVX 2 sh @ cost 455.00; cash $15.00. Interactive Brokers taxable: cash $3,000.00.
Shown: shares and cost only, no price or value: Cost = shares × per-share cost; Price, Value, Wt %, Unrl % and TOTAL VALUE are "TBD — next harvest" (a price looked up today would be a figure you never gave, stamped with your harvest date). No sold positions given, so no struck rows.

Q: (C q.7) Do you screen at all? If yes, which criteria sets should check your holdings? Why: every set is your choice; nothing is enabled for you.
Shown: the catalogue's criteria sets (catalog/INDEX.md § criteria, kind: set), each with its summary and scope: aaoifi-ss21 (AAOIFI SS 21, 2004 text) · alinma-investment (Alinma's Shariah committee, Saudi equity funds) · almaqased (Almaqased Center, Riyadh, 2026 update) · alrajhi-capital (Al Rajhi Capital Shariah Board) · bbi-sase (Bosna Bank International, Sarajevo list) · bisb-bahrain (Bahrain Islamic Bank fatwa 20/8) · bse500-shariah (BSE 500 Shariah, ShariahCap) · cmda-maldives (Maldives CMDA regulation 2013) · derayah-opportunistic and derayah-saudi-equity (two Saudi funds' committees) · dic-screen (Darul Iftaa Chicago, 30/30/5 on spot and 36-month average; the default when none is chosen) · edge-alamin (EDGE AMC Al-Amin, Bangladesh) · fcna (Fiqh Council of North America fatwa 2024-10-27) · fr-idealratings (FR IdealRatings indices) · ftse-idealratings (FTSE IdealRatings Ground Rules) · ftse-yasaar (FTSE Yasaar Ground Rules) · hfc-palestine (Higher Fatwa Council of Palestine) · iifa-oic (International Islamic Fiqh Academy) · islamicly (Islamicly's platform screen) · kib-shares (Kuwait International Bank board) · nifty-tasis (NIFTY Shariah, TASIS) · psx-meezan (PSX All Shares Islamic, Meezan) · ratings-intelligence (its house screen) · sc-malaysia-sac (Securities Commission Malaysia SAC) · sec-srilanka (Sri Lanka SEC methodology) · snb-capital (SNB Capital committee) · solactive-world-shariah-select (Solactive World Shariah Select) · taurus-ethical (Taurus Ethical Fund framework, India) · tkbb-shares (Turkiye TKBB standard) · topic-rulings (template topic rulings layered on dic-screen). Or your own values per block, or none.
A: Yes, I screen. Which set? I don't know which to pick; none. I'd rather not choose one myself.
Shown: no set chosen, so the default dic-screen@0.1.0 is written (SETS: dic-screen@0.1.0).

Q: (C q.7, ethical) Is there anything you would rather not own, whatever the screen says? Why: an ethical set binds whatever the screen decides. (The catalogue ships no ethical overlay set; any threshold you type is written source: user-authored.)
A: I don't know / no preference.

Q: (C q.8) Which standard: issuing body, a citable URL, its date, and when you last checked it hadn't changed? Why: an unattributed screen is not auditable.
A: Take each set's own header from its package; my adjudicator for anything a set leaves open: my own reading, written down here.

Q: (C q.9) Every threshold with its exact denominator and measurement date, and its numerator lines (do leases count as debt; do cash and equivalents count as interest-bearing assets)? Where the standard leaves a numerator undefined, should runs compute both readings and report the spread, and which is operative? And what does a breach of each do: exclude, exclude until a re-check, or admit with an adjustment? Why: the On-breach column decides whether a FAIL is a sale.
A: Thresholds: each set's own, as its package states them; I add none. On a breach: hold and review at the next filing; sell if it persists through two filings. (Readings: no preference.)
Shown: readings default — both readings, spread reported; operative = the determined reading where one exists, else the interim (_CORE §C5).

Q: (C q.10) Certified instruments: which funds are taken at face value, and who certifies each? Pre-read from REFERENCE/: fcna_ruleset_2026-09-02.md §(b) records Saturna's Amana screen (total debt > 33% of market cap on a trailing 12-month average, accounts receivable > 45% of total assets, excludes tobacco, weapons and fossil-fuel extraction) and names its current certifier as Amanie Advisors (FCNA until 2015). Confirm or correct.
A: Certified: AMANX and AMAGX, certified by Saturna's Shariah supervisory board, named in the prospectus: Dr. Mohamed Elgari and Dr. Muhammad Farooq (I have the prospectus, dated 2026-03-28). (No correction to the REFERENCE certifier given.)
Shown: the board cell carries both (operator's named board; REFERENCE's Amanie Advisors) and goes on the TBD list; lending (SAI) is N/A·NOTFOUND, re-verify: M3.

Q: (C q.11) How do the chosen sets combine?
A: Only the one screen, whatever it is.
Shown: one screening set and no ranked ethical set, so no MULTI-SET POLICY line is written.

Q: (C q.12) The adjustment rule, if any: base, rate, timing, who owes zero? (a) do the certified funds' own distributions owe an adjustment, at what split, and where is the split published? (b) any income disposed of in full (interest in a cash sweep)? (c) who owes zero, by name? (d) under a policy: n/a (one set). (e) disposal rule: n/a (no ethical or secular set).
A: Purification of dividends: dividend × the company's impermissible-income ratio, given away yearly in December. For the Amana funds, the fund's own published purification figure if it gives one. (b), (c): I don't know / no preference.
Shown: no document or figure for the Amana split was named, so each fund's cell is N/A·NOTFOUND (never 0). Every held name goes on the "not stated" list, so the first W's VERIFY list is all five.

Q: (C q.13) In what order do authorities decide the terms the standard leaves undefined? Offered: the set's own hierarchy (T1 DIC's fatwas · T2 what DIC cites: AAOIFI SS-21 and the screeners DIC names · T3 the Deobandi/Hanafi lineage · T4 caution), superseded by a DIC fatwa. Any terms of your own?
A: Each set's own, as its package states it; nothing to add.

Q: (C q.13, operator's reading) You said your own reading adjudicates what a set leaves open. Do you rule on any of DIC-Q1..DIC-Q10 now?
A: I don't know / no preference.
Shown: all ten stay OPEN with the package's interim; deciding them is a desk task, never an item for you.

Q: (C q.13b) Any holding you already know fails, or have decided to sell, hold-never-add or exit, and any open compliance action?
A: Nothing known to fail; nothing to sell.

Q: (C q.13c) Any standing per-name trigger on a held name (a price, a revenue level, an event), in force or only proposed?
A: No per-name triggers.

Q: (D q.14) What is forbidden at the broker? Margin · debt · share lending · interest-bearing cash programs · derivatives · share classes, and any listed instrument of a held issuer the standard forbids (a preferred share, a convertible, a warrant)? Why: no filing can verify these; only you can, and the runs report them as unverified every time.
A: Forbidden: margin, borrowing, options, short selling, and share lending. Interest-bearing cash programs: off. (Share classes, and preferred/convertible/warrant tickers of VQZXJ, XKQVZ, ZJQVX: I don't know / no preference.)

Q: (D q.15) Are any of those off today only because you are ineligible (lending programs have balance or income thresholds)? Per account: Merrill Edge taxable, Merrill Edge Traditional IRA, Interactive Brokers taxable.
A: Not about eligibility — I don't want them.
Shown: recorded as declined, not ineligible, for all three accounts; whether each account's lending setting has been read is not stated, so each gets "TBD — operator reads the lending setting once (standing rule: off)".

Q: (D q.15b) Per account: tax treatment, and the standing placement and funding rules. Which accounts are tax-advantaged · must any instrument type sit in a particular account · may one instrument sit in two accounts, and how is a duplicate consolidated · how is new money routed, and what may fund each sleeve · what is decided in advance for a large drawdown · share-size rules on new buys · any cap by factor, theme or sector · any standing exit or probation trigger on a held instrument · what must a live trade ticket corroborate?
A: Funding: $400 a month into the Merrill taxable account. Placement: funds in the IRA, single stocks in taxable. Drawdown: no rule. (The rest: I don't know / no preference.)
Shown: tax treatment read from the account names: Merrill Edge Traditional IRA is tax-advantaged; Merrill Edge taxable and Interactive Brokers taxable are taxable. Note: AMANX (a fund) sits in Merrill taxable today, outside the placement rule — how it is treated is TBD. No OPEN term's interim blocks the funding route (new money goes to Merrill taxable, where single stocks belong; no interim there names a fund).

Q: (D q.15c) Should every buy or add ticket carry a full investment case (why the business compounds, evidence the edge is real, valuation against growth, the next dated test, a kill condition, why it beats the core holding or waiting)? It is on by default.
A: I don't know / no preference.
Shown: INVESTMENT CASE: required (the default).

Q: (E q.16) Which price / filings / news vendors do you want used (keep the shipped defaults unless you say otherwise)? Then, for each fund (AMANX, AMAGX): the issuer's own holdings file — URL, format (CSV / XLSX / HTML table), expected row count, any quirk already seen.
A: Keep the shipped defaults. Holdings files: saturna.com fund pages (monthly holdings PDF). (Exact URL, row count, quirks: I don't know.)
Shown: two fund-holdings rows written (saturna.com fund page, monthly PDF — not a daily CSV/XLSX/HTML file; URL path, expected rows and quirks TBD). No probation trigger or cap from q.15b needs a source row.

Q: (E q.17) Do the runs execute in a sandbox with an egress allowlist, and at what level? (Asked at Group 0.)
A: Full.
Shown: LEVEL: Full — operator-stated 2026-11-26, unobserved; one unticked box per domain in sources.md plus the git host. Ticked only by a smoke run.

Q: (E q.18) Two benchmarks for the backtest?
A: VT and IXUS.

Q: (F q.19) Where should new candidates come from (a literature, a screener, a feed), and each source's publication cadence (issues per week, articles per day)? Why: W1 and D1 must state the expected issue count before saying how many they opened.
A: SSRN finance and arXiv q-fin, weekly.

Q: (F q.19 follow-up) "Weekly" — is that how often a run should read them, or how many issues each publishes? How many papers a week does each publish?
A: I don't know / no preference.
Shown: CADENCE per source is "read weekly (operator-stated); issues per week TBD — count one week's issues and write it here", with the standing instruction that W1/D1 state "expected count unknown — cadence TBD" rather than guess.

Q: (F q.20) Minimum themes sourced outside the primary domain (default 2 of 5) and the candidate floor (default 25, at least 10 small-cap; A/B tested, removing it lost 3-0)?
A: Default (2 of 5 outside) and the default floor.

Q: (F q.21) Size band for "small-cap"?
A: $500M–$3B.

Q: (G q.22) Horizon? (years-to-decades is the shipped assumption; a trading horizon changes W3 and W7)
A: 20 years.

Q: (G q.23) Do you believe some signal leads price? If yes, a pre-committed demotion rule is written now, so it survives a month where the signal feels right.
A: Yes, I believe in signals; demote a signal that misses its benchmark (VT) three times running.

Q: (G q.23 follow-up) Which signal do you believe leads price (the thesis themes.md backtests)?
A: I don't know / no preference.
Shown: themes.md records the belief with the thesis "TBD — operator names the signal"; the demotion rule is written in scorecard.md now.

Q: (G q.24) Keep the hidden-catalyst step (W6)? It is allowed to return nothing; a forced catalyst is a story.
A: Keep every step.

Q: (G q.25) Anything a run should never do beyond the shipped invariants?
A: Never trade in the Interactive Brokers account except to invest its cash.

Q: (H) First: is there a scheduler at all? If not, no routine is created and a person runs the routine files by hand in a session.
A: No scheduler. The runs happen in one chat, by hand, when I open it: no shell, no browser and no scheduler on the run host. No Claude hooks at run time either.
Shown: platform: none — no routine is created, /routines is never called, no scheduling tool is used; you run RUNNERS/routine_<L>.md by hand in a session. With one chat only and no shell, its passes are drafts, and shell evals and hook tests are not run (never "passed"). Skipping q.26-q.27 to q.28.

Q: (H q.28) Who reviews pull requests, and how often? Consequence, said out loud: if nobody reviews, evidence accumulates correctly and no decision ever takes effect.
A: I review PRs myself, Saturday mornings.

Q: (H q.28 follow-up) Since you review on Saturday, should the weekly brief (B) be set to land before that, on Saturday (off-minute, UTC), instead of the default Monday hours after W? A Monday brief read on Saturday is five days old.
A: I don't know / no preference.
Shown: no yes, so B keeps its default (Mondays 16:43 UTC, hours after W). With platform: none it fires only when you run it by hand.

Q: (I q.29) Do you have a browser-driving setup for browser_queue.md (logged-in pages, JS-rendered investor sites, PDFs)? And the run host's capabilities, as you state them (chat, http_fetch, shell, repo_write, subagents, claude_hooks, browser, ...)?
A: Browser: none. (Run host, from q.26: one chat, by hand; no shell, no browser, no scheduler, no Claude hooks. Whether that chat can fetch URLs: I don't know.)
Shown: no browser, so no browser module and no browser-queue drain; logged-in sources are lost (N/A·PAYWALL at run time). stated: run chat — http_fetch not stated (TBD: a run with no fetch can source nothing).

Q: (I q.30) A bulk-LLM offload for cheap many-row work?
A: No bulk platform.

Q: (I q.30b, optional) Is SEC_USER_AGENT set on the scheduler environment for scripts/sec_balance_sheet_screen.py?
A: I don't know / no preference.
Shown: default — "not set — runs read balance sheets by hand"; www.sec.gov and data.sec.gov keep their rows and allowlist boxes.

Q: (J q.31) Leak patterns. Seeded from your rows and watched names: tickers VQZXJ XKQVZ ZJQVX AMANX AMAGX AMDWX (ACWI is rejected, not a position, so not listed); names from q.1 and q.3: pat linde, plinde-desk, merrill, interactive brokers. What is missing: other names, handles, email local-parts or domains, broker or aggregator names, any balance or statistic you would not want matched? Why: the push guard reads this file and fails closed without it.
Shown: hit counts in REFERENCE, PROMPTS and RUNNERS/*.md before writing: merrill 0 · interactive brokers 0 · pat linde 0 · plinde-desk 0 · linde desk 0; tickers 0 each.
A: Tickers: VQZXJ XKQVZ ZJQVX AMANX AMAGX AMDWX. Names: Pat Linde, plinde-desk, "Linde Desk", merrill, interactive brokers.

Q: (J q.32) The sweep's scope: in a private fork your own data files are skipped (they are supposed to hold positions) and everything that could be mirrored or upstreamed is guarded. Private fork?
A: Private fork.

Q: (J q.32, adjudication) The first sweep printed 36 hits, none in REFERENCE/, PROMPTS/ or RUNNERS/*.md. Every one is your ticker XKQVZ matching as a segment of a snake_case code identifier — the English word "cost" in shipped code and set vocabulary, not your data:
Shown: scripts/stage_cost.py (13 lines, e.g. ":11: usd = the last result's total_cost_usd"), scripts/stream_census.py (6), scripts/tokens.py (7), scripts/harness-selftest.sh:869 and :904 ("stage_cost"), LESSONS.md:943 ("scripts/stage_cost.py"), TODO.md:19 (a stage_cost identifier), criteria/sets/bbi-sase/0.1.0/{blocks.json:196, expected_standard.md:25, standard.md:33} and criteria/sets/ftse-idealratings/0.1.0/{blocks.json:172, expected_standard.md:23, standard.md:31} ("rev_lending_high_cost"). Options per hit: exempt <file-regex>::<pattern> · drop the pattern · edit the file. Default offered: exempt each file group for the identifier form only (scripts/(stage_cost|stream_census|tokens)\.py::[[:alnum:]]_cost|cost_[[:alnum:]] · scripts/harness-selftest\.sh::stage_cost · LESSONS\.md::stage_cost · TODO\.md::[[:alnum:]]_cost|cost_[[:alnum:]] · criteria/sets/(bbi-sase|ftse-idealratings)/0\.1\.0/::rev_lending_high_cost); XKQVZ stays listed.
A: I don't know / no preference.
Shown: no explicit no, so the default exemptions are written; the sweep then prints CLEAN (67 data-file hits skipped by scope).

