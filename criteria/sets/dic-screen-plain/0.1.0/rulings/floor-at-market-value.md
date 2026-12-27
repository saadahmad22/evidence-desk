# Ruling: The illiquid floor, read at market value (dic-screen-plain@0.1.0)

The template's reading, not DIC's: DIC names no value for this term. It applies only where a user chooses this set; dic-screen
stays the default. DIC's own ruling supersedes it the day it is published.

| Field | Value |
|---|---|
| term | **The illiquid floor, read at market value** |
| determination | Fail where 1 less liquid assets over (market value plus all liabilities) is under 30%. The par rule is unchanged. |
| decided at | the template's reading, chosen by the user with the set |
| revisable if DIC… | puts a number on "non-negligible", or says the floor is read on book values |
| attaches_to | B4 |
| source | DIC's words in `citations.json`; the shipped sets' files named below |

## The question
DIC asks for illiquid assets and gives no number. A 30% floor on book values is one reading; what does the floor measure?

## What DIC's text says
> "The company should have a non-negligible amount of illiquid assets." ([DIC-C4](https://daruliftaa.us/fatwa/932/))

> "If the company's assets are all liquid, its stock can only be sold at par value" ([DIC-C5](https://daruliftaa.us/fatwa/179/))

## What other published screens do
- AAOIFI SS-21 3/19 speaks of market value (quoted in [aaoifi-ss21](../../../aaoifi-ss21/0.1.0/citations.json), AAOIFI-C14): "the total market value of assets, benefits and rights should not be less than 30%". aaoifi-ss21 divides it by total assets.
- psx-meezan asks for 25% of total assets; sec-srilanka reads a liquid share of total assets.
- No shipped set computes the market value used here: it is an inference.

## The reading
The market's value of all the assets is taken as market value plus all liabilities (INFERRED). Liquid assets stay at book. What is left over that total must be at least 30%. DIC's par rule (price above net liquid assets per share) is applied as in dic-screen.

## What it costs
A high share price is not a tangible asset: a company holding mostly cash and receivables, with a high price, passes here and fails on book. It also cuts the other way: a company priced far below book can fail here and pass on book.
