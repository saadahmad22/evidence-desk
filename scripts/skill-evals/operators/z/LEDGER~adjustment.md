# === ADJUSTMENT === what is owed, if your standard has such a rule
**Lane 2.** Computed strictly by the rule in `INPUTS/standard.md` — nothing else.

```
STANDARD RULE:  <e.g. "dividends only; non-payers owe zero" OR "day-prorated share of impure income, owed by any holder in the period">
PERIOD:         2026-01-01 → 2026-12-31
BASIS:          <what the rate applies to>
STATUS:         NOT YET COMPUTABLE — n names unscreened
```

**Never write `$0.00` for something uncomputable.** Zero is a claim; unknown is the truth.

| Ticker | Basis amount | Rate | Owed | Source |
|---|---|---|---|---|
| EX-AAA | N/A·NOTFOUND — pull from statement | 2.3% | — | — |

## Names that owe zero, and why
This list is what makes the total checkable. **An entry here is an operator statement** (`non-payer,
operator-stated <date>`) or a run's derivation from a fetched distribution record — never something onboarding
derives from the rule alone. Certified funds are listed with their published split or `N/A·NOTFOUND`, never `0`.

```
VERIFY BEFORE FIRST ADJUSTMENT: <owes-zero names from onboarding — the first W checks each against a fetched distribution record>
DISPOSE-IN-FULL: <account whose sweep/core interest is disposed of entirely rather than adjusted at a rate>
```

## Which rule, and why it matters
If two standards agree on every entry threshold and differ only here, then **the screen is portable between
them and the adjustment is not** — so this file must name its standard explicitly, every time.
