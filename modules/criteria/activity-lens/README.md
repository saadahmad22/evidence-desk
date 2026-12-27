# `criteria.activity-lens`

The activity lookups a criteria set's activity block (B7) reads, run the same way each time for one instrument of a
declared universe, written to one JSON record. A lens (kind `lens`, DESIGN.md §2.2): it gathers what three public sources
say and decides no PASS or FAIL. A port through DESIGN.md §8.2 (§8.3 step 7).

| Source | What is read | Per |
|---|---|---|
| Who Profits, `www.whoprofits.org/companies/find?Text=<name>` | every results page, each row's name, link, traded-in, headquarters and categories | name form |
| AFSC Investigate, `investigate.afsc.org/company-search?key=<name>` | each hit's name, headquarters, issues, summary, and whether it is on the divestment shortlist | name form |
| SEC EDGAR full-text search, `efts.sec.gov/LATEST/search-index` | the latest 10-K and every 10-Q or amendment since it, one query per term, each hit's filing and snippets from the document itself; a probe query checks every filing is in the index | term |

## Run it

```
export SEC_USER_AGENT="Example Research admin@example.org"     # required, no default; you type this one, before you start an agent
python3 modules/criteria/activity-lens/src/activity_lens.py EX-CO1 --universe modules/criteria/activity-lens/fixtures/universe.json --root .
#   -> ./data/criteria.activity-lens/EX-CO1-<today>.json
```

- `--universe FILE` is required: `{"universe": [{"ticker", "cik", "sec_title", "names"}]}`. An instrument not in it is
  refused (exit 2). `names` and any `--name` are searched besides the forms made from the SEC title.
- `--terms FILE` replaces the default terms, `src/terms.json`. Every term names an activity id of
  `criteria/blocks.json`'s vocabulary, and that id is the term's `family` in the record. A family outside the vocabulary
  must be declared in the file (`"declared_families": {"<id>": {"short": "...", "why": "..."}}`), or the file is refused.
  The default file carries no family outside the vocabulary; a fork that authors a B11 list set (DESIGN.md §7, row 14g
  (c): none ships centrally) declares its own.
- `--root DIR` (default `.`): runtime data goes only under `<root>/data/criteria.activity-lens/`, a private-data path. A
  dated record is never replaced (`-2`, `-3` ...); `--out PATH` refuses an existing file unless `--force`; `--out -` is stdout.
- `--no-snippets` skips the document fetches. `--record DIR` saves every response as `DIR/responses.json`, a cache a test
  can replay.
- **Every write is confined:** the record, `--out` (with or without `--force`) and `--record` must resolve, symlinks and
  `..` followed, under `<root>/data/criteria.activity-lens/`; anything else is refused (exit 2) before a fetch is made.
- Exit 0 when every lookup succeeded, 1 when any failed (the record is still written; `failed` lists them), 2 on bad usage.

One instrument per run; an agent task holds at most four runs (invariant 2).

## What the record says, and what it does not

- **A failed lookup is never "no hits".** It is `status: failed`, `hits: null`, its HTTP status or network error, and a
  typed gap of `_CORE.md` §B3: `N/A·NOTOOL` (an error), `N/A·PAYWALL` (a 200 page that is not a results page: a bot wall,
  or a new layout, never worked around), `N/A·NOFILING` (a filer with no 10-K: a 20-F or 40-F filer is outside the EDGAR
  search; read its annual report by hand). A lookup that read only part of its results is `partial`, with `N/A·NOTOOL`.
- **Zero is only what the page says:** "0" in Who Profits' header, AFSC's "could not find any results", EDGAR's total. A
  database is "no results on any form" only when every name form came back zero; a zero while a shorter form hit is
  reported, because both sites match the whole phrase ("Examplaria Com" 0, "Examplaria" 25 on `EX-CO3`).
- **A name candidate is a page to read, not a finding.** A hit whose name shares whole words with a searched form; a
  database also lists a parent, a namesake or a supplier, and a full-text search returns profiles that merely mention it.
- **An EDGAR hit is a page to read, not a finding.** "defense" matches a legal defence (`EX-CO1`'s insider-trading policy);
  a phrase EDGAR matched only across punctuation ("earnings before interest, income taxes") is marked `across
  punctuation`. No revenue share is computed: B7's share comes from the filing's own segment table, read by a person or
  another lens.
- Every lookup carries `url`, `fetched_at`, `http_status`, the page's own words in `quote` and a `cite` line
  (`module=criteria.activity-lens label=... url=... http=... quote="..."`) for an E-line. No output carries the
  User-Agent, a holding, or a criteria status.

## Identity and the sites' terms

`SEC_USER_AGENT` goes to `*.sec.gov` only; every other host gets it with its addresses removed. SEC requests are paced at
8 a second across processes sharing the pace file (SEC's fair-access limit is 10, and it asks every script to declare a
User-Agent naming the requester with a contact address: <https://www.sec.gov/os/accessing-edgar-data>). Other sites get
one request a second. What each site says about scripted reads, as read on 2026-11-20:

| Site | robots.txt | Terms |
|---|---|---|
| `www.sec.gov`, `efts.sec.gov`, `data.sec.gov` | `www.sec.gov` disallows `/search/`, not `/Archives/` | the fair-access page above: a declared agent, at most 10 requests a second |
| `www.whoprofits.org` | `User-agent: *` / `Disallow:` (nothing disallowed) | no terms-of-use page found (`/terms`, `/terms-of-use` 404) |
| `investigate.afsc.org` | `/company-search` not disallowed | `/legal-disclaimer`: "© 2025 AFSC. All rights reserved."; it says nothing on automated reads |

Whether the template should ship the two database lookups on by default is open (see the PR): the record quotes each
page's own words for a fork's own research and redistributes nothing.

## Tests

- `src/test_activity_lens.py`: on the invented caches in `fixtures/` (`make_fixtures.py` writes them; every company, filing
  and number invented, CIKs above any SEC has issued), with the declared universe `fixtures/universe.json` of `EX-CO1`,
  `EX-CO2` and `EX-CO3`. No network, runs with `SEC_USER_AGENT` unset.
- `src/mutants.py`: 60 mutants, each a copy of the module with one rule broken; the test must fail on every one (a crash
  does not count). `eval.mutants` names their families: the lens kind's `invented-number` (an AFSC count from the rows read)
  and `wrong-row` (a hit's headquarters from the traded-in cell); a failure or a bot wall read as no hits; the first page
  only; the plurals dropped; the coverage probe ignored; one name form; a substring candidate; a default User-Agent; the
  contact address beyond SEC; an instrument outside the universe; a term outside the vocabulary; a write outside `data/criteria.activity-lens/` (`--out`, `--force`, `--record`), or the confinement fooled by a symlink.
