#!/usr/bin/env bash
# Print Task's Rocq files again and check every proof file (unit `proof: the statement is generated, tried on
# Task's refusals`). Nothing printed is edited, and the run stops at the first difference or refusal.
#
#   tools/grace/rocq-check.sh <hydra> <run dir> [<work dir>]
#
# <hydra>    a Hydra clone at the pin (1ad7c1b) with demos/todo/task/proof/hydra-coq.patch applied and its
#            dist/json made again; its hand-written Coq library and the kernel modules' JSON are read there.
# <run dir>  a folder whose node_modules/hydra-kernel/dist is Hydra's TypeScript kernel with that Hydra's Coq
#            coder generated beside it (hydra/coq/*), and which holds tsx; the driver (hydra-gen-head.ts.txt,
#            its `coq` target) is copied in for the run and taken out after.
# <work dir> where the JSON, the printed files and the compile tree go (default: a fresh temporary folder).
#
# It: lowers Task to Hydra's JSON (lower_types.py, lower_actions.py); prints Task's three modules and the five
# kernel modules Hydra's library needs as Rocq; checks the printed files are the ones in the proof folder, byte
# for byte; prints the statements again (rocq_statements.py) and checks they are the proof folder's four
# statement modules (refusals, effects, answers, frames); assembles
# the tree (rocq-assemble.sh) and compiles every file with Rocq in dependency order; finds no `Admitted`.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd)
HYDRA=$(cd "$1" && pwd); RUN=$(cd "$2" && pwd); WORK=${3:-$(mktemp -d)}; mkdir -p "$WORK"; WORK=$(cd "$WORK" && pwd)
PAGE=$ROOT/library/atoms/task.idd; PROOF=$ROOT/demos/todo/task/proof
KJSON=$HYDRA/dist/json/hydra-kernel/src/main/json
rm -rf "$WORK/json" "$WORK/kjson" "$WORK/printed" "$WORK/tree"; mkdir -p "$WORK/json" "$WORK/kjson/hydra/core"

(cd "$ROOT" && python3 tools/grace/lower_types.py "$PAGE" "$WORK/json" >/dev/null \
  && python3 tools/grace/lower_actions.py "$PAGE" "$WORK/json" >/dev/null)
for m in model packaging paths typing util; do cp "$KJSON/hydra/core/$m.json" "$WORK/kjson/hydra/core/"; done
DRIVER=$RUN/.rocq-check-gen.ts; cp "$HERE/hydra-gen-head.ts.txt" "$DRIVER"; trap 'rm -f "$DRIVER"' EXIT
(cd "$RUN" && npx tsx "$DRIVER" --target coq --json-dir "$WORK/json" --output "$WORK/printed" >/dev/null \
  && npx tsx "$DRIVER" --target coq --json-dir "$WORK/kjson" --output "$WORK/printed" >/dev/null)
PRINTED=$WORK/printed/src/main/coq
diff -r "$PRINTED" "$PROOF/printed" >/dev/null || { echo "rocq-check: the printed files differ from $PROOF/printed:" >&2; diff -r "$PRINTED" "$PROOF/printed" | head -20 >&2; exit 1; }
echo "rocq-check: printed $(find "$PRINTED" -name '*.v' | wc -l | tr -d ' ') files, the same as the proof folder's"

mkdir -p "$WORK/statements"
(cd "$ROOT" && python3 tools/grace/rocq_statements.py "$PAGE" "$PRINTED" --out-dir "$WORK/statements" >/dev/null)
for f in task_statements task_effect_statements task_answer_statements task_frame_statements; do
  cmp -s "$WORK/statements/$f.v" "$PROOF/$f.v" || { echo "rocq-check: the statements printed differ from $PROOF/$f.v" >&2; diff "$WORK/statements/$f.v" "$PROOF/$f.v" | head -20 >&2; exit 1; }
done
echo "rocq-check: statements printed again, the same as the proof folder's four modules"

"$HERE/rocq-assemble.sh" "$HYDRA" "$WORK/tree" "$PRINTED" -- "$PROOF"
cd "$WORK/tree"
n=0; : > "$WORK/assumptions.txt"
for f in $(rocq dep -Q . "" -sort $(find . -name '*.v')); do
  out=$(rocq compile -Q . "" "$f" 2>&1) || { echo "rocq-check: Rocq refused $f" >&2; echo "$out" >&2; exit 1; }
  [ -n "$out" ] && printf '== %s\n%s\n' "$f" "$out" >> "$WORK/assumptions.txt"
  n=$((n + 1))
done
if grep -rlnE --include='*.v' 'Admitted|admit\.' . >/dev/null; then echo "rocq-check: an Admitted stands" >&2; exit 1; fi
echo "rocq-check: Rocq accepts $n of $n files, no Admitted; Print Assumptions in $WORK/assumptions.txt"
