# `setup.leak-sweep`

Sweeps a tree for anything that identifies the operator before a push, publish or sync.

A wrap: this manifest stands for `.claude/skills/leak-sweep/`, `scripts/leak-sweep.sh`, which already run; it changes no behaviour (DESIGN.md §8.3 step 2). Kind `boundary` (OQ 10d (a)). Proof: `sh -c d=$(mktemp -d) && (cd .claude/skills/leak-sweep/evals && python3 -B score.py script --baseline runs/2026-10-14-script-after-fix-2 --runs-dir "$d" >/dev/null); r=$?; rm -rf "$d"; exit $r`.
