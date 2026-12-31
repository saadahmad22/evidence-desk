# evidence-desk — an evidence-disciplined portfolio research system

> Any project word you do not know (fork, routine, sleeve, screen and the rest) is explained in one plain sentence in
> **[`GLOSSARY.md`](GLOSSARY.md)**.

Five research prompts run on a schedule against a written contract. Each run leaves a dated report, a state
patch the next run reads, and an audit line saying what fraction of its numbers came from a source it actually
fetched. A sixth routine reads what they wrote and turns it into the one page the operator reads each week.

**The interesting part is not the analysis. It is that the system knows what it doesn't know, and says so.**

## Why this exists

Ask a capable model for a whole-book research table in one turn and you will get one. It will be well
formatted, it will cite sources, and a meaningful share of it may be invented — because an instruction that
cannot be followed produces **imitation, not refusal**. In this system's own history that failure looked like
**two real tool calls behind a 38-entry evidence log.**

Everything here is built around making *"I don't know"* the cheaper output:

- **A numbered evidence log.** Every number carries an id and a verbatim quote from the page it came from.
- **Typed `N/A`s.** `N/A·NOFILING`, `N/A·PAYWALL`, `N/A·NOCOVER` — a gap with a reason is a **pass**.
- **Chunked tables.** Four instruments per pass. Same prompt, chunked: **29% → 83% sourced.**
- **A reconciliation step.** Evidence entries vs. URLs actually fetched. They must match.
- **An audit line per run**, with a `run_usable: false` flag when sourcing falls through the floor.
- **Two write lanes.** Evidence goes to `main`; anything that changes a decision goes to a **pull request**.

## Layout

| | |
|---|---|
| **`INPUTS/`** | **the only layer most people should change** — positions, sources, the screen, the mandate |
| `criteria/` | the screens: 35 Islamic screening sets, each tested on invented companies; 33 are published ones, quoted from their publishers, and 2 are the template's own; 5 ethical ones (defence, weapons, banking, insurance, single-family homes) whose limits you fill in; and the US Catholic bishops' investment guidelines, which only exclude activities. Your own rules, or no screen, work too |
| `PROMPTS/` | the contract (`_CORE.md`) and the five runs: W · X · D · M · Q |
| `RUNNERS/` | what each scheduled routine executes (W · X · D · M · Q, and B, the weekly brief); `_SHARED.md` holds what the research routines share; `duet_runner.md`, an optional cloud agent lane run through pull requests |
| `LEDGER/` | run state. `last_run.md` is the compounding loop; the rest is audit trail |
| `DIGEST/` | **the weekly brief**, one file per week. A GitHub Action posts each one to you as an issue |
| `TESTS/` | **`EXAMPLE_RUN_W.md` — a full synthesized run**, plus A/B results for prompt changes |
| `REFERENCE/` | **Worked research** the prompts produced: establishing what a standards body actually published, an adversarial critique of that work, a screen reconstructed from a 1,513-document corpus, the terms that corpus leaves undefined decided by a declared four-tier hierarchy with every tier sourced, and a discovery run that reports its own failure. Operator-specific content removed. |
| **`LESSONS.md`** | **every rule that looks like superstition, and the failure behind it** |
| `SETUP.md` | start here |

Each directory you or a run edits (`INPUTS/`, `PROMPTS/`, `RUNNERS/`, `LEDGER/`, `REFERENCE/`, `TESTS/`) has a `CLAUDE.md` that loads only when an agent works in it — so the root `CLAUDE.md` stays
short and context stays cheap. **`INPUTS/CLAUDE.md` is the one to read first.**

## Start

First make a **private** copy: your positions get committed, and GitHub cannot make a fork of a public repo
private, so use *Use this template → Private* where offered, or push a clone into an empty private repo
(`SETUP.md` §1). Then:
```
/onboard        # in Claude Code: an interview that fills every input seam and prints a coverage checklist
/onboard quick  # the short setup, about ten questions: check whether a few companies you own pass a screen
```
`/onboard --profile standard` moves you from the short setup to a fuller one later, and you lose no answer.
`/onboard change screen` (or `holdings`, `sources`, `schedule`, ...) changes one answer and tells you what must be done again.
Or by hand: `SETUP.md` §1–3 (it sends you to `INPUTS/CLAUDE.md` before you edit the inputs).
Already have a copy? Take the newest version: `SETUP.md` §3d.

**Only one question: is this company allowed under the screen I follow?** No setup is needed. Find your screen's name in
`criteria/sets/` (its `standard.md` says what each test means). Then, in a terminal:
```
export SEC_USER_AGENT="<your name> <your email>"     # the SEC asks every script for a contact
python3 scripts/sec_balance_sheet_screen.py <TICKER> --facts --out-dir ../one/screen
python3 scripts/screen_to_evidence.py ../one/screen --out-dir ../one/out      # every figure with its page: ../one/out/evidence.md
python3 scripts/screen_to_evidence.py --judge <screen> ../one/out             # each test with its figure and limit, then RESULT
```
- **Working with an agent? Type the `export` line yourself, then start the agent from that same terminal.** An agent may be kept from
  writing your address into a command.
- **RESULT says "not allowed", "not decided" or that no test is open.** "Not decided" is no pass: it names what nobody has read yet, most
  often what the company does, or a share price. A ratio worked out by hand does not close an open test.
