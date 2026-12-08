(* What derivation cannot give Session's tests, written by hand (unit `proof: generated checks for Session`): the
   strings the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py). It is
   Permissions' (demos/todo/permissions/proof/checks/permissions_gen.v) grown to Session's runtime, and says why the
   same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two
   session token digests or two session ids almost never the same, so a hypothesis like "the session the call
   addresses" would almost never be met. The tests draw from Permissions' pool: blank and not (Shared vocabulary Term
   blank: white space alone), malformed and not (a "#" stands for a value of another type, Execution Contract Input
   3), lengths 0 to 2 against a maximum length of 0 to 3 (Term maximum length), refs that differ only by a trailing
   space or by letter case (String 1 to 4 compare byte for byte), and instants that order ("0" to "3": the injected
   now, the issuance and expiry instants).

   Whole numbers. A session duration is drawn by QuickChick's own generator of Z (a small whole number, either sign).
   The call that leaves it out is the one carrying -1 (the runtime's isBlankInt: GRACE-lang Term blank of a whole
   number is its absence, which a typed call can only carry as a value the host reads as none); no whole number is
   malformed (Execution Contract Input 1 is met by the type, as Ordering's runtime reads it).

   The runtime. Its pieces are functions, which derivation cannot draw. Session's runtime is thirteen: blank,
   malformed, normalize (no Session function calls it), the token entropy, the default session duration, the zero
   duration and the maximum length (whole numbers), the filter's match, the whole-number malformed and blank tests,
   the instant key, an instant less a duration (no Session function calls it) and an instant plus a number of seconds.
   It is drawn as a derived record of two choices, the maximum length and the default session duration, and built the
   way a lawful host would be: blank is white space alone, malformed is a "#", normalizing trims both ends, the
   maximum length is 0 to 3 (a ref of the pool is within it or over it), the default session duration 1 to 3 seconds
   (positive, or the instance does not start: Operation 56), the zero duration 0, a filter (printed as unit: the
   page's filter is opaque to the printed code) matches every session (Term filter: a filter naming no field matches
   EVERY session), an instant's key is the instant itself (the pool's instants are one digit each, so text order is
   time order: Execution Contract Logic confinement 10), and an instant plus n seconds is the digit n after it, held
   to 0 to 9. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import grace.session grace.session_seam.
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

(* An instant of the pool: one digit, "0" to "9"; anything else reads as 0. *)
Definition qc_digit (s : string) : Z :=
  match s with String c EmptyString => let n := (Z.of_nat (nat_of_ascii c) - 48)%Z in
                                       if (0 <=? n)%Z && (n <=? 9)%Z then n else 0%Z | _ => 0%Z end.
Definition qc_instant (n : Z) : string := String (ascii_of_nat (Z.to_nat (48 + Z.max 0 (Z.min 9 n))%Z)) EmptyString.
Definition qc_plus_seconds (i : string) (d : Z) : string := qc_instant (qc_digit i + d)%Z.

Record qc_runtime_spec := Qc_runtime_spec {
  spec_maximumLength : nat;          (* taken modulo 4 *)
  spec_defaultSessionDuration : nat  (* taken modulo 3, plus 1 *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_runtime (s : qc_runtime_spec) : grace.session_seam.Runtime :=
  grace.session_seam.Build_Runtime qc_blank qc_malformed qc_trim 128%Z
    (Z.of_nat (1 + Nat.modulo (spec_defaultSessionDuration s) 3)) 0%Z
    (Z.of_nat (Nat.modulo (spec_maximumLength s) 4))
    (fun _ _ => true) (fun _ : Z => false) (fun z : Z => Z.eqb z (-1))
    (fun i => i) (fun i _ => i) qc_plus_seconds.

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
