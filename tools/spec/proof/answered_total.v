(* answered_total.v: every call of a spec the check passes that names an action of the spec is refused or answered, on every store that carries what the spec's
   rules say every record carries (unit `spec-first: every call of a spec the check passes is refused or answered`, steps 2 and 3).
   First, from the interpreter's own functions and what the check owes it (`Readable`, `Carrying`, `GivesCarry`, `InCount`): a call that is
   not refused and has an answer rule that holds is answered (`answered_of_readable`). Then each of those from the check's points of the call's action (`ActClear`, iface.v: none): the answer
   arm exists and its members are declared (arm-missing, member-undeclared), every field it reads is one a rule says every record carries
   (read-uncarried), the record it reads stands, the action gives it, or its own rule says EXISTS of it, or a refusal for the missing record stands before
   it and no input is over its cap with no refusal (read-unguarded, no-key-input, no-invalid-request, bound-undeclared), a give hands over every field
   its record carries (carry-broken: the key, a value a rule of the action gives wherever the record is made, or the input of the field's name, which is not left out or whose blank a refusal names; `gives_carry_of_check`),
   and a call the contract does not refuse carries only strings. No spec is asked to mark no input optional. Written by hand, once. *)
From Stdlib Require Import micromega.Lia Sorting.Sorted.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading answers writes iface writes_link lits lits_cover answers_cases judge_inputs judge_new theorems wf_link.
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
Lemma recorded_has : forall cx r kf fs g t, In g fs -> fldDecl_name g <> kf -> names_field cx r (fldDecl_name g) = false -> kept_text cx g = Some t ->
  exists c, In c (recorded cx r kf fs) /\ cell_name c = fldDecl_name g.
Proof.
  intros cx r kf fs. induction fs as [|h rest IH]; intros g t Hin Hne Hnm Ht; [destruct Hin|].
  simpl. destruct (String.eqb (fldDecl_name h) kf) eqn:Eh.
  - destruct Hin as [Hhg|Hin]; [rewrite <- Hhg in Hne; apply String.eqb_eq in Eh; contradiction|]. simpl. exact (IH g t Hin Hne Hnm Ht).
  - destruct (names_field cx r (fldDecl_name h)) eqn:En.
    + destruct Hin as [Hhg|Hin]; [rewrite <- Hhg in Hnm; rewrite En in Hnm; discriminate|]. simpl. exact (IH g t Hin Hne Hnm Ht).
    + simpl. destruct (kept_text cx h) as [t'|] eqn:Ek.
      * destruct Hin as [Hhg|Hin].
        -- rewrite <- Hhg. exists (Build_Cell (fldDecl_name h) t'). split; [left; reflexivity|reflexivity].
        -- destruct (IH g t Hin Hne Hnm Ht) as [c [Hc Hn]]. exists c. split; [right; exact Hc|exact Hn].
      * destruct Hin as [Hhg|Hin]; [rewrite <- Hhg in Ht; rewrite Ek in Ht; discriminate|]. exact (IH g t Hin Hne Hnm Ht).
Qed.

Lemma fieldWords_in : forall cx r f w, fieldWords cx r f = Some w ->
  exists d g, recDecl cx r = Some d /\ In g (recDecl_fields d) /\ fldDecl_name g = f /\ fldDecl_words g = w.
Proof.
  intros cx r f w H. unfold fieldWords, hydra.core.lib.optionals.match_ in H. destruct (recDecl cx r) as [d|] eqn:Ed; [|discriminate].
  destruct (hydra.core.lib.lists.find (fun g => eqStr (fldDecl_name g) f) (recDecl_fields d)) as [g|] eqn:Eg; [|discriminate]. inversion H. subst w.
  rewrite lists_find in Eg. apply find_some in Eg. destruct Eg as [Hg He]. rewrite eqStr_spec in He. apply String.eqb_eq in He.
  exists d, g. auto.
Qed.

(* the action marks no input optional (an optional input left out or blank gives no field, Input 4 and Input 18) *)
Definition OptNone (cx : Ctx) : Prop := forall o, In o (actDecl_opts (ctx_act cx)) -> o = false.
Definition InputsText (cx : Ctx) : Prop := (forall i, In i (ctx_inputs cx) -> exists t, i = Input_Text t) /\ OptNone cx.

Lemma optional_spelled_false : forall ins opts w, (forall o, In o opts -> o = false) -> optional_spelled ins opts w = false.
Proof.
  induction ins as [|i rest IH]; intros opts w H; simpl; [reflexivity|].
  destruct (eqWords i w); [destruct opts as [|o os]; [reflexivity|apply H; left; reflexivity]|].
  apply IH. intros o Ho. apply H. destruct opts as [|o0 os]; [contradiction|]. right. exact Ho.
Qed.

(* a record an action gives carries each field its kind is said to carry that the check finds the give hands over *)
Lemma cell_fold_put_exists : forall r ps cs g v, cellOf (Build_Stored r cs) g = Some v -> exists v', cellOf (Build_Stored r (List.fold_left put_cell ps cs)) g = Some v'.
Proof.
  intros r ps. induction ps as [|p ps IH]; intros cs g v H; simpl; [exists v; exact H|].
  apply (IH (put_cell cs p) g (match String.eqb g (fst p) with true => snd p | false => v end)). rewrite cell_put_cell. destruct (String.eqb g (fst p)); [reflexivity|exact H].
Qed.

(* a record a rule sets fields of carries what the record it was found as did, but for the field a set leaves with nothing *)
Lemma replaced_carries : forall cx r s f v, cellOf s f = Some v -> (forall o, In (f, o) (repl_pairs cx r) -> o <> None) -> exists v', cellOf (replaced_record cx r s) f = Some v'.
Proof.
  intros cx r s f v H Hk. destruct s as [rr cs]. rewrite replaced_record_rc. simpl. rewrite cellOf_cv. rewrite cellOf_cv in H. exact (cv_fold_keeps (repl_pairs cx r) cs f v Hk H).
Qed.

Lemma addressed_in : forall cx r s, addressed cx r = Some s -> In s (ctx_store cx) /\ stored_rec s = r.
Proof.
  intros cx r s H. unfold addressed, hydra.core.lib.optionals.match_ in H. destruct (keyText cx r) as [k|]; [|discriminate].
  destruct (storedFor_some cx r k s H) as [kf [_ [Hi [Hr _]]]]. auto.
Qed.

(* ------------------------------------------------------------------------------------------------ what the call's writes put carries *)
(* carry-broken: a give of the action whose condition holds puts a record that has each field its record kind is said to carry (the key the host allocates; a field some
   rule of the action gives a value wherever the record is made; or the input of the field's name, where no rule names the field): what the check owes the call that no refusal stops *)
Definition GivesCarry (cx : Ctx) : Prop :=
  forall x r fld f, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true ->
    (exists d, recDecl cx r = Some d) -> carried_in cx r f -> forall s, put_of_give cx r fld = Write_Put s -> exists v, cellOf s f = Some v.

(* no replace of the call leaves with nothing a field every record carries: a value that is blank names no such field (carry-broken, and the refusals of the call) *)
Definition ReplKeeps (cx : Ctx) : Prop := forall r f, carried_in cx r f -> forall o, In (f, o) (repl_pairs cx r) -> o <> None.

Lemma puts_carry : forall cx, WfWrites cx -> Carrying cx -> GivesCarry cx -> ReplKeeps cx ->
  forall s f, In (Write_Put s) (writesOf cx) -> carried_in cx (stored_rec s) f -> exists v, cellOf s f = Some v.
Proof.
  intros cx Wf Car GC RK s f H Hf. rewrite writesOf_split in H. apply in_app_or in H. destruct H as [H|H].
  - apply in_flat_map in H. destruct H as [ru [Hru Hw]]. destruct (in_eff_rule cx ru _ Hw) as [[x [r [fld [-> [Hg [Ha [Hcd E]]]]]]]|[x [r [-> [Ht [Ha [_ Hr]]]]]]].
    + destruct (wf_give cx Wf x r fld Hru Hg Ha) as [Hd _]. assert (Hsr : stored_rec s = r) by (unfold put_of_give in E; inversion E; reflexivity).
      rewrite Hsr in Hf. exact (GC x r fld f Hru Hg Ha Hcd Hd Hf s (eq_sym E)).
    + destruct (remove_of_some cx _ _ Hr) as [k [s0 [_ [_ E]]]]. discriminate.
  - apply in_flat_map in H. destruct H as [r [Hr Hw]]. destruct (replacedPut_in cx Wf r _ Hw) as [s0 [Ha E]]. inversion E. subst s. simpl in Hf.
    destruct (addressed_in cx r s0 Ha) as [Hi Hs0]. rewrite <- Hs0 in Hf. destruct (Car s0 f Hi Hf) as [v Hv]. exact (replaced_carries cx r s0 f v Hv (RK r f (eq_ind _ (fun q => carried_in cx q f) Hf r Hs0))).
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
  | Arm_ArmSet _ | Arm_ArmRec _ | Arm_ArmRecCall _ | Arm_ArmEveryRec _ | Arm_ArmEveryFld _ | Arm_ArmEveryCall _ | Arm_ArmCite _ | Arm_ArmCiteCall _ | Arm_ArmTrm _ => []
  end.
Definition arm_mems (arm : Arm) : list string :=
  match arm with Arm_ArmMem m => [m] | Arm_ArmFld _ => [] | Arm_ArmCall x => [armCallArgs_mem x] | Arm_ArmSet _ | Arm_ArmRec _ | Arm_ArmRecCall _ | Arm_ArmEveryRec _ | Arm_ArmEveryFld _ | Arm_ArmEveryCall _ | Arm_ArmCite _ | Arm_ArmCiteCall _ | Arm_ArmTrm _ => [] end.

(* the three arms a run gives a meaning: the other nine are read by the grammar and run by nothing (formPoints refuses them) *)
Definition arm_old (arm : Arm) : Prop :=
  match arm with Arm_ArmMem _ | Arm_ArmFld _ | Arm_ArmCall _ => True | _ => False end.

Lemma payAnswer_some : forall cx ws arm,
  arm_old arm ->
  (forall m, In m (arm_mems arm) -> exists w, memWord cx m = Some w) ->
  (forall r f, In (r, f) (arm_reads arm) -> exists s v, leftRecord cx ws r = Some s /\ cellOf s f = Some v) ->
  exists ans, payAnswer cx ws arm = Some ans.
Proof.
  intros cx ws arm Hold Hm Hr. destruct arm as [m|x|x|?|?|?|?|?|?|?|?|?]; unfold payAnswer; simpl.
  4-12: contradiction.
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
  (exists x fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) /\ is_give x r fld /\ on_action cx (rDoArgs_a x) = true /\ cndHolds cx (rDoArgs_cnd x) = true) \/
  (c = true -> addressed cx r <> None) \/ (refusalOf cx = None -> addressed cx r <> None).

(* what the check owes an answer rule of the action: the arm it names is the action's, its members are declared, and each field it reads is one its record kind
   is said to carry, of a record that stands *)
Definition answer_ok (cx : Ctx) (pay : string) (c : bool) : Prop :=
  exists arm, arm_of cx pay = Some arm /\ arm_old arm /\
    (forall m, In m (arm_mems arm) -> exists w, memWord cx m = Some w) /\
    (forall r f, In (r, f) (arm_reads arm) -> carried_in cx r f /\ stands cx c r).

Definition Readable (cx : Ctx) : Prop := forall q, In q (answer_rules cx) -> answer_ok cx (snd q) (fst q).

Lemma give_put_in : forall cx x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true ->
  In (put_of_give cx r fld) (writesOf cx).
Proof.
  intros cx x r fld Hin Hg Ha Hc. rewrite writesOf_split. apply in_or_app. left. apply in_flat_map. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|].
  unfold eff_rule. rewrite Ha. unfold eff_do. rewrite Hc. apply in_or_app. left. apply in_flat_map. exists (Build_FieldSet r fld true (Becomes_Allocated tt)). split; [exact Hg|]. simpl. left. reflexivity.
Qed.

Theorem answered_of_readable : forall cx, WfWrites cx -> WfCover cx -> Carrying cx -> GivesCarry cx -> ReplKeeps cx -> InCount cx -> Readable cx ->
  refusalOf cx = None -> exists ans, answerOf cx (writesOf cx) = Some ans.
Proof.
  intros cx Wf Cov Car GC RK Hc Rd Hnr. rewrite answerOf_spec. rewrite answerPay_spec.
  destruct Cov as [q [Hq Hqt]].
  destruct (List.find fst (answer_rules cx)) as [q0|] eqn:Ef.
  2:{ exfalso. apply find_none_all with (i := q) in Ef; [|exact Hq]. rewrite Hqt in Ef. discriminate. }
  apply find_some in Ef. destruct Ef as [Hq0 Hq0t].
  destruct (Rd q0 Hq0) as [arm [Harm [Hold [Hmem Hread]]]]. rewrite Harm.
  apply payAnswer_some; [exact Hold|exact Hmem|].
  intros r f Hrf. destruct (Hread r f Hrf) as [Hcar Hst].
  apply left_carries; [| exact Car | exact Hcar | ].
  - intros s Hs Hsr. rewrite <- Hsr in Hcar. apply (puts_carry cx Wf Car GC RK s f Hs Hcar).
  - destruct Hst as [[x [fld [Hx [Hg [Ha Hc0]]]]]|[Hst|Hst]].
    + left. intros Hnil. assert (Hin : In (put_of_give cx r fld) (writesOf cx)) by (apply give_put_in with (x := x); assumption).
      assert (Hs : In (Write_Put (Build_Stored r (givenCells cx r fld (ctx_allocated cx)))) (writesOf cx)) by exact Hin.
      assert (Hp : In (Build_Stored r (givenCells cx r fld (ctx_allocated cx))) (puts_of (writesOf cx) r)).
      { apply in_puts_of. split; [exact Hs|]. simpl. reflexivity. }
      rewrite Hnil in Hp. destruct Hp.
    + right. apply Hst. rewrite Hq0t. reflexivity.
    + right. apply Hst. exact Hnr.
Qed.

Definition rule_ans (ru : Rule) : option (string * string) :=
  match ru with
  | Rule_PRun (Run_RDo x) => match rDoArgs_eff x with Eff_EAnswer p => Some (rDoArgs_a x, p) | _ => None end
  | _ => None
  end.

Lemma pay_name : forall no k, strings.concat2 (strings.concat (lists.cons_ "pay_" (lists.cons_ no (lists.cons_ "_" [])))) k = "pay_" ++ no ++ "_" ++ k.
Proof. intros. unfold hydra.core.lib.strings.concat2, hydra.core.lib.strings.concat. simpl. rewrite ?append_nil_r, ?append_assoc_s. reflexivity. Qed.

Lemma flat_map_nil_in : forall {A B} (f : A -> list B) l, List.flat_map f l = [] -> forall x, In x l -> f x = [].
Proof.
  intros A B f l H x Hx. destruct (f x) as [|y t] eqn:E; [reflexivity|]. exfalso.
  assert (Hy : In y (List.flat_map f l)) by (apply in_flat_map; exists x; split; [exact Hx|]; rewrite E; left; reflexivity).
  rewrite H in Hy. contradiction.
Qed.

Definition arm_find (d : ActDecl) (pay : string) : option Arm :=
  optionals.match_ (lists.find (fun i : Z => eqStr (strings.concat2 (strings.concat (lists.cons_ "pay_" (lists.cons_ (actDecl_no d) (lists.cons_ "_" [])))) (literals.printInt32 i)) pay)
                                (indices (lists.length (actDecl_arms d))))
                   None (fun i : Z => lists.at_ (math.sub i 1) (actDecl_arms d)).

Definition arm_chk (ds : Decls) (act : string) (n : Z) (d : ActDecl) (pay : string) : list Problem :=
  optionals.match_ (arm_find d pay)
    (lists.cons_ {| problem_point := "arm-missing"; problem_action := act; problem_at_ := lists.cons_ n []; problem_missing := [] |} [])
    (fun m : Arm =>
     match m with
     | Arm_ArmMem v_1 =>
         logic.ifElse (lists.foldl (fun a b : bool => logic.or a b) false (lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) v_1) (decls_mems ds))) []
           (lists.cons_ {| problem_point := "member-undeclared"; problem_action := act; problem_at_ := lists.cons_ n []; problem_missing := [] |} [])
     | Arm_ArmFld _ => []
     | Arm_ArmCall v_1 =>
         logic.ifElse (lists.foldl (fun a b : bool => logic.or a b) false (lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) (armCallArgs_mem v_1)) (decls_mems ds))) []
           (lists.cons_ {| problem_point := "member-undeclared"; problem_action := act; problem_at_ := lists.cons_ n []; problem_missing := [] |} [])
     | Arm_ArmSet _ | Arm_ArmRec _ | Arm_ArmRecCall _ | Arm_ArmEveryRec _ | Arm_ArmEveryFld _ | Arm_ArmEveryCall _ | Arm_ArmCite _ | Arm_ArmCiteCall _ | Arm_ArmTrm _ => []
     end).

Lemma decl_mem_of : forall ds m, hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.or a b) false
    (hydra.core.lib.lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) m) (decls_mems ds)) = true -> exists md, In md (decls_mems ds) /\ memDecl_name md = m.
Proof.
  intros ds m H. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H.
  change (hydra.core.lib.lists.map (fun d2 : MemDecl => eqStr (memDecl_name d2) m)) with (List.map (fun d2 : MemDecl => eqStr (memDecl_name d2) m)) in H.
  rewrite any_b_map in H. apply existsb_exists in H. destruct H as [md [Hi He]]. rewrite eqStr_spec in He. apply String.eqb_eq in He. exists md. split; assumption.
Qed.

Lemma at_in : forall {A} (xs : list A) (k : Z) x, hydra.core.lib.lists.at_ k xs = Some x -> In x xs.
Proof.
  intros A xs k x H. unfold hydra.core.lib.lists.at_ in H. destruct (Z.ltb k 0); [discriminate H|]. rewrite atNat_nth in H. exact (nth_error_In _ _ H).
Qed.

Lemma arm_find_in : forall d pay arm, arm_find d pay = Some arm -> In arm (actDecl_arms d).
Proof.
  intros d pay arm H. unfold arm_find, hydra.core.lib.optionals.match_ in H. destruct (hydra.core.lib.lists.find _ _) as [i|]; [|discriminate H].
  exact (at_in _ _ _ H).
Qed.

(* the check's point of the forms: every arm of an action's answers line is one a run gives a meaning *)
Lemma form_check : forall a, formPoints a = [] -> forall arm, In arm (actDecl_arms a) -> arm_old arm.
Proof.
  intros a H arm Hin. unfold formPoints, hydra.core.lib.lists.bind in H. specialize (flat_map_nil_in _ _ H arm Hin) as Hn. cbv beta in Hn.
  destruct arm; try exact I; discriminate Hn.
