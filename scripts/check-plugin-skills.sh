#!/bin/sh
# The plugin ships copies of some skills. skills/ is the source of truth.
#   scripts/check-plugin-skills.sh          fail if a copy differs from skills/
#   scripts/check-plugin-skills.sh --write  refresh the copies from skills/
# It also generates or checks plugins/unisoul-lite from plugins/unisoul (requires python3).
set -eu

cd "$(dirname "$0")/.."
bundled="unisoul unisoul-knowledge unisoul-collaboration unisoul-standup"
target="plugins/unisoul/skills"

case "${1:-}" in
  --write)
    mkdir -p "$target"
    for name in $bundled; do
      rm -rf "${target:?}/$name"
      cp -R "skills/$name" "$target/$name"
    done
    python3 scripts/sync-plugin-lite.py --write
    ;;
  '') ;;
  *)
    echo "Usage: $0 [--write]" >&2
    exit 2
    ;;
esac

failed=0
for name in $bundled; do
  diff -r "skills/$name" "$target/$name" || failed=1
done
for path in "$target"/*; do
  case " $bundled " in
    *" ${path##*/} "*) ;;
    *)
      echo "Not a bundled skill: $path" >&2
      failed=1
      ;;
  esac
done

if [ "$failed" -ne 0 ]; then
  echo "Plugin skills differ from skills/. Edit skills/, then run: scripts/check-plugin-skills.sh --write" >&2
  exit 1
fi
echo "Plugin skills match skills/."
python3 scripts/sync-plugin-lite.py
