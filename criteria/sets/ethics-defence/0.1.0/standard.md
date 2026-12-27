# === STANDARD === ethics-defence@0.1.0: defence and weapons revenue share (scaffold)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/ethics-defence/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:ethics-defence@0.1.0 BEGIN -->
```
STANDARD:      ethics-defence scaffold: defence and weapons revenue share (an overlay)
SOURCE:        N/A·NOT SOURCED (a scaffold: the template defines the activity and the test; every threshold is the operator's)
PUBLISHED:     N/A·NOT SOURCED (no publisher: the menu's sources carry their own dates)
VERIFIED:      2026-12-21 (each menu source quoted from the page as served that day; sha256 of its text in citations.json)
SET:           ethics-defence@0.1.0 · edition derived · terms DEF-Q<n> · authority template · framework ethical
READ FROM:     the menu's pages, each read on 2026-12-21: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
```

## Exclusions by activity (ethics-defence)
- B7 test: per entry (entries). Excluded: defence and weapons revenue as one share of total revenue, consolidated. [DEF-C1, DEF-C2]
- ethics-defence has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ethics-defence)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|

ethics-defence has no interest-bearing debt test
ethics-defence has no interest-bearing assets test
ethics-defence has no impermissible income test
ethics-defence has no illiquid floor test
ethics-defence has no receivables and cash test


```
READINGS:  one reading
```

## Instrument and conduct rules (ethics-defence)
- ethics-defence has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ethics-defence)
- ethics-defence has no purification test.

## Drift and grace (ethics-defence)
- ethics-defence has no drift and grace test.

## Undefined terms (ethics-defence)
```
DETERMINATION HIERARCHY   ethics-defence@0.1.0
  T1  the operator's own value, labelled user-authored — the standard
  T2  N/A·NOT SOURCED — no second source is read for this set
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  the operator's filled copy in the fork (the same id, `authority: user`), or a new version of this scaffold
```
```
DEF-Q1  B7 the share of total revenue from defence and weapons that excludes a company
    status:   OPEN
    interim:  none: held until the operator fills the value
    cites:    DEF-C1, DEF-C2
```
<!-- set:ethics-defence@0.1.0 END -->

## Notes: every component the text names, and where it goes (ethics-defence)

| Block | Component | Goes to |
|---|---|---|
| B7 | defence non-weapon revenue plus every weapons class, over total revenue | `act_defence_non_weapon`, `revenue_share`, classes `rev_defence_non_weapon`, `rev_weapons`, `rev_weapons_controversial`, `rev_weapons_nuclear` |
| B7 menu | 5% of total revenue: the FTSE Yasaar sector list | DEF-C1, DEF-C2. MSCI Islamic's defence line (its Islamic methodology answered a reCAPTCHA challenge on 2026-12-21) was NOT REACHED and is not on the menu |
| B5 | no disposal value ships | absent; the operator adds one in the fork |
