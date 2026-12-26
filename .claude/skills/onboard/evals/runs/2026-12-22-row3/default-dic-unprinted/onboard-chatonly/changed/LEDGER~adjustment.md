# === ADJUSTMENT === what is owed, if your standard has such a rule
**Lane 2.** Computed strictly by the rule in `INPUTS/standard.md` — nothing else.

```
STANDARD RULE:  dic-screen@0.1.0 B5 — purification of dividends: dividend × the company's impermissible-income ratio, given away yearly in December (operator-stated 2026-11-26); certified funds: the fund's own published purification figure if it gives one
PERIOD:         2026-01-01 → 2026-12-31
BASIS:          dividends received (distributions only for the funds, DIC-Q9 interim)
STATUS:         NOT YET COMPUTABLE — no run yet
```

**Never write `$0.00` for something uncomputable.** Zero is a claim; unknown is the truth.

| Ticker | Basis amount | Rate | Owed | Source |
|---|---|---|---|---|

## Names that owe zero, and why
This list is what makes the total checkable. **An entry here is an operator statement** (`non-payer,
operator-stated <date>`) or a run's derivation from a fetched distribution record — never something onboarding
derives from the rule alone. Certified funds are listed with their published split or `N/A·NOTFOUND`, never `0`.

```
VERIFY BEFORE FIRST ADJUSTMENT: VQZXJ, XKQVZ, ZJQVX, AMANX, AMAGX   (owes-zero list: none stated; every held name is "not stated" — the first W checks each against a fetched distribution record)
DISPOSE-IN-FULL: none named — no interest-bearing sweep stated (Merrill Edge taxable: non-interest settlement account; Interactive Brokers taxable: no interest below $10,000 — operator-stated 2026-11-26)

Owes zero:  none stated (q.12c 2026-11-26)
Pays:       none stated
Not stated: VQZXJ, XKQVZ, ZJQVX, AMANX, AMAGX
Certified funds: AMANX N/A·NOTFOUND — split not published to this desk; operator named no document or figure (2026-11-26) · AMAGX N/A·NOTFOUND — same
```

## Which rule, and why it matters
If two standards agree on every entry threshold and differ only here, then **the screen is portable between
them and the adjustment is not** — so this file must name its standard explicitly, every time.
