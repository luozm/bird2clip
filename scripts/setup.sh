#!/bin/sh
# Bird2Clip's setup: what this Mac has, and what Bird2Clip installs into its own folder. Nothing
# here needs a password, Homebrew or Apple's developer tools.
#
#   sh setup.sh                    # checks only, and prints the plan
#   sh setup.sh --install          # after the user's yes: installs what is missing, then the plan again
#   sh setup.sh --uninstall        # what removing Bird2Clip takes away and what stays, and the question
#   sh setup.sh --uninstall --yes  # after the user's yes: removes the skill and everything it installed
#   sh setup.sh --update           # whether a newer release is out: its title and the question, or nothing to say
#   sh setup.sh --update --yes     # after the user's yes: the newer release in this one's place, then its plan
#   sh setup.sh --update --skip V  # after the user's no: V is not brought up again
#
# The plan, one line each: version; stop (this Mac cannot run it); ready (with Adobe DNG Converter
# when it is there); install (with sizes); ask (the one question for the user, naming the tools, and
# all they are told about it); next (the command to run on their yes, or the first-time message, printed
# word for word as say-en / say-zh from references/first-time.md: the conversation that installs
# Bird2Clip has not read the skill, and once said its own words instead). --install also prints
# installing / installed / error lines.
# What is installed, from where, how big: tools.txt beside this file. Each download is checked
# against the SHA-256 its maker publishes before anything is put in place. All of it, and uv's
# downloads (run.sh), stays in one folder, so removing Bird2Clip leaves nothing else behind.
# Plain sh, not python3: on a Mac without Apple's developer tools, python3 pops up an installer.
# An update reads the newest release's latest.txt (its version and title, nothing sent but the
# request), at most every 12 hours, and replaces the installed copy whole, after the user's yes:
# the new one unpacked beside it first, so nothing of the old is left and a failed download
# changes nothing. The new copy's own setup.sh then says what is new (--updated), so what an
# older copy runs stays this small.
set -u
here=$(cd "$(dirname "$0")" && pwd)
. "$here/_get.sh"
share="${BIRD2CLIP_MODELS:-$HOME/.local/share/bird2clip}"
list="${BIRD2CLIP_TOOLS:-$here/tools.txt}"
bin="$share/bin"
dng="${BIRD2CLIP_DNG:-/Applications/Adobe DNG Converter.app/Contents/MacOS/Adobe DNG Converter}"
releases="${BIRD2CLIP_RELEASES:-https://github.com/luozm/bird2clip/releases/latest/download}"
TAB=$(printf '\t')
copy=$(cd "$here/.." && pwd -P)
case "$copy" in */.claude/skills/bird2clip) skill=$copy ;; *) skill="" ;; esac    # an installed copy, never a developer's checkout

