#!/bin/sh
# What this Mac already has for Bird2Clip, and what is missing (references/setup.md says how to
# install each). Reads only; installs nothing. Plain sh, not python3: on a Mac without Apple's
# developer tools, python3 would pop up an installer before the user knows why.
#
#   sh setupcheck.sh

SHARE="${BIRD2CLIP_MODELS:-$HOME/.local/share/bird2clip}"
ORIG="$PATH"; PATH="$PATH:/opt/homebrew/bin"
ready=""; missing=""
ok() { ready="$ready${ready:+, }$1"; }
no() { missing="$missing${missing:+; }$1"; }

if command -v brew >/dev/null 2>&1; then
  case ":$ORIG:" in
    *:/opt/homebrew/bin:*) ok "Homebrew" ;;
    *) ok "Homebrew (not on the PATH yet: add its shellenv to ~/.zprofile, setup.md)" ;;
  esac
else
  no "Homebrew (the user installs it, talk.md Setup)"
fi
for t in ffmpeg exiftool uv; do
  if command -v $t >/dev/null 2>&1; then ok $t; else no "$t (brew install)"; fi
done
py=$(command -v python3)
if [ -x /opt/homebrew/bin/python3 ]; then py=/opt/homebrew/bin/python3; fi
if [ "$py" = /usr/bin/python3 ] && ! xcode-select -p >/dev/null 2>&1; then
  no "Python 3.10+ (brew install python)"
elif [ -n "$py" ] && "$py" -c 'import sys; sys.exit(sys.version_info < (3, 10))' 2>/dev/null; then
  ok "Python $("$py" -c 'import platform; print(platform.python_version())')"
else
  no "Python 3.10+ (brew install python)"
fi
[ -f "$SHARE/yolo11l-seg.pt" ] && ok "bird detector model" || no "bird detector model (uv run scripts/detect.py -h, in the background)"
[ -x "$SHARE/rife-ncnn-vulkan/rife-ncnn-vulkan" ] && ok "RIFE" || no "RIFE (sh scripts/install_rife.sh: slow motion, 30 fps, missed frames)"
[ -d "/Applications/Adobe DNG Converter.app" ] && ok "Adobe DNG Converter" \
  || no "Adobe DNG Converter (only to develop Sony A7 V or Nikon Z50 II RAWs: the user installs it, talk.md Setup)"
[ "$(uname -m)" = arm64 ] || no "an Apple Silicon Mac (untested on Intel)"

here=$(cd "$(dirname "$0")/.." && pwd)
version=$(cat "$here/VERSION" 2>/dev/null || true)
case "$version" in
  ''|'$Format'*) version=$(git -C "$here" describe --tags 2>/dev/null || echo "unknown") ;;
esac
echo "version: $version"
echo "ready: $ready"
echo "missing: ${missing:-nothing}"
if grep -q 'skills/bird2clip/scripts/' "$HOME/.claude/settings.json" 2>/dev/null; then
  echo "fewer questions: on"
else
  echo "fewer questions: not set (ask once, talk.md The first time; setup.md)"
fi