Qed.

Lemma arm_chk_nil : forall ds act n d pay, arm_chk ds act n d pay = [] ->
  exists arm, arm_find d pay = Some arm /\ (forall m, In m (arm_mems arm) -> exists md, In md (decls_mems ds) /\ memDecl_name md = m).
Proof.
  intros ds act n d pay H. unfold arm_chk in H. destruct (arm_find d pay) as [arm|] eqn:E; [|discriminate H].
  exists arm. split; [reflexivity|]. intros m Hm. unfold hydra.core.lib.optionals.match_ in H.
  destruct arm as [w|x|x|?|?|?|?|?|?|?|?|?]; simpl in Hm.
  4-12: contradiction.
  - destruct Hm as [<-|[]]. unfold hydra.core.lib.logic.ifElse in H. destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Ef; [apply decl_mem_of; exact Ef|discriminate H].
  - contradiction.
  - destruct Hm as [<-|[]]. unfold hydra.core.lib.logic.ifElse in H. destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Ef; [apply decl_mem_of; exact Ef|discriminate H].
Qed.

Lemma arm_check : forall ds act rs d n ru pay, actOf ds act = Some d -> armPoints ds act rs = [] -> In (n, ru) (ixs 1 rs) -> rule_ans ru = Some (act, pay) ->
  exists arm, arm_find d pay = Some arm /\ (forall m, In m (arm_mems arm) -> exists md, In md (decls_mems ds) /\ memDecl_name md = m).
