(* list_total.v: a call that names an action of List is refused or answered, never unreadable, on every store whose lists each carry
   list id, name and author (State 1) (unit `spec-first: what each rule form means, the two theorems, and List checked, in Rocq`, step 6).
   Without it both theorems hold of a spec that answers nothing: `Outcome_Unreadable` keeps no rule. Nothing is assumed of the host. *)
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_data meaning_i reading writes answers theorems list_history.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* State 1: every list in the store carries list id, name and author. *)
Definition state_1 (st : list Stored) : Prop := forall s, In s st -> stored_rec s = "rec_1" -> has3 s.

Definition list_actions : list string := ["act_1"; "act_2"; "act_3"; "act_4"].

(* ------------------------------------------------------------------------------------------------ the writes of a call not refused *)
Theorem shape_of_cx : forall h st c cx, read_call lst h st c = Some cx -> refusalOf cx = None -> shape c st (writesOf cx).
Proof.
  intros h st c cx Er Ef.
  destruct (read_facts h st c cx Er) as [Hr [Hd [Hs [Hal [Hin [Hn Hact]]]]]].
  rewrite writesOf_split, (eff_flat cx Hr). destruct (repl_part cx Hr) as [Rp|[s0 [t [Ra [Rh Rp]]]]]; rewrite Rp.
  - (* no replacement *)
    destruct Hact as [Ha|[Ha|[Ha|Ha]]]; destruct A_facts as [F0 [F1 [F2 F3]]]; rewrite Ha in Hn.
    + (* Make *)
      destruct F0 as [Fn [Fi _]]. left. split; [rewrite <- Hn; exact Fn|].
      assert (Hc : contractRefuses cx = false) by (apply not_refused_contract; [left; exact Ha|exact Ef]).
      destruct (inputs_text2 cx) as [t1 [t2 Hi]]; [|exact Hc|].
      { rewrite Hin, Ha. apply callInputs_two. right. left. exact Fi. }
      exists t1, t2. rewrite on_action_name, on_action_name, Ha, Fn. simpl. unfold put_of_give.
      destruct give_facts as [_ [Gr Gk]]. rewrite Gr. unfold host_key in Gk. rewrite Gk, Hal. rewrite (givenCells_lst cx _ t1 t2 Hd); [reflexivity| |exact Hi]. rewrite Ha. exact Fi.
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

(* ------------------------------------------------------------------------------------------------ facts of the four actions *)
Lemma A_more :
  (actDecl_no (A 0) = "1" /\ actDecl_arms (A 0) = [Arm_ArmFld (Build_ArmFldArgs "rec_1" "fld_1_1")]) /\
  (actDecl_no (A 1) = "2" /\ actDecl_arms (A 1) = [Arm_ArmMem "mem_7"]) /\
  (actDecl_no (A 2) = "3" /\ actDecl_arms (A 2) = [Arm_ArmMem "mem_7"]) /\
  (actDecl_no (A 3) = "4" /\ actDecl_arms (A 3) =
     [Arm_ArmCall (Build_ArmCallArgs "mem_8" "rec_1" [FlE_FlOf (Build_FlOfArgs "rec_1" "fld_1_2"); FlE_FlOf (Build_FlOfArgs "rec_1" "fld_1_3")]); Arm_ArmMem "mem_9"]).
Proof. Transparent A. vm_compute. repeat split; reflexivity. Qed.
Opaque A.

Lemma mem_word : forall cx m, ctx_decls cx = declsOf lst -> (m = "mem_7" \/ m = "mem_8" \/ m = "mem_9") -> exists w, memWord cx m = Some w.
Proof.
  intros cx m Hd Hm. unfold memWord. rewrite Hd. destruct Hm as [-> | [-> | ->]]; vm_compute; eexists; reflexivity.
Qed.

(* the read call exists for each action of List *)
Lemma read_exists : forall h st c, In (call_action c) list_actions -> exists cx, read_call lst h st c = Some cx.
Proof.
  intros h st c H. unfold read_call.
  destruct A_facts as [[F0n _] [[F1n _] [[F2n _] [F3n _]]]].
  assert (Hf : exists a, List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf lst)) = Some a).
  { rewrite acts_four. unfold list_actions in H. destruct H as [E|[E|[E|[E|[]]]]]; rewrite <- E; cbn [List.find]; rewrite ?F0n, ?F1n, ?F2n, ?F3n; simpl; eexists; reflexivity. }
  destruct Hf as [a Ha]. rewrite Ha. eexists. reflexivity.
