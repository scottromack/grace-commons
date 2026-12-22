#!/usr/bin/env bash
# QuickChick over Task's generated statements, on the code Hydra printed and on each buggy twin planted in it (unit
# `proof: QuickChick hunts broken cases in Task's generated statements`). REPORT.md reads its results.
#
#   demos/todo/task/proof/quickchick/run.sh <hydra> [<work dir>] [<twin>...]
#
# <hydra>    a stock Hydra clone at the release tag 0.18.2 (tools/grace/hydra-run.sh); its hand-written Rocq library is
#            read there (rocq-assemble.sh).
# <work dir> where the trees and the results go (default: a fresh temporary folder).
# <twin>     the twins to plant (python3 plants.py list); the default is every one, `none` runs the printed code alone.
#
# QuickChick comes from install-quickchick.sh: QC_PREFIX names the prefix it installed to. QC_TESTS (default 10000),
# QC_SIZE (default 7) and QC_SEED (default 2026) set a run, QC_ONLY=<test>,... runs those tests alone; QC_JOBS
# (default 4) how many twins run at once.
#
# It: makes the tests from the five statement modules in the proof folder (tools/grace/rocq_quickchick.py), which
# rocq-check.sh shows are the ones the printer gives today, over the printed modules there, which it shows are the
# ones Hydra prints; assembles one tree with Hydra's library (rocq-assemble.sh) and task_gen.v; compiles it,
# extracts the tests and runs them on the printed code (results/printed.txt); then, for each twin, plants its fault
# in a copy of task_service.v (plants.py), compiles and runs again (results/<twin>.txt); and prints the summary
# (summary.py).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../../../../.." && pwd); PROOF=$HERE/..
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
   ocamlfind ocamlopt -w -a -package zarith,unix -linkpkg qc_task.mli qc_task.ml qc_main.ml -o qc_task.native >/dev/null 2>&1 \
     || { echo "run: OCaml refused the extracted tests in $tree" >&2; exit 1; })
}

if [ "${1:-}" = "--twin" ]; then   # one twin, in a copy of the printed code's tree (run by the loop below)
  WORK=$2; twin=$3; T=$WORK/tree-$twin
  rm -rf "$T"; cp -R "$WORK/tree" "$T"
  python3 "$HERE/plants.py" plant "$twin" "$WORK/tree/grace/task_service.v" "$T/grace/task_service.v"
  compile_from "$T" ./grace/task_service.v
  (cd "$T" && ./qc_task.native) > "$WORK/results/$twin.txt"
  rm -rf "$T"
  echo "run: $twin done"
  exit 0
fi

START=$SECONDS
HYDRA=$(cd "$1" && pwd); WORK=${2:-$(mktemp -d)}; mkdir -p "$WORK/results"; WORK=$(cd "$WORK" && pwd)
shift $(( $# < 2 ? $# : 2 )); TWINS=${*:-$(python3 "$HERE/plants.py" list | awk -F'\t' '$3 == "planted" {print $1}')}
[ "$TWINS" = none ] && TWINS=

python3 "$ROOT/tools/grace/rocq_quickchick.py" task "$PROOF" "$PROOF/printed" --out "$WORK/task_qc.v" --json > "$WORK/results/statements.json"
"$ROOT/tools/grace/rocq-assemble.sh" "$HYDRA" "$WORK/tree" "$PROOF/printed" -- \
  "$PROOF"/task_*statements.v "$PROOF/host_laws.v" "$HERE/task_gen.v" "$WORK/task_qc.v" "$HERE/task_qc_run.v"
cp "$HERE/qc_main.ml" "$WORK/tree/"
compile_from "$WORK/tree" ""
(cd "$WORK/tree" && ./qc_task.native) > "$WORK/results/printed.txt"
echo "run: the printed code: $(grep -c '^== ' "$WORK/results/printed.txt") tests"

if [ -n "$TWINS" ]; then
  printf '%s\n' $TWINS | xargs -P "${QC_JOBS:-4}" -I{} "$0" --twin "$WORK" {}
fi
python3 "$HERE/summary.py" "$WORK/results"
echo "run: $((SECONDS - START)) s; results in $WORK/results"
