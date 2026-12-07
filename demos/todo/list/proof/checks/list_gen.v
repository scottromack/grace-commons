(* What derivation cannot give List's tests, written by hand (unit `proof: generated checks for List`): the strings
   the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py). It is Task's
   (demos/todo/task/proof/quickchick/task_gen.v) cut to List's runtime, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two list
   ids almost never the same, so a hypothesis like "a list carries the list id" would almost never be met. The tests
   draw from Task's pool instead, which holds every distinction List's page draws: blank and not (Shared vocabulary
   Term blank), malformed and not (a "#" stands for a value of another type, Execution Contract Input 3), lengths 0 to
   2 against a cap of 0 to 3 (Term string cap), the same text once trimmed and letter case kept (two names that differ
   only so are two names: Operation 7 compares them as given).

   The runtime. Its pieces are functions, which derivation cannot draw. List's runtime is four: blank, malformed,
   normalize and the string cap. It is drawn as one derived number (the cap, taken modulo 4) and built the way a lawful
   host would be: blank is white space alone, malformed is a "#", normalizing trims both ends (List's printed code
   never calls it). host_law_blank_not_malformed checks law 1 on every string the pool holds, though no List statement
   takes it. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import grace.list_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string := [""; " "; "a"; " a"; "a "; "A"; "b"; "#"; "0"; "1"; "2"; "3"].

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
  spec_stringCap : nat      (* taken modulo 4 *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_runtime (s : qc_runtime_spec) : grace.list_seam.Runtime :=
  grace.list_seam.Build_Runtime qc_blank qc_malformed qc_trim (Z.of_nat (Nat.modulo (spec_stringCap s) 4)).

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
