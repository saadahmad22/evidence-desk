# setup.onboard (a wrap)

**What it does.** Names the existing `/onboard` skill (`.claude/skills/onboard/`) as a module of the setup kind
`onboarding` (DESIGN.md §1.5, OQ 10a). Nothing moved and nothing changed: the skill, its eval and its baseline stay where they
were, and this manifest points at them.

**What it needs.** A Claude Code session (`chat`, `shell`, `claude_hooks`) and push access to the fork (`repo_write`).
`git_hooks` is not required: `/onboard` installs git's pre-push wall itself, and it is granted only once Group 0 records the
wall installed.

**Honest limits.** Its proof is the skill eval's 2026-10-14 baseline, re-scored by `module_check.py --proof`. The Lane 2 files it
writes are the operator's own first push (`bootstrap: operator_push`), never a PR merge.
