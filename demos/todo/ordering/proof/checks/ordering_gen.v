(* What derivation cannot give Ordering's tests, written by hand (unit `proof: generated checks for Ordering`): the
   strings the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py). It is List's
   (demos/todo/list/proof/checks/list_gen.v) cut to Ordering's runtime, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two list
   ids or two item ids almost never the same, so a hypothesis like "an entry carries the list id and item id the call
   carries" would almost never be met. The tests draw from a pool cut from Task's to the distinctions Ordering's page
   draws, so that a key of two fields is met as often as one of one is: blank and not (Shared vocabulary Term blank),
   malformed and not (a "#" stands for a value of another type, Execution Contract Input 3), and ids that differ only by
   a trailing space or by letter case (two ids that differ only so are two ids: the page compares them as given). Places
   and destinations are QuickChick's own whole numbers, up to the run's size either side of 0.

   The runtime. Its pieces are functions, which derivation cannot draw. Ordering's runtime is four: blank, malformed,
   normalize (no Ordering function calls it) and the whole-number test of a destination. It is built the way a lawful
   host would be: blank is white space alone, malformed is a "#", normalizing trims both ends, and a whole number is
   never malformed (the printed call takes the destination as a whole number already: Execution Contract Input 1 by the
   input's declared type is the host's, before the call). It has no choice to draw; one unused bit keeps the shape the
   generated module takes (qc_runtime_spec). host_law_blank_not_malformed checks law 1 on every string the pool holds,
   though no Ordering statement takes it. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import grace.ordering_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string := [""; " "; "a"; "a "; "A"; "b"; "#"].

#[global] Instance qc_gen_string : Gen string | 0 := {| arbitrary := elems_ "" qc_pool |}.
#[global] Instance qc_shrink_string : Shrink string | 0 := {| shrink := fun _ => [] |}.

Fixpoint qc_chars (s : string) : list ascii := match s with EmptyString => [] | String c r => c :: qc_chars r end.
Fixpoint qc_of_chars (l : list ascii) : string := match l with [] => EmptyString | c :: r => String c (qc_of_chars r) end.
Definition qc_space (c : ascii) : bool := Ascii.eqb c " "%char.
Definition qc_blank (s : string) : bool := List.forallb qc_space (qc_chars s).
Definition qc_malformed (s : string) : bool := List.existsb (fun c => Ascii.eqb c "#"%char) (qc_chars s).
Fixpoint qc_drop_spaces (l : list ascii) : list ascii :=
  match l with c :: r => if qc_space c then qc_drop_spaces r else l | [] => [] end.
Definition qc_trim (s : string) : string :=
  qc_of_chars (List.rev (qc_drop_spaces (List.rev (qc_drop_spaces (qc_chars s))))).

Record qc_runtime_spec := Qc_runtime_spec {
  spec_unused : bool
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_runtime (s : qc_runtime_spec) : grace.ordering_seam.Runtime :=
  grace.ordering_seam.Build_Runtime qc_blank qc_malformed qc_trim (fun _ : Z => false) (fun _ : Z => false).

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
