# `output.notify-chat`

A chat webhook (`chat-webhook`) with one preset per platform, `slack` and `discord`, both shipped **off** (DESIGN.md §1.4, OQ 16a (b), 16f (a)). It is the step `chat-webhook` of `.github/actions/notify-channels/action.yml`.

- **Turn one on:** list `{"channel": "chat-webhook", "preset": "slack", "mode": "link-only", "events": ["brief"]}` in `RUNNERS/notify.json`, and set its secret with `gh secret set NOTIFY_SLACK_WEBHOOK_URL` (or `NOTIFY_DISCORD_WEBHOOK_URL`). The URL is itself the credential.
- **Reads nothing** from the repository. **Sends only** to `https://hooks.slack.com/…` (slack) or `https://discord.com/…` (discord); any other host is refused.
- **Mode:** `link-only` by default, `summary` at most: a chat channel is often shared. A body over 2,000 bytes (Discord's cap) is sent as its link-only line. Slack gets `{"text": …}`; Discord gets `{"content": …, "allowed_mentions": {"parse": []}}`.
- **On a failure** it comments on the issue with the preset and the HTTP status, never the URL.
- **Tests:** `output.notify-render`'s matrix and its `wrong-host-chat`, `secret-echo-chat`, `ceiling-ignored-chat` mutants.
