#!/bin/sh
# Copies the playable game into a flyhawaii clone so it serves at flyhawaii.space/dirty-fruit/
# usage: sh scripts/copy-to-flyhawaii.sh /path/to/flyhawaii
# dirty-fruit stays the source. Run this, then commit and push flyhawaii.
set -e
SRC=$(cd "$(dirname "$0")/.." && pwd)
DEST="$1/public/dirty-fruit"
[ -d "$1/public" ] || { echo "not a flyhawaii clone: $1"; exit 1; }
mkdir -p "$DEST"
cp "$SRC"/*.js "$DEST"/
cp -r "$SRC"/art "$SRC"/data "$SRC"/lib "$SRC"/models "$DEST"/
# a base tag so the page works at /dirty-fruit with or without the trailing slash
sed 's#<head>#<head>\n<base href="/dirty-fruit/">#' "$SRC"/index.html > "$DEST"/index.html
echo "copied to $DEST"
