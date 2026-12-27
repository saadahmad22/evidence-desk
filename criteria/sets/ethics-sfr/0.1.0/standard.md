# === STANDARD === ethics-sfr@0.1.0: single-family homes owned at scale (scaffold)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/ethics-sfr/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:ethics-sfr@0.1.0 BEGIN -->
```
STANDARD:      ethics-sfr scaffold: single-family homes owned at scale (an overlay)
SOURCE:        N/A·NOT SOURCED (a scaffold: the template defines the activity and the test; every threshold is the operator's)
PUBLISHED:     N/A·NOT SOURCED (no publisher: the menu's sources carry their own dates)
VERIFIED:      2026-12-21 (each menu source quoted from the page as served that day; sha256 of its text in citations.json)
SET:           ethics-sfr@0.1.0 · edition derived · terms SFR-Q<n> · authority template · framework ethical
READ FROM:     the menu's pages, each read on 2026-12-21: https://www.banking.senate.gov/imo/media/doc/road_lii.pdf
```

## Exclusions by activity (ethics-sfr)
- B7 test: per entry (entries). Excluded: single-family homes held for rent, owned at scale (a count at period end). [SFR-C1]
- ethics-sfr has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ethics-sfr)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|

ethics-sfr has no interest-bearing debt test
ethics-sfr has no interest-bearing assets test
ethics-sfr has no impermissible income test
ethics-sfr has no illiquid floor test
ethics-sfr has no receivables and cash test


```
READINGS:  one reading
```

## Instrument and conduct rules (ethics-sfr)
- ethics-sfr has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ethics-sfr)
- ethics-sfr has no purification test.

## Drift and grace (ethics-sfr)
- ethics-sfr has no drift and grace test.

## Undefined terms (ethics-sfr)
```
DETERMINATION HIERARCHY   ethics-sfr@0.1.0
  T1  the operator's own value, labelled user-authored — the standard
  T2  N/A·NOT SOURCED — no second source is read for this set
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  the operator's filled copy in the fork (the same id, `authority: user`), or a new version of this scaffold
```
```
SFR-Q1  B7 the count of single-family homes that excludes a company: no published definition is an exclusion rule
    status:   OPEN
    interim:  none: held until the operator fills the value
    cites:    SFR-C1
```
<!-- set:ethics-sfr@0.1.0 END -->

## Notes: every component the text names, and where it goes (ethics-sfr)

| Block | Component | Goes to |
|---|---|---|
| B7 | homes owned at period end, held for rent | `act_sfr_mass_ownership`, `count` on `count_sfr_homes_owned`, scope `consolidated+controlled_funds` |
| B7 menu | 350 homes: the committee summary of the 21st Century ROAD to Housing Act | SFR-C1; 1,000 and 5,000 homes (GAO-26-108675) NOT REACHED 2026-12-21: the page answered 403, nothing was read, the menu stays without them |
| B5 | no disposal value ships | absent; the operator adds one in the fork |
