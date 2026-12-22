#!/usr/bin/env bash
# Assemble the Rocq compile tree for the proofs (demos/todo/task/proof); tools/grace/rocq-check.sh runs it.
# Made in the second sitting (unit `proof: Task's Complete proved in Rocq, a second sitting with Hydra's coder
# patched`), landed with `proof: the statement is generated, tried on Task's refusals`.
# Hydra's hand-written Coq library is placed at the names it gives itself, one copy each:
# base.v is required as hydra.lib.base by every file that uses it and claims no other name,
# so it goes to hydra/lib/; every other file's header names it hydra.core.lib.<x>, so it goes
# to hydra/core/lib/. Then the printed kernel modules and Task's printed modules, unedited,
# and the files of the proof folder (the generated statements and the hand-written proofs).
#   rocq-assemble.sh <hydra clone> <out dir> <printed coq root>... [-- <hand-written dir or .v file>...]
set -euo pipefail
HYDRA=$(cd "$1" && pwd); mkdir -p "$2"; OUT=$(cd "$2" && pwd); shift 2
LIB=$HYDRA/heads/haskell/src/main/rocq/hydra/lib
rm -rf "$OUT"; mkdir -p "$OUT/hydra/lib" "$OUT/hydra/core/lib"
cp "$LIB/base.v" "$OUT/hydra/lib/base.v"
for f in "$LIB"/*.v; do
  [ "$(basename "$f")" = base.v ] && continue
  head -1 "$f" | grep -q "hydra.core.lib.$(basename "$f" .v) " || { echo "header of $f does not name hydra.core.lib.$(basename "$f" .v)" >&2; exit 1; }
  cp "$f" "$OUT/hydra/core/lib/"
done
while [ $# -gt 0 ]; do
  if [ "$1" = "--" ]; then shift; break; fi
  SRC=$(cd "$1" && pwd)
  (cd "$SRC" && find . -name '*.v' | while read -r v; do mkdir -p "$OUT/$(dirname "$v")"; cp "$v" "$OUT/$v"; done)
  shift
done
for h in "$@"; do if [ -d "$h" ]; then cp "$h"/*.v "$OUT/"; else cp "$h" "$OUT/"; fi; done
printf -- '-Q . ""\n' > "$OUT/_CoqProject"
