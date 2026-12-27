# Ruling: The window of the market-cap denominator, the last close only (dic-screen-plain@0.1.0)

The template's reading, not DIC's: DIC names no value for this term. It applies only where a user chooses this set; dic-screen
stays the default. DIC's own ruling supersedes it the day it is published.

| Field | Value |
|---|---|
| term | **The window of the market-cap denominator, the last close only** |
| determination | B1 and B2 are measured on the last close only. The 36-month average is not tested. |
| decided at | the template's reading, chosen by the user with the set |
| revisable if DIC… | states a window, or shows a computation that uses one |
| attaches_to | B1, B2 |
| source | DIC's words in `citations.json`; the shipped sets' files named below |

## The question
Is the market capitalisation that divides debt and interest-bearing assets taken today, or averaged over time?

## What DIC's text says
It says market capitalisation and names no window.

> "whose interest-bearing loans and interest-earning deposits remain below 30% of the company's market capitalization" ([DIC-C1](https://daruliftaa.us/fatwa/1339/))

> "Their interest-based liabilities must be below 30% of their market capitalization" ([DIC-C2](https://daruliftaa.us/fatwa/1630/))

## What other published screens do
- aaoifi-ss21 states no window: its file says the percentages are taken from the last budget or verified financial position.
- kib-shares states no averaging; the date of its market value is an open term there (KIB-Q1).
- islamicly averages 36 months and has no spot test; bisb-bahrain takes a 12-month average.
- dic-screen asks for both the close and the 36-month average.

## The reading
The plain words: today's market capitalisation. A missing price is still no pass.

## What it costs
A price that has risen sharply can hide debt: a company may pass at the close and fail on its average. The monthly check (`scripts/run_s.py`) prints the average as a warning that decides nothing, and says when a name that passes at the close would not pass on it.
