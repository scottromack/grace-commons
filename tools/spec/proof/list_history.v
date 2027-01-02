Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
(* list_history.v: what is proved of List's histories holds of every build that keeps its rules (unit `spec-first: what is proved of List's histories
   holds of every build that keeps its rules`; before it, unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 6).
   The model: a history is the store and the log of commits, one answered call after another (`Hist`). A step is ANY outcome that keeps every rule of List on
   that call (`meaning.kept`, in the contract's words), on the store the history has left; the interpreter's outcome is one such, by the first theorem.
   What a call commits is what it leaves of each record, once (`commit_writes`: of the writes of a call that name one record, the last; Database 1 says the
   writes of a call commit together, and plan.md's one form says the last write to a record stands). A call that is refused or unreadable writes nothing and
   leaves both as they were. A build's record may hold its cells in another order, so two records are compared by what a look-up of each field answers
   (`cellOf`, as meaning.v's `stored_same` does). The host's law is one named hypothesis, `identity_4`: the list id the host allocates for a Make is the key of
   no commit already in the log (Identity 4; Execution Contract Logic confinement 16). Identity 2 is the shape of `Call` (one allocated id to a call), so it needs
   no hypothesis. Nothing else is assumed of the host or of the build. What a kept call commits is found from the second theorem (it is the interpreter's outcome
   by the rules) and List's rules computed (`shape_of_interpret`).
   Since unit `spec-first: what a call leaves keeps every record whole, for every spec the check passes`, `commit_writes` is stores_kept.v's `commit_writes_sp` at List, a
   history `Hist` is a case of stores_kept.v's `HistS` (`hist_is_hists`), and State 1 (`list_state_1`) is that file's `stores_kept` and `kinds_kept` of List.
   Since unit `spec-first: what a rule over a history says is read from its tree, List's ten first`, what List's ten rules over a history say is history_meaning.v's
   `mean_hist`, read from their trees for every spec, and List's `Hist` is a case of its `HistL` (`hist_histl`, `histl_hist`); `list_hist_rules` there proves the ten. The
   theorems below are its lemmas: those that say no more than a clause of it (the store's two statements and Invariant 2.1) are gone, and git keeps them. *)
From Stdlib Require Import micromega.Lia.
Require Import grace.spec_tree grace.spec_interp grace.spec_data meaning_i reading writes answers theorems.
Require meaning bridge the_two_theorems lits.
Require Import wf_link writes_link stores_kept answered_total judge_new.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.
Definition lst : Spec := grace.spec_data.List.
Definition rules := spec_rules lst.

(* List marks no input optional (the mark is kept in each action's declaration, and none of List's four has one): a fact of List's, said here, and no spec's *)
Lemma list_no_optional : forall a, In a (decls_acts (declsOf lst)) -> forall o, In o (actDecl_opts a) -> o = false.
Proof.
  intros a Ha o Ho.
  assert (H : forallb (fun a => forallb (fun o => negb o) (actDecl_opts a)) (decls_acts (declsOf lst)) = true) by (vm_compute; reflexivity).
  rewrite forallb_forall in H. specialize (H a Ha). rewrite forallb_forall in H. specialize (H o Ho). apply negb_true_iff in H. exact H.
Qed.

Lemma list_optnone : forall h st c cx, read_call lst h st c = Some cx -> OptNone cx.
Proof.
  intros h st c cx Hr o Ho. destruct (lits.read_call_facts lst h st c cx Hr) as [Hd [Hru [Hf _]]]. apply find_some in Hf. destruct Hf as [Hin _].
  rewrite Hd in Hin. exact (list_no_optional _ Hin o Ho).
Qed.

Definition x_give : RDoArgs := Build_RDoArgs "act_1" (Cnd_CNone tt) (Eff_ESet (Build_ESetArgs (Verb_VGive tt) "rec_1" "fld_1_1" (Src_SHost tt))).
Definition x_take : RDoArgs := Build_RDoArgs "act_3" (Cnd_CNone tt) (Eff_ETakeOut "rec_1").
Definition x_repl : RDoArgs := Build_RDoArgs "act_2"
  (Cnd_CIf (Cond_COne (Prt_PCmp (Cmp_CmpOf (Build_CmpOfArgs (Val_VRef (Ref_RCarried "inp_2_2")) (Op_ONeq tt) (Val_VStored (Build_VStoredArgs "rec_1" "fld_1_2")))))))
  (Eff_ESet (Build_ESetArgs (Verb_VReplace tt) "rec_1" "fld_1_2" (Src_SVal (Val_VRef (Ref_RCarried "inp_2_2"))))).

Definition is_alloc (f : FieldSet) : bool := match fieldSet_becomes f with Becomes_Allocated _ => true | Becomes_Value _ => false end.
Definition is_val (f : FieldSet) : bool := match fieldSet_becomes f with Becomes_Value _ => true | Becomes_Allocated _ => false end.
Definition keep_eff (r : Rule) : bool :=
  match r with
  | Rule_PRun (Run_RDo x) => match rDoArgs_eff x with
                             | Eff_ETakeOut _ => true
                             | e => existsb is_alloc (setsOf e)
                             end
  | _ => false
  end.
Definition keep_repl (r : Rule) : bool :=
  match r with
  | Rule_PRun (Run_RDo x) => existsb is_val (setsOf (rDoArgs_eff x))
  | _ => false
  end.
Lemma eff_rules : List.filter keep_eff rules = [Rule_PRun (Run_RDo x_give); Rule_PRun (Run_RDo x_take)].
Proof. vm_compute. reflexivity. Qed.
Lemma repl_rules : List.filter keep_repl rules = [Rule_PRun (Run_RDo x_repl)].
Proof. vm_compute. reflexivity. Qed.

Lemma give_put_off : forall cx l, existsb is_alloc l = false -> List.flat_map (give_put cx) l = [].
Proof.
  intros cx l H. induction l as [|f l IH]; [reflexivity|]. simpl in H. apply orb_false_iff in H. destruct H as [H1 H2].
  simpl. unfold give_put. unfold is_alloc in H1. destruct (fieldSet_becomes f); [discriminate H1|]. simpl. apply IH, H2.
Qed.
Lemma step_set_off : forall cx l, existsb is_val l = false -> List.flat_map (step_set cx) l = [].
Proof.
  intros cx l H. induction l as [|f l IH]; [reflexivity|]. simpl in H. apply orb_false_iff in H. destruct H as [H1 H2].
  simpl. unfold step_set. unfold is_val in H1. destruct (fieldSet_made f); simpl; [apply IH, H2|]. destruct (fieldSet_becomes f); [|discriminate H1]. simpl. apply IH, H2.
Qed.
Lemma pair_set_off : forall cx r l, existsb is_val l = false -> List.flat_map (pair_set cx r) l = [].
Proof.
  intros cx r l H. induction l as [|f l IH]; [reflexivity|]. simpl in H. apply orb_false_iff in H. destruct H as [H1 H2].
  simpl. unfold pair_set. unfold is_val in H1. destruct (fieldSet_becomes f); [|discriminate H1]. simpl. apply IH, H2.
Qed.

Lemma eff_rule_off : forall cx r, keep_eff r = false -> eff_rule cx r = [].
Proof.
  intros cx [u|u|u|u|u] H; try reflexivity. destruct u as [x]. unfold eff_rule. destruct (on_action cx (rDoArgs_a x)); [|reflexivity]. unfold eff_do.
  destruct (cndHolds cx (rDoArgs_cnd x)); [|reflexivity]. unfold keep_eff in H. revert H. destruct (rDoArgs_eff x) as [w|p|y|r0|w]; intros H; try discriminate H;
  rewrite (give_put_off cx _ H); reflexivity.
Qed.
Lemma step_rule_off : forall cx r, keep_repl r = false -> step_rule cx r = [].
Proof.
  intros cx [u|u|u|u|u] H; try reflexivity. destruct u as [x]. unfold step_rule. destruct (on_action cx (rDoArgs_a x)); [|reflexivity].
  destruct (cndHolds cx (rDoArgs_cnd x)); [|reflexivity]. unfold keep_repl in H. apply step_set_off, H.
Qed.
Lemma pair_rule_off : forall cx r0 r, keep_repl r = false -> pair_rule cx r0 r = [].
Proof.
  intros cx r0 [u|u|u|u|u] H; try reflexivity. destruct u as [x]. unfold pair_rule. unfold keep_repl in H.
  destruct (on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x)); [|reflexivity]. apply pair_set_off, H.
Qed.

Lemma flat_map_filter : forall {A B} (f : A -> list B) (p : A -> bool) l, (forall x, p x = false -> f x = []) -> List.flat_map f l = List.flat_map f (List.filter p l).
Proof.
  intros A B f p l H. induction l as [|x l IH]; simpl; [reflexivity|].
  destruct (p x) eqn:E; simpl; [f_equal; exact IH|]. rewrite (H x E). simpl. exact IH.
Qed.

Lemma eff_flat : forall cx, ctx_rules cx = rules ->
  List.flat_map (eff_rule cx) (ctx_rules cx) =
  ((if on_action cx "act_1" then [put_of_give cx "rec_1" "fld_1_1"] else []) ++ (if on_action cx "act_3" then (match remove_of cx "rec_1" with Some w => [w] | None => [] end) else []))%list.
Proof.
  intros cx Hr. rewrite Hr. rewrite (flat_map_filter (eff_rule cx) keep_eff rules (eff_rule_off cx)).
  rewrite eff_rules. simpl. rewrite app_nil_r. reflexivity.
Qed.

Lemma repl_cond_val : rDoArgs_cnd x_repl = Cnd_CIf (Cond_COne (Prt_PCmp (Cmp_CmpOf (Build_CmpOfArgs (Val_VRef (Ref_RCarried "inp_2_2")) (Op_ONeq tt) (Val_VStored (Build_VStoredArgs "rec_1" "fld_1_2")))))).
Proof. reflexivity. Qed.

(* the rule's own condition: the name the call carries is not the one the stored list has *)
Definition rn_holds (cx : Ctx) (t : string) (s0 : Stored) : Prop :=
  operandOf cx (Val_VRef (Ref_RCarried "inp_2_2")) = Operand_Text t /\ addressed cx "rec_1" = Some s0 /\ cellOf s0 "fld_1_2" <> Some t.

Lemma cond_unfold : forall cx, cndHolds cx (rDoArgs_cnd x_repl) = negb (sameOp cx (operandOf cx (Val_VRef (Ref_RCarried "inp_2_2"))) (operandOf cx (Val_VStored (Build_VStoredArgs "rec_1" "fld_1_2")))).
Proof. intros cx. reflexivity. Qed.

Lemma cond_true : forall cx t s0, operandOf cx (Val_VRef (Ref_RCarried "inp_2_2")) = Operand_Text t -> addressed cx "rec_1" = Some s0 ->
  cndHolds cx (rDoArgs_cnd x_repl) = true -> cellOf s0 "fld_1_2" <> Some t.
Proof.
  intros cx t s0 Ho Ha Hc. rewrite cond_unfold in Hc. rewrite Ho in Hc. cbn [operandOf] in Hc.
  cbn [vStoredArgs_r vStoredArgs_fld] in Hc. rewrite Ha in Hc. unfold hydra.core.lib.optionals.match_ in Hc.
  destruct (cellOf s0 "fld_1_2") as [n|] eqn:Ec; [|discriminate]. intros H. inversion H. subst n.
  unfold sameOp in Hc. simpl in Hc. rewrite eqStr_spec, eqb_reflx_str in Hc. discriminate.
Qed.

Lemma replSteps_lst : forall cx, ctx_rules cx = rules -> replSteps cx = step_rule cx (Rule_PRun (Run_RDo x_repl)).
Proof.
  intros cx Hr. rewrite replSteps_flat, Hr. rewrite (flat_map_filter (step_rule cx) keep_repl rules (step_rule_off cx)).
  rewrite repl_rules. simpl. apply app_nil_r.
Qed.

Lemma replRecs_nil : forall cx, replSteps cx = [] -> replRecs cx = [].
Proof. intros cx H. unfold replRecs. rewrite H. reflexivity. Qed.
Lemma replRecs_one : forall cx p, replSteps cx = [p] -> replRecs cx = [repl_rec p].
Proof. intros cx p H. unfold replRecs. rewrite H. reflexivity. Qed.

Lemma sets_x_repl : setsOf (rDoArgs_eff x_repl) = [Build_FieldSet "rec_1" "fld_1_2" false (Becomes_Value (Val_VRef (Ref_RCarried "inp_2_2")))].
Proof. reflexivity. Qed.

Lemma operandSet_text : forall cx o t, operandSet cx o = Some t -> o = Operand_Text t.
Proof. intros cx [t0|u|n|u2|k] t H; simpl in H; try discriminate. destruct (host_isBlank (ctx_host cx) t0); inversion H. reflexivity. Qed.

Lemma step_x_repl : forall cx, step_rule cx (Rule_PRun (Run_RDo x_repl)) =
  if on_action cx "act_2" then if cndHolds cx (rDoArgs_cnd x_repl) then
    match operandSet cx (operandOf cx (Val_VRef (Ref_RCarried "inp_2_2"))) with
    | Some t => match addressed cx "rec_1" with Some _ => [Build_Repl "rec_1" "fld_1_2" (Some t)] | None => [] end
    | None => if isBlankOp cx (operandOf cx (Val_VRef (Ref_RCarried "inp_2_2"))) then match addressed cx "rec_1" with Some _ => [Build_Repl "rec_1" "fld_1_2" None] | None => [] end else [] end
  else [] else [].
Proof.
  intros cx. unfold step_rule. cbn [rDoArgs_a rDoArgs_cnd rDoArgs_eff x_repl]. destruct (on_action cx "act_2"); [|reflexivity]. destruct (cndHolds cx _); [|reflexivity].
  simpl. unfold step_set. simpl. rewrite app_nil_r. reflexivity.
Qed.
Lemma pair_x_repl : forall cx r, pair_rule cx r (Rule_PRun (Run_RDo x_repl)) =
  if on_action cx "act_2" && String.eqb "rec_1" r && cndHolds cx (rDoArgs_cnd x_repl) then
    match operandSet cx (operandOf cx (Val_VRef (Ref_RCarried "inp_2_2"))) with Some t => [("fld_1_2", Some t)]
    | None => if isBlankOp cx (operandOf cx (Val_VRef (Ref_RCarried "inp_2_2"))) then [("fld_1_2", None)] else [] end else [].
Proof.
  intros cx r. unfold pair_rule. cbv beta iota. rewrite sets_x_repl. change (rDoArgs_a x_repl) with "act_2". destruct (on_action cx "act_2"); cbn [andb]; [|reflexivity]. destruct (cndHolds cx (rDoArgs_cnd x_repl)); cbn [andb List.flat_map pair_set fieldSet_becomes fieldSet_rec fieldSet_fld].
  - destruct (String.eqb "rec_1" r); cbn [andb]; rewrite ?app_nil_r; reflexivity.
  - destruct (String.eqb "rec_1" r); reflexivity.
Qed.

Lemma carried_lst : forall cx, ctx_rules cx = rules -> carried_in cx "rec_1" "fld_1_2".
Proof.
  intros cx Hr. unfold carried_in. rewrite Hr.
  assert (Hcr : List.flat_map (fun r => match r with Rule_PChk (Chk_BCarry x) => [(bCarryArgs_r x, List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x))] | _ => [] end) rules
                = [("rec_1", ["fld_1_1"; "fld_1_2"; "fld_1_3"])]) by (vm_compute; reflexivity).
  assert (H : In ("rec_1", ["fld_1_1"; "fld_1_2"; "fld_1_3"])
               (List.flat_map (fun r => match r with Rule_PChk (Chk_BCarry x) => [(bCarryArgs_r x, List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x))] | _ => [] end) rules))
    by (rewrite Hcr; left; reflexivity).
  apply in_flat_map in H. destruct H as [ru [Hru Hin]].
  destruct ru as [a|a|a|a|a]; simpl in Hin; try contradiction. destruct a; simpl in Hin; try contradiction.
  destruct Hin as [E|[]]. injection E as E1 E2. exists b. split; [exact Hru|]. split; [exact E1|].
  assert (Hm : In "fld_1_2" (List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae b))) by (rewrite E2; simpl; auto).
  apply in_map_iff in Hm. destruct Hm as [e [He Hine]]. destruct e as [y]. exists y. split; [exact Hine|exact He].
