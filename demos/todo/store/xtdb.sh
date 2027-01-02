#!/usr/bin/env bash
# The XTDB the tests run against (xtdb.sdd): the standalone image, pinned by digest, started fresh for a run and
# removed after (assets/design/database-layer.md, *Where it runs*). Needs a container runtime (`docker`).
#
#   bash store/xtdb.sh start    start it on 127.0.0.1:$XTDB_PORT (default 5439) and wait for its wire port
#   bash store/xtdb.sh stop     remove it
#   bash store/xtdb.sh run CMD  start it on a port no other run holds (from 5439 up, or $XTDB_PORT), run CMD with
#                               XTDB_PORT set, remove it; exits with CMD's status
#
# One container to a run, on a port of its own: start never removes a container it did not start, so a second run
# cannot take the first one's database away mid-run (unit `build: the XTDB store passes ten runs in a row`). The JVM
# fits inside the 2 GiB Colima VM with room to spare: a 768 MB heap and 512 MB of direct memory for Arrow's buffers.
set -euo pipefail
IMAGE="ghcr.io/xtdb/xtdb@sha256:9d16fd47d212872de8da490830a0943079c2cf415222af2585ac4d8019f8368c"   # 2.2.1
JAVA_OPTS="-Xmx768m -XX:MaxDirectMemorySize=512m"
name() { echo "grace-todo-xtdb-$1"; }
held() { docker ps -a --format '{{.Names}}' | grep -qx "$(name "$1")"; }
start() {
  if held "$XTDB_PORT"; then
    echo "another run holds $(name "$XTDB_PORT"); set XTDB_PORT to another port, or 'bash store/xtdb.sh stop' a stale one" >&2
    return 1
  fi
  docker run -d --rm --name "$(name "$XTDB_PORT")" -p "127.0.0.1:$XTDB_PORT:5432" -e JDK_JAVA_OPTIONS="$JAVA_OPTS" "$IMAGE" >/dev/null
  for _ in $(seq 1 90); do
    docker logs "$(name "$XTDB_PORT")" 2>&1 | grep -q 'Node started' && return 0
    sleep 1
  done
  echo "XTDB did not start" >&2; docker logs "$(name "$XTDB_PORT")" 2>&1 | tail -5 >&2; stop; return 1
}
stop() { docker rm -fv "$(name "$XTDB_PORT")" >/dev/null 2>&1 || true; }
# Where the command of a run fails, say what the database's own log holds of a full heap before the container is taken away:
# how many lines say `heap space` or `OutOfMemory`, the first of them, and the memory the container holds (unit `tests: the to-do
# app's other jobs told as stories on its page`, step 11: a run that answered storage-failure after 144 seconds was read once the
# database was gone, so a full heap was the likely cause and not a shown one).
failed() {
  local log lines first mem
  log="$(docker logs "$(name "$XTDB_PORT")" 2>&1 || true)"
  lines="$(printf '%s\n' "$log" | grep -ciE 'heap space|OutOfMemory' || true)"
  first="$(printf '%s\n' "$log" | grep -iE 'heap space|OutOfMemory' | head -n 1 || true)"
  mem="$(docker stats --no-stream --format '{{.MemUsage}}' "$(name "$XTDB_PORT")" 2>/dev/null || true)"
  echo "xtdb.sh: the command failed with status $1; the database's log holds $lines line(s) of heap space or OutOfMemory" >&2
  [ -z "$first" ] || echo "xtdb.sh: the first: $first" >&2
  echo "xtdb.sh: the container holds ${mem:-no memory read (it is gone)}" >&2
}
free_port() {
  for p in $(seq 5439 5458); do
    held "$p" || { echo "$p"; return 0; }
  done
  echo "no free port from 5439 to 5458" >&2; return 1
}
case "${1:-}" in
  start) export XTDB_PORT="${XTDB_PORT:-5439}"; start ;;
  stop) export XTDB_PORT="${XTDB_PORT:-5439}"; stop ;;
  run) shift; export XTDB_PORT="${XTDB_PORT:-$(free_port)}"; start; export XTDB_CONTAINER="$(name "$XTDB_PORT")"; trap stop EXIT
       status=0; "$@" || status=$?
       [ "$status" -eq 0 ] || failed "$status"
       exit "$status" ;;
  *) echo "usage: bash store/xtdb.sh start|stop|run CMD" >&2; exit 2 ;;
esac
