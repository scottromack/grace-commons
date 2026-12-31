(* answered_core.v: what an answered call needs of the records it reads (unit `spec-first: every call of a spec the check passes is refused or answered`,
   steps 2 and 3). From the interpreter's own functions and the premises the check owes (Readable): a call that is not refused and has an answer
   rule that holds is answered. Written by hand, once. *)
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check meaning_i reading answers writes theorems judge_inputs judge_new.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* a record kind carries a field: some rule says EVERY record of the kind carries it *)
Definition carried_in (cx : Ctx) (r f : string) : Prop :=
  exists x, In (Rule_PChk (Chk_BCarry x)) (ctx_rules cx) /\ bCarryArgs_r x = r /\
            exists y, In (FaE_FaOf y) (bCarryArgs_fae x) /\ faOfArgs_fld y = f.

(* the store it is said of: every stored record carries each field its kind is said to carry *)
Definition Carrying (cx : Ctx) : Prop :=
  forall s f, In s (ctx_store cx) -> carried_in cx (stored_rec s) f -> exists v, cellOf s f = Some v.

(* a cell named f is a look-up of f *)
Lemma cellOf_of_cell : forall s f c, In c (stored_cells s) -> cell_name c = f -> exists v, cellOf s f = Some v.
Proof.
  intros s f c Hc Hn. rewrite cellOf_spec.
  destruct (List.find (fun c0 => String.eqb (cell_name c0) f) (stored_cells s)) as [c0|] eqn:E; [eexists; reflexivity|].
  exfalso. apply find_none with (x := c) in E; [|exact Hc]. rewrite Hn, eqb_reflx_str in E. discriminate.
Qed.

Lemma cellOf_has_cell : forall s f v, cellOf s f = Some v -> exists c, In c (stored_cells s) /\ cell_name c = f.
Proof. intros s f v H. exact (cellOf_some_in s f v H). Qed.

(* ------------------------------------------------------------------------------------------------ the inputs of a call *)
Lemma atNat_nth : forall {A} (xs : list A) n, hydra.core.lib.lists.atNat n xs = nth_error xs n.
Proof. intros A xs. induction xs as [|h t IH]; intros [|n]; simpl; try reflexivity. apply IH. Qed.

Lemma at_nth : forall {A} (xs : list A) (k : Z), 1 <= k -> hydra.core.lib.lists.at_ (k - 1) xs = nth_error xs (Z.to_nat (k - 1)).
Proof.
  intros A xs k Hk. unfold hydra.core.lib.lists.at_. destruct (Z.ltb (k - 1) 0) eqn:E; [apply Z.ltb_lt in E; lia|]. apply atNat_nth.
Qed.

