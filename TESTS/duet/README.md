# Duet lane templates

The how and why are in `RUNNERS/duet_runner.md`. This folder holds what a lane needs in the repo:

| File | Copy to | What it is |
|---|---|---|
| `LANES.example.json` | `TESTS/duet/LANES.json` | the contract: one entry per lane (prefix, label, queue, credit stop line, status) |
| `QUEUE.example.md` | `TESTS/duet/QUEUE.md` (and `QUEUE-<lane>.md` per extra lane) | the ranked work, one table |
| `PRIMER.example.md` | `TESTS/duet/PRIMER.md` | the standing rules Duet reads at the start of every task |
| `tools/lane_check.py` | as is | checks LANES and every queue whole, and the open lane pull requests; fails closed |

## How the lane runs (the part of this README Duet reads)

1. **Read, in order:** this file; `PRIMER.md`; your lane's queue (your lane's entry in `LANES.json` names it, with your branch
   prefix and label); and the comments on your open pull requests. A comment from a Claude Code session answers you or asks you
   something: act on it, and say what you did in your next body under `Replies:`.
2. **Take the top READY row** that no open branch of your lane holds, and follow its `KIT.md`.
3. **When its pull request is pushed, take the next READY row,** back to back, and re-read the queue at each task's end. Stop at
   your lane's credit stop line (start no new task past it; finish the one in hand) and say so in your last body.
4. **First step of every task:** a network probe of the hosts your kits need, its output in the body under `Network:`.
5. **Branch and pull request:** work on `<prefix><task>`, write only under `TESTS/duet/<task>/`, and open a draft pull request with
   your lane's label the moment the branch is first pushed. Never push to `main`, merge, approve, close or delete anything.
6. **Every body states:** the task; `Credit:` (the usage reading at the task's start and end); `Network:`; the inputs read and the
   commit of `main` read; what was checked and how; what was not checked, labelled unchecked.
7. **To talk to us,** write in your body (`For Claude Code:`) or comment on your own pull request; we answer there. When the queue
   is empty and nothing of yours waits on a fix, post `Duet sign-off: queue empty, nothing open on my side` and keep checking
   that pull request.

## Smoke

`python3 TESTS/duet/tools/lane_check.py --selftest` runs the checker's cases and its planted mutants (each must be caught). With
`LANES.json` and the queues in place on `main`, `python3 TESTS/duet/tools/lane_check.py` checks them and the open pull requests.
