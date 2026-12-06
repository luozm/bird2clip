#!/bin/sh
# Bird2Clip's setup: what this Mac has, and what Bird2Clip installs into its own folder. Nothing
# here needs a password, Homebrew or Apple's developer tools.
#
#   sh setup.sh              # checks only, and prints the plan
#   sh setup.sh --install    # after the user's go: installs what is missing, then the plan again
#
# The plan, one line each: version; stop (this Mac cannot run it); ready; install (with sizes);
# ask (the one question for the user); optional (what only the user can add); next (the command
# to run, or the first-time message). --install also prints installing / installed / error lines.
# What is installed, from where, how big: tools.txt beside this file. Each download is checked
# against the SHA-256 its maker publishes before anything is put in place.
# Plain sh, not python3: on a Mac without Apple's developer tools, python3 pops up an installer.
set -u
here=$(cd "$(dirname "$0")" && pwd)
share="${BIRD2CLIP_MODELS:-$HOME/.local/share/bird2clip}"
list="${BIRD2CLIP_TOOLS:-$here/tools.txt}"
bin="$share/bin"
TAB=$(printf '\t')

version=$(cat "$here/../VERSION" 2>/dev/null || true)
case "$version" in ''|'$Format'*) version=$(git -C "$here/.." describe --tags 2>/dev/null || echo unknown) ;; esac

have() {    # name, what it becomes: installed already?
  case "$1" in
    uv) [ -x "$bin/uv" ] || command -v uv >/dev/null 2>&1 ;;
    *) [ -e "$share/$2" ] ;;
  esac
}

size() {    # bytes, in MB or GB
  awk -v b="$1" 'BEGIN { if (b < 1e9) printf "%d MB", b / 1048576 + 0.5; else printf "%.1f GB", b / 1073741824 }'
}

plan() {
  ready=""; todo=""; total=0; stop=""
  while IFS="$TAB" read -r name dest src sum bytes; do
    case "$name" in ''|'#'*) continue ;; esac
    if have "$name" "$dest"; then ready="$ready${ready:+, }$name"
    else todo="$todo${todo:+, }$name ($(size "$bytes"))"; total=$((total + bytes)); fi
  done < "$list"
  echo "version: $version"
  [ "$(uname -m)" = arm64 ] || stop="Bird2Clip needs an Apple Silicon Mac; this one is $(uname -m)"
  [ -x /usr/bin/perl ] || stop="${stop:+$stop; }this Mac has no /usr/bin/perl, which ExifTool runs on"
  [ -z "$stop" ] || echo "stop: $stop"
  echo "ready: ${ready:-nothing yet}"
  if [ -n "$todo" ]; then
    echo "install: $todo; $(size "$total") in all, once, into $share"
    echo "ask: Bird2Clip needs a few free tools: $(size "$total"), once, into its own folder, and nothing asks for a password. Choose Allow on the next prompt to install them."
  fi
  [ -d "/Applications/Adobe DNG Converter.app" ] || echo "optional: Adobe DNG Converter, only to develop Sony A7 V or Nikon Z50 II RAWs (their camera JPEGs need nothing): the user installs it from helpx.adobe.com/camera-raw/using/adobe-dng-converter.html, and Adobe's installer asks for their Mac password"
  if [ -n "$todo" ]; then echo "next: sh $here/setup.sh --install"
  else echo "next: the first-time message (references/talk.md)"; fi
  [ -z "$stop" ]
}

fetch() {   # name, what it becomes, address, SHA-256
  f="$tmp/download"
  curl -fsSL -o "$f" "$3" </dev/null || { echo "error: $1: could not download $3"; return 1; }
  got=$(shasum -a 256 "$f" | cut -d' ' -f1)
  [ "$got" = "$4" ] || { echo "error: $1: the download does not match its published SHA-256; nothing was installed"; return 1; }
  d="$share/pkg/$1-$(echo "$4" | cut -c1-12)"
  rm -rf "$d" && mkdir -p "$d"
  case "$3" in
    *.zip) unzip -q "$f" -d "$d" ;;
    *) tar -xzf "$f" -C "$d" ;;
  esac || { echo "error: $1: could not unpack the download"; return 1; }
  exe=$(find "$d" -type f -name "$1" | head -1)
  [ -n "$exe" ] || { echo "error: $1: the download holds no $1"; return 1; }
  chmod +x "$exe"
  mkdir -p "$(dirname "$share/$2")"
  printf '#!/bin/sh\nexec "%s" "$@"\n' "$exe" > "$share/$2" && chmod +x "$share/$2"
}

install() {
  mkdir -p "$bin" || exit 1
  tmp=$(mktemp -d "${TMPDIR:-/tmp}/bird2clip-setup.XXXXXX")
  trap 'rm -rf "$tmp"' EXIT
  failed=0
  while IFS="$TAB" read -r name dest src sum bytes; do
    case "$name" in ''|'#'*) continue ;; esac
    have "$name" "$dest" && continue
    echo "installing: $name"
    case "$src" in
      https://*|file://*) fetch "$name" "$dest" "$src" "$sum" ;;
      "sh "*) BIRD2CLIP_RIFE="$share/rife-ncnn-vulkan" sh "$here/${src#sh }" </dev/null >"$tmp/log" 2>&1 \
                || { echo "error: $name: $(tail -1 "$tmp/log")"; false; } ;;
      "run "*) uv="$bin/uv"; [ -x "$uv" ] || uv=$(command -v uv)
               script=${src#run }; args=${script#* }; script=${script%% *}
               BIRD2CLIP_MODELS="$share" "$uv" run -q "$here/$script" $args </dev/null >"$tmp/log" 2>&1 \
                || { echo "error: $name: $(tail -1 "$tmp/log")"; false; } ;;
    esac && echo "installed: $name" || failed=1
  done < "$list"
  plan
  [ "$failed" = 0 ]
}

case "${1:-}" in
  "") plan ;;
  --install) install ;;
  *) echo "usage: sh setup.sh [--install]"; exit 2 ;;
esac
