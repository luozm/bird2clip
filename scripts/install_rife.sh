#!/bin/sh
# Install RIFE for interp.py: the rife-ncnn-vulkan binary (MIT) and the one model it uses,
# checked against the files first installed on 2026-12-01. About 35 MB kept, from a 437 MB download.
set -eu
DEST="${BIRD_CLIP_RIFE:-$HOME/.local/share/bird-clip/rife-ncnn-vulkan}"
NAME=rife-ncnn-vulkan-20221029-macos
URL="https://github.com/nihui/rife-ncnn-vulkan/releases/download/20221029/$NAME.zip"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
curl -fsSL -o "$TMP/rife.zip" "$URL"
unzip -q "$TMP/rife.zip" "$NAME/rife-ncnn-vulkan" "$NAME/LICENSE" "$NAME/README.md" "$NAME/rife-v4.6/*" -d "$TMP"
cd "$TMP/$NAME"
shasum -a 256 -c - <<'SUMS'
d11429c72f0cddfb170fd131ee9373dc5329a5729c4382c0acfd40092e5ed19a  rife-ncnn-vulkan
f334ed2260149ce0188a6dcf049844e8b0cdd912e01cbcfb63553157d2508958  rife-v4.6/flownet.bin
724569596bcd1e7b9fa50455c604777ebed99746d2ef40aa86e31b5725f1053c  rife-v4.6/flownet.param
SUMS
mkdir -p "$DEST"
cp rife-ncnn-vulkan LICENSE README.md "$DEST/"
cp -R rife-v4.6 "$DEST/"
echo "RIFE installed in $DEST"
