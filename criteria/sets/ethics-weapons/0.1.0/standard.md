# === STANDARD === ethics-weapons@0.1.0: weapons in three tiers (scaffold)

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/ethics-weapons/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:ethics-weapons@0.1.0 BEGIN -->
```
STANDARD:      ethics-weapons scaffold: weapons in three tiers (an overlay)
SOURCE:        N/A·NOT SOURCED (a scaffold: the template defines the activity and the test; every threshold is the operator's)
PUBLISHED:     N/A·NOT SOURCED (no publisher: the menu's sources carry their own dates)
VERIFIED:      2026-12-21 (each menu source quoted from the page as served that day; sha256 of its text in citations.json)
SET:           ethics-weapons@0.1.0 · edition derived · terms WPN-Q<n> · authority template · framework ethical
READ FROM:     the menu's pages, read on 2026-12-21 unless dated otherwise: https://www.msci.com/indexes/documents/methodology/2_MSCI_Screened_Indexes_Methodology_20260217.pdf, https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%2011-18-26%20final.pdf (read on 2026-12-27)
```

## Exclusions by activity (ethics-weapons)
- B7 test: per entry (entries). Excluded: tier 1: controversial weapons, any tie; tier 2: nuclear weapons, producer; tier 3: conventional weapons, a share of revenue. [WPN-C1, WPN-C2, WPN-C3]
- B7 open (WPN-Q2): tier 3's share of total revenue for conventional weapons: no source read sets it; interim: none: held until the operator fills the value.
- ethics-weapons has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (ethics-weapons)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|

ethics-weapons has no interest-bearing debt test
ethics-weapons has no interest-bearing assets test
ethics-weapons has no impermissible income test
ethics-weapons has no illiquid floor test
ethics-weapons has no receivables and cash test


```
READINGS:  one reading
```

## Instrument and conduct rules (ethics-weapons)
- ethics-weapons has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (ethics-weapons)
- ethics-weapons has no purification test.

## Drift and grace (ethics-weapons)
- ethics-weapons has no drift and grace test.

## Undefined terms (ethics-weapons)
```
DETERMINATION HIERARCHY   ethics-weapons@0.1.0
  T1  the operator's own value, labelled user-authored — the standard
  T2  N/A·NOT SOURCED — no second source is read for this set
  T3  N/A·NOT SOURCED — no tradition is declared in the text
  T4  caution — only where the tiers above genuinely split; the entry says what it costs
SUPERSEDED BY:  the operator's filled copy in the fork (the same id, `authority: user`), or a new version of this scaffold
```
```
WPN-Q1  B7 which tiers apply, and tier 3's share of total revenue for conventional weapons
    status:   OPEN
    interim:  none: held until the operator fills the value
    cites:    WPN-C1, WPN-C2, WPN-C3
WPN-Q2  B7 tier 3's share of total revenue for conventional weapons: no source read sets it
    status:   OPEN
    interim:  none: held until the operator fills the value
    cites:    WPN-C3
```
<!-- set:ethics-weapons@0.1.0 END -->

## Notes: every component the text names, and where it goes (ethics-weapons)

| Block | Component | Goes to |
|---|---|---|
| B7 | tier 1: any tie to controversial weapons | `act_weapons_controversial`, `any_tie` |
| B7 | tier 2: produces nuclear weapons | `act_weapons_nuclear`, `producer` |
| B7 | tier 3: conventional weapons' share of revenue | `act_weapons_conventional`, `revenue_share`, open WPN-Q2 |
| B7 menu | the GPFG's eight weapon types (the interim guidelines page answered 403 on 2026-12-21) NOT REACHED: not on the menu | WPN-C1, WPN-C2, WPN-C3 |
| B7 tier 2 | MSCI Screened p.11 components bullet ("dedicated components" clause) NOT REACHED: msci.com served a bot challenge page when fetched on 2026-12-22 (URL tried: https://www.msci.com/indexes/documents/methodology/2_MSCI_Screened_Indexes_Methodology_20260217.pdf); the clause is not built, and no bypass was tried | WPN-C1, WPN-C2 |
| B5 | no disposal value ships | absent; the operator adds one in the fork |
