## Notes: every component the publisher's text names, and where it goes (alrajhi-capital)

Read from the Arabic and English guidelines pages and product control no. 6, saved 2026-12-21. **The page changed since the design was written
(2026-11-15), and the package follows the saved text, not the design:** (1) B1 now reads 33% of the enterprise value (EV), unless EV is less
than total assets (the Arabic and the English agree); the design's "33% of total market value unless less than EV" is gone, and so is the
book-value fallback of the English page. (2) The "preferably within 90 days" of B6 is gone: the page says to dispose once the capital is
recovered, and to wait until then. (3) The English page now agrees with the Arabic on B1, B3 and the type-two list, so the design's question
of which language governs no longer splits a verdict; the Arabic governs. (4) Product control no. 6 still states the older B1 (30% of market
value unless below book value, from the average of each quarter's value; 90 days to sell). It is not applied, and it is not computed beside
the page: its digits are Arabic-Indic, which the quote gate cannot read. Its purification mechanism (6.1-6.2) is carried in B5.
The page's undated link names no edition; its list is for Q3 2026 and is not built.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | borrowing at interest, long- or short-term, at most 33% of EV unless EV is less than total assets | `loans`, `bonds`, `convertibles`, `hybrid`, `finance_lease`; open leases (ALRC-Q4); the denominator is read two ways (ALRC-Q2) |
| B3 | revenue from a prohibited element at most 5% of total revenue | `rev_interest`, `rev_impermissible_activity` (ALRC-Q5) |
| B5 | the holder at the issue of the final statements owes prohibited earnings / shares x shares held | `base` (ALRC-Q9) |
| B7 | type two, "such as" | eight entries on two readings, a described line of business and the largest segment (ALRC-Q6); music and film can hold, never fail; bond funds, debt trading and the open class are listed unscreened (ALRC-Q7) |

- **An engine need.** The engine has no enterprise-value denominator, so B1 reads the denominator two ways (total assets; the higher of total assets and
  market capitalization). A PASS is sound (debt within 33% of total assets is within 33% of any larger denominator); a FAIL can be false for a
  company with net debt, whose EV exceeds its market capitalization. The design's worked EV readings are not applied.
- **The Arabic quotes.** The gate reads an Arabic quote by its digits and Latin words alone; the Arabic itself was checked against the saved
  text by a script on 2026-12-21.
- **Closest sets.** `aaoifi-ss21` and `fcna` test debt against market value at 30%; this set's 33% rests on EV, and it has no B2 test.
