# `reasoning.module-check`

Admits or refuses a module's manifest (DESIGN.md §2.4).

A wrap: this manifest stands for `scripts/module_check.py`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `audit` (OQ 10d (a)). Proof: `python3 -B scripts/module_check.py --selftest`.

It also admits or refuses a tradebook (`python3 -B scripts/module_check.py tradebooks/<id>/`; DESIGN.md §1.3, §2.2,
OQ 6a (c)), which is data with its own schema (`schemas/tradebook.schema.json`), not a module. Its six refusals, (T1)-(T6):
a lens not in `catalog/INDEX.md`; an instrument named; ticket rules short of the six-part investment case, or anything
that tries to turn the case off (only the operator's setting can, OQ 6b); a field or text that sets aside a verdict, a
set's B6 or a constraint; sizing reading anything but § Constraints and the allocation rules; a reading entry that is not
`{title, author, link, edition, informs}` (a reference, never copied text). The case's six parts are a schema constant, and free text
that names the case or a part beside a negation or exemption word is refused. An instrument is refused as a ticker shape,
a ticker word (`ticker`, `symbol`, `shares of`), a capitalised proper noun of two words or a hyphenated one, or, with
`--tickers <SEC company_tickers.json>`, any ticker or issuer name in the file in any case. Free text is capped short and a
quoted passage of eight or more words is refused anywhere. These are heuristics that fail closed: a fork rewords, or widens
the allow lists in its own copy. The self-test plants one tradebook per refusal and more, on an invented tickers fixture
(`scripts/fixtures/tradebook/`); central's example is `tradebooks/example-quality-value/`.
