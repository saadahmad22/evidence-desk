# Setup — about 30 minutes, most of it filling in your positions

> Project words such as fork, routine, sleeve or screen are each explained in one plain sentence in [`GLOSSARY.md`](GLOSSARY.md).

You need: a GitHub account with `gh` authenticated, `python3` (3.9 or newer), `pdftotext` (from poppler: `brew install poppler`,
`apt install poppler-utils`; without it a citation in a PDF cannot be checked), an agent that can run on a schedule with web access,
and your holdings.

---

## 0 · Or let the agent do it: `/onboard` (recommended)

Make your private copy (§1, up to the `isPrivate` check), open it in Claude Code and run **`/onboard`**. It asks about 45 short questions
in ten groups, and skips those that do not apply to you — identity,
accounts, your screen and the order of authorities that decides its undefined terms, broker constraints, sources, the discovery mandate,
philosophy, cadence, who reviews PRs, tooling, and **your own leak patterns** — writes each answer to the right
file as you give it, and ends with a coverage checklist. "I don't know" is a fine answer: it goes on a list with what would settle
it. You can stop after any group; the next `/onboard` goes on from there. Every ✗ on that list is a run that will halt or
mislead. Steps 1–3 below are what it does by hand.

**Only want to check whether a few companies you own pass a screen?** Run **`/onboard quick`** instead: about ten questions.
It saves every answer as you give it, beside the project folder and never inside it, so you can stop and come back. A share count you
do not know is written TBD, never guessed. `/onboard --profile standard` moves you to a fuller setup later and asks only
what is missing. (`/quick-read` puts the notes kept in this project on each company beside your screen. No notes on real companies ship yet, so
today it answers `N/A·NOFINDING`.)

**Whichever route:** `scripts/harness-selftest.sh` proves every hook blocks and allows what it should on
*your* machine. Run it first, and after any change to `.claude/`. It takes several minutes on a Mac and can take over 15 on a small Linux machine. Its last
line counts passed, failed and skipped. On a machine with no GitHub login, declare it with `bash
scripts/harness-selftest.sh --no-gh-login`: the checks that need `gh` are then skipped and counted, not passed.

## 1 · Make a private copy, then make the input files (10 min, plus the self-test)

**Your copy must be private, and GitHub's Fork button cannot make one:** a fork of a public repository is public,
and its visibility cannot be changed. ("Your fork" in these docs means this private copy.) Either:
- **this repo is marked as a template:** *Use this template → Create a new repository → Private*, then
  `git clone <your private repo URL> my-desk && cd my-desk`; or
- **otherwise:** create an **empty** private repository (no README, no licence), then
  ```bash
  git clone <this template's URL> my-desk && cd my-desk
  git remote set-url origin <your private repo URL>
  git push -u origin main
  ```
  That push carries `.github/workflows/`. **Over HTTPS your token needs the `workflow` scope** —
  `gh auth refresh -s workflow`; a fine-grained token needs *Workflows: Read and write* — or GitHub refuses the
  whole push; so does any later push that changes a workflow file. Over SSH nothing is needed.

`gh repo view "$(git remote get-url origin)" --json isPrivate -q .isPrivate` must print `true` before any of your data goes in. Set the commit
identity in this clone to the host's no-reply form — a commit author is permanent, and public the day the repo
is — and run the self-test (it also installs the git pre-push hook):
```bash
git config user.name "<name>"
git config user.email <handle>@users.noreply.github.com
bash scripts/harness-selftest.sh
```
Then:

```bash
cp INPUTS/portfolio.example.md INPUTS/portfolio.md
cp INPUTS/sources.example.md  INPUTS/sources.md
cp INPUTS/standard.example.md INPUTS/standard.md
for f in LEDGER/*.template.md; do grep -v '^|.*EX-' "$f" > "${f%.template.md}.md"; done
cp OPERATOR.example.md OPERATOR.md
cp RUNNERS/routines.example.json RUNNERS/routines.json
cp .leak-patterns.example .leak-patterns
printf '%s\n' '{"lock": "modules.lock/1", "profile": null, "overrides": [], "modules": [{"id": "criteria.dic-screen", "version": "0.1.0", "granted": {}}]}' > modules.lock.json
python3 scripts/setup_check.py .
```
The last line must read `setup_check: N/N`, the same number twice. Run it again after you edit the files. It reads three lines the
copies must keep:
- `modules.lock.json`, the record of which modules this desk uses (the `printf` above writes it: DIC, the default screen);
- the `SETS:` line of `INPUTS/standard.md`, which names the screen the runs apply (the example explains the choices);
- the `- INVESTMENT CASE:` line of `INPUTS/portfolio.md` § Standing policy (`required`: no buy without a written case).

