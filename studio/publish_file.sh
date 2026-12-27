#!/bin/bash
# usage: publish_file.sh SLUG  -> puts the finished video on the "media" branch (one video at a time) and prints its public URL
set -euo pipefail
R="$(cd "$(dirname "$0")/.." && pwd)"; F="${CACHE:-$HOME/.studio}/work/$1/final.mp4"; T="$(mktemp -d)"
O="$(git -C "$R" remote get-url origin)"; N="$1-$(date +%Y%m%d%H%M).mp4"
cd "$T"; git init -q -b media; cp "$F" "$N"; git add "$N"; git -c user.name=studio -c user.email=studio@users.noreply.github.com commit -qm "$N"
git push -q -f "$O" media:media 2>&1 | grep -vi "large\|lfs" >&2 || true
U="https://raw.githubusercontent.com/$(echo "$O" | sed -E 's#(https://[^/]+/)##; s#\.git$##')/media/$N"
L="$(curl -sIL "$U" | tr -d '\r' | awk 'tolower($1)=="content-length:"{v=$2} END{print v}')"
[ "$L" = "$(stat -c %s "$F")" ] || { echo "PUBLIC FILE CHECK FAILED ($L)"; exit 1; }
rm -rf "$T"; echo "$U"
