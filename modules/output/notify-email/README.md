# `output.notify-email`

Email over SMTP (`email-smtp`), a non-default channel shipped **off** (DESIGN.md §1.4, OQ 16a (b)). It is the step `email-smtp` of `.github/actions/notify-channels/action.yml`, run by `brief-notify.yml` and `routine-scope-guard.yml` after their issue.

- **Turn it on:** list `{"channel": "email-smtp", "mode": "summary", "events": ["brief"]}` in `RUNNERS/notify.json`; set the secrets `NOTIFY_SMTP_URL` (`smtps://<host>:465`), `NOTIFY_SMTP_USER`, `NOTIFY_SMTP_PASSWORD`, `NOTIFY_EMAIL_FROM`, `NOTIFY_EMAIL_TO` with `gh secret set <NAME>` (it prompts for the value), and the repository variable `NOTIFY_SMTP_HOST` to the SMTP host; send `gh workflow run brief-notify.yml --raw-field=test=true` and record the date it arrived under `verified`.
- **Reads nothing** from the repository: only the renderer's body for its route. **Sends only** to `smtps://` on the stated host; any other URL is refused.
- **Mode:** `summary` by default; `full` only with `full_ack` (mail leaves the repository's access control). That runners reach port 465 is `N/A·NOT SOURCED`: the channel test is its proof.
- **On a failure** it comments on the issue with the channel and curl's exit code, never the destination.
- **Tests:** `output.notify-render`'s matrix and its `wrong-host-email`, `secret-echo-email`, `ceiling-ignored-email` mutants.