`OPERATOR.md`, `routines.json` and `.leak-patterns` are not optional: every runner reads `OPERATOR.md` first, B and `/routines` compute the schedule
from `routines.json`, and the push guard fails closed without `.leak-patterns` (§3b). Fill `OPERATOR.md` § Review (§4),
§ Notification (§3c; `BRIEF FIRES` once §3 is done) and § Tooling (§3 for `SEC_USER_AGENT`; `BROWSER` and
`BULK PLATFORM` are "none" unless you have one). No inline `#` comments in
these blocks, on purpose: interactive zsh hands them to the command as arguments.

In this public **template** the un-suffixed files (`INPUTS/portfolio.md`, `INPUTS/standard.md`, `INPUTS/sources.md`, `LEDGER/*.md`, `OPERATOR.md`, `.leak-patterns`) and the weekly briefs (`DIGEST/20*.md`) are gitignored so nobody's positions land here. **In your fork they must be committed** — the routines run from a clone of it and halt on a missing input — so **delete the block between `# --- template-only ignores ---` and `# --- end ---` in `.gitignore`** (`/onboard` Group A q.1b does this). Until you do, every file above is ignored and there is nothing to commit.
**Read `INPUTS/CLAUDE.md` before editing them**; it is the guide to the only layer you should change. Empty the
copied ledgers of their `EX-` example rows, keeping every heading and table header (Group 0b of
`.claude/skills/onboard/SKILL.md` says field by field) — a first run acts on any row it finds. The loop above removes the
table rows only: signals, prices, theses and rules in other forms are still there. This must print nothing before the first run:
```bash
grep -lE '\bEX-' $(ls LEDGER/*.md | grep -vE '\.template\.md$|CLAUDE\.md$')
```

Then, in order:
1. **`INPUTS/portfolio.md`** — your holdings, with a real `AS_OF`. Also fill § Constraints; nothing else knows
   your broker settings.
2. **`INPUTS/standard.md`** — your screen. If you have none, **say so in the file** rather than deleting it.
   Every threshold needs its denominator stated. This is where forks most often go wrong.
3. **`INPUTS/sources.md`** — the shipped defaults work; add your vendors and their failure modes.

**If you skip step 2, the runs use DIC**, the default screen the example's `SETS:` line names, and the report says so. They stop only
when the file itself is missing.

**Commit by name, and push once — after the sweep is CLEAN.** The routines clone the remote, so a file that is
only on your disk does not exist for them. Fill `.leak-patterns` first (§3b), then (line 1 deletes the ignore block, in your private copy only):
```bash
sed -i.bak '/^# --- template-only ignores ---$/,/^# --- end ---$/d' .gitignore && rm .gitignore.bak
git add .gitignore INPUTS/portfolio.md INPUTS/sources.md INPUTS/standard.md LEDGER/*.md OPERATOR.md \
        RUNNERS/routines.json .leak-patterns modules.lock.json
git commit -m "setup: inputs"
scripts/leak-sweep.sh && LANE2_OK=1 git push origin main
git log --oneline origin/main..main
```
The push runs only if the sweep prints CLEAN; it carries Lane 2 files, hence the override (§3b). The last line
must print nothing. Never `git add -A`: it sweeps up whatever else is lying in the tree.

---

**Check the files before the first run:** `python3 scripts/setup_check.py .` runs every file-only check of the onboarding
eval (the sets on `SETS:` are in the catalogue, the policy line passes `criteria/evaluate.py --check-policy`, the lock
parses, the investment-case line is set). Every line must read `ok` or `n/a`. A `NOTE` line is not counted in the
total, but act on it: it names the ledgers that still hold example lines.

