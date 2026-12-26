# === SIGNALS REGISTER === W-only
**Written by `W` runs only. Read by `W0` only. No other letter touches this file.**

Rules:
- **Grade each issuance once.** A graded issuance is retired; re-affirming a signal is a **new issuance** with a
  new `issued` date and a `prior_issuance` record.
- **Never reset `issued` on an ungraded re-affirmation.** `price` may be refreshed; `issued` may not.
- `basis: compliance` signals are **excluded from price grading by rule**.

```yaml
live: []

retired: []

running_hit_rate: "0/0"
```