Proof.
  intros ds act rs d n ru pay Hd Hp Hin Hr.
  unfold armPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp.
  unfold hydra.core.lib.lists.bind in Hp.
  change (hydra.core.lib.lists.length rs) with (Z.of_nat (List.length rs)) in Hp. rewrite (indices_seq (List.length rs)) in Hp.
  rewrite zipWith_ixs in Hp. rewrite flat_map_id_map in Hp.
  specialize (flat_map_nil_in _ _ Hp _ Hin) as Hp'. clear Hp. cbv beta iota in Hp'.
  destruct ru as [u|c|c|c|c]; try discriminate Hr. destruct u as [x]. unfold rule_ans in Hr. destruct (rDoArgs_eff x) as [w|q|y|r0|w] eqn:Ee; try discriminate Hr. injection Hr as Ha Hpay. subst act pay.
  cbn [snd fst] in Hp'. rewrite Ee in Hp'.
  change (hydra.core.lib.logic.ifElse (eqStr (rDoArgs_a x) (rDoArgs_a x)) (arm_chk ds (rDoArgs_a x) n d q) [] = []) in Hp'.
  unfold hydra.core.lib.logic.ifElse in Hp'. rewrite eqStr_spec, eqb_reflx_str in Hp'. exact (arm_chk_nil _ _ _ _ _ Hp').
Qed.

(* ------------------------------------------------------------------------------------------------ the check's points of the call's action *)
Lemma ca_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx ->
  checkAction (ctx_decls cx) (ctx_rules cx) (ctx_act cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = [].
Proof.
  intros sp h st c cx Hc Hr. destruct (read_call_ctx sp h st c cx Hr) as [Hd [Hru [Ha _]]].
  rewrite Hd, Hru. exact Hc.
Qed.

Lemma arm_of_find : forall cx pay, arm_of cx pay = arm_find (ctx_act cx) pay.
Proof.
  intros cx pay. unfold arm_of, arm_find. unfold hydra.core.lib.optionals.match_. rewrite lists_find.
  assert (E : List.find (fun k => String.eqb ("pay_" ++ actDecl_no (ctx_act cx) ++ "_" ++ hydra.core.lib.literals.printInt32 k) pay) (indices (hydra.core.lib.lists.length (actDecl_arms (ctx_act cx)))) =
              List.find (fun i : Z => eqStr (strings.concat2 (strings.concat (lists.cons_ "pay_" (lists.cons_ (actDecl_no (ctx_act cx)) (lists.cons_ "_" [])))) (literals.printInt32 i)) pay)
                        (indices (lists.length (actDecl_arms (ctx_act cx))))).
  { apply find_congr. intros k. rewrite eqStr_spec. rewrite pay_name. reflexivity. }
  rewrite E. reflexivity.
Qed.

Lemma memWord_of : forall cx m, (exists md, In md (decls_mems (ctx_decls cx)) /\ memDecl_name md = m) -> exists w, memWord cx m = Some w.
Proof.
  intros cx m [md [Hi Hn]]. unfold memWord. unfold hydra.core.lib.optionals.match_. rewrite lists_find.
  destruct (List.find (fun d => eqStr (memDecl_name d) m) (decls_mems (ctx_decls cx))) as [d|] eqn:E; [eexists; reflexivity|].
  exfalso. pose proof (find_none_all _ _ E md Hi) as H. cbv beta in H. rewrite eqStr_spec, Hn, eqb_reflx_str in H. discriminate.
Qed.

Lemma answer_rule_in : forall cx q, In q (answer_rules cx) -> exists n ru, In (n, ru) (ixs 1 (ctx_rules cx)) /\ rule_ans ru = Some (actDecl_name (ctx_act cx), snd q).
Proof.
  intros cx q H. unfold answer_rules in H. apply in_flat_map in H. destruct H as [ru [Hru Hq]].
  destruct (ixs_of_in (ctx_rules cx) ru 1 Hru) as [n Hn]. exists n, ru. split; [exact Hn|].
  destruct ru as [u|c|c|c|c]; try (simpl in Hq; contradiction). destruct u as [x]. unfold answer_rule_of in Hq. destruct (rDoArgs_eff x) as [w|p|y|r0|w] eqn:Ee; try (simpl in Hq; contradiction).
  destruct (on_action cx (rDoArgs_a x)) eqn:E; [|contradiction]. destruct Hq as [<-|[]]. simpl. rewrite Ee. simpl. apply on_action_eq in E. rewrite E. reflexivity.
Qed.

Lemma arm_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx ->
  forall q, In q (answer_rules cx) -> exists arm, arm_of cx (snd q) = Some arm /\ arm_old arm /\ (forall m, In m (arm_mems arm) -> exists w, memWord cx m = Some w).
Proof.
  intros sp h st c cx Hc Hr q Hq. pose proof (ca_of_check sp h st c cx Hc Hr) as CA.
  assert (Hform : formPoints (ctx_act cx) = []).
  { eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru [Hf _]]]. pose proof (actOf_ctx cx Hf) as Ha.
  destruct (answer_rule_in cx q Hq) as [n [ru [Hin Hra]]].
  assert (Hp : armPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) = []).
  { eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  destruct (arm_check _ _ _ _ _ _ _ Ha Hp Hin Hra) as [arm [Hf2 Hm]]. exists arm. rewrite arm_of_find. split; [exact Hf2|].
  split; [exact (form_check _ Hform arm (arm_find_in _ _ _ Hf2))|].
  intros m Hmm. apply memWord_of. exact (Hm m Hmm).
Qed.

(* ------------------------------------------------------------------------------------------------ carry-broken: a give hands over what its kind is said to carry *)
Lemma any_b_false_in : forall (l : list bool), any_b l = false -> forall b, In b l -> b = false.
Proof. intros l H b Hb. rewrite any_b_existsb in H. destruct b; [|reflexivity]. exfalso. assert (existsb (fun x => x) l = true) by (apply existsb_exists; exists true; auto). congruence. Qed.

Lemma carry_check : forall ds act rs infos d g x y, actOf ds act = Some d -> carryPoints ds act rs infos = [] -> In g infos -> rInfo_action g = act -> rInfo_kind g = "give" ->
  In (Rule_PChk (Chk_BCarry x)) rs -> bCarryArgs_r x = rInfo_rec g -> In (FaE_FaOf y) (bCarryArgs_fae x) ->
  fieldGiven ds d act infos g (faOfArgs_fld y) = true.
Proof.
  intros ds act rs infos d g x y Hd Hp Hg Ha Hk Hx Hr Hy.
  unfold carryPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp. unfold hydra.core.lib.lists.bind in Hp.
  unfold hydra.core.lib.lists.concat2 in Hp. apply app_eq_nil in Hp. destruct Hp as [Hp _].
  assert (Hgin : In g (hydra.core.lib.lists.filter (fun g0 : RInfo => hydra.core.lib.logic.and (eqStr (rInfo_action g0) act) (eqStr (rInfo_kind g0) "give")) infos)).
  { apply in_filter_ak; assumption. }
  specialize (flat_map_nil_in _ _ Hp _ Hgin) as Hn. cbv beta in Hn. unfold hydra.core.lib.logic.ifElse in Hn.
  destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Eb; [discriminate Hn|].
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in Eb.
  assert (Hf : hydra.core.lib.logic.not (fieldGiven ds d act infos g (faOfArgs_fld y)) = false).
  { apply (any_b_false_in _ Eb). apply in_flat_map. exists (Rule_PChk (Chk_BCarry x)). split; [exact Hx|]. unfold hydra.core.lib.logic.ifElse. rewrite (eqStr_spec (bCarryArgs_r x) (rInfo_rec g)), Hr, eqb_reflx_str.
    unfold hydra.core.lib.lists.map. apply in_map_iff. exists (FaE_FaOf y). split; [reflexivity|exact Hy]. }
  unfold hydra.core.lib.logic.not in Hf. apply Bool.negb_false_iff in Hf. exact Hf.
Qed.

Lemma fldWords_eq : forall cx r f, fldWords (ctx_decls cx) r f = fieldWords cx r f.
Proof.
  intros cx r f. unfold fldWords, fieldWords, recDecl. reflexivity.
Qed.

Lemma spelled_of : forall d w, spelled d w = true -> exists i, In i (actDecl_ins d) /\ eqWords i w = true.
Proof.
  intros d w H. unfold spelled in H. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H.
  change (hydra.core.lib.lists.map (fun x : list string => eqWords x w)) with (List.map (fun x : list string => eqWords x w)) in H.
  rewrite any_b_map in H. apply existsb_exists in H. destruct H as [i [Hi He]]. exists i. split; assumption.
Qed.

(* a rule of the call's action that names a field of the record by a give of a value is a rule the check has a word of *)
Lemma names_field_info : forall cx r f, names_field cx r f = true ->
  existsb (fun v : RInfo => eqStr (rInfo_action v) (actDecl_name (ctx_act cx)) && eqStr (rInfo_kind v) "giveval" && (eqStr (rInfo_rec v) r && eqStr (rInfo_fld v) f))
    (infosOf (ctx_decls cx) (ctx_rules cx)) = true.
Proof.
  intros cx r f H. unfold names_field in H. apply existsb_exists in H. destruct H as [ru [Hru H]]. destruct ru as [u|u|u|u|u]; try discriminate. destruct u as [x].
  apply andb_prop in H. destruct H as [Ha H]. apply existsb_exists in H. destruct H as [p [Hp Hpf]]. unfold gives_value in Hp.
  destruct (rDoArgs_eff x) as [w|q|y|r0|w] eqn:Ee; try (destruct Hp). destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in Hp; try contradiction.
  destruct (String.eqb r0 r) eqn:Er; [|contradiction]. destruct Hp as [<-|[]]. simpl in Hpf. apply String.eqb_eq in Hpf. apply String.eqb_eq in Er. subst r0 f0.
  destruct (ixs_of_rule cx _ Hru) as [n Hn]. assert (Ha' : on_action cx (rDoArgs_a x) = true) by exact Ha.
  destruct (in_act_infos cx (Run_RDo x) n Hn Ha') as [Hi [Hact _]].
  assert (Hs : In (Build_FieldSet r f true (Becomes_Value sr)) (setsOf (rDoArgs_eff x))) by (rewrite Ee; simpl; left; reflexivity).
  destruct (info_giveval (ctx_decls cx) n x r f sr Hs) as [K [R F]]. apply existsb_exists. exists (runInfo (ctx_decls cx) n (Run_RDo x)). split; [exact Hi|].
  rewrite Hact, K, R, F. rewrite !eqStr_spec, !eqb_reflx_str. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ read-uncarried: an arm reads only fields a rule says every record carries *)
Definition uc_ident (rs : list Rule) (x2 : Ident) : bool :=
  lists.foldl (fun a b : bool => logic.or a b) false
    (lists.map (fun r2 : Rule => match r2 with
                | Rule_PChk (Chk_BCarry v_2) =>
                    logic.and (eqStr (bCarryArgs_r v_2) (ident_rec x2))
                      (lists.foldl (fun a b : bool => logic.or a b) false (lists.map (fun e : FaE => match e with FaE_FaOf v_3 => eqStr (faOfArgs_fld v_3) (ident_fld x2) end) (bCarryArgs_fae v_2)))
                | _ => false end) rs).

Definition uc_arm (rs : list Rule) (act : string) (n : Z) (m : Arm) : list Problem :=
  flat_map (fun x2 : Ident => logic.ifElse (uc_ident rs x2) [] (lists.cons_ {| problem_point := "read-uncarried"; problem_action := act; problem_at_ := lists.cons_ n []; problem_missing := [] |} []))
    match m with
    | Arm_ArmMem _ => []
    | Arm_ArmFld v_1 => lists.cons_ {| ident_at_ := 0; ident_rec := armFldArgs_r v_1; ident_fld := armFldArgs_fld v_1 |} []
    | Arm_ArmCall v_1 => lists.map (fun e : FlE => match e with FlE_FlOf v_2 => {| ident_at_ := 0; ident_rec := armCallArgs_r v_1; ident_fld := flOfArgs_fld v_2 |} end) (armCallArgs_fle v_1)
    | Arm_ArmSet _ | Arm_ArmRec _ | Arm_ArmRecCall _ | Arm_ArmEveryRec _ | Arm_ArmEveryFld _ | Arm_ArmEveryCall _ | Arm_ArmCite _ | Arm_ArmCiteCall _ | Arm_ArmTrm _ => []
    end.

Lemma uc_ident_in : forall rs x2, uc_ident rs x2 = true -> exists x, In (Rule_PChk (Chk_BCarry x)) rs /\ bCarryArgs_r x = ident_rec x2 /\ exists y, In (FaE_FaOf y) (bCarryArgs_fae x) /\ faOfArgs_fld y = ident_fld x2.
Proof.
  intros rs x2 H. unfold uc_ident in H. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H.
  unfold hydra.core.lib.lists.map in H. rewrite any_b_map in H. apply existsb_exists in H. destruct H as [r2 [Hr Hb]].
  destruct r2 as [u|c|c|c|c]; try discriminate Hb. destruct c; try discriminate Hb. exists b. split; [exact Hr|].
  unfold hydra.core.lib.logic.and in Hb. apply andb_true_iff in Hb. destruct Hb as [H1 H2]. rewrite eqStr_spec in H1. apply String.eqb_eq in H1. split; [exact H1|].
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H2. unfold hydra.core.lib.lists.map in H2. rewrite any_b_map in H2.
  apply existsb_exists in H2. destruct H2 as [e [He Hf]]. destruct e as [y]. rewrite eqStr_spec in Hf. apply String.eqb_eq in Hf. exists y. split; assumption.
Qed.

Lemma uc_arm_nil : forall rs act n m, uc_arm rs act n m = [] -> forall r f, In (r, f) (arm_reads m) ->
  exists x, In (Rule_PChk (Chk_BCarry x)) rs /\ bCarryArgs_r x = r /\ exists y, In (FaE_FaOf y) (bCarryArgs_fae x) /\ faOfArgs_fld y = f.
Proof.
  intros rs act n m H r f Hrf.
  assert (Hid : forall x2, In x2 (match m with
    | Arm_ArmMem _ => []
    | Arm_ArmFld v_1 => lists.cons_ {| ident_at_ := 0; ident_rec := armFldArgs_r v_1; ident_fld := armFldArgs_fld v_1 |} []
    | Arm_ArmCall v_1 => lists.map (fun e : FlE => match e with FlE_FlOf v_2 => {| ident_at_ := 0; ident_rec := armCallArgs_r v_1; ident_fld := flOfArgs_fld v_2 |} end) (armCallArgs_fle v_1)
    | Arm_ArmSet _ | Arm_ArmRec _ | Arm_ArmRecCall _ | Arm_ArmEveryRec _ | Arm_ArmEveryFld _ | Arm_ArmEveryCall _ | Arm_ArmCite _ | Arm_ArmCiteCall _ | Arm_ArmTrm _ => []
    end) -> uc_ident rs x2 = true).
  { intros x2 Hx2. unfold uc_arm in H. specialize (flat_map_nil_in _ _ H _ Hx2) as Hn. cbv beta in Hn. unfold hydra.core.lib.logic.ifElse in Hn.
    destruct (uc_ident rs x2); [reflexivity|discriminate Hn]. }
  destruct m as [w|a|a|?|?|?|?|?|?|?|?|?]; simpl in Hrf.
  4-12: contradiction.
  - contradiction.
  - destruct Hrf as [E|[]]. injection E as <- <-. specialize (Hid {| ident_at_ := 0; ident_rec := armFldArgs_r a; ident_fld := armFldArgs_fld a |} (or_introl eq_refl)).
    apply uc_ident_in in Hid. exact Hid.
  - apply in_map_iff in Hrf. destruct Hrf as [[y] [E Hy]]. injection E as <- <-.
    assert (Hin : In {| ident_at_ := 0; ident_rec := armCallArgs_r a; ident_fld := flOfArgs_fld y |}
              (lists.map (fun e : FlE => match e with FlE_FlOf v_2 => {| ident_at_ := 0; ident_rec := armCallArgs_r a; ident_fld := flOfArgs_fld v_2 |} end) (armCallArgs_fle a))).
    { unfold hydra.core.lib.lists.map. apply in_map_iff. exists (FlE_FlOf y). split; [reflexivity|exact Hy]. }
    exact (uc_ident_in _ _ (Hid _ Hin)).
Qed.

Lemma unc_check : forall ds act rs d n ru pay arm, actOf ds act = Some d -> uncarriedPoints ds act rs = [] -> In (n, ru) (ixs 1 rs) -> rule_ans ru = Some (act, pay) ->
  arm_find d pay = Some arm -> uc_arm rs act n arm = [].
Proof.
  intros ds act rs d n ru pay arm Hd Hp Hin Hr Ha.
  unfold uncarriedPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp.
  unfold hydra.core.lib.lists.bind in Hp.
  change (hydra.core.lib.lists.length rs) with (Z.of_nat (List.length rs)) in Hp. rewrite (indices_seq (List.length rs)) in Hp.
  rewrite zipWith_ixs in Hp. rewrite flat_map_id_map in Hp.
  specialize (flat_map_nil_in _ _ Hp _ Hin) as Hp'. clear Hp. cbv beta iota in Hp'.
  destruct ru as [u|c|c|c|c]; try discriminate Hr. destruct u as [x]. unfold rule_ans in Hr. destruct (rDoArgs_eff x) as [w|q|y|r0|w] eqn:Ee; try discriminate Hr. injection Hr as Ha' Hpay. subst act pay.
  cbn [snd fst] in Hp'. rewrite Ee in Hp'.
  change (hydra.core.lib.logic.ifElse (eqStr (rDoArgs_a x) (rDoArgs_a x))
        (hydra.core.lib.optionals.match_ (arm_find d q) [] (fun m => uc_arm rs (rDoArgs_a x) n m)) [] = []) in Hp'.
  unfold hydra.core.lib.logic.ifElse in Hp'. rewrite eqStr_spec, eqb_reflx_str in Hp'. rewrite Ha in Hp'. exact Hp'.
Qed.

Lemma carried_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx ->
  forall q arm, In q (answer_rules cx) -> arm_of cx (snd q) = Some arm -> forall r f, In (r, f) (arm_reads arm) -> carried_in cx r f.
Proof.
  intros sp h st c cx Hc Hr q arm Hq Ha r f Hrf. pose proof (ca_of_check sp h st c cx Hc Hr) as CA.
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru [Hf _]]]. pose proof (actOf_ctx cx Hf) as Hact.
  destruct (answer_rule_in cx q Hq) as [n [ru [Hin Hra]]].
  assert (Hp : uncarriedPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) = []).
  { eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  rewrite arm_of_find in Ha.
  pose proof (unc_check _ _ _ _ _ _ _ _ Hact Hp Hin Hra Ha) as Hu.
  destruct (uc_arm_nil _ _ _ _ Hu r f Hrf) as [x [Hx [Hxr [y [Hy Hyf]]]]]. exists x. split; [exact Hx|]. split; [exact Hxr|]. exists y. split; assumption.
Qed.

(* ------------------------------------------------------------------------------------------------ a call the contract does not refuse carries only strings; and has an input for each declared *)
Lemma any_from_false : forall f ins k, any_from f k ins = false -> forall i, In i ins -> exists k', f k' i = false.
Proof.
  induction ins as [|i0 r IH]; intros k H i Hi; simpl in Hi; [contradiction|]. simpl in H. apply orb_false_iff in H. destruct H as [H1 H2].
  destruct Hi as [<-|Hi]; [exists k; exact H1|]. exact (IH (k + 1) H2 i Hi).
Qed.

Lemma incount_of : forall sp h st c cx, read_call sp h st c = Some cx -> InCount cx.
Proof.
  intros sp h st c cx H. destruct (read_call_facts sp h st c cx H) as [_ [_ [_ Hi]]]. unfold InCount. rewrite Hi.
  pose proof (callInputs_length (ctx_act cx) (call_inputs c)) as L. unfold hydra.core.lib.lists.length in L. lia.
Qed.

(* ------------------------------------------------------------------------------------------------ no-invalid-request: an action that gives lists it *)
Lemma give_lists_invalid : forall ds act rs infos d g, actOf ds act = Some d -> effectPoints ds act rs infos = [] -> In g infos -> rInfo_action g = act -> rInfo_kind g = "give" ->
  In "invalid-request" (actDecl_refuses d).
Proof.
  intros ds act rs infos d g Hd Hp Hg Ha Hk.
  unfold effectPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp.
  unfold hydra.core.lib.logic.ifElse at 1 in Hp.
  destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Eb; [|exfalso].
  - change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in Eb.
    unfold hydra.core.lib.lists.map in Eb. rewrite any_b_map in Eb. apply existsb_exists in Eb. destruct Eb as [w [Hw He]].
    rewrite eqStr_spec in He. apply String.eqb_eq in He. subst w. exact Hw.
  - match type of Hp with context [hydra.core.lib.lists.head ?F] =>
      assert (HF : In g F) by (unfold hydra.core.lib.lists.filter; apply filter_In; split; [exact Hg|];
        unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or; rewrite !eqStr_spec, Ha, Hk, !eqb_reflx_str; reflexivity);
      destruct F as [|x t]; [contradiction|] end.
    cbv [hydra.core.lib.lists.head hydra.core.lib.optionals.match_] in Hp. simpl in Hp. discriminate Hp.
Qed.

Lemma listed_place : forall cx, In "invalid-request" (actDecl_refuses (ctx_act cx)) -> exists j, In j (places cx) /\ word_at cx j = Some "invalid-request".
Proof.
  intros cx H. apply In_nth_error in H. destruct H as [k Hk]. exists (Z.of_nat k + 1). split.
  - unfold places. apply indices_spec. unfold hydra.core.lib.lists.length. assert (Hlt : (k < List.length (actDecl_refuses (ctx_act cx)))%nat) by (apply nth_error_Some; rewrite Hk; discriminate). lia.
  - assert (Hlt : (k < List.length (actDecl_refuses (ctx_act cx)))%nat) by (apply nth_error_Some; rewrite Hk; discriminate).
    unfold word_at. rewrite at_nth; [|lia]. replace (Z.of_nat k + 1 - 1) with (Z.of_nat k) by lia. rewrite Nat2Z.id. exact Hk.
Qed.

Lemma contract_false_of : forall cx, In "invalid-request" (actDecl_refuses (ctx_act cx)) -> refusalOf cx = None -> contractRefuses cx = false.
Proof.
  intros cx Hl Hn. destruct (listed_place cx Hl) as [j [Hj Hw]]. rewrite refusalOf_spec in Hn.
  destruct (List.find (refusal_holds cx) (places cx)) as [j'|] eqn:Ef.
  - destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [G1 [G2 G3]]. destruct (word_at_some cx j' G2) as [w Hw']. rewrite Hw' in Hn. discriminate.
  - pose proof (find_none_all _ _ Ef j Hj) as Hh. unfold refusal_holds, contract_gives in Hh. apply orb_false_iff in Hh. destruct Hh as [_ Hc].
    rewrite Hw, eqb_reflx_str in Hc. exact Hc.
Qed.


(* ------------------------------------------------------------------------------------------------ read-unguarded and no-key-input, as the check says them *)
Definition lit_says (rec k : string) (pos : bool) (l : Lit) : Prop := eqWords (lit_atom l) ["E"; rec; k] = true /\ lit_positive l = pos.

Lemma any_lits : forall (rec k : string) (pos : bool) (ls : list Lit),
  any_b (List.map (fun l : Lit => if pos then hydra.core.lib.logic.and (eqWords (lit_atom l) ["E"; rec; k]) (lit_positive l)
                                  else hydra.core.lib.logic.and (eqWords (lit_atom l) ["E"; rec; k]) (hydra.core.lib.logic.not (lit_positive l))) ls) = true ->
  exists l, In l ls /\ lit_says rec k pos l.
Proof.
  intros rec k pos ls H. rewrite any_b_map in H. apply existsb_exists in H. destruct H as [l [Hl Hb]]. exists l. split; [exact Hl|].
  unfold lit_says. destruct pos; unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not in Hb; apply andb_prop in Hb; destruct Hb as [H1 H2]; split; try exact H1.
  - exact H2.
  - apply negb_true_iff in H2. exact H2.
Qed.

(* the check's word of a give with no condition of its own: no literal, and a form the check decides *)
Lemma uncond_of : forall (g : RInfo), hydra.core.lib.logic.and (eqZ (hydra.core.lib.lists.length (rInfo_lits g)) 0) (rInfo_canon g) = true -> rInfo_lits g = [] /\ rInfo_canon g = true.
Proof.
  intros g H. unfold hydra.core.lib.logic.and in H. apply andb_prop in H. destruct H as [H1 H2]. split; [|exact H2].
  rewrite eqZ_spec in H1. apply Z.eqb_eq in H1. unfold hydra.core.lib.lists.length in H1. destruct (rInfo_lits g) eqn:E; [reflexivity|simpl in H1; lia].
Qed.

Lemma read_check : forall ds act infos r rec, readPoints ds act infos = [] -> In r infos -> rInfo_action r = act -> rInfo_kind r = "answer" -> In rec (rInfo_reads r) ->
  keyOf ds act rec = "" \/
  (exists l, In l (rInfo_lits r) /\ lit_says rec (keyOf ds act rec) true l) \/
  (exists g, In g infos /\ rInfo_action g = act /\ rInfo_kind g = "refuse" /\ exists l, In l (rInfo_guards g) /\ lit_says rec (keyOf ds act rec) false l) \/
  (exists g, In g infos /\ rInfo_action g = act /\ rInfo_kind g = "give" /\ rInfo_rec g = rec /\ rInfo_lits g = [] /\ rInfo_canon g = true).
Proof.
  intros ds act infos r rec Hp Hr Ha Hk Hrec. unfold readPoints, hydra.core.lib.lists.bind in Hp.
  assert (Hrf : In r (hydra.core.lib.lists.filter (fun r0 : RInfo => eqStr (rInfo_action r0) act) infos)).
  { unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact Hr|]. rewrite eqStr_spec, Ha, eqb_reflx_str. reflexivity. }
  specialize (flat_map_nil_in _ _ Hp _ Hrf) as H1. cbv beta in H1. specialize (flat_map_nil_in _ _ H1 _ Hrec) as H2. cbv beta in H2.
  unfold hydra.core.lib.logic.ifElse in H2. destruct (hydra.core.lib.logic.or _ _) eqn:Eo; [|discriminate H2].
  unfold hydra.core.lib.logic.or in Eo. apply orb_true_iff in Eo. destruct Eo as [E1|E2].
  - left. rewrite eqStr_spec in E1. apply String.eqb_eq in E1. exact E1.
  - right. apply orb_true_iff in E2. destruct E2 as [E2|E3].
    + left. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in E2. unfold hydra.core.lib.lists.map in E2.
      pose proof (any_lits rec (keyOf ds act rec) true (rInfo_lits r)) as H. unfold lists.cons_ in *. apply H. exact E2.
    + right. apply orb_true_iff in E3. destruct E3 as [E3|E4].
      * left. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in E3. unfold hydra.core.lib.lists.map in E3.
        rewrite any_b_map in E3. apply existsb_exists in E3. destruct E3 as [g [Hg Hb]]. unfold hydra.core.lib.logic.and in Hb. apply andb_prop in Hb. destruct Hb as [Hb1 Hb2].
        apply andb_prop in Hb1. destruct Hb1 as [Hb1 Hb3]. rewrite eqStr_spec in Hb1, Hb3. apply String.eqb_eq in Hb1. apply String.eqb_eq in Hb3.
        exists g. split; [exact Hg|]. split; [exact Hb1|]. split; [exact Hb3|].
        change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in Hb2. unfold hydra.core.lib.logic.and in Hb2. apply andb_prop in Hb2. destruct Hb2 as [Hb2 _].
        unfold hydra.core.lib.lists.map in Hb2. pose proof (any_lits rec (keyOf ds act rec) false (rInfo_guards g)) as H. unfold lists.cons_ in *. apply H. exact Hb2.
      * right. unfold hydra.core.lib.logic.and in E4. apply andb_prop in E4. destruct E4 as [_ E4].
        change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in E4. unfold hydra.core.lib.lists.map in E4.
        rewrite any_b_map in E4. apply existsb_exists in E4. destruct E4 as [g [Hg Hb]]. unfold hydra.core.lib.logic.and in Hb. apply andb_prop in Hb. destruct Hb as [Hb Hu].
        apply andb_prop in Hb. destruct Hb as [Hb1 Hb2]. apply andb_prop in Hb1. destruct Hb1 as [Hb1 Hb3]. rewrite eqStr_spec in Hb1, Hb3, Hb2. apply String.eqb_eq in Hb1. apply String.eqb_eq in Hb3. apply String.eqb_eq in Hb2.
        destruct (uncond_of g Hu) as [Hu1 Hu2]. exists g. repeat split; assumption.
Qed.

(* the action addresses a record by an input spelled as its key, or gives it (no-key-input) *)
Lemma key_check : forall ds a infos r rec, keyPoints ds a infos = [] -> In r infos -> rInfo_action r = actDecl_name a -> In rec (rInfo_addr r) ->
  hasKeyInput ds a rec = true \/ exists g, In g infos /\ rInfo_action g = actDecl_name a /\ rInfo_kind g = "give" /\ rInfo_rec g = rec /\ rInfo_lits g = [] /\ rInfo_canon g = true.
Proof.
  intros ds a infos r rec Hp Hr Ha Hrec. unfold keyPoints, hydra.core.lib.lists.bind in Hp.
  assert (Hrf : In r (hydra.core.lib.lists.filter (fun r0 : RInfo => eqStr (rInfo_action r0) (actDecl_name a)) infos)).
  { unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact Hr|]. rewrite eqStr_spec, Ha, eqb_reflx_str. reflexivity. }
  specialize (flat_map_nil_in _ _ Hp _ Hrf) as H1. cbv beta in H1. specialize (flat_map_nil_in _ _ H1 _ Hrec) as H2. cbv beta in H2.
  unfold hydra.core.lib.logic.ifElse in H2. destruct (hydra.core.lib.logic.or _ _) eqn:Eo; [|discriminate H2].
  unfold hydra.core.lib.logic.or in Eo. apply orb_true_iff in Eo. destruct Eo as [E1|E2]; [left; exact E1|right].
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in E2. unfold hydra.core.lib.lists.map in E2.
  rewrite any_b_map in E2. apply existsb_exists in E2. destruct E2 as [g [Hg Hb]]. unfold hydra.core.lib.logic.and in Hb. apply andb_prop in Hb. destruct Hb as [Hb Hu].
  apply andb_prop in Hb. destruct Hb as [Hb1 Hb2]. apply andb_prop in Hb1. destruct Hb1 as [Hb1 Hb3]. rewrite eqStr_spec in Hb1, Hb3, Hb2. apply String.eqb_eq in Hb1. apply String.eqb_eq in Hb3. apply String.eqb_eq in Hb2.
  destruct (uncond_of g Hu) as [Hu1 Hu2]. exists g. repeat split; assumption.
Qed.

Lemma in_indices_at : forall {A} (w : A) (xs : list A), In w xs -> exists j, In j (indices (hydra.core.lib.lists.length xs)) /\ hydra.core.lib.lists.at_ (j - 1) xs = Some w.
Proof.
  intros A w xs H. apply In_nth_error in H. destruct H as [k Hk]. exists (Z.of_nat k + 1).
  assert (Hlt : (k < List.length xs)%nat) by (apply nth_error_Some; rewrite Hk; discriminate).
  split; [apply indices_spec; unfold hydra.core.lib.lists.length; lia|].
  rewrite at_nth; [|lia]. replace (Z.of_nat k + 1 - 1) with (Z.of_nat k) by lia. rewrite Nat2Z.id. exact Hk.
Qed.

Lemma key_input_named : forall ds d r, actOf ds (actDecl_name d) = Some d -> hasKeyInput ds d r = true -> keyOf ds (actDecl_name d) r <> "".
Proof.
  intros ds d r Hd H. unfold hasKeyInput in H. unfold keyOf. rewrite Hd. unfold hydra.core.lib.optionals.match_ at 1. cbv iota. unfold keyFld, fldWords.
  unfold hydra.core.lib.optionals.match_ in H |- *. rewrite lists_find in H |- *.
  destruct (List.find (fun k : Keyed => eqStr (keyed_rec k) r) (decls_keys ds)) as [k|]; [|discriminate H]. cbn iota in H |- *.
  rewrite lists_find in H |- *. destruct (List.find (fun d0 : RecDecl => eqStr (recDecl_name d0) r) (decls_recs ds)) as [d0|]; [|discriminate H]. cbn iota in H |- *.
  rewrite lists_find in H |- *. destruct (List.find (fun g : FldDecl => eqStr (fldDecl_name g) (keyed_fld k)) (recDecl_fields d0)) as [g|]; [|discriminate H]. cbn iota in H |- *.
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H. unfold hydra.core.lib.lists.map in H. rewrite any_b_map in H.
  apply existsb_exists in H. destruct H as [w [Hw He]]. apply eqWords_spec in He.
  rewrite lists_find. destruct (List.find (fun j : Z => match hydra.core.lib.lists.at_ (hydra.core.lib.math.sub j 1) (actDecl_ins d) with Some x => eqWords x (fldDecl_words g) | None => false end)
                                  (indices (hydra.core.lib.lists.length (actDecl_ins d)))) as [j|] eqn:Ej.
  - cbn iota. unfold hydra.core.lib.strings.concat. simpl. discriminate.
  - exfalso. destruct (in_indices_at w _ Hw) as [j [Hj Hat]]. pose proof (find_none_all _ _ Ej j Hj) as Hf. cbv beta in Hf. unfold hydra.core.lib.math.sub in Hf. rewrite Hat in Hf.
    rewrite <- He in Hf. rewrite eqWords_refl in Hf. discriminate.
Qed.

(* ------------------------------------------------------------------------------------------------ a refusal rule whose condition is held refuses the call *)
Lemma held_refuses : forall cx x w, WfRefusals cx -> In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> rDoArgs_eff x = Eff_ERefuse w -> on_action cx (rDoArgs_a x) = true ->
  cndHeld cx (rDoArgs_cnd x) = true -> refusalOf cx <> None.
Proof.
  intros cx x w Hwf Hin He Ha Hc Hn. destruct (Hwf x w Hin He Ha) as [j [Hj Hr]]. pose proof (rule_gives_of cx x j w Hin Ha He Hc Hr) as Hg.
  assert (Hh : refusal_holds cx j = true) by (unfold refusal_holds; rewrite Hg; reflexivity).
  rewrite refusalOf_spec in Hn. destruct (List.find (refusal_holds cx) (places cx)) as [j'|] eqn:Ef.
  - destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [G1 [G2 G3]]. destruct (word_at_some cx j' G2) as [w' Hw]. rewrite Hw in Hn. discriminate.
  - pose proof (find_none_all _ _ Ef j Hj). rewrite Hh in H. discriminate.
Qed.

Lemma refusal_conds_in : forall cx c, In c (refusal_conds cx) -> exists x w, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) /\ rDoArgs_eff x = Eff_ERefuse w /\ on_action cx (rDoArgs_a x) = true /\ rDoArgs_cnd x = Cnd_CIf c.
Proof.
  intros cx c H. unfold refusal_conds in H. apply in_flat_map in H. destruct H as [ru [Hru Hc]].
  destruct ru as [u|c0|c0|c0|c0]; try (simpl in Hc; contradiction). destruct u as [x].
  destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))) eqn:E; [|contradiction].
  destruct (rDoArgs_eff x) as [w|p|y|r|w] eqn:Ee; try (simpl in Hc; contradiction). destruct (rDoArgs_cnd x) as [u|c1] eqn:Ek; [contradiction|].
  destruct Hc as [<-|[]]. exists x, w. repeat split; assumption.
Qed.

