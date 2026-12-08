#!/bin/sh
# Run one of Bird2Clip's scripts with uv: the one setup.sh put in Bird2Clip's tools folder, or
# one already on the PATH. Every command the skill shows goes through here, so it works in the
# conversation that just installed uv, and the skill's own permission covers it.
#
#   sh run.sh make.py SRC --flying -o OUT/1-landing.mp4 --work WORK/1
#
# uv runs the scripts on Bird2Clip's own Python (tools.txt) and nothing else. Without Apple's
# developer tools, macOS's python3, install_name_tool and compilers are stubs that pop up their
# installer, and uv would run them: looking for a Python, installing one, building a package from
# source. So it is given ours, may not download another, may not build, and keeps its downloads
# in Bird2Clip's folder, which setup.sh --uninstall removes whole. The scripts it starts inherit this.
here=$(cd "$(dirname "$0")" && pwd)
share="${BIRD2CLIP_MODELS:-$HOME/.local/share/bird2clip}"
uv="$share/bin/uv"
[ -x "$uv" ] || uv=$(command -v uv) || { echo "error: uv is missing: run sh $here/setup.sh"; exit 1; }
[ $# -ge 1 ] || { echo "usage: sh run.sh SCRIPT.py ARGS ..."; exit 2; }
export UV_CACHE_DIR="$share/uv-cache" UV_NO_BUILD=1
if [ -x "$share/bin/python" ]; then
  export UV_PYTHON="$share/bin/python" UV_PYTHON_DOWNLOADS=never
elif [ "$(uname)" = Darwin ]; then
  echo "error: Bird2Clip's Python is missing: run sh $here/setup.sh"; exit 1
fi
script=$1
shift
# A plain `uv run` makes the script's environment anew every time, under any run of the same
# script still going: two checks at once, or a check while the page makes a clip, and the first
# one's next step finds no Python (TRIALS.md). So each script's environment is made once, again
# only when its packages change (its header's checksum, kept per script path), and reused as it
# is (UV_NO_SYNC, which the scripts it starts inherit). The scripts start each other through here.
sum=$(sed -n '/^# \/\/\/ script$/,/^# \/\/\/$/p' "$here/$script" | shasum | cut -c1-16)
stamp="$share/synced/$(printf '%s' "$here/$script" | shasum | cut -c1-16)"
# a script with no packages (no header) has no environment of its own to make
if grep -q '^# /// script$' "$here/$script" && [ "$(cat "$stamp" 2>/dev/null)" != "$sum" ]; then
  mkdir -p "$share/synced"
  n=0
  until mkdir "$stamp.lock" 2>/dev/null; do    # one at a time: a second waits, then finds it made
    n=$((n + 1)); [ $n -lt 600 ] || rm -rf "$stamp.lock"; sleep 0.2
  done
  if [ "$(cat "$stamp" 2>/dev/null)" != "$sum" ]; then
    "$uv" sync -q --script "$here/$script" && printf '%s' "$sum" > "$stamp"
  fi
  rmdir "$stamp.lock"
fi
export UV_NO_SYNC=1
exec "$uv" run -q "$here/$script" "$@"
