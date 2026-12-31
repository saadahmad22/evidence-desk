# === SIGNALS REGISTER === W-only
**Written by `W` runs only. Read by `W0` only. No other letter touches this file.**

Why this file exists: `last_run.md` is the shared compounding file and *every* letter overwrites it — but only
`W` carries signals. In the reference system, on one day `M` overwrote the file and `Q` appended, and the six
live signals vanished from `main`. The next `W` recovered them from git history and graded off those; a less
careful run would have graded nothing for a seventh week and blamed the cadence. **Signals now live here, where
nothing but `W` can reach them.** Same failure, same fix, for every kind of standing state: **one file, one
owner.**

Rules:
- **Grade each issuance once.** A graded issuance is retired; re-affirming a signal is a **new issuance** with a
  new `issued` date and a `prior_issuance` record.
- **Never reset `issued` on an ungraded re-affirmation.** `price` may be refreshed; `issued` may not. Otherwise
  a `HOLD` re-affirmed weekly never reaches its horizon and is never graded.
- `basis: compliance` signals are **excluded from price grading by rule** — a compliance sell is right at any
  price, so the tape cannot grade it.

```yaml
live: []

retired: []

running_hit_rate: "0/0"
```
