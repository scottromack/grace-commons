#!/usr/bin/env bash
# QuickChick over Due Date's generated statements, on the code Hydra printed and on each fault planted in it (unit
# `proof: generated checks for Due Date`). Favorite's harness (demos/todo/favorite/proof/checks/run-quickchick.sh) for
# Due Date, which has no buggy twin (library/atoms/models holds no due-date-buggy file): plants.py's faults, each named
# for the rule it breaks, stand in for twins, as Profile's and Ordering's did. The faults of the generated date
# validator are date-table.sh's as well; QuickChick reads that validator as the statements do.
# A plant Rocq refuses is marked so (results/<fault>.refused) and the run goes on to the summary.
# The unit's commit message carries its results.
#
#   demos/todo/due-date/proof/checks/run-quickchick.sh <hydra> [<work dir>] [<fault>...]
#
# <hydra>    a Hydra clone; its hand-written Coq library is read there (rocq-assemble.sh).
# <work dir> where the trees and the results go (default: a fresh temporary folder).
# <fault>    the faults to plant (python3 plants.py list); the default is every one plants.py plants, `none` runs
#            the printed code alone.
#
# QuickChick comes from demos/todo/task/proof/quickchick/install-quickchick.sh: QC_PREFIX names the prefix it
# installed to. QC_TESTS (default 10000), QC_SIZE (default 7), QC_SEED (default 2026), QC_ONLY and QC_JOBS (default 4)
# as for Task.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../../../../.." && pwd); PROOF=$HERE/..
TASKQC=$ROOT/demos/todo/task/proof/quickchick
: "${QC_PREFIX:?set QC_PREFIX to the prefix install-quickchick.sh installed QuickChick to}"
export PATH=$QC_PREFIX/bin:$PATH OCAMLPATH=$QC_PREFIX/lib:$(ocamlfind printconf destdir) ROCQPATH=$QC_PREFIX/lib/coq/user-contrib
export LIBRARY_PATH=$(brew --prefix 2>/dev/null || echo /usr/local)/lib

compile_from() {  # compile every file of the tree in dependency order, from the first that names $2 on
  local tree=$1 from=$2 go=0
  (cd "$tree" && for f in $(rocq dep -Q . "" -sort $(find . -name '*.v')); do
     [ "$go" = 1 ] || [ "$f" = "$from" ] || [ -z "$from" ] && go=1
     [ "$go" = 1 ] || continue
     out=$(rocq compile -w -all -Q . "" "$f" 2>&1) || { echo "run: Rocq refused $f in $tree" >&2; echo "$out" | head -20 >&2; exit 1; }
   done
   ocamlfind ocamlopt -w -a -package zarith,unix -linkpkg qc_due_date.mli qc_due_date.ml qc_main.ml -o qc_due_date.native >/dev/null 2>&1 \
     || { echo "run: OCaml refused the extracted tests in $tree" >&2; exit 1; })
}

if [ "${1:-}" = "--fault" ]; then   # one fault, in a copy of the printed code's tree (run by the loop below)
  WORK=$2; fault=$3; T=$WORK/tree-$fault
  rm -rf "$T"; cp -R "$WORK/tree" "$T"
  python3 "$HERE/plants.py" plant "$fault" "$WORK/tree/grace/due_date_service.v" "$T/grace/due_date_service.v"
  if ! compile_from "$T" ./grace/due_date_service.v; then
    : > "$WORK/results/$fault.refused"; rm -rf "$T"; echo "run: $fault: Rocq refused the plant"; exit 0
  fi
  (cd "$T" && ./qc_due_date.native) > "$WORK/results/$fault.txt"
  rm -rf "$T"
  echo "run: $fault done"
  exit 0
fi

START=$SECONDS
HYDRA=$(cd "$1" && pwd); WORK=${2:-$(mktemp -d)}; mkdir -p "$WORK/results"; WORK=$(cd "$WORK" && pwd)
shift $(( $# < 2 ? $# : 2 )); FAULTS=${*:-$(python3 "$HERE/plants.py" list | awk -F'\t' '$3 == "planted" {print $1}')}
[ "$FAULTS" = none ] && FAULTS=

python3 "$ROOT/tools/grace/rocq_quickchick.py" due_date "$PROOF" "$PROOF/printed" --out "$WORK/due_date_qc.v" --json > "$WORK/results/statements.json"
"$ROOT/tools/grace/rocq-assemble.sh" "$HYDRA" "$WORK/tree" "$PROOF/printed" -- \
  "$PROOF"/due_date_*statements.v "$HERE/due_date_gen.v" \
  "$WORK/due_date_qc.v" "$HERE/due_date_qc_run.v"
cp -R "$ROOT/demos/todo/task/proof/printed/hydra/." "$WORK/tree/hydra/"   # the printed kernel modules, one copy, in Task's folder
sed 's/Qc_task/Qc_due_date/g' "$TASKQC/qc_main.ml" > "$WORK/tree/qc_main.ml"
compile_from "$WORK/tree" ""
echo "run: built in $((SECONDS - START)) s"
(cd "$WORK/tree" && ./qc_due_date.native) > "$WORK/results/printed.txt"
echo "run: the printed code: $(grep -c '^== ' "$WORK/results/printed.txt") tests"

if [ -n "$FAULTS" ]; then
  printf '%s\n' $FAULTS | xargs -P "${QC_JOBS:-4}" -I{} "$0" --fault "$WORK" {} || echo "run: a fault's run stopped; the summary reads what there is"
fi
python3 "$HERE/summary.py" "$WORK/results"
echo "run: $((SECONDS - START)) s; results in $WORK/results"
