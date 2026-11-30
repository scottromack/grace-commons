#!/usr/bin/env bash
# The XTDB the tests run against (xtdb.sdd): the standalone image, pinned by digest, started fresh for a run and
# removed after (assets/design/database-layer.md, *Where it runs*). Needs a container runtime (`docker`).
#
#   bash store/xtdb.sh start    start it on 127.0.0.1:$XTDB_PORT (default 5439) and wait for its wire port
#   bash store/xtdb.sh stop     remove it
#   bash store/xtdb.sh run CMD  start it, run CMD with XTDB_PORT set, remove it; exits with CMD's status
set -euo pipefail
IMAGE="ghcr.io/xtdb/xtdb@sha256:9d16fd47d212872de8da490830a0943079c2cf415222af2585ac4d8019f8368c"   # 2.2.1
NAME="grace-todo-xtdb-${XTDB_PORT:-5439}"
export XTDB_PORT="${XTDB_PORT:-5439}"
export XTDB_CONTAINER="$NAME"
start() {
  docker rm -f "$NAME" >/dev/null 2>&1 || true
  docker run -d --rm --name "$NAME" -p "127.0.0.1:$XTDB_PORT:5432" -e JDK_JAVA_OPTIONS=-Xmx2g "$IMAGE" >/dev/null
  for _ in $(seq 1 90); do
    docker logs "$NAME" 2>&1 | grep -q 'Node started' && return 0
    sleep 1
  done
  echo "XTDB did not start" >&2; docker logs "$NAME" 2>&1 | tail -5 >&2; return 1
}
stop() { docker rm -f "$NAME" >/dev/null 2>&1 || true; }
case "${1:-}" in
  start) start ;;
  stop) stop ;;
  run) shift; start; trap stop EXIT; "$@" ;;
  *) echo "usage: bash store/xtdb.sh start|stop|run CMD" >&2; exit 2 ;;
esac
