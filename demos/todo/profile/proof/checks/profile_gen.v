(* What derivation cannot give Profile's tests, written by hand (unit `proof: generated checks for Profile`): the strings
   the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py). It is Actor Identity's
   (demos/todo/actor-identity/proof/checks/actor_identity_gen.v) cut to Profile's runtime, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two actor
   ids or two emails almost never the same, so a hypothesis like "a profile carries the normalized email" would almost
   never be met. The tests draw from a pool cut to the distinctions Profile's page draws: blank and not (Shared
   vocabulary Term blank: white space alone), malformed and not (a "#" stands for a value of another type, Execution
   Contract Input 3), user names with and without whitespace at either end (Term trimmed user name), emails valid and
   not, two that differ only by letter case and whitespace at the ends and so normalize to one (Term normalized email),
   lengths 0 to 4 against an email cap of 0 to 4 and a user name cap of 0 to 3, and instants ("0", "1").

   The runtime. Its pieces are functions, which derivation cannot draw. Profile's runtime is eight: blank, malformed,
   normalize (no Profile function calls it), the email cap and the user name cap (whole numbers), trim, normalize an
   email, and the valid emails. It is drawn as a derived record of two choices, the caps, and built the way a lawful
   host would be: blank is white space alone, malformed is a "#", trimming takes white space off both ends (GRACE-lang
   Term blank), an email is normalized by trimming it and making every letter A to Z the matching a to z (Term
   normalized email), and a valid email, standing in for the HTML Living Standard's (Term valid emails), is one "@"
   with something on either side and no white space, "#" or letter A to Z. *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import Stdlib.Arith.PeanoNat.
Require Import grace.profile grace.profile_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string := [""; " "; "a"; " a "; "A"; "bb"; "#"; "a@b"; " A@b"; "b@c"; "@b"; "0"; "1"].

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
Definition qc_upper (c : ascii) : bool := Nat.leb 65 (nat_of_ascii c) && Nat.leb (nat_of_ascii c) 90.
Definition qc_lower (c : ascii) : ascii := if qc_upper c then ascii_of_nat (nat_of_ascii c + 32) else c.
Definition qc_normalize_email (s : string) : string := qc_of_chars (List.map qc_lower (qc_chars (qc_trim s))).
Definition qc_valid_email (s : string) : bool :=
  match List.filter (fun c => Ascii.eqb c "@"%char) (qc_chars s) with
  | [_] => negb (List.existsb (fun c => qc_space c || Ascii.eqb c "#"%char || qc_upper c) (qc_chars s))
           && negb (Ascii.eqb (List.hd " "%char (qc_chars s)) "@"%char)
           && negb (Ascii.eqb (List.last (qc_chars s) "@"%char) "@"%char)
  | _ => false
  end.

Record qc_runtime_spec := Qc_runtime_spec {
  spec_emailCap : nat;               (* taken modulo 5 *)
  spec_userNameCap : nat             (* taken modulo 4 *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_runtime (s : qc_runtime_spec) : grace.profile_seam.Runtime :=
  grace.profile_seam.Build_Runtime qc_blank qc_malformed qc_trim
    (Z.of_nat (Nat.modulo (spec_emailCap s) 5)) (Z.of_nat (Nat.modulo (spec_userNameCap s) 4))
    qc_trim qc_normalize_email qc_valid_email.

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
