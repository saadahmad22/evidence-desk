#!/usr/bin/env bash
# PreToolUse guard for _SHARED.md §B12: a run never creates, arms or modifies any scheduled thing.
# Matched on: CronCreate, ScheduleWakeup, RemoteTrigger, mcp__scheduled-tasks__*, Bash, and Write/Edit/MultiEdit (a workflow
# file gaining a schedule; design/runtimes.md §3 A.6).
# Exit 2 = block (stderr is shown to the model). Exit 0 = allow.
IN="$(cat)"
tool="$(printf '%s' "$IN" | sed -n 's/.*"tool_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' | head -1)"
case "$tool" in
  CronCreate|ScheduleWakeup)
    echo "BLOCKED by .claude/hooks/no-schedule.sh — §B12: a run must not create or arm any reminder, wake-up or scheduled task. Write 'NEEDS A HUMAN BEFORE <date>' in your report instead. pending_prs is the only surfacing mechanism." >&2; exit 2;;
  RemoteTrigger)
    if printf '%s' "$IN" | grep -qE '"action"[[:space:]]*:[[:space:]]*"(create|update|run|create_webhook_trigger)"'; then
      echo "BLOCKED by .claude/hooks/no-schedule.sh — §B12: RemoteTrigger $(printf '%s' "$IN" | sed -n 's/.*"action"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p') is forbidden from inside a run. list/get/list_runs/get_run_log are allowed; creating, changing or firing routines is a human's job via the 'routines' skill." >&2; exit 2
    fi;;
  mcp__scheduled-tasks__create_scheduled_task|mcp__scheduled-tasks__update_scheduled_task|mcp__scheduled-tasks__run_scheduled_task)
    echo "BLOCKED by .claude/hooks/no-schedule.sh — §B12: scheduled-task creation/modification is forbidden." >&2; exit 2;;
  Bash)
    if printf '%s' "$IN" | grep -qE 'v1/code/(triggers|webhook-triggers)|scheduled[-_]tasks?.*(create|update|run)|crontab[[:space:]]+-|launchctl[[:space:]]+(load|bootstrap)|systemctl[[:space:]]+enable.*timer'; then
      echo "BLOCKED by .claude/hooks/no-schedule.sh — §B12: this command would create or modify a scheduled trigger. Not from a run." >&2; exit 2
    fi
    # Windows' scheduler and at(1), in command position only ("look at 5 files" in a commit message is not a schedule)
    if printf '%s' "$IN" | grep -qiE 'schtasks(\.exe)?[[:space:]]+/create|(^|[;&|(]|"command"[[:space:]]*:[[:space:]]*")[[:space:]]*at[[:space:]]+(now|noon|midnight|teatime|[0-9])'; then
      echo "BLOCKED by .claude/hooks/no-schedule.sh — §B12: schtasks /create or at(1) schedules a job. The schedule is the operator's own act: /routines --local prints the lines for them." >&2; exit 2
    fi
    # a run never starts a run (OQ 15e): the headless launcher is the operator's or the OS scheduler's to start. Only a command
    # that is nothing but its offline --selftest is allowed.
    if printf '%s' "$IN" | grep -qE 'run_headless\.py' && ! printf '%s' "$IN" | grep -qE '"command"[[:space:]]*:[[:space:]]*"[^";&|]*run_headless\.py[[:space:]]+--selftest[[:space:]]*"'; then
      echo "BLOCKED by .claude/hooks/no-schedule.sh — §B12: a session never starts a headless run (run_headless.py). Only its --selftest runs here." >&2; exit 2
    fi;;
  Write|Edit|MultiEdit)
    if printf '%s' "$IN" | grep -qE '"file_path"[[:space:]]*:[[:space:]]*"[^"]*\.github/workflows/[^"]*\.ya?ml"' \
       && printf '%s' "$IN" | grep -qE '"(content|new_string)"[[:space:]]*:[[:space:]]*"([^"\\]|\\.)*(\\n|[[:space:]]|")(schedule|cron)[[:space:]]*:'; then
      echo "BLOCKED by .claude/hooks/no-schedule.sh — §B12: this write gives a workflow a schedule: or cron: trigger. A workflow's schedule is the operator's to commit." >&2; exit 2
    fi;;
esac
exit 0