Qed.

Lemma repl_part : forall cx, ctx_rules cx = rules -> ReplKeeps cx ->
  List.flat_map (replacedPut cx) (replRecs cx) = [] \/
  exists s0 t, on_action cx "act_2" = true /\ rn_holds cx t s0 /\
    List.flat_map (replacedPut cx) (replRecs cx) = [Write_Put (Build_Stored "rec_1" (replaceCell (stored_cells s0) "fld_1_2" t))].
Proof.
  intros cx Hr RK. pose proof (replSteps_lst cx Hr) as Hs. rewrite step_x_repl in Hs.
  destruct (on_action cx "act_2") eqn:E1a; [|rewrite (replRecs_nil cx Hs); left; reflexivity].
  destruct (cndHolds cx (rDoArgs_cnd x_repl)) eqn:E1b; [|rewrite (replRecs_nil cx Hs); left; reflexivity].
  destruct (operandSet cx (operandOf cx (Val_VRef (Ref_RCarried "inp_2_2")))) as [t|] eqn:E2.
  2:{ destruct (isBlankOp cx (operandOf cx (Val_VRef (Ref_RCarried "inp_2_2")))) eqn:E2b; [|rewrite (replRecs_nil cx Hs); left; reflexivity].
      destruct (addressed cx "rec_1") as [s0|] eqn:E3; [|rewrite (replRecs_nil cx Hs); left; reflexivity].
      exfalso. assert (Hin : In ("fld_1_2", @None string) (repl_pairs cx "rec_1")).
      { rewrite repl_pairs_flat, Hr. rewrite (flat_map_filter (pair_rule cx "rec_1") keep_repl rules (pair_rule_off cx "rec_1")).
        rewrite repl_rules. cbn [List.flat_map]. rewrite app_nil_r. rewrite pair_x_repl. rewrite E1a, E1b, E2, E2b. simpl. left. reflexivity. }
      refine (RK "rec_1" "fld_1_2" _ None Hin eq_refl). exact (carried_lst cx Hr). }
  destruct (addressed cx "rec_1") as [s0|] eqn:E3; [|rewrite (replRecs_nil cx Hs); left; reflexivity].
  right. rewrite (replRecs_one cx _ Hs). simpl.
  assert (Eo : operandOf cx (Val_VRef (Ref_RCarried "inp_2_2")) = Operand_Text t) by (apply operandSet_text with (cx := cx); exact E2).
  exists s0, t. split; [reflexivity|]. split; [split; [exact Eo|split; [exact E3|]]; apply (cond_true cx t s0 Eo E3); exact E1b|].
  rewrite app_nil_r. rewrite replacedPut_spec, E3. f_equal. f_equal. f_equal.
  assert (Hp : repl_pairs cx "rec_1" = [("fld_1_2", Some t)]).
  { rewrite repl_pairs_flat, Hr. rewrite (flat_map_filter (pair_rule cx "rec_1") keep_repl rules (pair_rule_off cx "rec_1")).
    rewrite repl_rules. cbn [List.flat_map]. rewrite app_nil_r. rewrite pair_x_repl. rewrite E1a, E1b, E2. simpl. reflexivity. }
  rewrite Hp. simpl. unfold rc. reflexivity.
Qed.

Lemma keyField_lst : forall cx, ctx_decls cx = declsOf lst -> keyField cx "rec_1" = Some "fld_1_1".
Proof. intros cx H. unfold keyField. rewrite H. vm_compute. reflexivity. Qed.

