#!/usr/bin/env bash
# The generated date validator (grace.due_date_service.inDateRange: Term date range, Term calendar date, Term month
# length, Term calendar) against a reference table of every month's days, leap years included, on the code Hydra printed
# and on each fault plants.py plants in the validator (unit `proof: generated checks for Due Date`, which owes it: "the
# one place a generation bug could hide", since the statements and the QuickChick tests read the validator as the code
# does). The table is date_table.py's, drawn from Python's calendar, not from the page or the generator: every year from
# -400 to 10400 and every month from -1 to 14, each day from -1 to 33 asked (6,048,560 dates).
#
#   demos/todo/due-date/proof/checks/date-table.sh <hydra> [<work dir>] [<fault>...]
#
# <hydra>    a Hydra clone; its hand-written Coq library is read there (rocq-assemble.sh).
# <work dir> where the trees go (default: a fresh temporary folder).
# <fault>    the faults to plant (python3 plants.py list); the default is every one of plants.py's DATE_FAULTS, `none`
#            runs the printed code alone. A fault is caught when the validator differs from the table.
# Needs Rocq, ocamlfind and Zarith (QuickChick's own; no QuickChick).
set -euo pipefail
export LIBRARY_PATH=$(brew --prefix 2>/dev/null || echo /usr/local)/lib
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../../../../.." && pwd); PROOF=$HERE/..
START=$SECONDS
HYDRA=$(cd "$1" && pwd); WORK=${2:-$(mktemp -d)}; mkdir -p "$WORK"; WORK=$(cd "$WORK" && pwd)
shift $(( $# < 2 ? $# : 2 ))
FAULTS=${*:-$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import plants; print(" ".join(plants.DATE_FAULTS))' "$HERE")}
[ "$FAULTS" = none ] && FAULTS=
python3 "$HERE/date_table.py" > "$WORK/table.txt"
python3 "$HERE/date_table.py" --summary

run() {  # <tree>: compile the validator and its extraction, then ask it every date of the table
  local tree=$1
  (cd "$tree" && for f in $(rocq dep -Q . "" -sort $(find . -name '*.v')); do
     out=$(rocq compile -w -all -Q . "" "$f" 2>&1) || { echo "date-table: Rocq refused $f in $tree" >&2; echo "$out" | head -20 >&2; return 1; }
   done
   ocamlfind ocamlopt -w -a -package zarith -linkpkg due_date_dates.mli due_date_dates.ml date_table_main.ml \
     -o date_table.native >/dev/null 2>&1 || { echo "date-table: OCaml refused the extraction in $tree" >&2; return 1; }
   ./date_table.native < "$WORK/table.txt")
}

"$ROOT/tools/grace/rocq-assemble.sh" "$HYDRA" "$WORK/tree" "$PROOF/printed" -- "$HERE/due_date_dates.v"
cp -R "$ROOT/demos/todo/task/proof/printed/hydra/." "$WORK/tree/hydra/"   # the printed kernel modules, one copy, in Task's folder
cp "$HERE/date_table_main.ml" "$WORK/tree/"
echo "date-table: the printed code"
run "$WORK/tree" | tail -21
caught=0; n=0
for f in $FAULTS; do
  n=$((n + 1)); T=$WORK/tree-$f; rm -rf "$T"; cp -R "$WORK/tree" "$T"
  python3 "$HERE/plants.py" plant "$f" "$WORK/tree/grace/due_date_service.v" "$T/grace/due_date_service.v"
  echo "date-table: $f"
  if run "$T" | tail -4; then echo "date-table: $f: NOT caught"; else caught=$((caught + 1)); echo "date-table: $f: caught"; fi
  rm -rf "$T"
done
[ -n "$FAULTS" ] && echo "date-table: faults caught $caught of $n"
echo "date-table: $((SECONDS - START)) s"
