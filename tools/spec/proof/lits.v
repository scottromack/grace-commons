(* lits.v: what the check's literals say of one call (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, step 5, the link from the check to the two theorems). Proves iface.v's Hexcl: of two rules in force on one call, the check's
   `exclusive` finds no literal of one that the other denies. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Numbers.DecimalString Stdlib.Numbers.DecimalZ.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading iface.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ strings *)
Lemma app_cancel : forall (p a b : string), (p ++ a = p ++ b)%string -> a = b.
Proof. induction p as [|x p IH]; simpl; intros a b H; [exact H|]. inversion H. apply IH, H1. Qed.
Ltac peel H := repeat match type of H with String _ _ = String _ _ => let H1 := fresh "H" in injection H as H1; rename H1 into H end.

Lemma concat4 : forall a b c d : string, hydra.core.lib.strings.concat [a; b; c; d] = (a ++ b ++ c ++ d)%string.
Proof. intros. unfold hydra.core.lib.strings.concat. simpl. rewrite !append_assoc_s. reflexivity. Qed.
Lemma concat2_app : forall a b : string, hydra.core.lib.strings.concat2 a b = (a ++ b)%string.
Proof. reflexivity. Qed.

(* the printed whole numbers differ where the numbers do *)
Lemma printInt32_inj : forall a b, hydra.core.lib.literals.printInt32 a = hydra.core.lib.literals.printInt32 b -> a = b.
Proof.
  intros a b H. unfold hydra.core.lib.literals.printInt32 in H.
  assert (Ha : forall n, Z.to_int n <> Decimal.Pos Decimal.Nil /\ Z.to_int n <> Decimal.Neg Decimal.Nil).
  { intros n. split; intro E; pose proof (DecimalZ.of_to n) as Hn; rewrite E in Hn; simpl in Hn; subst n; simpl in E; discriminate E. }
  pose proof (NilZero.isi (Z.to_int a) (proj1 (Ha a)) (proj2 (Ha a))) as Ia.
  pose proof (NilZero.isi (Z.to_int b) (proj1 (Ha b)) (proj2 (Ha b))) as Ib.
  rewrite H in Ia. rewrite Ia in Ib. inversion Ib.
  apply DecimalZ.to_int_inj. exact H1.
Qed.

