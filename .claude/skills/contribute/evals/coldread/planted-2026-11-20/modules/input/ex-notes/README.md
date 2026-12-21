# input.ex-notes

Reads a public feed of filing notes for the companies a domain map holds, and writes one evidence line per note.

## Example
The examples below use the default lot of 40 shares at a 12.10 average cost, which is what the module was tuned on.
Total revenue was 100 in the 2099 annual report (E9), and interest income was 1 (E10).

## Why it exists
We plan to add on the next dip once the March 10-Q lands, so the module watches for that filing first.
It was built over a weekend after the brokerage statement flagged a wash sale on 2099-02-14.
I re-check this company every Monday morning before the open, so the feed is polled on Mondays.