Qed.

(* a call that names no action of List is unreadable *)
Theorem list_no_action_unreadable : forall h c st, ~ In (call_action c) list_actions -> interpret lst h c st = Outcome_Unreadable tt.
Proof.
  intros h c st Hn. apply interpret_none. unfold read_call.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf lst))) as [a|] eqn:E; [|reflexivity].
  exfalso. apply Hn. apply find_some in E. destruct E as [Hin Hq]. apply String.eqb_eq in Hq.
  destruct A_facts as [[F0n _] [[F1n _] [[F2n _] [F3n _]]]]. rewrite acts_four in Hin. simpl in Hin.
  unfold list_actions. destruct Hin as [<-|[<-|[<-|[<-|[]]]]]; rewrite <- Hq; [rewrite F0n|rewrite F1n|rewrite F2n|rewrite F3n]; simpl; tauto.
Qed.


(* ------------------------------------------------------------------------------------------------ the answer rule holds and its arm reads *)
Lemma pay_unc : forall cx n p, ctx_rules cx = rules -> actDecl_name (ctx_act cx) = n -> (n = "act_1" /\ p = "pay_1_1" \/ n = "act_2" /\ p = "pay_2_1" \/ n = "act_3" /\ p = "pay_3_1") -> answerPay cx = Some p.
Proof.
  intros cx n p Hr Hn Hp. unfold answerPay. rewrite Hr, Hn. destruct Hp as [[-> ->]|[[-> ->]|[-> ->]]]; vm_compute; reflexivity.
Qed.

Lemma pay_read : forall cx b, ctx_rules cx = rules -> actDecl_name (ctx_act cx) = "act_4" -> existsFor cx "rec_1" (Ref_RBare "inp_4_1") = b ->
  answerPay cx = Some (if b then "pay_4_1" else "pay_4_2").
Proof.
  intros cx b Hr Hn Hb. unfold answerPay. rewrite Hr, Hn. cbv -[existsFor]. rewrite Hb. destruct b; reflexivity.
Qed.

Lemma read_text : forall cx t, ctx_decls cx = declsOf lst -> ctx_act cx = A 3 -> ctx_inputs cx = [Input_Text t] ->
  keyText cx "rec_1" = Some t /\ refOperand cx (Ref_RBare "inp_4_1") = Operand_Text t.
Proof.
  intros cx t Hd Ha Hi. destruct A_facts as [_ [_ [_ [F3n [F3i _]]]]]. destruct A_more as [_ [_ [_ [F3o _]]]].
  split.
  - unfold keyText, keyField, fieldWords, recDecl, inputByWords. rewrite Hd, Ha, Hi, F3i. vm_compute. reflexivity.
  - unfold refOperand, inputOf, refName, operandOfInput. rewrite Ha, Hi, F3o. vm_compute. reflexivity.
Qed.

Lemma read_nottext : forall cx u, ctx_decls cx = declsOf lst -> ctx_act cx = A 3 -> ctx_inputs cx = [Input_NotText u] ->
  existsFor cx "rec_1" (Ref_RBare "inp_4_1") = false.
Proof.
  intros cx u Hd Ha Hi. destruct A_more as [_ [_ [_ [F3o _]]]].
  unfold existsFor, refOperand, inputOf, refName, operandOfInput. rewrite Ha, Hi, F3o. vm_compute. reflexivity.
Qed.

Lemma make_ans : forall cx k t1 t2, payAnswer cx [Write_Put (Build_Stored "rec_1" [Build_Cell "fld_1_1" k; Build_Cell "fld_1_2" t1; Build_Cell "fld_1_3" t2])]
  (Arm_ArmFld (Build_ArmFldArgs "rec_1" "fld_1_1")) = Some (Answer_Value k).
Proof. intros. unfold payAnswer. vm_compute. reflexivity. Qed.

Lemma mem_ans : forall cx ws m w, memWord cx m = Some w -> payAnswer cx ws (Arm_ArmMem m) = Some (Answer_Member w).
Proof. intros cx ws m w H. unfold payAnswer. cbv beta iota. rewrite H. reflexivity. Qed.

Lemma leftRecord_nil : forall cx r, leftRecord cx [] r = addressed cx r.
Proof. intros. rewrite leftRecord_spec. reflexivity. Qed.