(* a part that holds and is not put aside decides a condition that is not under AND *)
Lemma held_of_part : forall cx cond p, In p (condParts cond) -> (forall y, cond <> Cond_CAnd y) -> partHolds cx p = true -> partBad cx p = false -> condHeld cx cond = true.
Proof.
  intros cx cond p Hp Hn Hh Hb. destruct cond as [q|y|y].
  - simpl in Hp. destruct Hp as [<-|[]]. unfold condHeld. cbv beta iota.
    change (hydra.core.lib.logic.and (partHolds cx q) (hydra.core.lib.logic.not (partBad cx q)) = true). unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not. rewrite Hh, Hb. reflexivity.
  - exfalso. exact (Hn y eq_refl).
  - unfold condHeld. cbv beta iota. unfold hydra.core.lib.lists.map.
    change (any_b (List.map (fun p0 => hydra.core.lib.logic.and (partHolds cx p0) (hydra.core.lib.logic.not (partBad cx p0))) (condParts (Cond_COr y))) = true).
    rewrite any_b_map. apply existsb_exists. exists p. split; [exact Hp|]. unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not. rewrite Hh, Hb. reflexivity.
Qed.

Lemma alone_held : forall cx c m, In m (alone_cmps c) -> cmpHolds cx m = true -> cmpBad cx m = false -> condHeld cx c = true.
Proof.
  intros cx c m Hm Hh Hb. destruct c as [p|x|x]; unfold alone_cmps in Hm.
  - destruct p as [m0|y|y|u]; simpl in Hm; try contradiction. destruct Hm as [<-|[]].
    apply (held_of_part cx (Cond_COne (Prt_PCmp m0)) (Prt_PCmp m0)); [left; reflexivity|intros; discriminate|exact Hh|exact Hb].
  - contradiction.
  - apply in_flat_map in Hm. destruct Hm as [p [Hp Hin]]. destruct p as [m0|y|y|u]; simpl in Hin; try contradiction. destruct Hin as [<-|[]].
    apply (held_of_part cx (Cond_COr x) (Prt_PCmp m0)); [exact Hp|intros; discriminate|exact Hh|exact Hb].
Qed.

(* ------------------------------------------------------------------------------------------------ an input the call carries, by its constant *)
Lemma inputOf_spec : forall cx n i, inputOf cx n = Some i -> exists k, 1 <= k /\ (Z.to_nat (k - 1) < List.length (ctx_inputs cx))%nat /\
  n = input_const cx k /\ nth_error (ctx_inputs cx) (Z.to_nat (k - 1)) = Some i.
Proof.
  intros cx n i H. unfold inputOf, hydra.core.lib.optionals.match_ in H. rewrite lists_find in H.
  destruct (List.find _ _) as [k|] eqn:Ef; [|discriminate]. destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [G1 [G2 G3]].
  apply indices_spec in G2. unfold hydra.core.lib.lists.length in G2. exists k. rewrite eqStr_spec in G1. apply String.eqb_eq in G1.
  split; [lia|]. split; [lia|]. split.
  - unfold input_const. rewrite <- G1. rewrite concat2_app. unfold hydra.core.lib.strings.concat. simpl. rewrite !append_assoc_s. simpl. rewrite ?append_nil_s. reflexivity.
  - rewrite at_nth in H; [exact H|lia].
Qed.

Lemma any_from_nth : forall f ins s, any_from f s ins = false -> forall j i, nth_error ins j = Some i -> f (s + Z.of_nat j) i = false.
Proof.
  induction ins as [|i0 r IH]; intros s H j i Hj; [destruct j; discriminate|]. simpl in H. apply orb_false_iff in H. destruct H as [H1 H2].
  destruct j as [|j]; simpl in Hj.
  - injection Hj as <-. replace (s + Z.of_nat 0) with s by lia. exact H1.
  - pose proof (IH (s + 1) H2 j i Hj) as E. replace (s + Z.of_nat (S j)) with (s + 1 + Z.of_nat j) by lia. exact E.
Qed.

Lemma refuses_of_contract : forall cx n i, contractRefuses cx = false -> inputOf cx n = Some i -> exists k, n = input_const cx k /\ refuses_input_m cx (optional_at cx k) n i = false.
Proof.
  intros cx n i Hc Hi. destruct (inputOf_spec cx n i Hi) as [k [Hk [Hl [Hn Hnth]]]].
  rewrite contractRefuses_eq in Hc. unfold contract_refuses_m in Hc. pose proof (any_from_nth _ _ _ Hc _ _ Hnth) as H. cbv beta in H.
  replace (1 + Z.of_nat (Z.to_nat (k - 1))) with k in H by lia. exists k. split; [exact Hn|]. rewrite Hn. exact H.
Qed.

(* ------------------------------------------------------------------------------------------------ a page of one bound: its bound is the host's first *)
Lemma count_from_length : forall n k, List.length (count_from k n) = n.
Proof. induction n as [|n IH]; intros k; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma bounds_one : forall ls w, List.length (boundsOf ls) = 1%nat -> In w (boundsOf ls) -> w = hydra.core.lib.strings.concat2 "bnd_" (hydra.core.lib.literals.printInt32 1).
Proof.
  intros ls w Hl Hw. unfold boundsOf in Hl, Hw. cbv zeta in Hl, Hw. unfold hydra.core.lib.lists.length in Hl, Hw. unfold hydra.core.lib.lists.map in Hl, Hw.
  rewrite indices_count in Hl, Hw. rewrite length_map, count_from_length in Hl. rewrite Hl in Hw. simpl in Hw. destruct Hw as [<-|[]]. reflexivity.
Qed.

Lemma bound_operand : forall cx cap w, oneBound cx = true -> In w (decls_bounds (ctx_decls cx)) -> List.hd_error (host_bounds (ctx_host cx)) = Some cap ->
  forall bs, decls_bounds (ctx_decls cx) = boundsOf bs ->
  operandOf cx (Val_VBound w) = Operand_Bound cap.
Proof.
  intros cx cap w H1 Hw Hh bs Hd. unfold oneBound, eqZ, isZero in H1. unfold hydra.core.lib.math.sub, hydra.core.lib.math.div, hydra.core.lib.optionals.isNone, hydra.core.lib.lists.length in H1.
  assert (Hl : List.length (decls_bounds (ctx_decls cx)) = 1%nat).
  { destruct (Z.of_nat (List.length (decls_bounds (ctx_decls cx))) - 1) eqn:E; [|simpl in H1; discriminate|simpl in H1; discriminate]. lia. }
  rewrite Hd in Hl, Hw. pose proof (bounds_one _ _ Hl Hw) as Ew. subst w.
  destruct (host_bounds (ctx_host cx)) as [|cap0 more] eqn:Eb; simpl in Hh; [discriminate|]. injection Hh as <-.
  unfold operandOf. unfold hydra.core.lib.optionals.match_. rewrite lists_find.
  assert (Hf : List.find (fun i : Z => eqStr (hydra.core.lib.strings.concat2 "bnd_" (hydra.core.lib.literals.printInt32 i)) (hydra.core.lib.strings.concat2 "bnd_" (hydra.core.lib.literals.printInt32 1)))
                         (indices (hydra.core.lib.lists.length (cap0 :: more))) = Some 1).
  { destruct (List.find _ _) as [i|] eqn:Ef.
    - destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [G1 _]. rewrite eqStr_spec in G1. apply String.eqb_eq in G1. rewrite !concat2_app in G1.
      apply app_cancel in G1. apply printInt32_inj in G1. subst i. reflexivity.
    - exfalso. assert (Hi : In 1 (indices (hydra.core.lib.lists.length (cap0 :: more)))) by (apply indices_spec; unfold hydra.core.lib.lists.length; simpl; lia).
      pose proof (find_none_all _ _ Ef 1 Hi) as G. cbv beta in G. rewrite eqStr_spec, eqb_reflx_str in G. discriminate. }
  rewrite Eb. rewrite Hf. cbn iota. unfold hydra.core.lib.lists.at_, hydra.core.lib.math.sub. simpl. reflexivity.
Qed.

Lemma bound_check : forall ds act infos r x w, boundNamePoints ds act infos = [] -> In r infos -> rInfo_action r = act -> rInfo_kind r = "refuse" ->
  In (Cmp_CmpOf x) (rInfo_cmps r) -> cmpOfArgs_val2 x = Val_VBound w -> In w (decls_bounds ds).
Proof.
  intros ds act infos r x w Hp Hr Ha Hk Hm Hv. unfold boundNamePoints, hydra.core.lib.lists.bind in Hp.
  assert (Hrf : In r (hydra.core.lib.lists.filter (fun r0 : RInfo => hydra.core.lib.logic.and (eqStr (rInfo_action r0) act) (eqStr (rInfo_kind r0) "refuse")) infos)).
  { unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact Hr|]. unfold hydra.core.lib.logic.and. rewrite !eqStr_spec, Ha, Hk, !eqb_reflx_str. reflexivity. }
  specialize (flat_map_nil_in _ _ Hp _ Hrf) as H1. cbv beta in H1. specialize (flat_map_nil_in _ _ H1 _ Hm) as H2. cbv beta iota in H2. rewrite Hv in H2.
  unfold hydra.core.lib.logic.ifElse in H2. destruct (hydra.core.lib.lists.foldl _ _ _) eqn:E; [|discriminate H2].
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in E. unfold hydra.core.lib.lists.map in E. rewrite any_b_map in E.
  apply existsb_exists in E. destruct E as [b [Hb He]]. rewrite eqStr_spec in He. apply String.eqb_eq in He. subst b. exact Hb.
Qed.

Lemma cmpBad_named : forall cx n m, names_answer_m false n m = true -> cmpBad cx m = false.
Proof.
  intros cx n [x| ] H; [| discriminate H]. unfold names_answer_m in H. destruct (cmpOfArgs_val x) as [r| | | |] eqn:Ev; try discriminate.
  destruct (cmpOfArgs_op x) eqn:Eo; destruct (cmpOfArgs_val2 x) eqn:Ev2; simpl in H; try (rewrite andb_false_r in H; discriminate); try (destruct (String.eqb (refName r) n); discriminate).
  unfold cmpBad. rewrite Ev, Ev2. reflexivity.
Qed.

Lemma named_shape : forall n m, names_answer_m false n m = true -> exists x r s, m = Cmp_CmpOf x /\ cmpOfArgs_val x = Val_VRef r /\ refName r = n /\ cmpOfArgs_val2 x = Val_VBound s.
Proof.
  intros n [x| ] H; [| discriminate H]. unfold names_answer_m in H. destruct (cmpOfArgs_val x) as [r| | | |] eqn:Ev; try discriminate.
  destruct (cmpOfArgs_op x) eqn:Eo; destruct (cmpOfArgs_val2 x) eqn:Ev2; simpl in H; try (rewrite andb_false_r in H; discriminate); try (destruct (String.eqb (refName r) n); discriminate).
  apply andb_prop in H. destruct H as [H _]. apply String.eqb_eq in H. exists x, r, s. auto.
Qed.

(* ------------------------------------------------------------------------------------------------ a call no refusal refuses has no input over its cap *)
Definition BoundsDeclared (cx : Ctx) : Prop :=
  forall m x w c, In c (refusal_conds cx) -> In m (alone_cmps c) -> m = Cmp_CmpOf x -> cmpOfArgs_val2 x = Val_VBound w -> In w (decls_bounds (ctx_decls cx)).

(* a rule that names an answer for the input over its cap, and the cap named holds of it, would have refused the call *)
Lemma named_cap_fires : forall cx n t c m, WfRefusals cx -> refusalOf cx = None -> inputOf cx n = Some (Input_Text t) -> In c (refusal_conds cx) -> In m (alone_cmps c) -> names_answer_m false n m = true ->
  exceeds_named_bound cx m t = true -> False.
Proof.
  intros cx n t c m Hwf Hnone Hin Hcc Hm Hn He. pose proof (cmp_says_cap_holds cx n t m Hin Hn) as Hh. rewrite He in Hh.
  destruct (refusal_conds_in cx c Hcc) as [x [w [Hx [Hef [Ha Hcd]]]]].
  pose proof (alone_held cx _ m Hm Hh (cmpBad_named cx n m Hn)) as Hheld. exact (held_refuses cx x w Hwf Hx Hef Ha (eq_ind_r (fun k => cndHeld cx k = true) (Hheld : cndHeld cx (Cnd_CIf c) = true) Hcd) Hnone).
Qed.

(* an input left out is blank, so a rule that names an answer for a blank input holds of it, as of a blank text *)
Lemma cmpBad_named_blank : forall cx n m, names_answer_m true n m = true -> cmpBad cx m = false.
Proof.
  intros cx n [x| ] H; [| discriminate H]. unfold names_answer_m in H. destruct (cmpOfArgs_val x) as [r| | | |] eqn:Ev; try discriminate.
  destruct (cmpOfArgs_op x) eqn:Eo; destruct (cmpOfArgs_val2 x) eqn:Ev2; simpl in H; try (rewrite andb_false_r in H; discriminate); try (destruct (String.eqb (refName r) n); discriminate).
  unfold cmpBad. rewrite Ev, Ev2. reflexivity.
Qed.

Lemma cmp_says_blank_holds_left : forall cx n u m, inputOf cx n = Some (Input_LeftOut u) -> names_answer_m true n m = true -> cmpHolds cx m = true.
Proof.
  intros cx n u [x| ] Hin Hn; [| discriminate Hn]. unfold names_answer_m in Hn.
  destruct (cmpOfArgs_val x) as [r| | | |] eqn:Ev; try discriminate.
  destruct (cmpOfArgs_op x) eqn:Eo; destruct (cmpOfArgs_val2 x) eqn:Ev2; simpl in Hn; try (rewrite andb_false_r in Hn; discriminate);
    try (destruct (String.eqb (refName r) n); discriminate).
  apply andb_prop in Hn. destruct Hn as [Hr _]. apply String.eqb_eq in Hr.
  unfold cmpHolds. rewrite Ev, Eo, Ev2. cbn zeta iota.
  assert (Hl : operandOf cx (Val_VRef r) = Operand_Blank tt) by (cbn; unfold refOperand, operandOfInput; rewrite Hr, Hin; reflexivity).
  rewrite Hl. unfold sameOp. cbn iota. unfold isBlankOp. reflexivity.
Qed.

(* a rule that names an answer for the blank input, and the input is left out, refuses the call *)
Lemma named_blank_fires : forall cx n u c m, WfRefusals cx -> refusalOf cx = None -> inputOf cx n = Some (Input_LeftOut u) -> In c (refusal_conds cx) -> In m (alone_cmps c) ->
  names_answer_m true n m = true -> False.
Proof.
  intros cx n u c m Hwf Hnone Hin Hcc Hm Hn. pose proof (cmp_says_blank_holds_left cx n u m Hin Hn) as Hh.
  destruct (refusal_conds_in cx c Hcc) as [x [w [Hx [Hef [Ha Hcd]]]]].
  pose proof (alone_held cx _ m Hm Hh (cmpBad_named_blank cx n m Hn)) as Hheld. exact (held_refuses cx x w Hwf Hx Hef Ha (eq_ind_r (fun k => cndHeld cx k = true) (Hheld : cndHeld cx (Cnd_CIf c) = true) Hcd) Hnone).
Qed.

Lemma optional_at_false : forall cx, OptNone cx -> forall k, optional_at cx k = false.
Proof.
  intros cx H k. unfold optional_at. destruct (hydra.core.lib.lists.at_ (k - 1) (actDecl_opts (ctx_act cx))) as [o|] eqn:E; [|reflexivity].
  exact (H o (at_in _ _ _ E)).
Qed.

(* a call the contract does not refuse, of an action that marks no input optional, carries only strings: an input left out is blank, refused or given the
   answer a rule names for it *)
Lemma inputs_text_of : forall cx, WfRefusals cx -> refusalOf cx = None -> contractRefuses cx = false -> OptNone cx -> InputsText cx.
Proof.
  intros cx Hwf Hnone H Hon. split; [|exact Hon]. pose proof (optional_at_false cx Hon) as Hopt. intros i Hi. apply In_nth_error in Hi. destruct Hi as [j Hj].
  assert (Hat : hydra.core.lib.lists.at_ (Z.of_nat j + 1 - 1) (ctx_inputs cx) = Some i)
    by (rewrite at_nth by lia; replace (Z.of_nat j + 1 - 1) with (Z.of_nat j) by lia; rewrite Nat2Z.id; exact Hj).
  pose proof (inputOf_const cx (Z.of_nat j + 1) i Hat) as Hin. destruct (refuses_of_contract cx _ i H Hin) as [k [_ Hr]].
  destruct i as [t|u|u]; [exists t; reflexivity|discriminate Hr|]. exfalso.
  simpl in Hr. rewrite (Hopt k) in Hr. simpl in Hr. apply negb_false_iff in Hr.
  unfold answer_named in Hr. apply existsb_exists in Hr. destruct Hr as [c [Hcc Hex]]. apply existsb_exists in Hex. destruct Hex as [m [Hm Hn]].
  exact (named_blank_fires cx _ u c m Hwf Hnone Hin Hcc Hm Hn).
Qed.

Lemma not_bad : forall cx sp, WfRefusals cx -> refusalOf cx = None -> contractRefuses cx = false -> ctx_decls cx = declsOf sp -> BoundsDeclared cx ->
  forall n i, inputOf cx n = Some i -> inputBad cx n i = false.
Proof.
  intros cx sp Hwf Hnone Hc Hd Hbound n i Hin. destruct (refuses_of_contract cx n i Hc Hin) as [k0 [_ Hr]]. rewrite (inputBad_eq cx n i Hin). destruct i as [t|u|u]; [|discriminate Hr|reflexivity].
  unfold bad_input_m. unfold refuses_input_m in Hr. apply orb_false_iff in Hr. destruct Hr as [Hr _]. apply orb_false_iff in Hr. destruct Hr as [Hmal Hcap].
  rewrite Hmal. simpl. unfold over_cap_m. apply orb_false_iff. split.
  - destruct (page_cap_exceeded cx t) eqn:Ep; [exfalso|reflexivity].
    simpl in Hcap. apply negb_false_iff in Hcap. unfold answer_named in Hcap. apply existsb_exists in Hcap. destruct Hcap as [c [Hcc Hex]].
    apply existsb_exists in Hex. destruct Hex as [m [Hm Hn]]. destruct (named_shape n m Hn) as [x [r [s [Em [Ev [Er Ev2]]]]]]. subst m.
    unfold page_cap_exceeded in Ep. apply andb_prop in Ep. destruct Ep as [Ep1 Ep2].
    destruct (List.hd_error (host_bounds (ctx_host cx))) as [cap|] eqn:Eh; [|discriminate Ep2].
    assert (H1 : oneBound cx = true).
    { apply Nat.eqb_eq in Ep1. unfold oneBound, eqZ, isZero, hydra.core.lib.math.sub, hydra.core.lib.math.div, hydra.core.lib.optionals.isNone, hydra.core.lib.lists.length. rewrite Ep1. reflexivity. }
    pose proof (Hbound _ x s c Hcc Hm eq_refl Ev2) as Hdecl.
    pose proof (bound_operand cx cap s H1 Hdecl Eh (spec_lines sp) (eq_trans (f_equal decls_bounds Hd) (eq_refl : decls_bounds (declsOf sp) = boundsOf (spec_lines sp)))) as Hop.
    refine (named_cap_fires cx n t c (Cmp_CmpOf x) Hwf Hnone Hin Hcc Hm Hn _). unfold exceeds_named_bound. rewrite Ev2. rewrite Hop. exact Ep2.
  - destruct (existsb _ (refusal_conds cx)) eqn:E; [exfalso|reflexivity].
    apply existsb_exists in E. destruct E as [c [Hcc Hex]]. apply existsb_exists in Hex. destruct Hex as [m [Hm Hb]]. apply andb_prop in Hb. destruct Hb as [Hn He].
    exact (named_cap_fires cx n t c m Hwf Hnone Hin Hcc Hm Hn He).
