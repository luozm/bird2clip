#!/bin/sh
# Release: tag main, publish the release on GitHub with its notes, the install bundle, which the
# install line fetches as "the latest release", latest.txt (its version and title), which an
# installed copy reads to offer the update, and RIFE's binary and model, which setup fetches from the
# latest release (scripts/install_rife.sh); then republish the guide page from the tag.
#
#   sh dev/release.sh v0.2.1
#
# First commit and push the release commit: in CHANGELOG.md, Unreleased moved under
# "## v0.2.1 · YYYY-MM-DD" with its two summary lines (CLAUDE.md, A release).
# Refuses unless: on main with nothing uncommitted; main pushed and CI passed on it; CHANGELOG.md
# ready for this version; when what users install (scripts, vendor, SKILL.md, references) changed
# since the last release, TRIALS.md gained a run in or after the last commit that changed it; the
# whole self-test passes here, nothing skipped; an installed copy of the last release offers this
# one and takes it (dev/upgrade.sh).
set -eu
v=${1:-}
echo "$v" | grep -Eq '^v[0-9]+\.[0-9]+\.[0-9]+$' || { echo "error: give a version, like: sh dev/release.sh v0.2.1"; exit 1; }
cd "$(git rev-parse --show-toplevel)"
[ "$(git branch --show-current)" = main ] || { echo "error: release from main"; exit 1; }
[ -z "$(git status --porcelain)" ] || { echo "error: commit or put away the changes first"; exit 1; }
git fetch -q --tags origin
sha=$(git rev-parse HEAD)
[ "$sha" = "$(git rev-parse origin/main)" ] || { echo "error: push main first, so CI runs on this commit"; exit 1; }
! git rev-parse -q --verify "refs/tags/$v" >/dev/null || { echo "error: $v exists"; exit 1; }
python3 dev/changelog.py ready "$v"
python3 dev/names.py --check || exit 1
ci=$(gh api "repos/{owner}/{repo}/commits/$sha/check-runs" --jq '[.check_runs[] | select(.name == "check") | .conclusion]
  | if length == 0 then "not run" elif all(. == "success") then "passed" else "not passed (" + (map(tostring) | join(", ")) + ")" end')
[ "$ci" = passed ] || { echo "error: CI on this commit: $ci; see the Actions tab"; exit 1; }
last=$(git describe --tags --abbrev=0 --match 'v*' 2>/dev/null || true)
code=$(git log -1 --format=%H ${last:+"$last"..}HEAD -- scripts vendor SKILL.md references)
if [ -n "$code" ]; then
  trial=$(git log -1 --format=%H "$code"^..HEAD -- dev/TRIALS.md)
  [ -n "$trial" ] && git merge-base --is-ancestor "$code" "$trial" \
    || { echo "error: what users install changed in ${code%"${code#???????}"} with no run logged since: try it on real material and log it in dev/TRIALS.md"; exit 1; }
fi
test=$(uv run -q scripts/selftest.py 2>&1) || { echo "$test"; echo "error: the self-test failed"; exit 1; }
! echo "$test" | grep -q '^SKIP' || { echo "$test" | grep '^SKIP'; echo "error: the self-test must run whole for a release (install the bird detector and WebKit here: scripts/selftest.py says how)"; exit 1; }

tmp=$(mktemp -d "${TMPDIR:-/tmp}/bird2clip-release.XXXXXX")
trap 'rm -rf "$tmp"' EXIT
python3 dev/changelog.py notes "$v" > "$tmp/notes.md"
python3 dev/changelog.py latest "$v" > "$tmp/latest.txt"
git tag -a "$v" -m "$v"
git archive --format=tar.gz --prefix=bird2clip/ -o "$tmp/bird2clip.tar.gz" "$v"
sh scripts/install_rife.sh --pack "$tmp/rife-ncnn-vulkan-20221029-macos-v4.6.zip" >/dev/null || { git tag -d "$v"; exit 1; }
[ "$(tar -xzOf "$tmp/bird2clip.tar.gz" bird2clip/VERSION)" = "$v" ] || { git tag -d "$v"; echo "error: the bundle's VERSION is not $v"; exit 1; }
[ -z "$last" ] || sh dev/upgrade.sh "$last" "$tmp/bird2clip.tar.gz" "$tmp/latest.txt" || { git tag -d "$v"; exit 1; }
git push -q origin "$v"
gh release create "$v" --title "Bird2Clip ${v#v}" --notes-file "$tmp/notes.md" --latest "$tmp/bird2clip.tar.gz" "$tmp/latest.txt" \
  "$tmp/rife-ncnn-vulkan-20221029-macos-v4.6.zip"
gh workflow run pages.yml --ref main -f tag="$v"
echo "released $v ($sha): the install line now gets it; Releases shows it as Latest; the guide page is being republished"
