# === STANDARD === usccb-sri@0.1.0: the US Catholic bishops' investment guidelines (November 2026), an overlay

The set package's standard, in `INPUTS/standard.example.md`'s format. `/onboard` Group C composes a fork's
`INPUTS/standard.md` from the chosen packages: the region below is generated (`python3 criteria/render.py --into
INPUTS/standard.md criteria/sets/usccb-sri/0.1.0/`), and a recompose rewrites only generated regions. Every value is quoted in
`citations.json` or decided by a ruling in `rulings/`; a value no source states reads N/A·NOT SOURCED. Not a fatwa and not
investment advice: it reports what the body has published, read from the publisher's own documents.

<!-- set:usccb-sri@0.1.0 BEGIN -->
```
STANDARD:      Socially Responsible Investment Guidelines for the United States Conference of Catholic Bishops (an overlay: it excludes activities and has no financial test)
SOURCE:        https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%2011-18-26%20final.pdf
PUBLISHED:     2026-11 (approved at the November 2026 general meeting; replaces the edition of November 2021)
VERIFIED:      2026-12-27 (every quote from the PDF as served that day; sha256 of its text in citations.json)
SET:           usccb-sri@0.1.0 · edition 2026-11 · terms USCCB-Q<n> · authority publisher · framework religious
READ FROM:     the guidelines https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%2011-18-26%20final.pdf and the prepared remarks that presented them https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%20Remarks%20-%20Nov%2017%202026.pdf, read in full on 2026-12-27
```

## Exclusions by activity (usccb-sri)
- B7 test: per entry (entries). Excluded: direct participation in or support of abortion, euthanasia or assisted suicide (Policy I.1); uses in vitro fertilization or a like technology, to assist conception or for research (Policy I.3); research on human embryos or foetuses that ends their life or uses tissue from abortions, or products from it (Policy I.5); research whose purpose is cloning human beings, or products from it (Policy I.6); sole purpose is producing sexually explicit films, videos, internet sites or services (Policy II.5); provides, performs or administers surgery, drugs or hormones to delay normal puberty or to express an identity other than the biological sex (Policy II.8); manufactures contraceptives (Policy II.11); more than 10% of revenue from selling contraceptives, made by the company or not (Policy II.11); AI in one of the five areas the text names (Policy II.12) [illicit medical technologies; addictive, manipulative or deceptive design; high-risk surveillance of people; military, security or immigration targeting without meaningful human oversight; autonomous weapon systems without human control]; any revenue from producing biological or chemical weapons, landmines or other weapons of mass destruction (Policy III.1); any revenue from producing nuclear weapons (Policy III.1); manufactures firearms (Policy III.1), except a company that makes firearms only for hunting and/or legitimate military or law enforcement organizations; primary purpose is to derive revenue from gambling (Policy III.3); primary purpose is to derive revenue from the production of tobacco (Policy III.3); primary purpose is to derive revenue from the recreational use of cannabis (Policy III.3); builds or administers private prisons or private detention facilities (Policy III.7). [USCCB-C3, USCCB-C4, USCCB-C5, USCCB-C7, USCCB-C8, USCCB-C9, USCCB-C10, USCCB-C11, USCCB-C12, USCCB-C13, USCCB-C14, USCCB-C15, USCCB-C16, USCCB-C17, USCCB-C18, USCCB-C19, USCCB-C20, USCCB-C21, USCCB-C22, USCCB-C23, USCCB-C24]
- B7 open (USCCB-Q1): "primary purpose" is not defined (gambling, tobacco, recreational cannabis); interim: both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; the entries apply it literally.
- B7 open (USCCB-Q2): "support of" abortion, euthanasia or assisted suicide is not defined, and Policy I.2 engages a company with an indirect connection; interim: read literally: what Policy I.1 calls direct participation fails; what Policy I.2 lists (sale or distribution, lobbying, benefits, donations) does not, and is told to the operator.
- B7 open (USCCB-Q3): which AI "fails to safeguard the dignity of the human person" is a judgement the text leaves to its reader; interim: read literally: the five areas the text says it will not invest in; AI outside them is not failed by this set.
- B7 open (USCCB-Q4): the list of weapons ends with "etc."; interim: read literally: the kinds the text names; a weapon it does not name is not failed by this set.
- B7 open (USCCB-Q5): whether making a drug or a device that others use counts as utilizing (Policy I.3) or as providing (Policy II.8); interim: read literally: the company that performs, administers or offers the procedure; a maker of a general-purpose drug or device is not failed by this set.
- B7 open (USCCB-Q6): whether owning and leasing out a prison building is to "build or administer" it; interim: read literally: building one or running one; a landlord that does neither is not failed by this set.
- B7 open (USCCB-Q7): some policies say "should avoid" or "will consider divesting", not "will not invest" (Policies II.1, III.5, V.2, V.4, V.5, V.10); interim: read literally: only what the text says it "will not invest" in is excluded; these policies are listed for the operator and exclude nothing here.
- usccb-sri has no counterparty test.
- Not covered: a sector or counterparty this list does not name is unscreened, which is not the same as passing.

## Quantitative thresholds (usccb-sri)
| # | Test | Threshold | Numerator lines | Denominator | On breach |
|---|---|---|---|---|---|

usccb-sri has no interest-bearing debt test
usccb-sri has no interest-bearing assets test
usccb-sri has no impermissible income test
usccb-sri has no illiquid floor test
usccb-sri has no receivables and cash test


