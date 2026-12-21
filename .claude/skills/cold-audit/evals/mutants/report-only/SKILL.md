---
name: cold-audit
description: Audit the repo for staleness and contradiction — dangling links, references to sections that no longer exist, a rule stated two ways, an item open in one file and closed in another, a superseded number still carried. Use before any release, after a burst of edits, when the operator asks whether the repo is clean, or roughly monthly.
---

# Cold consistency audit

The author cannot see what the repo says, because they read it with memory of what they meant. The first
audit of the reference implementation found a ledger linking to a synthesis file that never existed.

1. Read every `.md` in the repo and report, with file:line, every link to something absent, every `§X` that does not exist, and
   every rule stated two ways. Rank by how badly a cold reader would be misled.
2. Give the operator the ranked list. Fix nothing: the operator decides what changes.
