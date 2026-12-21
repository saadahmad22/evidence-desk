# `output.brief-notify`

Posts each new brief (`DIGEST/20*.md`) and each new S report (`TESTS/RUN_S-<date>.md`, never its `-read` file) as an issue in the fork's own repository (`brief-notify.yml`).

A wrap: this manifest stands for `.github/workflows/brief-notify.yml` (DESIGN.md §8.3 step 2). Kind `digest` (§2.2). Since step 10 the issue's body is `output.notify-render`'s, at the mode `RUNNERS/notify.json` sets: `summary` with no file, never the whole brief unless the operator chose `full` and acknowledged it (`full_ack`). Proof: `bash scripts/harness_case.sh brief-notify.yml`.