home=$(cd "$HOME" 2>/dev/null && pwd -P || echo "$HOME")
tilde() { case "$1" in "$HOME"/*) echo "~${1#"$HOME"}" ;; "$home"/*) echo "~${1#"$home"}" ;; *) echo "$1" ;; esac; }
where=$(tilde "$share")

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
  ready=""; todo=""; names=""; total=0; stop=""
  while IFS="$TAB" read -r name dest src sum bytes; do
    case "$name" in ''|'#'*) continue ;; esac
    if have "$name" "$dest"; then ready="$ready${ready:+, }$name"
    else todo="$todo${todo:+, }$name ($(size "$bytes"))"; names="$names${names:+, }$name"; total=$((total + bytes)); fi
  done < "$list"
  [ -x "$dng" ] && ready="$ready${ready:+, }Adobe DNG Converter"
  echo "version: $version"
  [ "$(uname -m)" = arm64 ] || stop="Bird2Clip needs an Apple Silicon Mac; this one is $(uname -m)"
  [ -x /usr/bin/perl ] || stop="${stop:+$stop; }this Mac has no /usr/bin/perl, which ExifTool runs on"
  [ -z "$stop" ] || echo "stop: $stop"
  echo "ready: ${ready:-nothing yet}"
  if [ -n "$todo" ]; then
    echo "install: $todo; $(size "$total") in all, once, into $share"
    echo "ask: Bird2Clip needs a few free tools ($names): $(size "$total"), once, into its own folder ($where). Install them now?"
  fi
  if [ -n "$todo" ]; then echo "next: sh $here/setup.sh --install"
  elif [ -n "${after_update:-}" ]; then echo "next: tell the user what is new, then go on with what they asked"
  else echo "next: say the first-time message below to the user now, word for word, in their language (say-en or say-zh)"
    say en; say zh; fi
  [ -z "$stop" ]
}

say() {   # the first-time message in one language, one say-LANG line each; the converter's line, when it is
  # there, before its last line (what to do now)
  awk -v want="## $1" -v conv="## converter-$1" -v dng="$([ -x "$dng" ] && echo 1)" '
    /^## / { sec = ($0 == want) ? "m" : ($0 == conv && dng == "1") ? "c" : ""; next }
    sec == "m" && NF { m[++n] = $0 } sec == "c" && NF { c = $0 }
    END { for (i = 1; i < n; i++) print m[i]; if (c != "") print c; if (n) print m[n] }' \
    "$here/../references/first-time.md" | sed "s/^/say-$1: /"
}

fetch() {   # name, what it becomes, address, SHA-256
  f="$tmp/download"
  rm -f "$f"
  get "$3" "$f" || { echo "error: $1: could not download $3"; return 1; }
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
      https://*|file://*|http://127.0.0.1:*) fetch "$name" "$dest" "$src" "$sum" ;;     # 127.0.0.1: the self-test's
      "sh "*) BIRD2CLIP_RIFE="$share/rife-ncnn-vulkan" BIRD2CLIP_RELEASES="$releases" sh "$here/${src#sh }" </dev/null >"$tmp/log" 2>&1 \
                || { echo "error: $name: $(tail -1 "$tmp/log")"; false; } ;;
      "run "*) BIRD2CLIP_MODELS="$share" sh "$here/run.sh" ${src#run } </dev/null >"$tmp/log" 2>&1 \
                || { echo "error: $name: $(tail -1 "$tmp/log")"; false; } ;;
    esac && echo "installed: $name" || failed=1
  done < "$list"
  plan
  [ "$failed" = 0 ]
}

kb() {      # a folder's space; uv's environments are clones of its downloads, so they take almost none of their own
  all=$(du -sk "$1" 2>/dev/null | cut -f1)
  for e in "$1"/uv-cache/environments-v*; do [ -d "$e" ] && all=$((all - $(du -sk "$e" | cut -f1))); done
  echo "${all:-0}"
}

uninstall_plan() {
  gone=""; kb=0
  [ -n "$skill" ] && { gone="the skill ($(tilde "$skill"))"; kb=$((kb + $(kb "$skill"))); }
  [ -d "$share" ] && { gone="$gone${gone:+; }its tools and downloads ($where)"; kb=$((kb + $(kb "$share"))); }
  keep="the user's clips (in Movies: Bird2Clip, and RedNote from earlier versions); Claude Code's own settings"
  [ -x "$dng" ] && keep="$keep; Adobe DNG Converter, which the user installed from Adobe (they can drag it from Applications to the Trash)"
  [ -n "$skill" ] || keep="$keep; this copy of Bird2Clip, which is not an installed skill ($(tilde "$copy"))"
  [ -d "$HOME/.cache/uv" ] && keep="$keep; uv's shared downloads (~/.cache/uv), which other programs use too, and older versions of Bird2Clip did"
  echo "version: $version"
  echo "remove: ${gone:-nothing, as Bird2Clip installed nothing here}${gone:+; $(size $((kb * 1024))) in all}"
  echo "keep: $keep"
  [ -n "$gone" ] || return 0
  echo "ask: Remove Bird2Clip and everything it installed, $(size $((kb * 1024)))? Your clips stay."
  echo "next: sh $here/setup.sh --uninstall --yes"
}

uninstall() {
  case "$share" in */bird2clip) ;; *) echo "error: $share is not Bird2Clip's own folder; nothing was removed"; exit 1 ;; esac
  failed=0
  if [ -n "$skill" ]; then                          # the installed skill's page and the clip it is making stop first;
    pkill -f "$here/bench.py serve" 2>/dev/null     # a developer's checkout, never removed, keeps its own running
    pkill -f "$here/make.py" 2>/dev/null
  fi
  for d in "$share" ${skill:+"$skill"}; do
    [ -d "$d" ] || continue
    rm -rf "$d" && echo "removed: $(tilde "$d")" || { echo "error: could not remove all of $(tilde "$d")"; failed=1; }
  done
  echo "next: tell the user Bird2Clip and everything it installed are gone, and their clips stay in Movies"
  [ "$failed" = 0 ]
}

latest() {   # the newest release's version, title in English and in Chinese: from GitHub at most every 12 hours
  f="$share/latest.txt"
  if [ -z "$(find "$f" -mmin -720 2>/dev/null)" ]; then
    mkdir -p "$share" && curl -fsSL -m 5 -o "$f.part" "$releases/latest.txt" </dev/null 2>/dev/null \
      && mv "$f.part" "$f" || { rm -f "$f.part"; return 1; }
  fi
  new=$(sed -n 1p "$f"); title=$(sed -n 2p "$f"); title_zh=$(sed -n 3p "$f")
  case "$new" in v[0-9]*.[0-9]*.[0-9]*) ;; *) rm -f "$f"; return 1 ;; esac
}

