(* What derivation cannot give Task's tests, written by hand (unit `proof: QuickChick hunts broken cases in Task's
   generated statements`): the strings the tests draw, and the runtime. Everything else is derived
   (tools/grace/rocq_quickchick.py). Each piece says why it is written and not derived.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two task
   ids almost never the same and a description almost never blank, so a hypothesis like "the task id names a task
   the read holds" would almost never be met. The tests draw from a small pool instead, chosen so that every distinction
   the page draws is in it: blank and not (Shared vocabulary Term blank), malformed and not (a "#" stands for a value
   of another type), the same text once trimmed (Description 1) and letter case kept (Term matches), and instants
   and windows that order (Hydra's order on the instant keys).

   The runtime. Its pieces are functions, which derivation cannot draw; and a host's laws (host_laws.v) must hold of
   every runtime a test runs on, as a hypothesis no test decides. So a runtime is drawn as a few derived choices
   (qc_runtime_spec) and built by qc_runtime the way a lawful host would be: blank is white space alone, malformed is
   a "#", normalizing trims white space at both ends and keeps case (Description 1, Term matches; normal form C is
   the identity on this pool, which carries no marks), the caps are small whole numbers, a window is a single digit
   or blank, and the window start is now less the window. host_law_blank_not_malformed checks law 1 on every string
   the pool holds. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import grace.task_seam.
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
Definition qc_digit (s : string) : option nat :=
  match s with String c EmptyString =>
    let n := Ascii.nat_of_ascii c in if ((48 <=? n) && (n <=? 57))%nat then Some (n - 48)%nat else None
  | _ => None end.
Definition qc_digit_string (n : nat) : string := String (Ascii.ascii_of_nat (48 + n)%nat) EmptyString.
Definition qc_minus (now window : string) : string :=
  match qc_digit now, qc_digit window with Some n, Some w => qc_digit_string (n - w)%nat | _, _ => now end.
Definition qc_window_malformed (w : string) : bool := negb (qc_blank w) && (match qc_digit w with Some _ => false | None => true end).

Record qc_runtime_spec := Qc_runtime_spec {
  spec_descriptionCap : nat ;   (* taken modulo 4 *)
  spec_noteCap : nat ;          (* taken modulo 4 *)
  spec_defaultWindow : nat      (* a digit, taken modulo 4 *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_runtime (s : qc_runtime_spec) : grace.task_seam.Runtime :=
  grace.task_seam.Build_Runtime qc_blank qc_malformed qc_trim
    (Z.of_nat (Nat.modulo (spec_descriptionCap s) 4)) (Z.of_nat (Nat.modulo (spec_noteCap s) 4))
    (qc_digit_string (Nat.modulo (spec_defaultWindow s) 4)) qc_window_malformed (fun k => k) qc_minus.

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds, for both tests the runtime carries. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool
  && List.forallb (fun s => implb (qc_blank s) (negb (qc_window_malformed s))) qc_pool.
