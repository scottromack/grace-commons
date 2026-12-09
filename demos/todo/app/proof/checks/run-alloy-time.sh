#!/bin/sh
# Print Shared Todo's time model, the app as joined, from its page (tools/grace/alloy_time.py, which hands an app page
# to tools/grace/alloy_app.py: the records the app's actions write in List, Task, Permissions and Assignment, keyed as
# the bonds join them, one step per action of the Actions table) and the model with each fault the printer plants,
# each named for the hand-written twin of the superseded composition whose fault it is
# (library/compositions/models/shared-todo-buggy-<name>.als, shared-todo-buggy.tla; alloy_app.APP_PLANTS), run them
# through Alloy 6 headless (tools/alloy/alloy.jar exec), and print each command's verdict and the seconds it took (unit
# `proof: generated checks for Shared Todo's own rules`; the atoms' run-alloy-time.sh, for an app page).
#
#   demos/todo/app/proof/checks/run-alloy-time.sh [<page>] [<plant>...]
#
# <page>   default library/apps/shared-todo/index.md. <plant>: the plants to run (default: every one, `none` for the
#          page's model alone). SKIP_PAGE=1 runs the planted models alone. JOBS (default 2): commands at once.
#          SCOPE (default 3) of each signature, STEPS (default 6) steps, CAP (default 600) seconds a command.
#          A planted model runs the checks of the rules its plant breaks (FULL=1: every check).
# The models are generated into a temporary folder (OUT, if set) and never committed (budget.toml's
# formal_new_models = false; the harness's audit walks the repository for .als files). Needs Java 17.
set -eu
ROOT=$(cd "$(dirname "$0")/../../../../.." && pwd)
JAVA="${JAVA_HOME:-/opt/homebrew/opt/openjdk@17}/bin/java"
. "$ROOT/tools/java-headless.sh"
PAGE=${1:-library/apps/shared-todo/index.md}; [ $# -gt 0 ] && shift
STEM=$(basename "$(dirname "$PAGE")" | tr - _)
OUT=${OUT:-$(mktemp -d)}; mkdir -p "$OUT"
cd "$ROOT"
BOUNDS="--scope ${SCOPE:-3} --steps ${STEPS:-6}"; CAP=${CAP:-600}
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
xargs -P "${JOBS:-2}" -L 1 sh -c '
  m=$0; c=$1; s=$(date +%s)
  v=$(cd "$OUT" && perl -e "alarm shift; exec @ARGV" "$CAP" "$JAVA" $JAVA_HEADLESS -jar "$ROOT/tools/alloy/alloy.jar" exec -f -t text -o "$OUT/sol-$m-$c" -c "$c" "$OUT/$m.als" 2>&1 | grep -E " (UN)?SAT$" | awk "{print \$NF}")
  echo "$m $c ${v:-?} $(( $(date +%s) - s ))s"' < "$OUT/commands"
echo "models, solutions (sol-<model>-<command>) and the printer's report: $OUT"
