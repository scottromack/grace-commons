(* What derivation cannot give Deletion Record's tests, written by hand (unit `proof: generated checks for Deletion
   Record`): the strings the tests draw, and the runtime. Everything else is derived (tools/grace/rocq_quickchick.py),
   the key values a call carries among it (a list of the printed KeyValue record). It is Favorite's
   (demos/todo/favorite/proof/checks/favorite_gen.v) grown by the authority kinds, the instants and the continuation key
   Deletion Record's calls carry, and says why the same way.

   Strings. QuickChick ships no generator for string or ascii, and one drawing random characters would make two
   destroyed ids almost never the same, so a hypothesis like "the deletion record the call addresses" would almost never
   be met. The tests draw from a pool of fourteen, weighted (qc_weights): blank and not (Shared vocabulary Term blank: white space alone),
   malformed and not (a "#" stands for a value that is not a string, Execution Contract Input 1 and Input 3, as
   Operation 14, 19, 27 and 28 read it), lengths 0 to 4 against caps of 1 to 3 (Term reference cap, pattern name cap;
   Capability requirement 9: an override exceeds zero), values that differ only by a trailing space or by letter case
   (Identity 2 to 5, String 1 to 4: compared byte for byte, never trimmed, normalized or case-folded), the two kinds the
   page names (retention-purge, erasure-request) and one it does not (cleanup, Operation 7's example), and instants "0",
   "1" and "2". A string of the pool is a destroyed pattern, an id, a reference, a kind, an instant or a key word as the
   test draws it, so a destroyed id may be "retention-purge" and a destruction instant "a".

   The runtime. Its pieces are functions, which derivation cannot draw. It is drawn as a derived record of seven
   choices and built the way a lawful host would be: blank is white space alone, malformed is a "#", normalizing trims
   both ends (no Deletion Record function calls it; a plant that normalizes an id does), the four bounds are 1 to 3
   (Term reference cap, pattern name cap, page size, key value cap; Capability requirement 9), the recognized kinds are
   retention-purge and erasure-request and, where the deployment declares one (Capability requirement 3, Term
   deployment kind), cleanup; an instant is malformed where it holds a "#", and its key is itself (the pool's instants
   order as their text does). The key values are malformed where the choice says so: the printed list is a list of pairs
   by its type, so whether the call's value was one is the seam's to say (Term key values), and a call drawn with the
   choice set is one whose key values the seam could not read. The continuation key is opaque to the atom (the printed
   ContinuationKey carries nothing), so what it names is the runtime's: blank, malformed, or the listing key of an
   instant "0" to "2" and an id "a" or "b"; a record's listing key comes after it where its instant key is later, or
   the same and its id later, in Hydra's order (Term listing key: by instant, then by id in code point order). *)

From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import Stdlib.Arith.PeanoNat.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.equality.
Require Import grace.deletion_record grace.deletion_record_seam.
Import ListNotations.
Local Open Scope string_scope.

Definition qc_pool : list string :=
  [""; " "; "a"; "a "; "A"; "b"; "abcd"; "#"; "retention-purge"; "erasure-request"; "cleanup"; "0"; "1"; "2"].

(* Drawn with weights, so that a call every refusal admits is met often enough: values every guard admits (a short,
   not blank, not malformed string, and the two recognized kinds) weigh more than the ones a guard refuses. *)
Definition qc_weights : list nat := [1; 1; 6; 3; 3; 4; 1; 1; 5; 3; 1; 2; 2; 2].
#[global] Instance qc_gen_string : Gen string | 0 :=
  {| arbitrary := freq_ (returnGen "") (List.map (fun ws => (fst ws, returnGen (snd ws))) (List.combine qc_weights qc_pool)) |}.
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
  spec_referenceCap : nat ;          (* 1 + this modulo 3 *)
  spec_patternNameCap : nat ;        (* 1 + this modulo 3 *)
  spec_pageSize : nat ;              (* 1 + this modulo 3 *)
  spec_keyValueCap : nat ;           (* 1 + this modulo 3 *)
  spec_deploymentKind : bool ;       (* the deployment declares cleanup a kind *)
  spec_keyValuesMalformed : bool ;   (* the seam could not read the call's key values as a list of pairs *)
  spec_continuationKey : nat         (* modulo 8: 0 blank, 1 malformed, 2 to 7 the key of instant (n-2)/2, id a or b *)
}.
QCDerive (Arbitrary, Show) for qc_runtime_spec.
Definition qc_gen_runtime : G qc_runtime_spec := arbitrary.

Definition qc_bound (n : nat) : Z := Z.of_nat (1 + Nat.modulo n 3).
Definition qc_recognized (s : qc_runtime_spec) (k : string) : bool :=
  orb (String.eqb k "retention-purge") (orb (String.eqb k "erasure-request")
                                            (andb (spec_deploymentKind s) (String.eqb k "cleanup"))).
Definition qc_ck (s : qc_runtime_spec) : nat := Nat.modulo (spec_continuationKey s) 8.
Definition qc_ck_instant (s : qc_runtime_spec) : string :=
  match Nat.div (qc_ck s - 2) 2 with 0 => "0" | 1 => "1" | _ => "2" end.
Definition qc_ck_id (s : qc_runtime_spec) : string := if Nat.even (qc_ck s) then "a" else "b".
Definition qc_after (s : qc_runtime_spec) (_ : grace.deletion_record_seam.ContinuationKey) (i d : string) : bool :=
  orb (lt (qc_ck_instant s) i) (andb (equal (qc_ck_instant s) i) (lt (qc_ck_id s) d)).

Definition qc_runtime (s : qc_runtime_spec) : grace.deletion_record_seam.Runtime :=
  grace.deletion_record_seam.Build_Runtime qc_blank qc_malformed qc_trim
    (qc_bound (spec_referenceCap s)) (qc_bound (spec_patternNameCap s)) (qc_bound (spec_pageSize s))
    (qc_bound (spec_keyValueCap s)) 0%Z
    (qc_recognized s)
    (fun _ => Nat.eqb (qc_ck s) 1) (fun _ => Nat.eqb (qc_ck s) 0) (qc_after s)
    (fun _ => spec_keyValuesMalformed s)
    qc_malformed (fun i => i) (fun i _ => i).

(* Law 1 (host_laws.blank_not_malformed) on every string the pool holds. *)
Definition host_law_blank_not_malformed : bool :=
  List.forallb (fun s => implb (qc_blank s) (negb (qc_malformed s))) qc_pool.
