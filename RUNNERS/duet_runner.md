# A cloud agent lane on its own credit (Claude Duet), run through GitHub

Some Claude plans come with a second agent, Claude Duet, that has its own weekly credit outside the plan's limits. This file
is how the reference system turned that credit into checked research work without letting it near a decision. Each Duet is a
**lane**: it takes tasks from a queue in this repo, works on its own branch, opens a draft pull request, and a Claude Code
session checks the result before anything lands. Templates: `TESTS/duet/` (README, PRIMER, QUEUE, LANES, `tools/lane_check.py`).

## What the lane reaches (measured, not assumed)

Measure these yourself with a smoke task before you write real kits; they were true in the reference system and may change.

- **GitHub only.** Duet's tasks run in a cloud container. They can clone the repos the Duet is connected to, write files, push a
  branch and open a pull request. They cannot open files on your machine, even though Duet's chat can.
- **No branch deletion** from the container (the git proxy refused it). The coordinating session deletes the branch after it
  merges or closes the pull request.
- **The network is an allow-list** in Duet's settings. In the reference system the filing hosts answered only after they were
  added to the allow-list, and the main one then still refused requests that carried no contact User-Agent. So every task's first step
  is a network probe whose output goes in the pull request body; that is how the lane learns when a host opens.
- **It does not poll the queue.** A Duet that finds no ready row ends its task. Nothing wakes it when a row becomes ready later,
  except a message it reads. It does read comments on its own open pull request, and answers within about a minute.
- **It pushes a branch only when it opens the pull request.** So a branch cannot show that a task is under way; only the pull
  request can.

## The loop

1. **Kit.** A Claude Code session writes `TESTS/duet/<task>/KIT.md`: every input the task needs, in the repo (filing text in a
   separate private inputs repo, never in this one; a kit's `SOURCES.tsv` maps each URL to its file there), the acceptance set
   (what "done" means: a key, an oracle, a differential), and the exact output contract.
2. **Queue.** The session adds a row to the lane's queue (`QUEUE.md`, or `QUEUE-<lane>.md`) and sets it READY at once. A written
   kit is never held back for pacing.
3. **Tell the lane, on GitHub.** Because it does not poll, the coordinator posts on the lane's open pull request (or, if none is
   open, its most recent one): `<message prefix>: rows <tasks> are READY on main at <sha>; take them back to back.` The pull
   request thread is the only channel. Once the lane has posted its sign-off it watches its latest pull request, merged or
   not, so a note there starts it (measured twice in the reference system, the next pull request about 12 minutes later);
   with no sign-off standing, a note on a merged one is untested. If the lane and the coordinators share one GitHub login,
   every comment opens with its sender line (the lane's message prefix, or "from Duet"). A note typed into Duet's chat app
   needed the operator's approval at the screen each time; the thread needs nothing.
4. **Work.** Duet takes the top READY row no open branch of its lane holds, works on `<prefix><task>`, writes only under
   `TESTS/duet/<task>/`, and opens a draft pull request with its lane's label the moment the branch is first pushed. Its body
   states the task, `Credit:` (below), `Network:` (the probe), the inputs read and the commit of `main` read, what it checked and
   how, and what it did not check, labelled unchecked.
5. **Check.** The coordinator treats the pull request as a routine one: the evidence gate, then one fresh verifier given the
   pull request and the kit, never the coordinator's conclusions. A task with a key is scored against it, with the control arm
   set before the key is read, and the verdict scoped to what ran. A findings sweep is checked by reproducing every row that
   would move a decision line and a sample of the rest. Duet's output is a draft, never evidence.
6. **Land or return.** On a pass: mark the pull request ready, merge it, comment the score, delete the branch. On a fail:
   comment the exact fix; Duet pushes it and says so in the thread.
7. **Report.** Only a reviewed result reaches the operator, in one dated entry: what the lane did, the review and its score,
   what it changes, and anything only the operator can decide.

## The sign-off handshake

When no row is READY and none of its pull requests waits on a fix, Duet posts `Duet sign-off: queue empty, nothing open on my
side` on its latest pull request. The coordinator answers in its next pass with new READY rows, or with `<account> sign-off: lane
done for now` only when no kit can be justified or the credit left cannot cover one.

## Credit

- **A stop line under the weekly credit.** In the reference system the credit page said that past the free credit the agent moves
  to the plan's own limits, then to paid usage credit, with no stop of its own. So the lane starts no new task once the reading
  passes a stop line set below the credit (90% in the reference system), and finishes the one in hand.
- **Cost per task is measured, never estimated.** Every pull request body carries `Credit:`, the usage reading at the task's start
  and at its end. The coordinator copies the pair into the score file with the difference and the task's true findings. Measured in
  the reference system: a findings sweep of 12-22 reports cost about 1.5-4% of the weekly credit (more reports, more cost); a patch
  task for a sweep's findings cost about 0.4-2%.
- When an end reading passes the stop line, the coordinator writes no new kit and marks the queue paused until the credit resets.

## More than one lane

Each account that has a Duet can run one. `TESTS/duet/LANES.json` is the contract: one entry per lane with its id, the account
its Duet is signed in as, the coordinating account, a branch prefix, a pull request label, a queue file, the prefix of
messages to it, its credit stop line and where the reading comes from, and its status. Prefixes, labels and queues are unique,
no prefix is the start of another, and a task sits in exactly one queue. `python3 TESTS/duet/tools/lane_check.py` checks all of
that, plus that every READY row names a kit that exists and every open lane pull request is on its lane's prefix; it reads
every file whole and fails closed. Run it after any queue edit.

**Adding a lane:** a LANES entry with status `waiting on the operator's sign-in`, a new queue file and label, `lane_check.py` passing, and the
one-time setup for the operator's hand: sign the Duet in to the account, connect its GitHub to this repo and the inputs repo,
set its network allow-list, and type the kickoff line (read `TESTS/duet/README.md` on main; you are lane `<id>`; every message
goes through GitHub pull requests). When its first pull request appears, set it `live`.

## Rules the lane keeps

- No buy, sell or trade suggestion; nothing touches a ticket or the ledger. A finding about a landed report becomes an erratum only
  after a Claude Code check reproduces it.
- Never push to `main`, merge, close, approve or delete. Never write a closing keyword before `#<number>`.
- A question only the operator can answer goes under `NEEDS OPERATOR:` with its predicted answer, its basis, and why only the
  operator can answer; anything the standing rules answer is done, not asked.
- A bot wall or a CAPTCHA is "not reached", never a puzzle.
