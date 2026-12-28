# Screened companies, failures included

A dated reading of public filings against a named standard. Not advice, and not a religious ruling. "unknown" means a fact
was not read. A row is stale after the company's next filing; read it again at the latest 6 months after its date. `stale` = yes marks a
sheet older than 6 months when the table was built, or a reading of an older sheet than the facts.

Every listed SEC registrant has a row, so that a reader with other criteria can start from the same facts. A row carries a
reading only where one was made and can be published; a row without one says nothing about the company. The ratio reading
in the table is `dic-screen`'s; other shipped standards are applied on request.

## Commands
```
python3 scripts/companies.py list --status fail               # or pass, unknown; --kind debt|cash|income|illiquid|par
python3 scripts/companies.py show TICKER
python3 scripts/companies.py apply --standard cmda-maldives   # another standard's limits on the same facts
python3 modules/input/coverage-map/src/map_status.py --root <map root> --table research/screened/companies.tsv
```
No table ships yet: `companies.py` says so until one is built.

## Building it
```
export SEC_USER_AGENT='<your name or organisation> <your contact email>'     # you type this one, before you start an agent
python3 scripts/company_facts_table.py build --input screened.tsv --out research/screened/companies.tsv --cache <folder outside the repo>
python3 scripts/company_facts_table.py verify --table research/screened/companies.tsv --cache <the same folder>
```
The input is a tab-separated file of readings; `scripts/fixtures/companies/screened.example.tsv` shows its columns on
invented companies. Every ticker of SEC's registrant list gets a row, in the input or not. Two input rows for one ticker
refuse the whole input, and `build` names every reading it does not show.

## What the columns are
- **Facts** (SEC XBRL frames): all balance-sheet values of a row come from one accession and one date; revenue and interest
  income from the same accession and end. A value is written `number@tag`, or is `N/A·NOTFOUND`.
- **`total_debt`** starts from one of: the combined long- and short-term debt tag; noncurrent plus current debt; long-term
  debt (current maturities included) plus short-term borrowings; noncurrent plus current portion plus short-term
  borrowings. It is then dropped (`N/A·NOT_COVERED`) when another borrowing tag (convertible, secured, unsecured, notes,
  loans, bank and Federal Home Loan Bank borrowing, federal funds, credit line, subordinated, commercial paper, repurchase,
  finance or capital lease, other) carries a value the total is not
  shown to hold. Only the combined tag holds them by definition, and only up to its own size; a finance or capital lease
  is the exception: it counts as inside only where the filing's own debt parts plus the lease add up to the combined
  figure. `other_debt` lists them.
  A filer's own tags are not in the frames, so a total can still miss a borrowing tagged only that way: check the filing.
- **Reading** (`status`, `kind`, `reason`, `read_on`, `reading_sheet_date`, `reading_doc_type`, `reading_filed`, six
  percentages): ratios against market value, as percentages only. No price is published. `<=x` is a ceiling: the ratio is
  at most x; a ceiling equal to an "under" limit does not prove the ratio under it.
  `>=x` is a floor: the ratio is at least x. It proves enough assets not liquid, or a ratio over its limit, and nothing else.
- **A reading is shown only when** it names its sheet date, form, filing date and screening date, in that order in time and
  none after the build; the form is not 20-F or 6-K (a depositary
  ratio is not in the row); the filer's balance sheet at that date is tagged in US dollars and in no other currency; no
  market-value percentage is over 1,000 (above that, a unit, currency or share-count fault is likelier than the figure);
  and its status agrees with its figures.
- **A pass** also needs the par rule (price above net liquid assets per share): read by the screen, or proven because
  liabilities are at least the largest liquid assets the facts allow.
- **Cash:** a filing seldom says whether cash earns interest; `dic-screen` then counts ALL of it as interest-earning, so a
  cash percentage is an upper figure and a fail on cash can rest on that default.
- **`activity`** is always `not assessed`. A pass means the ratio tests passed, nothing more.

## Limits
- Frames give the standard US GAAP tags only: a filer's own tags, IFRS filers and several-part debt often read N/A.
- Some debt and lease values are tagged in the notes, not on the face of the balance sheet; `verify` lists them.
- Under a standard on total assets most companies read `unknown` or `fail`: a pass needs the largest amount the facts allow
  to be within the limit, and many standards leave a term open that no script decides.
- A percentage and a balance-sheet value together imply a market value, roughly.

A filer that reports in a currency the builder does not list (`CURRENCIES` in `scripts/company_facts_table.py`) has no figures here: `N/A`, status `unknown`.
