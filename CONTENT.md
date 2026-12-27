# Company content: a domain map and set-scoped findings

This is how company research is made so that it can be shared. It is two kinds of file:

- **A map**, `maps/<domain>.json`: the companies of one domain among the registrants that were checked, taken from a public
  list, and for some of them sourced facts. The checked registrants are a cut of the list, and the map says how many. A map never carries a verdict, a ranking or a position.
- **A finding**, `findings/<set>/<company>/<date>.json`: one company read under one named criteria set, with every input quoted
  from a filing. The verdict is computed by `criteria/evaluate.py`. It is a dated reading, not advice and not a religious ruling.

## Which companies are read

Nobody chooses them. A domain is one public classification (an SEC industry code). **No map or finding ships yet** ([`TODO.md`](TODO.md), row 7).
**Not the whole list is checked:** the first, a
semiconductor map (SIC 3674) covers only the first 1,000 of the 6,016 registrants listed on Nasdaq, NYSE or CBOE in SEC's
[company_tickers_exchange.json](https://www.sec.gov/files/company_tickers_exchange.json) as saved on 2026-12-23, in the file's
own order (observed largest first; SEC does not document it). A company of the domain further down is not in it. The companies that can be read are its large
accelerated filers that file a 10-K, put in a random order fixed by the SEC ticker file (`scripts/build_universe.py pick`), and
they are read in that order. A company is passed over only when its filing cannot be fetched, and that is recorded.

## Making a batch

1. Save SEC's two ticker files. Fetch one submissions file per registrant and digest it (`scripts/edgar_listing.py`, which
   says how). Say who you are in the User-Agent and go slowly.
2. `scripts/edgar_listing.py write`, `scripts/build_universe.py` (both SEC listings are derived, so
   `--listing-derived-from company_tickers_exchange.json --listing-derived-from none --cut listing_cut.json`), then
   `scripts/build_universe.py pick`.
3. Read the newest 10-K and 10-Q of the next companies in the order. Write a batch file: the facts, and for each test the
   values it reads, each with the filing's own words. A test with no value says what the filing shows instead. So does a
   company with no restricted cash, or borrowing with no 0% notes. A quote holds only the figures that make up its value.
   For every filing a value comes from, the company's facts quote that filing's own caption ("(In millions, except per share
   data)"): the check reads every figure, share counts too, at that scale. Of the columns of one row only the first is read,
   "(100)" is negative and a note number is not a figure. What the company does is a value too: `main_activity` and
   `described_lines`, with the annual report's own words (the top of `scripts/write_content.py`). Without them the finding is held.
4. `scripts/write_content.py BATCH.json --universe UNIVERSE.json`
5. Check, and publish only what passes:

```
python3 scripts/content_check.py --root . --digests digests.jsonl
python3 scripts/export_schema.py check --universe maps/<domain>.universe.json maps/<domain>.json
python3 scripts/finding_check.py --verify findings/*/*/*.json
```

`--verify` fetches each filing again and checks every quote is on the page. It needs `SEC_USER_AGENT` set.

## When content goes stale

`scripts/content_check.py` refuses a company's newest finding once it is more than 6 months past its date, when a newer 10-K or
10-Q has been filed, or when an annual figure in it is more than 15 months old. The remedy is a new batch: a replaced fact stays
in the map, marked superseded.

## What a finding does not tell you

- Tests that divide by market value stay undecided: no market value was read for these findings.
- An interest figure that a filing nets against other items is used as printed, and the finding says it is net.
- What a company does comes from a reader, never from code. Without an answer the business test (B7) holds the company, and the finding
  says so. With one, the set's rule on the main business is applied to it; who the company sells to (B8) is not computed.
- Interest income is counted in the income test; weapons and other activity revenue is not.
- Cash that a filing does not mark as non-interest-bearing is counted as interest-bearing, as the set says.
