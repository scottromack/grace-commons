#!/bin/sh
# Print Ordering's time model from its page (tools/grace/alloy_time.py, its run form: build_run) and the model with
# each fault the printer plants for that page, run them through Alloy 6 headless (tools/alloy/alloy.jar exec), and
# print each command's verdict and the seconds it took (unit `proof: generated checks for Ordering`; Event Log's
# run-alloy-time.sh, demos/todo/event-log/proof/checks, with two changes: the bounds are settings, and each command
# stops after CAP seconds and reports `?`).
#
#   demos/todo/ordering/proof/checks/run-alloy-time.sh [<page>] [<plant>...]
#
# <page>   default library/atoms/ordering.idd. <plant>: the plants to run (default: every one the page takes, `none`
#          for the page's model alone). SKIP_PAGE=1 runs the planted models alone. JOBS (default 4): commands at once.
#          SCOPE (default 3) records of each signature, STEPS (default 6) steps, CAP (default 3000) seconds a command.
#          At 4 of each and 8 steps (Event Log's bounds) no check of Ordering's page finished in 3000 s, six at once
#          (2026-12-07); at 3 and 6 each finishes in 2 to 6 minutes.
# The models are generated into a temporary folder (OUT, if set) and never committed: the harness's audit walks the
# repository for .als files, and a planted fault is no model of the page. Needs Java 17 (JAVA_HOME, default
# Homebrew's).
set -eu
ROOT=$(cd "$(dirname "$0")/../../../../.." && pwd)
JAVA="${JAVA_HOME:-/opt/homebrew/opt/openjdk@17}/bin/java"
. "$ROOT/tools/java-headless.sh"
PAGE=${1:-library/atoms/ordering.idd}; [ $# -gt 0 ] && shift
STEM=$(basename "$PAGE" .idd | tr - _)
OUT=${OUT:-$(mktemp -d)}; mkdir -p "$OUT"
cd "$ROOT"
BOUNDS="--scope ${SCOPE:-3} --steps ${STEPS:-6}"; CAP=${CAP:-3000}
python3 tools/grace/alloy_time.py "$PAGE" $BOUNDS --out "$OUT/${STEM}_time.als" --json 2> "$OUT/report.json"
CHECKS=$(python3 -c 'import json,sys; t=open(sys.argv[1]).read(); print(" ".join(json.loads(t[t.index("{"):])["checks"]))' "$OUT/report.json")
RUN=$(sed -n 's/^run \([A-Za-z]*\) .*/\1/p' "$OUT/${STEM}_time.als")
python3 tools/grace/alloy_time.py "$PAGE" --plants > "$OUT/plants.tsv"
PLANTS=${*:-$(cut -f1 "$OUT/plants.tsv")}
[ "$PLANTS" = none ] && PLANTS=
: > "$OUT/commands"
[ "${SKIP_PAGE:-0}" = 1 ] || for c in $CHECKS $RUN; do echo "${STEM}_time $c" >> "$OUT/commands"; done
for p in $PLANTS; do
  python3 tools/grace/alloy_time.py "$PAGE" $BOUNDS --plant "$p" --out "$OUT/${STEM}_time_$p.als"
  own=$(awk -F'\t' -v p="$p" '$1 == p {print $3}' "$OUT/plants.tsv")
  [ "${FULL:-0}" = 1 ] && own="$CHECKS"
  for c in $own; do echo "${STEM}_time_$p $c" >> "$OUT/commands"; done
done
export JAVA ROOT OUT CAP
xargs -P "${JOBS:-4}" -L 1 sh -c '
  m=$0; c=$1; s=$(date +%s)
  v=$(cd "$OUT" && perl -e "alarm shift; exec @ARGV" "$CAP" "$JAVA" $JAVA_HEADLESS -jar "$ROOT/tools/alloy/alloy.jar" exec -f -t text -o "$OUT/sol-$m-$c" -c "$c" "$OUT/$m.als" 2>&1 | grep -E " (UN)?SAT$" | awk "{print \$NF}")
  echo "$m $c ${v:-?} $(( $(date +%s) - s ))s"' < "$OUT/commands"
echo "models, solutions (sol-<model>-<command>) and the printer's report: $OUT"