(* List gives no value: no rule of it is a give of a value, so no rule names a field of a new record and the new record's cells are the key and the inputs *)
Definition no_gve (e : Eff) : bool :=
  match e with
  | Eff_ESet y => match eSetArgs_verb y, eSetArgs_src y with Verb_VGive _, Src_SVal _ => false | _, _ => true end
  | _ => true
  end.
Definition no_gv (ru : Rule) : bool := match ru with Rule_PRun (Run_RDo x) => no_gve (rDoArgs_eff x) | _ => true end.
Lemma rules_no_gv : forallb no_gv rules = true.
Proof. vm_compute. reflexivity. Qed.
Lemma gv_nil : forall e r, no_gve e = true -> gives_value e r = [].
Proof. intros e r H. destruct e as [w|p|y|r0|w]; try reflexivity. destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in H; try discriminate; reflexivity. Qed.
Lemma lst_gv_nil : forall cx, ctx_rules cx = rules -> forall x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> gives_value (rDoArgs_eff x) r = [].
Proof.
  intros cx Hr x r Hin. rewrite Hr in Hin. pose proof rules_no_gv as H. rewrite forallb_forall in H. specialize (H _ Hin). apply gv_nil. exact H.
Qed.
Lemma names_field_lst : forall cx, ctx_rules cx = rules -> forall r f, names_field cx r f = false.
Proof.
  intros cx Hr r f. unfold names_field. destruct (existsb _ (ctx_rules cx)) eqn:E; [|reflexivity]. exfalso. apply existsb_exists in E. destruct E as [ru [Hin Hb]].
  destruct ru as [u|u|u|u|u]; try discriminate. destruct u as [x]. apply andb_prop in Hb. destruct Hb as [_ Hb]. rewrite (lst_gv_nil cx Hr x r Hin) in Hb. discriminate.
Qed.
Lemma given_m_lst : forall cx, ctx_rules cx = rules -> forall r, given_m cx r = [].
Proof.
  intros cx Hr r. unfold given_m. apply flat_map_nil_all. intros ru Hin. destruct ru as [u|u|u|u|u]; try reflexivity. destruct u as [x].
  destruct (acts_on cx (rDoArgs_a x) && cnd_holds_m cx (rDoArgs_cnd x)); [|reflexivity]. rewrite (lst_gv_nil cx Hr x r Hin). reflexivity.
Qed.

(* the inputs recorded as they were before a rule could give a field: the same fixpoint without a name to leave out *)
Fixpoint recorded0 (cx : Ctx) (kf : string) (fs : list FldDecl) : list Cell :=
  match fs with
  | [] => []
  | g :: rest => if String.eqb (fldDecl_name g) kf then recorded0 cx kf rest
                 else match kept_text cx g with Some t => Build_Cell (fldDecl_name g) t :: recorded0 cx kf rest | None => recorded0 cx kf rest end
  end.
Lemma recorded_0 : forall cx r kf fs, (forall f, names_field cx r f = false) -> recorded cx r kf fs = recorded0 cx kf fs.
Proof.
  intros cx r kf fs H. induction fs as [|g rest IH]; [reflexivity|]. simpl. rewrite (H (fldDecl_name g)). rewrite orb_false_r. destruct (String.eqb (fldDecl_name g) kf); [exact IH|].
  destruct (kept_text cx g); [rewrite IH; reflexivity|exact IH].
Qed.

Lemma givenCells_lst : forall cx k t1 t2, ctx_rules cx = rules -> ctx_decls cx = declsOf lst -> actDecl_ins (ctx_act cx) = [["name"];["author"]] -> actDecl_opts (ctx_act cx) = [false; false] ->
  ctx_inputs cx = [Input_Text t1; Input_Text t2] ->
  givenCells cx "rec_1" "fld_1_1" k = [Build_Cell "fld_1_1" k; Build_Cell "fld_1_2" t1; Build_Cell "fld_1_3" t2].
Proof.
  intros cx k t1 t2 Hr Hd Hi Ho Hs. rewrite <- new_record_eq. unfold new_record_m. rewrite (given_m_lst cx Hr). simpl. 
  destruct (recDecl cx "rec_1") as [d|] eqn:Edr; [|unfold recDecl in Edr; rewrite Hd in Edr; vm_compute in Edr; discriminate].
  rewrite (recorded_0 cx "rec_1" "fld_1_1" _ (names_field_lst cx Hr "rec_1")).
  unfold recDecl in Edr. rewrite Hd in Edr. vm_compute in Edr. injection Edr as <-. cbn [recDecl_fields recorded0]. unfold kept_text, inputByWords, optionalByWords. rewrite Hi, Ho, Hs. vm_compute. reflexivity.
Qed.

Definition dflt_act : ActDecl := Build_ActDecl "" "" [] [] [] [].
Definition A (n : nat) : ActDecl := nth n (decls_acts (declsOf lst)) dflt_act.
Lemma acts_four : decls_acts (declsOf lst) = [A 0; A 1; A 2; A 3]%nat.
Proof. vm_compute. reflexivity. Qed.
Lemma A_facts :
  (actDecl_name (A 0) = "act_1" /\ actDecl_ins (A 0) = [["name"];["author"]] /\ List.length (actDecl_refuses (A 0)) = 4%nat /\ hydra.core.lib.lists.at_ 0 (actDecl_refuses (A 0)) = Some "invalid-request") /\
  (actDecl_name (A 1) = "act_2" /\ actDecl_ins (A 1) = [["list";"id"];["name"]] /\ List.length (actDecl_refuses (A 1)) = 5%nat /\ hydra.core.lib.lists.at_ 0 (actDecl_refuses (A 1)) = Some "invalid-request") /\
  (actDecl_name (A 2) = "act_3" /\ actDecl_ins (A 2) = [["list";"id"]] /\ List.length (actDecl_refuses (A 2)) = 3%nat /\ hydra.core.lib.lists.at_ 0 (actDecl_refuses (A 2)) = Some "invalid-request") /\
  (actDecl_name (A 3) = "act_4" /\ actDecl_ins (A 3) = [["list";"id"]] /\ actDecl_refuses (A 3) = []).
Proof. vm_compute. repeat split; reflexivity. Qed.
Lemma A_opts : actDecl_opts (A 0) = [false; false] /\ actDecl_opts (A 1) = [false; false] /\ actDecl_opts (A 2) = [false] /\ actDecl_opts (A 3) = [false].
Proof. vm_compute. repeat split; reflexivity. Qed.
Opaque A.

Lemma read_facts : forall h st c cx, read_call lst h st c = Some cx ->
  ctx_rules cx = rules /\ ctx_decls cx = declsOf lst /\ ctx_store cx = st /\ ctx_allocated cx = call_allocated c /\
  ctx_inputs cx = callInputs (ctx_act cx) (call_inputs c) /\ actDecl_name (ctx_act cx) = call_action c /\
  (ctx_act cx = A 0 \/ ctx_act cx = A 1 \/ ctx_act cx = A 2 \/ ctx_act cx = A 3).
Proof.
  intros h st c cx H. unfold read_call in H.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf lst))) as [a|] eqn:Ef; [|discriminate].
  inversion H. subst cx. simpl. repeat split; try reflexivity.
  - apply find_some in Ef. destruct Ef as [_ Hn]. apply String.eqb_eq in Hn. exact Hn.
  - apply find_some in Ef. destruct Ef as [Hin _]. rewrite acts_four in Hin. simpl in Hin. destruct Hin as [<-|[<-|[<-|[<-|[]]]]]; auto.
Qed.