## 2 · Do one manual run before you schedule anything (10 min)

Do not schedule the routines and hope. Run the weekly by hand, in an agent session with web access:

```
Read RUNNERS/_SHARED.md, then RUNNERS/routine_W.md, and execute it completely.
Do not commit anything — print the report and the audit line so I can read them.
```

**Check three things in the output, in this order:**

| Check | Good | Bad → do this |
|---|---|---|
| **sourced-rate** | ≥70%, ideally ≥85% | under 50% → suspect **egress/network**, not the prompt (`LESSONS.md` §5) |
| **evidence log** | E-count == distinct URLs fetched, each with a verbatim quote | log longer than the fetches → the log is fiction; check the chunk size is 4 |
| **N/A rows** | present, and typed | **zero N/As is a warning sign**, not a win — real data has gaps |

A first run with honest `N/A`s is a success. A first run with a full, confident table and few tool calls is the
failure this whole system is built to prevent.

---

## 2a · A first report without any model (5 min)

With `SEC_USER_AGENT` set in your shell (§3) and `INPUTS/portfolio.md` filled:
```bash
python3 scripts/run_s.py --fork . --date <today, YYYY-MM-DD> --live
```
It reads your tickers, takes each company's balance sheet from the SEC and writes `TESTS/RUN_S-<date>.md` (the "S report"). It
calls no model and commits nothing. A fund or a company the SEC does not know is a typed `N/A`.
- **`SEC_USER_AGENT`** is your name and contact address, which the SEC asks of every script: `export SEC_USER_AGENT="<name> <email>"`. Type it yourself, in the terminal you then start an agent from.
- **A second run on the same date is refused**, so that no report is overwritten: move or delete `TESTS/RUN_S-<date>.md` first.
- **If the SEC does not answer or refuses (403, 429)**, the run says so and writes nothing; try again later. Refused only at the last step, the report is kept and marked `NOT VERIFIED`, with the commands to finish it.
- **Of the income test it reads interest income only.** Over the limit in a full year, the company fails. Under it, nothing is decided:
  read what else the company earns. Where the filing gives no plain interest row, the report says so.
- **It also checks how much of the company is more than cash and money owed to it,** where your set asks for that. Rows that do not
  say what they are, such as "other assets", are counted both ways. Where that changes the answer, the report leaves it open.
- **It reads the balance sheet's own date.** A loan taken after that date is not seen: read the filings since then before you rely on a PASS.

## 2b · The price file, for the market-value tests (5 min, optional)

`scripts/run_s.py` computes `dic-screen`'s two market-value tests (debt, and interest-bearing assets, each under 30% of
market cap at spot **and** on the 36-month average) only when `INPUTS/prices.csv` exists. Without it both print
`N/A·NOTOOL`. The file is yours: it names what you hold, so it is gitignored: keep it on your own machine and never commit it.
`scripts/leak-sweep.sh` reads it like any other file, so a sweep of your fork reports the tickers in it, and
while it lies in the folder every push from a Claude session is refused. For each ticker add a line `INPUTS/prices\.csv::TICKER` under
`[exempt]` in `.leak-patterns`.

```
# as_of: 2026-12-22
# origin: my broker's month-end statements and today's quote page
# basis: unadjusted
# currency: USD
# splits: none
ticker,date,close,class
EX-AAA,2026-10-30,41.20,
EX-AAA,2026-11-30,43.05,
EX-AAA,2026-12-21,42.10,
```

- **The five header lines are required.** `basis` is `unadjusted` (prices as traded) or `split-adjusted`. For a split, write
  `# splits: listed` and one `# split: TICKER,YYYY-MM-DD,RATIO` line each (new shares per old: 4 for a 4-for-1, `0.333333333333` for
  a 1-for-3 reverse split). A share count that jumps with no split listed is refused, and so is the same split typed twice.
