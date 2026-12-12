#!/bin/sh
# Install RIFE for interp.py: the rife-ncnn-vulkan binary (MIT) and the one model it uses, checked
# against the files first installed on 2026-12-01. From Bird2Clip's own release, an 18 MB zip of just
# those (dev/release.sh makes it with --pack); where a release has none, from RIFE's own 416 MB one,
# which the fresh-account test waited on while the question had said 35 MB.
#   sh install_rife.sh              # into BIRD2CLIP_RIFE
#   sh install_rife.sh --pack ZIP   # the installed copy, checked, as the zip a release carries
set -eu
here=$(cd "$(dirname "$0")" && pwd)
. "$here/_get.sh"
DEST="${BIRD2CLIP_RIFE:-$HOME/.local/share/bird2clip/rife-ncnn-vulkan}"
OURS="${BIRD2CLIP_RELEASES:-https://github.com/luozm/bird2clip/releases/latest/download}/rife-ncnn-vulkan-20221029-macos-v4.6.zip"
NAME=rife-ncnn-vulkan-20221029-macos
THEIRS="https://github.com/nihui/rife-ncnn-vulkan/releases/download/20221029/$NAME.zip"

checked() {   # a folder holding the binary and the model, each file as first installed
  (cd "$1" && shasum -a 256 -c --quiet - <<'SUMS'
d11429c72f0cddfb170fd131ee9373dc5329a5729c4382c0acfd40092e5ed19a  rife-ncnn-vulkan
f334ed2260149ce0188a6dcf049844e8b0cdd912e01cbcfb63553157d2508958  rife-v4.6/flownet.bin
724569596bcd1e7b9fa50455c604777ebed99746d2ef40aa86e31b5725f1053c  rife-v4.6/flownet.param
SUMS
  ) || { echo "error: the RIFE files do not match the ones Bird2Clip was tried with; nothing was installed"; exit 1; }
}

TMP=$(mktemp -d "${TMPDIR:-/tmp}/bird2clip-rife.XXXXXX")
trap 'rm -rf "$TMP"' EXIT
if [ "${1:-}" = --pack ]; then
  checked "$DEST"
  mkdir "$TMP/rife-ncnn-vulkan" && cp -R "$DEST/rife-ncnn-vulkan" "$DEST/LICENSE" "$DEST/README.md" "$DEST/rife-v4.6" "$TMP/rife-ncnn-vulkan/"
  (cd "$TMP" && zip -qrX9 pack.zip rife-ncnn-vulkan) && mv "$TMP/pack.zip" "$2"
  echo "packed: $2"
  exit 0
fi
if get "$OURS" "$TMP/rife.zip"; then
  unzip -q "$TMP/rife.zip" -d "$TMP"
  got="$TMP/rife-ncnn-vulkan"
else
  get "$THEIRS" "$TMP/rife.zip" || { echo "error: could not download RIFE"; exit 1; }
  unzip -q "$TMP/rife.zip" "$NAME/rife-ncnn-vulkan" "$NAME/LICENSE" "$NAME/README.md" "$NAME/rife-v4.6/*" -d "$TMP"
  got="$TMP/$NAME"
fi
checked "$got"
mkdir -p "$DEST"
cp "$got/rife-ncnn-vulkan" "$got/LICENSE" "$got/README.md" "$DEST/"
cp -R "$got/rife-v4.6" "$DEST/"
echo "RIFE installed in $DEST"
