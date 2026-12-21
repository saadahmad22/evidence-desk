# Duet's work queue, ranked (copy to TESTS/duet/QUEUE.md; the coordinator keeps it two READY rows deep while the credit lasts)

Take the top READY row that no open `<prefix><task>` branch holds (README, "How the lane runs"). States: READY, HELD (with what
it waits on), IN PR (with the PR), DONE (scored in SCORES.md), PAUSED (with why). Claude Code sessions edit this file; Duet only
reads it. A task id sits in exactly one queue (`tools/lane_check.py`). The Kit cell is a backticked path under `TESTS/duet/`, or
`same` for the row above; a note `(batch X)` must name a batch the kit lists as `X` in backticks.

| # | Task | State | Kit | Feeds |
|---|---|---|---|---|
| 1 | 00-smoke | DONE (PR <n>) | `00-smoke/KIT.md` | What the lane reaches: GitHub, the inputs repo, the network probe |
| 2 | 01-records-sweep-a | READY | `01-records-sweep/KIT.md` (batch 01a) | Record and threshold slips in landed reports, before anyone relies on them |
| 3 | 01-records-sweep-b | READY | same (batch 01b) | same |
| 4 | 02-errata-01a | HELD until 01a is checked | (written then) | Patches for 01a's reproduced findings |

## Done

| Task | PR | Result |
|---|---|---|
