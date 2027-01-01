#!/bin/sh
# Session start: print a short reminder to orient on the Unisoul project.
# Opt-in (see enabled.sh). Prints local text only: no network, no Unisoul calls.
# Usage: session-start.sh claude|cursor

sh "$(dirname "$0")/enabled.sh" || exit 0

text='Unisoul reminder: if this session touches a Unisoul project, orient before you start. Read the Knowledge Hubs (aa__memory, action hubs), then the project, its open tasks and any open handoffs. The unisoul-collaboration skill has the steps. If no project is relevant, ignore this.'

# The text has no quotes or backslashes, so it is safe inside JSON as it is.
if [ "${1:-claude}" = "cursor" ]; then
  printf '{"additional_context":"%s"}\n' "$text"
else
  printf '%s\n' "$text"
fi
exit 0