(* the inputs of a call number as many as the signature's *)
Definition InCount (cx : Ctx) : Prop := List.length (ctx_inputs cx) = List.length (actDecl_ins (ctx_act cx)).

(* an input spelled as these words is one the call carries *)
Definition spelled_in (cx : Ctx) (w : list string) : Prop := exists i, In i (actDecl_ins (ctx_act cx)) /\ eqWords i w = true.

Lemma inputByWords_in : forall cx w, InCount cx -> spelled_in cx w -> exists i, inputByWords cx w = Some i /\ In i (ctx_inputs cx).
Proof.
  intros cx w Hc [x [Hx Hw]]. unfold inputByWords, hydra.core.lib.optionals.match_.
  apply In_nth_error in Hx. destruct Hx as [n Hn].
  assert (Hf : exists k, hydra.core.lib.lists.find (fun k => match hydra.core.lib.lists.at_ (hydra.core.lib.math.sub k 1) (actDecl_ins (ctx_act cx)) with Some x0 => eqWords x0 w | None => false end)
                 (indices (hydra.core.lib.lists.length (actDecl_ins (ctx_act cx)))) = Some k).
  { rewrite lists_find. destruct (List.find _ _) as [k|] eqn:E; [exists k; reflexivity|]. exfalso.
    assert (Hin : In (Z.of_nat (S n)) (indices (hydra.core.lib.lists.length (actDecl_ins (ctx_act cx))))).
    { apply indices_spec. unfold hydra.core.lib.lists.length. assert (Hl : (n < List.length (actDecl_ins (ctx_act cx)))%nat) by (apply nth_error_Some; rewrite Hn; discriminate). lia. }
    pose proof (find_none_all _ _ E _ Hin) as Hno. unfold hydra.core.lib.math.sub in Hno.
    replace (Z.of_nat (S n) - 1) with (Z.of_nat n) in Hno by lia.
    assert (Hat : hydra.core.lib.lists.at_ (Z.of_nat n) (actDecl_ins (ctx_act cx)) = Some x).
    { unfold hydra.core.lib.lists.at_. destruct (Z.ltb (Z.of_nat n) 0) eqn:E2; [apply Z.ltb_lt in E2; lia|]. rewrite atNat_nth, Nat2Z.id. exact Hn. }
    rewrite Hat, Hw in Hno. discriminate. }
  destruct Hf as [k Hk]. rewrite Hk.
  rewrite lists_find in Hk. apply find_some in Hk. destruct Hk as [Hki _]. apply indices_spec in Hki. unfold hydra.core.lib.lists.length in Hki.
  unfold hydra.core.lib.math.sub. rewrite at_nth by lia.
  assert (Hlt : (Z.to_nat (k - 1) < List.length (ctx_inputs cx))%nat) by (unfold InCount in Hc; lia).
  destruct (nth_error (ctx_inputs cx) (Z.to_nat (k - 1))) as [i|] eqn:Ei.
  - exists i. split; [reflexivity|]. eapply nth_error_In. exact Ei.
  - exfalso. apply nth_error_None in Ei. lia.
Qed.

(* ------------------------------------------------------------------------------------------------ the cells a record put by a call carries *)
Lemma recorded_has : forall cx kf fs g t, In g fs -> fldDecl_name g <> kf -> kept_text cx g = Some t ->
  exists c, In c (recorded cx kf fs) /\ cell_name c = fldDecl_name g.
Proof.
  intros cx kf fs. induction fs as [|h rest IH]; intros g t Hin Hne Ht; [destruct Hin|].
  simpl. destruct (String.eqb (fldDecl_name h) kf) eqn:Eh.
  - destruct Hin as [Hhg|Hin]; [rewrite <- Hhg in Hne; apply String.eqb_eq in Eh; contradiction|]. exact (IH g t Hin Hne Ht).
  - destruct (kept_text cx h) as [t'|] eqn:Ek.
    + destruct Hin as [Hhg|Hin].
      * rewrite <- Hhg. exists (Build_Cell (fldDecl_name h) t'). split; [left; reflexivity|reflexivity].
      * destruct (IH g t Hin Hne Ht) as [c [Hc Hn]]. exists c. split; [right; exact Hc|exact Hn].
    + destruct Hin as [Hhg|Hin]; [rewrite <- Hhg in Ht; rewrite Ek in Ht; discriminate|]. exact (IH g t Hin Hne Ht).
Qed.

(* what the check's carry-broken point leaves of a field a record kind is said to carry: the action's give of it hands over the key the host allocates, or an
   input of the call is spelled as it *)
Definition gives_field (cx : Ctx) (x : RGiveArgs) (f : string) : Prop :=
  f = host_key x \/ exists w, fieldWords cx (rGiveArgs_r x) f = Some w /\ spelled_in cx w.

Lemma fieldWords_in : forall cx r f w, fieldWords cx r f = Some w ->
  exists d g, recDecl cx r = Some d /\ In g (recDecl_fields d) /\ fldDecl_name g = f /\ fldDecl_words g = w.
Proof.
  intros cx r f w H. unfold fieldWords, hydra.core.lib.optionals.match_ in H. destruct (recDecl cx r) as [d|] eqn:Ed; [|discriminate].
  destruct (hydra.core.lib.lists.find (fun g => eqStr (fldDecl_name g) f) (recDecl_fields d)) as [g|] eqn:Eg; [|discriminate]. inversion H. subst w.
  rewrite lists_find in Eg. apply find_some in Eg. destruct Eg as [Hg He]. rewrite eqStr_spec in He. apply String.eqb_eq in He.
  exists d, g. auto.
Qed.

(* a record an action gives carries each field its kind is said to carry that the check finds the give hands over *)
Lemma give_cell : forall cx x f s, (exists d, recDecl cx (rGiveArgs_r x) = Some d) -> InCount cx ->
  (forall i, In i (ctx_inputs cx) -> exists t, i = Input_Text t) -> gives_field cx x f ->
  put_of_give cx x = Write_Put s -> exists v, cellOf s f = Some v.
Proof.
  intros cx x f s [d Hd] Hc Ht Hg Hp. unfold put_of_give in Hp. inversion Hp. subst s. simpl.
  rewrite <- new_record_eq. unfold new_record_m. rewrite Hd.
  destruct (String.eqb f (host_key x)) eqn:Ek.
  - apply String.eqb_eq in Ek. subst f. apply (cellOf_of_cell _ _ (Build_Cell (host_key x) (ctx_allocated cx))); [left; reflexivity|reflexivity].
  - destruct Hg as [Hg|[w [Hw Hsp]]]; [apply String.eqb_neq in Ek; contradiction|].
    destruct (fieldWords_in cx _ f w Hw) as [d' [g [Hd' [Hgi [Hgn Hgw]]]]]. rewrite Hd in Hd'. inversion Hd'. subst d'.
    destruct (inputByWords_in cx w Hc Hsp) as [i [Hi Hii]]. destruct (Ht i Hii) as [t ->].
    assert (Hk : kept_text cx g = Some t) by (unfold kept_text; rewrite Hgw, Hi; reflexivity).
    apply String.eqb_neq in Ek. unfold host_key in Ek.
    destruct (recorded_has cx (match rGiveArgs_hv x with Hv_HostGave h => hostGaveArgs_fld h end) (recDecl_fields d) g t Hgi) as [c [Hcin Hcn]].
    + rewrite Hgn. exact Ek.
    + exact Hk.
    + apply (cellOf_of_cell _ _ c); [right; exact Hcin|rewrite Hcn; exact Hgn].
Qed.

(* a record a rule replaces a field of carries what the record it was found as did *)
Lemma replaced_carries : forall cx r s f v, cellOf s f = Some v -> exists v', cellOf (replaced_record cx r s) f = Some v'.
Proof.
  intros cx r s f v H. destruct (cellOf_some_in s f v H) as [c [Hc Hn]]. rewrite replaced_record_cells.
  apply (cellOf_of_cell _ _ (mapc (repl_pairs cx r) c)).
  - simpl. apply in_or_app. left. apply in_map. exact Hc.
  - rewrite mapc_name. exact Hn.
Qed.

Lemma addressed_in : forall cx r s, addressed cx r = Some s -> In s (ctx_store cx) /\ stored_rec s = r.
Proof.
  intros cx r s H. unfold addressed, hydra.core.lib.optionals.match_ in H. destruct (keyText cx r) as [k|]; [|discriminate].
  destruct (storedFor_some cx r k s H) as [kf [_ [Hi [Hr _]]]]. auto.
Qed.

(* ------------------------------------------------------------------------------------------------ what the call's writes put carries *)
(* carry-broken: each give of the action hands over every field its record kind is said to carry *)
Definition GivesCarry (cx : Ctx) : Prop :=
  forall x f, In (Rule_PRun (Run_RGive x)) (ctx_rules cx) -> on_action cx (rGiveArgs_a x) = true -> carried_in cx (rGiveArgs_r x) f -> gives_field cx x f.
Definition InputsText (cx : Ctx) : Prop := forall i, In i (ctx_inputs cx) -> exists t, i = Input_Text t.
(* no-invalid-request: an action that gives lists invalid-request, so a call that is not refused carries only strings *)
Definition GivesText (cx : Ctx) : Prop := forall x, In (Rule_PRun (Run_RGive x)) (ctx_rules cx) -> on_action cx (rGiveArgs_a x) = true -> InputsText cx.

Lemma puts_carry : forall cx, WfWrites cx -> Carrying cx -> GivesCarry cx -> GivesText cx -> InCount cx ->
  forall s f, In (Write_Put s) (writesOf cx) -> carried_in cx (stored_rec s) f -> exists v, cellOf s f = Some v.
Proof.
  intros cx Wf Car GC GT Hc s f H Hf. rewrite writesOf_split in H. apply in_app_or in H. destruct H as [H|H].
  - apply in_flat_map in H. destruct H as [ru [Hru Hw]]. destruct (in_eff_rule cx ru _ Hw) as [[x [-> [Ha E]]]|[x [-> [Ha Hr]]]].
    + destruct (wf_give cx Wf x Hru Ha) as [Hd _]. unfold put_of_give in E. inversion E. subst s. simpl in Hf.
      refine (give_cell cx x f _ Hd Hc (GT x Hru Ha) (GC x f Hru Ha Hf) _). unfold put_of_give. reflexivity.
    + destruct (remove_of_some cx _ _ Hr) as [k [s0 [_ [_ E]]]]. discriminate.
  - apply in_flat_map in H. destruct H as [r [Hr Hw]]. destruct (replacedPut_in cx Wf r _ Hw) as [s0 [Ha E]]. inversion E. subst s. simpl in Hf.
    destruct (addressed_in cx r s0 Ha) as [Hi Hs0]. rewrite <- Hs0 in Hf. destruct (Car s0 f Hi Hf) as [v Hv]. exact (replaced_carries cx r s0 f v Hv).
Qed.

(* the record an answer reads of is the first one the call put, or the one the call names *)
Lemma left_carries : forall cx ws r f, (forall s, In (Write_Put s) ws -> stored_rec s = r -> exists v, cellOf s f = Some v) -> Carrying cx -> carried_in cx r f ->
  (puts_of ws r <> [] \/ addressed cx r <> None) -> exists s v, leftRecord cx ws r = Some s /\ cellOf s f = Some v.
Proof.
  intros cx ws r f Hp Car Hf Hst. rewrite leftRecord_spec. destruct (puts_of ws r) as [|s ss] eqn:Ep.
  - destruct Hst as [Hst|Hst]; [exfalso; apply Hst; reflexivity|]. destruct (addressed cx r) as [s|] eqn:Ea; [|exfalso; apply Hst; reflexivity].
    destruct (addressed_in cx r s Ea) as [Hi Hs]. rewrite <- Hs in Hf. destruct (Car s f Hi Hf) as [v Hv]. exists s, v. auto.
  - assert (Hin : In s (puts_of ws r)) by (rewrite Ep; left; reflexivity). apply in_puts_of in Hin. destruct Hin as [Hw Hs].
    destruct (Hp s Hw Hs) as [v Hv]. exists s, v. auto.
Qed.

(* ------------------------------------------------------------------------------------------------ an arm that reads *)
Definition arm_reads (arm : Arm) : list (string * string) :=
  match arm with
  | Arm_ArmMem _ => []
  | Arm_ArmFld x => [(armFldArgs_r x, armFldArgs_fld x)]
  | Arm_ArmCall x => List.map (fun e => match e with FlE_FlOf y => (armCallArgs_r x, flOfArgs_fld y) end) (armCallArgs_fle x)
  end.
Definition arm_mems (arm : Arm) : list string :=
  match arm with Arm_ArmMem m => [m] | Arm_ArmFld _ => [] | Arm_ArmCall x => [armCallArgs_mem x] end.

Lemma payAnswer_some : forall cx ws arm,
  (forall m, In m (arm_mems arm) -> exists w, memWord cx m = Some w) ->
  (forall r f, In (r, f) (arm_reads arm) -> exists s v, leftRecord cx ws r = Some s /\ cellOf s f = Some v) ->
  exists ans, payAnswer cx ws arm = Some ans.
Proof.
  intros cx ws arm Hm Hr. destruct arm as [m|x|x]; unfold payAnswer; simpl.
  - destruct (Hm m (or_introl eq_refl)) as [w Hw]. rewrite Hw. simpl. eexists. reflexivity.
  - destruct (Hr (armFldArgs_r x) (armFldArgs_fld x) (or_introl eq_refl)) as [s [v [Hl Hc]]]. rewrite Hl. simpl. rewrite Hc. simpl. eexists. reflexivity.
  - destruct (Hm (armCallArgs_mem x) (or_introl eq_refl)) as [w Hw].
    set (g := fun e : FlE => match e with FlE_FlOf y => match leftRecord cx ws (armCallArgs_r x) with Some s0 => cellOf s0 (flOfArgs_fld y) | None => None end end).
    assert (Hg : forall e, In e (armCallArgs_fle x) -> exists v, g e = Some v).
    { intros [y] He. destruct (Hr (armCallArgs_r x) (flOfArgs_fld y)) as [s [v [Hl Hc]]].
      - apply in_map_iff. exists (FlE_FlOf y). split; [reflexivity|exact He].
      - subst g. cbn. rewrite Hl. exists v. exact Hc. }
    change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b.
    change (hydra.core.lib.lists.map (fun o : option string => hydra.core.lib.optionals.isNone o)) with (List.map (fun o : option string => hydra.core.lib.optionals.isNone o)).
    change (hydra.core.lib.lists.map g (armCallArgs_fle x)) with (List.map g (armCallArgs_fle x)).
    rewrite any_b_map.
    assert (Hn : existsb (fun o : option string => hydra.core.lib.optionals.isNone o) (List.map g (armCallArgs_fle x)) = false).
    { destruct (existsb _ _) eqn:E; [|reflexivity]. exfalso. apply existsb_exists in E. destruct E as [o [Ho Hno]]. apply in_map_iff in Ho. destruct Ho as [e [<- He]].
      destruct (Hg e He) as [v Hv]. rewrite Hv in Hno. discriminate. }
    match goal with |- context [hydra.core.lib.logic.ifElse ?c _ _] => assert (Hc : c = false) by exact Hn; rewrite Hc end.
    unfold hydra.core.lib.logic.ifElse. rewrite Hw. simpl. eexists. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ the answer rules of a call, read *)
(* the record an answer reads of stands, in the call: the action gives it, or the rule's own condition (which holds) says it exists, or no refusal of the call is
   left where it does not *)
Definition stands (cx : Ctx) (c : bool) (r : string) : Prop :=
  (exists x, In (Rule_PRun (Run_RGive x)) (ctx_rules cx) /\ on_action cx (rGiveArgs_a x) = true /\ rGiveArgs_r x = r) \/
  (c = true -> addressed cx r <> None) \/ (refusalOf cx = None -> addressed cx r <> None).

(* what the check owes an answer rule of the action: the arm it names is the action's, its members are declared, and each field it reads is one its record kind
   is said to carry, of a record that stands *)
Definition answer_ok (cx : Ctx) (pay : string) (c : bool) : Prop :=
  exists arm, arm_of cx pay = Some arm /\
    (forall m, In m (arm_mems arm) -> exists w, memWord cx m = Some w) /\
    (forall r f, In (r, f) (arm_reads arm) -> carried_in cx r f /\ stands cx c r).

Definition Readable (cx : Ctx) : Prop := forall q, In q (answer_rules cx) -> answer_ok cx (snd q) (fst q).

Lemma give_put_in : forall cx x, In (Rule_PRun (Run_RGive x)) (ctx_rules cx) -> on_action cx (rGiveArgs_a x) = true ->
  In (put_of_give cx x) (writesOf cx).
Proof.
  intros cx x Hin Ha. rewrite writesOf_split. apply in_or_app. left. apply in_flat_map. exists (Rule_PRun (Run_RGive x)). split; [exact Hin|].
  simpl. rewrite Ha. left. reflexivity.
Qed.

Theorem answered_of_readable : forall cx, WfWrites cx -> WfCover cx -> Carrying cx -> GivesCarry cx -> GivesText cx -> InCount cx -> Readable cx ->
  refusalOf cx = None -> exists ans, answerOf cx (writesOf cx) = Some ans.
Proof.
  intros cx Wf Cov Car GC GT Hc Rd Hnr. rewrite answerOf_spec. rewrite answerPay_spec.
  destruct Cov as [q [Hq Hqt]].
  destruct (List.find fst (answer_rules cx)) as [q0|] eqn:Ef.
  2:{ exfalso. apply find_none_all with (i := q) in Ef; [|exact Hq]. rewrite Hqt in Ef. discriminate. }
  apply find_some in Ef. destruct Ef as [Hq0 Hq0t].
  destruct (Rd q0 Hq0) as [arm [Harm [Hmem Hread]]]. rewrite Harm.
  apply payAnswer_some; [exact Hmem|].
  intros r f Hrf. destruct (Hread r f Hrf) as [Hcar Hst].
  apply left_carries; [| exact Car | exact Hcar | ].
  - intros s Hs Hsr. rewrite <- Hsr in Hcar. apply (puts_carry cx Wf Car GC GT Hc s f Hs Hcar).
  - destruct Hst as [[x [Hx [Ha Hr]]]|[Hst|Hst]].
    + left. intros Hnil. assert (Hin : In (put_of_give cx x) (writesOf cx)) by (apply give_put_in; assumption).
      assert (Hs : In (Write_Put (Build_Stored (rGiveArgs_r x) (givenCells cx (rGiveArgs_r x) (host_key x) (ctx_allocated cx)))) (writesOf cx)) by exact Hin.
      assert (Hp : In (Build_Stored (rGiveArgs_r x) (givenCells cx (rGiveArgs_r x) (host_key x) (ctx_allocated cx))) (puts_of (writesOf cx) r)).
      { apply in_puts_of. split; [exact Hs|]. simpl. exact Hr. }
      rewrite Hnil in Hp. destruct Hp.
    + right. apply Hst. rewrite Hq0t. reflexivity.
    + right. apply Hst. exact Hnr.
Qed.
Print Assumptions answered_of_readable.
