# RUN W 2026-01-16 (fixture)

| Instrument | Revenue Q4 | Debt ÷ assets |
|---|---|---|
| EX-AAA | $412.6M ⟨E1⟩ | 7.3% ⟨CALC: E2 88.0 ÷ E2 1,204.5⟩ |
| EX-BBB | N/A·NOTFOUND | N/A·NOTFOUND |

## Evidence log
[E1] tool=fetch module=reasoning.claude-code@0.1.0 kind=article access=public url=https://ir.example.com/aaa/q4 quote="Fourth-quarter revenue was $412.6 million, up 7% from a year earlier." as_of=2026-01-16
[E2] tool=fetch module=reasoning.claude-code@0.1.0 kind=article access=public url=https://ir.example.com/aaa/q4 quote="Total debt at quarter end stood at $88.0 million against total assets of $1,204.5 million." as_of=2026-01-16
