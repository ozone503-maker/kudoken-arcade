#!/usr/bin/env bash
# Copies Big Island Cliff Jumping out of a fish-hawaii checkout (its cliff/ folder) into this repo,
# so the game runs at the top level of jumphawaii.space ( / and /how-to-play/ ).
# Usage: tools/sync-from-fish-hawaii.sh /path/to/fish-hawaii   (run from the jump-hawaii repo root)
# Rerun it any time the game changes in fish-hawaii; it overwrites the copied files and redoes the path fixes.
set -euo pipefail
SRC="${1:?give the path to a fish-hawaii checkout}"
DST="$(pwd)"
[ -f "$SRC/cliff/game.js" ] || { echo "no cliff/game.js in $SRC"; exit 1; }
[ -f "$DST/tools/sync-from-fish-hawaii.sh" ] || { echo "run from the jump-hawaii repo root"; exit 1; }

# 1. the game itself: everything under cliff/ goes to the top level
cp -a "$SRC/cliff/." "$DST/"

# 2. voice clips the game plays from fish-hawaii's shared voice/ folder (only the ones game.js names)
mkdir -p "$DST/voice"
for f in "$SRC"/voice/*.mp3; do
  id="$(basename "$f" .mp3)"
  if grep -qE "['\"\`]$id['\"\`]" "$DST/game.js"; then cp -p "$f" "$DST/voice/"; fi
done

# 3. bot briefs and audits that are about the cliff game
mkdir -p "$DST/grok" "$DST/muse" "$DST/docs/audits"
for f in "$SRC"/grok/*cliff*.md; do [ -e "$f" ] && cp -p "$f" "$DST/grok/"; done
for f in "$SRC"/muse/*cliff*.md; do [ -e "$f" ] && cp -p "$f" "$DST/muse/"; done
[ -f "$SRC/christmas-audit/README.md" ] && cp -p "$SRC/christmas-audit/README.md" "$DST/docs/audits/fri morning cliff christmas audit.md"
[ -f "$SRC/README-CHRISTMAS-AUDIT.md" ] && cp -p "$SRC/README-CHRISTMAS-AUDIT.md" "$DST/docs/audits/thu night cliff christmas audit notes.md"
[ -f "$SRC/docs/audits/christmas-audit.md" ] && cp -p "$SRC/docs/audits/christmas-audit.md" "$DST/docs/audits/fri cliff christmas audit summary.md"

# 4. path fixes: /cliff/... becomes /..., fishhawaii.space/cliff becomes jumphawaii.space
fix() {
  sed -i -E \
    -e "s#https?://(www\.)?fishhawaii\.space/cliff/?#https://jumphawaii.space#g" \
    -e "s#fishhawaii\.space/cliff#jumphawaii.space#g" \
    -e "s#^const ROOT = location\.pathname\.replace\([^;]*;#const ROOT = '/';#" \
    -e "s#read by /cliff\.#read by the game.#g" \
    -e "s#/cliff/#/#g" \
    -e "s#([\"'\`(])/cliff\?#\1/?#g" \
    -e "s#([\"'\`(])/cliff([\"'\`)])#\1/\2#g" \
    -e "s#ROOT \+ ([\"'\`])cliff/#ROOT + \1#g" \
    -e 's#\$\{ROOT\}cliff/#${ROOT}#g' \
    -e 's#([ (])cliff/(art|models|broll|how-to-play)/#\1\2/#g' \
    -e "s#([\"'\`])cliff/(models|art|broll|how-to-play|voice|jumps\.json)#\1\2#g" \
    "$1"
}
for f in index.html game.js jumps.json how-to-play/index.html README.md TODO.md "grok/"*cliff*.md "muse/"*cliff*.md docs/audits/*.md; do
  [ -f "$DST/$f" ] && fix "$DST/$f"
done
[ -f "$DST/art/snaps/list.json" ] && fix "$DST/art/snaps/list.json"

# 4b. docs that describe where the game lives
sed -i -E \
  -e '1,6s#^`/` on fishhawaii\.space, its own page, not linked from the fishing games\.#Lives at jumphawaii.space, repo ozone503-maker/jump-hawaii (moved out of the fish-hawaii repo, Dec 26, 2026).#' \
  -e 's#^Live at jumphawaii\.space \(repo ozone503-maker/fish-hawaii, folder cliff/\)\.#Home: jumphawaii.space (repo ozone503-maker/jump-hawaii, top level).#' \
  -e 's#(the )?fish-hawaii repo, folder cliff/broll/#the jump-hawaii repo, folder broll/#g' \
  -e 's#to the fish-hawaii repo, folder cliff/#to the jump-hawaii repo, top level #g' \
  "$DST/README.md" "$DST/TODO.md" "$DST"/grok/*cliff*.md "$DST"/muse/*cliff*.md

# 5. anything still pointing at the old address gets listed so it can be checked by hand
echo "Left to check by hand (code files only):"
grep -nE "(/cliff\b|[^a-z]cliff/)" "$DST/index.html" "$DST/game.js" "$DST/jumps.json" "$DST/how-to-play/index.html" || echo "  nothing"