Lemma not_refused_contract : forall cx, (ctx_act cx = A 0 \/ ctx_act cx = A 1 \/ ctx_act cx = A 2) -> refusalOf cx = None -> contractRefuses cx = false.
Proof.
  intros cx Hact Hn. rewrite refusalOf_spec in Hn.
  destruct (List.find (refusal_holds cx) (places cx)) as [j|] eqn:Ef; [destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [G1 [G2 G3]]; destruct (word_at_some cx j G2) as [w Hw']; rewrite Hw' in Hn; discriminate|].
  assert (H1 : In 1 (places cx)).
  { unfold places. apply indices_spec. destruct A_facts as [F0 [F1 [F2 F3]]].
    destruct Hact as [H|[H|H]]; rewrite H; unfold hydra.core.lib.lists.length; [destruct F0 as [_ [_ [L _]]]|destruct F1 as [_ [_ [L _]]]|destruct F2 as [_ [_ [L _]]]]; rewrite L; simpl; lia. }
  pose proof (find_none_all _ _ Ef 1 H1) as Hh. unfold refusal_holds, contract_gives in Hh. apply orb_false_iff in Hh. destruct Hh as [_ Hc].
  assert (Hw : word_at cx 1 = Some "invalid-request").
  { unfold word_at. destruct A_facts as [F0 [F1 [F2 F3]]]. destruct Hact as [H|[H|H]]; rewrite H; change (1 - 1) with 0; [destruct F0 as [_ [_ [_ L]]]|destruct F1 as [_ [_ [_ L]]]|destruct F2 as [_ [_ [_ L]]]]; exact L. }
  rewrite Hw in Hc. rewrite eqb_reflx_str in Hc. exact Hc.
Qed.

Lemma callInputs_two : forall a ins_, actDecl_ins a = [["x"];["y"]] \/ actDecl_ins a = [["name"];["author"]] \/ actDecl_ins a = [["list";"id"];["name"]] -> exists i1 i2, callInputs a ins_ = [i1; i2].
Proof.
  intros a ins_ H. unfold callInputs. destruct H as [H|[H|H]]; rewrite H; eexists; eexists; vm_compute; reflexivity.
Qed.

Lemma fold_or_false : forall (l : list bool) acc, List.fold_left (fun a b => hydra.core.lib.logic.or a b) l acc = false -> forall b, In b l -> b = false.
Proof.
  intros l acc H b Hb. rewrite fold_or in H. apply orb_false_iff in H. destruct H as [_ H].
  destruct b; [|reflexivity]. exfalso. assert (existsb (fun x => x) l = true) by (apply existsb_exists; exists true; auto). congruence.
Qed.

Lemma idx2 : indices 2 = [1; 2].
Proof. vm_compute. reflexivity. Qed.
Lemma idx1 : indices 1 = [1].
Proof. vm_compute. reflexivity. Qed.

(* a call of List that no refusal refuses carries only strings: an input left out is blank, and each of List's rules names an answer for a blank input of the
   actions with two (answered_total.v's inputs_text_of; List marks no input optional) *)
Lemma inputs_text2 : forall h st c cx, read_call lst h st c = Some cx -> (exists i1 i2, ctx_inputs cx = [i1; i2]) -> refusalOf cx = None -> contractRefuses cx = false ->
  exists t1 t2, ctx_inputs cx = [Input_Text t1; Input_Text t2].
Proof.
  intros h st c cx Hr [i1 [i2 H]] Hn Hc. destruct (wf_of_check lst list_passes_the_check h st c cx Hr) as [Hwf _].
  destruct (inputs_text_of cx Hwf Hn Hc (list_optnone h st c cx Hr)) as [Hall _]. rewrite H in Hall.
  destruct (Hall i1 (or_introl eq_refl)) as [t1 ->]. destruct (Hall i2 (or_intror (or_introl eq_refl))) as [t2 ->]. exists t1, t2. exact H.
Qed.

Lemma storedFor_in : forall cx r k s, ctx_decls cx = declsOf lst -> r = "rec_1" -> storedFor cx r k = Some s ->
  In s (ctx_store cx) /\ stored_rec s = "rec_1" /\ cellOf s "fld_1_1" = Some k.
Proof.
  intros cx r k s Hd Hr H. subst r. destruct (storedFor_some cx _ _ _ H) as [kf [Hk [Hin [Hrec Hc]]]]. rewrite (keyField_lst cx Hd) in Hk. inversion Hk. subst kf. auto.
Qed.

Lemma addressed_in : forall cx s, ctx_decls cx = declsOf lst -> addressed cx "rec_1" = Some s ->
  In s (ctx_store cx) /\ stored_rec s = "rec_1" /\ exists k, cellOf s "fld_1_1" = Some k.
Proof.
  intros cx s Hd H. unfold addressed, hydra.core.lib.optionals.match_ in H. destruct (keyText cx "rec_1") as [k|]; [|discriminate].
  destruct (storedFor_in cx _ k s Hd eq_refl H) as [? [? ?]]. split; [assumption|]. split; [assumption|]. exists k. assumption.
Qed.

Lemma find_map_replace : forall cs f v g, g <> f ->
  List.find (fun c => String.eqb (cell_name c) g) (List.map (fun c => if String.eqb (cell_name c) f then Build_Cell f v else c) cs) = List.find (fun c => String.eqb (cell_name c) g) cs.
Proof.
  intros cs f v g Hne. assert (E2 : String.eqb f g = false) by (destruct (String.eqb f g) eqn:E; [apply String.eqb_eq in E; exfalso; apply Hne; symmetry; exact E|reflexivity]).
  induction cs as [|c cs IH]; simpl; [reflexivity|].
  destruct (String.eqb (cell_name c) f) eqn:E.
  - apply String.eqb_eq in E. simpl. rewrite E2. assert (E3 : String.eqb (cell_name c) g = false) by (rewrite E; exact E2). rewrite E3. exact IH.
  - destruct (String.eqb (cell_name c) g); [reflexivity|exact IH].
Qed.

Lemma find_app_other : forall cs f v g, g <> f -> List.find (fun c => String.eqb (cell_name c) g) (cs ++ [Build_Cell f v])%list = List.find (fun c => String.eqb (cell_name c) g) cs.
Proof.
  intros cs f v g Hne. induction cs as [|c cs IH]; simpl.
  - destruct (String.eqb f g) eqn:E; [apply String.eqb_eq in E; exfalso; apply Hne; symmetry; exact E|reflexivity].
  - destruct (String.eqb (cell_name c) g); [reflexivity|exact IH].
Qed.

Lemma cellOf_replaceCell : forall cs f v g, g <> f ->
  cellOf (Build_Stored "rec_1" (replaceCell cs f v)) g = cellOf (Build_Stored "rec_1" cs) g.
Proof.
  intros cs f v g Hne. rewrite !cellOf_spec. simpl. rewrite replaceCell_spec.
  destruct (existsb (fun c => String.eqb (cell_name c) f) cs); [rewrite find_map_replace|rewrite find_app_other]; auto.
Qed.

Lemma find_map_new : forall cs f v, existsb (fun c => String.eqb (cell_name c) f) cs = true ->
  List.find (fun c => String.eqb (cell_name c) f) (List.map (fun c => if String.eqb (cell_name c) f then Build_Cell f v else c) cs) = Some (Build_Cell f v).
Proof.
  intros cs f v. induction cs as [|c cs IH]; simpl; [discriminate|]. destruct (String.eqb (cell_name c) f) eqn:E.
  - intros _. simpl. rewrite eqb_reflx_str. reflexivity.
  - simpl. rewrite E. intros H. destruct (String.eqb (cell_name c) f) eqn:E'; [discriminate|]. exact (IH H).
Qed.

Lemma find_app_new : forall cs f v, existsb (fun c => String.eqb (cell_name c) f) cs = false ->
  List.find (fun c => String.eqb (cell_name c) f) (cs ++ [Build_Cell f v])%list = Some (Build_Cell f v).
Proof.
  intros cs f v. induction cs as [|c cs IH]; simpl; [intros _; rewrite eqb_reflx_str; reflexivity|].
  destruct (String.eqb (cell_name c) f); simpl; [discriminate|exact IH].
Qed.

Lemma cellOf_replaced : forall cs f v, cellOf (Build_Stored "rec_1" (replaceCell cs f v)) f = Some v.
Proof.
  intros cs f v. rewrite cellOf_spec. simpl. rewrite replaceCell_spec.
  destruct (existsb (fun c => String.eqb (cell_name c) f) cs) eqn:E; [rewrite (find_map_new cs f v E)|rewrite (find_app_new cs f v E)]; reflexivity.
Qed.

Lemma on_action_name : forall cx a, on_action cx a = String.eqb a (actDecl_name (ctx_act cx)).
Proof. reflexivity. Qed.

Lemma interpret_answered : forall h st c ans ws, interpret lst h c st = Outcome_Answered (Build_Answered ans ws) ->
  exists cx, read_call lst h st c = Some cx /\ refusalOf cx = None /\ writesOf cx = ws.
Proof.
  intros h st c ans ws H. destruct (read_call lst h st c) as [cx|] eqn:Er.
  - rewrite (interpret_some lst h c st cx Er) in H. exists cx. split; [reflexivity|].
    unfold run_cx in H. destruct (refusalOf cx) as [w|] eqn:Ef; [discriminate|]. split; [reflexivity|].
    destruct (answerOf cx (writesOf cx)); inversion H. reflexivity.
  - rewrite (interpret_none lst h c st Er) in H. discriminate.
Qed.

Definition shape (c : Call) (st : list Stored) (ws : list Write) : Prop :=
  (call_action c = "act_1" /\ exists t1 t2, ws = [Write_Put (Build_Stored "rec_1" [Build_Cell "fld_1_1" (call_allocated c); Build_Cell "fld_1_2" t1; Build_Cell "fld_1_3" t2])]) \/
  (call_action c = "act_2" /\ (ws = [] \/ exists s0 t k, In s0 st /\ stored_rec s0 = "rec_1" /\ cellOf s0 "fld_1_1" = Some k /\ cellOf s0 "fld_1_2" <> Some t /\
                                  ws = [Write_Put (Build_Stored "rec_1" (replaceCell (stored_cells s0) "fld_1_2" t))])) \/
  (call_action c = "act_3" /\ (ws = [] \/ exists s0 k, In s0 st /\ stored_rec s0 = "rec_1" /\ cellOf s0 "fld_1_1" = Some k /\ ws = [Write_Remove (Build_Removal "rec_1" k)])) \/
  (call_action c = "act_4" /\ ws = []).

Theorem shape_of_interpret : forall h st c ans ws, interpret lst h c st = Outcome_Answered (Build_Answered ans ws) -> shape c st ws.
Proof.
  intros h st c ans ws H. destruct (interpret_answered h st c ans ws H) as [cx [Er [Ef Hw]]].
  destruct (read_facts h st c cx Er) as [Hr [Hd [Hs [Hal [Hin [Hn Hact]]]]]].
  assert (RKc : ReplKeeps cx) by exact (repl_keeps_of_check lst h st c cx (clear_of_read lst h st c cx list_passes_the_check Er) Er Ef).
  rewrite <- Hw. rewrite writesOf_split, (eff_flat cx Hr). destruct (repl_part cx Hr RKc) as [Rp|[s0 [t [Ra [Rh Rp]]]]]; rewrite Rp.
  - (* no replacement *)
    destruct Hact as [Ha|[Ha|[Ha|Ha]]]; destruct A_facts as [F0 [F1 [F2 F3]]]; rewrite Ha in Hn.
    + (* Make *)
      destruct F0 as [Fn [Fi _]]. left. split; [rewrite <- Hn; exact Fn|].
      assert (Hc : contractRefuses cx = false) by (apply not_refused_contract; [left; exact Ha|exact Ef]).
      destruct (inputs_text2 h st c cx Er) as [t1 [t2 Hi]]; [| exact Ef | exact Hc |].
      { rewrite Hin, Ha. apply callInputs_two. right. left. exact Fi. }
      exists t1, t2. rewrite on_action_name, on_action_name, Ha, Fn. simpl. unfold put_of_give.
      rewrite Hal. rewrite (givenCells_lst cx _ t1 t2 Hr Hd); [reflexivity| | |exact Hi]. rewrite Ha. exact Fi. rewrite Ha. destruct A_opts as [O0 _]. exact O0.
    + (* Rename, no write *)
      destruct F1 as [Fn _]. right. left. split; [rewrite <- Hn; exact Fn|]. left. rewrite on_action_name, on_action_name, Ha, Fn. reflexivity.
    + (* Delete *)
      destruct F2 as [Fn _]. right. right. left. split; [rewrite <- Hn; exact Fn|].
      rewrite on_action_name, on_action_name, Ha, Fn. simpl.
      destruct (remove_of cx "rec_1") as [w|] eqn:Eo; [|left; reflexivity]. right.
      destruct (remove_of_some cx _ _ Eo) as [k [s [Hk [Hsf ->]]]]. destruct (storedFor_in cx _ _ s Hd eq_refl Hsf) as [Hin' [Hrec Hc]].
      exists s, k. rewrite Hs in Hin'. auto.
    + (* Read *)
      destruct F3 as [Fn _]. right. right. right. split; [rewrite <- Hn; exact Fn|].
      rewrite on_action_name, on_action_name, Ha, Fn. reflexivity.
  - (* a replacement *)
    destruct Rh as [Ro [Rad Rne]]. destruct (addressed_in cx s0 Hd Rad) as [Hin' [Hrec [k Hk]]].
    destruct Hact as [Ha|[Ha|[Ha|Ha]]]; destruct A_facts as [F0 [F1 [F2 F3]]]; rewrite Ha in Hn; rewrite on_action_name, Ha in Ra.
    + destruct F0 as [Fn _]. rewrite Fn in Ra. discriminate.
    + destruct F1 as [Fn _]. right. left. split; [rewrite <- Hn; exact Fn|]. right. exists s0, t, k. rewrite Hs in Hin'.
      rewrite on_action_name, on_action_name, Ha, Fn. simpl. repeat split; auto.
    + destruct F2 as [Fn _]. rewrite Fn in Ra. discriminate.
    + destruct F3 as [Fn _]. rewrite Fn in Ra. discriminate.
Qed.

Definition id_of (s : Stored) : option string := cellOf s "fld_1_1".
Definition has3 (s : Stored) : Prop :=
  stored_rec s = "rec_1" /\ (exists i, cellOf s "fld_1_1" = Some i) /\ (exists n, cellOf s "fld_1_2" = Some n) /\ (exists a, cellOf s "fld_1_3" = Some a).
Definition same_place (s t : Stored) : bool := String.eqb (stored_rec s) (stored_rec t) && opt_eqb String.eqb (id_of s) (id_of t).
Definition hits (r : Removal) (t : Stored) : bool := String.eqb (stored_rec t) (removal_rec r) && opt_eqb String.eqb (id_of t) (Some (removal_key r)).
Definition apply_write (st : list Stored) (w : Write) : list Stored :=
  match w with
  | Write_Put s => s :: List.filter (fun t => negb (same_place t s)) st
  | Write_Remove r => List.filter (fun t => negb (hits r t)) st
  end.
Record Commit := mk_commit { by_act : string; wrote : Write }.
Definition commits (c : Call) (ws : list Write) : list Commit := List.map (mk_commit (call_action c)) ws.
Definition key_of (cm : Commit) : option string := match wrote cm with Write_Put s => id_of s | Write_Remove r => Some (removal_key r) end.

Lemma opt_eqb_str : forall x y, opt_eqb String.eqb x y = true <-> x = y.
Proof. intros [a|] [b|]; simpl; split; intros H; try discriminate; try reflexivity; try (apply String.eqb_eq in H; congruence); try (inversion H; apply eqb_reflx_str); congruence. Qed.

Lemma in_apply_put : forall st s x, In x (apply_write st (Write_Put s)) <-> x = s \/ (In x st /\ same_place x s = false).
Proof.
  intros st s x. simpl. split.
  - intros [H|H]; [left; symmetry; exact H|right]. apply filter_In in H. destruct H as [H1 H2]. split; [exact H1|]. apply negb_true_iff in H2. exact H2.
  - intros [H|[H1 H2]]; [left; symmetry; exact H|right]. apply filter_In. split; [exact H1|]. rewrite H2. reflexivity.
Qed.
Lemma in_apply_remove : forall st r x, In x (apply_write st (Write_Remove r)) <-> In x st /\ hits r x = false.
Proof.
  intros st r x. simpl. rewrite filter_In. rewrite negb_true_iff. tauto.
Qed.

Lemma cellOf_rebuild : forall s0 g, stored_rec s0 = "rec_1" -> cellOf (Build_Stored "rec_1" (stored_cells s0)) g = cellOf s0 g.
Proof. intros [r cs] g H. simpl in H. subst r. reflexivity. Qed.

Lemma cellOf_make : forall k a b, cellOf (Build_Stored "rec_1" [Build_Cell "fld_1_1" k; Build_Cell "fld_1_2" a; Build_Cell "fld_1_3" b]) "fld_1_1" = Some k /\
  cellOf (Build_Stored "rec_1" [Build_Cell "fld_1_1" k; Build_Cell "fld_1_2" a; Build_Cell "fld_1_3" b]) "fld_1_2" = Some a /\
  cellOf (Build_Stored "rec_1" [Build_Cell "fld_1_1" k; Build_Cell "fld_1_2" a; Build_Cell "fld_1_3" b]) "fld_1_3" = Some b.
Proof. intros. repeat split; rewrite cellOf_spec; reflexivity. Qed.

Definition mkput (s : Stored) := mk_commit "" (Write_Put s).
Definition put_in (lg : list Commit) (p : Stored) : Prop := In (Write_Put p) (List.map wrote lg).
Lemma put_in_key : forall lg p, put_in lg p -> In (id_of p) (List.map key_of lg).
Proof.
  intros lg p H. unfold put_in in H. apply in_map_iff in H. destruct H as [cm [Hw Hin]]. apply in_map_iff. exists cm. split; [|exact Hin].
  unfold key_of. rewrite Hw. reflexivity.
Qed.

Definition cond (cm : Commit) (older : list Commit) : Prop :=
  (by_act cm = "act_1" -> ~ In (key_of cm) (List.map key_of older)) /\
  (forall cm' r, In cm' older -> wrote cm' = Write_Remove r -> key_of cm <> Some (removal_key r)).

Fixpoint ordered (lg : list Commit) : Prop :=
  match lg with [] => True | cm :: older => cond cm older /\ ordered older end.

Record Inv (st : list Stored) (lg : list Commit) : Prop := {
  inv_has3 : forall s, In s st -> has3 s;
  inv_uniq : forall s t, In s st -> In t st -> id_of s = id_of t -> s = t;
  inv_logged : forall s, In s st -> put_in lg s;
  inv_live : forall s cm r, In s st -> In cm lg -> wrote cm = Write_Remove r -> id_of s <> Some (removal_key r);
  inv_order : ordered lg;
  inv_puts3 : forall p, put_in lg p -> has3 p;
  inv_author : forall p q, put_in lg p -> put_in lg q -> id_of p = id_of q -> cellOf p "fld_1_3" = cellOf q "fld_1_3"
}.

Lemma Inv0 : Inv [] [].
Proof. constructor; intros; try contradiction; try (simpl; trivial); try (unfold put_in in *; simpl in *; contradiction). Qed.

Definition identity_4 (lg : list Commit) (c : Call) : Prop :=
  call_action c = "act_1" -> ~ In (Some (call_allocated c)) (List.map key_of lg).

Lemma ordered_cons : forall cm lg, cond cm lg -> ordered lg -> ordered (cm :: lg).
Proof. intros. simpl. auto. Qed.


Open Scope list_scope.
Definition mk3 (k a b : string) : Stored := Build_Stored "rec_1" [Build_Cell "fld_1_1" k; Build_Cell "fld_1_2" a; Build_Cell "fld_1_3" b].

Definition renamed (s0 : Stored) (t : string) : Stored := Build_Stored "rec_1" (replaceCell (stored_cells s0) "fld_1_2" t).
Lemma renamed_cells : forall s0 t, stored_rec s0 = "rec_1" ->
  id_of (renamed s0 t) = id_of s0 /\ cellOf (renamed s0 t) "fld_1_2" = Some t /\ cellOf (renamed s0 t) "fld_1_3" = cellOf s0 "fld_1_3".
Proof.
  intros s0 t H. unfold renamed, id_of. repeat split.
  - rewrite cellOf_replaceCell by discriminate. apply cellOf_rebuild. exact H.
  - apply cellOf_replaced.
  - rewrite cellOf_replaceCell by discriminate. apply cellOf_rebuild. exact H.
Qed.

(* has3 from the look-ups a record answers: a build's record may hold its cells in any order *)
Lemma has3_of : forall p, stored_rec p = "rec_1" -> (exists i, cellOf p "fld_1_1" = Some i) -> (exists n, cellOf p "fld_1_2" = Some n) ->
  (exists a, cellOf p "fld_1_3" = Some a) -> has3 p.
Proof. intros p H1 H2 H3 H4. unfold has3. auto. Qed.

(* ================================================================================================ the commits of a step, by any record that is put *)
Lemma inv_make_gen : forall st lg p k, Inv st lg -> has3 p -> id_of p = Some k -> ~ In (Some k) (List.map key_of lg) ->
  Inv (apply_write st (Write_Put p)) (mk_commit "act_1" (Write_Put p) :: lg).
Proof.
  intros st lg p k I Hp3 Hk Hf.
  assert (Hfs : forall s, In s st -> id_of s <> Some k).
  { intros s Hs He. apply Hf. rewrite <- He. apply put_in_key. apply (inv_logged _ _ I). exact Hs. }
  assert (Hfp : forall q, put_in lg q -> id_of q <> Some k).
  { intros q Hq He. apply Hf. rewrite <- He. apply put_in_key. exact Hq. }
  constructor.
  - intros x Hx. apply in_apply_put in Hx. destruct Hx as [->|[Hx _]]; [exact Hp3|exact (inv_has3 _ _ I x Hx)].
  - intros x y Hx Hy Hxy. apply in_apply_put in Hx, Hy. destruct Hx as [->|[Hx _]]; destruct Hy as [->|[Hy _]]; try reflexivity.
    + exfalso. apply (Hfs y Hy). rewrite <- Hxy. exact Hk.
    + exfalso. apply (Hfs x Hx). rewrite Hxy. exact Hk.
    + exact (inv_uniq _ _ I x y Hx Hy Hxy).
  - intros x Hx. apply in_apply_put in Hx. unfold put_in. simpl. destruct Hx as [->|[Hx _]]; [left; reflexivity|right; exact (inv_logged _ _ I x Hx)].
  - intros x cm r Hx Hcm Hr. apply in_apply_put in Hx. simpl in Hcm. destruct Hcm as [<-|Hcm]; [simpl in Hr; discriminate|].
    destruct Hx as [->|[Hx _]]; [|exact (inv_live _ _ I x cm r Hx Hcm Hr)].
    rewrite Hk. intros He. apply Hf. apply in_map_iff. exists cm. split; [|exact Hcm]. unfold key_of. rewrite Hr. simpl. congruence.
  - simpl. split; [|exact (inv_order _ _ I)]. split.
    + intros _. unfold key_of. simpl. rewrite Hk. exact Hf.
    + intros cm r Hcm Hr. unfold key_of at 1. simpl. rewrite Hk. intros He. apply Hf. apply in_map_iff. exists cm. split; [|exact Hcm]. unfold key_of. rewrite Hr. simpl. congruence.
  - intros q Hq. unfold put_in in Hq. simpl in Hq. destruct Hq as [Hq|Hq]; [inversion Hq; subst; exact Hp3|exact (inv_puts3 _ _ I q Hq)].
  - intros x y Hx Hy Hxy. unfold put_in in Hx, Hy. simpl in Hx, Hy.
    destruct Hx as [Hx|Hx]; destruct Hy as [Hy|Hy].
    + inversion Hx; inversion Hy; subst. reflexivity.
    + exfalso. inversion Hx; subst. apply (Hfp y Hy). rewrite <- Hxy. exact Hk.
    + exfalso. inversion Hy; subst. apply (Hfp x Hx). rewrite Hxy. exact Hk.
    + exact (inv_author _ _ I x y Hx Hy Hxy).
Qed.

Lemma same_place_false : forall x p, stored_rec x = stored_rec p -> same_place x p = false -> id_of x <> id_of p.
Proof.
  intros x p Hr H He. unfold same_place in H. apply andb_false_iff in H. destruct H as [H|H].
  - apply String.eqb_neq in H. exact (H Hr).
  - assert (opt_eqb String.eqb (id_of x) (id_of p) = true) by (apply opt_eqb_str; exact He). congruence.
Qed.

Lemma inv_rename_gen : forall st lg s0 p, Inv st lg -> In s0 st -> has3 p -> id_of p = id_of s0 -> cellOf p "fld_1_3" = cellOf s0 "fld_1_3" ->
  Inv (apply_write st (Write_Put p)) (mk_commit "act_2" (Write_Put p) :: lg).
Proof.
  intros st lg s0 p I Hs0 Hp3 Hid Hau.
  assert (Hrp : stored_rec p = "rec_1") by exact (proj1 Hp3).
  assert (Hold : forall x, In x st -> same_place x p = false -> id_of x <> id_of s0).
  { intros x Hx Hsp. rewrite <- Hid. apply same_place_false; [|exact Hsp]. destruct (inv_has3 _ _ I x Hx) as [Hrx _]. rewrite Hrx. symmetry. exact Hrp. }
  constructor.
  - intros x Hx. apply in_apply_put in Hx. destruct Hx as [->|[Hx _]]; [exact Hp3|exact (inv_has3 _ _ I x Hx)].
  - intros x y Hx Hy Hxy. apply in_apply_put in Hx, Hy. destruct Hx as [->|[Hx Hxs]]; destruct Hy as [->|[Hy Hys]]; try reflexivity.
    + exfalso. apply (Hold y Hy Hys). rewrite <- Hid. symmetry. exact Hxy.
    + exfalso. apply (Hold x Hx Hxs). rewrite <- Hid. exact Hxy.
    + exact (inv_uniq _ _ I x y Hx Hy Hxy).
  - intros x Hx. apply in_apply_put in Hx. unfold put_in. simpl. destruct Hx as [->|[Hx _]]; [left; reflexivity|right; exact (inv_logged _ _ I x Hx)].
  - intros x cm r Hx Hcm Hr. apply in_apply_put in Hx. simpl in Hcm. destruct Hcm as [<-|Hcm]; [simpl in Hr; discriminate|].
    destruct Hx as [->|[Hx _]]; [|exact (inv_live _ _ I x cm r Hx Hcm Hr)].
    rewrite Hid. exact (inv_live _ _ I s0 cm r Hs0 Hcm Hr).
  - simpl. split; [|exact (inv_order _ _ I)]. split.
    + intros H. simpl in H. discriminate.
    + intros cm r Hcm Hr. unfold key_of at 1. simpl. rewrite Hid. exact (inv_live _ _ I s0 cm r Hs0 Hcm Hr).
  - intros q Hq. unfold put_in in Hq. simpl in Hq. destruct Hq as [Hq|Hq]; [inversion Hq; subst; exact Hp3|exact (inv_puts3 _ _ I q Hq)].
  - intros x y Hx Hy Hxy. unfold put_in in Hx, Hy. simpl in Hx, Hy.
    assert (Hs0p : put_in lg s0) by exact (inv_logged _ _ I s0 Hs0).
    destruct Hx as [Hx|Hx]; destruct Hy as [Hy|Hy].
    + inversion Hx; inversion Hy; subst. reflexivity.
    + inversion Hx; subst. rewrite Hau. apply (inv_author _ _ I s0 y Hs0p Hy). rewrite <- Hid. exact Hxy.
    + inversion Hy; subst. rewrite Hau. apply (inv_author _ _ I x s0 Hx Hs0p). rewrite Hid in Hxy. exact Hxy.
    + exact (inv_author _ _ I x y Hx Hy Hxy).
Qed.

Lemma put_in_cons_rm : forall cm lg q r, wrote cm = Write_Remove r -> put_in (cm :: lg) q -> put_in lg q.
Proof. intros cm lg q r Hr H. unfold put_in in *. simpl in H. rewrite Hr in H. destruct H as [H|H]; [discriminate|exact H]. Qed.

Lemma inv_delete : forall st lg s0 k, Inv st lg -> In s0 st -> id_of s0 = Some k ->
  Inv (apply_write st (Write_Remove (Build_Removal "rec_1" k))) (mk_commit "act_3" (Write_Remove (Build_Removal "rec_1" k)) :: lg).
Proof.
  intros st lg s0 k I Hs0 Hk.
  assert (Hkeep : forall x, In x (apply_write st (Write_Remove (Build_Removal "rec_1" k))) -> In x st /\ id_of x <> Some k).
  { intros x Hx. apply in_apply_remove in Hx. destruct Hx as [Hx Hh]. split; [exact Hx|]. intros He.
    destruct (inv_has3 _ _ I x Hx) as [Hrx _]. unfold hits in Hh. simpl in Hh. rewrite Hrx, eqb_reflx_str in Hh. simpl in Hh.
    assert (opt_eqb String.eqb (id_of x) (Some k) = true) by (apply opt_eqb_str; exact He). congruence. }
  constructor.
  - intros x Hx. exact (inv_has3 _ _ I x (proj1 (Hkeep x Hx))).
  - intros x y Hx Hy Hxy. exact (inv_uniq _ _ I x y (proj1 (Hkeep x Hx)) (proj1 (Hkeep y Hy)) Hxy).
  - intros x Hx. unfold put_in. simpl. right. exact (inv_logged _ _ I x (proj1 (Hkeep x Hx))).
  - intros x cm r Hx Hcm Hr. simpl in Hcm. destruct Hcm as [<-|Hcm]; [|exact (inv_live _ _ I x cm r (proj1 (Hkeep x Hx)) Hcm Hr)].
    simpl in Hr. inversion Hr. subst. simpl. exact (proj2 (Hkeep x Hx)).
  - simpl. split; [|exact (inv_order _ _ I)]. split.
    + intros H. simpl in H. discriminate.
    + intros cm r Hcm Hr. unfold key_of at 1. simpl. rewrite <- Hk. exact (inv_live _ _ I s0 cm r Hs0 Hcm Hr).
  - intros q Hq. exact (inv_puts3 _ _ I q (put_in_cons_rm (mk_commit "act_3" (Write_Remove (Build_Removal "rec_1" k))) _ _ (Build_Removal "rec_1" k) eq_refl Hq)).
  - intros x y Hx Hy Hxy. exact (inv_author _ _ I x y (put_in_cons_rm (mk_commit "act_3" (Write_Remove (Build_Removal "rec_1" k))) _ _ (Build_Removal "rec_1" k) eq_refl Hx) (put_in_cons_rm (mk_commit "act_3" (Write_Remove (Build_Removal "rec_1" k))) _ _ (Build_Removal "rec_1" k) eq_refl Hy) Hxy).
Qed.

(* ================================================================================================ what a call commits
   Database 1: the writes of a call commit together, and of the writes to one record the last stands (plan.md's one form; meaning.v's `final`). So
   what a call commits is what it leaves of each record, once: of the writes that name one record (table and key, meaning.v's `wkey`) the last. *)
Lemma wkeyE : forall cx w, meaning.wkey cx w = wkey cx w.
Proof. reflexivity. Qed.
Lemma key_sameE : forall a b, meaning.key_same a b = key_same a b.
Proof. reflexivity. Qed.

(* same_key_w, last_writes and commit_writes_sp are stores_kept.v's, said of any spec; what List's call commits is theirs at `lst` *)
Definition commit_writes (h : Host) (st : list Stored) (c : Call) (ws : list Write) : list Write := commit_writes_sp lst h st c ws.

Lemma last_writes_nil : forall cx, last_writes cx [] = [].
Proof. reflexivity. Qed.

Lemma last_writes_last : forall cx k ws w, (forall x, In x (ws ++ [w]) -> wkey cx x = Some k) -> last_writes cx (ws ++ [w]) = [w].
Proof.
  intros cx k ws w. induction ws as [|x ws IH]; intros H.
  - reflexivity.
  - simpl. assert (E : existsb (same_key_w cx x) (ws ++ [w]) = true).
    { apply existsb_exists. exists w. split; [apply in_or_app; right; left; reflexivity|]. unfold same_key_w. rewrite (wkeyE cx x), (wkeyE cx w).
      rewrite (H x (or_introl eq_refl)), (H w (or_intror (in_or_app ws [w] w (or_intror (or_introl eq_refl))))). rewrite key_sameE. apply key_same_eq. reflexivity. }
    rewrite E. apply IH. intros y Hy. apply H. right. exact Hy.
Qed.

Lemma last_writes_one : forall cx k ws, (forall x, In x ws -> wkey cx x = Some k) -> ws <> [] ->
  exists w, last_writes cx ws = [w] /\ wkey cx w = Some k /\ final cx ws k = Some (eff w).
Proof.
  intros cx k ws H Hne.
  assert (E : exists r w, ws = r ++ [w]).
  { exists (removelast ws), (last ws (Write_Remove (Build_Removal "" ""))). apply app_removelast_last. exact Hne. }
  destruct E as [r [w E]]. subst ws. exists w. split; [exact (last_writes_last cx k r w H)|]. split; [apply H; apply in_or_app; right; left; reflexivity|].
  rewrite final_fold, fold_left_app. simpl. unfold step_fin. rewrite (H w (in_or_app r [w] w (or_intror (or_introl eq_refl)))).
  assert (key_same k k = true) by (apply key_same_eq; reflexivity). rewrite H0. reflexivity.
Qed.

Lemma same_writes_nil : forall cx ws, same_writes cx ws [] = true -> ws = [].
Proof.
  intros cx [|w rest] H; [reflexivity|]. exfalso. apply same_writes_iff in H. destruct H as [Ka [_ H]].
  destruct (proj1 (keyed_iff cx _) Ka w (or_introl eq_refl)) as [k Hk].
  specialize (H w k (in_or_app (w :: rest) [] w (or_introl (or_introl eq_refl))) Hk).
  pose proof (final_some_of_in cx (w :: rest) w k (or_introl eq_refl) Hk) as Hs.
  pose proof (same_final_some_r _ _ H Hs) as Hn. apply Hn. reflexivity.
Qed.

Lemma same_writes_one : forall cx ws w0 k0, same_writes cx ws [w0] = true -> wkey cx w0 = Some k0 ->
  exists w, last_writes cx ws = [w] /\ wkey cx w = Some k0 /\ eqe (eff w) (eff w0) = true.
Proof.
  intros cx ws w0 k0 H K0. apply same_writes_iff in H. destruct H as [Ka [Kb H]].
  assert (Hk0 : key_same k0 k0 = true) by (apply key_same_eq; reflexivity).
  assert (Hfin0 : final cx [w0] k0 = Some (eff w0)) by (rewrite final_fold; simpl; unfold step_fin; rewrite K0, Hk0; reflexivity).
  assert (Hall : forall x, In x ws -> wkey cx x = Some k0).
  { intros x Hx. destruct (proj1 (keyed_iff cx ws) Ka x Hx) as [k Hk].
    pose proof (H x k (in_or_app _ _ _ (or_introl Hx)) Hk) as Hs.
    pose proof (final_some_of_in cx ws x k Hx Hk) as Hn.
    pose proof (same_final_some_r _ _ Hs Hn) as Hn'.
    rewrite final_fold in Hn'. simpl in Hn'. unfold step_fin in Hn'. rewrite K0 in Hn'.
    destruct (key_same k0 k) eqn:E; [|exfalso; apply Hn'; reflexivity]. apply key_same_eq in E. subst. exact Hk. }
  assert (Hne : ws <> []).
  { intros E. subst. pose proof (H w0 k0 (in_or_app [] [w0] w0 (or_intror (or_introl eq_refl))) K0) as Hs. rewrite Hfin0 in Hs. discriminate. }
  destruct (last_writes_one cx k0 ws Hall Hne) as [w [Hl [Hk Hf]]].
  exists w. split; [exact Hl|]. split; [exact Hk|].
  pose proof (H w0 k0 (in_or_app ws [w0] w0 (or_intror (or_introl eq_refl))) K0) as Hs. rewrite Hf, Hfin0 in Hs. exact Hs.
Qed.

(* ================================================================================================ what a kept call commits *)
Lemma kept_facts : forall h st c ans ws, meaning.kept lst h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
  exists cx ansI wsI, read_call lst h st c = Some cx /\ interpret lst h c st = Outcome_Answered (Build_Answered ansI wsI) /\ same_writes cx ws wsI = true.
Proof.
  intros h st c ans ws Hk.
  pose proof (the_two_theorems.an_outcome_that_keeps_every_run_rule_is_the_interpreters lst list_passes_the_check h st c _ Hk) as Hso.
  rewrite bridge.same_outcome_is in Hso. unfold meaning_i.same_outcome in Hso.
  destruct (read_call lst h st c) as [cx|] eqn:Er; [|discriminate].
  destruct (interpret lst h c st) as [v|b|u] eqn:Ei; [discriminate| |discriminate].
  destruct b as [aI wI]. simpl in Hso. apply andb_prop in Hso. destruct Hso as [_ Hw].
  exists cx, aI, wI. auto.
Qed.

(* the shape of what a kept call commits: List's shape, with each record said by the look-ups it answers *)
Definition kshape (c : Call) (st : list Stored) (fw : list Write) : Prop :=
  (call_action c = "act_1" /\ exists p t1 t2, fw = [Write_Put p] /\ stored_rec p = "rec_1" /\ cellOf p "fld_1_1" = Some (call_allocated c) /\
      cellOf p "fld_1_2" = Some t1 /\ cellOf p "fld_1_3" = Some t2) \/
  (call_action c = "act_2" /\ (fw = [] \/ exists s0 p t k, In s0 st /\ stored_rec s0 = "rec_1" /\ cellOf s0 "fld_1_1" = Some k /\ cellOf s0 "fld_1_2" <> Some t /\
      fw = [Write_Put p] /\ stored_rec p = "rec_1" /\ cellOf p "fld_1_1" = Some k /\ cellOf p "fld_1_2" = Some t /\ cellOf p "fld_1_3" = cellOf s0 "fld_1_3")) \/
  (call_action c = "act_3" /\ (fw = [] \/ exists s0 k, In s0 st /\ stored_rec s0 = "rec_1" /\ cellOf s0 "fld_1_1" = Some k /\ fw = [Write_Remove (Build_Removal "rec_1" k)])) \/
  (call_action c = "act_4" /\ fw = []).

Lemma put_same : forall p p0, eqe (Some p) (Some p0) = true -> stored_rec p = stored_rec p0 /\ forall f, cellOf p f = cellOf p0 f.
Proof. intros p p0 H. apply stored_same_iff. exact H. Qed.

Theorem kshape_of_kept : forall h st c ans ws, meaning.kept lst h st c (Outcome_Answered (Build_Answered ans ws)) = true -> kshape c st (commit_writes h st c ws).
Proof.
  intros h st c ans ws Hk. destruct (kept_facts h st c ans ws Hk) as [cx [aI [wI [Er [Ei Hsw]]]]].
  assert (Hcw : commit_writes h st c ws = last_writes cx ws) by (unfold commit_writes, commit_writes_sp; rewrite (bridge.read_call_is lst h st c); rewrite Er; reflexivity).
  rewrite Hcw. destruct (read_facts h st c cx Er) as [_ [Hd _]].
  pose proof (shape_of_interpret h st c aI wI Ei) as Sh.
  assert (Kf : keyField cx "rec_1" = Some "fld_1_1") by exact (keyField_lst cx Hd).
  destruct Sh as [[Ha [t1 [t2 ->]]]|[[Ha Hb]|[[Ha Hb]|[Ha ->]]]].
  - (* Make *)
    left. split; [exact Ha|].
    set (p0 := Build_Stored "rec_1" [Build_Cell "fld_1_1" (call_allocated c); Build_Cell "fld_1_2" t1; Build_Cell "fld_1_3" t2]) in *.
    assert (CC : cellOf p0 "fld_1_1" = Some (call_allocated c) /\ cellOf p0 "fld_1_2" = Some t1 /\ cellOf p0 "fld_1_3" = Some t2) by exact (cellOf_make (call_allocated c) t1 t2).
    destruct CC as [C1 [C2 C3]].
    assert (K0 : wkey cx (Write_Put p0) = Some ("rec_1", call_allocated c)) by (unfold wkey; simpl; rewrite Kf; rewrite C1; reflexivity).
    destruct (same_writes_one cx ws _ _ Hsw K0) as [w [Hl [_ He]]]. destruct w as [p|r]; simpl in He; [|discriminate].
    destruct (put_same p p0 He) as [Hr Hc]. exists p, t1, t2. rewrite Hl. split; [reflexivity|]. split; [exact Hr|].
    split; [rewrite Hc; exact C1|]. split; [rewrite Hc; exact C2|]. rewrite Hc. exact C3.
  - (* Rename *)
    right. left. split; [exact Ha|]. destruct Hb as [->|[s0 [t [k [Hs0 [Hr [Hk0 [Hne ->]]]]]]]].
    + left. rewrite (same_writes_nil cx ws Hsw). reflexivity.
    + right. destruct (renamed_cells s0 t Hr) as [C1 [C2 C3]].
      set (p0 := Build_Stored "rec_1" (replaceCell (stored_cells s0) "fld_1_2" t)) in *.
      assert (K0 : wkey cx (Write_Put p0) = Some ("rec_1", k)) by (unfold wkey; simpl; rewrite Kf; change (cellOf p0 "fld_1_1") with (id_of (renamed s0 t)); rewrite C1; unfold id_of; rewrite Hk0; reflexivity).
      destruct (same_writes_one cx ws _ _ Hsw K0) as [w [Hl [_ He]]]. destruct w as [p|r]; simpl in He; [|discriminate].
      destruct (put_same p p0 He) as [Hr' Hc]. exists s0, p, t, k. rewrite Hl.
      repeat split; try assumption; try reflexivity.
      * rewrite Hc. change (cellOf p0 "fld_1_1") with (id_of (renamed s0 t)). rewrite C1. exact Hk0.
      * rewrite Hc. exact C2.
      * rewrite Hc. exact C3.
  - (* Delete *)
    right. right. left. split; [exact Ha|]. destruct Hb as [->|[s0 [k [Hs0 [Hr [Hk0 ->]]]]]].
    + left. rewrite (same_writes_nil cx ws Hsw). reflexivity.
    + right. assert (K0 : wkey cx (Write_Remove (Build_Removal "rec_1" k)) = Some ("rec_1", k)) by reflexivity.
      destruct (same_writes_one cx ws _ _ Hsw K0) as [w [Hl [Hkw He]]]. destruct w as [p|r]; simpl in He; [discriminate|].
      exists s0, k. rewrite Hl. repeat split; try assumption.
      simpl in Hkw. inversion Hkw. destruct r as [rr rk]. simpl in *. inversion H0. subst. reflexivity.
  - (* Read *)
    right. right. right. split; [exact Ha|]. rewrite (same_writes_nil cx ws Hsw). reflexivity.
Qed.

(* ================================================================================================ histories of any build *)
(* A step is any outcome that keeps every rule of List on that call, on the store the history has left (`meaning.kept`, the contract's words); what the
   step commits is what the call leaves of each record, once (`commit_writes`). The interpreter's own history is one case of it, by the first theorem.
   The host's one law is Identity 4 (`identity_4`). *)
Inductive Hist : list Stored -> list Commit -> Prop :=
  | Hist0 : Hist [] []
  | HistStep : forall st lg h c ans ws, Hist st lg ->
      meaning.kept lst h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
      identity_4 lg c ->
      Hist (List.fold_left apply_write (commit_writes h st c ws) st) (commits c (commit_writes h st c ws) ++ lg)%list.

(* List's history is a case of the history of any spec (stores_kept.v): it leaves a store whose every record was in the store before or is a record the call commits *)
Lemma fold_apply_sub : forall ws st s, In s (List.fold_left apply_write ws st) -> In s st \/ In (Write_Put s) ws.
Proof.
  induction ws as [|w ws IH]; intros st s H; simpl in H; [left; exact H|].
  destruct (IH _ _ H) as [H1|H1]; [|right; right; exact H1].
  destruct w as [q|r].
  - apply in_apply_put in H1. destruct H1 as [->|[H1 _]]; [right; left; reflexivity|left; exact H1].
  - apply in_apply_remove in H1. left. exact (proj1 H1).
Qed.

Theorem hist_is_hists : forall st lg, Hist st lg -> HistS lst st.
Proof.
  intros st lg H. induction H as [|st lg h c ans ws Hh IH Hk Hid4]; [exact (HistS0 lst)|].
  refine (HistSStep lst st h c ans ws _ IH Hk _). intros s Hs. exact (fold_apply_sub _ _ s Hs).
Qed.

Theorem hist_inv : forall st lg, Hist st lg -> Inv st lg.
Proof.
  intros st lg H. induction H as [|st lg h c ans ws Hh IH Hk Hid4].
  - exact Inv0.
  - pose proof (kshape_of_kept h st c ans ws Hk) as Hs. unfold commits. set (fw := commit_writes h st c ws) in *.
    destruct Hs as [[Ha [p [t1 [t2 [Hfw [Hr [H1 [H2 H3]]]]]]]]|[[Ha Hb]|[[Ha Hb]|[Ha Hfw]]]].
    + rewrite Hfw. simpl. rewrite Ha. apply (inv_make_gen st lg p (call_allocated c) IH); [|exact H1|exact (Hid4 Ha)].
      apply has3_of; [exact Hr|exists (call_allocated c); exact H1|exists t1; exact H2|exists t2; exact H3].
    + destruct Hb as [Hfw|[s0 [p [t [k [Hs0 [Hr0 [Hk0 [Hne [Hfw [Hr [H1 [H2 H3]]]]]]]]]]]]]; rewrite Hfw; [simpl; exact IH|].
      simpl. rewrite Ha. apply (inv_rename_gen st lg s0 p IH Hs0).
      * apply has3_of; [exact Hr|exists k; exact H1|exists t; exact H2|]. rewrite H3. destruct (inv_has3 _ _ IH s0 Hs0) as [_ [_ [_ [a Ha3]]]]. exists a. exact Ha3.
      * unfold id_of. rewrite H1. exact (eq_sym Hk0).
      * exact H3.
    + destruct Hb as [Hfw|[s0 [k [Hs0 [Hr0 [Hk0 Hfw]]]]]]; rewrite Hfw; [simpl; exact IH|].
      simpl. rewrite Ha. exact (inv_delete st lg s0 k IH Hs0 Hk0).
    + rewrite Hfw. simpl. exact IH.
Qed.

(* ============================================================================================ the statements *)
(* Each is said of the history of any build whose outcomes keep List's rules (`Hist`): the interpreter's histories are among them. *)

(* what List's one record kind and its one carry rule say, computed *)
Lemma recs_lst : List.map recDecl_name (decls_recs (declsOf lst)) = ["rec_1"].
Proof. vm_compute. reflexivity. Qed.
Lemma carry_lst : forall f, In f ["fld_1_1"; "fld_1_2"; "fld_1_3"] ->
  exists x, In (Rule_PChk (Chk_BCarry x)) (spec_rules lst) /\ bCarryArgs_r x = "rec_1" /\ exists y, In (FaE_FaOf y) (bCarryArgs_fae x) /\ faOfArgs_fld y = f.
Proof.
  intros f Hf.
  assert (Hcr : List.flat_map (fun r => match r with Rule_PChk (Chk_BCarry x) => [(bCarryArgs_r x, List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x))] | _ => [] end) rules
                = [("rec_1", ["fld_1_1"; "fld_1_2"; "fld_1_3"])]) by (vm_compute; reflexivity).
  assert (H : In ("rec_1", ["fld_1_1"; "fld_1_2"; "fld_1_3"])
               (List.flat_map (fun r => match r with Rule_PChk (Chk_BCarry x) => [(bCarryArgs_r x, List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae x))] | _ => [] end) rules))
    by (rewrite Hcr; left; reflexivity).
  apply in_flat_map in H. destruct H as [ru [Hru Hin]].
  destruct ru as [a|a|a|a|a]; simpl in Hin; try contradiction. destruct a; simpl in Hin; try contradiction.
  destruct Hin as [E|[]]. injection E as E1 E2. exists b. split; [exact Hru|]. split; [exact E1|].
  assert (Hm : In f (List.map (fun e => match e with FaE_FaOf y => faOfArgs_fld y end) (bCarryArgs_fae b))) by (rewrite E2; exact Hf).
  apply in_map_iff in Hm. destruct Hm as [e [He Hine]]. destruct e as [y]. exists y. split; [exact Hine|exact He].
Qed.

(* State 1, Check 1.1: every list in the store carries list id, name and author. *)
Theorem list_state_1 : forall st lg, Hist st lg -> forall s, In s st -> has3 s.
Proof.
  intros st lg H s Hs. pose proof (hist_is_hists st lg H) as Hh. pose proof (stores_kept lst list_passes_the_check st Hh) as Sk.
  destruct (kinds_kept lst list_passes_the_check st Hh s Hs) as [d [Hd Hn]].
  assert (Hr : stored_rec s = "rec_1").
  { assert (Hin : In (recDecl_name d) (List.map recDecl_name (decls_recs (declsOf lst)))) by (apply in_map; exact Hd).
    rewrite recs_lst in Hin. destruct Hin as [E|[]]. rewrite <- Hn. symmetry. exact E. }
  unfold has3. split; [exact Hr|].
  assert (Hf : forall f, In f ["fld_1_1"; "fld_1_2"; "fld_1_3"] -> exists v, cellOf s f = Some v).
  { intros f Hf. destruct (carry_lst f Hf) as [x [Hx [Hxr Hy]]]. apply (Sk s f Hs). exists x. split; [exact Hx|]. rewrite Hr. auto. }
  split; [apply Hf; simpl; auto|]. split; [apply Hf; simpl; auto|]. apply Hf; simpl; auto.
Qed.

Lemma ordered_split : forall l1 cm older, ordered (l1 ++ cm :: older)%list -> cond cm older.
Proof. intros l1 cm older. induction l1 as [|x l1 IH]; simpl; intros H; [exact (proj1 H)|exact (IH (proj2 H))]. Qed.

(* Invariant 1.1, Check 1.2 across the committed versions: a list id a Make gives is the key of no earlier commit. *)
Theorem list_invariant_1_1_log : forall st lg, Hist st lg -> forall l1 cm older, lg = (l1 ++ cm :: older)%list ->
  by_act cm = "act_1" -> ~ In (key_of cm) (List.map key_of older).
Proof.
  intros st lg H l1 cm older E Ha. pose proof (inv_order _ _ (hist_inv _ _ H)) as Ho. rewrite E in Ho.
  exact (proj1 (ordered_split l1 cm older Ho) Ha).
Qed.

Lemma ordered_remove_after : forall l1 cm older, ordered ((l1 ++ cm :: older)%list) -> forall r, wrote cm = Write_Remove r ->
  forall cm', In cm' l1 -> key_of cm' <> Some (removal_key r).
Proof.
  intros l1 cm older. induction l1 as [|x l1 IH]; intros Ho r Hr cm' Hc; [contradiction|].
  simpl in Ho. destruct Hc as [<-|Hc].
  - destruct Ho as [[_ H2] _]. apply (H2 cm r); [apply in_or_app; right; left; reflexivity|exact Hr].
  - exact (IH (proj2 Ho) r Hr cm' Hc).
Qed.

(* Invariant 1.2, Check 1.5: after a commit that removes a list id, no later commit names that id. *)
Theorem list_invariant_1_2_log : forall st lg, Hist st lg -> forall l1 cm older r, lg = (l1 ++ cm :: older)%list ->
  wrote cm = Write_Remove r -> forall cm', In cm' l1 -> key_of cm' <> Some (removal_key r).
Proof.
  intros st lg H l1 cm older r E Hr. pose proof (inv_order _ _ (hist_inv _ _ H)) as Ho. rewrite E in Ho.
  exact (ordered_remove_after l1 cm older Ho r Hr).
Qed.

(* Identity 4 for a Make: the id the host allocated names no list now in the store. *)
Theorem list_make_id_fresh : forall st lg c, Hist st lg -> identity_4 lg c -> call_action c = "act_1" -> forall s, In s st -> id_of s <> Some (call_allocated c).
Proof.
  intros st lg c H Hid Ha s Hs He. apply (Hid Ha). rewrite <- He. apply put_in_key. exact (inv_logged _ _ (hist_inv _ _ H) s Hs).
Qed.

(* List 5, Check 1.4, Check 1.6: what one kept Rename commits keeps the list id and the author of the list it renames and changes the name. *)
Theorem list_rename_step : forall h st c ans ws, meaning.kept lst h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
  call_action c = "act_2" -> forall p, In (Write_Put p) (commit_writes h st c ws) ->
  exists s0, In s0 st /\ id_of s0 = id_of p /\ cellOf s0 "fld_1_3" = cellOf p "fld_1_3" /\ cellOf s0 "fld_1_2" <> cellOf p "fld_1_2".
Proof.
  intros h st c ans ws Hk Ha p Hp. destruct (kshape_of_kept h st c ans ws Hk) as [[Hb _]|[[_ Hb]|[[Hb _]|[Hb _]]]]; try (rewrite Ha in Hb; discriminate).
  destruct Hb as [Hfw|[s0 [p0 [t [k [Hs0 [Hr [Hk0 [Hne [Hfw [Hr' [H1 [H2 H3]]]]]]]]]]]]]; rewrite Hfw in Hp; [contradiction|].
  simpl in Hp. destruct Hp as [Hp|[]]. inversion Hp; subst.
  exists s0. split; [exact Hs0|]. split; [unfold id_of; rewrite H1; exact Hk0|]. split; [symmetry; exact H3|].
  rewrite H2. exact Hne.
Qed.

(* List 5 at the store: an action other than Make leaves no list in the store whose id the store did not hold before. *)
Theorem list_5_no_new_id : forall h st c ans ws, meaning.kept lst h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
  call_action c <> "act_1" -> forall s', In s' (List.fold_left apply_write (commit_writes h st c ws) st) -> exists s, In s st /\ id_of s = id_of s'.
Proof.
  intros h st c ans ws Hk Hn s' Hs'. destruct (kshape_of_kept h st c ans ws Hk) as [[Hb _]|[[_ Hb]|[[_ Hb]|[_ Hfw]]]]; try (exfalso; apply Hn; exact Hb).
  - destruct Hb as [Hfw|[s0 [p [t [k [Hs0 [Hr [Hk0 [Hne [Hfw [Hr' [H1 [H2 H3]]]]]]]]]]]]]; rewrite Hfw in Hs'; simpl in Hs'; [exists s'; auto|].
    apply in_apply_put in Hs'. destruct Hs' as [->|[Hs' _]].
    + exists s0. split; [exact Hs0|]. unfold id_of. rewrite H1. exact Hk0.
    + exists s'. auto.
  - destruct Hb as [Hfw|[s0 [k [Hs0 [Hr [Hk0 Hfw]]]]]]; rewrite Hfw in Hs'; simpl in Hs'; [exists s'; auto|].
    apply in_apply_remove in Hs'. exists s'. split; [tauto|reflexivity].
  - rewrite Hfw in Hs'. simpl in Hs'. exists s'. auto.
Qed.

(* List 5: a Rename and a Read leave every list id the store held. *)
Theorem list_5_rename_read_keep_ids : forall h st c ans ws, meaning.kept lst h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
  (call_action c = "act_2" \/ call_action c = "act_4") ->
  forall s, In s st -> exists s', In s' (List.fold_left apply_write (commit_writes h st c ws) st) /\ id_of s' = id_of s.
Proof.
  intros h st c ans ws Hk Hn s Hs. destruct (kshape_of_kept h st c ans ws Hk) as [[Hb _]|[[_ Hb]|[[Hb _]|[_ Hfw]]]];
    try (exfalso; destruct Hn as [Hn|Hn]; rewrite Hn in Hb; discriminate).
  - destruct Hb as [Hfw|[s0 [p [t [k [Hs0 [Hr [Hk0 [Hne [Hfw [Hr' [H1 [H2 H3]]]]]]]]]]]]]; rewrite Hfw; simpl; [exists s; auto|].
    destruct (same_place s p) eqn:Esp.
    + exists p. split; [left; reflexivity|]. unfold same_place in Esp. apply andb_true_iff in Esp. destruct Esp as [_ Esp]. apply opt_eqb_str in Esp. symmetry. exact Esp.
    + exists s. split; [apply in_apply_put; right; split; [exact Hs|exact Esp]|reflexivity].
  - rewrite Hfw. simpl. exists s. auto.
Qed.


(* ============================================================================================ step 3: what a call commits is what it leaves of each record, once *)
(* A build puts a new list with a wrong author and then, in the same call, puts it again with the right one. Every rule of List is kept (the last write to a
   record stands), and what the call commits is the one list. Over the bare list of writes the call would put two versions of one id with two authors,
   which breaks Invariant 1.1 and Invariant 2.1. *)
Definition host3 : Host := Build_Host (fun s => String.eqb s "") (fun s => String.prefix "!" s) (fun s => hydra.core.lib.strings.length s) [3] (fun _ => None).
Definition make_call : Call := Build_Call "act_1" [Input_Text "x"; Input_Text "y"] "N1" None.
Definition twice (o : Outcome) : Outcome :=
  match o with Outcome_Answered a => Outcome_Answered (Build_Answered (answered_answer a) (Write_Put (mk3 "N1" "x" "zzz") :: answered_writes a)) | o => o end.
Definition twice_outcome : Outcome := twice (interpret lst host3 make_call []).

Example twice_keeps_every_rule : meaning.kept lst host3 [] make_call twice_outcome = true.
Proof. vm_compute. reflexivity. Qed.
Example twice_writes_two_authors_of_one_id :
  match twice_outcome with
  | Outcome_Answered a => answered_writes a = [Write_Put (mk3 "N1" "x" "zzz"); Write_Put (mk3 "N1" "x" "y")]
  | _ => False end.
Proof. vm_compute. reflexivity. Qed.
Example twice_bare_versions_disagree : id_of (mk3 "N1" "x" "zzz") = id_of (mk3 "N1" "x" "y") /\ cellOf (mk3 "N1" "x" "zzz") "fld_1_3" <> cellOf (mk3 "N1" "x" "y") "fld_1_3".
Proof. split; [reflexivity|]. vm_compute. discriminate. Qed.
Example twice_commits_one_list :
  match twice_outcome with
  | Outcome_Answered a => commit_writes host3 [] make_call (answered_writes a) = [Write_Put (mk3 "N1" "x" "y")]
  | _ => False end.
Proof. vm_compute. reflexivity. Qed.

Print Assumptions hist_inv.
Print Assumptions kshape_of_kept.
Print Assumptions list_state_1.
Print Assumptions list_invariant_1_1_log.
Print Assumptions list_invariant_1_2_log.
Print Assumptions list_make_id_fresh.
Print Assumptions list_rename_step.
Print Assumptions list_5_no_new_id.
Print Assumptions list_5_rename_read_keep_ids.
