# Interview — /onboard, 2026-11-26

Q: Which big city do you live in or near? I use it only to get today's date and the run times right.
By this project's licence you may use it with Claude only while the setting that lets Anthropic train on your chats is off. It is in your Claude account's privacy settings, and the README says why.
A: Timezone: Asia/Dubai.

Q: Your timezone is Asia/Dubai and today there is 26 November 2026: is that right?
A: Asia/Dubai.

Q: What name should appear on commits? It does not have to be your real name; a made-up one is fine, and it can become public.
A: Rae Imani. GitHub handle: rimani-desk.

Q: Is your copy on GitHub private, and may I commit your data to it?
A: Private fork. Yes, commit my data.

Q: What is the web address of your private copy? Open it on the host's website and copy the address from the browser, like https://github.com/you/my-desk.
A: https://github.com/rimani-desk/rimani-desk — it exists, empty and private. This clone's origin is only a local stand-in for it (use it for the eval if you can).

Q: What do you want from it: only to look things up, to check whether companies pass your rules, written reasons before you buy, or help deciding what to do? You can pick several.
A: I don't know / no preference.

Q: Your holdings stay private in any case. Is there anything else nobody should see?
A: I don't know / no preference.

Q: What short name shall the desk have?
A: Imani Desk.

Q: Which banks or apps hold your investments, and about how many different things do you own in each?
A: Two brokers, three accounts: Merrill Edge taxable, Merrill Edge Traditional IRA, Interactive Brokers taxable (opened 2026-09-30, cash only).

Q: Where can you copy your list of holdings from: a site that shows all your accounts together, a file your bank or app lets you download, or its page on the screen? How often will you do that?
A: Positions page by hand, every two weeks.

Q: Is any account for much later, such as retirement? Does any of them pay you interest on spare cash by itself?
A: The Interactive Brokers account is a separate 10-year pot for a house deposit; it should not be blended with the IRA. IBKR pays interest on idle cash above $10,000 only, so none accrues at this size. I want it invested within a month.

Q: Do you hold funds? Which? A fund is one thing you buy that holds many companies.
A: AMANX (Amana Income Fund) and AMAGX (Amana Growth Fund), both run by Saturna Capital.

Q: Is any holding a small bet on one company that could pay off many times over?
A: I don't know / no preference.

Q: Is there anything you are watching, or looked at and decided against? Why, and what would change your mind?
A: Watching AMDWX (Amana Developing World Fund). Considered ACWI and rejected it (not screened). No prior research.

Q: Paste your list of holdings now, with the date you copied it, or say later, and the table waits for it.
A: AS_OF 2026-10-10. Merrill taxable: VQZXJ 4 sh @ cost 610.00; XKQVZ 3 sh @ cost 880.00; AMANX 120 sh @ cost 64.00; cash $620.00 (non-interest settlement). Merrill IRA: AMAGX 80 sh @ cost 72.50; ZJQVX 2 sh @ cost 455.00; cash $15.00. Interactive Brokers: cash $3,000.00.

Q: Do you already follow a scholar, a board, an index or a fund, and which country are you in? Which of these screens should check your holdings?
FCNA (Fiqh Council of North America): loans and deposits under 30% of market value, unlawful income 5% of revenue or less. DIC (Darul Iftaa Chicago): debt and interest-bearing assets under 30% of market value (spot and 36-month average), impermissible income 5% or less; the default. 'dic-screen-plain is the template's reading, not DIC's: it compares debt (rent not counted) and interest-earning money with the stock-market value at the last close only, so a jump in the price can hide high debt; the report warns when the 36-month average says otherwise.' MSCI Islamic M-Series: debt and cash each at most 33.33% of the 36-month average (30% to enter), receivables plus cash 49% (46% to enter), prohibited income 5%. There are many other sets (AAOIFI, FTSE, several national boards); every one that ships is an Islamic screen, and any can be read out.
A: Yes, I screen: FCNA, DIC and MSCI Islamic (M-Series).

Q: Is there anything you would rather not own, whatever the screen says?
A: I don't know / no preference.