Qed.


Lemma existsFor_name : forall cx r ref ref', refName ref = refName ref' -> existsFor cx r ref = existsFor cx r ref'.
Proof. intros cx r ref ref' H. unfold existsFor, refOperand. rewrite H. reflexivity. Qed.

Lemma addressed_of_exists : forall sp h st c cx r ref, read_call sp h st c = Some cx ->
  refName ref = keyOf (ctx_decls cx) (actDecl_name (ctx_act cx)) r -> existsFor cx r ref = true -> addressed cx r <> None.
Proof.
  intros sp h st c cx r ref Hr Hn He Ha. pose proof (names_one_ex sp h st c cx r Hr) as E.
  rewrite <- (existsFor_name cx r ref (Ref_RBare (keyOf (ctx_decls cx) (actDecl_name (ctx_act cx)) r))) in E by (simpl; exact Hn).
  rewrite He in E. unfold names_one in E. rewrite Ha in E. discriminate.
Qed.

Lemma hbound_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> BoundsDeclared cx.
Proof.
  intros sp h st c cx Hc Hr m x w c0 Hcc Hm Em Ev. pose proof (ca_of_check sp h st c cx Hc Hr) as CA.
  destruct (refusal_conds_in cx c0 Hcc) as [x' [w' [Hx' [Hef [Ha Hcd]]]]].
  assert (Hp : boundNamePoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  destruct (ixs_of_rule cx _ Hx') as [n Hn]. destruct (in_act_infos cx (Run_RDo x') n Hn Ha) as [Hgi [Hga _]].
  destruct (info_refuse (ctx_decls cx) n x' w' Hef) as [K R].
  refine (bound_check _ _ _ _ x w Hp Hgi Hga K _ Ev).
  unfold runInfo. rewrite Hef. cbn. rewrite Hcd. simpl. rewrite nameCmps_alone. subst m. exact Hm.
Qed.

Lemma guard_stands : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> refusalOf cx = None -> contractRefuses cx = false ->
  forall x w r ref cond, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> rDoArgs_eff x = Eff_ERefuse w -> on_action cx (rDoArgs_a x) = true ->
  rDoArgs_cnd x = Cnd_CIf cond -> In (Prt_PNoEx (Build_PNoExArgs r ref)) (condParts cond) -> (forall y, cond <> Cond_CAnd y) ->
  refName ref = keyOf (ctx_decls cx) (actDecl_name (ctx_act cx)) r -> addressed cx r <> None.
Proof.
  intros sp h st c cx Hc Hr Hn Hcr x w r ref cond Hx Hef Ha Hcd Hpart Hna Hk.
  pose proof (wf_of_clear sp h st c cx Hc Hr) as [Hwf _].
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru [Hf _]]].
  destruct (existsFor cx r ref) eqn:Ee; [exact (addressed_of_exists sp h st c cx r ref Hr Hk Ee)|]. exfalso.
  assert (Hheld : cndHeld cx (rDoArgs_cnd x) = true).
  { rewrite Hcd. change (condHeld cx cond = true). apply (held_of_part cx cond _ Hpart Hna).
    - unfold partHolds. cbn [pNoExArgs_r pNoExArgs_ref]. unfold hydra.core.lib.logic.not. rewrite Ee. reflexivity.
    - unfold partBad. cbn [pNoExArgs_ref]. unfold refBad. unfold hydra.core.lib.optionals.match_.
      destruct (inputOf cx (refName ref)) as [i|] eqn:Ei; [|reflexivity].
      rewrite (not_bad cx sp Hwf Hn Hcr Hd (hbound_of_check sp h st c cx Hc Hr) _ _ Ei). reflexivity. }
  exact (held_refuses cx x w Hwf Hx Hef Ha Hheld Hn).
Qed.

(* ------------------------------------------------------------------------------------------------ no-invalid-request: an answer read behind a refusal lists it *)
Lemma any_exists : forall {A} (f : A -> bool) (xs : list A) x, In x xs -> f x = true -> hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map f xs) = true.
Proof.
  intros A f xs x Hx Hf. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b. unfold hydra.core.lib.lists.map. rewrite any_b_map.
  apply existsb_exists. exists x. split; assumption.
Qed.

Lemma behind_in_names : forall ds act infos g rec g' l,
  In g infos -> rInfo_action g = act -> rInfo_kind g = "answer" -> In rec (rInfo_reads g) -> keyOf ds act rec <> "" ->
  In g' infos -> rInfo_action g' = act -> rInfo_kind g' = "refuse" -> In l (rInfo_guards g') -> lit_says rec (keyOf ds act rec) false l ->
  In g (hydra.core.lib.lists.filter (fun r : RInfo =>
     hydra.core.lib.logic.and (eqStr (rInfo_action r) act)
       (hydra.core.lib.logic.or (hydra.core.lib.logic.or (hydra.core.lib.logic.or (eqStr (rInfo_kind r) "replace") (eqStr (rInfo_kind r) "give")) (eqStr (rInfo_kind r) "takeout"))
          (hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.or a b) false
             (hydra.core.lib.lists.map (fun rec0 : string =>
                hydra.core.lib.logic.and (hydra.core.lib.logic.not (eqStr (keyOf ds act rec0) ""))
                  (hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.or a b) false
                     (hydra.core.lib.lists.map (fun g0 : RInfo =>
                        hydra.core.lib.logic.and (hydra.core.lib.logic.and (eqStr (rInfo_action g0) act) (eqStr (rInfo_kind g0) "refuse"))
                          (hydra.core.lib.logic.and
                             (hydra.core.lib.lists.foldl (fun a b : bool => hydra.core.lib.logic.or a b) false
                                (hydra.core.lib.lists.map (fun l0 : Lit => hydra.core.lib.logic.and (eqWords (lit_atom l0) ["E"; rec0; keyOf ds act rec0]) (hydra.core.lib.logic.not (lit_positive l0))) (rInfo_guards g0)))
                             (hydra.core.lib.logic.or (hydra.core.lib.logic.not (eqStr (rInfo_kind r) "refuse"))
                                (hydra.core.lib.logic.and (gtZ (rfsPos ds act (rInfo_rfs g0)) 0) (gtZ (rfsPos ds act (rInfo_rfs r)) (rfsPos ds act (rInfo_rfs g0)))))))
                        infos)))
                (rInfo_reads r)))))
     infos).
Proof.
  intros ds act infos g rec g' l Hg Ha Hk Hrec Hkey Hg' Ha' Hk' Hl Hls. unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact Hg|].
  unfold hydra.core.lib.logic.and. rewrite eqStr_spec, Ha, eqb_reflx_str. simpl. unfold hydra.core.lib.logic.or. apply orb_true_iff. right.
  apply (any_exists _ _ rec Hrec). unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not. apply andb_true_iff. split.
  - rewrite eqStr_spec. apply negb_true_iff. apply String.eqb_neq. exact Hkey.
  - apply (any_exists _ _ g' Hg'). unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not. apply andb_true_iff. split.
    + apply andb_true_iff. split; rewrite eqStr_spec; apply String.eqb_eq; assumption.
    + apply andb_true_iff. split.
      * apply (any_exists _ _ l Hl). destruct Hls as [E1 E2]. unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not. apply andb_true_iff. split; [exact E1|]. rewrite E2. reflexivity.
      * rewrite eqStr_spec, Hk. simpl. reflexivity.
Qed.

Lemma behind_lists_invalid : forall ds act rs infos d g rec g' l, actOf ds act = Some d -> effectPoints ds act rs infos = [] ->
  In g infos -> rInfo_action g = act -> rInfo_kind g = "answer" -> In rec (rInfo_reads g) -> keyOf ds act rec <> "" ->
  In g' infos -> rInfo_action g' = act -> rInfo_kind g' = "refuse" -> In l (rInfo_guards g') -> lit_says rec (keyOf ds act rec) false l ->
  In "invalid-request" (actDecl_refuses d).
Proof.
  intros ds act rs infos d g rec g' l Hd Hp Hg Ha Hk Hrec Hkey Hg' Ha' Hk' Hl Hls.
  unfold effectPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp.
  unfold hydra.core.lib.logic.ifElse at 1 in Hp.
  destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Eb; [|exfalso].
  - change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in Eb.
    unfold hydra.core.lib.lists.map in Eb. rewrite any_b_map in Eb. apply existsb_exists in Eb. destruct Eb as [w [Hw He]].
    rewrite eqStr_spec in He. apply String.eqb_eq in He. subst w. exact Hw.
  - match type of Hp with context [hydra.core.lib.lists.head ?F] =>
      assert (HF : In g F) by exact (behind_in_names ds act infos g rec g' l Hg Ha Hk Hrec Hkey Hg' Ha' Hk' Hl Hls);
      destruct F as [|x t]; [contradiction|] end.
    cbv [hydra.core.lib.lists.head hydra.core.lib.optionals.match_] in Hp. simpl in Hp. discriminate Hp.
Qed.

