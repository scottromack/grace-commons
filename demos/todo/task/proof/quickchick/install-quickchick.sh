#!/usr/bin/env bash
# Install QuickChick for the Rocq the proof path uses (Homebrew's rocq 9.3.0, OCaml 5.5.2), into a prefix of its own;
# nothing system-wide but two Homebrew packages, dune and menhir (unit `proof: QuickChick hunts broken cases in
# Task's generated statements`). opam is not used: no QuickChick release supports Rocq 9.3, so QuickChick's master
# is built from source against Homebrew's Rocq, with its dependencies.
#
#   demos/todo/task/proof/quickchick/install-quickchick.sh <prefix> [<source dir>]
#
# Then QC_PREFIX=<prefix> for run.sh. What is built, each at the commit it was tried at:
#   cppo and ocamlbuild (QuickChick's build tools); coq-ext-lib and rocq-simple-io (its libraries);
#   mathcomp 1.19.0's ssreflect files QuickChick imports (ssreflect ssrfun ssrbool eqtype ssrnat seq div and the
#     two they need): mathcomp 2 needs Hierarchy Builder and Elpi, which opam alone builds, and 1.19.0, the last
#     without them, compiles under Rocq 9.3 with one pattern made explicit (eqtype.v) and two proofs of seq.v that
#     Rocq 9.3's rewriting no longer closes admitted (filter_undup, eq_count_undup): mathcomp-1.19-rocq-9.3.patch.
#     QuickChick runs those functions and never these two lemmas; no Grace proof imports mathcomp.
#   QuickChick master, with quickchick-rocq-9.3.patch: the plugin names Rocq's findlib packages (rocq-runtime, no
#     longer coq-core), its Compat module is built and packed, and a derived function over a type that is not
#     recursive (every record Hydra prints) is declared a Definition, since Rocq 9.3 refuses a structural Fixpoint
#     there.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
P=$(mkdir -p "$1" && cd "$1" && pwd); SRC=${2:-$P/src}; mkdir -p "$SRC"
brew list dune >/dev/null 2>&1 || brew install dune
brew list menhir >/dev/null 2>&1 || brew install menhir
export PATH=$P/bin:$PATH OCAMLPATH=$P/lib:$(ocamlfind printconf destdir) ROCQPATH=$P/lib/coq/user-contrib
fetch() {  # <dir> <repo> <commit>
  [ -d "$SRC/$1" ] || git clone -q "$2" "$SRC/$1"
  git -C "$SRC/$1" fetch -q origin "$3" 2>/dev/null || true
  git -C "$SRC/$1" checkout -q "$3"
}
fetch cppo https://github.com/ocaml-community/cppo.git fe1e27112d34fd9a7f68f268508663d436d41ac6
fetch ocamlbuild https://github.com/ocaml/ocamlbuild.git c6f243c576af7ea4fde960ede5437a175e2c24ac
fetch coq-ext-lib https://github.com/coq-community/coq-ext-lib.git ae7d0b82489de0f67ab82203657922f3b04b9278
fetch coq-simple-io https://github.com/Lysxia/coq-simple-io.git 5037a42b651d24ff37ee46b4a44ea08029c1f8b6
fetch mathcomp-1.19 https://github.com/math-comp/math-comp.git f7528eb05b49bca45fb07e274021a8c4a3200efb
fetch QuickChick https://github.com/QuickChick/QuickChick.git b294d6b8241ff1edc81e76c084d767ecc8a23ef8

(cd "$SRC/cppo" && dune build -p cppo @install && dune install -p cppo --prefix "$P")
(cd "$SRC/ocamlbuild" && make configure OCAMLBUILD_PREFIX="$P" OCAMLBUILD_BINDIR="$P/bin" OCAMLBUILD_LIBDIR="$P/lib" \
   OCAMLBUILD_MANDIR="$P/man" >/dev/null && make -j8 >/dev/null && make install >/dev/null)
(cd "$SRC/coq-ext-lib" && make -j8 theories >/dev/null && make install COQLIBINSTALL="$P/lib/coq/user-contrib" >/dev/null)
(cd "$SRC/coq-simple-io" && dune build -p rocq-simple-io @install && dune install -p rocq-simple-io --prefix "$P")
(cd "$SRC/mathcomp-1.19" && git checkout -q -- . && git apply "$HERE/mathcomp-1.19-rocq-9.3.patch"
 cd mathcomp/ssreflect && D=$P/lib/coq/user-contrib/mathcomp/ssreflect && mkdir -p "$D"
 for f in ssrnotations ssrmatching ssreflect ssrfun ssrbool eqtype ssrnat seq div; do
   rocq compile -w -all -R . mathcomp.ssreflect "$f.v"; cp "$f.v" "$f.vo" "$f.glob" "$D/"
 done)
(cd "$SRC/QuickChick" && git checkout -q -- . && git apply "$HERE/quickchick-rocq-9.3.patch" \
 && make compat >/dev/null && coq_makefile -f _CoqProject -o Makefile.coq >/dev/null 2>&1 \
 && make -f Makefile.coq -j8 >/dev/null 2>&1 \
 && make -f Makefile.coq install COQLIBINSTALL="$P/lib/coq/user-contrib" COQPLUGININSTALL="$P/lib" >/dev/null)
echo "install-quickchick: QuickChick installed in $P; run.sh takes QC_PREFIX=$P"