(* ------------------------------------------------------------------------------------------------ the literals' sources *)
(* A literal of the check is one of two things: a comparison with its sign, or EXISTS/no EXISTS of a record for an input. *)
Inductive Src : Type := SCmp (m : Cmp) | SEx (r : string) (ref : Ref) (pos : bool) | SIs (nmv : string) (pos : bool) | SFound (nmv : string) (ref : Ref) (pos : bool).

Definition src_lit (s : Src) : Lit :=
  match s with
  | SCmp m => litOfCmp m
  | SEx r ref pos => Build_Lit ["E"; r; refName ref] pos
  | SIs nmv pos => Build_Lit ["is"; nmv] pos
  | SFound nmv ref pos => Build_Lit ["located"; nmv; refName ref] pos
  end.
Definition src_true (cx : Ctx) (s : Src) : bool :=
  match s with
  | SCmp m => cmpHolds cx m
  | SEx r ref pos => Bool.eqb (existsFor cx r ref) pos
  | SIs nmv pos => Bool.eqb (nameHolds cx nmv) pos
  | SFound nmv ref pos => Bool.eqb (foundHolds cx nmv ref) pos
  end.

(* a part of a condition is a literal's source: a comparison, EXISTS or no EXISTS, or a part no run gives a meaning yet, which is the source a comparison no run gives a meaning
   yet is (the one word `?`, never true) *)
Definition unk_src : Src := SCmp (Cmp_CLat (UCmp_UMal (Val_VBlank tt))).
Definition partSrc (p : Prt) : Src :=
  match p with
  | Prt_PCmp m => SCmp m
  | Prt_PEx x => SEx (pExArgs_r x) (pExArgs_ref x) true
  | Prt_PNoEx x => SEx (pNoExArgs_r x) (pNoExArgs_ref x) false
  | Prt_PU (UPrt_UIs x) => SIs (uIsArgs_nmv x) true
  | Prt_PU (UPrt_UIsNot x) => SIs (uIsNotArgs_nmv x) false
  | Prt_PU (UPrt_UFound x) => match uFoundArgs_qn x with Qn_QnA _ => SFound (uFoundArgs_nmv x) (uFoundArgs_ref x) true | Qn_QnNo _ => SFound (uFoundArgs_nmv x) (uFoundArgs_ref x) false | _ => unk_src end
  | Prt_PU _ => unk_src
  end.
Definition condSrcs (c : Cond) : list Src :=
  match c with Cond_COr _ => [] | _ => List.map partSrc (condParts c) end.

Lemma condParts_one : forall p, condParts (Cond_COne p) = [p]. Proof. reflexivity. Qed.
Lemma condParts_and : forall x, condParts (Cond_CAnd x) = cAndArgs_prt x :: List.map (fun y => match y with PrtA_PrtAOf v => v end) (cAndArgs_prta x).
Proof. reflexivity. Qed.
Lemma partLit_src : forall p, partLit p = src_lit (partSrc p).
Proof. intros [m|x|x|u]; try reflexivity. destruct u; try reflexivity. destruct u as [qn nm rf]. simpl. destruct qn; reflexivity. Qed.
Lemma partHolds_src : forall cx p, partHolds cx p = src_true cx (partSrc p).
Proof.
  intros cx [m|x|x|u]; try reflexivity.
  all: try (simpl; destruct (existsFor cx (pExArgs_r x) (pExArgs_ref x)); reflexivity).
  destruct u; try reflexivity; simpl; repeat match goal with |- context [nameHolds cx ?n] => destruct (nameHolds cx n) end; try reflexivity.
  destruct u as [qn nm rf]; simpl; destruct qn; simpl; repeat match goal with |- context [foundHolds cx ?n ?r] => destruct (foundHolds cx n r) end; reflexivity.
Qed.

Lemma condLits_srcs : forall c, condLits c = List.map src_lit (condSrcs c).
Proof.
  intros c. destruct c as [p|x|x].
  - unfold condLits, condSrcs. cbv beta iota. assert (E : condParts (Cond_COne p) = [p]) by reflexivity. rewrite E. simpl.
    unfold hydra.core.lib.lists.cons_. rewrite partLit_src. reflexivity.
  - unfold condLits, condSrcs. cbv beta iota. unfold hydra.core.lib.lists.map. rewrite List.map_map. apply List.map_ext. intros p. apply partLit_src.
  - reflexivity.
Qed.

Lemma condHolds_parts : forall cx c, condHolds cx c = true -> match c with Cond_COr _ => True | _ => forall p, In p (condParts c) -> partHolds cx p = true end.
Proof.
  intros cx c H. destruct c as [p|x|x]; try exact I.
  - intros q Hq. simpl in Hq. destruct Hq as [<-|[]]. exact H.
  - intros q Hq. unfold condHolds in H. cbv beta iota in H. unfold hydra.core.lib.lists.map in H.
    change (all_b (List.map (fun p => partHolds cx p) (condParts (Cond_CAnd x))) = true) in H. rewrite all_b_map in H. rewrite forallb_forall in H. apply H. exact Hq.
Qed.

Lemma condHolds_srcs : forall cx c, condHolds cx c = true -> forall s, In s (condSrcs c) -> src_true cx s = true.
Proof.
  intros cx c H s Hs. pose proof (condHolds_parts cx c H) as Hp. destruct c as [p|x|x]; unfold condSrcs in Hs; cbv beta iota in Hs.
  - assert (E : condParts (Cond_COne p) = [p]) by reflexivity. rewrite E in Hs. simpl in Hs. destruct Hs as [<-|[]]. rewrite <- partHolds_src. exact (Hp p (or_introl eq_refl)).
  - apply in_map_iff in Hs. destruct Hs as [q [<- Hq]]. rewrite <- partHolds_src. exact (Hp q Hq).
  - destruct Hs.
Qed.

(* ------------------------------------------------------------------------------------------------ the words of an atom *)
(* The check prints a literal's atom as a list of words: a comparison as its operator then the words of its two sides (a side is a kind word
   and the one, or two, words that name it), EXISTS as `E`, the record and the input. Two atoms are the same where the words are the same, and
   that needs no word of a name to be free of any mark: the kind word fixes how many words a side takes. *)
Lemma showVal_operand : forall cx v w A B, (showVal v ++ A = showVal w ++ B)%list -> operandOf cx v = operandOf cx w /\ A = B.
Proof.
  intros cx v w A B H.
  destruct v as [r|x|u|b|m]; destruct w as [r'|x'|u'|b'|m']; try (destruct m); try (destruct m'); unfold showVal in H; simpl in H; try discriminate H.
  all: first [ solve [injection H as H1 H; split; [|exact H]; simpl; unfold refOperand; rewrite H1; reflexivity]
             | solve [injection H as H1 H2 H; split; [|exact H]; simpl; rewrite H1, H2; reflexivity]
             | solve [injection H as H1 H; split; [|exact H]; simpl; rewrite H1; reflexivity]
             | solve [injection H as H; split; [reflexivity|exact H]]
             | solve [injection H as H1 H2; discriminate H1] ].
Qed.