(* ------------------------------------------------------------------------------------------------ the check's literals, back to the rule's condition *)
Lemma lit_src : forall cond rec k pos l, In l (List.map src_lit (condSrcs cond)) -> lit_says rec k pos l -> exists ref, In (SEx rec ref pos) (condSrcs cond) /\ refName ref = k.
Proof.
  intros cond rec k pos l H [Hs Hp]. apply in_map_iff in H. destruct H as [s [<- Hs']]. destruct s as [[[v op v2]|y]|r ref p|n p|n0 rf p0].
  - exfalso. cbn [src_lit lit_atom] in Hs. rewrite litOfCmp_cmp in Hs. cbn [lit_atom] in Hs. apply eqWords_spec in Hs. destruct op; simpl in Hs; discriminate Hs.
  - exfalso. cbn [src_lit lit_atom] in Hs. destruct (litOfCmp_lat_atom y) as [E|[n [v E]]]; rewrite E in Hs; apply eqWords_spec in Hs; discriminate Hs.
  - cbn [src_lit lit_atom lit_positive] in Hs, Hp. apply eqWords_spec in Hs. injection Hs as E1 E2. subst r p. exists ref. split; [exact Hs'|exact E2].

  - exfalso. cbn [src_lit lit_atom] in Hs. apply eqWords_spec in Hs. discriminate Hs.

  - exfalso. cbn [src_lit lit_atom] in Hs. apply eqWords_spec in Hs. discriminate Hs.
Qed.

Lemma ainfo_give : forall ds rs g, In g (infosOf ds rs) -> rInfo_kind g = "give" ->
  exists x r fld, In (Rule_PRun (Run_RDo x)) rs /\ is_give x r fld /\ rDoArgs_a x = rInfo_action g /\ rInfo_rec g = r /\
    rInfo_lits g = List.map src_lit (cndSrcs (rDoArgs_cnd x)) /\ rInfo_canon g = cndCanon (rDoArgs_cnd x).
Proof.
  intros ds rs g H Hk. destruct (infos_inv ds rs g H) as [n [u [Hn Hg]]]. subst g. apply ixs_snd in Hn. simpl in Hn.
  destruct u as [x]. unfold runInfo in Hk. destruct (rDoArgs_eff x) as [w|p|y|r|w] eqn:Ee; simpl in Hk; try discriminate Hk.
  destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; simpl in Hk; try discriminate Hk.
  exists x, r, f. split; [exact Hn|]. split; [unfold is_give; rewrite Ee; destruct v, sr; simpl; left; reflexivity|]. unfold runInfo. rewrite Ee. simpl. split; [reflexivity|]. split; [reflexivity|].
  split; [|reflexivity]. rewrite <- cndLits_srcs. destruct v, sr. simpl. unfold hydra.core.lib.lists.concat2. rewrite app_nil_r. reflexivity.
Qed.

Lemma ainfo_refuse : forall ds rs g, In g (infosOf ds rs) -> rInfo_kind g = "refuse" ->
  exists x w, In (Rule_PRun (Run_RDo x)) rs /\ rDoArgs_eff x = Eff_ERefuse w /\ rDoArgs_a x = rInfo_action g /\ rInfo_guards g = List.map src_lit (cndGuardSrcs (rDoArgs_cnd x)).
Proof.
  intros ds rs g H Hk. destruct (infos_inv ds rs g H) as [n [u [Hn Hg]]]. subst g. apply ixs_snd in Hn. simpl in Hn.
  destruct u as [x]. unfold runInfo in Hk. destruct (rDoArgs_eff x) as [w|p|y|r|w] eqn:Ee; simpl in Hk; try discriminate Hk.
  2:{ destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; simpl in Hk; discriminate Hk. }
  exists x, w. split; [exact Hn|]. split; [exact Ee|]. split; [unfold runInfo; rewrite Ee; reflexivity|]. unfold runInfo. rewrite Ee. simpl. apply cndGuards_srcs.
Qed.

Lemma ainfo_answer : forall ds rs g, In g (infosOf ds rs) -> rInfo_kind g = "answer" ->
  exists x p, In (Rule_PRun (Run_RDo x)) rs /\ rDoArgs_eff x = Eff_EAnswer p /\ rInfo_action g = rDoArgs_a x /\ rInfo_lits g = List.map src_lit (cndSrcs (rDoArgs_cnd x)).
Proof.
  intros ds rs g H Hk. destruct (infos_inv ds rs g H) as [n [u [Hn Hg]]]. subst g. apply ixs_snd in Hn. simpl in Hn.
  destruct u as [x]. unfold runInfo in Hk. destruct (rDoArgs_eff x) as [w|p|y|r|w] eqn:Ee; simpl in Hk; try discriminate Hk.
  2:{ destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; simpl in Hk; discriminate Hk. }
  exists x, p. split; [exact Hn|]. split; [exact Ee|]. split; [unfold runInfo; rewrite Ee; reflexivity|]. unfold runInfo. rewrite Ee. simpl. unfold hydra.core.lib.lists.concat2. rewrite app_nil_r. apply cndLits_srcs.
Qed.

Lemma lit_src_list : forall ss rec k pos l, In l (List.map src_lit ss) -> lit_says rec k pos l -> exists ref, In (SEx rec ref pos) ss /\ refName ref = k.
Proof.
  intros ss rec k pos l H [Hs Hp]. apply in_map_iff in H. destruct H as [s [<- Hs']]. destruct s as [[[v op v2]|y]|r ref p|n p|n0 rf p0].
  - exfalso. cbn [src_lit lit_atom] in Hs. rewrite litOfCmp_cmp in Hs. cbn [lit_atom] in Hs. apply eqWords_spec in Hs. destruct op; simpl in Hs; discriminate Hs.
  - exfalso. cbn [src_lit lit_atom] in Hs. destruct (litOfCmp_lat_atom y) as [E|[n [v E]]]; rewrite E in Hs; apply eqWords_spec in Hs; discriminate Hs.
  - cbn [src_lit lit_atom lit_positive] in Hs, Hp. apply eqWords_spec in Hs. injection Hs as E1 E2. subst r p. exists ref. split; [exact Hs'|exact E2].

  - exfalso. cbn [src_lit lit_atom] in Hs. apply eqWords_spec in Hs. discriminate Hs.

  - exfalso. cbn [src_lit lit_atom] in Hs. apply eqWords_spec in Hs. discriminate Hs.
Qed.

Lemma guard_noexists : forall cond r ref, In (SEx r ref false) (condGuardSrcs cond) ->
  In (Prt_PNoEx (Build_PNoExArgs r ref)) (condParts cond) /\ (forall y, cond <> Cond_CAnd y).
Proof.
  intros cond r ref H. destruct cond as [p|x|x]; cbn [condGuardSrcs] in H.
  - destruct H as [H|[]]. destruct p as [m|y|y|u]; simpl in H; try discriminate H; try (destruct u; simpl in H; try discriminate H; try (destruct u as [qn nm rf]; simpl in H; destruct qn; discriminate H)). injection H as E1 E2. subst. destruct y. split; [left; reflexivity|intros; discriminate].
  - destruct H.
  - apply in_map_iff in H. destruct H as [p [Hp Hin]]. destruct p as [m|y|y|u]; simpl in Hp; try discriminate Hp; try (destruct u; simpl in Hp; try discriminate Hp; try (destruct u as [qn nm rf]; simpl in Hp; destruct qn; discriminate Hp)). injection Hp as E1 E2. subst. destruct y. split; [exact Hin|intros; discriminate].
Qed.

Lemma case_nothing : forall (P : Prop), P -> P. Proof. auto. Qed.

(* a rule with no literal of its own, of a form the check decides, holds on every call *)
Lemma cnd_holds_uncond : forall cx k, List.map src_lit (cndSrcs k) = [] -> cndCanon k = true -> cndHolds cx k = true.
Proof. intros cx k Hl Hc. apply cnd_empty; [|exact Hc]. destruct (cndSrcs k); [reflexivity|discriminate Hl]. Qed.

(* the record an answer arm reads stands in the call *)
Lemma stands_of_info : forall sp h st c cx (i : RInfo) (cc : bool) (ss : list Src) r,
  ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> In i (infosOf (ctx_decls cx) (ctx_rules cx)) -> rInfo_action i = actDecl_name (ctx_act cx) -> rInfo_kind i = "answer" ->
  In r (rInfo_reads i) -> In r (rInfo_addr i) -> rInfo_lits i = List.map src_lit ss -> (cc = true -> forall s, In s ss -> src_true cx s = true) -> stands cx cc r.
Proof.
  intros sp h st c cx i cc ss r Hc Hr Hi Ha Hk Hrd Had Hl Hcc.
  pose proof (ca_of_check sp h st c cx Hc Hr) as CA.
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru [Hf _]]]. pose proof (actOf_ctx cx Hf) as Hact.
  assert (Hrp : readPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  assert (Hkp : keyPoints (ctx_decls cx) (ctx_act cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  assert (Hep : effectPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  assert (Hgive : forall g, In g (infosOf (ctx_decls cx) (ctx_rules cx)) -> rInfo_action g = actDecl_name (ctx_act cx) -> rInfo_kind g = "give" -> rInfo_rec g = r -> rInfo_lits g = [] -> rInfo_canon g = true ->
                  exists x fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) /\ is_give x r fld /\ on_action cx (rDoArgs_a x) = true /\ cndHolds cx (rDoArgs_cnd x) = true).
  { intros g Hg Hga Hgk Hgr Hgl Hgc. destruct (ainfo_give _ _ g Hg Hgk) as [x [r0 [fld [Hx [Hxg [Hxa [Hxr [Hxl Hxc]]]]]]]]. rewrite Hgr in Hxr. subst r0. exists x, fld. split; [exact Hx|]. split; [exact Hxg|]. split.
    - unfold on_action. rewrite Hxa, Hga. apply eqb_reflx_str.
    - assert (Hon : on_action cx (rDoArgs_a x) = true) by (unfold on_action; rewrite Hxa, Hga; apply eqb_reflx_str).
      apply cnd_holds_uncond; [rewrite <- Hxl; exact Hgl|rewrite <- Hxc; exact Hgc]. }
  destruct (String.eqb (keyOf (ctx_decls cx) (actDecl_name (ctx_act cx)) r) "") eqn:Ek.
  - (* no input is spelled as the key: the action gives the record *)
    apply String.eqb_eq in Ek. left. destruct (key_check _ _ _ i r Hkp Hi Ha Had) as [Hh|[g [Hg [Hga [Hgk [Hgr [Hgl Hgc]]]]]]].
    + exfalso. exact (key_input_named _ _ _ Hact Hh Ek).
    + exact (Hgive g Hg Hga Hgk Hgr Hgl Hgc).
  - apply String.eqb_neq in Ek.
    destruct (read_check _ _ _ i r Hrp Hi Ha Hk Hrd) as [E|[[l [Hl1 Hl2]]|[[g' [Hg' [Hga' [Hgk' [l [Hl1 Hl2]]]]]]|[g [Hg [Hga [Hgk [Hgr [Hgl Hgc]]]]]]]]].
    + exfalso. exact (Ek E).
    + (* the rule's own condition says EXISTS of the key input *)
      right. left. intros Hcc1. rewrite Hl in Hl1. destruct (lit_src_list _ _ _ _ _ Hl1 Hl2) as [ref [Hs Hn]].
      pose proof (Hcc Hcc1 _ Hs) as Ht. simpl in Ht. apply Bool.eqb_prop in Ht. exact (addressed_of_exists sp h st c cx r ref Hr Hn Ht).
    + (* a refusal for the missing record stands behind it *)
      right. right. intros Hn. destruct (ainfo_refuse _ _ g' Hg' Hgk') as [x [w [Hx [Hxe [Hxa Hxl]]]]]. pose proof Hl1 as Hl1'. rewrite Hxl in Hl1.
      destruct (lit_src_list _ _ _ _ _ Hl1 Hl2) as [ref [Hs Hrn]].
      destruct (rDoArgs_cnd x) as [u|cond] eqn:Hcd; [destruct Hs|]. cbn [cndGuardSrcs] in Hs. destruct (guard_noexists cond _ _ Hs) as [Hpart Hna].
      assert (Hcr : contractRefuses cx = false).
      { apply contract_false_of; [|exact Hn]. exact (behind_lists_invalid _ _ _ _ _ _ _ _ _ Hact Hep Hi Ha Hk Hrd Ek Hg' Hga' Hgk' Hl1' Hl2). }
      assert (Hon : on_action cx (rDoArgs_a x) = true) by (unfold on_action; rewrite Hxa, Hga'; apply eqb_reflx_str).
      exact (guard_stands sp h st c cx Hc Hr Hn Hcr x w r ref cond Hx Hxe Hon Hcd Hpart Hna Hrn).
    + left. exact (Hgive g Hg Hga Hgk Hgr Hgl Hgc).
Qed.

Lemma armReads_in : forall ds act d pay arm r f, actOf ds act = Some d -> arm_find d pay = Some arm -> In (r, f) (arm_reads arm) -> In r (armReads ds act pay).
Proof.
  intros ds act d pay arm r f Hd Ha Hrf. unfold armReads. rewrite Hd. unfold hydra.core.lib.optionals.match_ at 1. cbv iota.
  unfold arm_find in Ha. unfold hydra.core.lib.optionals.match_ in Ha |- *. rewrite Ha.
  destruct arm as [w|x|x|?|?|?|?|?|?|?|?|?]; simpl in Hrf.
  4-12: contradiction.
  - contradiction.
  - destruct Hrf as [E|[]]. injection E as <- _. left. reflexivity.
  - apply in_map_iff in Hrf. destruct Hrf as [[y] [E _]]. injection E as <- _. left. reflexivity.
Qed.

Lemma answer_rule_shape : forall cx q, In q (answer_rules cx) -> exists n ru, In (n, ru) (ixs 1 (ctx_rules cx)) /\
  exists x p, ru = Rule_PRun (Run_RDo x) /\ rDoArgs_eff x = Eff_EAnswer p /\ rDoArgs_a x = actDecl_name (ctx_act cx) /\ q = (cndHolds cx (rDoArgs_cnd x), p).
Proof.
  intros cx q H. unfold answer_rules in H. apply in_flat_map in H. destruct H as [ru [Hru Hq]].
  destruct (ixs_of_in (ctx_rules cx) ru 1 Hru) as [n Hn]. exists n, ru. split; [exact Hn|].
  destruct ru as [u|c|c|c|c]; try (simpl in Hq; contradiction). destruct u as [x]. unfold answer_rule_of in Hq. destruct (rDoArgs_eff x) as [w|p|y|r0|w] eqn:Ee; try (simpl in Hq; contradiction).
  destruct (on_action cx (rDoArgs_a x)) eqn:E; [|contradiction]. destruct Hq as [<-|[]]. exists x, p. repeat split; [exact Ee|apply on_action_eq in E; exact E].
Qed.

Theorem readable_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> Readable cx.
Proof.
  intros sp h st c cx Hc Hr q Hq. destruct (arm_of_check sp h st c cx Hc Hr q Hq) as [arm [Ha [Hold Hm]]].
  exists arm. split; [exact Ha|]. split; [exact Hold|]. split; [exact Hm|]. intros r f Hrf. split; [exact (carried_of_check sp h st c cx Hc Hr q arm Hq Ha r f Hrf)|].
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru [Hf _]]]. pose proof (actOf_ctx cx Hf) as Hact.
  destruct (answer_rule_shape cx q Hq) as [n [ru [Hin [x [p [E1 [E1e [E2 E3]]]]]]]]; subst ru q; simpl in Ha |- *; rewrite arm_of_find in Ha.
  pose proof (infos_in (ctx_decls cx) (ctx_rules cx) n (Run_RDo x) Hin) as Hi.
  pose proof (armReads_in _ _ _ _ _ _ _ Hact Ha Hrf) as Hrd. rewrite <- E2 in Hact, Hrd.
  assert (Hkind : rInfo_kind (runInfo (ctx_decls cx) n (Run_RDo x)) = "answer") by (unfold runInfo; rewrite E1e; reflexivity).
  assert (Hlit : rInfo_lits (runInfo (ctx_decls cx) n (Run_RDo x)) = List.map src_lit (cndSrcs (rDoArgs_cnd x))).
  { unfold runInfo. rewrite E1e. simpl. unfold hydra.core.lib.lists.concat2. rewrite app_nil_r. apply cndLits_srcs. }
  refine (stands_of_info sp h st c cx _ (cndHolds cx (rDoArgs_cnd x)) (cndSrcs (rDoArgs_cnd x)) r Hc Hr Hi _ Hkind _ _ Hlit _).
  - unfold runInfo. rewrite E1e. simpl. exact E2.
  - unfold runInfo. rewrite E1e. simpl. unfold hydra.core.lib.lists.concat2. apply in_or_app. right. exact Hrd.
  - unfold runInfo. rewrite E1e. simpl. unfold hydra.core.lib.lists.concat2. apply in_or_app. right. exact Hrd.
  - intros Hh s Hs. exact (cndHolds_srcs cx _ Hh s Hs).
Qed.

(* ================================================================================================ the statement *)
(* The store it is said of: every stored record of a kind has a look-up for each field a rule of the spec says EVERY record of that kind carries. *)
Definition Stores (sp : Spec) (st : list Stored) : Prop :=
  forall s f, In s st ->
    (exists x, In (Rule_PChk (Chk_BCarry x)) (spec_rules sp) /\ bCarryArgs_r x = stored_rec s /\ exists y, In (FaE_FaOf y) (bCarryArgs_fae x) /\ faOfArgs_fld y = f) ->
    exists v, cellOf s f = Some v.

Lemma read_call_store : forall sp h st c cx, read_call sp h st c = Some cx -> ctx_store cx = st.
Proof.
  intros sp h st c cx H. unfold read_call in H. destruct (List.find _ _) as [a|]; [|discriminate]. inversion H. reflexivity.
Qed.

(* a call that names an action of a spec the check passes, on a store that carries what the spec's rules say, is refused or answered *)
(* ------------------------------------------------------------------------------------------------ a replace never leaves with nothing a field every record carries *)
Lemma replace_lists_invalid : forall ds act rs infos d g, actOf ds act = Some d -> effectPoints ds act rs infos = [] -> In g infos -> rInfo_action g = act -> rInfo_kind g = "replace" ->
  In "invalid-request" (actDecl_refuses d).
Proof.
  intros ds act rs infos d g Hd Hp Hg Ha Hk.
  unfold effectPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp.
  unfold hydra.core.lib.logic.ifElse at 1 in Hp.
  destruct (hydra.core.lib.lists.foldl _ _ _) eqn:Eb; [|exfalso].
  - change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in Eb.
    unfold hydra.core.lib.lists.map in Eb. rewrite any_b_map in Eb. apply existsb_exists in Eb. destruct Eb as [w [Hw He]].
    rewrite eqStr_spec in He. apply String.eqb_eq in He. subst w. exact Hw.
  - match type of Hp with context [hydra.core.lib.lists.head ?F] =>
      assert (HF : In g F) by (unfold hydra.core.lib.lists.filter; apply filter_In; split; [exact Hg|];
        unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or; rewrite !eqStr_spec, Ha, Hk, !eqb_reflx_str; reflexivity);
      destruct F as [|x t]; [contradiction|] end.
    cbv [hydra.core.lib.lists.head hydra.core.lib.optionals.match_] in Hp. simpl in Hp. discriminate Hp.
Qed.

Lemma pairs_src_op : forall cx r f o, In (f, o) (repl_pairs cx r) ->
  exists x v, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) /\ on_action cx (rDoArgs_a x) = true /\
    rDoArgs_eff x = Eff_ESet (Build_ESetArgs (Verb_VReplace tt) r f (Src_SVal v)) /\ cndHolds cx (rDoArgs_cnd x) = true /\ pair_op cx v = Some o.
Proof.
  intros cx r f o H. rewrite repl_pairs_flat in H. apply in_flat_map in H. destruct H as [ru [Hin Hp]].
  destruct ru as [[x]|c|c|c|c]; try (simpl in Hp; contradiction). unfold pair_rule in Hp.
  destruct (on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x)) eqn:E; [|contradiction]. apply andb_prop in E. destruct E as [E1 E3].
  pose proof (sets_le1 (rDoArgs_eff x)) as H1. destruct (setsOf (rDoArgs_eff x)) as [|f0 [|g l]] eqn:Es; [contradiction| |destruct H1].
  destruct f0 as [r0 f1 mm b]. destruct b as [u|sr]; simpl in Hp; [contradiction|]. unfold pair_set in Hp. simpl in Hp. destruct mm; simpl in Hp; [contradiction|].
  destruct (String.eqb r0 r) eqn:E2; simpl in Hp; [|contradiction]. apply String.eqb_eq in E2. subst r0.
  assert (Hs : rDoArgs_eff x = Eff_ESet (Build_ESetArgs (Verb_VReplace tt) r f1 (Src_SVal sr))) by (apply (sets_value_eff (rDoArgs_eff x) r f1 sr); rewrite Es; left; reflexivity).
  destruct (operandSet cx (operandOf cx sr)) as [t|] eqn:Eo; simpl in Hp.
  - destruct Hp as [Hp|[]]. inversion Hp. subst f1 o. exists x, sr. repeat split; try assumption. unfold pair_op. rewrite Eo. reflexivity.
  - destruct (isBlankOp cx (operandOf cx sr)) eqn:Eb; simpl in Hp; [|contradiction]. destruct Hp as [Hp|[]]. inversion Hp. subst f1 o. exists x, sr. repeat split; try assumption.
    unfold pair_op. rewrite Eo, Eb. reflexivity.
Qed.

Lemma info_replace_nothing : forall ds n x r f v, rDoArgs_eff x = Eff_ESet (Build_ESetArgs (Verb_VReplace tt) r f (Src_SVal v)) ->
  rInfo_nothing (runInfo ds n (Run_RDo x)) = srcNothing ds (rDoArgs_a x) (Src_SVal v) /\ rInfo_vname (runInfo ds n (Run_RDo x)) = srcName (Src_SVal v) /\
  rInfo_guard (runInfo ds n (Run_RDo x)) = condGuard (rDoArgs_cnd x).
Proof. intros ds n x r f v He. unfold runInfo. rewrite He. simpl. repeat split; reflexivity. Qed.

Lemma refuse_info_named : forall cx q m n b, In q (infosOf (ctx_decls cx) (ctx_rules cx)) -> rInfo_action q = actDecl_name (ctx_act cx) -> rInfo_kind q = "refuse" ->
  In m (rInfo_cmps q) -> cmpSays m n b = true -> answer_named cx n b = true.
Proof.
  intros cx q m n b Hq Ha Hk Hm Hs. destruct (infos_inv _ _ _ Hq) as [n0 [u [Hn Eq]]]. subst q.
  pose proof (ixs_snd _ _ _ Hn) as Hru. simpl in Hru. destruct u as [x].
  unfold runInfo in Hk, Hm, Ha. destruct (rDoArgs_eff x) as [w|p|y|r0|w] eqn:Ee; simpl in Hk, Hm, Ha; try discriminate.
  - destruct (rDoArgs_cnd x) as [u|c] eqn:Ec; simpl in Hm; [contradiction|]. unfold cndNameCmps in Hm. simpl in Hm. rewrite nameCmps_alone in Hm.
    unfold answer_named. apply existsb_exists. exists c. split.
    + unfold refusal_conds. apply in_flat_map. exists (Rule_PRun (Run_RDo x)). split; [exact Hru|]. simpl. rewrite Ha. rewrite eqb_reflx_str. rewrite Ee, Ec. left. reflexivity.
    + apply existsb_exists. exists m. split; [exact Hm|]. rewrite <- cmpSays_eq. exact Hs.
  - destruct y as [vb r1 f1 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in Hk; discriminate.
Qed.

Lemma repl_check : forall ds act rs infos d g, actOf ds act = Some d -> carryPoints ds act rs infos = [] -> In g infos -> rInfo_action g = act -> rInfo_kind g = "replace" ->
  carriedBy rs (rInfo_rec g) (rInfo_fld g) = true -> rInfo_nothing g = false \/ shutOut act infos g = true \/ (rInfo_vname g <> "" /\ rInfo_guard g = rInfo_vname g).
Proof.
  intros ds act rs infos d g Hd Hp Hg Ha Hk Hc.
  unfold carryPoints in Hp. rewrite Hd in Hp. cbv beta iota in Hp. unfold hydra.core.lib.optionals.match_ at 1 in Hp. cbv iota in Hp. unfold hydra.core.lib.lists.bind in Hp.
  unfold hydra.core.lib.lists.concat2 in Hp. apply app_eq_nil in Hp. destruct Hp as [_ Hp].
  assert (Hgin : In g (hydra.core.lib.lists.filter (fun g0 : RInfo => hydra.core.lib.logic.and (eqStr (rInfo_action g0) act) (eqStr (rInfo_kind g0) "replace")) infos)).
  { apply in_filter_ak; assumption. }
  specialize (flat_map_nil_in _ _ Hp _ Hgin) as Hn. cbv beta in Hn. unfold hydra.core.lib.logic.ifElse in Hn.
  destruct (replBroken act rs infos g) eqn:Eb; [discriminate Hn|].
  unfold replBroken in Eb. unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not in Eb. rewrite Hc in Eb.
  destruct (rInfo_nothing g) eqn:En; [|left; reflexivity]. right. simpl in Eb. destruct (shutOut act infos g) eqn:Es; [left; reflexivity|right]. simpl in Eb.
  destruct (eqStr (rInfo_vname g) "") eqn:Ev; simpl in Eb; [discriminate Eb|]. destruct (eqStr (rInfo_guard g) (rInfo_vname g)) eqn:Eg; simpl in Eb; [|discriminate Eb].
  rewrite eqStr_spec in Ev, Eg. split; [intros E; rewrite E in Ev; rewrite eqb_reflx_str in Ev; discriminate Ev|]. apply String.eqb_eq in Eg. exact Eg.
Qed.

Lemma carried_by : forall cx r f, carried_in cx r f -> carriedBy (ctx_rules cx) r f = true.
Proof.
  intros cx r f [x [Hx [Hr [y [Hy Hf]]]]]. unfold carriedBy. unfold hydra.core.lib.lists.bind.
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b. rewrite any_b_existsb. apply existsb_exists. exists true. split; [|reflexivity].
  apply in_flat_map. exists (Rule_PChk (Chk_BCarry x)). split; [exact Hx|]. unfold hydra.core.lib.logic.ifElse. rewrite Hr, eqStr_spec, eqb_reflx_str.
  unfold hydra.core.lib.lists.map. apply in_map_iff. exists (FaE_FaOf y). split; [|exact Hy]. simpl. rewrite eqStr_spec, Hf, eqb_reflx_str. reflexivity.
Qed.

Lemma cmp_says_blank_holds : forall cx n m, isBlankOp cx (operandOfInput (inputOf cx n)) = true -> names_answer_m true n m = true -> cmpHolds cx m = true.
Proof.
  intros cx n [x| ] Hb Hn; [| discriminate Hn]. unfold names_answer_m in Hn.
  destruct (cmpOfArgs_val x) as [r| | | |] eqn:Ev; try discriminate.
  destruct (cmpOfArgs_op x) eqn:Eo; destruct (cmpOfArgs_val2 x) eqn:Ev2; simpl in Hn; try (rewrite andb_false_r in Hn; discriminate);
    try (destruct (String.eqb (refName r) n); discriminate).
  apply andb_prop in Hn. destruct Hn as [Hr _]. apply String.eqb_eq in Hr.
  unfold cmpHolds. rewrite Ev, Eo, Ev2. cbn zeta iota.
  assert (Hl : operandOf cx (Val_VRef r) = operandOfInput (inputOf cx n)) by (cbn; unfold refOperand; rewrite Hr; reflexivity).
  rewrite Hl. unfold sameOp. cbn iota. exact Hb.
Qed.

Lemma blank_named_fires : forall cx n c m, WfRefusals cx -> refusalOf cx = None -> isBlankOp cx (operandOfInput (inputOf cx n)) = true -> In c (refusal_conds cx) -> In m (alone_cmps c) ->
  names_answer_m true n m = true -> False.
Proof.
  intros cx n c m Hwf Hnone Hb Hcc Hm Hn. pose proof (cmp_says_blank_holds cx n m Hb Hn) as Hh.
  destruct (refusal_conds_in cx c Hcc) as [x [w [Hx [Hef [Ha Hcd]]]]].
  pose proof (alone_held cx _ m Hm Hh (cmpBad_named_blank cx n m Hn)) as Hheld. exact (held_refuses cx x w Hwf Hx Hef Ha (eq_ind_r (fun k => cndHeld cx k = true) (Hheld : cndHeld cx (Cnd_CIf c) = true) Hcd) Hnone).
Qed.

Lemma blank_input_named : forall cx n i, contractRefuses cx = false -> inputOf cx n = Some i -> isBlankOp cx (operandOfInput (Some i)) = true ->
  exists k, n = input_const cx k /\ (optional_at cx k = false -> answer_named cx n true = true).
Proof.
  intros cx n i Hc Hi Hb. destruct (refuses_of_contract cx n i Hc Hi) as [k [Hk Hr]]. exists k. split; [exact Hk|]. intros Ho.
  rewrite Ho in Hr. destruct i as [t|u|u]; simpl in Hr.
  - apply orb_false_iff in Hr. destruct Hr as [_ Hr]. simpl in Hb. rewrite Hb in Hr. simpl in Hr. apply negb_false_iff in Hr. exact Hr.
  - discriminate Hb.
  - apply negb_false_iff in Hr. exact Hr.
Qed.

Lemma srcNothing_optional : forall cx r k, actOf (ctx_decls cx) (actDecl_name (ctx_act cx)) = Some (ctx_act cx) -> InCount cx ->
  srcNothing (ctx_decls cx) (actDecl_name (ctx_act cx)) (Src_SVal (Val_VRef r)) = false ->
  1 <= k -> (Z.to_nat (k - 1) < List.length (ctx_inputs cx))%nat -> refName r = input_const cx k -> optional_at cx k = false.
Proof.
  intros cx r k Hact Hcnt Hs Hk1 Hk2 Hn. unfold srcNothing in Hs. cbn iota in Hs. rewrite Hact in Hs. unfold hydra.core.lib.optionals.match_ in Hs. cbn iota in Hs.
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in Hs. unfold hydra.core.lib.lists.map in Hs.
  rewrite any_b_existsb in Hs.
  destruct (optional_at cx k) eqn:Eo; [exfalso|reflexivity].
  match type of Hs with existsb _ ?L = _ => assert (Hin : In true L) end.
  { apply in_map_iff. exists k. split.
    - unfold hydra.core.lib.logic.and. assert (Ec : eqStr (hydra.core.lib.strings.concat (hydra.core.lib.lists.cons_ "inp_" (hydra.core.lib.lists.cons_ (actDecl_no (ctx_act cx)) (hydra.core.lib.lists.cons_ "_" (hydra.core.lib.lists.cons_ (hydra.core.lib.literals.printInt32 k) []))))) (refName r) = true).
      { rewrite eqStr_spec. rewrite Hn. unfold input_const. apply String.eqb_eq. unfold hydra.core.lib.strings.concat. simpl. rewrite ?append_nil_r, ?append_assoc_s. reflexivity. }
      rewrite Ec. unfold optional_at in Eo. unfold hydra.core.lib.math.sub. exact Eo.
    - apply indices_spec. unfold InCount in Hcnt. unfold hydra.core.lib.lists.length. split; [exact Hk1|]. rewrite Hcnt in Hk2. lia. }
  assert (Ht : existsb (fun x : bool => x) [true] = true) by reflexivity. rewrite existsb_exists in *.
  match goal with Hs : existsb _ ?L = false |- _ => rewrite (proj2 (existsb_exists (fun x : bool => x) L)) in Hs by (exists true; split; [exact Hin|reflexivity]); discriminate Hs end.
Qed.

Lemma refuses_of_contract' : forall cx n i, contractRefuses cx = false -> inputOf cx n = Some i ->
  exists k, 1 <= k /\ (Z.to_nat (k - 1) < List.length (ctx_inputs cx))%nat /\ n = input_const cx k /\ refuses_input_m cx (optional_at cx k) n i = false.
Proof.
  intros cx n i Hc Hi. destruct (inputOf_spec cx n i Hi) as [k [Hk [Hl [Hn Hnth]]]].
  rewrite contractRefuses_eq in Hc. unfold contract_refuses_m in Hc. pose proof (any_from_nth _ _ _ Hc _ _ Hnth) as H. cbv beta in H.
  replace (1 + Z.of_nat (Z.to_nat (k - 1))) with k in H by lia. exists k. split; [exact Hk|]. split; [exact Hl|]. split; [exact Hn|]. rewrite Hn. exact H.
Qed.

Lemma blank_input_named' : forall cx n i, contractRefuses cx = false -> inputOf cx n = Some i -> isBlankOp cx (operandOfInput (Some i)) = true ->
  exists k, 1 <= k /\ (Z.to_nat (k - 1) < List.length (ctx_inputs cx))%nat /\ n = input_const cx k /\ (optional_at cx k = false -> answer_named cx n true = true).
Proof.
  intros cx n i Hc Hi Hb. destruct (refuses_of_contract' cx n i Hc Hi) as [k [H1 [H2 [Hk Hr]]]]. exists k. split; [exact H1|]. split; [exact H2|]. split; [exact Hk|]. intros Ho.
  rewrite Ho in Hr. destruct i as [t|u|u]; simpl in Hr.
  - apply orb_false_iff in Hr. destruct Hr as [_ Hr]. simpl in Hb. rewrite Hb in Hr. simpl in Hr. apply negb_false_iff in Hr. exact Hr.
  - discriminate Hb.
  - apply negb_false_iff in Hr. exact Hr.
Qed.

Lemma fires : forall cx n, WfRefusals cx -> refusalOf cx = None -> isBlankOp cx (operandOfInput (inputOf cx n)) = true -> answer_named cx n true = true -> False.
Proof.
  intros cx n Hwf Hn Hb H. unfold answer_named in H. apply existsb_exists in H. destruct H as [c [Hcc Hex]]. apply existsb_exists in Hex. destruct Hex as [m [Hm Hmn]].
  exact (blank_named_fires cx n c m Hwf Hn Hb Hcc Hm Hmn).
Qed.

Lemma blankShut_spec : forall act infos n, blankShut act infos n = true ->
  exists q m, In q infos /\ rInfo_action q = act /\ rInfo_kind q = "refuse" /\ In m (rInfo_cmps q) /\ cmpSays m n true = true.
Proof.
  intros act infos n H. unfold blankShut in H. unfold hydra.core.lib.lists.bind in H.
  change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H. rewrite any_b_existsb in H.
  apply existsb_exists in H. destruct H as [b [Hb Ht]]. subst b. apply in_flat_map in Hb. destruct Hb as [q [Hq Hb]]. unfold hydra.core.lib.lists.filter in Hq. apply filter_In in Hq. destruct Hq as [Hq Hf].
  unfold hydra.core.lib.lists.map in Hb. apply in_map_iff in Hb. destruct Hb as [m [Hm Hmq]]. exists q, m. unfold hydra.core.lib.logic.and in Hf. apply andb_prop in Hf. destruct Hf as [Hf1 Hf2].
  rewrite eqStr_spec in Hf1, Hf2. apply String.eqb_eq in Hf1. apply String.eqb_eq in Hf2. repeat split; try assumption.
Qed.

Lemma shutOut_spec : forall act infos g, shutOut act infos g = true -> rInfo_vname g <> "" /\
  exists q m, In q infos /\ rInfo_action q = act /\ rInfo_kind q = "refuse" /\ In m (rInfo_cmps q) /\ cmpSays m (rInfo_vname g) true = true.
Proof.
  intros act infos g H. unfold shutOut in H. unfold hydra.core.lib.logic.and, hydra.core.lib.logic.not in H. apply andb_prop in H. destruct H as [H1 H2].
  split.
  - intros E. rewrite E in H1. simpl in H1. discriminate H1.
  - exact (blankShut_spec _ _ _ H2).
Qed.

Lemma bound_not_blank : forall cx b, isBlankOp cx (operandOf cx (Val_VBound b)) = false.
Proof.
  intros cx b. cbn. unfold hydra.core.lib.optionals.match_.
  repeat match goal with |- context [match ?x with Some _ => _ | None => _ end] => destruct x eqn:? end; reflexivity.
Qed.

Ltac bad := exfalso; match goal with Hn : ?n <> "", Hg : _ = ?n |- _ => apply Hn; symmetry; exact Hg end.
Lemma guard_blank : forall cx k n, condGuard k = n -> n <> "" -> cndHolds cx k = true -> isBlankOp cx (operandOfInput (inputOf cx n)) = false.
Proof.
  intros cx k n Hg Hn Hc. destruct k as [u|c]; cbn in Hg; [bad|].
  destruct c as [q|y|y]; cbn in Hg; try bad.
  destruct q as [m|y|y|u]; cbn in Hg; try bad.
  destruct m as [c|u]; cbn in Hg; try bad.
  destruct (cmpOfArgs_op c) eqn:Eo; destruct (cmpOfArgs_val2 c) eqn:E2; cbn in Hg; try bad.
  destruct (cmpOfArgs_val c) eqn:Ev; cbn in Hg; try bad.
  subst n. unfold cndHolds in Hc. cbn in Hc. unfold cmpHolds in Hc. rewrite Ev, Eo, E2 in Hc. cbn in Hc.
  unfold hydra.core.lib.logic.not in Hc. apply negb_true_iff in Hc. exact Hc.
Qed.

Lemma repl_keeps_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> refusalOf cx = None -> ReplKeeps cx.
Proof.
  intros sp h st c cx Hc Hr Hn r f Hcar o Hin Ho. subst o.
  destruct (pairs_src_op cx r f None Hin) as [x [v [Hru [Ha [He [Hcd Hop]]]]]].
  assert (Eb : isBlankOp cx (operandOf cx v) = true).
  { unfold pair_op in Hop. destruct (operandSet cx (operandOf cx v)) as [t|]; [discriminate|]. destruct (isBlankOp cx (operandOf cx v)) eqn:E; [reflexivity|discriminate]. }
  pose proof (ca_of_check sp h st c cx Hc Hr) as CA.
  destruct (read_call_facts sp h st c cx Hr) as [Hd [Hru' [Hfind _]]]. pose proof (actOf_ctx cx Hfind) as Hact.
  destruct (wf_of_clear sp h st c cx Hc Hr) as [Hwf _].
  assert (Hcp : carryPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  assert (Hep : effectPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  destruct (ixs_of_rule cx _ Hru) as [n Hn']. destruct (in_act_infos cx (Run_RDo x) n Hn' Ha) as [Hgi [Hga _]].
  destruct (info_replace (ctx_decls cx) n x r f (Src_SVal v) He) as [K [R [F _]]].
  destruct (info_replace_nothing (ctx_decls cx) n x r f v He) as [Nn [Nv Ng]].
  assert (Hcb : carriedBy (ctx_rules cx) (rInfo_rec (runInfo (ctx_decls cx) n (Run_RDo x))) (rInfo_fld (runInfo (ctx_decls cx) n (Run_RDo x))) = true) by (rewrite R, F; apply carried_by; exact Hcar).
  assert (Hinv : In "invalid-request" (actDecl_refuses (ctx_act cx))) by exact (replace_lists_invalid _ _ _ _ _ _ Hact Hep Hgi Hga K).
  pose proof (contract_false_of cx Hinv Hn) as Hctr.
  assert (Hcnt : InCount cx) by exact (incount_of sp h st c cx Hr).
  assert (Hx : rDoArgs_a x = actDecl_name (ctx_act cx)) by exact (on_action_eq cx _ Ha).
  rewrite Hx in Nn.
  assert (Hmain : srcNothing (ctx_decls cx) (actDecl_name (ctx_act cx)) (Src_SVal v) = false \/ shutOut (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) (runInfo (ctx_decls cx) n (Run_RDo x)) = true \/ (srcName (Src_SVal v) <> "" /\ condGuard (rDoArgs_cnd x) = srcName (Src_SVal v))).
  { destruct (repl_check _ _ _ _ _ _ Hact Hcp Hgi Hga K Hcb) as [N|[S|[G1 G2]]]; [left; rewrite <- Nn; exact N|right; left; exact S|right; right; rewrite Nv in G1, G2; rewrite Ng in G2; split; assumption]. }
  destruct v as [ref|vs|u|b|u].
  - assert (Eb0 : isBlankOp cx (operandOfInput (inputOf cx (refName ref))) = true) by exact Eb.
    destruct (inputOf cx (refName ref)) as [i|] eqn:Ei; [|simpl in Eb0; discriminate].
    assert (Eb' : isBlankOp cx (operandOfInput (Some i)) = true) by exact Eb0. rewrite <- Ei in Eb0.
    destruct (blank_input_named' cx (refName ref) i Hctr Ei Eb') as [k [K1 [K2 [Kn Kimp]]]].
    assert (Hf : answer_named cx (refName ref) true = true).
    { destruct Hmain as [N|[S|[G1 G2]]].
      - apply Kimp. exact (srcNothing_optional cx ref k Hact Hcnt N K1 K2 Kn).
      - destruct (shutOut_spec _ _ _ S) as [_ [q [m [Hq [Hqa [Hqk [Hqm Hs]]]]]]]. rewrite Nv in Hs. simpl in Hs.
        exact (refuse_info_named cx q m (refName ref) true Hq (eq_trans Hqa eq_refl) Hqk Hqm Hs).
      - exfalso. simpl in G1, G2. pose proof (guard_blank cx (rDoArgs_cnd x) (refName ref) G2 G1 Hcd) as Hgb. rewrite Hgb in Eb0. discriminate Eb0. }
    exact (fires cx (refName ref) Hwf Hn Eb0 Hf).
  - destruct Hmain as [N|[S|[G1 G2]]]; [simpl in N; discriminate N| |simpl in G1; exfalso; apply G1; reflexivity]. destruct (shutOut_spec _ _ _ S) as [Hv _]. rewrite Nv in Hv. simpl in Hv. apply Hv. reflexivity.
  - destruct Hmain as [N|[S|[G1 G2]]]; [simpl in N; discriminate N| |simpl in G1; exfalso; apply G1; reflexivity]. destruct (shutOut_spec _ _ _ S) as [Hv _]. rewrite Nv in Hv. simpl in Hv. apply Hv. reflexivity.
  - rewrite (bound_not_blank cx b) in Eb. discriminate.
  - rewrite (vlat_not_blank cx u) in Eb. discriminate.
Qed.

(* ------------------------------------------------------------------------------------------------ carry-broken, the give side: each field its kind is said to carry is in the record a give puts *)
(* a refusal of the action names an answer for this input blank: the call's own list of refusals names it *)
Lemma blankShut_answer_named : forall cx n, blankShut (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) n = true -> answer_named cx n true = true.
Proof.
  intros cx n H. destruct (blankShut_spec _ _ _ H) as [q [m [Hq [Ha [Hk [Hm Hs]]]]]]. exact (refuse_info_named cx q m n true Hq Ha Hk Hm Hs).
Qed.

(* the check's refGiven: the constant names the k-th input of the action, and the signature does not mark it optional or a refusal names its blank *)
Lemma refGiven_spec : forall cx act infos n, refGiven (ctx_act cx) act infos n = true ->
  exists k, 1 <= k /\ (Z.to_nat (k - 1) < List.length (actDecl_ins (ctx_act cx)))%nat /\ n = input_const cx k /\ (optional_at cx k = false \/ blankShut act infos n = true).
Proof.
  intros cx act infos n H. unfold refGiven in H. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in H.
  unfold hydra.core.lib.lists.map in H. rewrite any_b_map in H. apply existsb_exists in H. destruct H as [k [Hk Hb]].
  apply indices_spec in Hk. unfold hydra.core.lib.lists.length in Hk.
  unfold hydra.core.lib.logic.and in Hb. apply andb_prop in Hb. destruct Hb as [H1 H2]. rewrite eqStr_spec in H1. apply String.eqb_eq in H1.
  exists k. split; [lia|]. split; [lia|]. split.
  - rewrite <- H1. apply input_const_concat.
  - unfold hydra.core.lib.logic.or, hydra.core.lib.logic.not in H2. apply orb_true_iff in H2. destruct H2 as [H2|H2].
    + left. unfold optional_at. unfold hydra.core.lib.optionals.match_ in H2. unfold hydra.core.lib.math.sub in H2.
      destruct (hydra.core.lib.lists.at_ (k - 1) (actDecl_opts (ctx_act cx))) as [o|]; [|reflexivity]. apply negb_true_iff in H2. exact H2.
    + right. exact H2.
Qed.

Lemma inputGives_spec : forall cx act infos w, inputGives (ctx_act cx) act infos w = true ->
  exists k, 1 <= k /\ (Z.to_nat (k - 1) < List.length (actDecl_ins (ctx_act cx)))%nat /\ inputByWords cx w = hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) /\
    (optional_at cx k = false \/ blankShut act infos (input_const cx k) = true).
Proof.
  intros cx act infos w H. unfold inputGives in H. unfold hydra.core.lib.optionals.match_ in H.
  destruct (hydra.core.lib.lists.find _ _) as [k|] eqn:Ef; [|discriminate H].
  exists k. assert (Ef' := Ef). rewrite lists_find in Ef'. apply find_some in Ef'. destruct Ef' as [Hk _]. apply indices_spec in Hk. unfold hydra.core.lib.lists.length in Hk.
  split; [lia|]. split; [lia|]. split.
  - unfold inputByWords, hydra.core.lib.optionals.match_. cbv beta. rewrite Ef. unfold hydra.core.lib.math.sub. reflexivity.
  - unfold hydra.core.lib.logic.or, hydra.core.lib.logic.not in H. apply orb_true_iff in H. rewrite input_const_concat in H. destruct H as [H|H].
    + left. unfold optional_at. unfold hydra.core.lib.math.sub in H.
      destruct (hydra.core.lib.lists.at_ (k - 1) (actDecl_opts (ctx_act cx))) as [o|]; [|reflexivity]. apply negb_true_iff in H. exact H.
    + right. exact H.
Qed.

Lemma input_at_some : forall cx k, InCount cx -> 1 <= k -> (Z.to_nat (k - 1) < List.length (actDecl_ins (ctx_act cx)))%nat -> exists i, hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) = Some i.
Proof.
  intros cx k Hc H1 H2. rewrite at_nth by lia. destruct (nth_error (ctx_inputs cx) (Z.to_nat (k - 1))) as [i|] eqn:E; [exists i; reflexivity|].
  exfalso. apply nth_error_None in E. unfold InCount in Hc. lia.
Qed.

(* the k-th input of a call no refusal of its action stops, that no refusal of the action names blank or the signature does not mark optional, is a text and is not blank *)
Lemma input_text_of : forall cx k i, WfRefusals cx -> refusalOf cx = None -> contractRefuses cx = false ->
  hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) = Some i ->
  (optional_at cx k = false \/ answer_named cx (input_const cx k) true = true) ->
  exists t, i = Input_Text t /\ host_isBlank (ctx_host cx) t = false.
Proof.
  intros cx k i Hwf Hn Hc Hat Hopt. pose proof (inputOf_const cx k i Hat) as Hin.
  destruct (refuses_of_contract' cx (input_const cx k) i Hc Hin) as [k' [_ [_ [Hk' Hr]]]].
  assert (Ek : k = k') by exact (input_const_inj cx k k' (proj2 (String.eqb_eq _ _) Hk')). subst k'.
  destruct i as [t|u|u].
  - exists t. split; [reflexivity|]. destruct (host_isBlank (ctx_host cx) t) eqn:Eb; [exfalso|reflexivity].
    assert (Hna : answer_named cx (input_const cx k) true = true).
    { destruct Hopt as [Ho|Ho]; [|exact Ho]. unfold refuses_input_m in Hr. apply orb_false_iff in Hr. destruct Hr as [_ Hr3]. rewrite Eb, Ho in Hr3. simpl in Hr3. apply negb_false_iff in Hr3. exact Hr3. }
    refine (fires cx (input_const cx k) Hwf Hn _ Hna). rewrite Hin. unfold isBlankOp. simpl. exact Eb.
  - simpl in Hr. discriminate Hr.
  - exfalso. assert (Hna : answer_named cx (input_const cx k) true = true).
    { destruct Hopt as [Ho|Ho]; [|exact Ho]. simpl in Hr. rewrite Ho in Hr. simpl in Hr. apply negb_false_iff in Hr. exact Hr. }
    refine (fires cx (input_const cx k) Hwf Hn _ Hna). rewrite Hin. reflexivity.
Qed.

Lemma kept_text_some : forall cx g t, inputByWords cx (fldDecl_words g) = Some (Input_Text t) -> host_isBlank (ctx_host cx) t = false -> kept_text cx g = Some t.
Proof. intros cx g t H Hb. unfold kept_text. rewrite H, Hb. rewrite andb_false_r. reflexivity. Qed.

(* no rule of the action gives this field a value: the check's list of the rules that do is empty *)
Lemma givesOf_nil_names : forall cx r f, givesOf (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) r f = [] -> names_field cx r f = false.
Proof.
  intros cx r f H. destruct (names_field cx r f) eqn:E; [|reflexivity]. exfalso. pose proof (names_field_info cx r f E) as Hx.
  apply existsb_exists in Hx. destruct Hx as [v [Hv Hp]].
  assert (Hin : In v (givesOf (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) r f)).
  { unfold givesOf, hydra.core.lib.lists.filter. apply filter_In. split; [exact Hv|]. exact Hp. }
  rewrite H in Hin. destruct Hin.
Qed.

(* a condition holds where another's literals are each one of its own true literals, and its own are in the form the check decides *)
Lemma holds_from_lits : forall cx ds n1 n2 u1 u2 k1 k2, run_srcs ds u1 = cndSrcs k1 -> run_srcs ds u2 = cndSrcs k2 -> cndHolds cx k1 = true -> cndCanon k2 = true ->
  holdsIn (rInfo_lits (runInfo ds n1 u1)) (rInfo_lits (runInfo ds n2 u2)) = true -> cndHolds cx k2 = true.
Proof.
  intros cx ds n1 n2 u1 u2 k1 k2 E1 E2 H1 Hc Hh. apply (cnd_holds_of_srcs cx k2 Hc). intros s Hs.
  rewrite !info_lits in Hh. rewrite E1, E2 in Hh.
  pose proof (proj1 (holdsIn_spec _ _) Hh (src_lit s) (in_map _ _ _ Hs)) as Hi.
  destruct (proj1 (inCase_spec _ _) Hi) as [x [Hx [Ea Ep]]]. apply in_map_iff in Hx. destruct Hx as [sg [Esg Hsg]]. subst x.
  rewrite (src_same cx s sg (eq_sym Ea) (eq_sym Ep)). exact (cndHolds_srcs cx k1 H1 sg Hsg).
Qed.

(* a rule of the check's list of gives of a value, read back as the rule it is *)
Lemma giveval_inv : forall ds n xv, rInfo_kind (runInfo ds n (Run_RDo xv)) = "giveval" ->
  exists r f val, rDoArgs_eff xv = Eff_ESet (Build_ESetArgs (Verb_VGive tt) r f (Src_SVal val)) /\ rInfo_rec (runInfo ds n (Run_RDo xv)) = r /\ rInfo_fld (runInfo ds n (Run_RDo xv)) = f /\
    rInfo_vname (runInfo ds n (Run_RDo xv)) = srcName (Src_SVal val) /\ rInfo_canon (runInfo ds n (Run_RDo xv)) = cndCanon (rDoArgs_cnd xv) /\
    run_srcs ds (Run_RDo xv) = cndSrcs (rDoArgs_cnd xv).
Proof.
  intros ds n xv H. unfold runInfo in H. destruct (rDoArgs_eff xv) as [w|p|y|r0|w] eqn:Ee; simpl in H; try discriminate.
  destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in H; try discriminate. destruct vb. exists r0, f0, sr.
  repeat split; try reflexivity; try (unfold runInfo; rewrite Ee; reflexivity).
  unfold run_srcs. rewrite Ee. simpl. rewrite app_nil_r. reflexivity.
Qed.

Lemma srcName_ref : forall val, srcName (Src_SVal val) <> "" -> exists ref, val = Val_VRef ref /\ srcName (Src_SVal val) = refName ref.
Proof. intros val H. destruct val; try (exfalso; apply H; reflexivity). eexists. split; reflexivity. Qed.

Lemma operandSet_ref : forall cx ref k i t, refName ref = input_const cx k -> hydra.core.lib.lists.at_ (k - 1) (ctx_inputs cx) = Some i -> i = Input_Text t -> host_isBlank (ctx_host cx) t = false ->
  operandSet cx (operandOf cx (Val_VRef ref)) = Some t.
Proof.
  intros cx ref k i t Hn Hat Hi Hb. subst i. pose proof (inputOf_const cx k _ Hat) as Hin. cbn. unfold refOperand. rewrite Hn, Hin. simpl. rewrite Hb. reflexivity.
Qed.

Lemma put_fold_has : forall ps r cs f t, In (f, t) ps -> exists v, cellOf (Build_Stored r (List.fold_left put_cell ps cs)) f = Some v.
Proof.
  induction ps as [|p ps IH]; intros r cs f t H; [destruct H|]. simpl. destruct H as [E|H].
  - subst p. assert (Hp : cellOf (Build_Stored r (put_cell cs (f, t))) f = Some t) by (rewrite cell_put_cell; simpl; rewrite eqb_reflx_str; reflexivity).
    exact (cell_fold_put_exists r ps _ f t Hp).
  - exact (IH r (put_cell cs p) f t H).
Qed.

(* carry-broken: a give whose condition holds puts a record with each field its kind is said to carry *)
Lemma gives_carry_of_check : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> refusalOf cx = None -> GivesCarry cx.
Proof.
  intros sp h st c cx Hc Hr Hn x r fld f Hin Hg Ha Hcd [dr Hd] [b [Hb [Hbr [y [Hy Hf]]]]] s Hp.
  pose proof (ca_of_check sp h st c cx Hc Hr) as CA.
  destruct (read_call_facts sp h st c cx Hr) as [Hd0 [Hru [Hfind _]]]. pose proof (actOf_ctx cx Hfind) as Hact.
  destruct (wf_of_clear sp h st c cx Hc Hr) as [Hwf _].
  assert (Hcnt : InCount cx) by exact (incount_of sp h st c cx Hr).
  assert (Hcp : carryPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  assert (Hep : effectPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (ctx_rules cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = []).
  { eapply nil_sub; [exact CA|]. intros z Hz. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto. }
  destruct (ixs_of_rule cx _ Hin) as [n Hn']. destruct (in_act_infos cx (Run_RDo x) n Hn' Ha) as [Hgi [Hga _]].
  destruct (info_give (ctx_decls cx) n x r fld Hg) as [G1 [G2 G3]].
  pose proof (carry_check _ _ _ _ _ _ b y Hact Hcp Hgi Hga G1 Hb (eq_trans Hbr (eq_sym G2)) Hy) as Hcc. rewrite Hf in Hcc.
  assert (Hctr : contractRefuses cx = false).
  { apply contract_false_of; [|exact Hn]. exact (give_lists_invalid _ _ _ _ _ _ Hact Hep Hgi Hga G1). }
  assert (Eg : rDoArgs_eff x = Eff_ESet (Build_ESetArgs (Verb_VGive tt) r fld (Src_SHost tt))) by exact (sets_allocated_eff _ _ _ Hg).
  unfold put_of_give in Hp. inversion Hp. subst s. simpl. rewrite <- new_record_eq. unfold new_record_m. rewrite Hd.
  set (g := runInfo (ctx_decls cx) n (Run_RDo x)) in *.
  unfold fieldGiven in Hcc. unfold hydra.core.lib.logic.or in Hcc.
  destruct (eqStr f (rInfo_fld g)) eqn:Ek; simpl in Hcc.
  - rewrite eqStr_spec in Ek. apply String.eqb_eq in Ek. rewrite G3 in Ek. rewrite Ek.
    destruct (cellOf_of_cell (Build_Stored r (Build_Cell fld (ctx_allocated cx) :: recorded cx r fld (recDecl_fields dr))) fld (Build_Cell fld (ctx_allocated cx))) as [v0 Hv0]; [left; reflexivity|reflexivity|].
    exact (cell_fold_put_exists r _ _ fld v0 Hv0).
  - rewrite eqStr_spec in Ek. rewrite G3 in Ek. apply String.eqb_neq in Ek.
    unfold hydra.core.lib.logic.ifElse in Hcc. rewrite G2 in Hcc.
    destruct (eqZ (hydra.core.lib.lists.length (givesOf (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) r f)) 0) eqn:Ez.
    + (* no rule of the action gives the field a value: the record keeps the input of its name *)
      rewrite eqZ_spec in Ez. apply Z.eqb_eq in Ez. unfold hydra.core.lib.lists.length in Ez.
      assert (Hg0 : givesOf (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) r f = []).
      { destruct (givesOf (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) r f) as [|q qs]; [reflexivity|simpl in Ez; lia]. }
      pose proof (givesOf_nil_names cx r f Hg0) as Hnm.
      unfold hydra.core.lib.optionals.match_ in Hcc. destruct (fldWords (ctx_decls cx) r f) as [w|] eqn:Ew; [|discriminate Hcc].
      rewrite fldWords_eq in Ew.
      destruct (inputGives_spec cx _ _ w Hcc) as [k [K1 [K2 [Kw Kopt]]]].
      destruct (input_at_some cx k Hcnt K1 K2) as [i Hat].
      assert (Hopt' : optional_at cx k = false \/ answer_named cx (input_const cx k) true = true).
      { destruct Kopt as [Ko|Ko]; [left; exact Ko|right; exact (blankShut_answer_named cx _ Ko)]. }
      destruct (input_text_of cx k i Hwf Hn Hctr Hat Hopt') as [t [Hi Hbl]].
      destruct (fieldWords_in cx r f w Ew) as [d' [gd [Hd' [Hgi' [Hgn Hgw]]]]]. rewrite Hd in Hd'. inversion Hd'. subst d'.
      assert (Hiw : inputByWords cx (fldDecl_words gd) = Some (Input_Text t)) by (rewrite Hgw, Kw, Hat, Hi; reflexivity).
      pose proof (kept_text_some cx gd t Hiw Hbl) as Hk.
      destruct (recorded_has cx r fld (recDecl_fields dr) gd t Hgi' (fun E => Ek (eq_trans (eq_sym Hgn) E)) (eq_ind f (fun q => names_field cx r q = false) Hnm _ (eq_sym Hgn)) Hk) as [c0 [Hcin Hcn]].
      destruct (cellOf_of_cell (Build_Stored r (Build_Cell fld (ctx_allocated cx) :: recorded cx r fld (recDecl_fields dr))) f c0) as [v0 Hv0]; [right; exact Hcin|rewrite Hcn; exact Hgn|].
      exact (cell_fold_put_exists r _ _ f v0 Hv0).
    + (* a rule of the action gives the field a value wherever the record is made, and the value is a text the call carries *)
      change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false) with any_b in Hcc. unfold hydra.core.lib.lists.map in Hcc. rewrite any_b_map in Hcc.
      apply existsb_exists in Hcc. destruct Hcc as [v [Hv Hal]].
      unfold givesOf, hydra.core.lib.lists.filter in Hv. apply filter_In in Hv. destruct Hv as [Hvi Hvp].
      unfold hydra.core.lib.logic.and in Hvp. apply andb_prop in Hvp. destruct Hvp as [Hv1 Hv2]. apply andb_prop in Hv1. destruct Hv1 as [Hva Hvk]. apply andb_prop in Hv2. destruct Hv2 as [Hvr Hvf].
      rewrite eqStr_spec in Hva, Hvk, Hvr, Hvf. apply String.eqb_eq in Hva. apply String.eqb_eq in Hvk. apply String.eqb_eq in Hvr. apply String.eqb_eq in Hvf.
      destruct (infos_inv _ _ _ Hvi) as [n2 [u [Hn2 Ev]]]. destruct u as [xv]. subst v.
      pose proof (ixs_snd _ _ _ Hn2) as Hruv. simpl in Hruv.
      destruct (giveval_inv _ _ _ Hvk) as [r2 [f2 [val [Eeff [Er2 [Ef2 [Evn [Ecan Esrcs]]]]]]]].
      unfold hydra.core.lib.logic.and in Hal. apply andb_prop in Hal. destruct Hal as [Hal1 Hal2]. apply andb_prop in Hal1. destruct Hal1 as [Hcanon Hhold]. apply andb_prop in Hal2. destruct Hal2 as [Hvn Hrg].
      pose proof (info_act (ctx_decls cx) n2 (Run_RDo xv)) as Ia. unfold run_act in Ia. rewrite Ia in Hva.
      assert (Hxa : on_action cx (rDoArgs_a xv) = true) by (unfold on_action; apply String.eqb_eq; exact Hva).
      assert (Esrcg : run_srcs (ctx_decls cx) (Run_RDo x) = cndSrcs (rDoArgs_cnd x)) by (unfold run_srcs; rewrite Eg; simpl; rewrite app_nil_r; reflexivity).
      rewrite Ecan in Hcanon.
      assert (Hcv : cndHolds cx (rDoArgs_cnd xv) = true) by exact (holds_from_lits cx (ctx_decls cx) n n2 (Run_RDo x) (Run_RDo xv) _ _ Esrcg Esrcs Hcd Hcanon Hhold).
      unfold hydra.core.lib.logic.not in Hvn. apply negb_true_iff in Hvn. rewrite eqStr_spec in Hvn. apply String.eqb_neq in Hvn. rewrite Evn in Hvn.
      destruct (srcName_ref val Hvn) as [ref [Hval Hsn]]. rewrite Evn, Hsn in Hrg.
      destruct (refGiven_spec cx _ _ _ Hrg) as [k [K1 [K2 [Kn Kopt]]]].
      destruct (input_at_some cx k Hcnt K1 K2) as [i Hat].
      assert (Hopt' : optional_at cx k = false \/ answer_named cx (input_const cx k) true = true).
      { destruct Kopt as [Ko|Ko]; [left; exact Ko|right; rewrite Kn in Ko; exact (blankShut_answer_named cx _ Ko)]. }
      destruct (input_text_of cx k i Hwf Hn Hctr Hat Hopt') as [t [Hi Hbl]].
      assert (Hop : operandSet cx (operandOf cx (Val_VRef ref)) = Some t) by exact (operandSet_ref cx ref k i t Kn Hat Hi Hbl).
      assert (Hr2 : r2 = r) by (rewrite <- Er2; exact Hvr).
      assert (Hf2 : f2 = f) by (rewrite <- Ef2; exact Hvf).
      assert (Hmem : In (f, t) (given_m cx r)).
      { rewrite given_m_flat. apply in_flat_map. exists (Rule_PRun (Run_RDo xv)). split; [exact Hruv|].
        unfold gpair_rule. rewrite Hxa, Hcv. simpl. rewrite Eeff. simpl. unfold gpair_set. simpl. rewrite Hr2, Hf2, Hval, Hop. rewrite eqb_reflx_str. simpl. left. reflexivity. }
      exact (put_fold_has _ r _ f t Hmem).
Qed.


Theorem answered_or_refused : forall sp h st c cx, ActClear sp (ctx_act cx) -> read_call sp h st c = Some cx -> Stores sp st ->
  (exists w, run_cx cx = Outcome_Refused w) \/ (exists ans, run_cx cx = Outcome_Answered (Build_Answered ans (writesOf cx))).
Proof.
  intros sp h st c cx Hc Hr Hs. unfold run_cx. destruct (refusalOf cx) as [w|] eqn:Ef; [left; exists w; reflexivity|]. right.
  destruct (wf_of_clear sp h st c cx Hc Hr) as [_ [Hw [_ [Hcov _]]]].
  assert (Hcar : Carrying cx).
  { intros s f Hin Hcf. destruct (read_call_facts sp h st c cx Hr) as [_ [Hru _]]. rewrite (read_call_store sp h st c cx Hr) in Hin. apply (Hs s f Hin).
    destruct Hcf as [x [Hx [Hxr Hy]]]. rewrite Hru in Hx. apply urules_chk in Hx. exists x. auto. }
  destruct (answered_of_readable cx Hw Hcov Hcar (gives_carry_of_check sp h st c cx Hc Hr Ef) (repl_keeps_of_check sp h st c cx Hc Hr Ef) (incount_of sp h st c cx Hr)
              (readable_of_check sp h st c cx Hc Hr) Ef) as [ans Ha].
  rewrite Ha. exists ans. reflexivity.
Qed.

Print Assumptions answered_or_refused.
