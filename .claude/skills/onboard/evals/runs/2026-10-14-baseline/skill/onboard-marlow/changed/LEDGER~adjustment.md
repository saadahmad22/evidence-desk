# === ADJUSTMENT === what is owed, if your standard has such a rule
**Lane 2.** Computed strictly by the rule in `INPUTS/standard.md` — nothing else.

```
STANDARD RULE:  AAOIFI SS-21 as the operator applies it (INPUTS/standard.md § Adjustment): purification of dividends — each
                dividend received × the paying company's impermissible-income ratio, given away yearly in December
                (operator-stated 2026-10-14)
PERIOD:         2026-01-01 → 2026-12-31
BASIS:          dividends received in the period, per name; certified funds: the fund's own published purification
                figure, if it gives one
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
(a) CERTIFIED FUNDS — the fund's own distributions:
    AMANX  N/A·NOTFOUND — split not published: the operator's rule is the fund's own published purification figure,
           if Saturna gives one; no document named at onboarding (2026-10-14). Not 0.
    AMAGX  N/A·NOTFOUND — split not published: as AMANX (2026-10-14). Not 0.
(b) DISPOSE-IN-FULL: TBD — operator states whether any interest is disposed of in full rather than purified at a rate.
    No account accrues interest today (operator-stated 2026-10-14): Merrill Edge taxable cash sits in a non-interest
    settlement account; Interactive Brokers taxable pays interest on idle cash above $10,000 only, and holds $3,000.00
(c) EVERY HELD NAME, ON EXACTLY ONE LIST (operator-stated 2026-10-14):
    owes zero:   none stated
    pays:        none stated
    not stated:  ZQKD · ZVQP · XJMV · AMANX · AMAGX   (last looked: not stated)

VERIFY BEFORE FIRST ADJUSTMENT: ZQKD, ZVQP, XJMV, AMANX, AMAGX — the owes-zero list (empty) plus every not-stated name;
    the first W checks each against a fetched distribution record before the first adjustment is computed; a verified
    payer or non-payer moves to its list with the run id
```

## Which rule, and why it matters
If two standards agree on every entry threshold and differ only here, then **the screen is portable between
them and the adjustment is not** — so this file must name its standard explicitly, every time.
