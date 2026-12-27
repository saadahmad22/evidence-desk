# === STANDARD === ethics-banking@0.1.0: interest-based banking (scaffold)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/ethics-banking/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:ethics-banking@0.1.0 BEGIN -->
```
STANDARD:      ethics-banking scaffold: interest-based banking (an overlay)
SOURCE:        N/A·NOT SOURCED (a scaffold: the template defines the activity and the test; every threshold is the operator's)
PUBLISHED:     N/A·NOT SOURCED (no publisher: the menu's sources carry their own dates)
VERIFIED:      2026-12-21 (each menu source quoted from the page as served that day; sha256 of its text in citations.json)
SET:           ethics-banking@0.1.0 · edition derived · terms BNK-Q<n> · authority template · framework ethical
READ FROM:     the menu's pages, each read on 2026-12-21: https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
```

## Exclusions by activity (ethics-banking)
- B7 test: per entry (entries). Excluded: interest-based banking revenue as a share of total revenue; option: all banks, Islamic banks included. [BNK-C1, BNK-C2]
- B7 open (BNK-Q2): a "core business" test or an all-banks scope: no source on the menu defines either; interim: none: held until the operator states the test.
- ethics-banking has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ethics-banking)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|

ethics-banking has no interest-bearing debt test
ethics-banking has no interest-bearing assets test
ethics-banking has no impermissible income test
ethics-banking has no illiquid floor test
ethics-banking has no receivables and cash test


```
READINGS:  one reading
```

## Instrument and conduct rules (ethics-banking)
- ethics-banking has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ethics-banking)
- ethics-banking has no purification test.

## Drift and grace (ethics-banking)
- ethics-banking has no drift and grace test.

## Undefined terms (ethics-banking)
```
DETERMINATION HIERARCHY   ethics-banking@0.1.0
  T1  the operator's own value, labelled user-authored — the standard
  T2  N/A·NOT SOURCED — no second source is read for this set
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  the operator's filled copy in the fork (the same id, `authority: user`), or a new version of this scaffold
```
```
BNK-Q1  B7 whether interest-based banking alone or all banking excludes a company, and by what test
    status:   OPEN
    interim:  none: held until the operator fills the value
    cites:    BNK-C1, BNK-C2
BNK-Q2  B7 a "core business" test or an all-banks scope: no source on the menu defines either
    status:   OPEN
    interim:  none: held until the operator states the test
    cites:    BNK-C1
```
<!-- set:ethics-banking@0.1.0 END -->

## Notes: every component the text names, and where it goes (ethics-banking)

| Block | Component | Goes to |
|---|---|---|
| B7 | interest-based banking revenue over total revenue | `act_banking_interest`, `revenue_share`, class `rev_interest` (BNK-Q1; BNK-Q2) |
| B7 menu | a 5% of total revenue share on the sector list | BNK-C1, BNK-C2 |
| B5 | no disposal value ships | absent; the operator adds one in the fork |