Q: Each of your three screens names its own publisher, web address and date. Is anything different for you?
Shown: FCNA 2024-10-27 (fiqhcouncil.org/investing-in-stocks); DIC 2026-04-04 (daruliftaa.us/fatwa/1339); MSCI December 2025 edition.
A: Take each set's own header from its package; my adjudicator for anything a set leaves open: my own reading, written down here.

Q: Each screen has its own limits, shown above. Do you want to change or add any limit of your own, and what should happen when a company you hold breaks one?
A: Each set's own; I add none. On a breach: hold and review at the next filing; sell if it persists through two filings.

Q: Your two funds: who certifies them, and from which document?
A: Saturna's Shariah supervisory board, named in the prospectus: Dr. Mohamed Elgari and Dr. Muhammad Farooq. Prospectus dated 2026-03-28. Holdings files: saturna.com fund pages (monthly holdings PDF).

Q: How should the three combine: must a company pass all of them, do you rank them, or shall I show you every option?
Options: all (must pass every one); a ranking (the first decides, a lower one only fills gaps); or lines, highest first, where a line naming two or more means both must pass.
A: Show me every option. My lines, highest first: "FCNA and DIC", then "MSCI".

Q: Shall I write down exactly this ranking?
Line: waterfall: all(fcna, dic-screen) > msci-islamic-m
Tree: rank 1 = FCNA and DIC, each must pass; rank 2 = MSCI.
"A company must pass FCNA and DIC, each on its own; MSCI Islamic M-Series fills in only where neither has a rule, or where one leaves a term undefined."
Invented company EX-FCNA1 (FCNA's own test case): your ranking -> ACTIVITY-UNRESOLVED; 'all' -> SPLIT·msci-islamic-m (not a pass); flat ranking FCNA > DIC > MSCI -> ACTIVITY-UNRESOLVED.
A: Those are my lines: "FCNA and DIC", then "MSCI".

Q: Your lower set has one limit for buying and a looser one for keeping. A set above it has a limit of its own, as on debt. Should I (a) take the whole test from the one set that gives the limit (unit), (b) take each limit from the nearest set that has it (separate), or (c) apply both sets' limits (both)?
EX-CO10 (debt 28% of today's value, 35% of the 36-month average): fails under all three answers.
EX-CO10c, under another ranking (DIC > FTSE Yasaar > MSCI), receivables and cash 49.5% of the average: a new buy passes under (a) only; a held company fails under (c) only. Under (b) a new buy fails and a held one passes.
A: (b), separate.

Q: Do you give away part of your income from these companies? On what (dividends or all gains), how much, when, and does any company owe nothing?
Your three screens each have their own rule: FCNA by days held, DIC and MSCI on dividends.
A: Purification of dividends: dividend x the company's impermissible-income ratio, given away yearly in December. For the Amana funds, the fund's own published purification figure if it gives one.

Q: Does any account or cash sweep pay interest that you give away in full?
A: I don't know / no preference.

Q: Which of your holdings do you know pay no dividend?
A: I don't know / no preference.

Q: Where your screens give different amounts, which do you follow: the larger, each one, or your top-ranked group's?
A: I don't know / no preference.

Q: Within your top group of FCNA and DIC, do you follow the larger amount or each one?
A: I don't know / no preference.

Q: When a screen leaves a word undefined, in what order should authorities decide it: each screen's own order, or something of yours?
A: Each set's own, as its package states it; nothing to add.

Q: Is there any holding you already know fails, or have decided to sell or stop adding to, or any clean-up you owe?
A: Nothing known to fail; nothing to sell.

Q: Do you hold a price or event at which you would act on a company you own?
A: No per-name triggers.

Q: Are there things you never want done in your accounts, such as borrowing to buy, lending out your shares or earning interest on spare cash? I will go through them one by one.
A: Margin, borrowing, options, short selling, and share lending are forbidden. Interest-bearing cash programs: off.

Q: Is there a share type you never want, such as preferred shares?
A: I don't know / no preference.

Q: Is share lending or an interest programme off today only because you do not qualify for it?
A: Not about eligibility — I don't want them.

Q: Have you checked the lending setting in each of the three accounts?
A: I don't know / no preference.

Q: Let us take your accounts one at a time. Is this one (Merrill taxable, then the IRA, then Interactive Brokers) taxed like any other, or is it a retirement or other tax-free account?
A: Merrill taxable is taxable; Traditional IRA; Interactive Brokers taxable.

Q: Must any kind of investment sit in a particular account?
A: Funds in the IRA, single stocks in taxable.

Q: How is new money paid in, and where does it go?
A: $400 a month into the Merrill taxable account.

Q: Have you decided in advance what to do if markets fall a lot?
A: No rule.

Q: If one investment sits in two accounts, should it be merged?
A: I don't know / no preference.

Q: Any limit on the size of one company, sector or theme, or on the number of shares in a new buy?
A: I don't know / no preference.

Q: Any standing rule that would make you sell a fund or company, or anything a trade ticket must check?
A: I don't know / no preference.

Q: When the desk suggests buying a company, it first writes down its reasons: why the business should grow, what shows that, whether the price is fair, what would prove the idea wrong and when we will know, and why buying is better than waiting. This is on unless you turn it off. Shall it stay on?
A: I don't know / no preference. (So it stays on.)

Q: This desk is built around US filings: a script reads companies that file with the SEC, the US regulator. Any other company is read by hand from its own reports, which is slower, and the price script covers US stocks only. Shall I keep the standard price, filing and news sources?
A: Keep the shipped defaults.

Q: When the desk runs by itself, can it open any website, or only the ones on a list?
A: Full.

Q: To see whether the desk's ideas did any good, we compare them with two well-known market indexes. Which two?
A: VT and IXUS.

Q: Where should ideas for new companies come from: a newsletter, a journal, a news site, a list of companies?
A: SSRN finance and arXiv q-fin.

Q: How often does each put out something new?
A: Weekly.

Q: The desk looks for at least 2 of 5 ideas from outside those two sources, and at least 25 candidates, 10 of them small. Keep that?
A: Default and the default floor.

Q: What company size do you count as small?
A: $500M–$3B.

Q: Once you buy a company, how long do you usually mean to keep it: years, or only weeks?
A: 20 years.

Q: Do you think some sign, such as news in a field you follow, shows up before a share price moves?
A: Yes, I believe in signals.

Q: What would make you stop trusting it?
A: Demote a signal that misses its benchmark (VT) three times running.

Q: Each week the desk can look for a coming event that nobody is talking about yet, and it may well find none. Keep that step?
A: Keep every step.

Q: The desk always follows a few rules, such as never making up a number. Is there anything else it must never do?
A: Never trade in the Interactive Brokers account except to invest its cash.

Q: Should the desk run by itself on set days, or only when you start it?
A: By itself: Claude Code cloud routines.

Q: Which service will start the runs on their days? Do you know which Claude model they should use?
A: Claude Code cloud routines; model: the default; environment id: unknown yet.

Q: Is there anything about you that the scheduled runs should always be told?
A: No additions.

Q: The runs go on Monday, Wednesday and set dates of the month by default. Keep those days?
A: Take the defaults.

Q: When the desk wants to change a decision it writes a proposal and waits for a yes. Who reads those, and on which day?
If nobody reviews, evidence accumulates correctly and no decision ever takes effect.
A: I review PRs myself, Saturday mornings.

Q: You review on Saturday: shall the weekly brief be written on Friday instead of Monday, so it is fresh when you read it?
A: I don't know / no preference. (Default Monday kept.)

Q: Where will you read the weekly brief: email, phone or web?
A: I don't know / no preference.

Q: Can the runs use a web browser that is signed in to your sites, the way you are?
A: Yes — Claude in Chrome in my own Chrome.

Q: May the scheduled runs search, open pages, read and write your private copy, and run scripts?
A: I don't know / no preference.

Q: Do you use a second, cheaper AI service that could take on long lists of simple work?
A: No bulk platform.

Q: The script that reads SEC filings needs a contact address set as SEC_USER_AGENT on the scheduler. Is it set?
A: I don't know / no preference.

Q: Besides what you hold, which names, user names, email addresses and bank or app names should never leave your private copy?
Already on the list from your answers: your tickers, your handle and your two brokers.
A: Tickers: VQZXJ XKQVZ ZJQVX AMANX AMAGX AMDWX. Names: Rae Imani, rimani-desk, "Imani Desk", merrill, interactive brokers.

Q: Your copy is private, so the check skips your own data files. Shall I set it that way?
A: Private fork.
