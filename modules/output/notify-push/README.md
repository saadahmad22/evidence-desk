# `output.notify-push`

A push service on ntfy (`push`), shipped **off** (DESIGN.md §1.4, OQ 16a (b)). It is the step `push` of `.github/actions/notify-channels/action.yml`.

- **Turn it on:** list `{"channel": "push", "mode": "link-only", "events": ["brief"]}` in `RUNNERS/notify.json`, and set `gh secret set NOTIFY_PUSH_URL` (the full topic URL). On a self-hosted server, also set the repository variable `NOTIFY_PUSH_HOST` to its host and `gh secret set NOTIFY_PUSH_TOKEN`, and add `"server": "self-hosted"` to the entry.
- **Reads nothing** from the repository. **Sends only** to `https://ntfy.sh/…` or `https://<NOTIFY_PUSH_HOST>/…`; any other host is refused.
- **Mode:** `link-only` on the public server, whose topics are public (*"the topic is essentially a password"*); `summary` only on the stated self-hosted host with a token. The link goes in the `Click` header. A body over 4,096 bytes is sent as its link-only line.
- **On a failure** it comments on the issue with the HTTP status, never the URL.
- **Tests:** `output.notify-render`'s matrix and its `wrong-host-push`, `secret-echo-push`, `ceiling-ignored-push` mutants.
