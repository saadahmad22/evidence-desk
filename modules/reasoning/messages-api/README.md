# `reasoning.messages-api` (`experimental`)

A runner on the Messages API directly, with no Claude Code: each refusal a Claude hook makes on R2 is made by its own code.

Kind `engine` (§2.2), the second module of that kind; central builds it without graduation, by `engine`'s
`central_exception` entry (OQ 15b (a); [design/runtimes.md §5](../../../design/runtimes.md)). What a fork sets up, what a run
does and what it refuses: [`CONTRACT.md`](CONTRACT.md). Proof: `python3 -B modules/reasoning/messages-api/src/runner.py
--selftest`, the conformance kit on a recorded, mocked API (zero model tokens).
