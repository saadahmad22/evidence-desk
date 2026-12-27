# `/onboard quick` and the upgrade (read this instead of SKILL.md's groups)

DESIGN.md §1.6 and §6.1 row 13e; design/profiles.md §7-§8. The script writes the files and `scripts/setup_check.py` checks them,
so this mode and `python3 scripts/quickstart.py --fork .` (a terminal, no model) cannot drift apart. **You ask; the script
writes.** Never write one of its files by hand, and never fill an answer the operator did not give.

**Two lines of `OPERATOR.md` are the script's alone, at quick setup and at the upgrade: `- TODAY:` and `- SELF-TEST:`. Never edit, move or
annotate either.** The script writes both; the self-test's result goes in with this command, which also prints the line:
```bash
python3 scripts/quickstart.py --fork . --self-test ../harness-selftest.out
```

## Quick: ten questions, one group
**Say the licence sentence first,** as SKILL.md's Group 0 words it ("Say this first").

**The self-test first,** started in the background so the questions need not wait. It takes several minutes, over six on a busy laptop
(`SETUP.md`), longer than one foreground command may run: start it as a background command, and do not put `timeout` before it (macOS
has none, and the run would be lost). Its output goes outside the repo:
```bash
bash scripts/harness-selftest.sh > ../harness-selftest.out 2>&1
```
It is over when the file's last line begins `RESULT:`. A ✗ on a hook, on `git` or on the commit email is fixed
before the desk is written; any other is shown, goes into `OPERATOR.md` § Open with its line once the desk is written, and setup goes on: do
not make the operator repair a test (SKILL.md, Group 0). **The desk is written only after it has ended**: while it runs it puts its own `.leak-patterns` in place, and the operator's would be lost. The questions do not wait for it.
All answered and it still runs → tell the operator that every answer is kept, that nothing more is needed from them, and that they may leave:
`/onboard quick` later goes straight to the write.

**Nothing the operator said may be lost.** Before the first question, and again whenever this setup is taken up after a stop:
```bash
python3 scripts/quickstart.py --fork . --keep
```
It prints the answers already kept and `still to ask:`. Ask only those. **After each answer, before the next question, keep it:**
```bash
python3 scripts/quickstart.py --fork . --keep commit_name "Sam Example"
```
`--keep FIELD VALUE [FIELD VALUE ...]` stands last on the line; the fields are listed below. It checks the answer and saves it in a draft
**beside** the project folder, never inside: it can hold positions. `not kept, ask again:` is read to the operator, and that one question
is asked again. Never write the draft by hand. If it says the folder beside is a git checkout, add `--draft <file elsewhere>` before `--keep`,
every time.

**An answer they cannot give now is left open, never a reason to stop:** go on with the next question; `--keep` goes on listing it. What they
said before they chose the short setup is an answer too: keep it first, and do not ask it again.

Then ask, **one question a message** (8 is one, 9 is two), one line of why each; a word the operator does not know is read from `GLOSSARY.md`.

1. **The profile.** Read out `profiles/quick.json`'s summary and every line of its `cannot` list, in its words, which are plain ones, and `measured`
   (`null`: "how much of your plan it uses is not yet measured"). Leave out the word "profile". They want more → stop here and run SKILL.md.
2. **The name on commits,** and the no-reply email (`<handle>@users.noreply.github.com`).
3. **The URL of the private copy.** Check `gh repo view "$(git remote get-url origin)" --json isPrivate` yourself; anything but `true`, or no copy yet → keep `repo_private`
   as `false`, read out the two steps the script prints (they make one), **and go on with question 4**. Only the write waits. Ask again
   when the other answers are in.
4. **The timezone,** and today's date there. Ask *"Which big city do you live in or near?"*, find the IANA name yourself, and read city, timezone
   and date back for a yes. They will not say, or do not know → read it from this computer (`readlink /etc/localtime`) and ask for a yes to that.
5. **Holdings,** pasted as `ticker,shares,account,as-of date`, one line each, or `none`. "About 40 shares" is not a number to write down:
   ask **once** for the exact one, from the statement. If they have none, write `?` for it, say that the count is taken as not given and that
   the company is screened all the same, and go on. Never round, and never write the 40. The same for an account's name or a date they do not know: `?`,
   never today's date in its place.
6. **The screen:** "Which screen should check your holdings? Pick one, or none: with none, the DIC screen applies (the
   default)." `dic-screen` compares a company's debt and interest-earning money with its stock-market value, so it needs their
   own price list (`INPUTS/prices.csv`). `dic-screen-plain` is the template's
   reading, not DIC's: it compares the same debt (rent not counted) and interest-earning money with the stock-market value at the last
   close only, so a jump in the price can hide high debt (the report warns of it), and it needs that price list too. `derayah-opportunistic` is one public Saudi equity
   fund's screen: it compares a company's debt, every lease included, and its cash and interest-earning money with its total assets
   from its latest audited annual report, so it needs no price list. The S job runs these three; an operator who wants
   another takes SKILL.md. Read the answer back.
