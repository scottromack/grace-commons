(* lits.v: what the check's literals say of one call (unit `spec-first: what each rule form means, the two theorems, and List checked, in
   Rocq`, step 5, the link from the check to the two theorems). Proves iface.v's Hexcl: of two rules in force on one call, the check's
   `exclusive` finds no literal of one that the other denies. Written by hand, once. *)
Require Import Stdlib.Strings.String Stdlib.Strings.Ascii Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Numbers.DecimalString Stdlib.Numbers.DecimalZ.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading iface.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ strings *)
Fixpoint nosp (s : string) : bool := match s with EmptyString => true | String a t => negb (Ascii.eqb a " "%char) && nosp t end.
Fixpoint nodot (s : string) : bool := match s with EmptyString => true | String a t => negb (Ascii.eqb a "."%char) && nodot t end.

(* a string with no sep in it, then sep: where the front is known to have none, the front and the back are the same *)
Lemma split_sep : forall (sep : ascii) (ok : string -> bool), (forall a t, ok (String a t) = negb (Ascii.eqb a sep) && ok t) -> ok EmptyString = true ->
  forall a c b d, ok a = true -> ok c = true -> (a ++ String sep b = c ++ String sep d)%string -> a = c /\ b = d.
Proof.
  intros sep ok Hok Hn a. induction a as [|x a IH]; intros c b d Ha Hc H.
  - destruct c as [|y c]; simpl in H; [inversion H; auto|].
    rewrite Hok in Hc. inversion H. subst y. rewrite Ascii.eqb_refl in Hc. discriminate.
  - destruct c as [|y c]; simpl in H.
    + inversion H. subst x. rewrite Hok, Ascii.eqb_refl in Ha. discriminate.
    + inversion H. subst y. rewrite Hok in Ha, Hc. apply andb_prop in Ha, Hc. destruct (IH c b d (proj2 Ha) (proj2 Hc) H2) as [E1 E2]. subst. auto.
Qed.
Lemma split_space : forall a c b d, nosp a = true -> nosp c = true -> (a ++ " " ++ b = c ++ " " ++ d)%string -> a = c /\ b = d.
Proof. intros a c b d Ha Hc H. exact (split_sep " "%char nosp (fun _ _ => eq_refl) eq_refl a c b d Ha Hc H). Qed.
Lemma split_dot : forall a c b d, nodot a = true -> nodot c = true -> (a ++ "." ++ b = c ++ "." ++ d)%string -> a = c /\ b = d.
Proof. intros a c b d Ha Hc H. exact (split_sep "."%char nodot (fun _ _ => eq_refl) eq_refl a c b d Ha Hc H). Qed.

Lemma app_cancel : forall (p a b : string), (p ++ a = p ++ b)%string -> a = b.
Proof. induction p as [|x p IH]; simpl; intros a b H; [exact H|]. inversion H. apply IH, H1. Qed.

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
Inductive Src : Type := SCmp (m : Cmp) | SEx (r : string) (ref : Ref) (pos : bool).

Definition src_lit (s : Src) : Lit :=
  match s with
  | SCmp m => litOfCmp m
  | SEx r ref pos => Build_Lit (hydra.core.lib.strings.concat ["E "; r; " "; refName ref]) pos
  end.
Definition src_true (cx : Ctx) (s : Src) : bool :=
  match s with
  | SCmp m => cmpHolds cx m
  | SEx r ref pos => Bool.eqb (existsFor cx r ref) pos
  end.

Definition condSrcs (c : Cond) : list Src :=
  match c with
  | Cond_CCmp m => [SCmp m]
  | Cond_CAnd x => SCmp (cAndArgs_cmp x) :: List.map (fun y => match y with Conj_ConjOf m => SCmp m end) (cAndArgs_conj x)
  | Cond_COr _ => []
  | Cond_CExists x => [SEx (cExistsArgs_r x) (cExistsArgs_ref x) true]
  | Cond_CNoExists x => [SEx (cNoExistsArgs_r x) (cNoExistsArgs_ref x) false]
  end.

Lemma condLits_srcs : forall c, condLits c = List.map src_lit (condSrcs c).
Proof.
  intros c. destruct c as [m|x|x|x|x]; try reflexivity.
  simpl. f_equal. rewrite List.map_map. apply List.map_ext. intros [m]. reflexivity.
Qed.

Lemma condHolds_srcs : forall cx c, condHolds cx c = true -> forall s, In s (condSrcs c) -> src_true cx s = true.
Proof.
  intros cx c H s Hs. destruct c as [m|x|x|x|x]; simpl in Hs.
  - destruct Hs as [<-|[]]. exact H.
  - unfold condHolds in H. simpl in H. unfold hydra.core.lib.lists.foldl in H. unfold hydra.core.lib.logic.and in H at 1. apply andb_prop in H. destruct H as [H1 H2].
    unfold hydra.core.lib.lists.map in H2. rewrite fold_and in H2. apply andb_prop in H2. destruct H2 as [_ H2].
    destruct Hs as [<-|Hs]; [exact H1|]. apply in_map_iff in Hs. destruct Hs as [[m] [<- Hin]].
    rewrite forallb_forall in H2. simpl. apply H2. apply in_map_iff. exists (Conj_ConjOf m). split; [reflexivity|exact Hin].
  - destruct Hs.
  - destruct Hs as [<-|[]]. simpl. unfold condHolds in H. simpl in H. rewrite H. reflexivity.
  - destruct Hs as [<-|[]]. simpl. unfold condHolds in H. simpl in H. unfold hydra.core.lib.logic.not in H. apply negb_true_iff in H. rewrite H. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ names the tree's lowering makes *)
(* The check prints a literal's atom from its sides' words, joined by a space; two atoms are the same literal where the words are the same
   sides. That needs a side's word to hold no space (and a stored record's name no dot, since `st:<record>.<field>` joins them). *)
Definition val_ok (v : Val) : bool :=
  nosp (showVal v) && (match v with Val_VStored x => nodot (vStoredArgs_r x) | _ => true end).
Definition src_ok (s : Src) : bool :=
  match s with
  | SCmp (Cmp_CmpOf x) => val_ok (cmpOfArgs_val x) && val_ok (cmpOfArgs_val2 x)
  | SEx r _ _ => nosp r
  end.

Lemma concat2l : forall a b : string, hydra.core.lib.strings.concat [a; b] = (a ++ b)%string.
Proof. intros. unfold hydra.core.lib.strings.concat. simpl. reflexivity. Qed.

Ltac peel H := repeat match type of H with String _ _ = String _ _ => let H1 := fresh "H" in injection H as H1; rename H1 into H end.

Lemma showVal_operand : forall cx v w, val_ok v = true -> val_ok w = true -> showVal v = showVal w -> operandOf cx v = operandOf cx w.
Proof.
  intros cx v w Hv Hw H. unfold val_ok in Hv, Hw. apply andb_prop in Hv, Hw. destruct Hv as [_ Hv], Hw as [_ Hw].
  destruct v as [r|x|u|b]; destruct w as [r'|x'|u'|b']; unfold showVal in H; try rewrite !concat2l in H;
    try rewrite !concat4 in H; simpl in H; try discriminate H; try reflexivity.
  - peel H. simpl. unfold refOperand. rewrite H. reflexivity.
  - peel H. simpl in Hv, Hw. destruct (split_dot _ _ _ _ Hv Hw H) as [E1 E2]. simpl. rewrite E1, E2. reflexivity.
  - peel H. simpl. rewrite H. reflexivity.
Qed.

Definition opname (o : Op) : string := match o with Op_OEq _ => "eq " | Op_ONeq _ => "eq " | Op_OExc _ => "exc " | Op_ONexc _ => "exc " end.
Definition opsign (o : Op) : bool := match o with Op_OEq _ => true | Op_ONeq _ => false | Op_OExc _ => true | Op_ONexc _ => false end.
Lemma litOfCmp_cmp : forall v op v2, litOfCmp (Cmp_CmpOf (Build_CmpOfArgs v op v2)) = Build_Lit (opname op ++ showVal v ++ " " ++ showVal v2) (opsign op).
Proof. intros v op v2. destruct op; unfold litOfCmp; simpl; unfold hydra.core.lib.lists.cons_; rewrite concat4; reflexivity. Qed.
Lemma src_lit_ex : forall r ref p, src_lit (SEx r ref p) = Build_Lit ("E " ++ r ++ " " ++ refName ref) p.
Proof. intros. simpl. unfold hydra.core.lib.lists.cons_. rewrite concat4. reflexivity. Qed.

(* two literals with one atom and opposite signs are not both true: the atom says one thing of the call, and a sign is whether it holds or not *)
Lemma bool_contra : forall b : bool, b = true -> negb b = true -> False. Proof. intros [|] H1 H2; discriminate. Qed.

Lemma src_excl : forall cx s1 s2, src_ok s1 = true -> src_ok s2 = true ->
  lit_atom (src_lit s1) = lit_atom (src_lit s2) -> lit_positive (src_lit s1) <> lit_positive (src_lit s2) ->
  src_true cx s1 = true -> src_true cx s2 = true -> False.
Proof.
  intros cx s1 s2 O1 O2 A P T1 T2.
  destruct s1 as [m|r ref p]; destruct s2 as [m'|r' ref' p'].
  - destruct m as [[v op v2]]; destruct m' as [[w op' w2]]. simpl in O1, O2. apply andb_prop in O1, O2. destruct O1 as [O1a O1b], O2 as [O2a O2b].
    pose proof O1a as N1. pose proof O2a as N2. unfold val_ok in N1, N2. apply andb_prop in N1, N2. destruct N1 as [N1 _], N2 as [N2 _].
    cbn [src_lit] in A, P. rewrite !litOfCmp_cmp in A, P. cbn [lit_atom lit_positive] in A, P. cbn [src_true cmpHolds cmpOfArgs_val cmpOfArgs_op cmpOfArgs_val2] in T1, T2.
    destruct op as [u|u|u|u]; destruct op' as [u'|u'|u'|u']; simpl in A, P; try (exfalso; apply P; reflexivity); try discriminate A;
      (peel A; destruct (split_space _ _ _ _ N1 N2 A) as [E1 E2];
       assert (E3 : operandOf cx v = operandOf cx w) by (apply showVal_operand; auto);
       assert (E4 : operandOf cx v2 = operandOf cx w2) by (apply showVal_operand; auto; apply app_cancel in E2; rewrite E2; reflexivity);
       rewrite E3, E4 in T1; unfold hydra.core.lib.logic.not in T1, T2; first [exact (bool_contra _ T1 T2) | exact (bool_contra _ T2 T1)]).

  - destruct m as [[v op v2]]. cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. unfold hydra.core.lib.lists.cons_ in A. rewrite concat4 in A. destruct op; simpl in A; discriminate A.
  - destruct m' as [[v op v2]]. cbn [src_lit lit_atom] in A. rewrite litOfCmp_cmp in A. cbn [lit_atom] in A. unfold hydra.core.lib.lists.cons_ in A. rewrite concat4 in A. destruct op; simpl in A; discriminate A.
  - cbn [src_lit lit_atom lit_positive] in A, P. unfold hydra.core.lib.lists.cons_ in A. rewrite !concat4 in A. simpl in O1, O2.
    apply app_cancel in A. destruct (split_space _ _ _ _ O1 O2 A) as [E1 E2]. subst r'.
    assert (Ee : existsFor cx r ref = existsFor cx r ref').
    { unfold existsFor, refOperand. rewrite E2. reflexivity. }
    simpl in T1, T2. rewrite <- Ee in T2. apply P. apply Bool.eqb_prop in T1. apply Bool.eqb_prop in T2. congruence.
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
  destruct i as [t|u]; reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ the check's `exclusive` *)
Lemma exclusive_find : forall a b, exclusive a b = true ->
  exists x y, In x a /\ In y b /\ lit_atom x = lit_atom y /\ lit_positive x <> lit_positive y.
Proof.
  intros a b H. unfold exclusive in H. unfold hydra.core.lib.lists.foldl, hydra.core.lib.lists.map in H.
  rewrite fold_or in H. simpl in H. apply existsb_exists in H. destruct H as [bx [Hbx Ebx]]. apply in_map_iff in Hbx. destruct Hbx as [x [Ex Hx]]. subst bx.
  rewrite fold_or in Ebx. simpl in Ebx. apply existsb_exists in Ebx. destruct Ebx as [bY [HbY EbY]]. apply in_map_iff in HbY. destruct HbY as [y [Ey Hy]]. subst bY.
  exists x, y. repeat split; auto.
  - unfold hydra.core.lib.logic.and in EbY. apply andb_prop in EbY. destruct EbY as [E1 _]. rewrite eqStr_spec in E1. apply String.eqb_eq in E1. exact E1.
  - unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not in EbY. apply andb_prop in EbY. destruct EbY as [_ E2].
    destruct (lit_positive x), (lit_positive y); simpl in E2; try discriminate; intro Hc; discriminate Hc.
Qed.

(* ------------------------------------------------------------------------------------------------ a rule's literals *)
Definition ex_src (ds : Decls) (a r : string) : Src := SEx r (Ref_RBare (keyOf ds a r)) true.

Definition run_srcs (ds : Decls) (u : Run) : list Src :=
  match u with
  | Run_RRefuse x => condSrcs (rRefuseArgs_cond x)
  | Run_RAnswer _ => []
  | Run_RAnswerIf x => condSrcs (rAnswerIfArgs_cond x)
  | Run_RGive _ => []
  | Run_RReplace x => [ex_src ds (rReplaceArgs_a x) (rReplaceArgs_r x)]
  | Run_RReplaceIf x => condSrcs (rReplaceIfArgs_cond x) ++ [ex_src ds (rReplaceIfArgs_a x) (rReplaceIfArgs_r x)]
  | Run_RTakeOut x => [ex_src ds (rTakeOutArgs_a x) (rTakeOutArgs_rec x)]
  | Run_RNoWrite _ => []
  | Run_RNoWriteIf x => condSrcs (rNoWriteIfArgs_cond x)
  end.

Lemma info_lits : forall ds n u, rInfo_lits (runInfo ds n u) = List.map src_lit (run_srcs ds u).
Proof.
  intros ds n u. destruct u as [x|x|x|x|x|x|x|a|x]; simpl; try rewrite condLits_srcs; unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.cons_; try apply app_nil_r; try reflexivity.
  all: try (rewrite List.map_app; simpl; try rewrite concat4; reflexivity).
  all: try (rewrite concat4; reflexivity).
Qed.

Lemma condHeld_srcs : forall cx c, condHeld cx c = true -> forall s, In s (condSrcs c) -> src_true cx s = true.
Proof.
  intros cx c H s Hs.
  assert (Hh : match c with Cond_COr _ => True | _ => condHolds cx c = true end).
  { destruct c as [m|x|x|x|x]; try exact I; unfold condHeld in H; cbv beta iota in H; unfold hydra.core.lib.logic.and in H; apply andb_prop in H; exact (proj1 H). }
  destruct c as [m|x|x|x|x]; try exact (condHolds_srcs cx _ Hh s Hs).
  simpl in Hs. destruct Hs.
Qed.

Lemma on_action_eq : forall cx a, on_action cx a = true -> a = actDecl_name (ctx_act cx).
Proof. intros cx a H. unfold on_action in H. apply String.eqb_eq in H. exact H. Qed.

Lemma rule_holds_srcs : forall sp h st c cx u, read_call sp h st c = Some cx -> on_action cx (run_act u) = true -> rule_holds cx u = true ->
  forall s, In s (run_srcs (ctx_decls cx) u) -> src_true cx s = true.
Proof.
  intros sp h st c cx u Hr Ha Hh s Hs. pose proof (on_action_eq cx _ Ha) as Ea. simpl in Ea.
  assert (Hex : forall r, names_one cx r = true -> src_true cx (ex_src (ctx_decls cx) (actDecl_name (ctx_act cx)) r) = true).
  { intros r Hn. unfold ex_src. simpl. rewrite <- (names_one_ex sp h st c cx r Hr). rewrite Hn. reflexivity. }
  destruct u as [x|x|x|x|x|x|x|a|x]; simpl in Hs, Hh, Ea.
  - exact (condHeld_srcs cx _ Hh s Hs).
  - destruct Hs.
  - exact (condHolds_srcs cx _ Hh s Hs).
  - destruct Hs.
  - destruct Hs as [<-|[]]. rewrite Ea. apply Hex. exact Hh.
  - apply andb_prop in Hh. destruct Hh as [H1 H2]. apply in_app_or in Hs. destruct Hs as [Hs|[<-|[]]].
    + exact (condHolds_srcs cx _ H1 s Hs).
    + rewrite Ea. apply Hex. exact H2.
  - destruct Hs as [<-|[]]. rewrite Ea. apply Hex. exact Hh.
  - destruct Hs.
  - exact (condHolds_srcs cx _ Hh s Hs).
Qed.

Definition lowered_lits (sp : Spec) : bool :=
  forallb (fun ru => match ru with Rule_PRun u => forallb src_ok (run_srcs (declsOf sp) u) | _ => true end) (spec_rules sp).

Theorem hexcl : forall sp h st c cx, lowered_lits sp = true -> read_call sp h st c = Some cx -> Hexcl cx.
Proof.
  intros sp h st c cx Low Hr. destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru _]].
  intros n1 u1 n2 u2 In1 In2 A1 A2 C1 C2 Ex.
  unfold info_of in Ex. rewrite !info_lits in Ex.
  destruct (exclusive_find _ _ Ex) as [x [y [Hx [Hy [Ea Ep]]]]].
  apply in_map_iff in Hx. destruct Hx as [s1 [Ex1 Hs1]]. apply in_map_iff in Hy. destruct Hy as [s2 [Ey2 Hs2]]. subst x y.
  unfold lowered_lits in Low. rewrite Hru in In1, In2. rewrite forallb_forall in Low.
  assert (O1 : src_ok s1 = true) by (pose proof (Low _ In1) as L; rewrite <- Hd in L; rewrite forallb_forall in L; apply L, Hs1).
  assert (O2 : src_ok s2 = true) by (pose proof (Low _ In2) as L; rewrite <- Hd in L; rewrite forallb_forall in L; apply L, Hs2).
  destruct (rule_holds cx u1) eqn:H1; [|left; reflexivity]. destruct (rule_holds cx u2) eqn:H2; [|right; reflexivity].
  exfalso.
  exact (src_excl cx s1 s2 O1 O2 Ea Ep (rule_holds_srcs sp h st c cx u1 Hr A1 H1 s1 Hs1) (rule_holds_srcs sp h st c cx u2 Hr A2 H2 s2 Hs2)).
Qed.
Print Assumptions hexcl.

Lemma lowered_lits_List : lowered_lits grace.spec_data.List = true.
Proof. vm_compute. reflexivity. Qed.
Print Assumptions lowered_lits_List.
