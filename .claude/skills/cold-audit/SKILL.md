---
name: cold-audit
description: Spawn a cold adversarial subagent with no conversation memory to audit the repo for staleness and contradiction — dangling links, references to sections that no longer exist, a rule stated two ways, an item open in one file and closed in another, a superseded number still carried. Use before any release, after a burst of edits, when the operator asks whether the repo is clean, or roughly monthly.
---

# Cold consistency audit

The author cannot see what the repo says, because they read it with memory of what they meant. The first
audit of the reference implementation found a ledger linking to a synthesis file that never existed.

1. Spawn the **`cold-auditor`** agent (`.claude/agents/cold-auditor.md`) with the repo path only — no context from this session. Its brief is fixed in its definition.
2. Brief: *Read every `.md`. Report with file:line every (a) link or path to something absent; (b) `§X` to a
   section that does not exist or moved; (c) rule stated twice with different content; (d) item open in one
   file, closed in another; (e) number/status/date superseded by a later file; (f) instruction to a run that
   contradicts another it must follow; (g) header contradicting body. Fix nothing. Soften nothing. Rank by how
   badly a cold reader would be misled.*
3. Triage: **fix** the wrong, **keep and label** the deliberate history, log `AUDIT-<n>` in `run_log.md`.
4. A *class* of error (nine stale `§` refs after one restructure) goes to `recurring_failures.md`, not just
   the instances.
