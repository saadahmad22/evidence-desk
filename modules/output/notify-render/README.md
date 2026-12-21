# `output.notify-render`

The one notifier renderer (DESIGN.md §1.4; `design/notifiers.md` §2-§3, §6). `scripts/notify_render.py`, standard library, no model.

- **Reads** the event's file (`DIGEST/<date>.md`, `TESTS/RUN_S-<date>.md`, the scope guard's output) and `RUNNERS/notify.json`. **Holds no egress host**: it writes one body per route into a temporary folder, and each channel reads only its own route's files there.
- **Events:** `brief`, `s-report`, `scope-violation`, `channel-test` (`gh workflow run brief-notify.yml -f test=true`).
- **Modes:** `link-only` (one line: the date and a link), `summary` (a fixed template of integers, ISO dates, routine letters and fixed words, each parsed from a known place in `RUNNERS/routine_B.md` § The file; no string from the brief is copied in), `full` (today's whole-brief body, opt-in with `full_ack`). The issue title outside `full` is the template `Weekly brief — <date>` (`S report — <date>`), never the brief's own heading.
- **Fails closed:** a field that does not parse drops its line; a brief with no count line, an unknown mode, or a `notify.json` that holds a key outside the choices (a destination, say) gives `link-only`. A `notify.json` that is refused, or that routes the event to no usable channel (unknown channels or presets, entries with no `events`, no entry for the event), still posts the issue at `link-only`, its first line a warning saying so: never nothing. Nothing falls back to `full`.
- **Ceilings:** a route's mode is the lower of the operator's setting and the channel's `max_mode`; `full` also needs `full_ack`. The table in the script equals the channel manifests' `max_mode` (the matrix checks it).
- **The default:** with no `RUNNERS/notify.json`, the GitHub issue alone, at `summary`, for every event (`s-report` included).
- **No notifier targets another repository:** `--repo` must be the repository the workflow runs in (`GITHUB_REPOSITORY`), and every `gh` call in the workflows names `"$REPO"`, which is `${{ github.repository }}`.

The S report's shape is step 5b's (`scripts/run_s.py`, not built yet). The renderer reads the table whose header has a `status` column (PASS, FAIL, BORDERLINE, N/A·…) and counts `## NEEDS A HUMAN…` headings; `TESTS/fixtures/notify/s-report-canary.md` is that shape, with invented `EX-` names.

**Tests:** `python3 -B modules/output/notify-render/evals/notify_matrix.py` runs `design/notifiers.md` §7's matrix on the real `run:` blocks with a stub `gh` and a stub `curl`; `--mutants` applies each of `evals/mutants/*.json` to a copy and fails (exit 2) if any one passes: the renderer's `full-in-summary`, `free-text-field`, `fallback-full`, `title-from-brief`, `ceiling-ignored`, `scope-paths` and `empty-routes-silent`, and each channel's `wrong-host`, `secret-echo` and `ceiling-ignored`. `scripts/harness-selftest.sh` runs both; this module's proof reads those cases (`bash scripts/harness_case.sh notify_matrix.py`).
