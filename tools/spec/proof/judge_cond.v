(* judge_cond.v: that a condition holds, and that it is decided, said again in the language's own words (unit `spec-first: what each rule
   form means, the two theorems, and List checked, in Rocq`, step 4a, bullet 2: "what judges is said again in meaning.v, in the contract's
   words, each with a lemma that it equals the interpreter's function on every call").

   What NAMES a thing is shared with the interpreter and is not said again: the operand a phrase names (`operandOf`, `refOperand`: an input, a
   stored field, blank, a bound), the input spelled as a record's key (`keyIndex`), the record a key looks up (`storedFor`), and the host's four
   judgments (blank, malformed, a length, each bound's value). What JUDGES is said here: when two operands are equal, when one exceeds another,
   when a record EXISTS for an id, when a condition holds, and when it is decided (Refusal 2). `cond_decided_m` takes the judgment "this input is
   bad" as an argument (it is Input 3, 8 and 10's, said again beside the contract's refusals), so the two readings meet only at that argument.
   Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp reading.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ two operands, said in words *)
(* Blank is the host's word for a text that is blank, or the literal `blank`. *)
Definition blank_value (cx : Ctx) (o : Operand) : bool :=
  match o with Operand_Text t => host_isBlank (ctx_host cx) t | Operand_Blank _ => true | _ => false end.
Definition is_blank_literal (o : Operand) : bool := match o with Operand_Blank _ => true | _ => false end.
Definition text_is (o p : Operand) : bool := match o, p with Operand_Text s, Operand_Text t => String.eqb s t | _, _ => false end.
Definition bound_is (o p : Operand) : bool := match o, p with Operand_Bound m, Operand_Bound n => Z.eqb m n | _, _ => false end.

(* GRACE lang, a comparison, EQUALS: two operands are equal where they are the same text, or the same bound, or where one is the word `blank`
   and the other is blank as the host judges it. An input that is no string, and a field of a record that does not stand (an absent operand), equals
   nothing. An input LEFT OUT, and a field a record that stands lacks, is blank (GRACE-lang Term blank: a value that is absent, empty, or carries only
   whitespace): its operand is `blank`, which equals the word `blank` and a text the host calls blank, and nothing else. *)
Definition equal_m (cx : Ctx) (l r : Operand) : bool :=
  text_is l r || bound_is l r || (is_blank_literal r && blank_value cx l) || (is_blank_literal l && blank_value cx r).

(* GRACE lang, a comparison, EXCEEDS: a text exceeds a bound where it is longer than the bound, in the host's count of its length. Nothing else
   exceeds anything. *)
Definition exceeds_m (cx : Ctx) (l r : Operand) : bool :=
  match l, r with Operand_Text s, Operand_Bound n => Z.gtb (host_length (ctx_host cx) s) n | _, _ => false end.

(* What a stored field is, said in words (the operand of `the list's author`): where the record the call names stands, the text of its cell, or, the field
   being one the record lacks, blank; where no record stands, nothing is read and the operand is absent. An input is: its text, blank where the call leaves it
   out, absent where it is no string or the call has no such input. *)
Definition stored_operand_m (cx : Ctx) (r f : string) : Operand :=
  match addressed cx r with
  | None => Operand_Absent tt
  | Some s => match cellOf s f with Some t => Operand_Text t | None => Operand_Blank tt end
  end.
Definition input_operand_m (o : option Input) : Operand :=
  match o with
  | Some (Input_Text t) => Operand_Text t
  | Some (Input_LeftOut _) => Operand_Blank tt
  | Some (Input_NotText _) => Operand_Absent tt
  | None => Operand_Absent tt
  end.

Lemma operand_stored_eq : forall cx r f, operandOf cx (Val_VStored (Build_VStoredArgs r f)) = stored_operand_m cx r f.
Proof. intros cx r f. unfold stored_operand_m. cbn. unfold hydra.core.lib.optionals.match_. destruct (addressed cx r) as [s|]; [|reflexivity]. destruct (cellOf s f); reflexivity. Qed.

Lemma operand_input_eq : forall o, operandOfInput o = input_operand_m o.
Proof. intros [[t|u|u]|]; reflexivity. Qed.

