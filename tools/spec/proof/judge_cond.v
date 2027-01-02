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

(* GRACE lang, a string input of a named list EXCEEDS a bound (Credential String 9: the inputs a Term line lists by their fields, by their Parameter entries, or by a name whose own line,
   above, lists more): an input of the call is covered by the name where an item of the name's line is the field that input is spelled as, or the parameter that is that input; the comparison
   holds where a covered input is a text over the bound, and DOES NOT EXCEED where none is. *)
Definition item_covers_m (cx : Ctx) (i : Ite) (k : Z) : bool :=
  match i with
  | Ite_ItNmv _ => false
  | Ite_ItFld x => match fieldWords cx (itFldArgs_r x) (itFldArgs_fld x) with
                   | Some w => match hydra.core.lib.lists.at_ (k - 1) (actDecl_ins (ctx_act cx)) with Some y => eqWords w y | None => false end
                   | None => false end
  | Ite_ItPrm x => String.eqb (itPrmArgs_prm x) ("prm_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k)
  end.
Definition list_covers_m (cx : Ctx) (n : string) (k : Z) : bool :=
  match hydra.core.lib.lists.find (fun d => eqStr (listDecl_name d) n) (decls_lists (ctx_decls cx)) with
  | Some d => existsb (fun i => item_covers_m cx i k) (listDecl_items d)
  | None => false
  end.
Definition any_exceeds_m (cx : Ctx) (n : string) (r : Operand) : bool :=
  existsb (fun k => list_covers_m cx n k &&
                    match hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) with Some (Input_Text t) => exceeds_m cx (Operand_Text t) r | _ => false end)
          (indices (Z.of_nat (List.length (ctx_inputs cx)))).
Definition any_holds_m (cx : Ctx) (u : UCmp) : bool :=
  match u with
  | UCmp_UAny x => match uAnyArgs_op x with
                   | Op_OExc _ => any_exceeds_m cx (uAnyArgs_nmv x) (operandOf cx (uAnyArgs_val x))
                   | Op_ONexc _ => negb (any_exceeds_m cx (uAnyArgs_nmv x) (operandOf cx (uAnyArgs_val x)))
                   | _ => false
                   end
  | _ => false
  end.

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
  | Cmp_CLat u => any_holds_m cx u      (* the comparisons no run gives a meaning yet (interpreter.py NEW_CMPS) hold nowhere, and the check refuses a spec that has one (form-without-a-meaning); a string input of a named list does *)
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

(* GRACE lang, a name a Term line defines: the record the call names is what the name says. The call's table of names is worked out once (names_m below), a name
   a line below its own, or no line, defines holds nowhere. *)
Definition name_holds_m (cx : Ctx) (n : string) : bool :=
  match hydra.core.lib.lists.find (fun v => eqStr (nameVal_name v) n) (ctx_names cx) with Some v => nameVal_holds v | None => false end.

