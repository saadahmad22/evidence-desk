## Notes: every component the Council's text names, and where it goes (hfc-palestine)

Read from the Council's resolutions saved 2026-12-21: 103/1, 133/1, 143/1, 211/1, 218/1 and 112/1, in Arabic. A verdict is the tool's reading of
the resolutions, never a ruling of the Council. The quotes are slices of the saved text layer, which drops some letters (a missing kaf or ba)
in places; each is the file's own text.

| Block | Component the text names | Goes to |
|---|---|---|
| B1 | no tolerance (103/1); a company that borrows at riba, whatever the amount (143/1) | `loans`, `bonds`, `convertibles`, `hybrid`, related-party and supply-chain debt, accrued interest; Islamic financing and leases open (HFCP-Q1) |
| B2 | a company that lends at riba, whatever the amount (143/1) | deposits, securities, receivables at interest; cash and receivable lines open (HFCP-Q2) |
| B3 | the 5% tolerance rejected, 'little or much' (103/1) | `rev_*` lines, derivatives and FX income; B7-activity revenue counted (103/1, 'little or much') |
| B4 | no floor for an operating company (133/1, 218/1) | open (HFCP-Q4): unscreened, never a PASS |
| B5 | dispose of the haram money that resulted (103/1) | `base` (HFCP-Q5) |
| B7 | interest-based banking; Islamic banks excepted (218/1) | `sectors`; the rest unscreened |
| B8 | no leasing or selling property to a riba bank (112/1) | `rules` |
| B9 | share lending and leasing permitted (211/1) | `rules` |

- **QUESTION (what was not built).** The design carries 71 saved resolutions; 30/1 (the activity list) and 51/2 (permits shares only in companies that
  neither deal in the prohibited nor take or give riba) have a legacy-font text layer that reads as noise, so no quote can rest on them, and the financing,
  activity and conduct rulings (4/3, 6/1, 55/1, 74/1, 114/1, 145/1, 188/1, 201/2, 231/1, 234/2, 237/1 and the rest) were not read in this build. The package
  states only what its six quoted resolutions state; the other lines are open both ways (BORDERLINE), or unscreened. A second pass over those keys would
  add B7's eleven activity entries and B1's tawarruq and sale-and-leaseback lines.
- **QUESTION (engine).** `denominator: none` (allowed only with threshold 0) is named in DESIGN.md for this set and is not accepted by the engine
  (an unknown denominator gives N/A). B1-B3 carry total assets (revenue for B3) as a real base with threshold 0: the ratio is 0 only where the numerator
  is 0, except that a company whose base is missing reads N/A where `none` would read PASS.
- **Unscreened and open:** B4's operating-business test (HFCP-Q4), B7 (read by hand) and B8's reach (HFCP-Q9) are unscreened on those axes, never a PASS.