(* the order of two instants (Execution Contract Logic confinement 10): each side has a key (a text's through the host, now's given) and the first is before the second;
   a side with no key, and PRECEDES does not hold (DOES NOT PRECEDE is its denial) *)
Definition key_m (cx : Ctx) (o : Operand) : option string :=
  match o with Operand_Text t => host_instantKey (ctx_host cx) t | Operand_Instant k => Some k | _ => None end.
Definition precedes_m (cx : Ctx) (l r : Operand) : bool :=
  match key_m cx l, key_m cx r with Some a, Some b => beforeStr a b | _, _ => false end.

Lemma precedes_iff : forall cx l r, precedes_m cx l r = true <-> exists a b, key_m cx l = Some a /\ key_m cx r = Some b /\ beforeStr a b = true.
Proof.
  intros cx l r. unfold precedes_m. destruct (key_m cx l) as [a|] eqn:El; destruct (key_m cx r) as [b|] eqn:Er; split; try (intro H; discriminate H);
    try (intros [a' [b' [H1 [H2 H3]]]]; discriminate H1 || discriminate H2).
  - intro H. exists a, b. auto.
  - intros [a' [b' [H1 [H2 H3]]]]. injection H1 as <-. injection H2 as <-. exact H3.
Qed.

Definition cmp_holds_m (cx : Ctx) (c : Cmp) : bool :=
  match c with
  | Cmp_CmpOf x =>
      let l := operandOf cx (cmpOfArgs_val x) in let r := operandOf cx (cmpOfArgs_val2 x) in
      match cmpOfArgs_op x with
      | Op_OEq _ => equal_m cx l r
      | Op_ONeq _ => negb (equal_m cx l r)
      | Op_OExc _ => exceeds_m cx l r
      | Op_ONexc _ => negb (exceeds_m cx l r)
      | Op_OPre _ => precedes_m cx l r
      | Op_ONpre _ => negb (precedes_m cx l r)
      end
  | Cmp_CLat _ => false      (* the comparisons and values no run gives a meaning yet (interpreter.py NEW_CMPS, NEW_VALS): false, never true and never `_`, and the check refuses a spec that has one (form-without-a-meaning) *)
  end.

(* what a blank operand is, in the comparisons (GRACE lang, a comparison): it EQUALS blank, DOES NOT EQUAL nothing blank, EXCEEDS nothing, and EQUALS another
   value only where that value is blank too; an absent operand equals nothing, not blank either *)
Lemma blank_equals_blank : forall cx, equal_m cx (Operand_Blank tt) (Operand_Blank tt) = true.
Proof. intros cx. reflexivity. Qed.
Lemma blank_equals_text : forall cx t, equal_m cx (Operand_Blank tt) (Operand_Text t) = host_isBlank (ctx_host cx) t.
Proof. intros cx t. unfold equal_m. simpl. destruct (host_isBlank (ctx_host cx) t); reflexivity. Qed.
Lemma blank_equals_no_bound : forall cx n, equal_m cx (Operand_Blank tt) (Operand_Bound n) = false.
Proof. intros cx n. reflexivity. Qed.
Lemma blank_exceeds_nothing : forall cx r, exceeds_m cx (Operand_Blank tt) r = false.
Proof. intros cx r. reflexivity. Qed.
Lemma absent_equals_nothing : forall cx r, equal_m cx (Operand_Absent tt) r = false.
Proof. intros cx [t|u|u|n|k]; reflexivity. Qed.
Lemma equal_blank_sym : forall cx r, equal_m cx r (Operand_Blank tt) = blank_value cx r.
Proof. intros cx [t|u|u|n|k]; unfold equal_m; simpl; try reflexivity; destruct (host_isBlank (ctx_host cx) t); reflexivity. Qed.

(* an input left out, and a field a record that stands lacks, is blank: EQUALS blank holds of it and DOES NOT EQUAL blank does not *)
Lemma left_out_is_blank : forall cx n u, inputOf cx n = Some (Input_LeftOut u) -> forall ref, refName ref = n -> refOperand cx ref = Operand_Blank tt.
Proof. intros cx n u H ref Hr. unfold refOperand. rewrite Hr, H. reflexivity. Qed.
Lemma lacking_field_equals_blank : forall cx r f s, addressed cx r = Some s -> cellOf s f = None ->
  equal_m cx (stored_operand_m cx r f) (Operand_Blank tt) = true /\ negb (equal_m cx (stored_operand_m cx r f) (Operand_Blank tt)) = false.
