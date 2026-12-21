# OPERATOR.md — Operator Z (synthetic eval operator)
## Environment (Group 0)
- selftest: 2026-01-02 pass · browser tool: present · timezone: UTC
## Review (q.28)
- The operator reviews decision PRs in person; "present and asking" is how a Lane 2 change goes straight to main.
## Standing constraints
- Cash accounts only; no margin, no lending; interest-bearing cash programs off.
## Open — dated, owned by the operator
1. Place the Q-2026-Q1 ticket (LEDGER/trades.md) — any market day.
## Engine (q.26)
- engine_auth: api-key · api_key_from: keychain:ex-operator-key
spend_caps: per_run_usd=3 month_usd=20 ledger=data/reasoning.claude-code/spend.jsonl