(* GRACE lang, a record found by its id and a name: the record of the name's kind the id names stands, and it is what the name says. The name is said of the record the
   call names, which the check holds to be the one the id names (a part whose id is not the record's key has no meaning). *)
Definition found_m (cx : Ctx) (n : string) (ref : Ref) : bool :=
  match hydra.core.lib.lists.find (fun v => eqStr (nameVal_name v) n) (ctx_names cx) with
  | Some v => record_exists_m cx (nameVal_rec v) ref && nameVal_holds v
  | None => false
  end.

(* GRACE lang, a condition: one part, or parts joined by AND (all hold), or parts joined by OR (one holds). A part is a comparison, a record EXISTS, or
   no record EXISTS; a part no run gives a meaning yet holds nowhere (the check refuses a spec that has one, form-without-a-meaning). *)
Definition part_holds_m (cx : Ctx) (p : Prt) : bool :=
  match p with
  | Prt_PCmp m => cmp_holds_m cx m
  | Prt_PEx x => record_exists_m cx (pExArgs_r x) (pExArgs_ref x)
  | Prt_PNoEx x => negb (record_exists_m cx (pNoExArgs_r x) (pNoExArgs_ref x))
  | Prt_PU (UPrt_UIs x) => name_holds_m cx (uIsArgs_nmv x)
  | Prt_PU (UPrt_UIsNot x) => negb (name_holds_m cx (uIsNotArgs_nmv x))
  | Prt_PU (UPrt_UFound x) =>
      match uFoundArgs_qn x with
      | Qn_QnA _ => found_m cx (uFoundArgs_nmv x) (uFoundArgs_ref x)
      | Qn_QnNo _ => negb (found_m cx (uFoundArgs_nmv x) (uFoundArgs_ref x))
      | _ => false
      end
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

(* The names the Term lines of a page define, one pass down the lines: each name comes to its own condition (the parts under AND or OR) read of the record the call
   names and of now, with the names above it, and a name on a line below is not yet there. This is the meaning's own fold; the interpreter's is proved equal below. *)
Definition dval_m (r : string) (v : DVal) : Val :=
  match v with
  | DVal_DvBlank _ => Val_VBlank tt
  | DVal_DvMem x => Val_VLat (UVal_UMember (dvMemArgs_mem x))
  | DVal_DvBnd x => Val_VBound (dvBndArgs_bnd x)
  | DVal_DvFld x => Val_VStored (Build_VStoredArgs r (dvFldArgs_fld x))
  end.
Definition dprt_m (p : DPrt) : Prt :=
  match p with
  | DPrt_DpCmp x => Prt_PCmp (Cmp_CmpOf (Build_CmpOfArgs (Val_VStored (Build_VStoredArgs (dpCmpArgs_r x) (dpCmpArgs_fld x))) (dpCmpArgs_op x) (dval_m (dpCmpArgs_r x) (dpCmpArgs_dval x))))
  | DPrt_DpPre x => Prt_PCmp (Cmp_CmpOf (Build_CmpOfArgs (Val_VLat (UVal_UNow tt)) (Op_OPre tt) (Val_VStored (Build_VStoredArgs (dpPreArgs_r x) (dpPreArgs_fld x)))))
  | DPrt_DpNpre x => Prt_PCmp (Cmp_CmpOf (Build_CmpOfArgs (Val_VLat (UVal_UNow tt)) (Op_ONpre tt) (Val_VStored (Build_VStoredArgs (dpNpreArgs_r x) (dpNpreArgs_fld x)))))
  | DPrt_DpIs x => Prt_PU (UPrt_UIs (Build_UIsArgs (dpIsArgs_r x) (dpIsArgs_nmv x)))
  | DPrt_DpIsNot x => Prt_PU (UPrt_UIsNot (Build_UIsNotArgs (dpIsNotArgs_r x) (dpIsNotArgs_nmv x)))
  end.
(* a condition of a definition: true where its parts are joined by AND, and its parts *)
Definition dcn_m (c : Dcn) : bool * list Prt :=
  match c with
  | Dcn_DcOne x => (true, [dprt_m (dcOneArgs_dprt x)])
  | Dcn_DcAnd x => (true, List.map dprt_m (dcAndArgs_dprt x))
  | Dcn_DcOr x => (false, List.map dprt_m (dcOrArgs_dprt x))
  end.
Definition line_def_m (l : Line) : option (string * (string * Dcn)) :=
  match l with
  | Line_LDef (Def_DefOne x) => Some (defOneArgs_nmv x, (defOneArgs_r x, defOneArgs_dcn x))
  | Line_LDef (Def_DefAll x) => Some (defAllArgs_nmv x, (defAllArgs_r x, defAllArgs_dcn x))
  | Line_LDef (Def_DefAllOf x) => Some (defAllOfArgs_nmv x, (defAllOfArgs_r x, defAllOfArgs_dcn x))
  | _ => None
  end.
Definition with_names_m (cx : Ctx) (ns : list NameVal) : Ctx :=
  Build_Ctx (ctx_host cx) (ctx_decls cx) (ctx_rules cx) (ctx_act cx) (ctx_inputs cx) (ctx_store cx) (ctx_allocated cx) (ctx_now cx) ns.
Definition name_entry_m (cx : Ctx) (acc : list NameVal) (n r : string) (c : Dcn) : NameVal :=
  let here := with_names_m cx acc in
  Build_NameVal n r (if fst (dcn_m c) then forallb (part_holds_m here) (snd (dcn_m c)) else existsb (part_holds_m here) (snd (dcn_m c))).
Fixpoint names_m (cx : Ctx) (acc : list NameVal) (ls : list Line) : list NameVal :=
  match ls with
  | [] => acc
  | l :: rest =>
      match line_def_m l with
      | None => names_m cx acc rest
      | Some (n, (r, c)) => names_m cx (List.app acc [name_entry_m cx acc n r c]) rest
      end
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
  | Prt_PU (UPrt_UIs x) => [ReadsRecord (uIsArgs_r x)]
  | Prt_PU (UPrt_UIsNot x) => [ReadsRecord (uIsNotArgs_r x)]
  | Prt_PU (UPrt_UFound x) => [ReadsId (uFoundArgs_ref x)]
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

Lemma and_fold : forall {A} (f : A -> bool) xs, hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.and a b) true (hydra.core.lib.lists.map f xs) = forallb f xs.
Proof. intros A f xs. exact (all_b_map f xs). Qed.
Lemma or_fold : forall {A} (f : A -> bool) xs, hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map f xs) = existsb f xs.
Proof. intros A f xs. exact (any_b_map f xs). Qed.

