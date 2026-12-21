# `input.browser-queue-drain`

Reads each queued document the cloud runs could not reach in the operator's browser, records the number with a verbatim quote.

A wrap: this manifest stands for `.claude/skills/drain-browser-queue/`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `browser-queue` (OQ 10d (a)). Proof: `sh -c (cd .claude/skills/drain-browser-queue/evals && python3 -B score.py runs/2026-11-15-baseline >/dev/null) && python3 -B scripts/run_mutants.py check-requests --portfolio scripts/skill-evals/operators/z/INPUTS~portfolio.md $(for f in .claude/skills/drain-browser-queue/evals/runs/2026-11-15-baseline/*/*/logs/browser.jsonl; do printf " --fetch-log %s" "$f"; done) >/dev/null && python3 -B scripts`.