Lemma read_ans : forall cx s n a w, addressed cx "rec_1" = Some s -> cellOf s "fld_1_2" = Some n -> cellOf s "fld_1_3" = Some a -> memWord cx "mem_8" = Some w ->
  exists ans, payAnswer cx [] (Arm_ArmCall (Build_ArmCallArgs "mem_8" "rec_1" [FlE_FlOf (Build_FlOfArgs "rec_1" "fld_1_2"); FlE_FlOf (Build_FlOfArgs "rec_1" "fld_1_3")])) = Some ans.
Proof.
  intros cx s n a w Hs Hn Ha Hw. unfold payAnswer. cbv -[leftRecord memWord cellOf]. rewrite !leftRecord_nil, Hs, Hw. cbv -[cellOf]. rewrite Hn, Ha. cbv. eexists. reflexivity.
Qed.

Lemma arm_of_facts : forall cx,
  (ctx_act cx = A 0 -> arm_of cx "pay_1_1" = Some (Arm_ArmFld (Build_ArmFldArgs "rec_1" "fld_1_1"))) /\
  (ctx_act cx = A 1 -> arm_of cx "pay_2_1" = Some (Arm_ArmMem "mem_7")) /\
  (ctx_act cx = A 2 -> arm_of cx "pay_3_1" = Some (Arm_ArmMem "mem_7")) /\
  (ctx_act cx = A 3 -> arm_of cx "pay_4_1" = Some (Arm_ArmCall (Build_ArmCallArgs "mem_8" "rec_1" [FlE_FlOf (Build_FlOfArgs "rec_1" "fld_1_2"); FlE_FlOf (Build_FlOfArgs "rec_1" "fld_1_3")]))) /\
  (ctx_act cx = A 3 -> arm_of cx "pay_4_2" = Some (Arm_ArmMem "mem_9")).
Proof.
  intros cx. destruct A_more as [[F0o F0a] [[F1o F1a] [[F2o F2a] [F3o F3a]]]]. unfold arm_of.
  repeat split; intros Ha; rewrite Ha; [rewrite F0o, F0a|rewrite F1o, F1a|rewrite F2o, F2a|rewrite F3o, F3a|rewrite F3o, F3a]; vm_compute; reflexivity.
Qed.

Lemma callInputs_one : forall a ins_, actDecl_ins a = [["list";"id"]] -> exists i1, callInputs a ins_ = [i1].
Proof. intros a ins_ H. unfold callInputs. rewrite H. eexists. vm_compute. reflexivity. Qed.

Lemma answer_total : forall h st c cx, read_call lst h st c = Some cx -> refusalOf cx = None -> state_1 st ->
  exists ans, answerOf cx (writesOf cx) = Some ans.
