#!/bin/sh
# Print an atom's time model from its page (tools/grace/alloy_time.py) and the model with each fault the printer
# plants for that page, run every command of each through Alloy 6 headless (tools/alloy/alloy.jar exec), and print
# each command's verdict and the seconds it took (unit `proof: generated checks for List`; Task's run.sh,
# demos/todo/task/proof/alloy-time/run.sh, made generic: the commands and the plants are the printer's, not a list).
#
#   demos/todo/list/proof/checks/run-alloy-time.sh [<page>] [<plant>...]
#
# <page>   default library/atoms/list.idd. <plant>: the plants to run (default: every one the page takes, `none` for
#          the page's model alone). SKIP_PAGE=1 runs the planted models alone (the page's model already run).
# The models are generated into a temporary folder and never committed: the harness's audit walks the repository
# for .als files, and a planted fault is no model of the page. Needs Java 17 (JAVA_HOME, default Homebrew's).
set -eu
ROOT=$(cd "$(dirname "$0")/../../../../.." && pwd)
JAVA="${JAVA_HOME:-/opt/homebrew/opt/openjdk@17}/bin/java"
. "$ROOT/tools/java-headless.sh"
PAGE=${1:-library/atoms/list.idd}; [ $# -gt 0 ] && shift
STEM=$(basename "$PAGE" .idd | tr - _)
OUT=$(mktemp -d)
cd "$ROOT"
python3 tools/grace/alloy_time.py "$PAGE" --out "$OUT/${STEM}_time.als" --json 2> "$OUT/report.json"
CHECKS=$(python3 -c 'import json,sys; print(" ".join(json.load(open(sys.argv[1]))["checks"]))' "$OUT/report.json")
RUN=$(sed -n 's/^run \([A-Za-z]*\) .*/\1/p' "$OUT/${STEM}_time.als")
PLANTS=${*:-$(python3 tools/grace/alloy_time.py "$PAGE" --plants | cut -f1)}
[ "$PLANTS" = none ] && PLANTS=
MODELS=${STEM}_time; [ "${SKIP_PAGE:-0}" = 1 ] && MODELS=
for p in $PLANTS; do
  python3 tools/grace/alloy_time.py "$PAGE" --plant "$p" --out "$OUT/${STEM}_time_$p.als"
  MODELS="$MODELS ${STEM}_time_$p"
done
for m in $MODELS; do
  echo "== $m$(sed -n 's/^-- PLANTED FAULT: \(.*\); not the page\./ (\1)/p' "$OUT/$m.als")"
  for c in $CHECKS $RUN; do
    s=$(date +%s)
    v=$(cd "$OUT" && "$JAVA" $JAVA_HEADLESS -jar "$ROOT/tools/alloy/alloy.jar" exec -f -c "$c" "$OUT/$m.als" 2>&1 | grep -E ' (UN)?SAT$' | awk '{print $NF}')
    echo "  $c ${v:-?} $(( $(date +%s) - s ))s"
  done
done
echo "models and the printer's report: $OUT"
