#!/usr/bin/env bash
# The build of an earlier commit, started as the Dockerfile starts one, on the store the run holds (XTDB_PORT, GRACE_STORE).
#
#   bash e2e/old-build.sh <commit>      from demos/todo; PORT names the port; the checkout is kept under $E2E_SCRATCH
#
# The live build changes at each deploy, so the commit is the one argument: the last commit of main before the release now
# live (`git log -1 --before=<its time> main`). The commit's own demos/todo is exported (no .git, nothing of this tree),
# given today's installed packages and its own stylesheet, and run in the foreground as `bun screen/serve.ts`.
set -euo pipefail
commit="${1:?usage: old-build.sh <commit>}"
here="$(cd "$(dirname "$0")/.." && pwd)"
root="${E2E_REPO:-$(git -C "$here" rev-parse --show-toplevel)}"   # E2E_REPO: the repository, where this copy is no checkout of it
sha="$(git -C "$root" rev-parse --short=10 "$commit")"
scratch="${E2E_SCRATCH:-${TMPDIR:-/tmp}/grace-e2e-old}/$sha"
if [ ! -f "$scratch/demos/todo/screen/serve.ts" ]; then
  rm -rf "$scratch"; mkdir -p "$scratch"
  git -C "$root" archive "$sha" demos/todo | tar -x -C "$scratch"
fi
cd "$scratch/demos/todo"
[ -e node_modules ] || ln -s "$here/node_modules" node_modules
[ -f screen/screen.built.css ] || npx tailwindcss -i screen/screen.css -o screen/screen.built.css --minify >/dev/null 2>&1
exec bun screen/serve.ts