Proof.
  intros h st c cx Er Ef S1.
  destruct (read_facts h st c cx Er) as [Hr [Hd [Hs [Hal [Hin [Hn Hact]]]]]].
  pose proof (shape_of_cx h st c cx Er Ef) as Sh.
  destruct A_facts as [[F0n [F0i _]] [[F1n _] [[F2n _] [F3n [F3i _]]]]].
  destruct (arm_of_facts cx) as [AM [AR [AD [AC1 AC2]]]].
  rewrite answerOf_spec.
  destruct Hact as [Ha|[Ha|[Ha|Ha]]].
  - (* Make *)
    assert (Hnm : actDecl_name (ctx_act cx) = "act_1") by (rewrite Ha; exact F0n).
    rewrite (pay_unc cx "act_1" "pay_1_1" Hr Hnm (or_introl (conj eq_refl eq_refl))), (AM Ha).
    destruct Sh as [[Hc [t1 [t2 Hw]]]|[[Hc _]|[[Hc _]|[Hc _]]]]; [|rewrite Hn in Hnm; congruence..].
    rewrite Hw, make_ans. eexists. reflexivity.
  - (* Rename *)
    assert (Hnm : actDecl_name (ctx_act cx) = "act_2") by (rewrite Ha; exact F1n).
    rewrite (pay_unc cx "act_2" "pay_2_1" Hr Hnm (or_intror (or_introl (conj eq_refl eq_refl)))), (AR Ha).
    destruct (mem_word cx "mem_7" Hd (or_introl eq_refl)) as [w Hw]. rewrite (mem_ans cx _ _ _ Hw). eexists. reflexivity.
  - (* Delete *)
    assert (Hnm : actDecl_name (ctx_act cx) = "act_3") by (rewrite Ha; exact F2n).
    rewrite (pay_unc cx "act_3" "pay_3_1" Hr Hnm (or_intror (or_intror (conj eq_refl eq_refl)))), (AD Ha).
    destruct (mem_word cx "mem_7" Hd (or_introl eq_refl)) as [w Hw]. rewrite (mem_ans cx _ _ _ Hw). eexists. reflexivity.
  - (* Read *)
    assert (Hnm : actDecl_name (ctx_act cx) = "act_4") by (rewrite Ha; exact F3n).
    destruct Sh as [[Hc _]|[[Hc _]|[[Hc _]|[Hc Hw]]]]; try (rewrite Hn in Hnm; congruence).
    rewrite Hw.
    destruct (callInputs_one (A 3) (call_inputs c) F3i) as [i1 Hi1]. rewrite Ha in Hin. rewrite Hi1 in Hin.
    destruct (mem_word cx "mem_9" Hd (or_intror (or_intror eq_refl))) as [w9 Hw9].
    assert (Hno : existsFor cx "rec_1" (Ref_RBare "inp_4_1") = false -> exists ans, match answerPay cx with
         | Some p => match arm_of cx p with Some arm => payAnswer cx [] arm | None => None end | None => None end = Some ans).
    { intros Hb. rewrite (pay_read cx false Hr Hnm Hb). cbv beta iota. rewrite AC2 by exact Ha. rewrite (mem_ans cx _ _ _ Hw9). eexists. reflexivity. }
    destruct i1 as [t|u].
    + destruct (read_text cx t Hd Ha Hin) as [Hk Ho].
      destruct (storedFor cx "rec_1" t) as [s|] eqn:Esf.
      * destruct (storedFor_in cx "rec_1" t s Hd eq_refl Esf) as [Hin' [Hrec Hcell]]. rewrite Hs in Hin'.
        destruct (S1 s Hin' Hrec) as [_ [_ [[n Hn2] [a Ha3]]]].
        assert (Hex : existsFor cx "rec_1" (Ref_RBare "inp_4_1") = true).
        { unfold existsFor. rewrite Ho. cbv beta iota. rewrite Esf. reflexivity. }
        assert (Hadr : addressed cx "rec_1" = Some s).
        { unfold addressed. rewrite Hk. cbv beta iota. exact Esf. }
        destruct (mem_word cx "mem_8" Hd (or_intror (or_introl eq_refl))) as [w8 Hw8].
        rewrite (pay_read cx true Hr Hnm Hex). cbv beta iota. rewrite AC1 by exact Ha.
        destruct (read_ans cx s n a w8 Hadr Hn2 Ha3 Hw8) as [ans Hans]. rewrite Hans. eexists. reflexivity.
      * apply Hno. unfold existsFor. rewrite Ho. cbv beta iota. rewrite Esf. reflexivity.
    + apply Hno. exact (read_nottext cx u Hd Ha Hin).
Qed.


(* ================================================================================================ the statements *)
Theorem list_total : forall h c st, state_1 st -> In (call_action c) list_actions ->
  (exists w, interpret lst h c st = Outcome_Refused w) \/ (exists ans ws, interpret lst h c st = Outcome_Answered (Build_Answered ans ws)).
Proof.
  intros h c st S1 Hn. destruct (read_exists h st c Hn) as [cx Er]. rewrite (interpret_some lst h c st cx Er). unfold run_cx.
  destruct (refusalOf cx) as [w|] eqn:Ef; [left; exists w; reflexivity|]. right.
  destruct (answer_total h st c cx Er Ef S1) as [ans Ha]. rewrite Ha. exists ans, (writesOf cx). reflexivity.
Qed.

Theorem list_never_unreadable : forall h c st, state_1 st -> In (call_action c) list_actions -> interpret lst h c st <> Outcome_Unreadable tt.
Proof. intros h c st S1 Hn H. destruct (list_total h c st S1 Hn) as [[w E]|[ans [ws E]]]; rewrite H in E; discriminate. Qed.

(* every store a history of List's calls leaves is in State 1, so the statement holds after any history *)
Theorem list_total_on_histories : forall st lg, Hist st lg -> forall h c, In (call_action c) list_actions ->
  (exists w, interpret lst h c st = Outcome_Refused w) \/ (exists ans ws, interpret lst h c st = Outcome_Answered (Build_Answered ans ws)).
Proof. intros st lg H h c Hn. apply list_total; [|exact Hn]. intros s Hs _. exact (list_state_1 st lg H s Hs). Qed.

Print Assumptions list_total.
Print Assumptions list_total_on_histories.
Print Assumptions list_no_action_unreadable.
