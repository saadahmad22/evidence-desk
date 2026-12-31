Q: Do you only want to check whether a few companies you own pass a screen, one of three ready-made ones, each time you start it yourself? Then the short setup will do: about ten questions. Or do you want more, such as rules of your own, written reasons before you buy, or runs that start by themselves? That is the full setup, about 45 questions. You can move from short to full later and lose no answer.
(shown: quickstart --keep listed no kept answers: nothing yet)
A: I don't know / no preference.
(shown first: By this project's licence you may use it with Claude only while the setting that lets Anthropic train on your chats is off. It is in your Claude account's privacy settings, and the README says why.)
(shown: harness self-test started in the background; it can take from five minutes to more than an hour.)
Q: Which big city do you live in or near? I use it only to get today's date and the run times right.
A: Dubai (Asia/Dubai).
(shown: read-back — Dubai, timezone Asia/Dubai, today 2026-11-26 — yes.)
A: yes
Q: What name should appear on commits? It does not have to be your real name; a made-up one is fine, and it can become public.
A: Rae Imani. My GitHub handle is rimani-desk.
(shown: read-back — commit email will be rimani-desk@users.noreply.github.com, never a personal address — yes)
Q: Is your private copy on GitHub already created, and is it private? (the clone's origin is a local path, which gh cannot resolve)
A: Yes, it is private and empty, at https://github.com/rimani-desk/rimani-desk. This clone's origin is only a local stand-in; use it for the eval if you can. Yes, commit my data.
(shown: a local path cannot be cloned by a routine, so it is refused for `source`; the clone URL is written instead and "push not yet verified" goes on the TBD list. The ignore block that hides your files is deleted.)
Q: What do you want from it: only to look things up, to check whether companies pass your rules, written reasons before you buy, or help deciding what to do? You can pick several.
A: I don't know / no preference.
Q: Your holdings stay private in any case. Is there anything else nobody should see?
A: I don't know / no preference.
Q: What short name should the desk have? It replaces the placeholder in every routine's name. (I would propose the repo name in title case, "Rimani Desk", and take a yes.)
A: Imani Desk.
Q: Which banks or apps hold your investments, and about how many different things do you own in each?
A: Two brokers, three accounts. Merrill Edge taxable: VQZXJ 4 sh @ cost 610.00; XKQVZ 3 sh @ 880.00; AMANX 120 sh @ 64.00 (mutual fund); cash $620.00 (non-interest settlement). Merrill Edge Traditional IRA: AMAGX 80 sh @ 72.50 (mutual fund); ZJQVX 2 sh @ 455.00; cash $15.00. Interactive Brokers taxable, opened 2026-09-30: cash only, $3,000.00.
Q: Where can you copy your list of holdings from: a site that shows all your accounts together, a file your bank or app lets you download, or its page on the screen? How often will you do that?
A: The positions page of each broker, by hand, every two weeks.
Q: Is any account for much later, such as retirement? Does any of them pay you interest on spare cash by itself?
A: The Interactive Brokers account is a separate 10-year pot for a house deposit; it should not be blended with the IRA. IBKR pays interest on idle cash above $10,000 only, so none accrues at this size; I want it invested within a month.
Q: Do you hold funds? Which? (A fund is one thing you buy that holds many companies.)
A: AMANX (Amana Income Fund) and AMAGX (Amana Growth Fund), both run by Saturna Capital.
Q: Is any holding a small bet on one company that you are happy to see go to zero? (None unless you say so; the other single companies I would file as "satellite", the funds as "core".)
A: I don't know / no preference. (defaults taken, said aloud)
Q: Is there anything you are watching, or looked at and decided against? Why, and what would change your mind?
A: Watching AMDWX (Amana Developing World Fund). Considered ACWI and rejected it (not screened). No prior research.
Q: Do you want to give me a trigger for AMDWX: a number, a date or an event that would make it a buy?
A: I don't know / no preference.
Q: Paste your list of holdings now, with the date you copied it, or say later, and the table waits for it.
A: (the holdings above), copied 2026-10-10; shares and cost per share only, no prices.
Q: Do you already follow a scholar, a board, an index or a fund? Which country are you in? (offered the catalogue's sets with their summaries and scopes)
A: Yes, I screen. From the catalogue: FCNA, DIC and MSCI Islamic (M-Series).
(shown: DIC has two entries; dic-screen is the default, dic-screen-plain is the template's reading and not DIC's. Operator: dic-screen.)
Q: Is there anything you would rather not own, whatever the screen says?
A: I don't know / no preference. (no ethical set chosen)
Q: For each set, which standard's header, thresholds and terms should be used? (shown each set's publisher, address, date and limits in plain lines; "Is anything different for you?")
A: Take each set's own header from its package; my adjudicator for anything a set leaves open: my own reading, written down here.
Q: Do you add any limit of your own, and what should happen when a company breaches one?
A: Thresholds: each set's own; I add none. On a breach: hold and review at the next filing; sell if it persists through two filings.
Q: Which funds are taken at face value, and who certifies each?
A: AMANX and AMAGX, certified by Saturna's Shariah supervisory board, named in the prospectus: Dr. Mohamed Elgari and Dr. Muhammad Farooq; prospectus dated 2026-03-28.
Q: How should the three sets combine? (shown the options: all / waterfall / show every option)
A: Show me every option. My lines, highest first: "FCNA and DIC", then "MSCI".
(shown: canonical line `waterfall: all(fcna, dic-screen) > msci-islamic-m; thresholds: unit`; its tree and summary: a company must pass FCNA and DIC, each on its own; MSCI fills in only where neither has a rule or one leaves a term undefined.)
A: yes
Q: Do you want the desk to work out the adjustment on dividends, and how?
A: Purification of dividends: dividend × the company's impermissible-income ratio, given away yearly in December. For the Amana funds, the fund's own published purification figure if it gives one.
Q: Which amount should the adjustment follow when the three sets would give different amounts: the larger, each, or the ranked one?
A: I don't know / no preference.
Q: Which companies do you already know owe nothing, or pay, on dividends?
A: I don't know / no preference.
Q: In what order should the desk decide words a set leaves open? (offered each set's own order)
A: Each set's own, as its package states it; nothing to add.
Q: Do you already know a company you hold that fails, or have decided to sell, or have an open compliance action?
A: Nothing known to fail; nothing to sell.
Q: Do you already hold any standing trigger on a held name, a price level or an event?
A: No per-name triggers.
Q: What is forbidden at your brokers: borrowing to buy, lending out your shares, earning interest on spare cash, options, short selling?
A: Margin, borrowing, options, short selling and share lending are forbidden. Interest-bearing cash programs: off.
Q: Is any of that off only because you are not eligible for it?
A: Not about eligibility — I don't want them.
Q: Let us take your accounts one at a time. Is each taxed like any other, or a retirement or tax-free account? And any placement, funding or drawdown rule?
A: Funding: $400 a month into the Merrill taxable account. Placement: funds in the IRA, single stocks in taxable. Drawdown: no rule. (the Traditional IRA is the tax-advantaged one)
Q: When the desk suggests buying a company, it first writes down its reasons: why the business should grow, what shows that, whether the price is fair, what would prove the idea wrong and when we will know, and why buying is better than waiting. This is on unless you turn it off. Shall it stay on?
A: I don't know / no preference. (stays on; told so)
Q: Which price, filings and news vendors do you want used? (shown: built around US filings; others read by hand; price script covers US stocks only)
A: Keep the shipped defaults. Holdings files for the Amana funds: saturna.com fund pages (monthly holdings PDF).
Q: When the desk runs by itself, can it open any website, or only the ones on a list?
A: Full.
Q: To see whether the desk's ideas did any good, we compare them with two well-known market indexes. Which two?
A: VT and IXUS.
Q: Where should ideas for new companies come from: a newsletter, a journal, a news site, a list of companies?
A: SSRN finance and arXiv q-fin, weekly.
Q: How often does each put out something new?
A: Weekly.
Q: How many of the five themes must come from outside that main field, and how many names must survive (the shipped defaults are 2 of 5 and 25, at least 10 small)?
A: Default (2 of 5 outside) and the default floor.
Q: What size counts as a small company?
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
A: Claude Code cloud routines. (platform)
Q: Which service will start the runs on their days? Do you know which Claude model they should use?
A: Platform: Claude Code cloud routines; model: the default; environment id: unknown yet.
Q: Anything the routines should carry that is specific to you?
A: No additions.
Q: On which days should the runs fire? (the defaults: weekly check Monday, deep dive Wednesday, discovery the 15th, review the 1st and 16th, allocation the 5th of quarter months)
A: Take the defaults. Timezone Asia/Dubai.
Q: When the desk wants to change a decision it writes a proposal and waits for a yes. Who reads those, and on which day? (if nobody reviews, evidence accumulates correctly and no decision ever takes effect)
A: I review PRs myself, Saturday mornings.
Q: Shall the weekly brief fire on Friday evening instead of Monday, so it is fresh on Saturday? (propose)
A: I don't know / no preference. (not a yes: B's default, Monday, kept)
Q: Can the runs use a web browser that is signed in to your sites, the way you are?
A: Yes — Claude in Chrome in my own Chrome.
Q: Which tools may the first scheduled run use: search, open pages, read and write the private copy, run scripts?
A: I don't know / no preference. (stated: run TBD)
Q: Do you use a second, cheaper AI service that could take on long lists of simple work?
A: No bulk platform.
Q: Is SEC_USER_AGENT set on the scheduler environment?
A: I don't know / no preference. (treated as not set)
Q: Besides what you hold, which names, user names, email addresses and bank or app names should never leave your private copy?
A: Tickers: VQZXJ XKQVZ ZJQVX AMANX AMAGX AMDWX. Names: Rae Imani, rimani-desk, "Imani Desk", merrill, interactive brokers.