Lemma itemCovers_eq : forall cx i k, itemCovers cx i k = item_covers_m cx i k.
Proof.
  intros cx [m|x|x] k; try reflexivity.
  unfold itemCovers, item_covers_m. rewrite eqStr_spec. f_equal. unfold hydra.core.lib.strings.concat. simpl. rewrite ?append_assoc_s. simpl. rewrite ?append_nil_s. reflexivity.
Qed.

Lemma listCovers_eq : forall cx n k, listCovers cx n k = list_covers_m cx n k.
Proof.
  intros cx n k. unfold listCovers, list_covers_m, hydra.core.lib.optionals.match_.
  destruct (hydra.core.lib.lists.find (fun d => eqStr (listDecl_name d) n) (decls_lists (ctx_decls cx))) as [d|]; [|reflexivity].
  rewrite or_fold. apply existsb_congr. intros i. apply itemCovers_eq.
Qed.

Lemma anyExceeds_eq : forall cx n r, anyExceeds cx n r = any_exceeds_m cx n r.
Proof.
  intros cx n r. unfold anyExceeds, any_exceeds_m, hydra.core.lib.lists.length. rewrite or_fold. apply existsb_congr. intros k.
  rewrite listCovers_eq. unfold hydra.core.lib.logic.and, hydra.core.lib.optionals.match_, hydra.core.lib.math.sub.
  destruct (hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx)) as [[t|u|u]|]; try (rewrite andb_false_r; reflexivity).
  rewrite exceedsOp_eq. reflexivity.
Qed.

Lemma anyHolds_eq : forall cx u, anyHolds cx u = any_holds_m cx u.
Proof.
  intros cx [m|m|m|m|x]; try reflexivity. unfold anyHolds, any_holds_m. destruct (uAnyArgs_op x); try reflexivity.
  - apply anyExceeds_eq.
  - unfold hydra.core.lib.logic.not. rewrite anyExceeds_eq. reflexivity.
Qed.

Lemma cmpHolds_eq : forall cx c, cmpHolds cx c = cmp_holds_m cx c.
Proof.
  intros cx [x|u]. - unfold cmpHolds, cmp_holds_m. destruct (cmpOfArgs_op x); simpl; rewrite ?sameOp_eq, ?exceedsOp_eq; reflexivity.
  - exact (anyHolds_eq cx u).
Qed.

Lemma existsFor_eq : forall cx r ref, existsFor cx r ref = record_exists_m cx r ref.
Proof. intros cx r ref. unfold existsFor, record_exists_m. destruct (refOperand cx ref); reflexivity. Qed.

Lemma condParts_eq : forall c, condParts c = cond_parts_m c.
Proof. intros [p|x|x]; reflexivity. Qed.

Lemma partHolds_eq : forall cx p, partHolds cx p = part_holds_m cx p.
Proof.
  intros cx [m|x|x|u]; unfold partHolds, part_holds_m.
  - apply cmpHolds_eq.
  - apply existsFor_eq.
  - unfold hydra.core.lib.logic.not. rewrite existsFor_eq. reflexivity.
  - destruct u; reflexivity.
Qed.

