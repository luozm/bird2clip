#!/bin/sh
# Release: tag this commit, move the release branch, which users install, to it, and publish the
# notes for users on GitHub's Releases page (English, then Chinese, as earlier releases read).
#
#   sh dev/release.sh v0.2.1 NOTES.md
#
# Refuses unless: on main with nothing uncommitted; main pushed, so CI ran on this commit, and CI
# passed; when what users install (scripts, vendor, SKILL.md, references) changed since the last
# release, TRIALS.md gained a run in or after the last commit that changed it; release moves forward
# only; the whole self-test passes here, nothing skipped. Then republishes the guide page.
# The number is chosen now (CLAUDE.md, A release).
set -eu
v=${1:-}
notes=${2:-}
echo "$v" | grep -Eq '^v[0-9]+\.[0-9]+\.[0-9]+$' || { echo "error: give a version and the notes, like: sh dev/release.sh v0.2.1 NOTES.md"; exit 1; }
[ -s "$notes" ] || { echo "error: give the notes for users, a file in English then Chinese: sh dev/release.sh $v NOTES.md"; exit 1; }
cd "$(git rev-parse --show-toplevel)"
[ "$(git branch --show-current)" = main ] || { echo "error: release from main"; exit 1; }
[ -z "$(git status --porcelain)" ] || { echo "error: commit or put away the changes first"; exit 1; }
git fetch -q --tags origin
sha=$(git rev-parse HEAD)
[ "$sha" = "$(git rev-parse origin/main)" ] || { echo "error: push main first, so CI runs on this commit"; exit 1; }
! git rev-parse -q --verify "refs/tags/$v" >/dev/null || { echo "error: $v exists"; exit 1; }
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
! echo "$test" | grep -q '^SKIP' || { echo "$test" | grep '^SKIP'; echo "error: the self-test must run whole for a release (install the bird detector here)"; exit 1; }
if git rev-parse -q --verify origin/release >/dev/null; then
  git merge-base --is-ancestor origin/release HEAD || { echo "error: release has commits main lacks"; exit 1; }
fi
git tag -a "$v" -m "$v"
git push -q origin "$v"
git push -q origin "$sha:refs/heads/release"
gh release create "$v" --title "Bird2Clip ${v#v}" --notes-file "$notes" --latest
gh workflow run pages.yml --ref main
echo "released $v ($sha): installs and updates now get it; Releases shows it as Latest; the guide page is being republished"
