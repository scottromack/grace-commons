#!/usr/bin/env bash
# A test of store/xtdb.sh's `run` on a stand-in for docker: where the command fails, the script says, before the container is
# taken away, how many lines of the database's log say `heap space` or `OutOfMemory`, the first of them and the memory it holds;
# where the command passes, it says nothing of the kind. The stand-in answers `docker logs` with the log the test sets and
# `docker ps`, `run`, `rm` and `stats` with what a container would say. Run: bash store/xtdb-failure.test.sh
set -u
here="$(cd "$(dirname "$0")" && pwd)"
tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
mkdir -p "$tmp/bin"
cat > "$tmp/bin/docker" <<'STUB'
#!/usr/bin/env bash
case "$1" in
  ps) cat "$STUB_HELD" 2>/dev/null || true ;;
  run) echo grace-todo-xtdb-$(echo "$*" | sed -E 's/.*127.0.0.1:([0-9]+):.*/\1/') > "$STUB_HELD" ;;
  logs) printf 'Node started\n%s\n' "$(cat "$STUB_LOG")" ;;
  stats) echo "${STUB_MEM:-700MiB / 2GiB}" ;;
  rm) : > "$STUB_HELD"; echo removed >> "$STUB_RMS" ;;
esac
STUB
chmod +x "$tmp/bin/docker"
export PATH="$tmp/bin:$PATH" STUB_HELD="$tmp/held" STUB_LOG="$tmp/log" STUB_RMS="$tmp/rms"
fail=0
check() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1: wanted [$3] got [$2]"; fail=1; fi; }
: > "$tmp/held"

# a failing command, a log with two lines of a full heap
printf 'line one\njava.lang.OutOfMemoryError: Java heap space\nmore\nJava heap space again\n' > "$tmp/log"
out="$(bash "$here/xtdb.sh" run bash -c 'exit 3' 2>&1)"; rc=$?
check "the exit status of the command is the script's" "$rc" "3"
check "the count of lines of a full heap" "$(echo "$out" | grep -c 'holds 2 line(s) of heap space')" "1"
check "the first of them" "$(echo "$out" | grep -c 'the first: java.lang.OutOfMemoryError: Java heap space')" "1"
check "the memory the container holds" "$(echo "$out" | grep -c 'the container holds 700MiB / 2GiB')" "1"
check "the container is taken away after" "$(wc -l < "$tmp/rms" | tr -d ' ')" "1"

# a failing command, a log with none
printf 'all well\n' > "$tmp/log"; : > "$tmp/rms"
out="$(bash "$here/xtdb.sh" run bash -c 'exit 1' 2>&1)"; rc=$?
check "a failing run with a clean log exits 1" "$rc" "1"
check "it counts none" "$(echo "$out" | grep -c 'holds 0 line(s) of heap space')" "1"
check "it names no first line" "$(echo "$out" | grep -c 'the first:')" "0"

# a passing command says nothing of the kind
: > "$tmp/rms"
out="$(bash "$here/xtdb.sh" run bash -c 'exit 0' 2>&1)"; rc=$?
check "a passing run exits 0" "$rc" "0"
check "and says nothing of a full heap" "$(echo "$out" | grep -c 'xtdb.sh:')" "0"
exit $fail
