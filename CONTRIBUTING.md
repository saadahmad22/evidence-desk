# Contributing

> Project words such as fork, routine, sleeve or screen are each explained in one plain sentence in [`GLOSSARY.md`](GLOSSARY.md).

> No lawyer has reviewed this wording. Nothing here is legal advice.

## The condition of use

The project's condition of use is a **contribute-back rule**: if you build or research something others can use, you
contribute it back as a pull request to this repository, under the rules below. That covers shared research, set
editions, set-scoped findings, evaluation types, fixtures and fixes.

**It is not a condition of the licence, and no code checks it.** The software is licensed under the MITNC-1.0 licence
("MIT + NO CLAUDE") in [`LICENSE`](LICENSE), which is source-available and not OSI open source; this rule is not part of that licence. Nothing in the
tool enforces it, and nothing could compel a user who never opens a pull request. Your fork's own data is never asked
for: your holdings, theses, run reports and your own records on companies stay in your fork. `/onboard` shows this
condition and records that you read it, as one line in your fork; it is not a gate, and setup goes ahead if you do not
acknowledge it.

## Methods reach central by pull request

A method built in a fork (a module, a set package or edition, a set-scoped finding, an eval case, a script) reaches
central as a pull request, and every fork receives it at its next pull. What a fork sends is the method, or a
world-only finding, never the private content it produced.

Make the pull request with `/contribute`, never from your private copy: your private copy's history holds your positions.
`/contribute` clones central fresh, copies in only the paths you name, strips the operational metadata, and sweeps every
exported file, and the pull request's title and body, with your own `.leak-patterns` before anything is pushed
(DESIGN.md §4.2, the gates of §4.3).

| What you send | Route | What it must meet |
|---|---|---|
| Shared research (topic rulings, reference work, a domain-level map) | pull request, world-only | every number with an evidence id and a verbatim quote; a `citations.json` on which `scripts/verify_citations.py` exits 0; a maintainer re-derives one claim before merge. A domain-level map comes only through the export schema; a per-company record never leaves a fork |
| A new block, a new set, or a new edition of a set | pull request; a new edition is a `new-info` pull request | every value sourced by URL, `N/A·NOT SOURCED`, or `open` with an interim; the publisher's own text read for the edition; an eval whose mutant is caught. Central holds a set at two editions at most: a third takes the oldest out |
| A set-scoped finding | a `new-info` pull request, made with `/contribute --finding` | one company central's maps hold, one set `<set-id>@<version>`, each of that set's tests with its sourced value, the verdict, and short sourced reasoning with the case for and against; `scripts/finding_check.py` passes it at export and the maintainer runs it again before merging, recomputing its verdict with `criteria/evaluate.py`. This repository ships no company map yet, so the first finding on a domain needs that domain's map merged first. Nothing about a holding, a size, your other criteria, another set, a run or your fork |
| A correction or a new source (`new-info`) | pull request | each replaced fact with its URL, verbatim quote and `as_of`; the maintainer re-fetches every citation before merging; the fact it replaces is kept, dated, and marked superseded; it never adds a company to a map |
| A new evaluation type | pull request | the house eval layout: fixed cases, rubric, deterministic scorer, baseline and a caught mutant |
| A prompt change (`PROMPTS/`, `RUNNERS/`, `_CORE.md`, `_SHARED.md`) | pull request | the `ab-test` skill: blind cold judges, a planted canary, honesty first |
| A module of a kind central does not register, or a new module of a `fork_first` kind | starts in your fork | graduation (DESIGN.md §5) |
| Fixtures | pull request | invented, or a real company with its source and redistribution status; never built from your own research on a real holding |

**A pull request is public and not anonymous.** It shows your GitHub account beside what you sent. For a set-scoped
finding that means your handle beside that company and that set, and `/contribute` says so and asks for a yes before it
exports one. A finding on a company your own leak patterns name (one you hold or watch) is stopped by your own sweep,
with no exemption.

**There is no CI.** This project pays for none and ships no workflow that runs a gate on a pull request: nothing is checked
automatically when you open one. The maintainer runs the gates by hand on each pull request before merging (DESIGN.md §4.3,
gate 7). (`.github/workflows/routine-scope-guard.yml` does run after a push to `main`; it checks what routine commits wrote,
not your contribution.) Run `bash scripts/harness-selftest.sh` yourself first.

## Licensing of contributions

**Contributions come in under the MITNC-1.0 licence in [`LICENSE`](LICENSE): inbound = outbound.** MITNC-1.0 is source-available, not OSI open source. GitHub's Terms of Service,
section D.6, make that the default for a repository carrying a licence notice, and this file says so out loud.

Later versions may be released under other terms, but contributed code keeps the copyright and permission notice and Section 2
(NO CLAUDE EXCLUSION) of `LICENSE`, as its §1 requires. Any earlier release keeps the terms it was made under.

If you work on this project with Claude or Claude Code, read the licensor's note on data sharing in the README ("Using this
project with Claude or Claude Code") first.

**No contributor signs anything.** There is no contributor licence agreement, no copyright assignment and no DCO
sign-off. Pull requests are not checked for a `Signed-off-by` line, and none is asked for.
