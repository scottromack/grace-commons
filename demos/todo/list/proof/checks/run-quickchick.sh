#!/usr/bin/env bash
# QuickChick over List's generated statements, on the code Hydra printed (unit `proof: generated checks for List`).
# Task's harness (demos/todo/task/proof/quickchick/run.sh) cut to List: List has no hand-written twin
# (library/atoms/models holds no list-buggy file, and the Ledger's formal line says no model), so nothing is planted.
# The unit's commit message carries its results.
#
#   demos/todo/list/proof/checks/run-quickchick.sh <hydra> [<work dir>]
#
# <hydra>    a Hydra clone; its hand-written Coq library is read there (rocq-assemble.sh).
# <work dir> where the tree and the results go (default: a fresh temporary folder).
#
# QuickChick comes from demos/todo/task/proof/quickchick/install-quickchick.sh: QC_PREFIX names the prefix it
# installed to. QC_TESTS (default 10000), QC_SIZE (default 7), QC_SEED (default 2026) and QC_ONLY as for Task.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../../../../.." && pwd); PROOF=$HERE/..
TASKQC=$ROOT/demos/todo/task/proof/quickchick
: "${QC_PREFIX:?set QC_PREFIX to the prefix install-quickchick.sh installed QuickChick to}"
export PATH=$QC_PREFIX/bin:$PATH OCAMLPATH=$QC_PREFIX/lib:$(ocamlfind printconf destdir) ROCQPATH=$QC_PREFIX/lib/coq/user-contrib
export LIBRARY_PATH=$(brew --prefix 2>/dev/null || echo /usr/local)/lib
START=$SECONDS
HYDRA=$(cd "$1" && pwd); WORK=${2:-$(mktemp -d)}; mkdir -p "$WORK/results"; WORK=$(cd "$WORK" && pwd)

python3 "$ROOT/tools/grace/rocq_quickchick.py" list "$PROOF" "$PROOF/printed" --out "$WORK/list_qc.v" --json > "$WORK/results/statements.json"
"$ROOT/tools/grace/rocq-assemble.sh" "$HYDRA" "$WORK/tree" "$PROOF/printed" -- \
  "$PROOF"/list_*statements.v "$HERE/list_gen.v" "$WORK/list_qc.v" "$HERE/list_qc_run.v"
cp -R "$ROOT/demos/todo/task/proof/printed/hydra/." "$WORK/tree/hydra/"   # the printed kernel modules, one copy, in Task's folder
sed 's/Qc_task/Qc_list/g' "$TASKQC/qc_main.ml" > "$WORK/tree/qc_main.ml"
(cd "$WORK/tree" && for f in $(rocq dep -Q . "" -sort $(find . -name '*.v')); do
   out=$(rocq compile -w -all -Q . "" "$f" 2>&1) || { echo "run: Rocq refused $f" >&2; echo "$out" | head -20 >&2; exit 1; }
 done
 ocamlfind ocamlopt -w -a -package zarith,unix -linkpkg qc_list.mli qc_list.ml qc_main.ml -o qc_list.native >/dev/null 2>&1 \
   || { echo "run: OCaml refused the extracted tests" >&2; exit 1; })
echo "run: built in $((SECONDS - START)) s"
(cd "$WORK/tree" && ./qc_list.native) > "$WORK/results/printed.txt"
echo "run: the printed code: $(grep -c '^== ' "$WORK/results/printed.txt") tests"
python3 "$HERE/summary.py" "$WORK/results"
echo "run: $((SECONDS - START)) s; results in $WORK/results"
