---
name: contribute
description: Send something built or researched in this private fork back to central as a pull request — a module, a set-scoped finding (`--finding <company-key> <set-id>@<version>`), or a `new-info` correction — without ever pushing from the private copy. Clones central fresh outside the fork, copies in only what is named, strips operational metadata, sweeps every exported file and the PR text with the operator's own patterns, and has a cold reader look for what strings miss. Use when the operator asks to contribute, upstream, share or open a PR to central. Run as `/contribute <path>`, `/contribute --finding <key> <set>@<version>`, or `/contribute --new-info <path>`.
---

# Contribute back to central

**Never push from the private copy.** Its history holds positions. Everything below runs in a fresh clone of central,
made by `scripts/contribute.py` (DESIGN.md §4.2 steps 1-8, gates 1, 3 and 6 of §4.3). The script decides; you read what
it prints, run the cold read, and ask the operator before anything leaves the machine.

## 1. Say what will be public, and get a yes
A pull request is public the moment it opens, and it shows the operator's GitHub handle. Before anything runs, tell the
operator in one line what will appear beside their handle: the module's id; for a finding, **that company and that set**.
For a finding, `contribute.py` refuses without `--yes-handle`. Pass it only after the operator has said yes in this
conversation, never on your own reading.

## 2. A set-scoped finding: draft it first
`/contribute --finding <company-key> <set-id>@<version>`. Draft the finding into the fork's private
`data/findings-drafts/<set-id>@<version>/<company-key>.json` from a usable run's E-lines, in 8c's fields only. Those
fields are `company`, `set`, `tests` (each test's inputs with E-id, URL, verbatim quote and `as_of`), `verdict`,
`reasoning` (≤150 words, each sentence citing a test or an E-id), `case_for` and `case_against` (≤3 sourced lines each),
and `as_of`. Never a holding, a size, another set, the operator's other criteria, a run id or a run date. Check it with
`python3 scripts/finding_check.py --maps <central's maps> <draft>` until it passes. Its verdict is recomputed by
`criteria/evaluate.py`, so write the inputs, not a verdict you hope for.

## 3. Run the export
```
python3 scripts/contribute.py --fork . --upstream <central's URL> --clone <a new folder OUTSIDE this repo> \
  --title "<PR title>" --body-file <PR body file> (--module <path> ... | --finding <key> <set>@<version> --yes-handle | --new-info <path> ...)
```
It refuses, and names the gate, on any of these:
- the clone is inside the fork;
- the fork's git email is not a `@users.noreply.github.com` address;
- a private path, a `private: true` module, an `authority: user` set or a `user-authored` value;
- a fork-built eval run, or a tradebook absent upstream;
- a run id or an eval run-dir date;
- a new-info change that adds a company to a map or carries a per-company record;
- a finding `finding_check.py` refuses;
- `core.hooksPath` set, or another pre-push hook;
- any hit when the exported files and the PR text are swept with the operator's patterns. The clone keeps no `[exempt]`
  line for a file central lacks, and none under `findings/`.

**A refusal is the system working.** Fix the cause in the fork, never by editing patterns to pass. Report the refusal to
the operator as printed.

## 4. The cold read (gate 4)
Spawn `cold-auditor` with `LEAK-BRIEF.md` (beside this file) as its whole brief. Give it the exported files and the two PR
files only: the paths `contribute.py` printed, the clone's `git show --stat HEAD`, and `<clone>.pr/`. Never give it the
fork, and never tell it what the operator holds. It reports contextual leaks strings miss. It is a read by a model with no
bar: it adds to the gates and replaces none. Show its findings to the operator. Any finding they agree with goes back to
step 3 after the fix.

## 5. Push and open the PR, on the operator's yes
`contribute.py` printed steps 9 and 10. Show them, and run them only when the operator says to:
`git -C <clone> push -u <their public fork of central> <branch>`. The installed pre-push hook sweeps again here
(gate 6). Then `gh pr create --body-file <clone>.pr/PR_BODY.md`. There is no CI: the maintainer then runs `module_check.py`, `finding_check.py`
or `new_info_check.py`, and `verify_citations.py` by hand (gate 7). The maintainer re-derives one claim before merge (gate 8).

## Evals
`evals/`: `python3 score.py --label <date>` runs the export's fixed cases on a fixture template and fork (each planted
leak refused at its gate), compares with the baseline, and checks the mutant is caught. Rerun after any edit to this file
or to `scripts/contribute.py`, `finding_check.py` or `new_info_check.py`. A regression does not ship.
