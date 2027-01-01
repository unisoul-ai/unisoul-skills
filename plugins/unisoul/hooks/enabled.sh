#!/bin/sh
# Exits 0 when the person has turned the Unisoul hooks on, 1 otherwise.
# UNISOUL_HOOKS wins when it is set: 1 is on, anything else is off.
# When it is unset, the marker file ~/.unisoul/hooks-enabled turns them on.

if [ -n "${UNISOUL_HOOKS:-}" ]; then
  [ "$UNISOUL_HOOKS" = "1" ]
  exit
fi
[ -n "${HOME:-}" ] && [ -f "$HOME/.unisoul/hooks-enabled" ]