- **A listed split must fit the filings**, or the company is `N/A·CONFLICT`: the cover share counts on both sides of its date differ by
  that ratio, and so do the closes. One dated after the newest cover count waits for the next 10-Q or 10-K. In a `split-adjusted`
  file a row older than a listed split is not used: give that close as traded.
- **What it cannot see.** Every computed test assumes no split since the share count the report names, or shortly before it if that filing's cover still
  prints the old count; a reverse split you did not
  list, down to 2-for-3, would make a FAIL read PASS. Check for one before you rely on a PASS.
- **What to put in it:** a close dated within 7 days before the run, and the last two or three month ends. Older month ends
  come from SEC fund filings (form NPORT-P: a holding's dollar value divided by its shares), which are public about two
  months late. A month with neither is `N/A`, and so is the average: it is never taken over fewer than 36 months.
- **If a month has both** and they differ by more than 2%, that month is `N/A`.
- **A month-end row is that month's last trading day.** For a name the funds spell differently or two companies share, add `# cusip: TICKER=XXXXXXXXX` (the holding's name must equal the company's, legal words and share class aside; the report prints it).
- **Typed `N/A`, by design:** several share classes, depositary shares, a foreign filer (20-F, 40-F) or a cover with no share count; under 36 months of history; a security number changed in a reorganisation; and a market value that moves 1.7×
  or more between two month ends, or from the last one to the recent close. List the split if there was one; if a row or the basis
  is wrong, give your own month-end closes as traded. A real move of that size stays `N/A`: about one name in six loses its average.
- **A FAIL at the last close stands without the average.** Both must be under the limit, so an average that is missing cannot save a company; it only keeps one from passing.
- **An old balance sheet holds both tests:** more than 200 days before the run date, a PASS prints `BORDERLINE`; a FAIL stands.
- The run needs `SEC_USER_AGENT` (§3) and reads about 35 SEC files the first time (about 110 MB, kept compressed in
  `data/input.prices-monthly/`); the citation check then fetches the files it quotes once more, so expect about twice that download. `--offline` fetches nothing: it needs `--screen-dir DIR` (balance sheets saved by
  `scripts/sec_balance_sheet_screen.py --out-dir DIR`), is refused with `--live`, and leaves both market-value tests `N/A`, since the
  saved price files are not read without the SEC's index.
- Your closes appear in the report as `[U..]` lines naming the file's row. They are your figures: nothing verifies them.

**Or let a script write the file** (never run against the live service yet):
- Account: a free "Stocks Basic" account at https://massive.com (personal, non-business use).
- Key: `export MASSIVE_KEY=...` in your own terminal; never put it in a file here.
- Command: `python3 modules/input/prices-monthly/src/quote_fetch.py --tickers EX-AAA --months 3` (your rows are kept).
- It cannot do: stocks outside the US, or closes more than two years old.
- Splits: it checks the last two years only and says so; list an older split yourself.

## 3 · Schedule the six routines (10 min)

Create one scheduled agent per routine, each pointed at this repo. Use the prompt template in
`RUNNERS/CLAUDE.md`, or the prompts in `RUNNERS/routines.json` (copied in §1), which `/routines` creates from.
- **Grant:** search, fetch, read/write and shell (for `git` and `gh`).
- **Never grant:** anything that can move money, or anything that can create scheduled tasks. Runs are forbidden
  from scheduling anything (`_SHARED.md` §B12), so do not give them the tool to do it.
- **Connectors:** creating a routine may attach every connector on your account (mail, docs). Strip each
  routine to the remote-code connector alone (`mcp_connections`) right after you create it.
- **Record what you scheduled in `RUNNERS/routines.json`** — `platform`, `model`, `environment_id`, `source` (your
  private repo's clone URL), `desk_name`, each `cron` exactly as scheduled, and each routine's `id` — then commit
  and push it (it is not a Lane 2 file). B audits "did the system run?" against that file, so a schedule that
  differs from it is a brief that reports the wrong runs. Or fill the top fields and let `/routines` create them.

| Routine | Suggested cadence | Notes |
|---|---|---|
| **W** weekly | weekly, a fixed weekday | the spine |
| **X** deep dive | weekly | **queue worker** — no-ops when `LEDGER/x_queue.md` is empty |
| **D** discovery | monthly, the 15th | M reviews its output the next day |
| **M** review | **fortnightly, the 1st and 16th** | the 16th follows D by a day; label findings CARRIED vs NEW |
| **Q** quarterly | day ~5 of each quarter | also fire on a large deposit |
| **B** weekly brief | weekly, a few hours after W — or, if you review on a fixed day, after the latest W and before that day | **the one you read.** It does no research and writes `DIGEST/<date>.md`; an Action posts it to you (§3c). Firing it by hand is harmless |

**Pick off-minute times** (`13:47`, not `13:00`). **Then read back what the scheduler actually parsed** — a cron
written as local time may be stored as UTC. Check the next-run timestamp against a clock once, now.

**If your runs are sandboxed, put every domain from `INPUTS/sources.md` on the egress allowlist**, plus your git
host. This is the single most common setup failure and it does not present as an error — see `LESSONS.md` §5.

**Optional — the SEC balance-sheet screen.** `scripts/sec_balance_sheet_screen.py` needs
`SEC_USER_AGENT="<your name or organisation> <your contact email>"` (SEC requires a contact in the User-Agent; the
script refuses without one). Set it in your shell, and as an environment variable on the scheduler environment
named by `environment_id` in `routines.json` — never in a committed file, since it holds a contact address. Allow
`www.sec.gov` and `data.sec.gov` (they are in `sources.example.md` § Filings). Without it, runs read the balance
sheet by hand as before. `/onboard` q.30b records which, in `OPERATOR.md` § Tooling — never the value.

**Optional — what the company's business is.** The screen reads statements, not the description of the business, so every test of the
main business says it was not read. A person or a model has to read it; code checks the reading. Save its annual report's page (10-K or 20-F), then:
1. `python3 scripts/business_reading.py sheet PAGE --url <its address on sec.gov> --ticker T --out T.sheet.json` finds the business
   section and lists the sentences to rule on.
2. You, or a model you give that file to, read the whole section and write the reading. The top of `scripts/business_reading.py` shows
   its form. The sheet names every activity that can be answered: `other` means that the main business is none of them, and
   `unclear` that the report does not say whether a listed line or another is the main one (the test then holds). No word of
   the list in the section is not an answer: the reader has to say that the whole section was read.
3. `python3 scripts/business_reading.py check PAGE --url <the same> --ticker T --reading FILE --out-dir OUT` refuses a quote that is not
   there or a sentence not ruled on. With `--out-dir INPUTS/business` the screen job (`scripts/run_s.py`) uses it: the report's part
   "What the companies do" names the main business and the other lines of business, each with its quote, and lists the companies
   nobody has read. A reading of another annual report than the one screened, or of one filed
   before last year, is not used, and the report says what it named: read again when a new one is filed.
   `python3 scripts/screen_to_evidence.py --judge <set> OUT` uses it too, where `OUT` is the folder that script wrote for the same company. For what share of revenue an excluded activity brings, do the same with `scripts/revenue_reading.py`, after the business reading and with the same `OUT`: `sheet` lists the revenue rows by product or segment that add up to the total, you say what each row holds, and `check` writes the file that `--judge` reads. The top of that script shows the form of the reading. With `--out-dir INPUTS/business` for both, the S report uses it too: it prints the share each excluded activity brings, at least and at most, and a set that limits such a share fails on "at least". A row that holds several listed activities and nothing else fails a set only where it fails however the row is divided between them. It never passes a set on these rows alone.

---

## 3b · The push guard needs your leak patterns

`.claude/hooks/leak-guard.sh` runs before every `git push` **made in a Claude session** and **fails closed** without
`.leak-patterns` —
copy `.leak-patterns.example` and fill it with your tickers, names, emails, brokers and balances (`/onboard`
group J does this). Nothing can be unpushed. The guard is the reason a fork of this repo is safe to make
public later; do not disable it. **Your own terminal's pushes are swept too** — by the git pre-push hook below, once a
session or the self-test has installed it; until then, run `scripts/leak-sweep.sh` and see CLEAN before you push.
Inside a session the Claude hooks refuse early and crudely: they read a command's text, so a command that only quotes
a push (a commit message, a PR body, a report) is judged as one, and one that names the skip-hook flag or
`core.hooksPath` is refused outright. Rephrase the text; the refusal says so.

**Git's pre-push hook is the wall.** At the start of every session, `.claude/hooks/session-start.sh` installs it
(`scripts/git-hooks/pre-push`) into the clone's `.git/hooks`. It refuses, however the push was spelled, in this order:
- **Lane 2:** a push to `main` carrying Lane 2 files. Its limit: `LANE2_OK=1` in the environment switches it off for
  every push made from that shell — a human's override, typed on the one push, never exported;
- **leaks:** any push whose commits add text matching `.leak-patterns` — every version of every file each pushed
  commit adds or changes, so a leak a later commit deleted is still refused. File and folder names and the
  pushed branch or tag name are matched too (a private fork's own branch names are not). A ticker in lower case is matched in a
  file name only between underscores (`abcd_study.md`, not `abcd-study.md`). A ticker of one to
  three letters next to an underscore is not matched at all, in capitals or not (`net` would refuse `net_income`): do not name a file so. Author, committer and tagger names and emails are not matched. Its limit: it sweeps with the
  `.leak-patterns` in that clone, so a clone without one (the template itself, or a new clone of a fork that keeps
  it out of git) cannot be swept, and the hook says so on every push;
- **routine scope:** any push — `main` or a branch — carrying a routine commit that wrote outside what that routine
  may write. Its limit: it judges routine commits only (a subject `<LETTER>-YYYY-MM-DD`), and only those the remote
  lacks.

This catches a commit and a push made in one command, which no tool-call hook can see. Never `git push --no-verify`:
it skips all three. There is nothing to set up, with three exceptions:
- **every clone and every machine needs one session, or the self-test, before its pushes are walled.** A fresh
  clone, a second machine, or a scratch clone an agent pushes from has no hook until then;
- the hook does not install over a pre-push hook something else put there (git-lfs installs one), or when
  `core.hooksPath` is set, and the session-start banner says so when that happens. If you see that line, merge the
  two hooks yourself;
- **writes made on GitHub itself never meet it** — the merge button, `gh pr merge`, a `gh api` write to a file or a
  ref. Inside a session `lane2-guard.sh` refuses `gh pr merge` and those `gh api` writes unless the command ends
  `# lane2-ok` (the operator present, as `/review-lane2` does), but a GitHub branch ruleset on `main` is the only
  server-side wall. What it should require is your call: a rule that every change to `main` come through a pull
  request would also stop the routines' Lane 1 pushes, so this template ships none.

**It applies to your own terminal too.** Once a session, or the self-test, has installed it, *your* first push of
an onboarded fork carries Lane 2 files (`INPUTS/portfolio.md` and the decision ledgers) and is refused like a
routine's. That push, and any later one where you are deliberately putting a decision on `main`, is:
- **from your own terminal:** `LANE2_OK=1 git push origin main` — the variable is all the git hook reads. Do not
  add the comment there: interactive zsh without `setopt interactivecomments` passes `#` and `lane2-ok` to git as
  two more refspecs, and the push fails;
- **inside a Claude session:** `LANE2_OK=1 git push origin main # lane2-ok` — both halves, the comment for the
  Claude hook (which blocks `LANE2_OK` without it), the variable for git's.

A routine never sets it.

## 3c · Turn on the repo's Actions: the brief's notifier and the scope net

Two workflows ship in `.github/workflows/`:
- **`brief-notify.yml`** posts each new brief (`DIGEST/20*.md`), and under the `quick` profile each new S report
  (`TESTS/RUN_S-<date>.md`), as an issue from `github-actions[bot]` that @-mentions you. **With no
  `RUNNERS/notify.json` it is the only notification you get.** Every routine pushes and opens PRs as *you*, and GitHub
  does not notify you about your own PRs or issues by default (its settings offer an email for *"Your own updates"*;
  whether that is off by default is not sourced). If your scheduler pushes as a separate bot account, GitHub does notify
  you of its PRs, but the brief is still the one page that says what each PR means.
  - **What the issue says:** by default the `summary`, written by `scripts/notify_render.py` from a fixed template:
    the date, how many things need you, the earliest deadline, the count of decisions and desk tasks, whether each
    routine ran, and the link. It names no instrument, holding or amount, because GitHub copies the issue to your email
    and phone. The title is `Weekly brief — <date>`. The full brief is one click away, behind GitHub's sign-in.
  - **To change it,** copy `RUNNERS/notify.example.json` to `RUNNERS/notify.json` (your data: the leak sweep treats it
    as private). Each entry is a channel, a mode (`link-only`, `summary`, `full`) and its events (`brief`, `s-report`,
    `scope-violation`, `channel-test`). `full`, today's whole-brief body, also needs `full_ack`, which `/onboard` writes
    after saying what it means. Every channel and mode in it is yours to change.
  - **Three more channels ship off:** email over SMTP (`email-smtp`), a chat webhook (`chat-webhook`, presets `slack`
    and `discord`) and a push service (`push`, ntfy). Each needs its `NOTIFY_*` secrets, set with `gh secret set <NAME>`
    (it prompts for the value; the module READMEs in `modules/output/notify-*/` list them), and an entry in
    `notify.json`. Each has a ceiling: chat at most `summary`, push `link-only` on the public ntfy.sh server. Send
    `gh workflow run brief-notify.yml --raw-field=test=true` and note under `verified` the date the test message arrived.
  - **If your Actions cannot run** (a billing block, Actions off), the local mail channel needs none of it:
    `email-connector` (`modules/output/notify-email-connector/README.md`). A Claude session on your machine mails each new
    brief through its mail connector to your own address; `python3 scripts/notify_local.py init`, then `plan --test`.
- **`routine-scope-guard.yml`** checks every routine commit on `main` against what that routine may write. If
  one strays, it opens an issue. The usual cause is a stale working tree committed on top of today's `main`. Its
  body follows its mode in `notify.json` too: by default the counts, the first commit and the restore steps, without
  the path list (a run report's path names an instrument); the link opens the commit.

Both need four things:
1. **Actions enabled for the repo.** If you ever fork your private copy (forks of a private repo stay private),
   the fork has workflows off until you enable them on its Actions tab. A copy made as in §1 is still worth the
   check below. Pushing the workflow files needs the token scope in §1.
2. **GitHub-authored actions allowed.** Both workflows use `actions/checkout`.
3. **`issues: write` for the workflow token.** Each workflow requests it in its own `permissions:` block, so the
   default read-only token setting is fine, unless an organisation policy caps it.
4. **Issues turned on** (Settings → General → Features → Issues). Both notify only by opening an issue; with
   Issues off the brief lands and nothing is posted.

Check with `gh api 'repos/{owner}/{repo}/actions/permissions'` (`"enabled": true`), `gh workflow list --all`
(both `active`) and `gh api 'repos/{owner}/{repo}' -q .has_issues` (`true`). The notifier @-mentions the repo
owner. **If an organisation owns your fork, set the repository variable `BRIEF_MENTION` to your own handle,
without the `@`** (`gh variable set BRIEF_MENTION --body <handle>`), or the mention reaches nobody.
`routine-scope-guard.yml` mentions the same variable.

## 3d · Pulling central's updates, and contributing back

Your private copy is not a GitHub fork, so it does not follow central by itself. Pull its updates like this, and never push
back to central from the private copy: its history holds your positions (DESIGN.md §4.2).

1. **Add central as `upstream`, with pushing switched off:**
   `git remote add upstream https://github.com/saadahmad22/evidence-desk.git` then `git remote set-url --push upstream no-push`.
   A push to `upstream` now fails at once, whatever the hooks say. Then `gh repo set-default "$(git remote get-url origin)"`: with two remotes
   `gh` answers for `upstream`, so without it `gh pr list`, `gh issue create` and the rest act on the published repository, not on yours.
2. **Pull:** `git fetch upstream`, then `git merge --no-edit upstream/main`, then `python3 scripts/setup_check.py .` and
   `git push origin main`. Central carries none of your private paths, so the merge never touches your data.
   The rules of your sets also stand as text in `INPUTS/standard.md`, and the merge does not rewrite that. `rules_text_current: FAIL` in
   the check means a set changed: run the command it prints, read `git diff INPUTS/standard.md`, and commit it.
   **Your copy was made with *Use this template*?** After the first fetch and before the merge, run this once:
   `git show upstream/main:scripts/join_central.sh | bash` (it takes the script from upstream, since an older copy does not have it);
   without it git answers `refusing to merge unrelated histories`. It changes none of your files. If the merge conflicts in `.gitignore`'s template-only block, keep your version (the block
   stays deleted).
3. **A sync push can be blocked by your own patterns.** Your pre-push hook sweeps every upstream commit your `origin`
   lacks with your own `.leak-patterns`. Central names every company it holds research on, and its fixtures. If your
   patterns name one of them (one you hold or watch), the push is refused until an `[exempt] file::pattern` line names that
   upstream file. Exempt only upstream files, one pattern per line, never a whole file.
4. **Contribute back with `/contribute`**, never by hand. It clones central fresh, outside your private copy. It copies in
   only what you name (a module, a set-scoped finding, a `new-info` correction), strips operational metadata, and sets your
   GitHub no-reply email. It installs the pre-push hook in the clone and sweeps every exported file, and the pull request's
   title and body, with your patterns. Then it shows you the push and `gh pr create` commands to run. **The pull request
   is public and shows your GitHub handle.** For a set-scoped finding, that is your handle beside that company and that
   set, and `/contribute` asks for your yes first. The routes and their bars: [`CONTRIBUTING.md`](CONTRIBUTING.md).
5. **If you run the routines without Claude Code sessions** (your own scheduler, a terminal), nothing installs git's
   pre-push hook for you. Install it once in every clone you push from:
   `cp scripts/git-hooks/pre-push scripts/routine_scope_guard.py "$(git rev-parse --git-path hooks)/"`, then
   `bash scripts/harness-selftest.sh` to see it refuse its planted cases. Until then your pushes are not walled.
   With `private_fork: true` the hook refuses a non-local push when neither `gh` nor GitHub's API can say the
   destination is private: unknown is not clean.

## 4 · Set up the review habit (2 min)

Routines push evidence to `main` and open **pull requests** for decisions. **Read the weekly brief. You do not
need to watch the PR list.** The routines open their PRs as you, so GitHub sends you no notification for them.
The brief lists each open PR with a MERGE / CLOSE / ASK recommendation and its reasons, and the brief's issue is
your notification. **If a week passes with no brief, the system broke. Look.**

**If you never review PRs, evidence accumulates correctly and no decision ever takes effect.** That is the safe
failure, by design — but it is a failure. Every run names the PRs still open and how long they have sat, so an
ignored decision keeps announcing itself.

---

## 5 · Before you change a prompt

Read `LESSONS.md`, then `TESTS/CLAUDE.md`. Several rules look arbitrary and are recorded failures; two changes
that seemed obviously right lost their A/B tests. **A/B before you ship.**

---

## Troubleshooting

| Symptom | Cause |
|---|---|
| sourced-rate collapsed, report reads fine | **egress**. `LESSONS.md` §5 |
| evidence log longer than actual fetches | chunk size too large. Four per pass |
| scorecard stuck at `0/0` | runs firing off-schedule; signals never reach their horizon |
| a run "did nothing" | a precondition failed — repo access, a missing `INPUTS/` file, or egress. Read the transcript |
| verdicts flipping with no news | a ratio geared to price. Expected — record the named trigger |
| run says a required input is missing | it is. That check is deliberate; don't route around it |
| no brief this week | B failed or did not fire. Read its run log (`/routines`). Its silence also hides whether the others ran |
| a brief landed but no notification came | the repo's Actions are off or restricted (§3c), its Issues are off (§3c), or an organisation owns the repo and `BRIEF_MENTION` is unset |
| an issue says a routine commit wrote outside its scope | a run committed a stale working tree on top of current `main`. Nothing is lost (git keeps every version); restore from the issue's steps before the next run reads the damage |
