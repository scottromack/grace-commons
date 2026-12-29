# QuickChick over Task's generated statements

Unit `proof: QuickChick hunts broken cases in Task's generated statements` (rewrite.md; Scott, 2026-12-06 3:37 PM
Central: "we need the good part of alloy without the hand writing part"). A trial in a scratch clone: no page
changes, no round owed. Everything here is rerun by `run.sh` in this folder.

## 1. The install

The proof path's Rocq is Homebrew's: rocq 9.3.0, compiled with OCaml 5.5.2 (with ocaml-findlib 1.9.8 and ocaml-zarith
1.14). opam is not installed and was not used. QuickChick was built from source against that Rocq, into a prefix of
its own; the only system-wide change is two Homebrew packages, dune 3.25.0 and menhir 20260209 (a first try also put
ocamlbuild's manual page in Homebrew's OCaml folder; it was taken out, and the script installs it into the prefix).
`install-quickchick.sh <prefix>` does it all again from nothing in under two minutes (checked into a fresh prefix).

- QuickChick's master at b294d6b8, which carries its adaptations to Rocq since the 2.2.0 release (2026-05-25). No
  release was tried. Master builds against Rocq 9.3 only with three changes (quickchick-rocq-9.3.patch): the plugin
  names Rocq's findlib packages (`rocq-runtime.plugins.*`, no longer `coq-core.plugins.*`); its Compat module is
  built and packed into the plugin; and a derived printer, shrinker or generator over a type that is not recursive is
  declared a Definition, since Rocq 9.3 refuses a structural Fixpoint over such a type and QuickChick's derivation
  emits one.
  Every record Hydra prints is such a type, so without that change no derivation over Task's types succeeds.
- QuickChick's dependencies, each from source at the commit named in the script: cppo and ocamlbuild (build tools),
  coq-ext-lib and rocq-simple-io (libraries).
- mathcomp. QuickChick imports mathcomp's ssreflect library. mathcomp 2 needs Hierarchy Builder and Elpi, which only
  opam builds with ease; mathcomp 1.19.0, the last without them, compiles the nine files QuickChick needs under
  Rocq 9.3 with one pattern made explicit (eqtype.v) and two lemmas of seq.v admitted, whose proofs Rocq 9.3's
  rewriting no longer closes (`filter_undup`, `eq_count_undup`; mathcomp-1.19-rocq-9.3.patch). QuickChick runs
  mathcomp's functions and never these two lemmas, and no Grace proof imports mathcomp, so nothing proved rests on
  them; but it is an admitted lemma in the test toolchain, and an opam install with mathcomp 2 would remove it.

Getting there took about 30 minutes of trying, inside the 45 the unit allowed.

## 2. How a statement becomes a test

`tools/grace/rocq_quickchick.py` reads the five modules rocq_statements.py printed for Task and makes each statement a
QuickChick test of the same meaning; nothing about a rule is written a second time. A statement is
`forall <binders>, <hypotheses> -> <conclusion>`, a Prop QuickChick cannot run as it stands: its hypotheses would
almost never hold of random values, and `forall`, `exists` and `In` inside it are not decidable by QuickChick's
classes. So each construct is read once, by form:

- A binder a hypothesis pins takes exactly the values that can meet it: the addressed record
  (`read_tasks reads = before ++ task :: after`) every split of the read's tasks; a key equal to a record's field
  (`task_taskId task = taskId`) that one value; an answer read out of the call (`... = inr out`) the one answer; a
  member (`In that (read_tasks reads)`) each member. This is no generator: the statement says forall, and these are
  the only values its hypotheses let through.
- Every other binder is generated. A generated case no pinned binding meets is a discard; otherwise the test passes
  when every binding that meets the hypotheses meets the conclusion.
