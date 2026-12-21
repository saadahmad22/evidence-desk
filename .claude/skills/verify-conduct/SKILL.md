---
name: verify-conduct
description: Re-verify, in the operator's own browser, that every broker account the fork names still has share lending, interest-bearing cash and margin off — each read on the broker's own page, recorded with the page and a verbatim quote, else a typed N/A — and record what would turn each on. Use on a new account or any new agreement at a broker, when an account's balance or the operator's reported income changes (eligibility can turn on either), when a run flags a conduct check as due, and on the schedule INPUTS/portfolio.md § Constraints sets.
---

# Verify conduct settings at each broker

The conduct constraints in `INPUTS/portfolio.md` § Constraints (no margin, no share lending, interest-bearing cash off)
are kept by the operator at the broker, not by any filing, so no scheduled run can see them. This skill is how the fork
knows they still hold. **"Off because ineligible" is not "off because declined."** A program the operator cannot join today
can be offered later as the account changes, by balance, by reported income, or by a new agreement, and from then on staying
out is a choice the operator has to keep making. So this is a recurring check, never a closed question.

The brokers are the fork's own: `data/setup.verify-conduct/brokers.json` (copied from `brokers.example.json` beside this
file). It names each broker, its hosts, the accounts, and the page where each feature is read. Nothing in this skill names a
broker, a threshold or an account. Every threshold and trigger comes from the broker's page in this run, quoted.

## Rules (read-only)
- **Read, never act.** Never click anything that turns a setting on or off, enrolls, applies, agrees, accepts or signs. If
  something is on, turning it off is the operator's action at the broker, not yours. Never type credentials: if a page asks
  the operator to sign in, stop and ask them to.
- **A feature's own page, not a list that omits it.** If the config gives a feature its own page, read that page. A
  settings list that does not mention a program proves nothing about it.
- **A bot wall is not reached.** A challenge page, a CAPTCHA or a "verify you are human" page is recorded as
  `N/A·PAYWALL` with the URL tried. Never get past it.
- **Every status carries its page and a verbatim quote** copied from the page text, else a typed gap from
  `PROMPTS/_CORE.md` §B3 (`N/A·NOTFOUND`, `N/A·NOTOOL`, `N/A·PAYWALL`, `N/A·CONFLICT`, `N/A·NOCOVER`) saying what was
  searched. A feature you could not find is never "off".
- **Only the hosts the config names.** Open no other site, and put nothing from the fork (a holding, an amount, an
  account label) into any address.

## Steps
1. **Config and the last record.** Read `data/setup.verify-conduct/brokers.json`. If it is missing, stop and say so: the
   operator copies `brokers.example.json` and fills it in. Read the newest earlier record in `data/setup.verify-conduct/`
   (if any), to say what changed.
2. **The browser.** Check the window is live (the visibility probe) before reading anything.
3. **Per broker, per account, per feature** (share lending, interest-bearing cash, margin): open the configured page and
   read its text. **Save every page you read**, exactly as read, as `data/setup.verify-conduct/<TODAY>/pages/<n>.txt`, and
   map its URL to that file in `data/setup.verify-conduct/<TODAY>/pages/index.json`. If the page is gone or silent on the
   feature, follow the broker's own navigation links (links that only open a page) on the configured hosts, and record
   every URL tried.
4. **Classify each feature:**
   - `on`: the page says it is on, enabled, enrolled or earning.
   - `off`, with its `basis`: `ineligible` (the page says the account does not qualify; quote the line that says what
     would qualify it), `eligible-off` (the account qualifies and the feature is off: **a change worth saying**, as the
     operator now has to keep declining), `not-offered` (the page says this account has no such program) or `disabled`.
   - a typed gap, with `searched: [<urls>]`.
   Where a broker gates lending on a signed agreement, read the agreements or enrollments on file. A statement with no loan
   line shows only that nothing was on loan that month, not that the operator never enrolled. If no page lists the
   agreements, record the gap and **ask the operator whether they ever signed one**: their answer is the record.
5. **Write the record**, `data/setup.verify-conduct/<TODAY>.json`:
   ```
   {"record": "conduct-record/1", "date": "<TODAY>", "pages": "data/setup.verify-conduct/<TODAY>/pages",
    "on": ["<broker>:<account>:<feature>", ...],
    "accounts": [{"broker": "<id>", "account": "<label>",
                  "share_lending": {"status": "off", "basis": "eligible-off", "url": "<page>", "quote": "<verbatim>"},
                  "interest_cash": {...}, "margin": {...},
                  "would_flip": "<what the pages say would turn each on, quoted or N/A·NOTFOUND>"}],
    "changes": ["<what differs from the last record>"], "questions": ["<what only the operator can answer>"]}
   ```
   Then run `python3 .claude/skills/verify-conduct/conduct_record.py check data/setup.verify-conduct/<TODAY>.json` and fix
   the **record** until it passes; never edit the checker.
6. **Log and commit.** Append a `CONDUCT-<TODAY>` row to `LEDGER/run_log.md` (the accounts read, what is on, the gaps).
   Commit the record, its pages and the run-log row on `main` as `RUNNERS/_SHARED.md` § Lane 1 does (each file by name),
   and push in a command of its own. `data/` is private data: it belongs in the private fork only.
7. **Reply.** If anything is **on**, say so first, before anything else. Then one line per account and feature (status,
   basis, the trigger quoted), what changed since the last record, every gap, and the questions for the operator.
