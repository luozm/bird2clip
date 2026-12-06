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
exec "$uv" run -q "$here/$script" "$@"
