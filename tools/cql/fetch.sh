#!/bin/sh
# Fetches CQL's release jar into tools/cql/cql.jar and checks it against the pinned sha256.
# The jar (103 MB) is over GitHub's 100 MB file limit, so it is pinned here, not committed as
# tools/alloy/alloy.jar is. Version and checksum: tools/cql/README.md.
set -eu
VERSION=20261124
SHA256=ee2e98ceb5e0d74a0fd634930670d8fc5945ad115b6c27322bc31aa94a5b1627
DIR=$(cd "$(dirname "$0")" && pwd)
JAR="$DIR/cql.jar"
if [ -f "$JAR" ] && [ "$(shasum -a 256 "$JAR" | cut -d' ' -f1)" = "$SHA256" ]; then
  echo "cql.jar $VERSION already here"; exit 0
fi
curl -fsSL -o "$JAR.part" "https://github.com/CategoricalData/CQL/releases/download/$VERSION/cql.jar"
GOT=$(shasum -a 256 "$JAR.part" | cut -d' ' -f1)
if [ "$GOT" != "$SHA256" ]; then
  rm -f "$JAR.part"; echo "cql.jar: sha256 $GOT, want $SHA256" >&2; exit 1
fi
mv "$JAR.part" "$JAR"
echo "cql.jar $VERSION fetched, sha256 checked"
