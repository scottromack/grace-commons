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
# Deletion Record`; unit `proof: the key check asks about the value the write carries` added the app's third promise, its
# witnesses and its planted bugs shown false, and the two checks below it; unit `proof: the permission gate proved in Rocq
# (Shared Todo)` added the app's permission promise, gate_form.v, for each permission check of each printed step, with its
# planted bugs shown false, and the rules of both promises kept in key_rules.txt). Nothing printed is edited, and the run stops at
# the first difference or refusal.
#
#   tools/grace/rocq-check.sh <hydra> <run dir> [<work dir>] [<atom>...]
#
# <hydra>    a stock Hydra clone at the release tag 0.18.2 (tools/grace/hydra-run.sh); its hand-written Rocq library
#            and the kernel modules' JSON are read there.
# <run dir>  a folder whose node_modules/hydra-kernel/dist is Hydra's TypeScript kernel with that Hydra's Coq
#            coder generated beside it (hydra/rocq/*), and which holds tsx; the driver (hydra-gen-head.ts.txt,
#            its `rocq` target) is copied in for the run and taken out after, under a name of the run's own
#            (.rocq-check-gen-<pid>.ts), so runs sharing one run folder never take each other's driver away.
# <work dir> where the JSON, the printed files and the compile tree go (default: a fresh temporary folder).
# <atom>     task, list, event-log, ordering, permissions, session, actor-identity, profile, credential, notification, assignment, invitation, favorite, due-date, deletion-record or shared-todo (the app's key checks), or all sixteen (the default): the atoms whose proof folders,
#            demos/todo/<atom>/proof, are checked.
# Stand <hydra> and <run dir> up with tools/grace/hydra-run.sh (the recipe, so the run folder cannot be lost again).
#
# It: prints the five kernel modules Hydra's library needs as Rocq, once, and checks them against the one copy in
# Task's proof folder; for each atom, lowers it to Hydra's JSON (lower_types.py, lower_actions.py), prints its three
# modules, checks them against the proof folder's, byte for byte, prints the statements again (rocq_statements.py)
# and checks they are the proof folder's five statement modules (refusals, effects, answers, frames, and the invariants
# kept: unit `proof: the invariants are kept by every action`); assembles one tree (rocq-assemble.sh) with the shared
# proofs (Task's folder: refusal_form.v, call_form.v, invariant_form.v, list_form.v, outcome_form.v, equality.v, and host_laws.v, what the host
# owes) and compiles every file with Rocq in dependency order; finds no `Admitted`, and no
# `Print Assumptions` answer naming hydra_fix or hydra_unreachable. It lists, for each atom, the host's laws its
# statements take as named hypotheses and the hypotheses its atom's invariants owe (no Print Assumptions names
# either: each is a hypothesis of a statement, never an Axiom), and gives its time.
set -euo pipefail
START=$SECONDS
export NODE_OPTIONS="--max-old-space-size=12000 ${NODE_OPTIONS:-}"   # Hydra's Rocq coder runs out of memory on read list's step under the default
export GRACE_ROCQ=1     # lower_actions.py: the Rocq print gives an opaque value a type of many values (a string), not `unit`
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$(cd "$HERE/../.." && pwd)
HYDRA=$(cd "$1" && pwd); RUN=$(cd "$2" && pwd); WORK=${3:-$(mktemp -d)}; mkdir -p "$WORK"; WORK=$(cd "$WORK" && pwd)
shift $(( $# < 3 ? $# : 3 )); ATOMS=${*:-task list event-log ordering permissions session actor-identity profile credential notification assignment invitation favorite due-date deletion-record shared-todo}
DEMO=$ROOT/demos/todo; SHARED=$DEMO/task/proof; KJSON=$HYDRA/dist/json/hydra-kernel/src/main/json
rm -rf "$WORK/kjson" "$WORK/tree"; mkdir -p "$WORK/kjson/hydra/core"
DRIVER=$RUN/.rocq-check-gen-$$.ts; cp "$HERE/hydra-gen-head.ts.txt" "$DRIVER"; trap 'rm -f "$DRIVER"' EXIT
print() { (cd "$RUN" && npx tsx "$DRIVER" --target rocq --json-dir "$1" --output "$2" >/dev/null); }
# An opaque value of the seam (a filter, a query, the app's value) is printed with a type of many values, never `unit`: `unit` has
# one value, so a statement that two such values are the same is true of any two (unit `proof: the key check asks about the value
# the write carries`, step 1a). Looks at what was printed, and so at every file the proof folder is then compared with.
no_unit_value() { if grep -lE '^Definition [A-Za-z]+ : Type := unit\.' "$1"/*.v >/dev/null 2>&1; then echo "rocq-check: $2: a printed seam type stands for an opaque value and is \`unit\`:" >&2; grep -HnE '^Definition [A-Za-z]+ : Type := unit\.' "$1"/*.v >&2; exit 1; fi; }
same() { diff -r "$1" "$2" >/dev/null || { echo "rocq-check: the printed files differ from $2:" >&2; diff -r "$1" "$2" | head -20 >&2; exit 1; }; }

for m in model packaging paths typing util; do cp "$KJSON/hydra/core/$m.json" "$WORK/kjson/hydra/core/"; done
rm -rf "$WORK/printed-kernel"; print "$WORK/kjson" "$WORK/printed-kernel"
same "$WORK/printed-kernel/src/main/rocq/hydra" "$SHARED/printed/hydra"
ROOTS=("$WORK/printed-kernel/src/main/rocq")
HAND=("$SHARED/refusal_form.v" "$SHARED/call_form.v" "$SHARED/equality.v" "$SHARED/host_laws.v" "$SHARED/invariant_form.v" "$SHARED/list_form.v" "$SHARED/outcome_form.v")
for atom in $ATOMS; do
  if [ "$atom" = shared-todo ]; then
    # The app's key checks (unit `proof: the key bond proved once in Rocq (Shared Todo)`): the step module lower_app.py
    # --step-rocq writes as Hydra JSON, printed by stock Hydra's Rocq coder, the statements it prints from the same
    # moves (the key kind's promise, key_form.v's key_kept and key_precedes, for each referential integrity check a
    # printed step makes), and the twins, each check's two planted bugs, printed here and not kept (the proof fails
    # on each: `Fail`).
    APPP=$DEMO/app/proof
    rm -rf "$WORK/json-app" "$WORK/printed-app" "$WORK/statements-app"; mkdir -p "$WORK/json-app" "$WORK/statements-app"
    (cd "$ROOT" && python3 tools/grace/lower_app.py library/apps/shared-todo/index.md --step-rocq "$WORK/json-app" "$WORK/statements-app" >/dev/null)
    print "$WORK/json-app/json-work/json" "$WORK/printed-app"
    for f in shared_todo_seam shared_todo_service shared_todo_runner shared_todo_runner_twins shared_todo_owing; do
      cmp -s "$WORK/printed-app/src/main/rocq/grace/$f.v" "$APPP/printed/grace/$f.v" || { echo "rocq-check: shared-todo: the printed $f.v differs from $APPP/printed/grace/$f.v" >&2; exit 1; }
    done
    no_unit_value "$WORK/printed-app/src/main/rocq/grace" shared-todo
    for f in shared_todo_owed_statements shared_todo_owed_proofs shared_todo_key_statements shared_todo_keys shared_todo_value_statements shared_todo_values shared_todo_bond_statements shared_todo_bonds shared_todo_gate_statements shared_todo_gates twins/shared_todo_bond_twin_statements twins/shared_todo_bond_twins twins/shared_todo_bond_twin_false twins/shared_todo_owed_twin_statements twins/shared_todo_owed_twins twins/shared_todo_twin_statements twins/shared_todo_twins twins/shared_todo_gate_twin_statements twins/shared_todo_gate_twins shared_todo_gate_entry_statements shared_todo_gate_entries twins/shared_todo_gate_entry_twin_statements twins/shared_todo_gate_entry_twins; do
      cmp -s "$WORK/statements-app/$f.v" "$APPP/$f.v" || { echo "rocq-check: shared-todo: the statements printed differ from $APPP/$f.v" >&2; diff "$WORK/statements-app/$f.v" "$APPP/$f.v" | head -20 >&2; exit 1; }
    done
    echo "rocq-check: shared-todo: the step module, the runner and the table of owed calls printed again, the same as the proof folder's five files; $(grep -c '^Theorem' "$APPP/shared_todo_owed_proofs.v") statements of the table proved, $(grep -c '^Theorem' "$APPP/twins/shared_todo_owed_twins.v") planted bugs of it shown false; $(grep -c '^Definition key_' "$APPP/shared_todo_key_statements.v") key statements, $(grep -c '^Definition value_' "$APPP/shared_todo_value_statements.v") value statements ($(grep -c 'key_same ' "$APPP/shared_todo_value_statements.v") key_same, $(grep -c 'key_held ' "$APPP/shared_todo_value_statements.v") key_held), $(grep -c '^Definition reach_' "$APPP/shared_todo_value_statements.v") reached, $(grep -c '^Definition absent_' "$APPP/shared_todo_value_statements.v") able to say absent, $(grep -c '^Definition twin_' "$APPP/twins/shared_todo_twin_statements.v") twins, $(grep -c '_false :' "$APPP/twins/shared_todo_twins.v") shown false, printed again and the same"
    echo "rocq-check: shared-todo: the key bond over the runner's entries printed again, the same as the proof folder's files; $(grep -c '^Definition bond_' "$APPP/shared_todo_bond_statements.v") bond_in_step statements, $(grep -c '^Theorem' "$APPP/shared_todo_bonds.v") proved by bond_proof, $(grep -c '^Definition twin_' "$APPP/twins/shared_todo_bond_twin_statements.v") planted bugs, $(grep -c '^Theorem' "$APPP/twins/shared_todo_bond_twin_false.v") shown false by a computed case (entries_witness.v), $(grep -c '^Goal' "$APPP/twins/shared_todo_bond_twins.v") shown not proved by bond_proof"
    echo "rocq-check: shared-todo: the permission gate printed again, the same as the proof folder's four files; $(grep -c '^Definition gate_.*_ends' "$APPP/shared_todo_gate_statements.v") checks stated in $(grep -c '^Definition gate_.*_known' "$APPP/shared_todo_gate_statements.v") steps ($(grep -c '^Definition gate_.*_asks' "$APPP/shared_todo_gate_statements.v") the need names, asked of the known caller for its scope), $(grep -c '^Theorem' "$APPP/shared_todo_gates.v") theorems, $(grep -c '^Theorem' "$APPP/twins/shared_todo_gate_twins.v") planted bugs shown false"
    # The count of the permission checks (unit `proof: the permission gate is stated over the entries the runner keeps`, step 5): each check is
    # counted once, stated over the entries the runner keeps, stated over the flat step alone (its step has no entry form yet, and the entry file's
    # closing comment names it with that reason) or named; the three add to the checks the two statement files hold between them, read again here
    # from the files and not from the printer's own line, and the run fails where they do not.
    GE=$APPP/shared_todo_gate_entry_statements.v; GF=$APPP/shared_todo_gate_statements.v
    g_all=$({ grep -ohE '^Definition gate_[A-Za-z0-9]+_[0-9]+_ends(_e)? ' "$GF" "$GE" || true; } | sed -E 's/^Definition (gate_[A-Za-z0-9]+_[0-9]+)_ends.*/\1/' | sort -u | wc -l | tr -d ' ')
    g_ent=$(grep -cE '^Definition gate_[A-Za-z0-9]+_[0-9]+_ends_e ' "$GE" || true)
    g_flat=$(grep -c '^(\* flat only: ' "$GE" || true); g_named=$(grep -c '^(\* named: ' "$GE" || true)
    g_steps_all=$({ grep -ohE '^Definition gate_[A-Za-z0-9]+_known(_e)? ' "$GF" "$GE" || true; } | sed -E 's/^Definition (gate_[A-Za-z0-9]+)_known.*/\1/' | sort -u | wc -l | tr -d ' ')
    g_said=$(grep -oE '^\(\* count: [0-9]+ checks in [0-9]+ steps = [0-9]+ over entries \+ [0-9]+ over the flat step alone \+ [0-9]+ named' "$GE" || true)
    [ "$((g_ent + g_flat + g_named))" = "$g_all" ] || { echo "rocq-check: shared-todo: the permission checks fall: $g_ent over the entries + $g_flat over the flat step alone + $g_named named is not the $g_all the statement files hold" >&2; exit 1; }
    [ "$g_said" = "(* count: $g_all checks in $g_steps_all steps = $g_ent over entries + $g_flat over the flat step alone + $g_named named" ] || { echo "rocq-check: shared-todo: the entry statements' count line says \`$g_said\` and the files say $g_all checks in $g_steps_all steps = $g_ent + $g_flat + $g_named" >&2; exit 1; }
    echo "rocq-check: shared-todo: the permission gate over the runner's entries printed again, the same as the proof folder's four files; $g_all checks in $g_steps_all steps = $g_ent stated over the entries + $g_flat over the flat step alone (no entry form yet, each named with its reason) + $g_named named; $(grep -c '^Theorem' "$APPP/shared_todo_gate_entries.v") theorems, $(grep -c '^Theorem' "$APPP/twins/shared_todo_gate_entry_twins.v") planted bugs shown false"
    # The kinds' promises are hand-written once (key_form.v and gate_form.v name the rules of library/bonds.md they state on a `states:` line); the
    # text of each is kept in key_rules.txt, copied from the page here and never typed, and a rule whose text on the page is no
    # longer the kept text fails the run, named. GRACE_KEEP_RULES=1 copies the page's texts again (after the promise is read anew).
    states=""
    for pf in key_form gate_form gate_entries_form; do
      line1=$(grep -oE '\(\* states: [^*]*\*\)' "$APPP/$pf.v" || true)
      [ -n "$line1" ] || { echo "rocq-check: shared-todo: $pf.v names no rule of library/bonds.md on a \`states:\` line" >&2; exit 1; }
      states="$states$(printf '%s\n' "$line1" | sed -E 's/^\(\* states: //; s/ \*\)$//; s/, /\n/g')"$'\n'
    done
    states=$(printf '%s' "$states" | sed '/^$/d' | awk '!seen[$0]++')    # a rule a second promise states again (the entries form's are the flat form's) is kept once
    : > "$WORK/key_rules.txt"
    while IFS= read -r rule; do
      line=$(cat "$ROOT/library/bonds.md" "$ROOT"/library/bonds/*.md 2>/dev/null | grep -E "^$rule: " || true)    # the bonds spec is its pages (tools/grace/spec_pages.py)
      [ -n "$line" ] || { echo "rocq-check: shared-todo: a promise of the app proof folder states $rule, and library/bonds.md has no such rule" >&2; exit 1; }
      printf '%s\n' "$line" >> "$WORK/key_rules.txt"
    done <<< "$states"
    if [ "${GRACE_KEEP_RULES:-}" = 1 ]; then cp "$WORK/key_rules.txt" "$APPP/key_rules.txt"; echo "rocq-check: shared-todo: the texts of $(echo "$states" | paste -sd, - | sed 's/,/, /g') copied from library/bonds.md to key_rules.txt"; fi
    while IFS= read -r rule; do
      kept=$(grep -E "^$rule: " "$APPP/key_rules.txt" || true); now=$(grep -E "^$rule: " "$WORK/key_rules.txt")
      [ "$kept" = "$now" ] || { echo "rocq-check: shared-todo: $rule: the text on library/bonds.md is no longer the text the promise was written from" >&2; echo "  kept: ${kept:-(none)}" >&2; echo "  page: $now" >&2; exit 1; }
    done <<< "$states"
    [ "$(wc -l < "$APPP/key_rules.txt" | tr -d ' ')" = "$(echo "$states" | wc -l | tr -d ' ')" ] || { echo "rocq-check: shared-todo: key_rules.txt keeps a rule no promise states" >&2; exit 1; }
    echo "rocq-check: shared-todo: the promise states $(echo "$states" | paste -sd, - | sed 's/,/, /g'), each as the page has it"
    ROOTS+=("$WORK/printed-app/src/main/rocq"); HAND+=("$APPP" "$APPP/twins")
    continue
  fi
  PAGE=$ROOT/library/atoms/$atom.idd; PROOF=$DEMO/$atom/proof; mod=${atom//-/_}
  rm -rf "$WORK/json-$atom" "$WORK/printed-$atom" "$WORK/statements-$atom"; mkdir -p "$WORK/json-$atom" "$WORK/statements-$atom"
  (cd "$ROOT" && python3 tools/grace/lower_types.py "$PAGE" "$WORK/json-$atom" >/dev/null \
    && python3 tools/grace/lower_actions.py "$PAGE" "$WORK/json-$atom" >/dev/null)
  print "$WORK/json-$atom" "$WORK/printed-$atom"
  PRINTED=$WORK/printed-$atom/src/main/rocq
  no_unit_value "$PRINTED/grace" "$atom"
  same "$PRINTED/grace" "$PROOF/printed/grace"
  echo "rocq-check: $atom: printed $(find "$PRINTED" -name '*.v' | wc -l | tr -d ' ') files, the same as the proof folder's"
  # a folder that holds its one-outcome file has it printed again too, and the file that shows no statement idle
  # (unit `proof: one outcome is one line an action, and an unchanging field prints`)
  OUTCOME=""; ONE=""; [ ! -f "$PROOF/${mod}_one_outcome.v" ] || { OUTCOME="${mod}_one_outcome ${mod}_one_outcome_bites"; ONE=--one-outcome; [ ! -f "$PROOF/${mod}_value_sets.v" ] || OUTCOME="$OUTCOME ${mod}_value_sets"; }
  # the actions whose one outcome the proof leaves open are stated, not proved (tools/grace/outcome_try.py lists them)
  [ ! -f "$PROOF/${mod}_one_outcome_open.txt" ] || ONE="$ONE --open $PROOF/${mod}_one_outcome_open.txt"
  # the statements an action's one outcome stands without, kept by hand with their reasons: the bites file proves each
  [ ! -f "$PROOF/${mod}_one_outcome_idle.txt" ] || ONE="$ONE --idle $PROOF/${mod}_one_outcome_idle.txt"
  (cd "$ROOT" && python3 tools/grace/rocq_statements.py "$PAGE" "$PRINTED" --out-dir "$WORK/statements-$atom" $ONE >/dev/null)
  for f in "${mod}_statements" "${mod}_effect_statements" "${mod}_answer_statements" "${mod}_frame_statements" \
           "${mod}_invariant_statements" $OUTCOME; do
    cmp -s "$WORK/statements-$atom/$f.v" "$PROOF/$f.v" || { echo "rocq-check: the statements printed differ from $PROOF/$f.v" >&2; diff "$WORK/statements-$atom/$f.v" "$PROOF/$f.v" | head -20 >&2; exit 1; }
  done
  echo "rocq-check: $atom: statements printed again, the same as the proof folder's five modules"
  laws=$({ grep -hoE 'host_laws\.[a-z_]+ ' "$PROOF/${mod}_"*statements.v || true; } | sort | uniq -c \
    | awk '{printf "%s%s (%d statement%s)", s, substr($2, 11), $1, ($1 == 1 ? "" : "s"); s=", "}')
  owed=$({ grep -hoE '^\(\* [A-Z][A-Za-z ]* [0-9.]+: .* Owed by the atom' "$PROOF/${mod}_"*statements.v || true; } \
    | sed -E 's/^\(\* ([^:]*):.*/\1/' | sort -u | paste -sd, - | sed 's/,/, /g')
  echo "rocq-check: $atom: the host's laws taken: ${laws:-none}; owed by the atom's invariants: ${owed:-none}"
  kept=$(grep -cE '^Definition [a-z0-9_]+_kept_by_' "$PROOF/${mod}_invariant_statements.v" || true)
  false_=$(cat "$PROOF/${mod}_invariants.v" 2>/dev/null | grep -cE '^Theorem [a-z0-9_]+_not_kept_by_' || true)  # none yet: Ordering
  echo "rocq-check: $atom: $kept statements that an invariant is kept, $false_ of them shown false"
  # the statements no theorem proves or shows false, against the list the folder keeps (unit `proof: no printed statement is
  # false of the printed code, and four open actions close`): a new one fails the run until it is added by hand or proved
  openl=$(cd "$ROOT" && python3 tools/grace/open_statements.py "$PROOF" "$mod") || { echo "rocq-check: $atom: $openl" >&2; exit 1; }
  echo "rocq-check: $atom: statements open: $openl"
  ROOTS+=("$PRINTED"); HAND+=("$PROOF")
  # Event Log's append is the journal bond's `appends` (unit `proof: the journal bond, on Task alone`): the model's file stands
  # in the app's folder, and is read by the Event Log folder's event_log_journal.v
  if [ "$atom" = event-log ]; then HAND+=("$DEMO/app/proof/journal_form.v"); fi
done

"$HERE/rocq-assemble.sh" "$HYDRA" "$WORK/tree" "${ROOTS[@]}" -- "${HAND[@]}"
cd "$WORK/tree"
# Every file is compiled by rocq_run.py (unit `tooling: the proof check runs on every core, and once a unit`): a printed file of
# independent theorems is dealt into parts of three, every file whose needs are done starts at once, on all but two of the
# cores, and the first one Rocq refuses ends the run. The assumptions come out in one order, by file, as the run's own.
n=$(find . -name '*.v' | wc -l | tr -d ' ')
if grep -rlnE --include='*.v' 'Admitted|admit\.' . >/dev/null; then echo "rocq-check: an Admitted stands" >&2; exit 1; fi
python3 "$HERE/rocq_run.py" . "$WORK/assumptions.txt" || exit 1
if grep -qE 'hydra_fix|hydra_unreachable' "$WORK/assumptions.txt"; then echo "rocq-check: a proof rests on hydra_fix or hydra_unreachable" >&2; exit 1; fi
if [ -f runner_form.v ]; then   # the runner's statements over its print (unit `proof: the runner is one printed function, on accept alone`)
  rsec=$(awk '/^== (\.\/)?runner_form\.v$/{f=1;next} /^== /{f=0} f' "$WORK/assumptions.txt")
  closed=$(printf '%s\n' "$rsec" | grep -c 'Closed under the global context' || true)
  axioms=$(printf '%s\n' "$rsec" | grep -oE '^[a-z_]+ :' | sort -u | sed 's/ :$//' | paste -sd, - | sed 's/,/, /g' || true)
  RUNNER="rocq-check: shared-todo: runner_form.v: $closed Print Assumptions closed under the global context; the others rest on ${axioms:-nothing}"
  echo "$RUNNER"
fi
ACCEPTS="rocq-check: $ATOMS: Rocq accepts $n of $n files, no Admitted; Print Assumptions in $WORK/assumptions.txt"
echo "$ACCEPTS"
echo "rocq-check: $((SECONDS - START)) s"
# The record the next unit reads (unit `tooling: the proof check runs on every core, and once a unit`, step 4): this run's last lines, and
# the hash of the tree they were run on, demos/ and tools/grace as git holds them, but for tools/grace/fixtures (the kitchen sink's, which every round's
# commit changes and no step of this check reads). A unit whose base has the same hash and asks for the
# same atoms takes this as its *before* and runs nothing (assets/side.md). A tree with an uncommitted change in either leaves the record as it was,
# and so does a tree that is no git work tree of its own (an export made with `git archive`, a copy): git has no hash for it, the status of
# it is empty, and the record it would write holds the hash of nothing and a blank commit; the check there ends 0 on its own answer.
LAST=${GRACE_LAST_CHECK:-$HOME/Develop/grace-council/rounds/side/last-rocq-check.txt}
top=$(git -C "$ROOT" rev-parse --show-toplevel 2>/dev/null || true)
if [ -n "$top" ] && [ "$(cd "$top" && pwd -P)" = "$(cd "$ROOT" && pwd -P)" ] && [ -d "$(dirname "$LAST")" ] && [ -z "$(git -C "$ROOT" status --porcelain -- demos tools/grace)" ]; then
  { echo "tree: $(git -C "$ROOT" ls-tree -r HEAD -- demos tools/grace | grep -vF "$(printf '\ttools/grace/fixtures/')" | git hash-object --stdin)"
    echo "commit: $(git -C "$ROOT" rev-parse --short HEAD) atoms: $ATOMS"
    [ -z "${RUNNER:-}" ] || echo "$RUNNER"; echo "$ACCEPTS"; echo "rocq-check: $((SECONDS - START)) s"; } > "$LAST.$$" && mv "$LAST.$$" "$LAST"
fi
