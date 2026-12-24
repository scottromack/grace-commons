#!/usr/bin/env bash
# Print the atoms' Rocq files again and check every proof file (unit `proof: the statement is generated, tried on
# Task's refusals`; List added by `proof: Task's forms tried on List, as they stand`, Event Log by `proof: the forms
# tried on Event Log, as they stand`; the host's laws by `proof: what the host owes is stated; Read's rules; Task with
# Reopen`; Ordering by `proof: generated checks for Ordering`, Permissions by `proof: generated checks for
# Permissions`, Session by `proof: generated checks for Session`, Actor Identity by `proof: generated checks for Actor
# Identity`, Profile by `proof: generated checks for Profile`, Credential by `proof: generated checks for
# Credential`, Notification by `proof: generated checks for Notification`, Assignment by `proof: generated checks for
# Assignment`, Invitation by `proof: generated checks for Invitation`, Favorite by `proof: generated checks for
# Favorite`, Due Date by `proof: generated checks for Due Date`, Deletion Record by `proof: generated checks for
# Deletion Record`). Nothing printed is edited, and the run stops at
# the first difference or refusal.
#
#   tools/grace/rocq-check.sh <hydra> <run dir> [<work dir>] [<atom>...]
#   ROCQ_FORMS=skip tools/grace/rocq-check.sh ...   (before tools/grace/rocq_forms.py tries the form's name again)
#
# <hydra>    a stock Hydra clone at the release tag 0.18.2 (tools/grace/hydra-run.sh); its hand-written Rocq library
#            and the kernel modules' JSON are read there.
# <run dir>  a folder whose node_modules/hydra-kernel/dist is Hydra's TypeScript kernel with that Hydra's Coq
#            coder generated beside it (hydra/rocq/*), and which holds tsx; the driver (hydra-gen-head.ts.txt,
#            its `rocq` target) is copied in for the run and taken out after.
# <work dir> where the JSON, the printed files and the compile tree go (default: a fresh temporary folder).
# <atom>     task, list, event-log, ordering, permissions, session, actor-identity, profile, credential, notification, assignment, invitation, favorite, due-date or deletion-record, or all fifteen (the default): the atoms whose proof folders,
#            demos/todo/<atom>/proof, are checked.
# Stand <hydra> and <run dir> up with tools/grace/hydra-run.sh (the recipe, so the run folder cannot be lost again).
#
# It: prints the five kernel modules Hydra's library needs as Rocq, once, and checks them against the one copy in
# Task's proof folder; for each atom, lowers it to Hydra's JSON (lower_types.py, lower_actions.py), prints its three
# modules, checks them against the proof folder's, byte for byte, prints the statements again (rocq_statements.py)
# and checks they are the proof folder's five statement modules (refusals, effects, answers, frames, and the invariants
# kept: unit `proof: the invariants are kept by every action`) and its module of proofs by the form's name, one for
# each open statement Rocq does not refuse, each the one line `by_form` (forms.v) (<atom>_form_proofs.v, from <atom>_form_refused.tsv: unit `proof: the form's
# name printed for every open statement`; ROCQ_FORMS=skip leaves that module out, for tools/grace/rocq_forms.py's run
# that prints it again); assembles one tree (rocq-assemble.sh) with the shared
# proofs (Task's folder: refusal_form.v, call_form.v, invariant_form.v, forms.v, the order the forms are tried in,
# equality.v, and host_laws.v, what the host owes) and compiles every file with Rocq in dependency order; finds no `Admitted`, and no
# `Print Assumptions` answer naming hydra_fix or hydra_unreachable. It lists, for each atom, the host's laws its
# statements take as named hypotheses and the hypotheses its atom's invariants owe (no Print Assumptions names
# either: each is a hypothesis of a statement, never an Axiom), and gives its time.
set -euo pipefail
START=$SECONDS
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd)
HYDRA=$(cd "$1" && pwd); RUN=$(cd "$2" && pwd); WORK=${3:-$(mktemp -d)}; mkdir -p "$WORK"; WORK=$(cd "$WORK" && pwd)
shift $(( $# < 3 ? $# : 3 )); ATOMS=${*:-task list event-log ordering permissions session actor-identity profile credential notification assignment invitation favorite due-date deletion-record}
DEMO=$ROOT/demos/todo; SHARED=$DEMO/task/proof; KJSON=$HYDRA/dist/json/hydra-kernel/src/main/json
rm -rf "$WORK/kjson" "$WORK/tree"; mkdir -p "$WORK/kjson/hydra/core"
DRIVER=$RUN/.rocq-check-gen.ts; cp "$HERE/hydra-gen-head.ts.txt" "$DRIVER"; trap 'rm -f "$DRIVER"' EXIT
print() { (cd "$RUN" && npx tsx "$DRIVER" --target rocq --json-dir "$1" --output "$2" >/dev/null); }
same() { diff -r "$1" "$2" >/dev/null || { echo "rocq-check: the printed files differ from $2:" >&2; diff -r "$1" "$2" | head -20 >&2; exit 1; }; }

for m in model packaging paths typing util; do cp "$KJSON/hydra/core/$m.json" "$WORK/kjson/hydra/core/"; done
rm -rf "$WORK/printed-kernel"; print "$WORK/kjson" "$WORK/printed-kernel"
same "$WORK/printed-kernel/src/main/rocq/hydra" "$SHARED/printed/hydra"
ROOTS=("$WORK/printed-kernel/src/main/rocq")
HAND=("$SHARED/refusal_form.v" "$SHARED/call_form.v" "$SHARED/equality.v" "$SHARED/host_laws.v" "$SHARED/invariant_form.v"
      "$SHARED/forms.v")
for atom in $ATOMS; do
  PAGE=$ROOT/library/atoms/$atom.idd; PROOF=$DEMO/$atom/proof; mod=${atom//-/_}
  rm -rf "$WORK/json-$atom" "$WORK/printed-$atom" "$WORK/statements-$atom"; mkdir -p "$WORK/json-$atom" "$WORK/statements-$atom"
  (cd "$ROOT" && python3 tools/grace/lower_types.py "$PAGE" "$WORK/json-$atom" >/dev/null \
    && python3 tools/grace/lower_actions.py "$PAGE" "$WORK/json-$atom" >/dev/null)
  print "$WORK/json-$atom" "$WORK/printed-$atom"
  PRINTED=$WORK/printed-$atom/src/main/rocq
  same "$PRINTED/grace" "$PROOF/printed/grace"
  echo "rocq-check: $atom: printed $(find "$PRINTED" -name '*.v' | wc -l | tr -d ' ') files, the same as the proof folder's"
  (cd "$ROOT" && python3 tools/grace/rocq_statements.py "$PAGE" "$PRINTED" --out-dir "$WORK/statements-$atom" \
    --proofs "$PROOF" >/dev/null)
  for f in "${mod}_statements" "${mod}_effect_statements" "${mod}_answer_statements" "${mod}_frame_statements" \
           "${mod}_invariant_statements"; do
    cmp -s "$WORK/statements-$atom/$f.v" "$PROOF/$f.v" || { echo "rocq-check: the statements printed differ from $PROOF/$f.v" >&2; diff "$WORK/statements-$atom/$f.v" "$PROOF/$f.v" | head -20 >&2; exit 1; }
  done
  echo "rocq-check: $atom: statements printed again, the same as the proof folder's five modules"
  # the proofs by the form's name (unit `proof: the form's name printed for every open statement`): printed again
  # from the folder's record of what Rocq refuses (tools/grace/rocq_forms.py), and compiled with the rest below
  f=${mod}_form_proofs
  if [ "${ROCQ_FORMS:-}" = skip ]; then
    echo "rocq-check: $atom: ROCQ_FORMS=skip: the proofs by the form's name are neither compared nor compiled"
  elif [ -f "$WORK/statements-$atom/$f.v" ] || [ -f "$PROOF/$f.v" ]; then
    cmp -s "$WORK/statements-$atom/$f.v" "$PROOF/$f.v" || { echo "rocq-check: the proofs by the form's name printed differ from $PROOF/$f.v (tools/grace/rocq_forms.py prints them)" >&2; diff "$WORK/statements-$atom/$f.v" "$PROOF/$f.v" 2>&1 | head -20 >&2; exit 1; }
    echo "rocq-check: $atom: proofs by the form's name printed again, the same as the folder's: $(grep -c '^Theorem' "$PROOF/$f.v") proved, $(grep -c '^(\* [a-z0-9_]*: Rocq refuses' "$PROOF/$f.v") that Rocq refuses"
  fi
  laws=$({ grep -hoE 'host_laws\.[a-z_]+ ' "$PROOF/${mod}_"*statements.v || true; } | sort | uniq -c \
    | awk '{printf "%s%s (%d statement%s)", s, substr($2, 11), $1, ($1 == 1 ? "" : "s"); s=", "}')
  owed=$({ grep -hoE '^\(\* [A-Z][A-Za-z ]* [0-9.]+: .* Owed by the atom' "$PROOF/${mod}_"*statements.v || true; } \
    | sed -E 's/^\(\* ([^:]*):.*/\1/' | sort -u | paste -sd, - | sed 's/,/, /g')
  echo "rocq-check: $atom: the host's laws taken: ${laws:-none}; owed by the atom's invariants: ${owed:-none}"
  kept=$(grep -cE '^Definition [a-z0-9_]+_kept_by_' "$PROOF/${mod}_invariant_statements.v" || true)
  false_=$(cat "$PROOF/${mod}_invariants.v" 2>/dev/null | grep -cE '^Theorem [a-z0-9_]+_not_kept_by_' || true)  # none yet: Ordering
  echo "rocq-check: $atom: $kept statements that an invariant is kept, $false_ of them shown false"
  ROOTS+=("$PRINTED"); HAND+=("$PROOF")
done

"$HERE/rocq-assemble.sh" "$HYDRA" "$WORK/tree" "${ROOTS[@]}" -- "${HAND[@]}"
cd "$WORK/tree"
[ "${ROCQ_FORMS:-}" = skip ] && rm -f ./*_form_proofs.v
n=0; : > "$WORK/assumptions.txt"
for f in $(rocq dep -Q . "" -sort $(find . -name '*.v')); do
  out=$(rocq compile -Q . "" "$f" 2>&1) || { echo "rocq-check: Rocq refused $f" >&2; echo "$out" >&2; exit 1; }
  [ -n "$out" ] && printf '== %s\n%s\n' "$f" "$out" >> "$WORK/assumptions.txt"
  n=$((n + 1))
done
if grep -rlnE --include='*.v' 'Admitted|admit\.' . >/dev/null; then echo "rocq-check: an Admitted stands" >&2; exit 1; fi
if grep -qE 'hydra_fix|hydra_unreachable' "$WORK/assumptions.txt"; then echo "rocq-check: a proof rests on hydra_fix or hydra_unreachable" >&2; exit 1; fi
echo "rocq-check: $ATOMS: Rocq accepts $n of $n files, no Admitted; Print Assumptions in $WORK/assumptions.txt"
echo "rocq-check: $((SECONDS - START)) s"