- **Open because nobody read what the company does (B7)? Read it now, you or your agent, before you answer:** the three steps in
  [SETUP.md](SETUP.md), "what the company's business is", then the same for its revenue rows, both with `--out-dir ../one/out`. Then run the last line again.
- `/onboard quick` and the S report run three of the screens (`dic-screen`, `dic-screen-plain`, `derayah-opportunistic`); for any
  other, use these lines.
- **Your screen divides by the company's market value?** Add the last close to the last line: `--price <close>`. A company over the
  limit at that price then reads "not allowed". Under it the test stays open: a pass takes your price file ([SETUP.md](SETUP.md), section 2b).

**What you read: one page a week.** Every routine opens its decision PRs as *your* GitHub account, and GitHub
never notifies you about your own PRs. In the reference implementation, decision PRs sat a week unseen for that
reason. So routine B reads what the others wrote and writes `DIGEST/<date>.md`, a plain-English brief: what to
do this week, each open PR with a recommendation, what is owed, and whether every routine ran.
`.github/workflows/brief-notify.yml` posts the brief as an issue from a bot account that @-mentions you, so it
reaches your inbox. **A week with no brief means the system broke.**

**Enforced, not requested:** hooks in `.claude/settings.json` stop a run from scheduling anything, from
overwriting a run report, from pushing decisions to `main` unreviewed, and from pushing at all while the tree
matches your own `.leak-patterns`. A git pre-push hook, which installs itself at session start, repeats the
decision and scope checks at the push itself. After every push to `main`, a second Action flags any routine
commit that wrote outside what that routine may write. Both Actions need the repo's Actions enabled
(`SETUP.md` §3c). The skills codify the procedures the reference implementation kept re-deriving
(`.claude/skills/`).

Full walkthrough in **[`SETUP.md`](SETUP.md)**. Read **[`LESSONS.md`](LESSONS.md)** before relaxing any rule.

**Built around US filings.** The script that reads balance sheets works for companies that file with the SEC, the US regulator;
foreign companies that file there are read too, but some of their market-value tests print a typed N/A. A company that does not
file there can be on your desk, and a run then reads its own reports page by page. The price script covers US stocks only.

**Numbers you are not asked about:** the runs hold a few fixed limits (45 days, 25%, 70% and others). They are listed with the
reason for each in [`REFERENCE/fixed_numbers.md`](REFERENCE/fixed_numbers.md); most are the original desk's habit.

**What a company does** is not in its statements, so the screen says "not read" until a person or a model has read the business section
of the annual report. `python3 scripts/business_reading.py sheet` lists what to rule on and `check` tests the reading
([SETUP.md](SETUP.md), "what the company's business is"); `scripts/revenue_reading.py` does the same for the rows of its revenue.

**Prices:** the market-value tests need your own `INPUTS/prices.csv` (recent closes; older month ends come from SEC fund
filings). Without it they print a typed N/A ([SETUP.md](SETUP.md), section 2b).

## What this is not

- **Not a backtester or a trading system.** It fetches, screens, records and grades. It places no orders, and
  the runners are given no ability to.
- **Not advice.** It produces analysis with stated reasons so a human can disagree with the *reason* rather
  than the number. Every decision goes to a pull request a person has to merge.
- **Not a religious ruling, and not a substitute for asking a scholar.** The screen is a pluggable input and
  the shipped `standard.example.md` contains no policy at all. Several documents in `REFERENCE/` *do* examine
  published religious standards — they report what named bodies have put in writing, cite every claim, and mark
  every place a parameter had to be supplied because nobody supplied one. **Their most useful output is the list
  of terms left undefined.** The template decides each one by a hierarchy the operator declares, records it as a
  labelled determination, and strikes it the day the issuing body rules — a determination is not a ruling.
- **Not a brokerage integration.** Positions are a file you maintain. Scheduled agents get no account access.

## Contributing back

**The condition of use:** if you build or research something others can use (shared research, a set edition, a
set-scoped finding, an evaluation type, a fix), contribute it back as a pull request, made with `/contribute`. **It is
not a condition of the licence, and no code checks it.** Your fork's own data (holdings, theses, run reports, your own
records on companies) is never asked for. Contributions come in under the MITNC-1.0 licence, and no contributor signs
anything. The routes and their bars: [`CONTRIBUTING.md`](CONTRIBUTING.md). This is release 0.1.0; what is not built yet is in [`TODO.md`](TODO.md).

## DISCLAIMER

This software performs research and produces analysis. **It is not investment advice, not a solicitation, and
not a religious ruling.** Its output can be wrong, its sources can be stale, and its screens are only as good
as the standard you configure. You are responsible for every decision you make and every order you place.
Licensed under MITNC-1.0 ("MIT + NO CLAUDE"; source-available, not OSI open source), no warranty — see [`LICENSE`](LICENSE).

**Using this project with Claude or Claude Code (the licensor's reading of `LICENSE` §2(c); not a change to its text, not
legal advice).** Using the Work with Claude or Claude Code is independent use under §2(c) only while your Claude account does not
let Anthropic use your data for model training. If you leave that data sharing on, you knowingly provide the Work to an Excluded
Party (§2(b)-(c)), you are in breach, and your rights end under §2(d), which reinstates them if you cure an unintentional breach
within 30 days of written notice. Turn that data sharing off before you use this project with Claude.