(* the interpreter's table of names is the meaning's fold over the lines *)
Lemma definedVal_eq : forall r v, definedVal r v = dval_m r v.
Proof. intros r [x|x|x|x]; reflexivity. Qed.
Lemma definedPart_eq : forall p, definedPart p = dprt_m p.
Proof. intros [x|x|x|x|x]; try reflexivity. Qed.
Lemma definedBody_eq : forall c, definedBody c = Build_DefParts (fst (dcn_m c)) (snd (dcn_m c)).
Proof.
  intros [x|x|x]; simpl; [rewrite definedPart_eq; reflexivity| | ]; unfold hydra.core.lib.lists.map;
    f_equal; apply map_ext; intros p; apply definedPart_eq.
Qed.
Lemma definedLines_cons : forall l rest,
  definedLines (l :: rest) = match line_def_m l with Some (n, (r, c)) => Build_NameDef n r (definedBody c) :: definedLines rest | None => definedLines rest end.
Proof.
  intros l rest. unfold definedLines, hydra.core.lib.lists.bind. simpl. destruct l; try reflexivity. destruct d; reflexivity.
Qed.
Definition name_step_i (cx : Ctx) (acc : list NameVal) (nd : NameDef) : list NameVal :=
  let b := nameDef_body nd in let here := withNames cx acc in
  hydra.core.lib.lists.concat2 acc [Build_NameVal (nameDef_name nd) (nameDef_rec nd)
    (hydra.core.lib.logic.ifElse (defParts_andJoin b)
       (hydra.core.lib.lists.foldl (fun a b2 => hydra.core.lib.logic.and a b2) true (hydra.core.lib.lists.map (fun p => partHolds here p) (defParts_parts b)))
       (hydra.core.lib.lists.foldl (fun a b2 => hydra.core.lib.logic.or a b2) false (hydra.core.lib.lists.map (fun p => partHolds here p) (defParts_parts b))))].
Lemma nameTable_is_fold : forall cx ls, nameTable cx ls = List.fold_left (name_step_i cx) (definedLines ls) [].
Proof. intros cx ls. reflexivity. Qed.
Lemma name_step_eq : forall cx acc n r c, name_step_i cx acc (Build_NameDef n r (definedBody c)) =
  List.app acc [name_entry_m cx acc n r c].
Proof.
  intros cx acc n r c. unfold name_step_i. cbn [nameDef_body nameDef_name nameDef_rec]. rewrite definedBody_eq. cbn [defParts_andJoin defParts_parts].
  unfold name_entry_m, hydra.core.lib.lists.concat2, hydra.core.lib.logic.ifElse. rewrite and_fold, or_fold.
  assert (Hw : withNames cx acc = with_names_m cx acc) by reflexivity. rewrite Hw.
  replace (forallb (fun p => partHolds (with_names_m cx acc) p) (snd (dcn_m c))) with (forallb (part_holds_m (with_names_m cx acc)) (snd (dcn_m c)))
    by (apply forallb_congr; intros p; symmetry; apply partHolds_eq).
  replace (existsb (fun p => partHolds (with_names_m cx acc) p) (snd (dcn_m c))) with (existsb (part_holds_m (with_names_m cx acc)) (snd (dcn_m c)))
    by (apply existsb_congr; intros p; symmetry; apply partHolds_eq).
  reflexivity.
Qed.
Lemma nameTable_fold : forall cx ls acc, List.fold_left (name_step_i cx) (definedLines ls) acc = names_m cx acc ls.
Proof.
  intros cx ls. induction ls as [|l rest IH]; intros acc; [reflexivity|].
  rewrite definedLines_cons. cbn [names_m]. destruct (line_def_m l) as [[n [r c]]|]; [|apply IH]. cbn [fold_left]. rewrite name_step_eq. apply IH.
Qed.
Lemma nameTable_eq : forall cx ls, nameTable cx ls = names_m cx [] ls.
Proof. intros cx ls. rewrite nameTable_is_fold. apply nameTable_fold. Qed.
Print Assumptions nameTable_eq.
Print Assumptions partHolds_eq.
Print Assumptions anyHolds_eq.
Print Assumptions cmpHolds_eq.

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
  - destruct u; try reflexivity; simpl; (first [rewrite keyBad_read | rewrite refBad_read]); simpl; rewrite orb_false_r; reflexivity.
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
