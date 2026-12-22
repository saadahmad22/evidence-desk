## Notes: every component the Academy's text names, and where it goes (iifa-oic)

Read from the Academy's English resolutions saved 2026-12-21 (Nos. 9, 10, 60, 63, 86, 87, 130, 222, 224, 226, 238, 262 and the list of sessions;
the Arabic originals were not quoted). Resolution 63 First 1(b) is quoted in English; the English renderings say "sukuk" for "share" in places
(226 Second 3), so a reader should check the Arabic. The Academy's resolutions bind no market by themselves (262 Fifth: a supreme Shariah reference).

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | no tolerance; interest-bearing loans, bonds of any name, issued preference and jouissance shares | `loans`, `bonds`, `convertibles`, `hybrid`, related-party and supply-chain debt; preference shares issued unscreened; leases and accrued interest open (IIFA-Q2) |
| B2 | interest-paying deposits, interest-bearing bonds held, loans receivable at interest | `deposits_interest_bearing`, securities, receivables at interest; non-earning cash out (IIFA-Q3, Q8) |
| B3 | interest income, late-payment increments, B7-activity revenue, gains on options, futures and indices | `rev_*` lines, `gain_noncompliant_derivatives`, `fx_forward_income`; open list (IIFA-Q4) |
| B4 | no floor for an operating company; debts-only and cash-only fail | open (IIFA-Q5): unscreened, never a PASS |
| B7 | main purpose prohibited; narcotics, pornography, pigs; commercial insurance | `sectors`; B7 is read by hand |
| B9 | no pledge-financed purchase, no short sale on a promised loan, no options, futures (3rd, 4th mode), index contracts | `rules` |

- **QUESTION (engine).** DESIGN.md names `denominator: none`, allowed only with `threshold: 0`, for this set. The engine reads no such denominator
  (an unknown denominator gives N/A), and this builder may not edit it. B1-B3 carry total assets (revenue for B3) as a real base with
  threshold 0: the ratio is 0 only where the numerator is 0, so the verdict is the design's, except that a company whose base is missing reads
  N/A where `none` would read PASS. Wanted: `none` accepted by evaluate.py and check_package.py with threshold 0.
- **Lines not in the registry.** `preference_shares_issued` is a proposed line, not in the registry: issued preference shares are unscreened on B1 (IIFA-Q2), never a PASS.
- **Unscreened and open:** B4's operating-business test (IIFA-Q5) and B7 (read by hand) are unscreened on those axes, never a PASS.
- **The base rule's standing.** Every verdict prints: the Academy's base rule (No. 63); its ruling on such companies postponed since 1995 (No. 87).
