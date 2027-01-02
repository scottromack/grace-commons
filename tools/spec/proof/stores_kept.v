(* stores_kept.v: what a call leaves keeps every record whole, for every spec the check passes (unit `spec-first: what a call leaves keeps every record
   whole, for every spec the check passes`, steps 2 and 3).
   `HistS sp` is a history of any build that keeps the rules of sp: it starts at the empty store, and a step is any outcome that keeps every rule of sp on
   that call (`meaning.kept`, the contract's words) on the store the history has left, with what the call commits (`commit_writes_sp`: of the writes of a call
   that name one record, the last) put in and any records dropped. How the host puts a record in place of the one at its place, or takes one out, is not said:
   a store of the history is any store whose every record was in the store before or is a record the call commits. The host's Identity 4 is not used.
   `stores_kept`: for every spec the check passes, every store of a history is one `Stores` (answered_total.v) holds of; `answered_or_refused_after_history`
   is its corollary. List's `Hist` (list_history.v) is a case of `HistS`. Written by hand, once. *)
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading writes answers iface lits theorems writes_link wf_link answered_total.
Require meaning bridge the_two_theorems.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ================================================================================================ what a call commits *)
(* Database 1: the writes of a call commit together, and of the writes to one record the last stands (meaning.v's `final`). So what a call commits is what it
   leaves of each record, once: of the writes that name one record (table and key, meaning.v's `wkey`) the last. *)
Definition same_key_w (cx : Ctx) (w w' : Write) : bool :=
  match meaning.wkey cx w, meaning.wkey cx w' with Some a, Some b => meaning.key_same a b | _, _ => false end.
Fixpoint last_writes (cx : Ctx) (ws : list Write) : list Write :=
  match ws with
  | [] => []
  | w :: rest => if existsb (same_key_w cx w) rest then last_writes cx rest else w :: last_writes cx rest
  end.
Definition commit_writes_sp (sp : Spec) (h : Host) (st : list Stored) (c : Call) (ws : list Write) : list Write :=
  match meaning.read_call sp h st c with Some cx => last_writes cx ws | None => [] end.

Lemma same_key_w_iff : forall cx a b, same_key_w cx a b = true <-> exists k, wkey cx a = Some k /\ wkey cx b = Some k.
Proof.
  intros cx a b. unfold same_key_w. change (meaning.wkey cx a) with (wkey cx a). change (meaning.wkey cx b) with (wkey cx b).
  change (meaning.key_same) with key_same.
  destruct (wkey cx a) as [ka|]; [|split; [discriminate|intros [k [H _]]; discriminate]].
  destruct (wkey cx b) as [kb|]; [|split; [discriminate|intros [k [_ H]]; discriminate]].
  rewrite key_same_eq. split; [intros ->; exists kb; auto|intros [k [H1 H2]]; inversion H1; inversion H2; subst; reflexivity].
Qed.

Lemma step_fin_match : forall cx k acc v, kmatch cx v k = true -> step_fin cx k acc v = Some (eff v).
Proof.
  intros cx k acc v H. unfold kmatch in H. unfold step_fin. destruct (wkey cx v) as [k'|]; [|discriminate]. rewrite H. reflexivity.
Qed.
Lemma step_fin_nomatch : forall cx k acc v, kmatch cx v k = false -> step_fin cx k acc v = acc.
Proof.
  intros cx k acc v H. unfold kmatch in H. unfold step_fin. destruct (wkey cx v) as [k'|]; [rewrite H; reflexivity|reflexivity].
Qed.

Lemma fold_acc_irrel : forall cx k rest acc1 acc2, (exists v, In v rest /\ kmatch cx v k = true) ->
  List.fold_left (step_fin cx k) rest acc1 = List.fold_left (step_fin cx k) rest acc2.
Proof.
  intros cx k. induction rest as [|v rest IH]; intros acc1 acc2 [u [Hu Hk]]; [destruct Hu|]. simpl.
  destruct (kmatch cx v k) eqn:E.
  - rewrite (step_fin_match cx k acc1 v E), (step_fin_match cx k acc2 v E). reflexivity.
  - apply IH. exists u. split; [|exact Hk]. destruct Hu as [<-|Hu]; [rewrite E in Hk; discriminate|exact Hu].
Qed.

Lemma fold_nomatch : forall cx k rest acc, (forall u, In u rest -> kmatch cx u k = false) -> List.fold_left (step_fin cx k) rest acc = acc.
Proof.
  intros cx k. induction rest as [|v rest IH]; intros acc H; simpl; [reflexivity|].
  rewrite (step_fin_nomatch cx k acc v (H v (or_introl eq_refl))). apply IH. intros u Hu. apply H. right. exact Hu.
Qed.

Lemma final_cons_nokey : forall cx v rest k, kmatch cx v k = false -> final cx (v :: rest) k = final cx rest k.
Proof. intros cx v rest k H. rewrite !final_fold. simpl. rewrite (step_fin_nomatch cx k None v H). reflexivity. Qed.
Lemma final_cons_later : forall cx v rest k, (exists u, In u rest /\ kmatch cx u k = true) -> final cx (v :: rest) k = final cx rest k.
Proof. intros cx v rest k H. rewrite !final_fold. simpl. apply fold_acc_irrel. exact H. Qed.
Lemma final_cons_only : forall cx v rest k, kmatch cx v k = true -> (forall u, In u rest -> kmatch cx u k = false) -> final cx (v :: rest) k = Some (eff v).
Proof.
  intros cx v rest k H Hr. rewrite final_fold. simpl. rewrite (step_fin_match cx k None v H). apply fold_nomatch. exact Hr.
Qed.

(* what the last writes are: each is a write of the call, and is the one the call's writes leave of its record *)
Lemma last_writes_final : forall cx ws w, In w (last_writes cx ws) -> In w ws /\ forall k, wkey cx w = Some k -> final cx ws k = Some (eff w).
Proof.
  intros cx. induction ws as [|v rest IH]; intros w H; [destruct H|]. simpl in H.
  destruct (existsb (same_key_w cx v) rest) eqn:Ex.
  - destruct (IH w H) as [Hin Hf]. split; [right; exact Hin|]. intros k Hk. specialize (Hf k Hk).
    rewrite final_cons_later; [exact Hf|]. exists w. split; [exact Hin|]. apply kmatch_iff. exact Hk.
  - assert (Hno : forall u k, In u rest -> wkey cx v = Some k -> kmatch cx u k = false).
    { intros u k Hu Hv. destruct (kmatch cx u k) eqn:E; [|reflexivity]. exfalso. apply kmatch_iff in E.
      assert (Ht : existsb (same_key_w cx v) rest = true) by (apply existsb_exists; exists u; split; [exact Hu|apply same_key_w_iff; exists k; auto]).
      congruence. }
    destruct H as [<-|H].
    + split; [left; reflexivity|]. intros k Hk. apply final_cons_only; [apply kmatch_iff; exact Hk|]. intros u Hu. exact (Hno u k Hu Hk).
    + destruct (IH w H) as [Hin Hf]. split; [right; exact Hin|]. intros k Hk. specialize (Hf k Hk).
      rewrite final_cons_nokey; [exact Hf|]. destruct (kmatch cx v k) eqn:E; [|reflexivity]. exfalso. apply kmatch_iff in E.
      assert (Ht : existsb (same_key_w cx v) rest = true) by (apply existsb_exists; exists w; split; [exact Hin|apply same_key_w_iff; exists k; auto]).
      congruence.
Qed.

(* a final that is a record is one of the writes *)
Lemma fold_final_in : forall cx k ws acc e, List.fold_left (step_fin cx k) ws acc = Some e -> acc = Some e \/ exists w, In w ws /\ eff w = e.
Proof.
  intros cx k. induction ws as [|v ws IH]; intros acc e H; simpl in H; [left; exact H|].
  destruct (IH _ _ H) as [H1|[w [Hw He]]]; [|right; exists w; split; [right; exact Hw|exact He]].
  unfold step_fin in H1. destruct (wkey cx v) as [k'|]; [|left; exact H1]. destruct (key_same k' k); [|left; exact H1].
  right. exists v. inversion H1. split; [left; reflexivity|reflexivity].
Qed.
Lemma final_some_in : forall cx ws k e, final cx ws k = Some e -> exists w, In w ws /\ eff w = e.
Proof.
  intros cx ws k e H. rewrite final_fold in H. destruct (fold_final_in cx k ws None e H) as [H1|H1]; [discriminate|exact H1].
Qed.

(* ================================================================================================ what a kept call commits carries *)
(* An answered outcome that keeps every rule at a call (second theorem): the call is readable, is not refused, and its writes leave each record as the
   interpreter's writes do. *)
Lemma kept_facts_sp : forall sp h st c ans ws, check sp = [] -> meaning.kept sp h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
  exists cx, read_call sp h st c = Some cx /\ refusalOf cx = None /\ same_writes cx ws (writesOf cx) = true.
Proof.
  intros sp h st c ans ws Hc Hk.
  pose proof (the_two_theorems.an_outcome_that_keeps_every_run_rule_is_the_interpreters sp Hc h st c _ Hk) as Hso.
  rewrite bridge.same_outcome_is in Hso. unfold meaning_i.same_outcome in Hso.
  destruct (read_call sp h st c) as [cx|] eqn:Er; [|discriminate].
  rewrite (interpret_some sp h c st cx Er) in Hso. unfold run_cx in Hso.
  destruct (refusalOf cx) as [w|] eqn:Ef; [destruct (Outcome_Refused w); discriminate|].
  destruct (answerOf cx (writesOf cx)) as [a|]; [|discriminate].
  simpl in Hso. apply andb_prop in Hso. destruct Hso as [_ Hw]. exists cx. auto.
Qed.

(* a write a call commits, put, is a record the interpreter's writes put, as a look-up of each field says *)
Lemma committed_put_is_written : forall cx ws wsI p, same_writes cx ws wsI = true -> In (Write_Put p) (last_writes cx ws) ->
  exists q, In (Write_Put q) wsI /\ stored_rec p = stored_rec q /\ forall f, cellOf p f = cellOf q f.
Proof.
  intros cx ws wsI p Hs Hp. apply same_writes_iff in Hs. destruct Hs as [Ka [_ H]].
  destruct (last_writes_final cx ws _ Hp) as [Hin Hf].
  destruct (proj1 (keyed_iff cx ws) Ka _ Hin) as [k Hk].
  specialize (H _ k (in_or_app _ _ _ (or_introl Hin)) Hk). rewrite (Hf k Hk) in H. simpl in H.
  destruct (final cx wsI k) as [e|] eqn:Ef; [|discriminate]. destruct e as [q|]; [|discriminate].
  destruct (final_some_in cx wsI k _ Ef) as [w [Hw Hew]]. destruct w as [q'|r]; simpl in Hew; [|discriminate]. inversion Hew. subst q'.
  exists q. split; [exact Hw|]. apply stored_same_iff. exact H.
Qed.

Lemma committed_put_carries : forall sp h st c ans ws, check sp = [] -> NoOptional sp -> Stores sp st ->
  meaning.kept sp h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
  forall p f, In (Write_Put p) (commit_writes_sp sp h st c ws) ->
    (exists x, In (Rule_PChk (Chk_BCarry x)) (spec_rules sp) /\ bCarryArgs_r x = stored_rec p /\ exists y, In (FaE_FaOf y) (bCarryArgs_fae x) /\ faOfArgs_fld y = f) ->
    exists v, cellOf p f = Some v.
Proof.
  intros sp h st c ans ws Hc HN Hs Hk p f Hp Hf.
  destruct (kept_facts_sp sp h st c ans ws Hc Hk) as [cx [Hr [Ef Hsw]]].
  assert (Hcw : commit_writes_sp sp h st c ws = last_writes cx ws) by (unfold commit_writes_sp; rewrite (bridge.read_call_is sp h st c); rewrite Hr; reflexivity).
  rewrite Hcw in Hp. destruct (committed_put_is_written cx ws _ p Hsw Hp) as [q [Hq [Hrq Hcq]]].
  destruct (wf_of_check sp Hc h st c cx Hr) as [_ [Hw _]].
  assert (Hcar : Carrying cx).
  { intros s g Hin Hcf. destruct (read_call_facts sp h st c cx Hr) as [_ [Hru _]]. rewrite (read_call_store sp h st c cx Hr) in Hin. apply (Hs s g Hin).
    destruct Hcf as [x [Hx [Hxr Hy]]]. rewrite Hru in Hx. exists x. auto. }
  destruct (read_call_facts sp h st c cx Hr) as [_ [Hru _]].
  assert (Hcf : carried_in cx (stored_rec q) f).
  { destruct Hf as [x [Hx [Hxr Hy]]]. exists x. rewrite Hru. split; [exact Hx|]. split; [rewrite <- Hrq; exact Hxr|exact Hy]. }
  destruct (puts_carry cx Hw Hcar (gives_carry_of_check sp h st c cx Hc Hr) (gives_text_of_check sp h st c cx Hc HN Hr Ef) (repl_keeps_of_check sp h st c cx Hc Hr Ef) (incount_of sp h st c cx Hr) q f Hq Hcf) as [v Hv].
  exists v. rewrite Hcq. exact Hv.
Qed.

(* ================================================================================================ the history of any build, and the statement *)
Inductive HistS (sp : Spec) : list Stored -> Prop :=
  | HistS0 : HistS sp []
  | HistSStep : forall st h c ans ws st', HistS sp st ->
      meaning.kept sp h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
      (forall s, In s st' -> In s st \/ In (Write_Put s) (commit_writes_sp sp h st c ws)) ->
      HistS sp st'.

(* ================================================================================================ the kind of every record is declared *)
(* a record the history leaves is of a kind the spec's records declare (`recDecl`): a record a call gives is of the kind the give names (the check's
   record-undeclared point), a record a call replaces a field of is the stored record's kind *)
Lemma recDecl_in : forall cx r d, recDecl cx r = Some d -> In d (decls_recs (ctx_decls cx)) /\ recDecl_name d = r.
Proof.
  intros cx r d H. unfold recDecl in H. rewrite lists_find in H. apply find_some in H. destruct H as [Hin He]. rewrite eqStr_spec in He. apply String.eqb_eq in He. auto.
Qed.

Definition Kinds (sp : Spec) (st : list Stored) : Prop :=
  forall s, In s st -> exists d, In d (decls_recs (declsOf sp)) /\ recDecl_name d = stored_rec s.

Lemma written_put_kind : forall cx, WfWrites cx -> forall q, In (Write_Put q) (writesOf cx) ->
  (exists d, recDecl cx (stored_rec q) = Some d) \/ (exists s0, In s0 (ctx_store cx) /\ stored_rec s0 = stored_rec q).
Proof.
  intros cx Wf q H. rewrite writesOf_split in H. apply in_app_or in H. destruct H as [H|H].
  - apply in_flat_map in H. destruct H as [ru [Hru Hw]]. destruct (in_eff_rule cx ru _ Hw) as [[x [r [fld [-> [Hg [Ha [_ E]]]]]]]|[x [r [-> [Ht [Ha [_ Hr]]]]]]].
    + left. destruct (wf_give cx Wf x r fld Hru Hg Ha) as [Hd _]. unfold put_of_give in E. inversion E. subst q. simpl. exact Hd.
    + destruct (remove_of_some cx _ _ Hr) as [k [s0 [_ [_ E]]]]. discriminate.
  - apply in_flat_map in H. destruct H as [r [Hr Hw]]. destruct (replacedPut_in cx Wf r _ Hw) as [s0 [Ha E]]. inversion E. subst q. simpl.
    destruct (addressed_in cx r s0 Ha) as [Hi Hs0]. right. exists s0. split; [exact Hi|exact Hs0].
Qed.

Lemma committed_put_kind : forall sp h st c ans ws, check sp = [] -> Kinds sp st ->
  meaning.kept sp h st c (Outcome_Answered (Build_Answered ans ws)) = true ->
  forall p, In (Write_Put p) (commit_writes_sp sp h st c ws) -> exists d, In d (decls_recs (declsOf sp)) /\ recDecl_name d = stored_rec p.
Proof.
  intros sp h st c ans ws Hc Hs Hk p Hp.
  destruct (kept_facts_sp sp h st c ans ws Hc Hk) as [cx [Hr [Ef Hsw]]].
  assert (Hcw : commit_writes_sp sp h st c ws = last_writes cx ws) by (unfold commit_writes_sp; rewrite (bridge.read_call_is sp h st c); rewrite Hr; reflexivity).
  rewrite Hcw in Hp. destruct (committed_put_is_written cx ws _ p Hsw Hp) as [q [Hq [Hrq Hcq]]].
  destruct (wf_of_check sp Hc h st c cx Hr) as [_ [Hw _]]. destruct (read_call_facts sp h st c cx Hr) as [Hd _].
  rewrite Hrq. destruct (written_put_kind cx Hw q Hq) as [[d Hd']|[s0 [Hi Hs0]]].
  - destruct (recDecl_in cx _ d Hd') as [H1 H2]. exists d. rewrite Hd in H1. auto.
  - rewrite (read_call_store sp h st c cx Hr) in Hi. destruct (Hs s0 Hi) as [d [H1 H2]]. exists d. rewrite <- Hs0. auto.
Qed.

Theorem kinds_kept : forall sp, check sp = [] -> forall st, HistS sp st -> Kinds sp st.
Proof.
  intros sp Hc st H. induction H as [|st h c ans ws st' Hh IH Hk Hsub].
  - intros s [].
  - intros s Hin. destruct (Hsub s Hin) as [Hold|Hput]; [exact (IH s Hold)|].
    exact (committed_put_kind sp h st c ans ws Hc IH Hk s Hput).
Qed.
Print Assumptions kinds_kept.

Definition empty_is_stores : forall sp, Stores sp [] := fun sp s f H => match H with end.

Theorem stores_kept : forall sp, check sp = [] -> NoOptional sp -> forall st, HistS sp st -> Stores sp st.
Proof.
  intros sp Hc HN st H. induction H as [|st h c ans ws st' Hh IH Hk Hsub].
  - exact (empty_is_stores sp).
  - intros s f Hin Hf. destruct (Hsub s Hin) as [Hold|Hput]; [exact (IH s f Hold Hf)|].
    exact (committed_put_carries sp h st c ans ws Hc HN IH Hk s f Hput Hf).
Qed.
Print Assumptions stores_kept.

(* the corollary: a call of the spec is refused or answered after every such history *)
Theorem answered_or_refused_after_history : forall sp, check sp = [] -> NoOptional sp -> forall st, HistS sp st -> forall h c cx, read_call sp h st c = Some cx ->
  (exists w, run_cx cx = Outcome_Refused w) \/ (exists ans, run_cx cx = Outcome_Answered (Build_Answered ans (writesOf cx))).
Proof. intros sp Hc HN st H h c cx Hr. exact (answered_or_refused sp Hc HN h st c cx Hr (stores_kept sp Hc HN st H)). Qed.
Print Assumptions answered_or_refused_after_history.