Proof. intros cx r f s Ha Hc. unfold stored_operand_m. rewrite Ha, Hc. split; reflexivity. Qed.
Lemma no_record_reads_absent : forall cx r f, addressed cx r = None -> stored_operand_m cx r f = Operand_Absent tt.
Proof. intros cx r f Ha. unfold stored_operand_m. rewrite Ha. reflexivity. Qed.

(* GRACE lang, EXISTS / NO ... EXISTS: a record of kind r exists for the id the call carries where that input is a text and the database holds a
   record of that kind under it. *)
Definition record_exists_m (cx : Ctx) (r : string) (ref : Ref) : bool :=
  match refOperand cx ref with
  | Operand_Text t => match storedFor cx r t with Some _ => true | None => false end
  | _ => false
  end.

(* GRACE lang, a condition: one part, or parts joined by AND (all hold), or parts joined by OR (one holds). A part is a comparison, a record EXISTS, or
   no record EXISTS; a part no run gives a meaning yet holds nowhere (the check refuses a spec that has one, form-without-a-meaning). *)
Definition part_holds_m (cx : Ctx) (p : Prt) : bool :=
  match p with
  | Prt_PCmp m => cmp_holds_m cx m
  | Prt_PEx x => record_exists_m cx (pExArgs_r x) (pExArgs_ref x)
  | Prt_PNoEx x => negb (record_exists_m cx (pNoExArgs_r x) (pNoExArgs_ref x))
  | Prt_PU _ => false
  end.
Definition and_part (y : PrtA) : Prt := match y with PrtA_PrtAOf p => p end.
Definition or_part (y : PrtO) : Prt := match y with PrtO_PrtOOf p => p end.
Definition cond_parts_m (c : Cond) : list Prt :=
  match c with
  | Cond_COne p => [p]
  | Cond_CAnd x => cAndArgs_prt x :: List.map and_part (cAndArgs_prta x)
  | Cond_COr x => cOrArgs_prt x :: List.map or_part (cOrArgs_prto x)
  end.
Definition cond_holds_m (cx : Ctx) (c : Cond) : bool :=
  match c with
  | Cond_COne p => part_holds_m cx p
  | Cond_CAnd _ => forallb (part_holds_m cx) (cond_parts_m c)
  | Cond_COr _ => existsb (part_holds_m cx) (cond_parts_m c)
  end.

