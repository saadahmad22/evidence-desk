# Glossary: one plain sentence per term

`/onboard` reads a term's sentence here when an operator does not understand a question (DESIGN.md §6.2, OQ 17f (a)).
Each entry is one sentence in everyday words, then, where it helps, an everyday example. A term the interview uses and
this file lacks is a gap: add it here, never explain it differently in a skill.

| Term | In plain words | Source |
|---|---|---|
| criteria set | A published rulebook for which companies you may own, turned into tests the tool can run; for example one scholars' board's screen. | DESIGN.md:112 |
| screening set | A criteria set that decides whether a company passes on its finances and business (debt, income, activities). | DESIGN.md:23 |
| ethical set | A criteria set of things you would rather not own whatever the screen says, such as weapons makers; it is checked after the screen. | DESIGN.md:112 |
| overlay | An ethical set applied on top of the screen: if it fails a company, the company fails, whatever the screen said. | DESIGN.md:24 |
| ranked set | A set you put in the policy's order, so a higher set decides first and this one only fills in what the higher one leaves open. | DESIGN.md:1801 |
| policy (`MULTI-SET POLICY:`) | The one line that says how two or more sets combine: every set must pass (`all`), or a ranking (`waterfall`). | DESIGN.md:26; DESIGN.md:516 |
| `all` | A company must pass every chosen set, each on its own figures; if they disagree the result is `SPLIT`, never a pass. | DESIGN.md:1795 |
| `waterfall` | The sets in your order of trust: the first decides every test it has, and the next is asked only where the first is silent. | DESIGN.md:1801 |
| intersection group | Two or more sets on one rank of the ranking: a company must pass all of them before the next rank is asked. | DESIGN.md:1804 |
| `SPLIT` | The sets you chose give different kinds of answer for this company (some pass, some hold or fail); it is printed with each set's verdict and is never counted as a pass. | DESIGN.md:979 |
| `DIFFERS` | A lower-ranked set gave a different kind of answer on a block from the lead set; it is printed with its own figures, and the lead's result stands. | DESIGN.md:980 |
| entry and stay thresholds | Two limits on one test: a stricter one to buy a company, and a looser one before you must sell a company you already hold. | DESIGN.md:119 |
| `thresholds:` (unit, separate, both) | Your answer to how a lower set's entry and stay limits combine with a higher set's own limit; it is printed in every report header. | DESIGN.md:1822 |
| numerator / denominator | The top and bottom of a ratio: for "debt is under 30% of market value", debt is the numerator and market value the denominator. | .claude/skills/onboard/SKILL.md:359 |
| undefined term / undefined | A word the rulebook uses without defining, so the desk must record who decides its meaning and what to do until then. | .claude/skills/onboard/SKILL.md:476 |
| interim rule | What the runs do with an undefined term until it is decided; for example, compute it both ways and report the gap. | .claude/skills/onboard/SKILL.md:494 |
| purification | Giving away the share of income a religious screen says came from a forbidden source; the tool shows an estimate, never an amount owed. | .claude/skills/onboard/SKILL.md:448 |
| disposal rule | The same idea for an ethical or secular set: an estimate of income you may choose to give away, never called purification. | DESIGN.md:25 |
| certified fund / certified | A fund whose own scholars' board says it passes a screen; the desk takes it at face value only when that board is named. | .claude/skills/onboard/SKILL.md:381; .claude/skills/onboard/SKILL.md:405 |
| `UNRATED` | Not screened yet, or a fund with no named certifying board; nothing is assumed, and the first weekly run starts the screen. | .claude/skills/onboard/SKILL.md:389 |
| `N/A·NOT SOURCED` | No public source states this value, so it is shown as missing, never guessed. | DESIGN.md:261 |
| `+local` | Your own edited copy of a published ethical set, called `<set-id>+local`; the published set itself is never edited. | DESIGN.md:202 |
| scaffold | An ethical set that ships with open values you fill in yourself; filling it is not tuning. | DESIGN.md:896 |
| investment case | The written reasons a buy is worth making: why the business compounds, the evidence, the price against growth, the next test, the reason to sell, and why it beats waiting. | DESIGN.md:523 |
| fresh clone | A new copy of the repository downloaded from the host with nothing carried over; a scheduled run starts from one, so only what you have saved and pushed is there. | .claude/skills/onboard/SKILL.md:184 |
| commit | One saved step in the history of your files, with your name and a date on it. | .claude/skills/onboard/SKILL.md:172 |
| scheduled run | The desk working by itself at a set time, without you starting it; you can also start every run by hand. | .claude/skills/onboard/SKILL.md:682 |
| routine | A scheduled run (weekly check, monthly review and the rest) that the scheduler starts from a fresh copy of your repo. | .claude/skills/onboard/SKILL.md:184 |
| scheduler | The service that starts the routines on their days; with none, you run the routine files by hand in a session. | .claude/skills/onboard/SKILL.md:668 |
| run host | The machine or service the runs execute on, and what it can do (fetch pages, run a shell, drive a browser). | DESIGN.md:376 |
| `modules.lock.json` | The list of every module and set your desk uses, each at an exact version, so a run uses exactly what setup chose. | DESIGN.md:935 |
| leak sweep | A search of the repo for your tickers and names before anything is pushed, so nothing private reaches a public copy. | SETUP.md:319 |
| Lane 2 | Changes that decide something (a verdict, a trade) go through a pull request you review; evidence goes straight in. | RUNNERS/_SHARED.md:99 |
| `TBD — <what would settle it>` | An answer nobody has yet, written with what would settle it, and listed on the coverage checklist. | .claude/skills/onboard/SKILL.md:15 |
| fork | Your own private copy of all these files, kept in your GitHub account; what you own and what you decide is written there and nowhere else (GitHub's Fork button makes a public copy, so do not use it: SETUP.md §1 shows how to make a private one). | .claude/skills/onboard/SKILL.md:184 |
| desk | This tool once it is set up for you: your files, your settings, and the checks it runs on them. "The desk decides" means the tool works it out from your rules and shows you why. | .claude/skills/onboard/SKILL.md:224 |
| sleeve | A label for why you own something, such as "core" for a broad fund you keep for years or "satellite" for a small bet on one company; every holding gets one label, and if you are not sure the setup proposes one and tells you. | .claude/skills/onboard/SKILL.md:249 |
| harvest | Reading your current holdings out of a broker or an aggregator so the repo knows what you own today. | .claude/skills/onboard/SKILL.md:238 |
| aggregator | A service that pulls your accounts from several brokers into one view, so you do not copy each by hand. | .claude/skills/onboard/SKILL.md:238 |
| screen | The test a company must pass before you may own it, written as numbered limits from a published standard. | .claude/skills/onboard/SKILL.md:120 |
| standard | The published rulebook your screen follows, with who issued it and the date you last checked it. | .claude/skills/onboard/SKILL.md:133 |
| cross-check | Retired: a second standard run beside the first, only to show where the two disagree. The desk no longer writes `CROSS-CHECK:`; each chosen set is judged on its own and a policy line combines them (SKILL.md q.11). | .claude/skills/onboard/SKILL.md:410 |
| adjustment rule | The rule for how much income to give away each period, and on what base. | .claude/skills/onboard/SKILL.md:443 |
| benchmark | An index your results are compared against, so you can tell whether the work added anything. | .claude/skills/onboard/SKILL.md:623 |
| backtest | Running a rule on past data to see what it would have done, before you trust it. | .claude/skills/onboard/SKILL.md:623 |
| determination | A written decision about what a rule means for one company, with the reasons and who made it. | .claude/skills/onboard/SKILL.md:476 |
| egress allowlist | The short list of web addresses a run is allowed to open; anything else is blocked. | .claude/skills/onboard/SKILL.md:610 |
| sandbox | A locked-down place a run executes in, where it can reach only what you allow. | .claude/skills/onboard/SKILL.md:610 |
| browser-driving setup | A way for a run to click through websites for you, such as a browser a program can control. | .claude/skills/onboard/SKILL.md:722 |
| bulk-LLM offload | Sending many small, similar tasks to a cheaper or free model so the main one is kept for the hard parts. | .claude/skills/onboard/SKILL.md:733 |
| `SEC_USER_AGENT` | A line naming you (an email) that the US filings site asks every automated reader to send, so it can contact you. | .claude/skills/onboard/SKILL.md:740 |
| candidate floor | The fewest names that must reach a run's candidate table each time (default 25, at least 10 small-cap), so the list never comes back thin. | .claude/skills/onboard/SKILL.md:641 |
| primary domain | The main field new ideas should come from, as opposed to the outside fields you add on purpose. | .claude/skills/onboard/SKILL.md:641 |
| themes | The trends or ideas you are watching, each with the signal that would make you drop it. | .claude/skills/onboard/SKILL.md:650 |
| signal | Something observable that you believe moves a price before the news does. | .claude/skills/onboard/SKILL.md:650 |
| hidden-catalyst / hidden-catalyst step | A run step that looks for an event nobody is discussing yet; it may find nothing, and that is fine. | .claude/skills/onboard/SKILL.md:654 |
| invariants | The rules every run follows whatever you choose, such as never inventing a number. | .claude/skills/onboard/SKILL.md:657 |
| small-cap | A small company by market value; you choose the size range that counts as small. | .claude/skills/onboard/SKILL.md:645 |
| horizon | How long you plan to hold an investment before judging it. | .claude/skills/onboard/SKILL.md:649 |
| pull request | A proposed change someone reviews and approves before it joins the main copy of the repo. | .claude/skills/onboard/SKILL.md:710 |
| fire days | The days of the week a scheduled run starts. | .claude/skills/onboard/SKILL.md:700 |
| tax treatment | How an account is taxed (taxable, deferred, tax-free), which decides what you place in it. | .claude/skills/onboard/SKILL.md:557 |
| smoke run | A first trial run that changes nothing important, only to prove the setup works. | .claude/skills/onboard/SKILL.md:100 |
| ticker | The short letter code a stock or fund trades under, such as the made-up EX-A; the leak sweep searches for yours. | .claude/skills/onboard/SKILL.md:291 |
| hold-never-add | A holding you keep but never buy more of; it stays in the portfolio and no new money goes in. | .claude/skills/onboard/SKILL.md:480 |
| cadence / publication cadence | How often a source puts out something new, such as issues per week or articles per day. | .claude/skills/onboard/SKILL.md:630 |
| demotion rule | The pre-agreed condition under which a theme or signal is dropped from your watch list. | .claude/skills/onboard/SKILL.md:650 |
| in force or only proposed | Whether a standing trigger already governs what the runs do (in force) or is only written down for later (proposed). | .claude/skills/onboard/SKILL.md:536 |
| trigger | A level or event you set ahead of time, such as a price or a revenue figure, that makes the desk flag a held name. | .claude/skills/onboard/SKILL.md:536 |
| placement and funding rules | Your standing rules on which kind of holding goes in which account and where new money for it comes from. | .claude/skills/onboard/SKILL.md:557 |
| sweep | A search of the repo for your private words before anything is pushed; the sweep must come back clean. | .claude/skills/onboard/SKILL.md:770 |
| scope | The set of files and patterns a sweep looks through. | .claude/skills/onboard/SKILL.md:770 |
| CLEAN | The sweep's result when no private word is found, or every hit has been read and explained. | .claude/skills/onboard/SKILL.md:770 |
| W6 | The weekly routine step that looks for hidden catalysts. | .claude/skills/onboard/SKILL.md:654 |
| platform | The service that runs your scheduled routines and the model they use. | .claude/skills/onboard/SKILL.md:682 |
| margin | Borrowing from the broker to buy more than your cash allows; many screens forbid it. | .claude/skills/onboard/SKILL.md:543 |
| share lending | Letting the broker lend out your shares to others for a fee. | .claude/skills/onboard/SKILL.md:543 |
| interest-bearing cash programs | Broker programs that pay interest on idle cash, which some standards forbid. | .claude/skills/onboard/SKILL.md:543 |
| ledger | The files in the repo that record your holdings, verdicts and decisions over time. | .claude/skills/onboard/SKILL.md:9 |
| cron | A short schedule line that says which days and times a routine starts; times are in UTC. | .claude/skills/onboard/SKILL.md:124 |
| leak pattern | A word or shape listed in the leak-pattern file that the leak sweep must never find in public files. | .claude/skills/onboard/SKILL.md:749 |
| `ACCOUNTS:` | The line in your portfolio file that lists your brokers and accounts, with roughly how many positions each holds, so a harvest can be checked against a row count. | .claude/skills/onboard/SKILL.md:235 |
| `AS_OF` | The date your holdings were last read from the broker; it is the harvest date you give, never today's date. | .claude/skills/onboard/SKILL.md:239 |
| adjudicate | To read each hit the sweep found and decide whether it is a private word that must go or a harmless match that you explain. | .claude/skills/onboard/SKILL.md:770 |
| `a_name_notes` | A made-up sample string in the leak-pattern rule, not a term: a name joined to other text by underscores or punctuation, as in `a_name_notes`, still matches, so a pattern must start and end with a letter or digit. | .claude/skills/onboard/SKILL.md:757 |
| `affects:` | The line on an open question naming the holdings you tie to it, or `affects: none named`. | .claude/skills/onboard/SKILL.md:483 |
| `BLOCKLIST:` | A line in your standard file naming the tickers of listed instruments your standard forbids (a preferred share, a warrant), so no lookup by company name can reach one. | .claude/skills/onboard/SKILL.md:545 |
| `BORDERLINE` | A screen status for a company close enough to a limit that the result could go either way; it carries a price or revenue trigger to re-check. | .claude/skills/onboard/SKILL.md:372 |
| breach | A company crossing a limit in your standard; the standard says what happens then, such as exclude, exclude until a re-check, or admit with an adjustment. | .claude/skills/onboard/SKILL.md:367 |
| `BRIEF_MENTION` | The repository variable holding the handle to notify when an organisation, not a person, owns your repo; set it to your own handle without the `@`. | .claude/skills/onboard/SKILL.md:708 |
| `BROWSER:` | The line in your operator file describing the browser-driving setup a run may use, with the facts that make it work. | .claude/skills/onboard/SKILL.md:722 |
| cap by factor | A limit on how much of the portfolio may sit in one factor, theme or sector, beyond the limit on a single name, written with what it does not block. | .claude/skills/onboard/SKILL.md:563 |
| repo / repo URL | The folder that holds all your files and their history on the host (GitHub), and its web address, such as `https://github.com/you/my-desk`. | .claude/skills/onboard/SKILL.md:210 |
| clone | To copy a repository from its web address; routines clone your repo fresh each time, so they need the web address, not a path on your machine. | .claude/skills/onboard/SKILL.md:184 |
| compliance action | Something still owed under your standard for a holding, such as a pending sale or a re-check, tracked until it is done. | .claude/skills/onboard/SKILL.md:517 |
| `CONFLICT` | A screen status for a company whose verdict turns on a fact that no document can answer; it is not used for an undefined term, which has its own rule. | .claude/skills/onboard/SKILL.md:518 |
| daily holdings file | The file a fund issuer publishes each day listing what the fund holds, with its address, format and expected row count noted so a run can read it. | .claude/skills/onboard/SKILL.md:597 |
| `desk_name` | Your short name for the desk; it replaces the placeholder in every routine name. | .claude/skills/onboard/SKILL.md:224 |
| `DISPOSE-IN-FULL:` | A line naming an account whose income (such as interest in a cash sweep) is given away in full rather than at a rate. | .claude/skills/onboard/SKILL.md:453 |
| `environment_id` | The identifier of the platform's run environment, if the platform has one, written into the routines file. | .claude/skills/onboard/SKILL.md:682 |
| `environment_network` | The setting for which web addresses the platform's run environment may reach, written into the routines file. | .claude/skills/onboard/SKILL.md:682 |
| `FAIL` | A screen status for a company that breaches a condition of your standard on its latest statements; the sale rule applies, whatever the price. | .claude/skills/onboard/SKILL.md:518 |
| `FLOOR:` | The line that sets the fewest names a run must bring to its candidate table: at least 25, of which at least 10 are small-cap (under your size band). | INPUTS/sources.example.md:42 |
| `hard_rule_suffix` | A block of fixed rules kept as its own key in the routines file and joined to the end of each routine prompt when the routine is created, so it comes last. | .claude/skills/onboard/SKILL.md:696 |
| lends | Whether a fund's own documents let it lend out its securities, with any cap on it; a column in the certified-funds table. | .claude/skills/onboard/SKILL.md:386 |
| `MENTIONS` | The operator-file field naming who is notified in a brief, by default the repo owner. | .claude/skills/onboard/SKILL.md:707 |
| `next_run_at` | The next start time the platform reports for a routine; it is read back after creation and compared with a clock to catch local-versus-UTC mistakes. | .claude/skills/onboard/SKILL.md:705 |
| `OPEN` | A status meaning the question is still undecided; its interim rule governs the runs until it is determined. | .claude/skills/onboard/SKILL.md:493 |
| `operator_timezone` | Your timezone as recorded in the operator file; cron lines stay in UTC and each cadence is written with your local time beside it. | .claude/skills/onboard/SKILL.md:700 |
| `PASS-CERTIFIED` | A screen status for a fund whose own named scholars' board says it passes; it is taken at face value and never re-screened. | .claude/skills/onboard/SKILL.md:388 |
| `PRIMARY:` | The line naming the main source new candidates come from, as opposed to the `SECONDARY:` sources. | .claude/skills/onboard/SKILL.md:630 |
| probation trigger | A pre-agreed condition on a held instrument, such as a fund shrinking below a size, that puts it on watch or ends the hold when it is met. | .claude/skills/onboard/SKILL.md:564 |
| purification split | The share of a fund's distributions that its issuer says came from forbidden income; it counts only when a named document gives it, and a distribution yield is not one. | .claude/skills/onboard/SKILL.md:450 |
| readings | The different ways a rule or an undefined term can be read; runs may compute both and report the gap between them. | .claude/skills/onboard/SKILL.md:363 |
| `routine_X` | The file for the X routine, `RUNNERS/routine_X.md`, which reads `x_queue.md` at its first step. | .claude/skills/onboard/SKILL.md:189; RUNNERS/routine_X.md:1 |
| `RULED` | A status meaning the question has been decided; it stays listed with the date and the ruling, kept for the record. | .claude/skills/onboard/SKILL.md:493 |
| `SECONDARY:` | The line naming the extra sources new candidates may also come from, after the `PRIMARY:` one. | .claude/skills/onboard/SKILL.md:630 |
| size band | The market-value cutoff below which a company counts as small-cap for you; it fills the `$<size band>` in the `FLOOR:` line. | .claude/skills/onboard/SKILL.md:645 |
| spread | The gap between the results of a narrow and a broad reading of the same undefined term. | .claude/skills/onboard/SKILL.md:364 |
| `status:` | The field on an open question saying where it stands: `OPEN`, `RULED` or `DETERMINED`. | .claude/skills/onboard/SKILL.md:486 |
| `TBD` | An answer nobody has yet; see `TBD — <...>`, which names what would settle it. | .claude/skills/onboard/SKILL.md:15 |
| `tiers:` | The field on a question listing which sources decided it, in the order of authority you gave. | .claude/skills/onboard/SKILL.md:493 |
| trade ticket | The written record of a proposed buy or sell with its reasons; a rule that constrains one gets a pointer in your portfolio file. | DESIGN.md:560 |
| `B3` | The rule that a number you did not fetch is never written from memory; after one retry it is a typed N/A. | PROMPTS/_CORE.md:91 |
| `C1` | The rule for what every screened instrument must state: its status, every ratio with its denominator and date, the standard used and the reason. | PROMPTS/_CORE.md:184 |
| `C5` | The rule that an undefined term is decided by the order of authorities you declared, never left as an open question. | PROMPTS/_CORE.md:227 |
| `D0` | The discovery step that lists everything you already own or watch, so none of it is proposed again. | PROMPTS/D_discovery.md:21 |
| `D1` | The discovery step that reads your sources over the last 30 days, states how many issues it expected and how many it opened, and picks the themes. | PROMPTS/D_discovery.md:26 |
| `M1` | The monthly step that reviews every theme ever logged and tests it against your two benchmarks over the full period. | PROMPTS/M_monthly.md:15 |
| `M3` | The monthly step that says what each holding actually does, and for a fund, which screen its index applies. | PROMPTS/M_monthly.md:21 |
| `M4` | The monthly step that looks inside each fund, from the issuer's own daily file, to show what you own twice and how concentrated the book is. | PROMPTS/M_monthly.md:24 |
| `M7` | The monthly step that proposes a rebalance: current against target weights, specific trades, and what you are choosing not to do. | PROMPTS/M_monthly.md:64 |
| `Q1`, `Q8` | `Q1` is the numbering of undefined terms in your standard (`Q1`, `Q2`, and so on); the allocation prompt's first step carries the same label. `Q8` is step 8 of the quarterly routine (`RUNNERS/routine_Q.md`), the step that applies your standing constraints in `INPUTS/portfolio.md` § Constraints. | .claude/skills/onboard/SKILL.md:481; PROMPTS/Q_allocation.md:11; RUNNERS/routine_Q.md:24; .claude/skills/onboard/SKILL.md:569 |
| `T1`, `T2`, `T3`, `T4` | The four tiers of authority for deciding an undefined term, strongest first: the standard's own text, what it points to, the tradition it belongs to, and caution. | INPUTS/standard.example.md:83 |
| `W1` | The weekly step that scans your literature source and states how many issues it expected and how many it opened. | PROMPTS/W_weekly.md:49 |
| `W1b` | The weekly step that tests each theme's basket of stocks against your benchmarks since the theme was first seen. | PROMPTS/W_weekly.md:70 |
| `W3` | The weekly step that explains every holding that moved up or down 5% or more in the week. | PROMPTS/W_weekly.md:119 |
| `W4` | The weekly step that re-screens only the instruments whose trigger fired and carries every other verdict forward. | PROMPTS/W_weekly.md:134 |
| `W7` | The weekly step that gives the verdict in three to five sentences: backdrop, biggest risk, biggest opportunity. | PROMPTS/W_weekly.md:193 |
| `BRIEF FIRES` | The line in your operator file giving the day and time the weekly brief is sent. | OPERATOR.example.md:57 |
| `READ ON` | The line in your operator file saying where you read the brief: email, phone or web. | OPERATOR.example.md:58 |
| `BULK PLATFORM:` | The line in your operator file naming the service that does cheap, many-row work, or saying there is none. | OPERATOR.example.md:67 |
| `BUYING POWER` | The cash the broker says you can spend now, as printed in your portfolio file's header. | INPUTS/portfolio.example.md:12 |
| `TOTAL VALUE` | The value of everything in your portfolio file as of the harvest date. | INPUTS/portfolio.example.md:10 |
| `HARVEST SOURCE:`, `KNOWN PITFALLS:` | Two comment lines under `AS_OF` in your portfolio file: where the holdings were read from, and the traps that source is known to have. | .claude/skills/onboard/SKILL.md:239 |
| `DETERMINATION HIERARCHY` | The block in your standard that says, once, the order of authorities that decide every undefined term. | INPUTS/standard.example.md:82 |
| `SUPERSEDED BY:` | The line naming the issuing body whose ruling would end a determination, which is then struck and kept for the record. | INPUTS/standard.example.md:87 |
| `TODAY` | Your local calendar date, fixed once at the start of setup and used for the setup's run id, every `since` date and every `(onboard)` stamp; it is never used as the date of a holdings file. | .claude/skills/onboard/SKILL.md:82 |
| `N/A·NOTFOUND` | The field exists and the run looked for it, but no source gave it; it is shown as missing, never guessed. | PROMPTS/_CORE.md:100 |
| `E-id` | The number of one fact in a run's evidence log, with its source and a verbatim quote; one E-id is one fact about one instrument. | PROMPTS/_CORE.md:67 |
| `B1`, `B10` | Two example test blocks of a criteria set, numbered as the set numbers them: one with a threshold of its own (`B1`) and one without (`B10`); the onboarding uses them to show what a lower set's limit does. | .claude/skills/onboard/SKILL.md:428 |
| `B7` | The example ethics block (an ethical set's test on one activity) used to show an overlay failing a company. | .claude/skills/onboard/SKILL.md:417 |
| `B5` | The block of a set that holds its disposal rule; its label is `disposal` for an ethical or secular set, never purification. | .claude/skills/onboard/SKILL.md:471 |
| `EX-CO6`, `EX-CO8`, `EX-CO10`, `EX-ETH1` | Made-up example companies the onboarding shows, so you see what a rule does without any real name. | .claude/skills/onboard/SKILL.md:424; .claude/skills/onboard/SKILL.md:416; .claude/skills/onboard/SKILL.md:429 |
| `GOALS:`, `PRIVATE:` | Two lines in your operator file: what the desk is for (research only, screening, investment cases or decision support), and what must stay private. | .claude/skills/onboard/SKILL.md:220 |
| `MULTI-SET POLICY` | The line in your standard file that says how your chosen sets combine; see `policy (MULTI-SET POLICY:)`. | .claude/skills/onboard/SKILL.md:425 |
| `N/A·PAYWALL` | A source the run cannot open because it sits behind a login or payment; the value is shown as missing, never guessed. | .claude/skills/onboard/SKILL.md:728 |
| `PASS` | A screen status for a company that meets every limit of your standard on its latest statements. | .claude/skills/onboard/SKILL.md:417 |
| `SETS:` | The line in your standard file listing the criteria sets you chose, each with its exact version. | .claude/skills/onboard/SKILL.md:436 |
| `STANDARD RULE:` | The line in your adjustment file saying which option the adjustment follows when several sets apply, and which sets it draws on. | .claude/skills/onboard/SKILL.md:463 |
| `claude_hooks`, `http_fetch`, `repo_write` | Three things a run host may or may not be able to do: run Claude hooks (automatic checks), fetch web pages, and write to your repo; you state which it can. | .claude/skills/onboard/SKILL.md:724 |
| `entry_threshold` | A set's own limit for buying a company, stricter than the limit for keeping one; see entry and stay thresholds. | .claude/skills/onboard/SKILL.md:427 |
| `whole_company` | The default way a disposal estimate is attributed: the whole company's figures, not a share of it. | .claude/skills/onboard/SKILL.md:468 |
| broker | A company or app that holds your investments and buys and sells for you, such as a bank's investing app. | .claude/skills/onboard/SKILL.md:236 |
| index fund | A fund that simply holds every company on a published list, such as the 500 largest in a country. | .claude/skills/onboard/SKILL.md:271 |
| derivative | A contract whose value follows something else, such as an option on a share; many screens forbid it. | .claude/skills/onboard/SKILL.md:545 |
| preferred share | A special share that usually pays a fixed amount, much like interest; many screens treat it as debt. | .claude/skills/onboard/SKILL.md:546 |
| terminal | The window on your computer where you type commands instead of clicking; on a Mac it is the app called Terminal. | .claude/skills/onboard/SKILL.md:164 |
| handle | Your user name on the host (GitHub): the last part of your profile page's address, `github.com/<handle>`. | .claude/skills/onboard/SKILL.md:174 |
| BDS list set | A rule built on a published list of companies that groups calling for a boycott of Israel, or the UN, have named; none ships here, you can write your own from such a list. | .claude/skills/onboard/SKILL.md:317 |
