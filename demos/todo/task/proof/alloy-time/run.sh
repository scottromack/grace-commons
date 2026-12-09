#!/bin/sh
# Print Task's time model from the page (tools/grace/alloy_time.py) and each of the three planted faults, run each
# through Alloy 6 headless (tools/alloy/alloy.jar exec), and print each command's verdict and the seconds it took.
# The models are generated into a temporary folder and never committed: the harness's audit walks the repository
# for .als files, and a planted fault is no model of the page. Needs Java 17 (JAVA_HOME, default Homebrew's).
set -eu
ROOT=$(cd "$(dirname "$0")/../../../../.." && pwd)
JAVA="${JAVA_HOME:-/opt/homebrew/opt/openjdk@17}/bin/java"
. "$ROOT/tools/java-headless.sh"
OUT=$(mktemp -d)
cd "$ROOT"
python3 tools/grace/alloy_time.py library/atoms/task.idd --out "$OUT/task_time.als" --json 2> "$OUT/report.json"
for p in identify-by-description take-caller-key reuse-freed-key; do
  python3 tools/grace/alloy_time.py library/atoms/task.idd --plant "$p" --out "$OUT/task_time_$p.als"
done
for m in task_time task_time_identify-by-description task_time_take-caller-key task_time_reuse-freed-key; do
  echo "== $m"
  for c in Identity4 Identity5 Identity6 SomeKeyEntersTwice; do
    s=$(date +%s)
    v=$(cd "$OUT" && "$JAVA" $JAVA_HEADLESS -jar "$ROOT/tools/alloy/alloy.jar" exec -f -c "$c" "$OUT/$m.als" 2>&1 | grep -E ' (UN)?SAT$' | awk '{print $NF}')
    echo "  $c ${v:-?} $(( $(date +%s) - s ))s"
  done
done
echo "models and the printer's report: $OUT"
