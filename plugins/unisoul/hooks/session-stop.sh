#!/bin/sh
# Session stop: once per session, remind the Agent to save decisions or write a
# handoff. Opt-in (see enabled.sh). Prints local text only: no network, no
# Unisoul calls. Always exits 0. When in doubt it stays silent.
# Usage: session-stop.sh claude|cursor

sh "$(dirname "$0")/enabled.sh" || exit 0
[ -n "${HOME:-}" ] || exit 0

# One JSON field per line. A quoted field name inside a message is escaped in
# JSON (\"name\"), so it cannot match the patterns below.
fields=$(tr ',' '\n')

# First value of a top-level string field.
field() {
  printf '%s\n' "$fields" |
    sed -n 's/.*"'"$1"'"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' |
    head -n 1
}

# This stop comes from a hook continuation (Claude Code), so do not loop.
if printf '%s\n' "$fields" |
  grep -q '"stop_hook_active"[[:space:]]*:[[:space:]]*true'; then
  exit 0
fi

# The same for Cursor: loop_count is above 0 after an automatic follow-up.
if printf '%s\n' "$fields" |
  grep -q '"loop_count"[[:space:]]*:[[:space:]]*[1-9]'; then
  exit 0
fi

if [ "${1:-claude}" = "cursor" ]; then
  # Do not follow up on a turn the person stopped or that failed.
  status=$(field status)
  [ -z "$status" ] || [ "$status" = "completed" ] || exit 0
  session=$(field conversation_id)
else
  session=$(field session_id)
fi

# The id becomes a folder name, so accept only plain characters.
case "$session" in
  '' | *[!A-Za-z0-9_-]*) exit 0 ;;
esac

# mkdir succeeds once per session, even if two stops run together.
state="$HOME/.unisoul/hooks-state"
umask 077
mkdir -p "$state" 2>/dev/null || exit 0
mkdir "$state/$session" 2>/dev/null || exit 0
find "$state" -type d ! -name hooks-state -mtime +30 -exec rmdir {} + 2>/dev/null

text='Unisoul reminder, shown once per session: if this session made lasting decisions on a Unisoul project, save them there. If you are leaving work unfinished, update the task and write a handoff. The unisoul-collaboration skill has the steps. If neither applies, or the work is still going on, do nothing now and do not mention this reminder.'

# The text has no quotes or backslashes, so it is safe inside JSON as it is.
if [ "${1:-claude}" = "cursor" ]; then
  printf '{"followup_message":"%s"}\n' "$text"
else
  printf '{"hookSpecificOutput":{"hookEventName":"Stop","additionalContext":"%s"}}\n' "$text"
fi
exit 0