(* ------------------------------------------------------------------------------------------------ decided (Refusal 2) *)
(* What a condition reads of the call: the record a side names by a stored field (decided on the record the call names, through the input spelled
   as that record's key), and the id of an EXISTS. *)
Inductive Reads : Type := ReadsRecord (r : string) | ReadsId (ref : Ref).

Definition side_reads (v : Val) : list Reads := match v with Val_VStored x => [ReadsRecord (vStoredArgs_r x)] | _ => [] end.
Definition cmp_reads (c : Cmp) : list Reads := match c with Cmp_CmpOf x => side_reads (cmpOfArgs_val x) ++ side_reads (cmpOfArgs_val2 x) | Cmp_CLat _ => [] end.
Definition part_reads (p : Prt) : list Reads :=
  match p with
  | Prt_PCmp m => cmp_reads m
  | Prt_PEx x => [ReadsId (pExArgs_ref x)]
  | Prt_PNoEx x => [ReadsId (pNoExArgs_ref x)]
  | Prt_PU _ => []
  end.
Definition cond_reads (c : Cond) : list Reads := flat_map part_reads (cond_parts_m c).

(* the constant a call's k-th input stands under, `inp_<action>_<k>` *)
Definition input_constant (cx : Ctx) (k : Z) : string := "inp_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k.

(* A read is put aside where the input it is decided by is bad (`bad` is Input 3, 8, 10's judgment of an input, by the constant it stands under):
   the input spelled as the key of the record it names, or the id of the EXISTS. *)
Definition read_is_bad (cx : Ctx) (bad : string -> Input -> bool) (rd : Reads) : bool :=
  match rd with
  | ReadsRecord r =>
      match keyIndex cx r with
      | Some k => match hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) with Some i => bad (input_constant cx k) i | None => false end
      | None => false
      end
  | ReadsId ref => match inputOf cx (refName ref) with Some i => bad (refName ref) i | None => false end
  end.

(* Refusal 2: a refusal rule's condition is decided where it holds and nothing it reads is put aside; a condition with OR is decided by each
   side apart: it holds where a side that holds is itself decided (a side put aside by a bad input leaves the other sides to answer). *)
Definition part_decided_m (cx : Ctx) (bad : string -> Input -> bool) (p : Prt) : bool :=
  part_holds_m cx p && negb (existsb (read_is_bad cx bad) (part_reads p)).
Definition cond_decided_m (cx : Ctx) (bad : string -> Input -> bool) (c : Cond) : bool :=
  match c with
  | Cond_COr _ => existsb (part_decided_m cx bad) (cond_parts_m c)
  | _ => cond_holds_m cx c && negb (existsb (read_is_bad cx bad) (cond_reads c))
  end.

(* ------------------------------------------------------------------------------------------------ equal to the interpreter's functions *)
Lemma isBlankOp_eq : forall cx o, isBlankOp cx o = blank_value cx o.
Proof. intros cx [t|u|n|u|k]; reflexivity. Qed.

Lemma sameOp_eq : forall cx l r, sameOp cx l r = equal_m cx l r.
Proof.
  intros cx l r. destruct r as [t|u|n|u|k]; destruct l as [s|u1|m|u1|k1]; unfold sameOp, equal_m, text_is, bound_is, is_blank_literal, blank_value; simpl;
    rewrite ?eqStr_spec, ?eqZ_spec, ?orb_false_r, ?orb_false_l, ?andb_true_r, ?andb_false_r; try reflexivity.
Qed.

Lemma exceedsOp_eq : forall cx l r, exceedsOp cx l r = exceeds_m cx l r.
Proof.
  intros cx l r. unfold exceedsOp, exceeds_m. destruct l as [s|u|m|u|k]; destruct r as [t|u1|n|u1|k1]; simpl; try reflexivity; rewrite ?gtZ_spec; reflexivity.
Qed.

Lemma cmpHolds_eq : forall cx c, cmpHolds cx c = cmp_holds_m cx c.
Proof.
  intros cx [x| ]; [| reflexivity]. unfold cmpHolds, cmp_holds_m. destruct (cmpOfArgs_op x); simpl; rewrite ?sameOp_eq, ?exceedsOp_eq; reflexivity.
Qed.

Lemma existsFor_eq : forall cx r ref, existsFor cx r ref = record_exists_m cx r ref.
Proof. intros cx r ref. unfold existsFor, record_exists_m. destruct (refOperand cx ref); reflexivity. Qed.

Lemma and_fold : forall {A} (f : A -> bool) xs, hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.and a b) true (hydra.core.lib.lists.map f xs) = forallb f xs.
Proof. intros A f xs. exact (all_b_map f xs). Qed.
Lemma or_fold : forall {A} (f : A -> bool) xs, hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map f xs) = existsb f xs.
Proof. intros A f xs. exact (any_b_map f xs). Qed.

Lemma condParts_eq : forall c, condParts c = cond_parts_m c.
Proof. intros [p|x|x]; reflexivity. Qed.

Lemma partHolds_eq : forall cx p, partHolds cx p = part_holds_m cx p.
Proof.
  intros cx [m|x|x|u]; unfold partHolds, part_holds_m.
  - apply cmpHolds_eq.
  - apply existsFor_eq.
  - unfold hydra.core.lib.logic.not. rewrite existsFor_eq. reflexivity.
  - reflexivity.
Qed.

Lemma cond_holds_eq : forall cx c, condHolds cx c = cond_holds_m cx c.
Proof.
  intros cx c. destruct c as [p|x|x]; unfold condHolds, cond_holds_m; cbv beta iota.
  - apply partHolds_eq.
  - unfold hydra.core.lib.lists.map. rewrite and_fold. rewrite condParts_eq. apply forallb_congr. intros p. apply partHolds_eq.
  - unfold hydra.core.lib.lists.map. rewrite or_fold. rewrite condParts_eq. apply existsb_congr. intros p. apply partHolds_eq.
Qed.
Print Assumptions cond_holds_eq.

Lemma concat4_eq : forall a b c d, hydra.core.lib.strings.concat [a; b; c; d] = a ++ b ++ c ++ d.
Proof. intros a b c d. unfold hydra.core.lib.strings.concat. simpl. rewrite !append_assoc_s. reflexivity. Qed.

Lemma existsb_flat_map : forall {A B} (f : B -> bool) (g : A -> list B) xs, existsb f (flat_map g xs) = existsb (fun x => existsb f (g x)) xs.
Proof. intros A B f g xs. induction xs as [|x xs IH]; simpl; [reflexivity|]. rewrite existsb_app, IH. reflexivity. Qed.

Lemma keyBad_read : forall cx r, keyBad cx r = read_is_bad cx (inputBad cx) (ReadsRecord r).
Proof.
  intros cx r. unfold keyBad, read_is_bad, input_constant. destruct (keyIndex cx r) as [k|]; [|reflexivity].
  unfold hydra.core.lib.optionals.match_ at 1. change (hydra.core.lib.math.sub k 1) with (k - 1).
  unfold hydra.core.lib.optionals.match_. destruct (hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx)) as [i|]; [|reflexivity].
  unfold hydra.core.lib.lists.cons_. rewrite concat4_eq. reflexivity.
Qed.

Lemma refBad_read : forall cx ref, refBad cx ref = read_is_bad cx (inputBad cx) (ReadsId ref).
Proof. intros cx ref. unfold refBad, read_is_bad. destruct (inputOf cx (refName ref)); reflexivity. Qed.

Lemma side_bad : forall cx v, (match v with Val_VStored x2 => keyBad cx (vStoredArgs_r x2) | _ => false end) = existsb (read_is_bad cx (inputBad cx)) (side_reads v).
Proof. intros cx [r|x|b|n|w]; simpl; try reflexivity. rewrite keyBad_read. simpl. rewrite orb_false_r. reflexivity. Qed.

Lemma cmpBad_eq : forall cx m, cmpBad cx m = existsb (read_is_bad cx (inputBad cx)) (cmp_reads m).
Proof.
  intros cx [x| ]; [| reflexivity]. unfold cmpBad, cmp_reads. rewrite existsb_app, <- !side_bad. unfold hydra.core.lib.logic.or. reflexivity.
Qed.

Lemma flat_map_map : forall {A B C} (f : B -> list C) (g : A -> B) xs, flat_map f (List.map g xs) = flat_map (fun x => f (g x)) xs.
Proof. intros A B C f g xs. induction xs as [|x xs IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma partBad_eq : forall cx p, partBad cx p = existsb (read_is_bad cx (inputBad cx)) (part_reads p).
Proof.
  intros cx [m|x|x|u]; unfold partBad, part_reads.
  - apply cmpBad_eq.
  - simpl. rewrite refBad_read. simpl. rewrite orb_false_r. reflexivity.
  - simpl. rewrite refBad_read. simpl. rewrite orb_false_r. reflexivity.
  - reflexivity.
Qed.

Lemma condBad_eq : forall cx c, condBad cx c = existsb (read_is_bad cx (inputBad cx)) (cond_reads c).
Proof.
  intros cx c. unfold condBad, cond_reads. unfold hydra.core.lib.lists.map. rewrite or_fold, condParts_eq, existsb_flat_map.
  apply existsb_congr. intros p. apply partBad_eq.
Qed.

Lemma cond_decided_eq : forall cx c, cond_decided_m cx (inputBad cx) c = condHeld cx c.
Proof.
  intros cx c. unfold cond_decided_m, condHeld. destruct c as [p|x|x]; cbn zeta;
    try (rewrite <- cond_holds_eq, <- condBad_eq; reflexivity).
  unfold hydra.core.lib.logic.or, hydra.core.lib.logic.and, hydra.core.lib.logic.not.
  symmetry.
  change (hydra.core.lib.lists.foldl _ false (List.map _ _)) with (any_b (List.map (fun p => (partHolds cx p && negb (partBad cx p))%bool) (cond_parts_m (Cond_COr x)))).
  rewrite any_b_map. apply existsb_congr. intros p.
  unfold part_decided_m. rewrite partHolds_eq, partBad_eq. reflexivity.
Qed.
Print Assumptions cond_decided_eq.
