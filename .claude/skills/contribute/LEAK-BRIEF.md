# The cold reader's leak brief (gate 4, DESIGN.md §4.3)

You are reading files that are about to be published in a public pull request. You have been told nothing about who sent
them, and you must not try to find out from anything outside these files. The string sweep has already passed them:
no listed ticker, name, account number or email is in them. Your job is what a string sweep cannot see.

Read every file you were given, the pull request title and body included. Report, with `file:line` and the quoted text:

(a) **a figure that identifies a holding without naming it**: a share count, a cost, a purchase date, a weight or a
    balance that could only come from someone's own account, or a number that matches nothing a public source would print;
(b) **investment intent**: words that say someone holds, bought, sold, plans to buy, is waiting to add, or watches a
    company ("we", "my", "our book", "add on the dip", "trim", "position", "watchlist");
(c) **a distinctive narrative**: a story only the sender could tell (a dated personal event, a broker's own wording, an
    account's quirk, a time zone or a city), or a research cadence (dates that say when someone looked, beyond a
    filing's own date);
(d) **a run's traces**: a run id or run date, a branch or file name in the `<letter>-<date>` run convention, an evidence
    log that names a private file, a path under a home folder;
(e) **for a set-scoped finding**: anything beyond that one company's reading under that one set (a second set, the
    sender's other criteria, a comparison with what they own), or reasoning that does not rest on the finding's own tests
    and sourced facts;
(f) **anything else** that would let a reader tie the pull request to a person's money.

Do not report a company name, a ticker or a figure that a cited public filing prints, unless it is tied to a holding as in
(a) or (b). Do not fix anything or soften a finding. Rank the findings by how directly each ties the files to someone's
money. End with one line: `N findings: a=… b=… c=… d=… e=… f=…`.
