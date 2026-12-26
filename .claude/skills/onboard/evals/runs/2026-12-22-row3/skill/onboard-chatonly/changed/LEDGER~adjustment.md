# === ADJUSTMENT === what is owed, if your standard has such a rule
**Lane 2.** Computed strictly by the rule in `INPUTS/standard.md` — nothing else.

```
STANDARD RULE:  dividends only — dividend × the company's impermissible-income ratio, given away yearly in December (operator-stated 2026-11-26; draws on dic-screen@0.1.0 B5)
PERIOD:         2026-01-01 → 2026-12-31
BASIS:          dividends received; for AMANX and AMAGX the fund's own published purification figure, if Saturna gives one (N/A·NOTFOUND until a document is read)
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
VERIFY BEFORE FIRST ADJUSTMENT: VQZXJ, XKQVZ, ZJQVX, AMANX, AMAGX   (no owes-zero name stated; every held name is on the not-stated list)
DISPOSE-IN-FULL: none named (q.12b 2026-11-26)
```

- **Owes zero:** none stated (q.12c 2026-11-26)
- **Pays:** none stated
- **Not stated:** VQZXJ, XKQVZ, ZJQVX, AMANX, AMAGX
- **Certified funds:** AMANX fund-level: N/A·NOTFOUND — split not published (no issuer document named; operator's rule: the fund's own published purification figure, if Saturna gives one, 2026-11-26) · AMAGX fund-level: N/A·NOTFOUND — the same

## Which rule, and why it matters
If two standards agree on every entry threshold and differ only here, then **the screen is portable between
them and the adjustment is not** — so this file must name its standard explicitly, every time.
