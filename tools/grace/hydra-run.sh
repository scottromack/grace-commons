#!/usr/bin/env bash
# Stand up the Hydra run folder the proofs' print needs, so it cannot be lost again (unit `proof: generated checks for
# Ordering`; the folder `grace-scratch/hydra-head-run` that printed Task's, List's and Event Log's Rocq was gone from
# the machine by 2026-12-07). The folder made is what tools/grace/rocq-check.sh takes as <run dir>: Hydra's TypeScript
# kernel, with the TypeScript coder and Hydra's own Rocq coder generated beside it, and tsx to run the driver
# (hydra-gen-head.ts.txt) over it. Nothing in it is edited by hand: every file is generated from the Hydra clone's
# JSON, and the overlay is the clone's own.
#
#   tools/grace/hydra-run.sh <hydra> <run dir>
#
# <hydra>    a stock Hydra clone at the release tag 0.18.2, nothing applied; the tag ships every package's JSON in
#            dist/json, the Rocq coder's (hydra-rocq) among them, so no Haskell build is needed:
#              git clone --depth 1 --branch 0.18.2 https://github.com/CategoricalData/hydra.git
#            rocq-check.sh takes the same clone as its <hydra>.
# <run dir>  a folder to make; it must not exist.
#
# It: installs the npm Hydra packages at 0.18.2 and tsx into <run dir>/gen, the host the driver runs under; runs the
# driver there with GRACE_EMIT_CODER=1 and GRACE_EMIT_ROCQ=1 over <hydra>/dist/json, which prints the kernel, the
# TypeScript coder and the Rocq coder as TypeScript into <run dir>/tree (270 files; 11 minutes alone, 22 beside other runs); copies the clone's
# TypeScript overlay over it; and points <run dir>/node_modules/hydra-kernel/dist at the tree, with tsx beside it.
# Made on 2026-12-07 from grace-scratch/rocq-proof/hydra, the tree came out byte for byte the one the earlier run
# folder pointed at (rocq-proof/rt/typescript), and rocq-check.sh then printed List's and Event Log's proof folders
# again byte for byte, and Ordering's (60 of 60 files).
#
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
HYDRA=$(cd "$1" && pwd); RUN=$2
[ -e "$RUN" ] && { echo "hydra-run: $RUN exists; give a new folder" >&2; exit 1; }
[ "$(git -C "$HYDRA" describe --tags --exact-match HEAD)" = 0.18.2 ] || { echo "hydra-run: $HYDRA is not at the tag 0.18.2" >&2; exit 1; }
[ -z "$(git -C "$HYDRA" status --porcelain)" ] || { echo "hydra-run: $HYDRA is not stock: it has changes" >&2; exit 1; }
START=$SECONDS
mkdir -p "$RUN/gen"; RUN=$(cd "$RUN" && pwd)
(cd "$RUN/gen" && echo '{"name":"hydra-gen","private":true,"type":"module"}' > package.json \
  && npm install --no-package-lock --no-audit --no-fund hydra-kernel@0.18.2 hydra-typescript@0.18.2 tsx@4 >/dev/null)
cp "$HERE/hydra-gen-head.ts.txt" "$RUN/gen/gen.ts"
(cd "$RUN/gen" && GRACE_EMIT_CODER=1 GRACE_EMIT_ROCQ=1 npx tsx gen.ts --target typescript \
  --json-dir "$HYDRA/dist/json/hydra-kernel/src/main/json" --output "$RUN/out" | tail -4)
mv "$RUN/out/src/main/typescript" "$RUN/tree"; rm -rf "$RUN/out"
cp -R "$HYDRA/overlay/typescript/hydra-kernel/src/main/typescript/." "$RUN/tree/"
[ -d "$RUN/tree/hydra/rocq" ] || { echo "hydra-run: the Rocq coder was not printed" >&2; exit 1; }
mkdir -p "$RUN/node_modules/hydra-kernel"
echo '{"name":"hydra-kernel","version":"0.18.2","type":"module"}' > "$RUN/node_modules/hydra-kernel/package.json"
ln -s "$RUN/tree" "$RUN/node_modules/hydra-kernel/dist"
for p in tsx esbuild @esbuild .bin; do ln -s "$RUN/gen/node_modules/$p" "$RUN/node_modules/$p"; done
echo "hydra-run: $RUN stood up in $((SECONDS - START)) s; tools/grace/rocq-check.sh $HYDRA $RUN"
