#!/bin/sh
# The update every installed copy of the last release will run, tried before a release goes out:
# that release's own setup.sh, as released, in a made-up home folder, offered the new bundle and
# taking it. So an update needs no test by hand (LAUNCH.md).
#
#   sh dev/upgrade.sh LAST BUNDLE LATEST   # LAST: the last release's tag; BUNDLE, LATEST: what release.sh made
#
# Exits 1, saying why, when a copy of LAST does not offer the new version or cannot take it; says
# so and exits 0 when LAST cannot update itself (releases before v0.5.0).
set -u
last=$1 bundle=$2 latest=$3
new=$(sed -n 1p "$latest")
git show "$last:scripts/setup.sh" 2>/dev/null | grep -q -- '--update --yes' \
  || { echo "upgrade: $last cannot update itself; not tried"; exit 0; }
up=$(mktemp -d "${TMPDIR:-/tmp}/bird2clip-upgrade.XXXXXX")
trap 'rm -rf "$up"' EXIT
skill="$up/home/.claude/skills/bird2clip"
mkdir -p "$skill" "$up/release" "$up/home/.local/share/bird2clip"
git archive --format=tar "$last" | tar -x -C "$skill"
echo '{"names": "en+zh"}' > "$up/home/.local/share/bird2clip/settings.json"
cp "$bundle" "$up/release/bird2clip.tar.gz" && cp "$latest" "$up/release/latest.txt" || exit 1
run() { env -i HOME="$up/home" PATH="$PATH" TMPDIR="${TMPDIR:-/tmp}" BIRD2CLIP_RELEASES="file://$up/release" \
          sh "$skill/scripts/setup.sh" "$@"; }
said=$(run --update)
echo "$said" | grep -q "^update: .* -> $new" || { echo "$said"; echo "error: an installed $last does not offer $new"; exit 1; }
said=$(run --update --yes)
[ "$(cat "$skill/VERSION")" = "$new" ] && echo "$said" | grep -q "^updated: .* -> $new" \
  && [ "$(cat "$up/home/.local/share/bird2clip/settings.json")" = '{"names": "en+zh"}' ] \
  || { echo "$said"; echo "error: an installed $last could not update to $new"; exit 1; }
echo "upgrade: an installed $last offers $new, takes it, and keeps the user's settings"
