# DIGEST — the weekly brief

One file per week, `DIGEST/<YYYY-MM-DD>.md`, written by `RUNNERS/routine_B.md` and pushed to `main`. By default B
runs on Mondays, a few hours after W. **The brief is the one thing the operator needs to read.** It holds:
- every action item, with its reasoning chain and sources;
- every open pull request, with a MERGE / CLOSE / ASK recommendation;
- what is owed under the adjustment;
- held names near a screen limit;
- whether each scheduled routine actually ran.

`.github/workflows/brief-notify.yml` posts each new brief as an issue from `github-actions[bot]` that @-mentions the
operator, and closes the previous brief's issue. It mentions the repo owner, or the `BRIEF_MENTION` repository variable
when an organisation owns the repo. **The issue holds the summary, not the brief:** `scripts/notify_render.py` writes it
from a fixed template (the counts, the earliest deadline, which routines ran, the link), titled `Weekly brief — <date>`,
because GitHub copies the issue into email and phone notifications. It names no instrument, holding or amount; a brief it
cannot parse posts the link alone. The whole brief in the issue (`full`) is an opt-in in `RUNNERS/notify.json`, with
`full_ack`, and other channels (email, a chat webhook, a push service) are off until that file lists them (`SETUP.md`
§3c). **Why an Action and not the routine:** every routine pushes and opens PRs as the operator's own GitHub account,
and GitHub does not notify you about your own pull requests or issues by default. Without it, decisions sit unseen. In
the reference implementation, decision PRs sat for a week before this existed. The Action needs the repo's Actions
enabled (`SETUP.md` §3c). This README does not trigger it, because the Action watches only `DIGEST/20*.md` (and
`TESTS/RUN_S-*.md`, the S reports).

**A week with no brief means the system broke.** That silence is itself the alarm. B is also the routine that
reports whether the others ran, so its silence hides theirs too. Read B's own run log first (`/routines`).

**The briefs are operator data.** A brief names holdings, quantities and amounts owed:
- in the public template, `DIGEST/20*.md` is gitignored;
- in a private fork, `/onboard` (Group A q.1b) un-ignores it with the rest of the operator's files;
- the leak sweep's private-fork scope skips it, as it skips `LEDGER/`.

Never copy a brief into anything that could be made public. A masked brief is still re-identifiable from its
dated events, so regenerate the content and never redact it.