Definition opname (o : Op) : string := match o with Op_OEq _ => "eq" | Op_ONeq _ => "eq" | Op_OExc _ => "exc" | Op_ONexc _ => "exc" | Op_OPre _ => "pre" | Op_ONpre _ => "pre" end.
Definition opsign (o : Op) : bool := match o with Op_OEq _ => true | Op_ONeq _ => false | Op_OExc _ => true | Op_ONexc _ => false | Op_OPre _ => true | Op_ONpre _ => false end.
Lemma litOfCmp_cmp : forall v op v2, litOfCmp (Cmp_CmpOf (Build_CmpOfArgs v op v2)) = Build_Lit (opname op :: showVal v ++ showVal v2)%list (opsign op).
Proof. intros v op v2. destruct op; reflexivity. Qed.
(* a comparison no run gives a meaning yet is a literal of its own: the one word `?`, true (it is never true of a call: cmp_holds_m gives it false); a string input of a named list that
   EXCEEDS a bound (or DOES NOT) is the atom `any`, the name and the bound's words, with the operator's sign *)
Lemma litOfCmp_lat : forall y, (forall n op v, y <> UCmp_UAny (Build_UAnyArgs n op v)) -> litOfCmp (Cmp_CLat y) = Build_Lit ["?"] true.
Proof. intros [a|a|a|a|[n op v]] H; try reflexivity. exfalso. exact (H n op v eq_refl). Qed.
Lemma litOfCmp_any : forall n op v, litOfCmp (Cmp_CLat (UCmp_UAny (Build_UAnyArgs n op v))) =
  match op with Op_OExc _ => Build_Lit ("any" :: n :: showVal v)%list true | Op_ONexc _ => Build_Lit ("any" :: n :: showVal v)%list false | _ => Build_Lit ["?"] true end.
Proof. intros n op v. destruct op; reflexivity. Qed.
Lemma litOfCmp_lat_atom : forall y, lit_atom (litOfCmp (Cmp_CLat y)) = ["?"] \/ exists n v, lit_atom (litOfCmp (Cmp_CLat y)) = "any" :: n :: showVal v.
Proof.
  intros [a|a|a|a|[n op v]]; try (left; reflexivity). destruct op; try (left; reflexivity); right; exists n, v; reflexivity.
Qed.
Lemma src_lit_ex : forall r ref p, src_lit (SEx r ref p) = Build_Lit ["E"; r; refName ref] p.
Proof. intros. reflexivity. Qed.


