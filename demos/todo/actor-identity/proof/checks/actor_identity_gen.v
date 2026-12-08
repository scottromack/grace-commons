(* What derivation cannot give Actor Identity's tests, written by hand (unit `proof: generated checks for Actor
   Identity`): the strings the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py),
   the seam's values among it: the registry answer, the credential check and the proof check are printed as types of
   their own, so derivation draws each member. It is Session's (demos/todo/session/proof/checks/session_gen.v) cut to
   Actor Identity's runtime, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two
   attestation ids almost never the same, so a hypothesis like "the attestation the call addresses" would almost never
   be met. The tests draw from Session's pool: blank and not (Shared vocabulary Term blank: white space alone),
   malformed and not (a "#" stands for a value of another type, Execution Contract Input 3), lengths 0 to 2 against a
   string cap of 0 to 3 (Term string cap), refs that differ only by a trailing space or by letter case, and instants
   that order ("0" to "3": the injected now, attestation instants and a revocation's effective instant).

   The runtime. Its pieces are functions, which derivation cannot draw. Actor Identity's runtime is six: blank,
   malformed, normalize (no Actor Identity function calls it), the string cap (a whole number), the instant key and an
   instant less a duration (no Actor Identity function calls it). It is drawn as a derived record of one choice, the
   string cap, and built the way a lawful host would be: blank is white space alone, malformed is a "#", normalizing
   trims both ends, the string cap is 0 to 3 (a ref of the pool is within it or over it; Capability requirement 5 asks
   a declared cap to exceed 0, so a cap of 0 stands for a deployment that breaks it, which no statement here assumes),
   and an instant's key is the instant itself (the pool's instants are one digit each, so text order is time order:
   Execution Contract Logic confinement 10). *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import grace.actor_identity grace.actor_identity_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string := [""; " "; "a"; "a "; "A"; "b"; "#"; "0"; "1"; "2"; "3"].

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
  spec_stringCap : nat               (* taken modulo 4 *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_runtime (s : qc_runtime_spec) : grace.actor_identity_seam.Runtime :=
  grace.actor_identity_seam.Build_Runtime qc_blank qc_malformed qc_trim
    (Z.of_nat (Nat.modulo (spec_stringCap s) 4)) (fun i => i) (fun i _ => i).

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
