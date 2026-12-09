# CQL

The Categorical Query Language (categoricaldata.net), the open-source Java release, for the trial
of an app as a schema colimit (`tools/grace/cql_colimit.py`; unit `proof: Shared Todo as a CQL
colimit — the solo half`).

- **Version:** release `20261124` of github.com/CategoricalData/CQL (`Implementation-Version:
  20261124` in the jar's manifest), the newest release at least two weeks old when it was installed
  on 2026-12-09.
- **Checksum:** `cql.jar` sha256 `ee2e98ceb5e0d74a0fd634930670d8fc5945ad115b6c27322bc31aa94a5b1627`,
  the digest GitHub publishes for the release asset.
- **Not committed:** the jar is 103 MB, over GitHub's 100 MB limit for one file, so unlike
  `tools/alloy/alloy.jar` it is ignored by git and fetched: `tools/cql/fetch.sh` downloads it and
  refuses any other checksum.
- **Java:** 17 (`JAVA_HOME=/opt/homebrew/opt/openjdk@17` on the Mac).
- **Headless:** the jar's main class is the IDE, and its `AqlCmdLine` prints only queries, so
  `CqlPrint.java` runs a program the way `AqlCmdLine` does and prints every object CQL computed
  (`== <kind> <name>`, then CQL's own text of it). `cql_colimit.py` compiles it on first use
  (`javac -cp cql.jar -d tools/cql tools/cql/CqlPrint.java`).