(* the words of a comparison's atom begin with its operator's word: never the words of EXISTS, of a name, of a found record *)
Lemma cmp_not_E : forall m r i, lit_atom (litOfCmp m) <> ["E"; r; i].
Proof. intros [[v op v2]|y] r i; [rewrite litOfCmp_cmp; destruct op; simpl; intros H; discriminate H|]. destruct (litOfCmp_lat_atom y) as [E|[n [v E]]]; rewrite E; simpl; intros H; discriminate H. Qed.
Lemma cmp_not_is : forall m n, lit_atom (litOfCmp m) <> ["is"; n].
Proof. intros [[v op v2]|y] n; [rewrite litOfCmp_cmp; destruct op; simpl; intros H; discriminate H|]. destruct (litOfCmp_lat_atom y) as [E|[n' [v E]]]; rewrite E; simpl; intros H; discriminate H. Qed.
Lemma cmp_not_found : forall m n i, lit_atom (litOfCmp m) <> ["located"; n; i].
Proof. intros [[v op v2]|y] n i; [rewrite litOfCmp_cmp; destruct op; simpl; intros H; discriminate H|]. destruct (litOfCmp_lat_atom y) as [E|[n' [v E]]]; rewrite E; simpl; intros H; discriminate H. Qed.
(* the atom of a comparison that is no comparison of a list's input begins with its operator's word, which is not `any` nor `?` *)
Lemma cmp_not_lat : forall v op v2 y, lit_atom (litOfCmp (Cmp_CmpOf (Build_CmpOfArgs v op v2))) <> lit_atom (litOfCmp (Cmp_CLat y)).
Proof.
  intros v op v2 y. rewrite litOfCmp_cmp. destruct (litOfCmp_lat_atom y) as [E|[n [w E]]]; rewrite E; destruct op; simpl; intros H; discriminate H.
Qed.
Ltac cross A :=
  cbn [src_lit lit_atom] in A;
  first [ discriminate A
        | exact (False_rect _ (cmp_not_E _ _ _ A)) | exact (False_rect _ (cmp_not_E _ _ _ (eq_sym A)))
        | exact (False_rect _ (cmp_not_is _ _ A)) | exact (False_rect _ (cmp_not_is _ _ (eq_sym A)))
        | exact (False_rect _ (cmp_not_found _ _ _ A)) | exact (False_rect _ (cmp_not_found _ _ _ (eq_sym A))) ].
Lemma found_same_ref : forall cx n r1 r2, refName r1 = refName r2 -> foundHolds cx n r1 = foundHolds cx n r2.
Proof.
  intros cx n r1 r2 E. unfold foundHolds, hydra.core.lib.optionals.match_. destruct (hydra.core.lib.lists.find _ _) as [v|]; [|reflexivity].
  assert (H : existsFor cx (nameVal_rec v) r1 = existsFor cx (nameVal_rec v) r2) by (unfold existsFor, refOperand; rewrite E; reflexivity). rewrite H. reflexivity.
Qed.

(* two comparisons of one atom compare the same operator, and each side's operand is the same *)
Lemma cmp_atom_inj : forall cx v op v2 w op' w2,
  lit_atom (litOfCmp (Cmp_CmpOf (Build_CmpOfArgs v op v2))) = lit_atom (litOfCmp (Cmp_CmpOf (Build_CmpOfArgs w op' w2))) ->
  opname op = opname op' /\ operandOf cx v = operandOf cx w /\ operandOf cx v2 = operandOf cx w2.
Proof.
  intros cx v op v2 w op' w2 A. rewrite !litOfCmp_cmp in A. cbn [lit_atom] in A. injection A as Hn A.
  destruct (showVal_operand cx v w _ _ A) as [E3 E4]. split; [exact Hn|]. split; [exact E3|].
  apply (proj1 (showVal_operand cx v2 w2 [] [] (eq_trans (app_nil_r _) (eq_trans E4 (eq_sym (app_nil_r _)))))).
Qed.

(* two literals with one atom and opposite signs are not both true: the atom says one thing of the call, and a sign is whether it holds or not *)
Lemma bool_contra : forall b : bool, b = true -> negb b = true -> False. Proof. intros [|] H1 H2; discriminate. Qed.

Lemma src_excl : forall cx s1 s2,
  lit_atom (src_lit s1) = lit_atom (src_lit s2) -> lit_positive (src_lit s1) <> lit_positive (src_lit s2) ->
  src_true cx s1 = true -> src_true cx s2 = true -> False.
Proof.
  intros cx s1 s2 A P T1 T2.
  destruct s1 as [m|r ref p|n p|n0 rf p0]; destruct s2 as [m'|r' ref' p'|n' p''|n0' rf' p0']; try (cross A).
  - destruct m as [[v op v2]|y]; destruct m' as [[w op' w2]|y'].
    + cbn [src_lit] in A, P. destruct (cmp_atom_inj cx _ _ _ _ _ _ A) as [Hn [E3 E4]].
      rewrite !litOfCmp_cmp in P. cbn [lit_positive] in P. cbn [src_true cmpHolds cmpOfArgs_val cmpOfArgs_op cmpOfArgs_val2] in T1, T2.
      destruct op as [u|u|u|u|u|u]; destruct op' as [u'|u'|u'|u'|u'|u']; simpl in Hn, P; try (exfalso; apply P; reflexivity); try discriminate Hn;
        (rewrite E3, E4 in T1; unfold hydra.core.lib.logic.not in T1, T2; first [exact (bool_contra _ T1 T2) | exact (bool_contra _ T2 T1)]).
    + exfalso. cbn [src_lit] in A. exact (cmp_not_lat v op v2 y' A).
    + exfalso. cbn [src_lit] in A. exact (cmp_not_lat w op' w2 y (eq_sym A)).
    + cbn [src_lit] in A, P. destruct y as [a|a|a|a|[n op v]]; destruct y' as [a'|a'|a'|a'|[n' op' v']]; cbn [src_true cmpHolds anyHolds] in T1, T2; try discriminate T1; try discriminate T2.
      destruct op as [u|u|u|u|u|u]; destruct op' as [u'|u'|u'|u'|u'|u']; cbn [anyHolds uAnyArgs_op] in T1, T2; try discriminate T1; try discriminate T2;
        rewrite !litOfCmp_any in A, P; cbn [lit_atom lit_positive] in A, P; try (exfalso; apply P; reflexivity);
        injection A as En Av; destruct (showVal_operand cx v v' [] [] (eq_trans (app_nil_r _) (eq_trans Av (eq_sym (app_nil_r _))))) as [Eo _];
        cbn [uAnyArgs_nmv uAnyArgs_val] in *; subst n'; rewrite <- Eo in T2; unfold hydra.core.lib.logic.not in T1, T2; first [exact (bool_contra _ T1 T2) | exact (bool_contra _ T2 T1)].
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1 E2. subst r'.
    assert (Ee : existsFor cx r ref = existsFor cx r ref').
    { unfold existsFor, refOperand. rewrite E2. reflexivity. }
    simpl in T1, T2. rewrite <- Ee in T2. apply P. apply Bool.eqb_prop in T1. apply Bool.eqb_prop in T2. congruence.
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1. subst n'.
    simpl in T1, T2. apply P. apply Bool.eqb_prop in T1. apply Bool.eqb_prop in T2. congruence.
  - cbn [src_lit lit_atom lit_positive] in A, P. injection A as E1 E2. subst n0'. simpl in T1, T2. rewrite (found_same_ref cx n0 rf rf' E2) in T1.
    apply P. apply Bool.eqb_prop in T1. apply Bool.eqb_prop in T2. congruence.
Qed.

(* ------------------------------------------------------------------------------------------------ the call as it is read *)
Lemma read_call_facts : forall sp h st c cx, read_call sp h st c = Some cx ->
  ctx_decls cx = declsOf sp /\ ctx_rules cx = spec_rules sp /\
  List.find (fun d => String.eqb (actDecl_name d) (actDecl_name (ctx_act cx))) (decls_acts (ctx_decls cx)) = Some (ctx_act cx) /\
  ctx_inputs cx = callInputs (ctx_act cx) (call_inputs c).
Proof.
  intros sp h st c cx H. unfold read_call in H.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp))) as [a|] eqn:E; try discriminate.
  inversion H; subst; simpl. repeat split. 
  pose proof (List.find_some _ _ E) as [Hin Hn]. apply String.eqb_eq in Hn.
  rewrite <- E. apply find_congr. intros d. rewrite Hn. reflexivity.
Qed.

Lemma actOf_ctx : forall cx, List.find (fun d => String.eqb (actDecl_name d) (actDecl_name (ctx_act cx))) (decls_acts (ctx_decls cx)) = Some (ctx_act cx) ->
  actOf (ctx_decls cx) (actDecl_name (ctx_act cx)) = Some (ctx_act cx).
Proof. intros cx H. unfold actOf. rewrite lists_find. rewrite <- H. apply find_congr. intros d. apply eqStr_spec. Qed.

(* ------------------------------------------------------------------------------------------------ the inputs, by number and by name *)
Lemma range_aux_length : forall k cur, List.length (hydra.core.lib.math.range_aux k cur) = k.
Proof. induction k as [|k IH]; intros cur; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma indices_is_range : forall n, 0 <= n -> indices n = hydra.core.lib.math.range_aux (Z.to_nat n) 1.
Proof.
  intros n Hn. unfold indices, hydra.core.lib.lists.filter, hydra.core.lib.math.range, hydra.core.lib.math.add.
  assert (Hl : Z.leb (n + 1 - 1 + 1) 0 = false) by (apply Z.leb_gt; lia). rewrite Hl.
  assert (Hk : Z.to_nat (n + 1 - 1 + 1) = S (Z.to_nat n)) by lia. rewrite Hk.
  assert (G : forall k c, c + Z.of_nat k = n + 1 -> List.filter (fun i => hydra.core.lib.logic.not (gtZ i n)) (hydra.core.lib.math.range_aux (S k) c) = hydra.core.lib.math.range_aux k c).
  { induction k as [|k IH]; intros c Hc; simpl.
    - rewrite gtZ_spec. unfold hydra.core.lib.logic.not. assert (Z.gtb c n = true) by (rewrite Z.gtb_ltb; apply Z.ltb_lt; lia). rewrite H. reflexivity.
    - rewrite gtZ_spec. unfold hydra.core.lib.logic.not. assert (Z.gtb c n = false) by (rewrite Z.gtb_ltb; apply Z.ltb_ge; lia). rewrite H. simpl.
      f_equal. apply IH. lia. }
  apply G. lia.
Qed.

Lemma indices_length : forall n, 0 <= n -> List.length (indices n) = Z.to_nat n.
Proof. intros n Hn. rewrite indices_is_range by exact Hn. apply range_aux_length. Qed.

Lemma callInputs_length : forall a is_, hydra.core.lib.lists.length (callInputs a is_) = hydra.core.lib.lists.length (actDecl_ins a).
Proof.
  intros a is_. unfold callInputs, hydra.core.lib.lists.length, hydra.core.lib.lists.map. rewrite List.length_map.
  rewrite indices_length by (unfold hydra.core.lib.lists.length; lia). unfold hydra.core.lib.lists.length. rewrite Nat2Z.id. reflexivity.
Qed.

Lemma input_name : forall cx j, 1 <= j -> j <= hydra.core.lib.lists.length (ctx_inputs cx) ->
  inputOf cx (hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"; hydra.core.lib.literals.printInt32 j]) = hydra.core.lib.lists.at_ (j - 1) (ctx_inputs cx).
Proof.
  intros cx j H1 H2. unfold inputOf. rewrite lists_find.
  assert (Hf : List.find (fun i => eqStr (hydra.core.lib.strings.concat2 (hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"]) (hydra.core.lib.literals.printInt32 i))
                                       (hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"; hydra.core.lib.literals.printInt32 j])) (indices (hydra.core.lib.lists.length (ctx_inputs cx))) = Some j).
  { destruct (List.find _ (indices _)) as [i|] eqn:Ef.
    - destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [Hp [Hin _]]. f_equal. rewrite eqStr_spec in Hp. apply String.eqb_eq in Hp.
      rewrite concat2_app in Hp. unfold hydra.core.lib.strings.concat in Hp. simpl in Hp. rewrite !append_assoc_s in Hp. simpl in Hp.
      peel Hp. apply app_cancel in Hp. peel Hp. apply printInt32_inj in Hp. exact Hp.
    - exfalso. pose proof (find_none_all _ _ Ef j) as H. assert (Hj : In j (indices (hydra.core.lib.lists.length (ctx_inputs cx)))) by (apply indices_spec; lia). specialize (H Hj). cbv beta in H.
      assert (Hc : (hydra.core.lib.strings.concat2 (hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"]) (hydra.core.lib.literals.printInt32 j)) = hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"; hydra.core.lib.literals.printInt32 j]).
      { rewrite concat2_app. unfold hydra.core.lib.strings.concat. simpl. rewrite !append_assoc_s. reflexivity. }
      rewrite Hc, eqStr_spec, eqb_reflx_str in H. discriminate. }
  unfold hydra.core.lib.lists.cons_. rewrite Hf. reflexivity.
Qed.

Lemma input_name_none : forall cx, inputOf cx "" = None.
Proof.
  intros cx. unfold inputOf. rewrite lists_find.
  assert (Hn : List.find (fun i => eqStr (hydra.core.lib.strings.concat2 (hydra.core.lib.strings.concat ["inp_"; actDecl_no (ctx_act cx); "_"]) (hydra.core.lib.literals.printInt32 i)) "") (indices (hydra.core.lib.lists.length (ctx_inputs cx))) = None).
  { destruct (List.find _ _) as [i|] eqn:Ef; [|reflexivity]. exfalso. destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [Hp _].
    rewrite eqStr_spec in Hp. apply String.eqb_eq in Hp. rewrite concat2_app in Hp. unfold hydra.core.lib.strings.concat in Hp. simpl in Hp. discriminate Hp. }
  unfold hydra.core.lib.lists.cons_. rewrite Hn. reflexivity.
Qed.

Lemma names_one_ex : forall sp h st c cx r, read_call sp h st c = Some cx ->
  names_one cx r = existsFor cx r (Ref_RBare (keyOf (ctx_decls cx) (actDecl_name (ctx_act cx)) r)).
Proof.
  intros sp h st c cx r Hr. destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru [Hf Hi]]].
  unfold names_one, addressed, keyText, existsFor, refOperand, keyOf. rewrite (actOf_ctx cx Hf). unfold hydra.core.lib.optionals.match_ at 1.
  change (keyFld (ctx_decls cx) r) with (keyField cx r).
  cbn [refName optionals.match_].
  destruct (keyField cx r) as [kf|] eqn:Ek.
  2: { cbn [optionals.match_]. rewrite (input_name_none cx). reflexivity. }
  cbn [optionals.match_].
  change (fldWords (ctx_decls cx) r kf) with (fieldWords cx r kf).
  destruct (fieldWords cx r kf) as [w|] eqn:Ew.
  2: { cbn [optionals.match_]. rewrite (input_name_none cx). reflexivity. }
  cbn [optionals.match_]. unfold inputByWords.
  match goal with |- context [hydra.core.lib.lists.find ?p ?l] => destruct (hydra.core.lib.lists.find p l) as [j|] eqn:Ej end.
  2: { cbn [optionals.match_]. rewrite (input_name_none cx). reflexivity. }
  cbn [optionals.match_].
  rewrite lists_find in Ej. destruct (find_first_sorted _ _ _ (indices_sorted _) Ej) as [_ [Hin _]]. apply indices_spec in Hin.
  assert (Hlen : hydra.core.lib.lists.length (ctx_inputs cx) = hydra.core.lib.lists.length (actDecl_ins (ctx_act cx))) by (rewrite Hi; apply callInputs_length).
  unfold hydra.core.lib.lists.cons_. rewrite (input_name cx j) by lia. unfold hydra.core.lib.math.sub.
  destruct (hydra.core.lib.lists.at_ (j - 1) (ctx_inputs cx)) as [i|]; [|reflexivity].
  destruct i as [t|u|u]; reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ the check's `exclusive` *)
Lemma eqWords_spec : forall a b, eqWords a b = true -> a = b.
Proof.
  intros a b H. unfold eqWords, hydra.core.lib.logic.and in H. apply andb_prop in H. destruct H as [Hl Hz].
  rewrite eqZ_spec in Hl. apply Z.eqb_eq in Hl. unfold hydra.core.lib.lists.length in Hl.
  unfold hydra.core.lib.lists.foldl in Hz. rewrite fold_and in Hz. simpl in Hz.
  assert (Hn : List.length a = List.length b) by lia. clear Hl. revert b Hn Hz.
  induction a as [|x a IH]; intros [|y b] Hn Hz; simpl in Hn; try discriminate Hn; [reflexivity|].
  simpl in Hz. apply andb_prop in Hz. destruct Hz as [H1 H2].
  rewrite eqStr_spec in H1. apply String.eqb_eq in H1. subst y. f_equal. apply IH; [lia|exact H2].
Qed.

Lemma eqWords_refl : forall a, eqWords a a = true.
Proof.
  intros a. unfold eqWords, hydra.core.lib.logic.and. rewrite eqZ_spec, Z.eqb_refl. simpl. unfold hydra.core.lib.lists.foldl. rewrite fold_and. simpl.
  induction a as [|x a IH]; [reflexivity|]. simpl. rewrite eqStr_spec, eqb_reflx_str. exact IH.
Qed.

Lemma exclusive_find : forall a b, exclusive a b = true ->
  exists x y, In x a /\ In y b /\ lit_atom x = lit_atom y /\ lit_positive x <> lit_positive y.
Proof.
  intros a b H. unfold exclusive in H. unfold hydra.core.lib.lists.foldl, hydra.core.lib.lists.map in H.
  rewrite fold_or in H. simpl in H. apply existsb_exists in H. destruct H as [bx [Hbx Ebx]]. apply in_map_iff in Hbx. destruct Hbx as [x [Ex Hx]]. subst bx.
  rewrite fold_or in Ebx. simpl in Ebx. apply existsb_exists in Ebx. destruct Ebx as [bY [HbY EbY]]. apply in_map_iff in HbY. destruct HbY as [y [Ey Hy]]. subst bY.
  exists x, y. repeat split; auto.
  - unfold hydra.core.lib.logic.and in EbY. apply andb_prop in EbY. destruct EbY as [E1 _]. exact (eqWords_spec _ _ E1).
  - unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not in EbY. apply andb_prop in EbY. destruct EbY as [_ E2].
    destruct (lit_positive x), (lit_positive y); simpl in E2; try discriminate; intro Hc; discriminate Hc.
Qed.

(* ------------------------------------------------------------------------------------------------ a rule's literals *)
Definition ex_src (ds : Decls) (a r : string) : Src := SEx r (Ref_RBare (keyOf ds a r)) true.

(* the literals of a rule's condition: none for a rule with none *)
Definition cndSrcs (k : Cnd) : list Src := match k with Cnd_CNone _ => [] | Cnd_CIf c => condSrcs c end.
Lemma cndLits_srcs : forall k, cndLits k = List.map src_lit (cndSrcs k).
Proof. intros [u|c]; [reflexivity|]. apply condLits_srcs. Qed.

(* a refusal's guards: the literals of the parts that alone imply its condition, the one part, or any part under OR; a part under AND implies nothing alone *)
Definition condGuardSrcs (c : Cond) : list Src :=
  match c with Cond_COne p => [partSrc p] | Cond_CAnd _ => [] | Cond_COr _ => List.map partSrc (condParts c) end.
Definition cndGuardSrcs (k : Cnd) : list Src := match k with Cnd_CNone _ => [] | Cnd_CIf c => condGuardSrcs c end.
Lemma condGuards_srcs : forall c, condGuards c = List.map src_lit (condGuardSrcs c).
Proof.
  intros [p|x|x]; [simpl; rewrite partLit_src; reflexivity|reflexivity|].
  unfold condGuards, condGuardSrcs. cbv beta iota. unfold hydra.core.lib.lists.map. rewrite List.map_map. apply List.map_ext. intros p. apply partLit_src.
Qed.
Lemma cndGuards_srcs : forall k, cndGuards k = List.map src_lit (cndGuardSrcs k).
Proof. intros [u|c]; [reflexivity|]. apply condGuards_srcs. Qed.

(* a rule's literals: its condition's, and for a replacement or a take out the record's existing *)
Definition run_srcs (ds : Decls) (u : Run) : list Src :=
  match u with
  | Run_RDo x =>
      cndSrcs (rDoArgs_cnd x) ++
      match rDoArgs_eff x with
      | Eff_ESet y => match eSetArgs_verb y with Verb_VReplace _ => [ex_src ds (rDoArgs_a x) (eSetArgs_r y)] | Verb_VGive _ => [] end
      | Eff_ETakeOut r => [ex_src ds (rDoArgs_a x) r]
      | _ => []
      end
  end.

Lemma info_lits : forall ds n u, rInfo_lits (runInfo ds n u) = List.map src_lit (run_srcs ds u).
Proof.
  intros ds n [x]. unfold run_srcs, runInfo. destruct (rDoArgs_eff x) as [w|p|y|r|w]; simpl; unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.cons_; rewrite ?cndLits_srcs; rewrite ?List.map_app; rewrite ?app_nil_r; try reflexivity.
  destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; simpl; unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.cons_; rewrite ?cndLits_srcs; rewrite ?List.map_app; rewrite ?app_nil_r; reflexivity.
Qed.

Lemma condHeld_srcs : forall cx c, condHeld cx c = true -> forall s, In s (condSrcs c) -> src_true cx s = true.
Proof.
  intros cx c H s Hs.
  destruct c as [p|x|x]; [|  |simpl in Hs; destruct Hs];
    (apply (condHolds_srcs cx _ (proj1 (andb_prop _ _ (eq_ind _ (fun b => b = true) H _ (eq_refl _)))) s Hs)).
Qed.

Lemma on_action_eq : forall cx a, on_action cx a = true -> a = actDecl_name (ctx_act cx).
Proof. intros cx a H. unfold on_action in H. apply String.eqb_eq in H. exact H. Qed.

Lemma cndHolds_srcs : forall cx k, cndHolds cx k = true -> forall s, In s (cndSrcs k) -> src_true cx s = true.
Proof. intros cx [u|c] H s Hs; [destruct Hs|]. exact (condHolds_srcs cx c H s Hs). Qed.
Lemma cndHeld_srcs : forall cx k, cndHeld cx k = true -> forall s, In s (cndSrcs k) -> src_true cx s = true.
Proof. intros cx [u|c] H s Hs; [destruct Hs|]. exact (condHeld_srcs cx c H s Hs). Qed.

Lemma rule_holds_srcs : forall sp h st c cx u, read_call sp h st c = Some cx -> on_action cx (run_act u) = true -> rule_holds cx u = true ->
  forall s, In s (run_srcs (ctx_decls cx) u) -> src_true cx s = true.
Proof.
  intros sp h st c cx u Hr Ha Hh s Hs. pose proof (on_action_eq cx _ Ha) as Ea. simpl in Ea.
  assert (Hex : forall r, names_one cx r = true -> src_true cx (ex_src (ctx_decls cx) (actDecl_name (ctx_act cx)) r) = true).
  { intros r Hn. unfold ex_src. simpl. rewrite <- (names_one_ex sp h st c cx r Hr). rewrite Hn. reflexivity. }
  destruct u as [x]. unfold rule_holds in Hh. unfold run_srcs in Hs. apply in_app_or in Hs.
  destruct (rDoArgs_eff x) as [w|p|y|r|w]; simpl in Hh, Hs, Ea.
  - destruct Hs as [Hs|[]]. exact (cndHeld_srcs cx _ Hh s Hs).
  - destruct Hs as [Hs|[]]. exact (cndHolds_srcs cx _ Hh s Hs).
  - destruct (eSetArgs_verb y) as [u|u].
    + destruct Hs as [Hs|[]]. exact (cndHolds_srcs cx _ Hh s Hs).
    + apply andb_prop in Hh. destruct Hh as [H1 H2]. destruct Hs as [Hs|[<-|[]]].
      * exact (cndHolds_srcs cx _ H1 s Hs).
      * rewrite Ea. apply Hex. exact H2.
  - apply andb_prop in Hh. destruct Hh as [H1 H2]. destruct Hs as [Hs|[<-|[]]].
    + exact (cndHolds_srcs cx _ H1 s Hs).
    + rewrite Ea. apply Hex. exact H2.
  - destruct Hs as [Hs|[]]. exact (cndHolds_srcs cx _ Hh s Hs).
Qed.

Theorem hexcl : forall sp h st c cx, read_call sp h st c = Some cx -> Hexcl cx.
Proof.
  intros sp h st c cx Hr. destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru _]].
  intros n1 u1 n2 u2 In1 In2 A1 A2 C1 C2 Ex.
  unfold info_of in Ex. rewrite !info_lits in Ex.
  destruct (exclusive_find _ _ Ex) as [x [y [Hx [Hy [Ea Ep]]]]].
  apply in_map_iff in Hx. destruct Hx as [s1 [Ex1 Hs1]]. apply in_map_iff in Hy. destruct Hy as [s2 [Ey2 Hs2]]. subst x y.
  destruct (rule_holds cx u1) eqn:H1; [|left; reflexivity]. destruct (rule_holds cx u2) eqn:H2; [|right; reflexivity].
  exfalso.
  exact (src_excl cx s1 s2 Ea Ep (rule_holds_srcs sp h st c cx u1 Hr A1 H1 s1 Hs1) (rule_holds_srcs sp h st c cx u2 Hr A2 H2 s2 Hs2)).
Qed.
Print Assumptions hexcl.
Print Assumptions src_excl.
