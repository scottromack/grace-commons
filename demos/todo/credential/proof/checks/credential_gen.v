(* What derivation cannot give Credential's tests, written by hand (unit `proof: generated checks for Credential`): the
   strings the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py), the seam's
   values among it: the derivation function's answer is printed as a type of its own, so derivation draws each member,
   and the check function the host runs on a verifier is drawn as a table of answers (rocq_quickchick.py builds the
   Read's generator from its fields for it). It is Profile's (demos/todo/profile/proof/checks/profile_gen.v) cut to
   Credential's runtime, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two
   credential ids or two principal references almost never the same, so a hypothesis like "the credential the call
   addresses" would almost never be met. The tests draw from a pool cut to the distinctions Credential's page draws:
   blank and not (Shared vocabulary Term blank: white space alone), empty material and not (Term empty material: size
   zero; white space alone is not empty), malformed and not (a "#" stands for a value of another type, Execution
   Contract Input 3), lengths 0 to 2 against a length bound of 0 to 3 (Term length bound), the value a call carries to
   ask for no expiry (Term no expiry: `no-expiry`), and instants that order ("0" to "3": the injected now,
   registration, expiry, rotation and revocation instants). One string, "a", is drawn more often than the others (below).

   The runtime. Its pieces are functions, which derivation cannot draw. Credential's runtime is twelve: blank,
   malformed, normalize (no Credential function calls it), the default validity (a whole number of seconds, or none:
   unbounded), the length bound and the material bound (whole numbers; no Credential function reads the second), empty
   material, which credentials a filter matches, the no-expiry value, the instant key, an instant less a duration (no
   Credential function calls it) and an instant plus a number of seconds. It is drawn as a derived record of three
   choices, the default validity, the length bound and what a filter matches, and built the way a lawful host would be:
   blank is white space alone, malformed is a "#", empty material is the empty string, a filter matches every
   credential, those whose principal reference is "a", or those whose credential type is "a" (Term filter), no expiry
   is "no-expiry", an instant's key is the instant itself (the pool's instants are one digit each, so text order is time
   order: Execution Contract Logic confinement 10), and a digit plus d seconds is the digit d later, 9 at most. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import Stdlib.Arith.PeanoNat.
Require Import grace.credential grace.credential_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string := [""; " "; "a"; "A"; "b"; "#"; "0"; "1"; "2"; "3"; "no-expiry"].

(* "a" is drawn five times as often as any other string, so two credentials share a pair, and a call's pair is a held
   credential's, often enough for the hypotheses of [Verify]'s rules (a credential of the pair, effective-active, the
   latest) to be met: with every string as likely, a call's pair met a held credential's in under one case in a hundred,
   and Operation 22, 23, 68, 70 and 84 gave up after 40 to 65 cases. *)
#[global] Instance qc_gen_string : Gen string | 0 :=
  {| arbitrary := freq_ (returnGen "") ((5, returnGen "a") :: List.map (fun s => (1, returnGen s)) qc_pool) |}.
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
Definition qc_empty_material (s : string) : bool := String.eqb s "".
Definition qc_plus_seconds (s : string) (d : Z) : string :=
  match qc_chars s with
  | [c] => let n := nat_of_ascii c in
           if Nat.leb 48 n && Nat.leb n 57
           then String (ascii_of_nat (Nat.min 57 (n + Z.to_nat d))) EmptyString else s
  | _ => s
  end.

Record qc_runtime_spec := Qc_runtime_spec {
  spec_defaultValidity : nat;        (* taken modulo 3: 0 unbounded, 1 or 2 seconds *)
  spec_lengthBound : nat;            (* taken modulo 4 *)
  spec_filter : nat                  (* taken modulo 3: every credential, principal reference "a", credential type "a" *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_filter (k : nat) (_ : grace.credential_seam.Filter) (c : grace.credential.Credential) : bool :=
  match Nat.modulo k 3 with
  | 0 => true
  | 1 => String.eqb (grace.credential.credential_principalRef c) "a"
  | _ => String.eqb (grace.credential.credential_credentialType c) "a"
  end.

Definition qc_runtime (s : qc_runtime_spec) : grace.credential_seam.Runtime :=
  grace.credential_seam.Build_Runtime qc_blank qc_malformed qc_trim
    (match Nat.modulo (spec_defaultValidity s) 3 with 0 => None | n => Some (Z.of_nat n) end)
    (Z.of_nat (Nat.modulo (spec_lengthBound s) 4)) 4096%Z qc_empty_material (qc_filter (spec_filter s))
    "no-expiry" (fun i => i) (fun i _ => i) qc_plus_seconds.

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
