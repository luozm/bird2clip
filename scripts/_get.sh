# get ADDRESS FILE: a download, tried again where it stopped when the connection drops (the fresh-account
# test's RIFE download was cut halfway, and the install stopped there), up to 5 times; a server that can't
# resume starts it over. Sourced by setup.sh and install_rife.sh.
get() {
  n=0
  until curl -fsSL -C - -o "$2" "$1" </dev/null; do
    [ $? = 33 ] && rm -f "$2"                     # no byte ranges there: from the start
    n=$((n + 1)); [ "$n" -lt 5 ] || return 1
    sleep 2
  done
}