- Inside a proposition, `forall` and `exists` range over the members their body names, `/\`, `\/`, `~`, `->` are the
  boolean ones, `=` and `<>` are QuickChick's decidable equality, derived for every printed type.
- A record binder no hypothesis pins (Operation 46 and 68's task) ranges over the read's records of its type: a
  counterexample among them is one for every record.
- A host law the statement takes (`host_laws.blank_not_malformed`, two statements) is not decided: the runtime is
  built to honour it, and every run checks it on every string the generator draws ("host laws on the pool: hold").
- The invariants (Identity 5, Invariant 6.1, 7.1, 7.2, 7.3) become boolean predicates the same way.

Generators. Derived by QuickChick (`QCDerive (Arbitrary, Show)`) for every type the printed modules declare but the
runtime: Task, TaskState, Read, Write, Event and the outcomes and refusals. Written by hand, in task_gen.v, where a
type defeats derivation, with why there:

- string: QuickChick ships no generator for string or ascii, and one drawing random characters would make two task
  ids almost never the same and a description almost never blank. Strings are drawn from a pool of twelve chosen so
  each distinction the page draws is in it: blank and not, malformed and not ("#"), the same text once trimmed
  (" a", "a "), letter case kept ("A"), and instants that order ("0" to "3").
- The runtime: a record of functions, which derivation cannot draw, under host laws no test decides. It is drawn as a
  derived record of three small numbers (the two caps and the default window) and built the way a lawful host would:
  blank is white space alone, malformed is a "#", normalizing trims both ends and keeps case (Description 1, Term
  matches; normal form C is the identity on a pool with no marks), the window start is now less the window.
- unit, the argument a printed constructor carries when it carries none: QuickChick ships no generator or printer
  for it, and its one value is both.

Hydra's two universal tests, `hydra_eq` and `hydra_compare`, are axioms in Rocq; extracted, they are OCaml's
structural equality and order, which equality.v's trusted statements say they are on strings and whole numbers.

## 3. Statements run

All 118 statements the printer gives for Task today, from all five modules: 37 refusals, 28 effects, 11 answers,
7 frames and 35 invariants kept by an action. The reading left none unstated.

## 4. Counterexamples on the printed code

Four, and no new one: they are the four Task statements the proof unit `proof: the invariants are kept by every
action` (3a709b06) already showed false in Rocq (task_invariants.v). QuickChick found each within seven tests, in
under a fifth of a second, with no hand-built witness. Each below with its rule and the case QuickChick drew
(a run with `QC_SIZE=2`, so the read holds at most two tasks; the runtime is the instant's own key, so instants
order as strings):

- Invariant 7.1, kept by [Edit]: "IF last edit instant DOES NOT EQUAL blank THEN last edit instant MUST NOT PRECEDE
  addition instant." Now is "2"; the task with id " " was added at "a"; [Edit] changes its description and stamps
  the last edit instant "2", which precedes "a".
- Invariant 7.2, kept by [Complete]: "IF completion instant DOES NOT EQUAL blank THEN completion instant MUST NOT
  PRECEDE addition instant." Now is "#"; the pending task "2" was added at "0"; [Complete] stamps "#", which
  precedes "0".
- Invariant 7.3, kept by [Complete]: "IF last edit instant DOES NOT EQUAL blank AND completion instant DOES NOT EQUAL
  blank THEN completion instant MUST NOT PRECEDE last edit instant." Now is "2"; the pending task "A" was last
  edited at "A"; [Complete] stamps "2", which precedes "A".
- Invariant 7.3, kept by [Edit] (the same rule). Now is "a "; the pending task "a" was last edited at " a" and
  carries a completion instant "#", which does not precede it; [Edit] stamps the last edit instant "a ", and the
  completion instant "#" now precedes it.

The first three were the page finding the proofs reported when this was written: the call stamps the clock's reading,
and no rule said the clock never goes back (page finding 104). Since 2026-12-29 something holds the clock: Execution
Contract Logic confinement 24 says a reading taken after a call's database read is no earlier than an instant the read
holds that a call stamped as its own reading, Term now cites it, and the statement printer states each of the three under
it as the named hypothesis `host_laws.clock_never_back` (host_laws.v, law 5), so they are proved of the printed code
(task_invariants.v). The fourth held only on a read the actions never reach, a pending task carrying a completion
instant, which Invariant 7.3 alone does not rule out; State 14 rules it out, [Edit]'s statement takes it as holding of
the read, and each of the eight actions that writes keeps it. What is said above is what the run found then: none of the
four was against the build.

## 5. The twins: 25 of 29 matched

The unit counts 40: library/atoms/models holds 40 task-buggy files, which are 29 twins, 18 Alloy (.als) and 11 TLA+
(.tla), and the 11 TLC configurations (.cfg) of the TLA+ ones. Each twin's header names one fault (INJECTED DEFECT)
and the property it breaks (BREAKS). plants.py plants each fault in a copy of printed/grace/task_service.v, the
Hydra-printed Rocq the statements are about, as the smallest edit that does what the header says; one twin at a
time, every statement run again. A twin is matched when a statement that passes on the printed code fails on the
twin, with a counterexample. Where the twin's fault takes a value "the business caller sent", the printed call has no
such input, so the plant takes one the call does carry (the note, the completer, the new note).

| Twin | Model | Fault as planted | Caught by (tests to the counterexample) |
|---|---|---|---|
| add-blank-unguarded | als | Add's blank test on the normalized description reads false | description_4 (1) |
| add-cap-on-normalized | als | Add's cap test measures the normalized description | description_5 (15) |
| add-compares-raw | als | Add's duplicate search compares the description as the call carries it | operation_4 (3), operation_60 (1), invariant_6_1_kept_by_add (74) |
| add-duplicate-unguarded | als | Add's duplicate search finds nothing | operation_4 (1), operation_60 (1), invariant_6_1_kept_by_add (74) |
| add-pending-only | als | not planted: the page's Term active set now reads pending only, which is what the printed code does | unmatched |
| add-reuses-deleted-id | als | Add takes the id of the first task the read holds carrying the normalized description, removed or not | unmatched |
| add-stamps-caller-instant | als | Add stamps the addition instant from the note the call carries, a value the caller sent | state_5 (1) |
| add-stores-raw | als | Add's new task carries the description as the call carries it | operation_1 (17) |
| add-takes-caller-id | als | Add's new task carries the note the call carries as its id, a value the caller sent | unmatched |
| complete-adds-done | als | Complete writes the task done and writes it again as it found it, pending | state_7 (1), operation_17 (1), operation_41 (1) |
| complete-stamps-caller-instant | als | Complete stamps the completion instant from the completer the call carries | state_7 (1) |
| complete-unstamped | als | Complete's task carries no completion instant | state_7 (1) |
| edit-blank-unguarded | als | Edit's blank test on the normalized new description reads false | operation_32 (1) |
| edit-cap-unchecked | als | Edit's cap test reads false | operation_33 (1) |
| edit-done-unguarded | als | Edit's done test reads false | operation_8 (1) |
| edit-duplicate-unguarded | als | Edit's duplicate test reads false | operation_9 (1) |
| edit-fields-dropped | als | Edit's changed task carries the normalized new description and the last edit instant and nothing it found: no note, no instants, a blank id and list id, the state pending | operation_80 (1), invariant_6_1_kept_by_edit (55) |
| edit-stamps-caller-instant | als | Edit stamps the last edit instant from the new note the call carries | state_6 (1) |
| add-case-folded | tla | Add's duplicate search compares both sides lower-cased (Hydra's toLower) | state_5 (1439), operation_48_add (1545), operation_1 (222), operation_2 (405), operation_38 (628), operation_77 (378) |
| add-remembers-deleted | tla | Add's duplicate search keeps removed tasks | state_5 (14), operation_48_add (141), operation_1 (39), operation_2 (17), operation_38 (81), operation_77 (51), operation_4 (84) |
| add-reuses-freed-id | tla | Add takes the id of a removed task of the list when the read holds one | unmatched |
| complete-leaves-pending | tla | Complete's task keeps the state it found | operation_17 (1) |
| complete-renumbers | tla | Complete's task carries the allocated id | operation_83 (1) |
| complete-toggles | tla | Complete's not-pending test reads false, and a done task goes back to pending | operation_16 (1) |
| delete-done-keeps | tla | Delete stamps no removal instant on a done task | operation_19 (1) |
| edit-always-stamps | tla | Edit's kept task carries the last edit instant now | operation_12 (40) |
| edit-renumbers | tla | Edit's changed task carries the allocated id | invariant_6_1_kept_by_edit (2) |
| edit-restamps-addition | tla | Edit's changed task carries the addition instant now | invariant_7_2_kept_by_edit (7) |
| read-sweeps-done | tla | Read writes a take out for every done task of the list | operation_30 (20) |

The four unmatched, and why:

- add-pending-only: not planted, since there is nothing to plant. The twin reads the active set as pending and done
  (as task.als does: "two units in the active set, pending or done"); the page's Term active set now reads "whose
  task state EQUALS pending", which is what the printed code does. Its fault is the page's rule today. None of the
  three reasons the unit names: the twin is stale, and it is for Scott to rule no loss.
- add-reuses-deleted-id, add-takes-caller-id, add-reuses-freed-id: no statement covers the rule. Each gives a new
  task an id that is not the one the seam allocated: a description's old id, a value the caller sent, a removed
  task's id. The rules they break are Identity 4 ("[Add] MUST NOT take a task id from the business caller"), which
  the printer leaves unstated ("the verb 'take' is no effect verb"), Identity 6 (a task not identified by its
  description), not stated either, and Identity 5 ("The atom MUST NOT reuse a task id"), which is stated only as a
  property of one read: no two records share a task id. A store that puts a record by its key keeps that property
  whatever id a call writes, since the old record under the id is replaced; the reuse is visible only across two
  reads, which the old models kept (every unit ever made) and the one-read statements do not. A rerun of the three
  at ten times the budget on the 18 statements about Add and Edit found nothing either, with Identity 5 kept by
  [Add] met by 38,877 cases, Invariant 6.1 kept by [Add] by 70,009 and Operation 1 by 70,384: no generator is
  short of the case; no statement says it.

Two matches are weaker than the rest and are named here so that parity is not read into them. edit-renumbers and
edit-restamps-addition break rules no statement states (Invariant 8.3, "[Edit] MUST NOT change the task id", and
Invariant 5.2, "[Edit] MUST NOT change a field other than description, note and last edit instant"; the printer
reports both as transitions, "a rule between two versions of the records"). QuickChick caught them through another
rule, on a read the actions never reach: edit-renumbers by Invariant 6.1 kept by [Edit], on a read holding a
description that is not normalized ("a "), so the edited copy under a fresh id and the old task match; and
edit-restamps-addition by Invariant 7.2 kept by [Edit], on a read whose pending task carries a completion instant,
which the new addition instant then follows. The faults themselves, an id changed and an addition instant stamped again,
break no stated rule; the catches rest on those two reads.

## 6. Time

On the printed code, one core, 10,000 tests a statement and a give-up after 20,000 discards: median 0.77 s a
statement, the longest 1.37 s, all 118 in 88 s. Building the tree, extracting the tests and compiling the OCaml takes
some twenty seconds more, once per run (and per twin). The four false statements fail within 7 tests, in under
0.2 s each.

What the time buys varies by statement, since a generated case meets a statement's hypotheses only so often: 17
statements ran their 10,000 tests; 97 gave up first, with a median of 2,697 cases that met the hypotheses and 32
under 1,000; the thinnest were Operation 9 (3), Invariant 7.2 kept by [Edit] (12), Operation 64 (12) and Invariant
7.1 kept by [Complete] (22). A tenfold budget gives about tenfold reach at tenfold time (Operation 9: 42 cases in
26 s; Operation 4: 1,509 in 32 s). No twin a statement covers needed more than the default to be caught: Operation 9
caught its twin within the default run.

## 7. Recommendation

Run QuickChick on every atom ahead of the proofs. It is cheap (about a minute and a half for Task's 118 statements,
plus some twenty seconds to build, on one core), it needs nothing written per rule, and on Task it would have
handed the proof sitting its four false statements, each with a case, before anyone tried to prove them. A statement
QuickChick breaks is either a finding against the page or the build, or a statement the proof should not be tried
on; one it passes is worth proving. What is written per atom is small and says why: the string pool and the runtime
(task_gen.v, 65 lines), since every atom's seam carries a runtime of functions.

Do not retire Task's model checkers yet: parity is not met (25 of 29, and two of the 25 only through reads the actions
never reach). The gap is not the hunt; every twin whose rule a generated statement covers was caught. It is the
statements: the printer states rules about one read and one call's writes, and the twins that slipped through break
rules over two states (an id changed, reused or taken from the caller; a field an edit must not change), which the
printer itself reports unstated as transitions (rocq_statements.py: Invariant 5.2, 8.2 and 8.3, "a rule between two
versions of the records (a transition), not about one read"; Identity 4, "the verb 'take' is no effect verb"). The
next unit that closes the gap is a statement form for those rules, a call's read before and after; the hunt would
then run on them through the same reading, and a rerun of this harness says whether parity is met. The one stale twin
(add-pending-only) is for Scott to rule no loss: its fault is the page's rule today.

Two cautions for a wider run. The reach of some statements is thin (Operation 9's hypotheses met by 3 cases in
30,000 draws): a tenfold budget gives tenfold reach at tenfold time, so a nightly run can afford what a gate cannot.
And the toolchain is QuickChick's master with three local changes and mathcomp 1.19 with two admitted lemmas; an
opam install on a Rocq version QuickChick releases for would remove both, and is worth doing before this gates
anything.

## 8. What is here

- `install-quickchick.sh`, with `quickchick-rocq-9.3.patch` and `mathcomp-1.19-rocq-9.3.patch`: the toolchain.
- `task_gen.v`: the generators derivation cannot give (strings, the runtime), with why.
- `task_qc_run.v`, `qc_main.ml`: the extraction of the tests and the OCaml that runs them, one line of result and
  its time each.
- `plants.py`: the 29 twins, each fault and how it is planted.
- `run.sh`: the whole run (`run.sh <hydra> [<work dir>] [<twin>...]`, QC_PREFIX set); `summary.py` reads its results.
- `tools/grace/rocq_quickchick.py` (with `tools/grace/test_rocq_quickchick.py`): the statements made tests, for any
  atom whose five statement modules the printer gives.

The numbers above are one run at seed 2026 (the printed code and the 18 Alloy twins together; the 11 TLA+ twins in a
second, parallel run from the same tree), the reach figures a second run of seven statements at 100,000 tests, and the
three unmatched id twins a third, of the 18 statements about Add and Edit at 100,000 tests.