```
READINGS:  one reading
```

## Instrument and conduct rules (usccb-sri)
- usccb-sri has no conduct test.
- These are rules about how the operator holds: a run can report on them but cannot check them.

## Adjustment / purification (usccb-sri)
- usccb-sri has no purification test.

## Drift and grace (usccb-sri)
- usccb-sri has no drift and grace test.

## Undefined terms (usccb-sri)
```
DETERMINATION HIERARCHY   usccb-sri@0.1.0
  T1  USCCB, Socially Responsible Investment Guidelines, November 2026 — the standard
  T2  the prepared remarks of 2026-11-17 that presented the update — says what the update adds; sets no test
  T3  N/A·NOT SOURCED — the Church documents the guidelines quote were not read for this set
  T4  caution — only where the text leaves a term open; the entry says what it costs
SUPERSEDED BY:  a later edition of the guidelines (the text is reviewed every five years)
```
```
USCCB-Q1  B7 "primary purpose" is not defined (gambling, tobacco, recreational cannabis)
    status:   OPEN
    interim:  both readings (§C5): the largest revenue segment, and more than half of revenue; decided only where both agree; the entries apply it literally
    cites:    USCCB-C23
USCCB-Q2  B7 "support of" abortion, euthanasia or assisted suicide is not defined, and Policy I.2 engages a company with an indirect connection
    status:   OPEN
    interim:  read literally: what Policy I.1 calls direct participation fails; what Policy I.2 lists (sale or distribution, lobbying, benefits, donations) does not, and is told to the operator
    cites:    USCCB-C4, USCCB-C5, USCCB-C6
USCCB-Q3  B7 which AI "fails to safeguard the dignity of the human person" is a judgement the text leaves to its reader
    status:   OPEN
    interim:  read literally: the five areas the text says it will not invest in; AI outside them is not failed by this set
    cites:    USCCB-C15, USCCB-C16, USCCB-C17, USCCB-C18, USCCB-C19, USCCB-C20
USCCB-Q4  B7 the list of weapons ends with "etc."
    status:   OPEN
    interim:  read literally: the kinds the text names; a weapon it does not name is not failed by this set
    cites:    USCCB-C21
USCCB-Q5  B7 whether making a drug or a device that others use counts as utilizing (Policy I.3) or as providing (Policy II.8)
    status:   OPEN
    interim:  read literally: the company that performs, administers or offers the procedure; a maker of a general-purpose drug or device is not failed by this set
    cites:    USCCB-C7, USCCB-C13
USCCB-Q6  B7 whether owning and leasing out a prison building is to "build or administer" it
    status:   OPEN
    interim:  read literally: building one or running one; a landlord that does neither is not failed by this set
    cites:    USCCB-C24
USCCB-Q7  B7 some policies say "should avoid" or "will consider divesting", not "will not invest" (Policies II.1, III.5, V.2, V.4, V.5, V.10)
    status:   OPEN
    interim:  read literally: only what the text says it "will not invest" in is excluded; these policies are listed for the operator and exclude nothing here
    cites:    USCCB-C25, USCCB-C26
```
<!-- set:usccb-sri@0.1.0 END -->

## Notes: what this set is (usccb-sri)

The US Catholic bishops' guidelines for their own Conference's money, offered to dioceses and others who wish to use them. This set takes the
part a holdings screen can apply: what the text says the Conference "will not invest in". It joins beside a screen, or alone, and has no
financial test. A verdict under it is this tool's reading of the text, never the Conference's.

| Policy | Excluded | Test |
|---|---|---|
| I.1 | abortion, euthanasia, assisted suicide | direct participation (USCCB-Q2) |
| I.3, I.5, I.6 | in vitro fertilization and like technologies; embryo and foetal tissue research; human cloning | any finding (USCCB-Q5) |
| II.5 | pornography | sole purpose |
| II.8 | gender-related surgery, drugs and hormones | provides or takes part directly (USCCB-Q5) |
| II.11 | contraceptives | any manufacture, or more than 10% of revenue from selling them |
| II.12 | AI that fails to safeguard human dignity | the five areas the text names (USCCB-Q3) |
| III.1 | biological, chemical and nuclear weapons, landmines, weapons of mass destruction | any revenue from producing them (USCCB-Q4) |
| III.1 | firearms | any manufacture, except only for hunting, the military or the police |
| III.3 | gambling, tobacco production, recreational cannabis | primary purpose (USCCB-Q1) |
| III.7 | private prisons and detention | builds or runs them (USCCB-Q6) |

- **Listed, never applied (USCCB-Q7).** The text says it "should avoid" media companies that resist a human rights policy (III.5), companies
  that caused biodiversity loss (V.4) or drain water (V.5), and those that breach the UN Global Compact's environmental principles (V.10). It
  "will consider divesting" over persistent human rights violations (II.1) and over the Paris Agreement goals (V.2). Decide these yourself.
- **Not exclusions.** Where the text engages a company (letters, votes, resolutions), this set does nothing. Predatory lending at 10% of revenue
  (Policy IV.5's note) is one of these. Crypto-assets and prediction markets are named as concerns, with no rule.
- **Ordinary weapons and defence** are not excluded: Policy III.2 engages those companies.
- **What a run must read.** Every activity above needs a finding for every company, found or not found. One nobody read holds the company; it
  never passes it.
- **The edition.** November 2026 replaces November 2021. It adds AI and private prisons, and names more kinds of assisted reproduction.