7. **Each fund's certifying board,** pre-read from `REFERENCE/` and confirmed (SKILL.md q.10). No named board → `null`.
8. **Is `SEC_USER_AGENT` set** where the S job runs? Never write or ask for its value. Ask it as: *"The SEC, the US regulator, wants every script
   that reads its site to say who is asking. Has anyone put that line on this computer yet? 'I don't know' is a complete answer."*
9. **Where the S job runs** (`manual`, or a UTC cron the operator chooses): *"Will you start the check yourself, or should it run on a set day?"*
   **Then, apart from it, the engine of the reading pass** (`claude-code-plan`, `claude-code-key`, `messages-api`, or none): *"Should an AI also read
   the notes this project holds on each company, or not for now?"* Only a yes is asked which of the three. Say first that the pass reads findings central holds on their names
   and **none ships yet**: until one does, every name reads `N/A·NOFINDING` and no model runs, whatever engine they name.
10. **Anything else that identifies the operator** (brokers, handles, balances), for the leak list, in the script they write it in. A name
    with no letter or digit in it is refused, not skipped. **Never ask for an account number or a key:** the list is saved in the project; the script refuses both.

Also take, if offered, what the desk is for and what must stay private (SKILL.md q.2a).

When `--keep` prints `nothing is left to ask`, run the command it prints beside it:
```bash
python3 scripts/quickstart.py --fork . --answers <the draft>
```
It writes every file, removes the draft and runs `scripts/setup_check.py`. Interrupted, run the same command again: it finishes what it
began. **If only the private copy is missing,** end here: say that the answers are kept, where, and that `/onboard quick` takes them up
again once the two steps are done. Never write a position into a repository that is not stated private.

Fields (text as it is; a list, `true` or `false` as JSON): `profile` ("quick"), `commit_name`, `commit_email`, `repo_url`, `repo_private` (true only after question 3's check),
`timezone`, `today`, `goals`, `private` (null when it was not raised, "" when it was and the operator passed), `holdings` (the pasted
lines in one string, shares, account or date `?` when not known), `set` (`"dic-screen"`, `"dic-screen-plain"`, `"derayah-opportunistic"` or null), `funds` (`[{"ticker": .., "certifier": .. or null}]`), `sec_user_agent_set`,
`s_schedule`, `engine` (null for none), `leak_names` (a list).

The last line must read `setup_check: N/N`, the same number twice. A `refused:` line wrote nothing: read it to the operator.

**Finish, operator present:** the leak sweep to CLEAN (SKILL.md q.32); commit by name and push (SKILL.md § the Finish's push); then one
S run, `scripts/run_s.py --fork . --date <today> --live`, with `--engine <the answer to 9>` added where one was named (without it the
report says `reading: not run (no engine)`), its report read back. Where an engine was named, `/quick-read` then writes the reading
file; with no finding shipped it holds one `N/A·NOFINDING` line a name and the refresh suggestion.

**Then the `--self-test` command above,** finished or not: it reads the output and writes `RESULT: …` or `NOT RUN — …` itself.

End with the coverage list: what was answered, and apart from it what was **not asked**, which is not a ✗ for quick. Its last line is
the one that command printed, unchanged.

## Upgrade: quick to standard, losing no answer (`/onboard --profile standard`)
```bash
python3 scripts/quickstart.py --fork . --upgrade standard --date <today>
```
It moves the profile in `modules.lock.json` and on `OPERATOR.md`'s `PROFILE:` line, writes the `TODAY:` and `SELF-TEST:` lines (yours to read, never to edit), locks the modules the host's `stated:` line allows,
writes the W, X and B definitions into `RUNNERS/routines.json` (it creates no routine at the scheduler), adds one § Open line, and
prints three lists: what to ask, which modules wait for a capability, which ledger files to scaffold. Interrupted, run it again. Then:
1. Scaffold (SKILL.md Group 0b) **only** the ledger files it lists. An existing ledger file, row or report is never re-copied.
2. Ask only the questions it lists, plus any line still marked `TBD`, in SKILL.md's groups. Show an answered line back and keep
   it unless the operator changes it; never ask it again. A `template default` line is asked, with the default shown.
3. For each module it says is waiting: Group I asks for the capability; add it to the `stated:` line only when the operator
   states it, then add the module to `modules.lock.json` as Group I does.
4. `python3 scripts/setup_check.py .`, then SKILL.md § Then: one non-compounding W by hand, and the routines through `/routines`,
   operator present.
5. Run the self-test again unless the operator says not to, then, either way, the `--self-test` command at the top of this file. Output
   from before the upgrade reads `NOT RUN`. Close with the line it printed.