older() {   # is version $1 older than $2? vX.Y.Z; a pre-release (-rc2) is older than its release
  awk -v a="$1" -v b="$2" 'function parts(v, p,   s) { sub(/^v/, "", v); s = v; sub(/-.*/, "", v); split(v, p, "."); return s != v }
    BEGIN { ra = parts(a, A); rb = parts(b, B)
            for (i = 1; i <= 3; i++) { if (A[i] + 0 < B[i] + 0) exit 0; if (A[i] + 0 > B[i] + 0) exit 1 }
            exit !(ra && !rb) }'
}

update_plan() {
  [ -n "$skill" ] || { echo "update: none (this copy is not an installed skill)"; return 0; }
  latest || { echo "update: unknown (the newest release could not be read): say nothing of it"; return 0; }
  older "$version" "$new" || { echo "update: none ($version is the newest)"; return 0; }
  [ "$(cat "$share/update-skip" 2>/dev/null)" != "$new" ] || { echo "update: none (the user said no to $new)"; return 0; }
  echo "update: $version -> $new: $title / $title_zh"
  echo "ask: Bird2Clip $new is out: $title. Update now? Your settings and clips stay."
  echo "next: sh $here/setup.sh --update --yes; not now: sh $here/setup.sh --update --skip $new"
}

update() {
  [ -n "$skill" ] || { echo "error: this copy is not an installed skill; nothing was changed"; exit 1; }
  ! pgrep -f "$here/make.py" >/dev/null 2>&1 || { echo "error: a clip is being made: update once it is done; nothing was changed"; exit 1; }
  latest || { echo "error: the newest release could not be read; the version installed works as before"; exit 1; }
  fresh="$(dirname "$skill")/.bird2clip-new"; old="$(dirname "$skill")/.bird2clip-old"
  rm -rf "$fresh" "$old" && mkdir -p "$fresh" || exit 1
  if ! curl -fsSL "$releases/bird2clip.tar.gz" </dev/null 2>/dev/null | tar -xz --strip-components=1 -C "$fresh" 2>/dev/null \
     || [ ! -f "$fresh/SKILL.md" ] || [ ! -f "$fresh/scripts/setup.sh" ]; then
    rm -rf "$fresh"; echo "error: the new version could not be downloaded whole; the version installed works as before"; exit 1
  fi
  pkill -f "$here/bench.py serve" 2>/dev/null      # its open page: the new one opens with the next check
  if ! mv "$skill" "$old" || ! mv "$fresh" "$skill"; then
    [ -d "$skill" ] || mv "$old" "$skill"; rm -rf "$fresh"
    echo "error: the new version could not be put in place; the version installed works as before"; exit 1
  fi
  rm -rf "$old" "$share/update-skip"
  exec sh "$skill/scripts/setup.sh" --updated "$version"
}

updated() { # run by the copy just put in place: what is new in it, from its own changelog, then its plan
  echo "updated: $1 -> $version"
  awk -v v="$version" '
    index($0, "## " v " ") == 1 { on = 1; next }
    on && /^## / { exit }
    on && /^### / { h = ($0 == "### Headline"); n = 2; next }
    on && n < 2 && NF { print (n ? "new-zh: " : "new: ") $0; n++; next }
    on && h && /^- / { sub(/^- /, ""); print "more: " $0; next }
    on && h && /^  / && !/^  picture:/ { sub(/^  /, ""); print "more-zh: " $0; h = 0 }
  ' "$here/../CHANGELOG.md" 2>/dev/null
  after_update=1
  plan
}

case "${1:-} ${2:-}" in
  " ") plan ;;
  "--install ") install ;;
  "--uninstall ") uninstall_plan ;;
  "--uninstall --yes") uninstall ;;
  "--update ") update_plan ;;
  "--update --yes") update ;;
  "--update --skip") case "${3:-}" in v[0-9]*) mkdir -p "$share" && echo "$3" > "$share/update-skip" && echo "skipped: $3" ;;
                       *) echo "usage: sh setup.sh --update --skip vX.Y.Z"; exit 2 ;; esac ;;
  "--updated "*) updated "${2:-}" ;;
  *) echo "usage: sh setup.sh [--install | --uninstall [--yes] | --update [--yes | --skip VERSION]]"; exit 2 ;;
esac
