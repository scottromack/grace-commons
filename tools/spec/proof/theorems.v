(* theorems.v: the interpreter keeps every rule, and a build that keeps every rule gives the interpreter's outcome (unit `spec-first: what each
   rule form means, the two theorems, and List checked, in Rocq`, step 5). DRAFT: the refuses line first. *)
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp meaning_i reading answers writes.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the call as the interpreter runs it *)
Definition run_cx (cx : Ctx) : Outcome :=
  match refusalOf cx with
  | Some w => Outcome_Refused w
  | None => match answerOf cx (writesOf cx) with
            | Some ans => Outcome_Answered (Build_Answered ans (writesOf cx))
            | None => Outcome_Unreadable tt
            end
  end.

Lemma find_act : forall (sp : Spec) (c : Call),
  hydra.core.lib.lists.find (fun a => eqStr (actDecl_name a) (call_action c)) (decls_acts (declsOf sp)) =
  List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp)).
Proof. intros. rewrite lists_find. apply find_congr. intros a. apply eqStr_spec. Qed.

Lemma interpret_none : forall sp h c st, read_call sp h st c = None -> interpret sp h c st = Outcome_Unreadable tt.
Proof.
  intros sp h c st H. unfold read_call in H. unfold interpret.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp))) eqn:E; try discriminate.
  unfold hydra.core.lib.optionals.match_ at 1. rewrite find_act, E. reflexivity.
Qed.

Lemma interpret_some : forall sp h c st cx, read_call sp h st c = Some cx -> interpret sp h c st = run_cx cx.
Proof.
  intros sp h c st cx H. unfold read_call in H. unfold interpret.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp))) as [a|] eqn:E; try discriminate.
  inversion H. subst cx. unfold hydra.core.lib.optionals.match_ at 1. rewrite find_act, E. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ the refuses line *)
Lemma strings_concat4 : forall a b c d, hydra.core.lib.strings.concat [a; b; c; d] = a ++ b ++ c ++ d.
Proof.
  intros a b c d. unfold hydra.core.lib.strings.concat. simpl. rewrite !append_assoc_s. reflexivity.
Qed.

Lemma any_b_flat_map : forall {A B} (f : B -> bool) (g : A -> list B) (xs : list A),
  any_b (List.map f (List.flat_map g xs)) = existsb (fun x => any_b (List.map f (g x))) xs.
Proof.
  intros A B f g xs. induction xs as [|x xs IH]; simpl.
  - reflexivity.
  - rewrite List.map_app, any_b_existsb, existsb_app, <- !any_b_existsb, IH. reflexivity.
Qed.

Lemma refusalHolds_any : forall cx n,
  refusalHolds cx n = any_b (List.map (fun x => (eqStr (refusalWordOf x) n && cndHeld cx (rDoArgs_cnd x))%bool) (refusalRules cx)).
Proof. intros. reflexivity. Qed.

Lemma flat_map_single : forall {A} (l : list A), List.flat_map (fun x => [x]) l = l.
Proof. induction l as [|a l IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma refusalRules_flat : forall cx,
  refusalRules cx = List.flat_map (fun r => match r with
                                            | Rule_PRun (Run_RDo x) => if String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx)) then match rDoArgs_eff x with Eff_ERefuse _ => [x] | _ => [] end else []
                                            | _ => [] end) (ctx_rules cx).
Proof.
  intros cx. rewrite <- (bind_refusalRules cx (fun x => [x])). unfold hydra.core.lib.lists.bind. rewrite flat_map_single. reflexivity.
Qed.

Lemma refusalHolds_spec : forall cx j, refusalHolds cx (rfs_name cx j) = rule_gives cx j.
Proof.
  intros cx j. rewrite refusalHolds_any, refusalRules_flat, any_b_flat_map. unfold rule_gives.
  apply existsb_congr. intros [u|c|h|h|l]; try reflexivity. destruct u as [x]. unfold on_action.
  destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))); simpl; [|reflexivity].
  unfold refusalWordOf, refusalWord, hydra.core.lib.optionals.match_. simpl. unfold any_b. simpl.
  destruct (rDoArgs_eff x) as [w|p|y|r|w] eqn:Ee; try reflexivity. simpl. rewrite eqStr_spec. rewrite Ee. rewrite ?orb_false_r. reflexivity.
Qed.

Lemma holdsAt_spec : forall cx j, holdsAt cx j = refusal_holds cx j.
Proof.
  intros cx j. unfold holdsAt, refusal_holds, contract_gives, word_at.
  rewrite strings_concat4. 
  change (hydra.core.lib.logic.or ?a ?b) with (a || b)%bool. 
  fold (rfs_name cx j). rewrite refusalHolds_spec.
  unfold hydra.core.lib.optionals.match_, hydra.core.lib.logic.and, hydra.core.lib.logic.or.
  change (hydra.core.lib.math.sub j 1) with (j - 1).
  destruct (hydra.core.lib.lists.at_ (j - 1) (actDecl_refuses (ctx_act cx))) as [w|]; [|reflexivity].
  rewrite eqStr_spec. reflexivity.
Qed.

Lemma refusalOf_spec : forall cx,
  refusalOf cx = match List.find (refusal_holds cx) (places cx) with Some j => word_at cx j | None => None end.
Proof.
  intros cx. unfold refusalOf, places, word_at.
  change (hydra.core.lib.lists.length (actDecl_refuses (ctx_act cx))) with (hydra.core.lib.lists.length (actDecl_refuses (ctx_act cx))).
  rewrite lists_find. 
  assert (E : List.find (fun j => holdsAt cx j) (indices (hydra.core.lib.lists.length (actDecl_refuses (ctx_act cx)))) =
              List.find (refusal_holds cx) (indices (hydra.core.lib.lists.length (actDecl_refuses (ctx_act cx))))).
  { apply find_congr. intros j. apply holdsAt_spec. }
  rewrite E. unfold hydra.core.lib.optionals.match_.
  destruct (List.find (refusal_holds cx) _); [|reflexivity].
  reflexivity.
Qed.

Lemma atNat_some : forall {A} (xs : list A) n, (n < List.length xs)%nat -> exists w, hydra.core.lib.lists.atNat n xs = Some w.
Proof.
  induction xs as [|x xs IH]; intros n H; simpl in H; [lia|]. destruct n as [|n]; simpl; [eexists; reflexivity|]. apply IH. lia.
Qed.
Lemma word_at_some : forall cx j, In j (places cx) -> exists w, word_at cx j = Some w.
Proof.
  intros cx j H. unfold places in H. apply indices_spec in H. unfold word_at, hydra.core.lib.lists.at_.
  unfold hydra.core.lib.lists.length in H.
  destruct (Z.ltb (j - 1) 0) eqn:E; [apply Z.ltb_lt in E; lia|].
  apply atNat_some. lia.
Qed.

(* Refusal 1: the call is refused only with the first refusal on the line that holds *)
Theorem refusal_line_kept : forall cx, keeps_refusal_line cx (run_cx cx) = true.
Proof.
  intros cx. unfold run_cx. rewrite refusalOf_spec.
  destruct (List.find (refusal_holds cx) (places cx)) as [j|] eqn:Ef.
  - destruct (word_at cx j) as [w|] eqn:Ew.
    + simpl. unfold keeps_refusal_line.
      destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [H1 [H2 H3]].
      apply existsb_exists. exists j. split; [exact H2|].
      rewrite Ew. simpl. rewrite eqb_reflx_str. simpl. rewrite H1. simpl.
      apply forallb_forall. intros i Hi. destruct (Z.ltb i j) eqn:Eij; simpl.
      * apply Z.ltb_lt in Eij. rewrite (H3 i Hi Eij). reflexivity.
      * reflexivity.
    + exfalso. destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [H1 [H2 H3]]. destruct (word_at_some cx j H2) as [w Hw]. rewrite Ew in Hw. discriminate.
  - destruct (answerOf cx (writesOf cx)); simpl; apply forallb_forall; intros j Hj; rewrite (find_none_all _ _ Ef j Hj); reflexivity.
Qed.

(* a refusal rule of the action whose condition holds, decided: the refusal at its place on the line holds *)
Lemma rule_gives_of : forall cx x j w, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> on_action cx (rDoArgs_a x) = true -> rDoArgs_eff x = Eff_ERefuse w -> cndHeld cx (rDoArgs_cnd x) = true ->
  rfs_name cx j = w -> rule_gives cx j = true.
Proof.
  intros cx x j w Hin Ha He Hc Hj. unfold rule_gives. apply existsb_exists. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|].
  rewrite Ha, He, Hc. simpl. rewrite <- Hj. rewrite eqb_reflx_str. reflexivity.
Qed.

Theorem refuse_kept : forall cx x w, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> rDoArgs_eff x = Eff_ERefuse w ->
  (on_action cx (rDoArgs_a x) = true -> exists j, In j (places cx) /\ rfs_name cx j = w) ->
  keeps_refuse cx (rDoArgs_a x) (rDoArgs_cnd x) w (run_cx cx) = true.
Proof.
  intros cx x w Hin He Hline. unfold keeps_refuse.
  destruct (on_action cx (rDoArgs_a x)) eqn:Ha; [|reflexivity].
  destruct (cndHeld cx (rDoArgs_cnd x)) eqn:Hc; [|reflexivity]. cbv beta iota delta [andb].
  destruct (Hline eq_refl) as [j [Hj Hn]].
  assert (Hh : refusal_holds cx j = true) by (unfold refusal_holds; rewrite (rule_gives_of cx x j w Hin Ha He Hc Hn); reflexivity).
  unfold run_cx. rewrite refusalOf_spec.
  destruct (List.find (refusal_holds cx) (places cx)) as [j'|] eqn:Ef.
  - destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [H1 [H2 H3]].
    destruct (word_at_some cx j' H2) as [w' Hw]. rewrite Hw. cbv beta iota.
    apply existsb_exists. exists j. split; [exact Hj|]. rewrite Hn. rewrite eqb_reflx_str. try rewrite andb_true_l.
    unfold listed_by. apply existsb_exists. exists j'. split; [exact H2|].
    assert (Hle : j' <= j).
    { destruct (Z_le_gt_dec j' j) as [H|H]; [exact H|]. exfalso. specialize (H3 j Hj). assert (j < j') by lia. rewrite (H3 H0) in Hh. discriminate. }
    apply andb_true_intro. split; [apply Z.leb_le; exact Hle|]. rewrite Hw. simpl. rewrite eqb_reflx_str. reflexivity.
  - exfalso. pose proof (find_none_all _ _ Ef j Hj). rewrite Hh in H. discriminate.
Qed.
Print Assumptions refuse_kept.

(* ------------------------------------------------------------------------------------------------ the refused half of the second theorem *)
(* A build that keeps Refusal 1's line refuses exactly where the interpreter does, with the same word: no rule is needed for it. *)
Lemma refused_agree : forall cx w, keeps_refusal_line cx (Outcome_Refused w) = true -> refusalOf cx = Some w.
Proof.
  intros cx w H. rewrite refusalOf_spec. unfold keeps_refusal_line in H.
  apply existsb_exists in H. destruct H as [j [Hj H]].
  apply andb_prop in H. destruct H as [H Hall]. apply andb_prop in H. destruct H as [Hw Hh].
  assert (Hf : List.find (refusal_holds cx) (places cx) = Some j).
  { destruct (List.find (refusal_holds cx) (places cx)) as [j'|] eqn:Ef.
    - destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [H1 [H2 H3]].
      assert (j' = j).
      { destruct (Z.lt_trichotomy j' j) as [Hl|[He|Hg]]; [|exact He|exfalso].
        - exfalso. rewrite forallb_forall in Hall. specialize (Hall j' H2). rewrite (proj2 (Z.ltb_lt _ _) Hl), H1 in Hall. discriminate.
        - rewrite (H3 j Hj Hg) in Hh. discriminate. }
      subst. reflexivity.
    - pose proof (find_none_all _ _ Ef j Hj). rewrite Hh in H. discriminate. }
  rewrite Hf. unfold opt_eqb in Hw. destruct (word_at cx j) as [w'|]; [|discriminate].
  apply String.eqb_eq in Hw. subst. reflexivity.
Qed.

Lemma unrefused_agree : forall cx o, (forall w, o <> Outcome_Refused w) -> keeps_refusal_line cx o = true -> refusalOf cx = None.
Proof.
  intros cx o Ho H. rewrite refusalOf_spec. destruct o as [w|a|u]; [exfalso; apply (Ho w); reflexivity| |];
  unfold keeps_refusal_line in H;
  (destruct (List.find (refusal_holds cx) (places cx)) as [j|] eqn:Ef; [|reflexivity]);
  destruct (find_first_sorted _ _ _ (indices_sorted _) Ef) as [H1 [H2 H3]];
  rewrite forallb_forall in H; specialize (H j H2); rewrite H1 in H; discriminate.
Qed.


(* ================================================================================================ the two theorems *)
(* What a spec the check passes gives, of one call, that the theorems lean on (each a point of the check; the Prop for each, and where it
   comes from, is beside its definition):
   - the refusals a rule gives stand on its action's refuses line (point refusal-no-rule);
   - writes.v's WfWrites (identify-twice, host-gives-nonkey, two-writes-one-field, replace-key, give-and-name, takeout-and-replace,
     nowrite-over-effect);
   - answers.v's WfAnswers (answer-twice, answer-uncovered). *)
Definition WfRefusals (cx : Ctx) : Prop :=
  forall x w, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> rDoArgs_eff x = Eff_ERefuse w -> on_action cx (rDoArgs_a x) = true ->
              exists j, In j (places cx) /\ rfs_name cx j = w.
(* some answer rule of the call's action holds (the cover points: answer-missing, answer-not-total, answer-uncovered; answers_cover.v proves it
   from the check, wf_from_check.v's `cover_of_check`) *)
Definition WfCover (cx : Ctx) : Prop := exists q, In q (answer_rules cx) /\ fst q = true.
(* every rule of the call's action has a meaning: none gives a value, none replaces with what the host allocates, and none is of the fifth kind (PLat) (the check's form-without-a-meaning; wf_link.v's `meant_of_check`) *)
Definition unmeant_eff (e : Eff) : bool :=
  match e with
  | Eff_ESet _ => match setsOf e with [] => true | _ => false end
  | _ => false
  end.
Definition WfMeant (cx : Ctx) : Prop :=
  (forall x, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> unmeant_eff (rDoArgs_eff x) = true -> on_action cx (rDoArgs_a x) = false) /\
  (forall l, In (Rule_PLat l) (ctx_rules cx) -> on_action cx (pLatArgs_a l) = false).
Definition WfCall (cx : Ctx) : Prop := WfRefusals cx /\ WfWrites cx /\ WfAnswers cx /\ WfCover cx /\ WfMeant cx.
(* the call at hand is well-formed (its action's points of the check are none, wf_link.v); of every call of a spec, WfSpec *)
Definition WfAt (sp : Spec) (h : Host) (st : list Stored) (c : Call) : Prop := forall cx, read_call sp h st c = Some cx -> WfCall cx.
Definition WfSpec (sp : Spec) : Prop := forall h st c cx, read_call sp h st c = Some cx -> WfCall cx.

Lemma Hpay_of : forall cx, WfWrites cx -> Hpay cx.
Proof. intros cx Wf pay. exact (says_interface cx pay Wf). Qed.

Lemma run_cx_none : forall cx, refusalOf cx = None -> run_cx cx = oI cx.
Proof. intros cx H. unfold run_cx, oI. rewrite H. reflexivity. Qed.

Ltac unread := unfold keeps_rule, keeps_give, keeps_replace, keeps_unmeant, keeps_takeout, keeps_nowrite; simpl; rewrite ?andb_false_r; reflexivity.
(* a rule that is not a refusal says nothing of a refused call *)
Lemma keeps_vac : forall cx ru w, (match ru with Rule_PRun (Run_RDo x) => match rDoArgs_eff x with Eff_ERefuse _ => False | _ => True end | _ => True end) -> keeps_rule cx ru (Outcome_Refused w) = true.
Proof.
  intros cx ru w H. destruct ru as [[x]|c|h|h|l]; try (first [reflexivity | (unfold keeps_rule, keeps_unmeant; simpl; rewrite ?andb_false_r; reflexivity)]). unfold keeps_rule. cbv zeta. destruct (rDoArgs_eff x) as [v|p|y|r|v]; try (exfalso; exact H).
  - unfold keeps_answer. simpl. rewrite ?andb_false_r. reflexivity.
  - destruct (setsOf (Eff_ESet y)) as [|f l]; [unfold keeps_unmeant; simpl; rewrite ?andb_false_r; reflexivity|].
    apply forallb_forall. intros g _. unfold keeps_set. destruct (fieldSet_becomes g); [|destruct (fieldSet_made g)]; unfold keeps_give, keeps_giveval, keeps_replace; simpl; rewrite ?andb_false_r; reflexivity.
  - unfold keeps_takeout. simpl. rewrite ?andb_false_r. reflexivity.
  - unfold keeps_nowrite. simpl. rewrite ?andb_false_r. reflexivity.
Qed.

(* one rule of one call, its form read of the effect the rule has *)
Ltac kr Ee := unfold keeps_rule; cbv zeta; cbv iota; rewrite Ee; cbv iota.
Ltac refd Ef Ee := unfold run_cx; rewrite Ef; apply keeps_vac; simpl; rewrite Ee; exact I.

Lemma rule_kept : forall cx, WfCall cx -> forall ru, In ru (ctx_rules cx) -> keeps_rule cx ru (run_cx cx) = true.
Proof.
  intros cx [Wr [Ww [Wa [Wcv Wm]]]] ru Hin. destruct ru as [[x]|c|h|h|l]; try reflexivity.
  destruct (rDoArgs_eff x) as [w|p|y|r|v] eqn:Ee.
  - (* refuse *) kr Ee. apply refuse_kept; [exact Hin|exact Ee|]. intros Ha. exact (Wr x w Hin Ee Ha).
  - (* answer *) destruct (refusalOf cx) as [w|] eqn:Ef.
    + refd Ef Ee.
    + rewrite (run_cx_none cx Ef). apply (answers_kept cx (Hpay_of cx Ww) Wa); [exact Hin|]. unfold is_answer_rule; rewrite Ee; reflexivity.
  - (* a set *) pose proof (sets_le1 (rDoArgs_eff x)) as H1. rewrite Ee in H1.
    destruct (setsOf (Eff_ESet y)) as [|f [|g l]] eqn:Es; [| |destruct H1].
    + (* no meaning: a give of a value, or a replace with what the host allocates; the check has none of its action *) kr Ee. rewrite Es. unfold keeps_unmeant.
      rewrite ((proj1 Wm) x Hin (ltac:(rewrite Ee; unfold unmeant_eff; rewrite Es; reflexivity))). reflexivity.
    + destruct f as [r fld mm b]. destruct b as [u|v]; destruct (refusalOf cx) as [w|] eqn:Ef.
      * refd Ef Ee.
      * (* give *) rewrite (run_cx_none cx Ef). unfold oI. destruct (answerOf cx (writesOf cx)) as [ans|];
          [|kr Ee; rewrite Es; simpl; unfold keeps_set; simpl; unfold keeps_give; simpl; rewrite ?andb_false_r; reflexivity].
        destruct u. assert (Hi : In (Build_FieldSet r fld mm (Becomes_Allocated tt)) (setsOf (rDoArgs_eff x))) by (rewrite Ee, Es; left; reflexivity).
        pose proof (sets_allocated_made _ _ _ _ Hi) as Hm. subst mm.
        kr Ee. rewrite Es. simpl. unfold keeps_set. simpl. rewrite andb_true_r. apply give_kept; [assumption|exact Hin|]. unfold is_give. rewrite Ee. rewrite Es. left. reflexivity.
      * refd Ef Ee.
      * destruct mm.
        -- (* give of a value *) rewrite (run_cx_none cx Ef). unfold oI. destruct (answerOf cx (writesOf cx)) as [ans|];
             [|kr Ee; rewrite Es; simpl; unfold keeps_set; simpl; unfold keeps_giveval; simpl; rewrite ?andb_false_r; reflexivity].
           kr Ee. rewrite Es. simpl. unfold keeps_set. simpl. rewrite andb_true_r. apply giveval_kept; [assumption|exact Hin|]. rewrite Ee. rewrite Es. left. reflexivity.
        -- (* replace *) rewrite (run_cx_none cx Ef). unfold oI. destruct (answerOf cx (writesOf cx)) as [ans|];
             [|kr Ee; rewrite Es; simpl; unfold keeps_set; simpl; unfold keeps_replace; simpl; rewrite ?andb_false_r; reflexivity].
           kr Ee. rewrite Es. simpl. unfold keeps_set. simpl. rewrite andb_true_r. apply replace_kept; [assumption|exact Hin|]. rewrite Ee. rewrite Es. left. reflexivity.
  - (* take out *) destruct (refusalOf cx) as [w|] eqn:Ef.
    + refd Ef Ee.
    + rewrite (run_cx_none cx Ef). unfold oI. destruct (answerOf cx (writesOf cx)) as [ans|]; [|kr Ee; unfold keeps_takeout; simpl; rewrite ?andb_false_r; reflexivity].
      kr Ee. apply takeout_kept; [exact Hin|exact Ee].
  - (* not write *) destruct (refusalOf cx) as [w|] eqn:Ef.
    + refd Ef Ee.
    + rewrite (run_cx_none cx Ef). unfold oI. destruct (answerOf cx (writesOf cx)) as [ans|]; [|kr Ee; unfold keeps_nowrite; simpl; rewrite ?andb_false_r; reflexivity].
      kr Ee. eapply nowrite_kept; [assumption|exact Hin|exact Ee].
  - (* a rule of the fifth kind: no meaning, and the check has none of its action *) unfold keeps_rule, keeps_unmeant. rewrite ((proj2 Wm) l Hin). reflexivity.
Qed.

Lemma lines_kept : forall cx, WfCall cx -> keeps_lines cx (run_cx cx) = true.
Proof.
  intros cx [Wr [Ww [Wa [Wcv Wm]]]]. unfold keeps_lines. apply andb_true_intro. split; [apply andb_true_intro; split|].
  - apply refusal_line_kept.
  - destruct (refusalOf cx) as [w|] eqn:Ef.
    + unfold run_cx; rewrite Ef; reflexivity.
    + rewrite (run_cx_none cx Ef). unfold oI. destruct (answerOf cx (writesOf cx)) as [ans|]; [|unread].
      apply writes_named_kept; assumption.
  - destruct (refusalOf cx) as [w|] eqn:Ef.
    + unfold run_cx; rewrite Ef; reflexivity.
    + rewrite (run_cx_none cx Ef). apply (answers_only_kept cx (Hpay_of cx Ww) Wa).
Qed.

(* THE FIRST THEOREM: for a spec the check passes, the interpreter keeps every run rule, on every host, every snapshot and every call. *)
Theorem interpreter_keeps_every_rule_at : forall sp h st c, WfAt sp h st c -> kept sp h st c (interpret sp h c st) = true.
Proof.
  intros sp h st c Wf. unfold kept. destruct (read_call sp h st c) as [cx|] eqn:Er.
  - rewrite (interpret_some sp h c st cx Er). pose proof (Wf cx Er) as W.
    apply andb_true_intro. split; [apply forallb_forall; intros ru Hin; apply (rule_kept cx W ru Hin)|apply lines_kept, W].
  - rewrite (interpret_none sp h c st Er). reflexivity.
Qed.
Print Assumptions interpreter_keeps_every_rule_at.

Theorem interpreter_keeps_every_rule : forall sp, WfSpec sp -> keeps_every_rule sp (fun h st c => interpret sp h c st).
Proof. intros sp Wf h st c. exact (interpreter_keeps_every_rule_at sp h st c (Wf h st c)). Qed.
Print Assumptions interpreter_keeps_every_rule.

(* THE SECOND THEOREM: for a spec the check passes, a build that keeps every run rule gives the interpreter's outcome on every call: the same
   refusal, or the same answer and writes that leave every record as the interpreter's do. *)
Lemma kept_parts : forall sp h st c o cx, read_call sp h st c = Some cx -> kept sp h st c o = true ->
  (forall ru, In ru (ctx_rules cx) -> keeps_rule cx ru o = true) /\ keeps_lines cx o = true.
Proof.
  intros sp h st c o cx Er H. unfold kept in H. rewrite Er in H. apply andb_prop in H. destruct H as [H1 H2]. split; [|exact H2].
  intros ru Hin. rewrite forallb_forall in H1. exact (H1 ru Hin).
Qed.

Lemma lines_parts : forall cx o, keeps_lines cx o = true ->
  keeps_refusal_line cx o = true /\ keeps_writes_named cx o = true /\ keeps_answers_only cx o = true.
Proof.
  intros cx o H. unfold keeps_lines in H. apply andb_prop in H. destruct H as [H H3]. apply andb_prop in H. destruct H as [H1 H2]. auto.
Qed.

Theorem an_outcome_that_keeps_every_rule_gives_the_interpreters_at : forall sp h st c, WfAt sp h st c -> forall o,
  kept sp h st c o = true -> same_outcome sp h st c o (interpret sp h c st) = true.
Proof.
  intros sp h st c Wf o Hk. unfold same_outcome.
  destruct (read_call sp h st c) as [cx|] eqn:Er.
  - rewrite (interpret_some sp h c st cx Er). pose proof (Wf cx Er) as W. destruct W as [Wr [Ww [Wa [Wcv Wm]]]].
    destruct (kept_parts sp h st c _ cx Er Hk) as [Hrules Hlines]. destruct (lines_parts _ _ Hlines) as [Hrl [Hwn Hao]].
    destruct o as [w|a|u] eqn:Eb.
    + unfold run_cx. rewrite (refused_agree cx w Hrl). apply eqb_reflx_str.
    + assert (Hno : forall w, Outcome_Answered a <> Outcome_Refused w) by (intros w H; discriminate).
      pose proof (unrefused_agree cx _ Hno Hrl) as Hu. rewrite (run_cx_none cx Hu).
      pose proof (answers_complete cx (Outcome_Answered a) (Hpay_of cx Ww) eq_refl (fun ru Hin _ => Hrules ru Hin) Hao) as Hc.
      pose proof (writes_complete cx (Outcome_Answered a) Ww eq_refl Hwn) as Hw.
      unfold oI in *. destruct (answerOf cx (writesOf cx)) as [ans|]; [|discriminate Hc].
      simpl in Hc, Hw |- *. rewrite Hc, Hw. reflexivity.
    + assert (Hno : forall w, Outcome_Unreadable u <> Outcome_Refused w) by (intros w H; discriminate).
      pose proof (unrefused_agree cx _ Hno Hrl) as Hu. rewrite (run_cx_none cx Hu).
      pose proof (answers_complete cx (Outcome_Unreadable u) (Hpay_of cx Ww) eq_refl (fun ru Hin _ => Hrules ru Hin) Hao) as Hc.
      unfold oI in *. destruct (answerOf cx (writesOf cx)) as [ans|]; [discriminate Hc|reflexivity].
  - rewrite (interpret_none sp h c st Er). unfold kept in Hk. rewrite Er in Hk. rewrite Hk. reflexivity.
Qed.
Print Assumptions an_outcome_that_keeps_every_rule_gives_the_interpreters_at.

Theorem keeping_every_rule_gives_the_interpreters_outcome : forall sp, WfSpec sp -> forall (b : Build), keeps_every_rule sp b ->
  forall h st c, same_outcome sp h st c (b h st c) (interpret sp h c st) = true.
Proof. intros sp Wf b Hb h st c. exact (an_outcome_that_keeps_every_rule_gives_the_interpreters_at sp h st c (Wf h st c) _ (Hb h st c)). Qed.
Print Assumptions keeping_every_rule_gives_the_interpreters_outcome.
