#!/usr/bin/env bash
# Stand up the Hydra run folder the proofs' print needs, so it cannot be lost again (unit `proof: generated checks for
# Ordering`; the folder `grace-scratch/hydra-head-run` that printed Task's, List's and Event Log's Rocq was gone from
# the machine by 2026-12-07). The folder made is what tools/grace/rocq-check.sh takes as <run dir>: Hydra's TypeScript
# kernel, with the TypeScript coder and Hydra's own Coq coder generated beside it, and tsx to run the driver
# (hydra-gen-head.ts.txt) over it. Nothing in it is edited by hand: every file is generated from the Hydra clone's
# JSON, and the overlay is the clone's own.
#
#   tools/grace/hydra-run.sh <hydra> <run dir>
#
# <hydra>    a Hydra clone at the pin, 1ad7c1b, with demos/todo/task/proof/hydra-coq.patch applied and the Coq coder's
#            JSON made again from the patched sources (below). rocq-check.sh takes the same clone as its <hydra>.
# <run dir>  a folder to make; it must not exist.
#
# It: installs the npm Hydra packages at 0.18.1 and tsx into <run dir>/gen, the host the driver runs under; runs the
# driver there with GRACE_EMIT_CODER=1 and GRACE_EMIT_COQ=1 over <hydra>/dist/json, which prints the kernel, the
# TypeScript coder and the Coq coder as TypeScript into <run dir>/tree (270 files; 11 minutes alone, 22 beside other runs); copies the clone's
# TypeScript overlay over it; and points <run dir>/node_modules/hydra-kernel/dist at the tree, with tsx beside it.
# Made on 2026-12-07 from grace-scratch/rocq-proof/hydra, the tree came out byte for byte the one the earlier run
# folder pointed at (rocq-proof/rt/typescript), and rocq-check.sh then printed List's and Event Log's proof folders
# again byte for byte, and Ordering's (60 of 60 files).
#
# Making the Hydra clone, once (2026-12-02, about two hours, `proof: Task's Complete proved in Rocq, a second sitting`):
#   git clone https://github.com/CategoricalData/hydra.git && git -C hydra checkout 1ad7c1b
#   git -C hydra apply <grace-commons>/demos/todo/task/proof/hydra-coq.patch
#   ghcup install ghc 9.10.2                                   (640 s)
#   heads/java/bin/seed-dist-haskell.sh, with JDK 17            (1373 s)
#   stack build --only-dependencies, in heads/haskell           (604 s, beside the seed)
#   stack build hydra:exe:transform-haskell-dsl-to-json         (1230 s)
#   heads/haskell/bin/transform-haskell-dsl-to-json.sh hydra-coq (1471 s; the coder's JSON is written in the first two
#                                                                minutes, the rest refreshes digests)
# Only the Coq coder's four JSON modules change (dist/json/hydra-coq/.../coq/{coder,generate,language,utils}.json).
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
HYDRA=$(cd "$1" && pwd); RUN=$2
[ -e "$RUN" ] && { echo "hydra-run: $RUN exists; give a new folder" >&2; exit 1; }
[ "$(git -C "$HYDRA" rev-parse --short=7 HEAD)" = 1ad7c1b ] || { echo "hydra-run: $HYDRA is not at 1ad7c1b" >&2; exit 1; }
[ -d "$HYDRA/dist/json/hydra-coq/src/main/json/hydra/coq" ] || { echo "hydra-run: $HYDRA has no Coq coder JSON" >&2; exit 1; }
START=$SECONDS
mkdir -p "$RUN/gen"; RUN=$(cd "$RUN" && pwd)
(cd "$RUN/gen" && echo '{"name":"hydra-gen","private":true,"type":"module"}' > package.json \
  && npm install --no-package-lock --no-audit --no-fund hydra-kernel@0.18.1 hydra-typescript@0.18.1 tsx@4 >/dev/null)
cp "$HERE/hydra-gen-head.ts.txt" "$RUN/gen/gen.ts"
(cd "$RUN/gen" && GRACE_EMIT_CODER=1 GRACE_EMIT_COQ=1 npx tsx gen.ts --target typescript \
  --json-dir "$HYDRA/dist/json/hydra-kernel/src/main/json" --output "$RUN/out" | tail -4)
mv "$RUN/out/src/main/typescript" "$RUN/tree"; rm -rf "$RUN/out"
cp -R "$HYDRA/overlay/typescript/hydra-kernel/src/main/typescript/." "$RUN/tree/"
[ -d "$RUN/tree/hydra/coq" ] || { echo "hydra-run: the Coq coder was not printed" >&2; exit 1; }
mkdir -p "$RUN/node_modules/hydra-kernel"
echo '{"name":"hydra-kernel","version":"0.18.2-head.1ad7c1b","type":"module"}' > "$RUN/node_modules/hydra-kernel/package.json"
ln -s "$RUN/tree" "$RUN/node_modules/hydra-kernel/dist"
for p in tsx esbuild @esbuild .bin; do ln -s "$RUN/gen/node_modules/$p" "$RUN/node_modules/$p"; done
echo "hydra-run: $RUN stood up in $((SECONDS - START)) s; tools/grace/rocq-check.sh $HYDRA $RUN"
