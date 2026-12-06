#!/bin/sh
# Run one of Bird2Clip's scripts with uv: the one setup.sh put in Bird2Clip's tools folder, or
# one already on the PATH. Every command the skill shows goes through here, so it works in the
# conversation that just installed uv, and the skill's own permission covers it.
#
#   sh run.sh make.py SRC --flying -o OUT/1-landing.mp4 --work WORK/1
here=$(cd "$(dirname "$0")" && pwd)
uv="${BIRD2CLIP_MODELS:-$HOME/.local/share/bird2clip}/bin/uv"
[ -x "$uv" ] || uv=$(command -v uv) || { echo "error: uv is missing: run sh $here/setup.sh"; exit 1; }
[ $# -ge 1 ] || { echo "usage: sh run.sh SCRIPT.py ARGS ..."; exit 2; }
script=$1
shift
exec "$uv" run -q "$here/$script" "$@"
