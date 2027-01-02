(* writes_link.v: what the check gives the writes and the refusals of one call (unit `spec-first: what each rule form means, the two theorems, and
   List checked, in Rocq`, step 5, the link from the check to WfWrites and WfRefusals). Written by hand, once. *)
From Stdlib Require Import micromega.Lia Sorting.Sorted.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp grace.spec_check grace.spec_data meaning_i reading writes iface judge_new.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the rules, each at its place *)
Fixpoint ixs (c : nat) (rs : list Rule) : list (Z * Rule) :=
  match rs with [] => [] | r :: t => (Z.of_nat c, r) :: ixs (S c) t end.

Lemma range_aux_seq : forall m c, hydra.core.lib.math.range_aux m (Z.of_nat c) = List.map Z.of_nat (List.seq c m).
Proof.
  induction m as [|m IH]; intros c; simpl; [reflexivity|]. f_equal. rewrite <- IH. f_equal. lia.
Qed.

Lemma indices_seq : forall k, indices (Z.of_nat k) = List.map Z.of_nat (List.seq 1 k).
Proof.
  intros k. unfold indices, hydra.core.lib.lists.filter, hydra.core.lib.math.range, hydra.core.lib.math.add.
  assert (E : Z.leb (Z.of_nat k + 1 - 1 + 1) 0 = false) by (apply Z.leb_gt; lia). rewrite E.
  replace (Z.to_nat (Z.of_nat k + 1 - 1 + 1)) with (S k) by lia.
  replace 1 with (Z.of_nat 1) at 1 by reflexivity. rewrite range_aux_seq.
  rewrite seq_S, List.map_app, List.filter_app. cbn [List.map].
  assert (H1 : List.filter (fun i => hydra.core.lib.logic.not (gtZ i (Z.of_nat k))) (List.map Z.of_nat (List.seq 1 k)) = List.map Z.of_nat (List.seq 1 k)).
  { apply List.forallb_filter_id. apply forallb_forall. intros x Hx. apply in_map_iff in Hx. destruct Hx as [y [<- Hy]]. apply in_seq in Hy.
    unfold hydra.core.lib.logic.not. rewrite gtZ_spec. apply Bool.negb_true_iff. rewrite Z.gtb_ltb. apply Z.ltb_ge. lia. }
  rewrite H1.
  assert (Hb : hydra.core.lib.logic.not (gtZ (Z.of_nat (1 + k)) (Z.of_nat k)) = false).
  { unfold hydra.core.lib.logic.not. rewrite gtZ_spec. rewrite Z.gtb_ltb. replace (Z.of_nat k <? Z.of_nat (1 + k)) with true; [reflexivity|]. symmetry. apply Z.ltb_lt. lia. }
  assert (H2 : List.filter (fun i => hydra.core.lib.logic.not (gtZ i (Z.of_nat k))) [Z.of_nat (1 + k)] = []).
  { cbn [List.filter]. rewrite Hb. reflexivity. }
  rewrite H2. rewrite app_nil_r. reflexivity.
Qed.

Lemma zipWith_ixs : forall {A} (f : Z -> Rule -> list A) rs c,
  hydra.core.lib.lists.zipWith f (List.map Z.of_nat (List.seq c (List.length rs))) rs = List.map (fun p => f (fst p) (snd p)) (ixs c rs).
Proof. intros A f rs. induction rs as [|r t IH]; intros c; simpl; [reflexivity|]. f_equal. apply IH. Qed.

Lemma flat_map_id_map : forall {A B} (h : A -> list B) l, List.flat_map (fun x => x) (List.map h l) = List.flat_map h l.
Proof. intros A B h l. induction l as [|x l IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma infosOf_ixs : forall ds rs,
  infosOf ds rs = List.flat_map (fun p => match snd p with Rule_PRun u => [runInfo ds (fst p) u] | _ => [] end) (ixs 1 rs).
Proof.
  intros ds rs. unfold infosOf, hydra.core.lib.lists.bind. unfold hydra.core.lib.lists.length. rewrite indices_seq.
  rewrite zipWith_ixs. rewrite flat_map_id_map. apply flat_map_ext. intros p. destruct (snd p); reflexivity.
Qed.

Lemma ixs_ge : forall rs c p, In p (ixs c rs) -> Z.of_nat c <= fst p.
Proof.
  induction rs as [|r t IH]; intros c p H; simpl in H; [contradiction|]. destruct H as [<-|H]; [simpl; lia|].
  specialize (IH _ _ H). lia.
Qed.
Lemma ixs_snd : forall rs c p, In p (ixs c rs) -> In (snd p) rs.
Proof. induction rs as [|r t IH]; intros c p H; simpl in H; [contradiction|]. destruct H as [<-|H]; [left; reflexivity|right; eapply IH; exact H]. Qed.
Lemma ixs_of_in : forall rs ru c, In ru rs -> exists n, In (n, ru) (ixs c rs).
Proof.
  induction rs as [|r t IH]; intros ru c H; simpl in H; [contradiction|]. destruct H as [<-|H].
  - exists (Z.of_nat c). left. reflexivity.
  - destruct (IH ru (S c) H) as [n Hn]. exists n. right. exact Hn.
Qed.

Lemma infos_in : forall ds rs n u, In (n, Rule_PRun u) (ixs 1 rs) -> In (runInfo ds n u) (infosOf ds rs).
Proof.
  intros ds rs n u H. rewrite infosOf_ixs. apply in_flat_map. exists (n, Rule_PRun u). split; [exact H|]. simpl. left. reflexivity.
Qed.
Lemma infos_inv : forall ds rs i, In i (infosOf ds rs) -> exists n u, In (n, Rule_PRun u) (ixs 1 rs) /\ i = runInfo ds n u.
Proof.
  intros ds rs i H. rewrite infosOf_ixs in H. apply in_flat_map in H. destruct H as [[n ru] [Hp Hi]]. simpl in Hi.
  destruct ru as [u|c|c|c|c]; simpl in Hi; try contradiction. destruct Hi as [<-|[]]. exists n, u. split; [exact Hp|reflexivity].
Qed.

(* ------------------------------------------------------------------------------------------------ the check, taken apart *)
Lemma check_action : forall sp a, check sp = [] -> In a (decls_acts (declsOf sp)) ->
  checkAction (declsOf sp) (spec_rules sp) a (infosOf (declsOf sp) (spec_rules sp)) = [].
Proof.
  intros sp a H Ha. unfold check in H. cbv zeta in H. unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.bind in H.
  apply app_eq_nil in H. destruct H as [H _].
  destruct (checkAction (declsOf sp) (spec_rules sp) a (infosOf (declsOf sp) (spec_rules sp))) as [|x t] eqn:E; [reflexivity|].
  exfalso. assert (Hin : In x (List.flat_map (fun a0 => checkAction (declsOf sp) (spec_rules sp) a0 (infosOf (declsOf sp) (spec_rules sp))) (decls_acts (declsOf sp)))).
  { apply in_flat_map. exists a. split; [exact Ha|]. rewrite E. left. reflexivity. }
  rewrite H in Hin. contradiction.
Qed.

Lemma in_filter_ak : forall (infos : list RInfo) act k i, In i infos -> rInfo_action i = act -> rInfo_kind i = k ->
  In i (hydra.core.lib.lists.filter (fun r => hydra.core.lib.logic.and (eqStr (rInfo_action r) act) (eqStr (rInfo_kind r) k)) infos).
Proof.
  intros infos act k i H Ha Hk. unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact H|].
  unfold hydra.core.lib.logic.and. rewrite !eqStr_spec, Ha, Hk, !eqb_reflx_str. reflexivity.
Qed.

Ltac lg := unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not; rewrite ?eqStr_spec, ?gtZ_spec.
Ltac wpp := unfold writePoints; cbv zeta; unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.bind.
(* the two points of a give of a value stand first: two of them writing one field, and one not in the form the check decides *)
Ltac skipg := apply in_or_app; right; apply in_or_app; right.

Lemma gt_of_lt : forall a b, a < b -> Z.gtb b a = true.
Proof. intros. apply Z.gtb_lt. lia. Qed.

(* two replace rules of one action on one field: both in the check's form, and the check shows them exclusive *)
Lemma wp_replace_pair : forall act infos i0 i1, writePoints act infos = [] -> In i0 infos -> In i1 infos ->
  rInfo_action i0 = act -> rInfo_kind i0 = "replace" -> rInfo_action i1 = act -> rInfo_kind i1 = "replace" ->
  rInfo_at_ i0 < rInfo_at_ i1 -> rInfo_rec i0 = rInfo_rec i1 -> rInfo_fld i0 = rInfo_fld i1 ->
  (rInfo_canon i0 && rInfo_canon i1 = true) /\ exclusive (rInfo_lits i0) (rInfo_lits i1) = true.
Proof.
  intros act infos i0 i1 Hn H0 H1 Ha0 Hk0 Ha1 Hk1 Hlt Hr Hf.
  destruct (rInfo_canon i0 && rInfo_canon i1) eqn:Ec; [|exfalso].
  - destruct (exclusive (rInfo_lits i0) (rInfo_lits i1)) eqn:Ex; [split; reflexivity|exfalso].
    assert (Hin : In (Build_Problem "two-writes-one-field" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. skipg. apply in_or_app. left. apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_filter_ak; assumption|].
      lg. rewrite (gt_of_lt _ _ Hlt), Hr, Hf, !eqb_reflx_str. rewrite Ec, Ex. cbn. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
  - assert (Hin : In (Build_Problem "not-canonical" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. skipg. apply in_or_app. right. apply in_or_app. left. apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_filter_ak; assumption|].
      lg. rewrite (gt_of_lt _ _ Hlt), Hr, Hf, !eqb_reflx_str. rewrite Ec. cbn. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
Qed.

(* two rules of one action that give one field of the new record a value: both in the check's form, and the check shows them exclusive *)
Lemma wp_giveval_pair : forall act infos i0 i1, writePoints act infos = [] -> In i0 infos -> In i1 infos ->
  rInfo_action i0 = act -> rInfo_kind i0 = "giveval" -> rInfo_action i1 = act -> rInfo_kind i1 = "giveval" ->
  rInfo_at_ i0 < rInfo_at_ i1 -> rInfo_rec i0 = rInfo_rec i1 -> rInfo_fld i0 = rInfo_fld i1 ->
  (rInfo_canon i0 && rInfo_canon i1 = true) /\ exclusive (rInfo_lits i0) (rInfo_lits i1) = true.
Proof.
  intros act infos i0 i1 Hn H0 H1 Ha0 Hk0 Ha1 Hk1 Hlt Hr Hf.
  destruct (rInfo_canon i0 && rInfo_canon i1) eqn:Ec; [|exfalso].
  - destruct (exclusive (rInfo_lits i0) (rInfo_lits i1)) eqn:Ex; [split; reflexivity|exfalso].
    assert (Hin : In (Build_Problem "two-writes-one-field" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. apply in_or_app. left. apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_filter_ak; assumption|].
      lg. rewrite (gt_of_lt _ _ Hlt), Hr, Hf, !eqb_reflx_str. rewrite Ec, Ex. cbn. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
  - assert (Hin : In (Build_Problem "not-canonical" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. apply in_or_app. right. apply in_or_app. left. apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_filter_ak; assumption|].
      lg. rewrite (gt_of_lt _ _ Hlt), Hr, Hf, !eqb_reflx_str. rewrite Ec. cbn. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
Qed.

Lemma negc : forall a b : bool, a && b = false -> (negb a || negb b) = true.
Proof. intros [|] [|]; simpl; congruence. Qed.

Lemma wp_takeout_replace : forall act infos i0 i1, writePoints act infos = [] -> In i0 infos -> In i1 infos ->
  rInfo_action i0 = act -> rInfo_kind i0 = "takeout" -> rInfo_action i1 = act -> rInfo_kind i1 = "replace" -> rInfo_rec i0 = rInfo_rec i1 ->
  (rInfo_canon i0 && rInfo_canon i1 = true) /\ exclusive (rInfo_lits i0) (rInfo_lits i1) = true.
Proof.
  intros act infos i0 i1 Hn H0 H1 Ha0 Hk0 Ha1 Hk1 Hr.
  destruct (rInfo_canon i0 && rInfo_canon i1) eqn:Ec; [|exfalso].
  - destruct (exclusive (rInfo_lits i0) (rInfo_lits i1)) eqn:Ex; [split; reflexivity|exfalso].
    assert (Hin : In (Build_Problem "takeout-and-replace" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. skipg. apply in_or_app. right. apply in_or_app. right. apply in_or_app. left. apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_filter_ak; assumption|].
      lg. rewrite Hr, !eqb_reflx_str. rewrite Ec, Ex. cbn. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
  - assert (Hin : In (Build_Problem "not-canonical" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. skipg. apply in_or_app. right. apply in_or_app. right. apply in_or_app. right. apply in_or_app. left. apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_filter_ak; assumption|].
      lg. rewrite Hr, !eqb_reflx_str. rewrite Ec. cbn. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
Qed.

Lemma in_effs : forall (infos : list RInfo) act i, In i infos -> rInfo_action i = act ->
  (rInfo_kind i = "replace" \/ rInfo_kind i = "give" \/ rInfo_kind i = "takeout") ->
  In i (hydra.core.lib.lists.filter (fun r => hydra.core.lib.logic.and (eqStr (rInfo_action r) act)
          (hydra.core.lib.logic.or (hydra.core.lib.logic.or (eqStr (rInfo_kind r) "replace") (eqStr (rInfo_kind r) "give")) (eqStr (rInfo_kind r) "takeout"))) infos).
Proof.
  intros infos act i H Ha Hk. unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact H|].
  unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or. rewrite !eqStr_spec, Ha, eqb_reflx_str.
  destruct Hk as [Hk|[Hk|Hk]]; rewrite Hk; reflexivity.
Qed.

Lemma wp_nowrite_effect : forall act infos i0 i1, writePoints act infos = [] -> In i0 infos -> In i1 infos ->
  rInfo_action i0 = act -> rInfo_kind i0 = "nowrite" -> rInfo_action i1 = act ->
  (rInfo_kind i1 = "replace" \/ rInfo_kind i1 = "give" \/ rInfo_kind i1 = "takeout") ->
  (rInfo_canon i0 && rInfo_canon i1 = true) /\ exclusive (rInfo_lits i0) (rInfo_lits i1) = true.
Proof.
  intros act infos i0 i1 Hn H0 H1 Ha0 Hk0 Ha1 Hk1.
  destruct (rInfo_canon i0 && rInfo_canon i1) eqn:Ec; [|exfalso].
  - destruct (exclusive (rInfo_lits i0) (rInfo_lits i1)) eqn:Ex; [split; reflexivity|exfalso].
    assert (Hin : In (Build_Problem "nowrite-over-effect" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. skipg. do 5 (apply in_or_app; right). apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_effs; assumption|].
      lg. rewrite Ec, Ex. cbn. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
  - assert (Hin : In (Build_Problem "not-canonical" act [rInfo_at_ i0; rInfo_at_ i1] []) (writePoints act infos)).
    { wpp. skipg. do 5 (apply in_or_app; right). apply in_flat_map. exists i0. split; [apply in_filter_ak; assumption|]. apply in_flat_map. exists i1. split; [apply in_effs; assumption|].
      lg. rewrite Ec. cbn. rewrite (negc _ _ Ec). left. reflexivity. }
    rewrite Hn in Hin. contradiction.
Qed.

(* ------------------------------------------------------------------------------------------------ the identity points *)
Lemma any_of_spec : forall (f : string -> bool) l,
  hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map f l) = existsb f l.
Proof. intros f l. exact (any_b_map f l). Qed.

Lemma keyField_keyFld : forall cx r, keyField cx r = keyFld (ctx_decls cx) r.
Proof. intros cx r. reflexivity. Qed.

Ltac idp := unfold identityPoints; cbv zeta; unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.bind.

Lemma id_replace_key : forall ds act infos i k, identityPoints ds act infos = [] -> In i infos -> rInfo_action i = act -> rInfo_kind i = "replace" ->
  keyFld ds (rInfo_rec i) = Some k -> k <> rInfo_fld i.
Proof.
  intros ds act infos i k Hn Hi Ha Hk Hkf Heq. subst k.
  assert (Hin : In (Build_Problem "replace-key" act [rInfo_at_ i] []) (identityPoints ds act infos)).
  { idp. apply in_or_app. left. apply in_flat_map. exists i. split; [apply in_or_app; left; apply in_filter_ak; assumption|].
    rewrite Hkf. unfold hydra.core.lib.optionals.match_. lg. rewrite eqb_reflx_str. left. reflexivity. }
  rewrite Hn in Hin. contradiction.
Qed.

(* the field a record is identified by is never given a value either *)
Lemma id_giveval_key : forall ds act infos i k, identityPoints ds act infos = [] -> In i infos -> rInfo_action i = act -> rInfo_kind i = "giveval" ->
  keyFld ds (rInfo_rec i) = Some k -> k <> rInfo_fld i.
Proof.
  intros ds act infos i k Hn Hi Ha Hk Hkf Heq. subst k.
  assert (Hin : In (Build_Problem "replace-key" act [rInfo_at_ i] []) (identityPoints ds act infos)).
  { idp. apply in_or_app. left. apply in_flat_map. exists i. split; [apply in_or_app; right; apply in_filter_ak; assumption|].
    rewrite Hkf. unfold hydra.core.lib.optionals.match_. lg. rewrite eqb_reflx_str. left. reflexivity. }
  rewrite Hn in Hin. contradiction.
Qed.

Lemma id_give_key : forall ds act infos g, identityPoints ds act infos = [] -> In g infos -> rInfo_action g = act -> rInfo_kind g = "give" ->
  keyFld ds (rInfo_rec g) = Some (rInfo_fld g).
Proof.
  intros ds act infos g Hn Hg Ha Hk.
  destruct (keyFld ds (rInfo_rec g)) as [k|] eqn:Hkf.
  - destruct (String.eqb k (rInfo_fld g)) eqn:Ee; [apply String.eqb_eq in Ee; subst; reflexivity|exfalso].
    assert (Hin : In (Build_Problem "host-gives-nonkey" act [rInfo_at_ g] []) (identityPoints ds act infos)).
    { idp. apply in_or_app. right. apply in_or_app. left. apply in_flat_map. exists g. split; [apply in_filter_ak; assumption|].
      rewrite Hkf. unfold hydra.core.lib.optionals.match_. lg. rewrite Ee. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
  - exfalso.
    assert (Hin : In (Build_Problem "host-gives-nonkey" act [rInfo_at_ g] []) (identityPoints ds act infos)).
    { idp. apply in_or_app. right. apply in_or_app. left. apply in_flat_map. exists g. split; [apply in_filter_ak; assumption|].
      rewrite Hkf. unfold hydra.core.lib.optionals.match_. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
Qed.

Lemma id_give_and_name : forall ds act infos g r, identityPoints ds act infos = [] -> In g infos -> rInfo_action g = act -> rInfo_kind g = "give" ->
  In r infos -> rInfo_action r = act -> (rInfo_kind r = "refuse" \/ rInfo_kind r = "replace" \/ rInfo_kind r = "takeout") ->
  In (rInfo_rec g) (rInfo_addr r) -> False.
Proof.
  intros ds act infos g r Hn Hg Ha Hk Hr Hra Hrk Hadr.
  assert (Hin : In (Build_Problem "give-and-name" act [rInfo_at_ r] []) (identityPoints ds act infos)).
  { idp. apply in_or_app. right. apply in_or_app. right. apply in_flat_map. exists g. split; [apply in_filter_ak; assumption|].
    apply in_flat_map. exists r. split.
    - unfold hydra.core.lib.lists.filter. apply filter_In. split; [exact Hr|]. unfold hydra.core.lib.logic.and, hydra.core.lib.logic.or. rewrite !eqStr_spec, Hra, eqb_reflx_str.
      destruct Hrk as [Hq|[Hq|Hq]]; rewrite Hq; reflexivity.
    - rewrite any_of_spec. lg. replace (existsb (fun x => eqStr x (rInfo_rec g)) (rInfo_addr r)) with true.
      + cbn. left. reflexivity.
      + symmetry. apply existsb_exists. exists (rInfo_rec g). split; [exact Hadr|]. rewrite eqStr_spec. apply eqb_reflx_str. }
  rewrite Hn in Hin. contradiction.
Qed.

(* ------------------------------------------------------------------------------------------------ a call read, and what the check gives of its action *)
Lemma read_call_ctx : forall sp h st c cx, read_call sp h st c = Some cx ->
  ctx_decls cx = declsOf sp /\ ctx_rules cx = spec_rules sp /\ In (ctx_act cx) (decls_acts (declsOf sp)) /\ actDecl_name (ctx_act cx) = call_action c /\
  List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp)) = Some (ctx_act cx).
Proof.
  intros sp h st c cx H. unfold read_call in H. cbv zeta in H.
  destruct (List.find (fun a => String.eqb (actDecl_name a) (call_action c)) (decls_acts (declsOf sp))) as [a|] eqn:E; [|discriminate].
  injection H as <-. cbn [ctx_decls ctx_rules ctx_act]. pose proof (List.find_some _ _ E) as [Hi He]. apply String.eqb_eq in He.
  exact (conj eq_refl (conj eq_refl (conj Hi (conj He eq_refl)))).
Qed.

(* the points of the call's action that are empty where the check is *)
Definition Pts (cx : Ctx) : Prop :=
  writePoints (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) = [] /\
  identityPoints (ctx_decls cx) (actDecl_name (ctx_act cx)) (infosOf (ctx_decls cx) (ctx_rules cx)) = [].

Lemma nil_sub : forall {A} (L M : list A), M = [] -> (forall x, In x L -> In x M) -> L = [].
Proof. intros A L M H Hs. destruct L as [|x t]; [reflexivity|]. exfalso. specialize (Hs x (or_introl eq_refl)). rewrite H in Hs. contradiction. Qed.

Lemma pts_of_check : forall sp h st c cx, check sp = [] -> read_call sp h st c = Some cx -> Pts cx.
Proof.
  intros sp h st c cx Hc Hr. destruct (read_call_ctx sp h st c cx Hr) as [Hd [Hru [Ha [_ _]]]].
  pose proof (check_action sp _ Hc Ha) as CA. unfold Pts. rewrite Hd, Hru. split.
  - eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto.
  - eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto.
Qed.

(* ------------------------------------------------------------------------------------------------ the rules of a call, and their words *)
Lemma info_act : forall ds n u, rInfo_action (runInfo ds n u) = run_act u.
Proof.
  intros ds n [x]. unfold runInfo, run_act. destruct (rDoArgs_eff x) as [w|p|y|r|w]; try reflexivity.
  destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; reflexivity.
Qed.
Lemma info_at : forall ds n u, rInfo_at_ (runInfo ds n u) = n.
Proof.
  intros ds n [x]. unfold runInfo. destruct (rDoArgs_eff x) as [w|p|y|r|w]; try reflexivity.
  destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; reflexivity.
Qed.

Lemma on_action_eq : forall cx a, on_action cx a = true -> a = actDecl_name (ctx_act cx).
Proof. intros cx a H. unfold on_action in H. apply String.eqb_eq in H. exact H. Qed.

(* what the check takes of each form of a rule of one call *)
Lemma info_replace : forall ds n x r f sr, rDoArgs_eff x = Eff_ESet (Build_ESetArgs (Verb_VReplace tt) r f sr) ->
  rInfo_kind (runInfo ds n (Run_RDo x)) = "replace" /\ rInfo_rec (runInfo ds n (Run_RDo x)) = r /\ rInfo_fld (runInfo ds n (Run_RDo x)) = f /\ In r (rInfo_addr (runInfo ds n (Run_RDo x))).
Proof.
  intros ds n x r f sr He. unfold runInfo. rewrite He. simpl. repeat split. unfold hydra.core.lib.lists.concat2, hydra.core.lib.lists.cons_. simpl. left. reflexivity.
Qed.
Lemma info_give : forall ds n x r f, In (Build_FieldSet r f true (Becomes_Allocated tt)) (setsOf (rDoArgs_eff x)) ->
  rInfo_kind (runInfo ds n (Run_RDo x)) = "give" /\ rInfo_rec (runInfo ds n (Run_RDo x)) = r /\ rInfo_fld (runInfo ds n (Run_RDo x)) = f.
Proof. intros ds n x r f Hs. pose proof (sets_allocated_eff _ _ _ Hs) as He. unfold runInfo. rewrite He. simpl. repeat split. Qed.
Lemma info_takeout : forall ds n x r, rDoArgs_eff x = Eff_ETakeOut r ->
  rInfo_kind (runInfo ds n (Run_RDo x)) = "takeout" /\ rInfo_rec (runInfo ds n (Run_RDo x)) = r /\ In r (rInfo_addr (runInfo ds n (Run_RDo x))).
Proof. intros ds n x r He. unfold runInfo. rewrite He. simpl. repeat split. left. reflexivity. Qed.
Lemma info_nowrite : forall ds n x w, rDoArgs_eff x = Eff_ENoWrite w -> rInfo_kind (runInfo ds n (Run_RDo x)) = "nowrite".
Proof. intros ds n x w He. unfold runInfo. rewrite He. reflexivity. Qed.
Lemma info_refuse : forall ds n x w, rDoArgs_eff x = Eff_ERefuse w -> rInfo_kind (runInfo ds n (Run_RDo x)) = "refuse" /\ rInfo_rfs (runInfo ds n (Run_RDo x)) = w.
Proof. intros ds n x w He. unfold runInfo. rewrite He. simpl. split; reflexivity. Qed.

(* the rule of a pair: a replace rule of the call's action, a set of a value, that holds and names the record, with the field it replaces *)
Definition repl_src (cx : Ctx) (r f : string) (u : Run) : Prop :=
  exists x v, u = Run_RDo x /\ on_action cx (rDoArgs_a x) = true /\ rDoArgs_eff x = Eff_ESet (Build_ESetArgs (Verb_VReplace tt) r f (Src_SVal v)) /\ cndHolds cx (rDoArgs_cnd x) = true.

Lemma rp_shape : forall cx r ru, pair_rule cx r ru = [] \/ exists f (t : option string), pair_rule cx r ru = [(f, t)] /\ exists u, ru = Rule_PRun u /\ repl_src cx r f u.
Proof.
  intros cx r ru. destruct ru as [[x]|c|c|c|c]; try (left; reflexivity). unfold pair_rule.
  destruct (on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x)) eqn:E; [|left; reflexivity]. apply andb_prop in E. destruct E as [E1 E3].
  pose proof (sets_le1 (rDoArgs_eff x)) as H1. destruct (setsOf (rDoArgs_eff x)) as [|f0 [|g l]] eqn:Es; [left; reflexivity| |destruct H1].
  destruct f0 as [r0 f mm b]. destruct b as [u|sr]; simpl; [left; reflexivity|]. unfold pair_set. simpl. destruct mm; simpl; [left; reflexivity|]. destruct (String.eqb r0 r) eqn:E2; [|left; reflexivity].
  apply String.eqb_eq in E2. subst r0.
  assert (Hs : rDoArgs_eff x = Eff_ESet (Build_ESetArgs (Verb_VReplace tt) r f (Src_SVal sr))) by (apply (sets_value_eff (rDoArgs_eff x) r f sr); rewrite Es; left; reflexivity).
  destruct (operandSet cx (operandOf cx sr)) as [t|] eqn:Eo.
  - simpl. right. exists f, (Some t). split; [reflexivity|]. exists (Run_RDo x). split; [reflexivity|]. exists x, sr. repeat split; try assumption.
  - destruct (isBlankOp cx (operandOf cx sr)) eqn:Eb; simpl; [|left; reflexivity]. right. exists f, None. split; [reflexivity|]. exists (Run_RDo x). split; [reflexivity|]. exists x, sr. repeat split; try assumption.
Qed.

Lemma repl_pairs_src : forall cx r p, In p (repl_pairs cx r) ->
  exists u, In (Rule_PRun u) (ctx_rules cx) /\ repl_src cx r (fst p) u.
Proof.
  intros cx r p H. rewrite repl_pairs_flat in H. apply in_flat_map in H. destruct H as [ru [Hin Hp]].
  destruct (rp_shape cx r ru) as [E|[f [t [E [u [Hu Hs]]]]]]; [rewrite E in Hp; contradiction|].
  rewrite E in Hp. destruct Hp as [<-|[]]. subst ru. exists u. split; [exact Hin|exact Hs].
Qed.

Lemma info_of_rule : forall cx u, In (Rule_PRun u) (ctx_rules cx) ->
  exists n, In (n, Rule_PRun u) (ixs 1 (ctx_rules cx)) /\ In (runInfo (ctx_decls cx) n u) (infosOf (ctx_decls cx) (ctx_rules cx)).
Proof. intros cx u H. destruct (ixs_of_in _ _ 1 H) as [n Hn]. exists n. split; [exact Hn|apply infos_in; exact Hn]. Qed.

(* the check's word of a replace rule that stands in a pair, the rule at place n *)
Lemma src_info : forall cx r f u n, repl_src cx r f u -> In (n, Rule_PRun u) (ixs 1 (ctx_rules cx)) ->
  In (runInfo (ctx_decls cx) n u) (infosOf (ctx_decls cx) (ctx_rules cx)) /\
  rInfo_action (runInfo (ctx_decls cx) n u) = actDecl_name (ctx_act cx) /\ rInfo_kind (runInfo (ctx_decls cx) n u) = "replace" /\
  rInfo_rec (runInfo (ctx_decls cx) n u) = r /\ rInfo_fld (runInfo (ctx_decls cx) n u) = f /\ rInfo_at_ (runInfo (ctx_decls cx) n u) = n /\
  In r (rInfo_addr (runInfo (ctx_decls cx) n u)).
Proof.
  intros cx r f u n [x [v [-> [Ha [He Hc]]]]] Hn. destruct (info_replace (ctx_decls cx) n x r f (Src_SVal v) He) as [K [R [F A]]].
  repeat split; try assumption; [apply infos_in; exact Hn| |apply info_at]. rewrite info_act. exact (on_action_eq cx _ Ha).
Qed.

Lemma any_of_gen : forall {A} (f : A -> bool) l,
  hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map f l) = existsb f l.
Proof. intros A f l. exact (any_b_map f l). Qed.

Lemma in_act_infos : forall cx u n, In (n, Rule_PRun u) (ixs 1 (ctx_rules cx)) -> on_action cx (run_act u) = true ->
  In (runInfo (ctx_decls cx) n u) (infosOf (ctx_decls cx) (ctx_rules cx)) /\ rInfo_action (runInfo (ctx_decls cx) n u) = actDecl_name (ctx_act cx) /\
  rInfo_at_ (runInfo (ctx_decls cx) n u) = n.
Proof.
  intros cx u n Hn Ha. repeat split; [apply infos_in; exact Hn| |apply info_at]. rewrite info_act. exact (on_action_eq cx _ Ha).
Qed.

Lemma ixs_of_rule : forall cx u, In (Rule_PRun u) (ctx_rules cx) -> exists n, In (n, Rule_PRun u) (ixs 1 (ctx_rules cx)).
Proof. intros cx u H. exact (ixs_of_in _ _ 1 H). Qed.

(* ------------------------------------------------------------------------------------------------ the conjuncts that need no Hexcl *)
Lemma c_replace_key : forall cx, Pts cx -> forall r p, In p (repl_pairs cx r) -> keyField cx r <> Some (fst p).
Proof.
  intros cx [Hw Hi] r p Hp Hk. destruct (repl_pairs_src cx r p Hp) as [u [Hin Hs]]. destruct (ixs_of_rule cx u Hin) as [n Hn].
  destruct (src_info cx r (fst p) u n Hs Hn) as [H1 [H2 [H3 [H4 [H5 [H6 H7]]]]]].
  assert (Hkf : keyFld (ctx_decls cx) (rInfo_rec (runInfo (ctx_decls cx) n u)) = Some (fst p)) by (rewrite H4; exact Hk).
  exact (id_replace_key _ _ _ _ _ Hi H1 H2 H3 Hkf (eq_sym H5)).
Qed.

Lemma c_give_key : forall cx, Pts cx -> forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true ->
  keyField cx r = Some fld.
Proof.
  intros cx [Hw Hi] x r fld Hin Hg Ha. destruct (ixs_of_rule cx _ Hin) as [n Hn]. destruct (in_act_infos cx (Run_RDo x) n Hn Ha) as [H1 [H2 H3]].
  destruct (info_give (ctx_decls cx) n x r fld Hg) as [G1 [G2 G3]].
  pose proof (id_give_key _ _ _ _ Hi H1 H2 G1) as Hk. rewrite G2, G3 in Hk. exact Hk.
Qed.

Lemma names_record_src : forall cx r, names_record cx r = true ->
  exists x n, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) /\ In (n, Rule_PRun (Run_RDo x)) (ixs 1 (ctx_rules cx)) /\ on_action cx (rDoArgs_a x) = true /\
    (rInfo_kind (runInfo (ctx_decls cx) n (Run_RDo x)) = "replace" \/ rInfo_kind (runInfo (ctx_decls cx) n (Run_RDo x)) = "takeout") /\ In r (rInfo_addr (runInfo (ctx_decls cx) n (Run_RDo x))).
Proof.
  intros cx r H. destruct (names_record_in cx r H) as [ru [Hin [[x [-> [Ha Ht]]]|[x [-> [Ha [f [v He]]]]]]]].
  - destruct (ixs_of_rule cx _ Hin) as [n Hn]. destruct (info_takeout (ctx_decls cx) n x r Ht) as [K [R A]]. exists x, n. repeat split; try assumption. right. exact K.
  - destruct (ixs_of_rule cx _ Hin) as [n Hn]. destruct (info_replace (ctx_decls cx) n x r f (Src_SVal v) (sets_value_eff _ _ _ _ He)) as [K [R [F A]]]. exists x, n. repeat split; try assumption. left. exact K.
Qed.

Lemma c_give_and_name : forall cx, Pts cx -> forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true ->
  names_record cx r = false.
Proof.
  intros cx [Hw Hi] x r fld Hin Hg Ha. destruct (names_record cx r) eqn:E; [exfalso|reflexivity].
  destruct (names_record_src cx _ E) as [u [n [Hu [Hn [Hau [Hk Hadr]]]]]].
  destruct (ixs_of_rule cx _ Hin) as [m Hm]. destruct (in_act_infos cx (Run_RDo x) m Hm Ha) as [H1 [H2 H3]].
  destruct (in_act_infos cx (Run_RDo u) n Hn Hau) as [R1 [R2 R3]]. destruct (info_give (ctx_decls cx) m x r fld Hg) as [G1 [G2 G3]].
  refine (id_give_and_name _ _ _ _ _ Hi H1 H2 G1 R1 R2 _ _).
  - destruct Hk as [Hk|Hk]; [right; left; exact Hk|right; right; exact Hk].
  - rewrite G2. exact Hadr.
Qed.

(* ------------------------------------------------------------------------------------------------ the conjuncts that lean on Hexcl *)
Lemma hex_apply : forall cx, Hexcl cx -> forall n1 u1 n2 u2, In (n1, Rule_PRun u1) (ixs 1 (ctx_rules cx)) -> In (n2, Rule_PRun u2) (ixs 1 (ctx_rules cx)) ->
  on_action cx (run_act u1) = true -> on_action cx (run_act u2) = true ->
  (rInfo_canon (runInfo (ctx_decls cx) n1 u1) && rInfo_canon (runInfo (ctx_decls cx) n2 u2) = true) ->
  exclusive (rInfo_lits (runInfo (ctx_decls cx) n1 u1)) (rInfo_lits (runInfo (ctx_decls cx) n2 u2)) = true ->
  rule_holds cx u1 = false \/ rule_holds cx u2 = false.
Proof.
  intros cx Hx n1 u1 n2 u2 H1 H2 A1 A2 Hc He. apply andb_prop in Hc. destruct Hc as [C1 C2].
  exact (Hx n1 u1 n2 u2 (ixs_snd _ _ _ H1) (ixs_snd _ _ _ H2) A1 A2 C1 C2 He).
Qed.

Lemma src_holds : forall cx r f u, names_one cx r = true -> repl_src cx r f u -> rule_holds cx u = true.
Proof.
  intros cx r f u Hn [x [v [-> [Ha [He Hc]]]]]. unfold rule_holds. rewrite He. simpl. rewrite Hc, Hn. reflexivity.
Qed.

Lemma src_act : forall cx r f u, repl_src cx r f u -> on_action cx (run_act u) = true.
Proof. intros cx r f u [x [v [-> [Ha _]]]]. exact Ha. Qed.

(* NoDup, by induction on the rules: no two rules of a call hold and replace one field of one record *)
Lemma nodup_gen : forall cx r rs c,
  (forall p q, In p (ixs c rs) -> In q (ixs c rs) -> fst p < fst q -> forall f t1 t2, pair_rule cx r (snd p) = [(f, t1)] -> pair_rule cx r (snd q) = [(f, t2)] -> False) ->
  NoDup (List.map fst (List.flat_map (pair_rule cx r) rs)).
Proof.
  intros cx r rs. induction rs as [|ru t IH]; intros c H; simpl; [constructor|].
  destruct (rp_shape cx r ru) as [E|[f [t1 [E _]]]].
  - rewrite E. simpl. apply (IH (S c)). intros p q Hp Hq Hl f' t1' t2' E1' E2'. exact (H p q (or_intror Hp) (or_intror Hq) Hl f' t1' t2' E1' E2').
  - rewrite E. simpl. constructor.
    + intro Hin. apply in_map_iff in Hin. destruct Hin as [q' [Hq' Hin]]. apply in_flat_map in Hin. destruct Hin as [ru2 [Hru2 Hq]].
      destruct (rp_shape cx r ru2) as [E2|[f2 [t2 [E2 _]]]]; [rewrite E2 in Hq; contradiction|]. rewrite E2 in Hq. destruct Hq as [<-|[]]. simpl in Hq'. subst f2.
      destruct (ixs_of_in t ru2 (S c) Hru2) as [n2 Hn2]. pose proof (ixs_ge t (S c) _ Hn2) as Hge. simpl in Hge.
      assert (Hlt : fst (Z.of_nat c, ru) < fst (n2, ru2)) by (simpl; lia).
      exact (H (Z.of_nat c, ru) (n2, ru2) (or_introl eq_refl) (or_intror Hn2) Hlt _ _ _ E E2).
    + apply (IH (S c)). intros p q Hp Hq Hl f' t1' t2' E1' E2'. exact (H p q (or_intror Hp) (or_intror Hq) Hl f' t1' t2' E1' E2').
Qed.

Lemma c_distinct : forall cx, Pts cx -> Hexcl cx -> forall r, names_one cx r = true -> NoDup (List.map fst (repl_pairs cx r)).
Proof.
  intros cx [Hw Hi] Hx r Hno. rewrite repl_pairs_flat. apply (nodup_gen cx r (ctx_rules cx) 1).
  intros [n1 ru1] [n2 ru2] H1 H2 Hlt f t1 t2 E1 E2. simpl in *.
  destruct (rp_shape cx r ru1) as [E|[f1 [s1 [E [u1 [-> Hs1]]]]]]; [rewrite E1 in E; discriminate|].
  rewrite E1 in E. injection E as <- _.
  destruct (rp_shape cx r ru2) as [E'|[f2 [s2 [E' [u2 [-> Hs2]]]]]]; [rewrite E2 in E'; discriminate|].
  rewrite E2 in E'. injection E' as <- _.
  destruct (src_info cx r f u1 n1 Hs1 H1) as [A1 [A2 [A3 [A4 [A5 [A6 A7]]]]]].
  destruct (src_info cx r f u2 n2 Hs2 H2) as [B1 [B2 [B3 [B4 [B5 [B6 B7]]]]]].
  destruct (wp_replace_pair _ _ _ _ Hw A1 B1 A2 A3 B2 B3 (ltac:(rewrite A6, B6; exact Hlt)) (eq_trans A4 (eq_sym B4)) (eq_trans A5 (eq_sym B5))) as [Hc He].
  destruct (hex_apply cx Hx _ _ _ _ H1 H2 (src_act cx _ _ _ Hs1) (src_act cx _ _ _ Hs2) Hc He) as [F|F];
  [rewrite (src_holds cx r f u1 Hno Hs1) in F; discriminate|rewrite (src_holds cx r f u2 Hno Hs2) in F; discriminate].
Qed.

Lemma c_takeout_replace : forall cx, Pts cx -> Hexcl cx -> forall x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_takeout x r -> on_action cx (rDoArgs_a x) = true ->
  cndHolds cx (rDoArgs_cnd x) = true -> names_one cx r = true -> repl_pairs cx r = [].
Proof.
  intros cx [Hw Hi] Hx x r Hin Ht Ha Hc Hno. destruct (repl_pairs cx r) as [|p t] eqn:E; [reflexivity|exfalso].
  assert (Hp : In p (repl_pairs cx r)) by (rewrite E; left; reflexivity).
  destruct (repl_pairs_src cx _ p Hp) as [u [Hu Hs]]. destruct (ixs_of_rule cx u Hu) as [n Hn]. destruct (ixs_of_rule cx _ Hin) as [m Hm].
  destruct (src_info cx _ _ u n Hs Hn) as [A1 [A2 [A3 [A4 [A5 [A6 A7]]]]]]. destruct (in_act_infos cx (Run_RDo x) m Hm Ha) as [B1 [B2 B3]].
  destruct (info_takeout (ctx_decls cx) m x r Ht) as [T1 [T2 T3]].
  destruct (wp_takeout_replace _ _ _ _ Hw B1 A1 B2 T1 A2 A3 (eq_trans T2 (eq_sym A4))) as [Hc' He].
  destruct (hex_apply cx Hx _ _ _ _ Hm Hn Ha (src_act cx _ _ _ Hs) Hc' He) as [F|F];
  [unfold rule_holds in F; unfold is_takeout in Ht; rewrite Ht in F; rewrite Hc, Hno in F; discriminate|rewrite (src_holds cx _ _ u Hno Hs) in F; discriminate].
Qed.

Lemma nowrite_src : forall cx ru, nowrite_holds cx ru = true ->
  exists x w, ru = Rule_PRun (Run_RDo x) /\ rDoArgs_eff x = Eff_ENoWrite w /\ on_action cx (rDoArgs_a x) = true /\ rule_holds cx (Run_RDo x) = true.
Proof.
  intros cx ru H. destruct ru as [u|c|c|c|c]; try discriminate. destruct u as [x]. unfold nowrite_holds in H. destruct (rDoArgs_eff x) as [w|p|y|r|w] eqn:Ee; try discriminate.
  apply andb_prop in H. destruct H as [H1 H2]. exists x, w. repeat split; try assumption. unfold rule_holds. rewrite Ee. exact H2.
Qed.

Lemma remove_names : forall cx r, remove_of cx r <> None -> names_one cx r = true.
Proof.
  intros cx r H. unfold remove_of in H. unfold names_one, addressed.
  destruct (keyText cx r) as [k|]; [|exfalso; apply H; reflexivity]. cbn. destruct (storedFor cx r k) as [s|]; [reflexivity|exfalso; apply H; reflexivity].
Qed.

Lemma put_replace_names : forall cx r, put_of_replace cx r <> None -> names_one cx r = true /\ repl_pairs cx r <> [].
Proof.
  intros cx r H. unfold put_of_replace, replaces_any in H. unfold names_one. destruct (repl_pairs cx r) as [|p t]; [exfalso; apply H; reflexivity|].
  destruct (addressed cx r) as [s|]; [|exfalso; apply H; reflexivity]. split; [reflexivity|discriminate].
Qed.

Lemma c_nowrite : forall cx, Pts cx -> Hexcl cx -> forall ru, In ru (ctx_rules cx) -> nowrite_holds cx ru = true ->
  (forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = false) /\
  (forall x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_takeout x r -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true -> remove_of cx r = None) /\
  (forall r, put_of_replace cx r = None).
Proof.
  intros cx [Hw Hi] Hx ru Hru Hnw. destruct (nowrite_src cx ru Hnw) as [x0 [w0 [-> [Hn0e [Ha0 Hh0]]]]]. destruct (ixs_of_rule cx _ Hru) as [n0 Hn0].
  destruct (in_act_infos cx (Run_RDo x0) n0 Hn0 Ha0) as [N1 [N2 N3]]. pose proof (info_nowrite (ctx_decls cx) n0 x0 w0 Hn0e) as Hk0. repeat split.
  - intros x r fld Hin Hg Ha. destruct (cndHolds cx (rDoArgs_cnd x)) eqn:Hc; [exfalso|reflexivity]. destruct (ixs_of_rule cx _ Hin) as [m Hm].
    destruct (in_act_infos cx (Run_RDo x) m Hm Ha) as [B1 [B2 B3]]. destruct (info_give (ctx_decls cx) m x r fld Hg) as [G1 [G2 G3]].
    destruct (wp_nowrite_effect _ _ _ _ Hw N1 B1 N2 Hk0 B2 (or_intror (or_introl G1))) as [Hc' He].
    destruct (hex_apply cx Hx _ _ _ _ Hn0 Hm Ha0 Ha Hc' He) as [F|F]; [rewrite Hh0 in F; discriminate|].
    unfold rule_holds in F. rewrite (sets_allocated_eff _ _ _ Hg) in F. simpl in F. rewrite Hc in F. discriminate.
  - intros x r Hin Ht Ha Hc. destruct (remove_of cx r) eqn:Er; [exfalso|reflexivity].
    assert (Hno : names_one cx r = true) by (apply remove_names; rewrite Er; discriminate).
    destruct (ixs_of_rule cx _ Hin) as [m Hm]. destruct (in_act_infos cx (Run_RDo x) m Hm Ha) as [B1 [B2 B3]]. destruct (info_takeout (ctx_decls cx) m x r Ht) as [T1 [T2 T3]].
    destruct (wp_nowrite_effect _ _ _ _ Hw N1 B1 N2 Hk0 B2 (or_intror (or_intror T1))) as [Hc' He].
    destruct (hex_apply cx Hx _ _ _ _ Hn0 Hm Ha0 Ha Hc' He) as [F|F]; [rewrite Hh0 in F; discriminate|].
    unfold rule_holds in F. unfold is_takeout in Ht. rewrite Ht in F. rewrite Hc, Hno in F. discriminate.
  - intros r. destruct (put_of_replace cx r) as [w|] eqn:Ep; [exfalso|reflexivity].
    destruct (put_replace_names cx r (ltac:(rewrite Ep; discriminate))) as [Hno Hne].
    destruct (repl_pairs cx r) as [|p t] eqn:E; [apply Hne; reflexivity|].
    assert (Hp : In p (repl_pairs cx r)) by (rewrite E; left; reflexivity). destruct (repl_pairs_src cx r p Hp) as [u [Hu Hs]].
    destruct (ixs_of_rule cx u Hu) as [n Hn]. destruct (src_info cx r _ u n Hs Hn) as [A1 [A2 [A3 [A4 [A5 [A6 A7]]]]]].
    destruct (wp_nowrite_effect _ _ _ _ Hw N1 A1 N2 Hk0 A2 (or_introl A3)) as [Hc' He].
    destruct (hex_apply cx Hx _ _ _ _ Hn0 Hn Ha0 (src_act cx _ _ _ Hs) Hc' He) as [F|F]; [rewrite Hh0 in F; discriminate|rewrite (src_holds cx r _ u Hno Hs) in F; discriminate].
Qed.

(* ------------------------------------------------------------------------------------------------ a give of a value, at its place *)
Lemma info_giveval : forall ds n x r f v, In (Build_FieldSet r f true (Becomes_Value v)) (setsOf (rDoArgs_eff x)) ->
  rInfo_kind (runInfo ds n (Run_RDo x)) = "giveval" /\ rInfo_rec (runInfo ds n (Run_RDo x)) = r /\ rInfo_fld (runInfo ds n (Run_RDo x)) = f.
Proof. intros ds n x r f v Hs. pose proof (sets_giveval_eff _ _ _ _ Hs) as He. unfold runInfo. rewrite He. simpl. repeat split. Qed.

Definition gpair_set (cx : Ctx) (r : string) (f : FieldSet) : list (string * string) :=
  match fieldSet_becomes f with
  | Becomes_Value v =>
      if fieldSet_made f && String.eqb (fieldSet_rec f) r
      then match operandSet cx (operandOf cx v) with Some t => [(fieldSet_fld f, t)] | None => [] end else []
  | Becomes_Allocated _ => []
  end.
Definition gpair_rule (cx : Ctx) (r : string) (ru : Rule) : list (string * string) :=
  match ru with
  | Rule_PRun (Run_RDo x) =>
      if on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x) then List.flat_map (gpair_set cx r) (setsOf (rDoArgs_eff x)) else []
  | _ => []
  end.

Lemma given_m_flat : forall cx r, given_m cx r = List.flat_map (gpair_rule cx r) (ctx_rules cx).
Proof.
  intros cx r. unfold given_m. apply flat_map_ext. intros ru. destruct ru as [u|u|u|u|u]; try reflexivity. destruct u as [x]. unfold gpair_rule, acts_on, on_action.
  rewrite <- cnd_holds_is. destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))); simpl; [|reflexivity]. destruct (cndHolds cx (rDoArgs_cnd x)); simpl; [|reflexivity].
  unfold gives_value, setsOf. destruct (rDoArgs_eff x) as [w|p|y|r0|w]; try reflexivity. destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl; try reflexivity.
  - unfold gpair_set. simpl. destruct (String.eqb r0 r); simpl; [|reflexivity]. destruct (operandSet cx (operandOf cx sr)); reflexivity.
Qed.

(* the rule of a pair: a give of a value of the action, that holds, of the record and the field *)
Definition gv_src (cx : Ctx) (r f : string) (u : Run) : Prop :=
  exists x v, u = Run_RDo x /\ on_action cx (rDoArgs_a x) = true /\ In (Build_FieldSet r f true (Becomes_Value v)) (setsOf (rDoArgs_eff x)) /\ cndHolds cx (rDoArgs_cnd x) = true.

Lemma gp_shape : forall cx r ru, gpair_rule cx r ru = [] \/ exists f t, gpair_rule cx r ru = [(f, t)] /\ exists u, ru = Rule_PRun u /\ gv_src cx r f u.
Proof.
  intros cx r ru. destruct ru as [[x]|c|c|c|c]; try (left; reflexivity). unfold gpair_rule.
  destruct (on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x)) eqn:E; [|left; reflexivity]. apply andb_prop in E. destruct E as [E1 E3].
  pose proof (sets_le1 (rDoArgs_eff x)) as H1. destruct (setsOf (rDoArgs_eff x)) as [|f0 [|g l]] eqn:Es; [left; reflexivity| |destruct H1].
  destruct f0 as [r0 f mm b]. destruct b as [u|sr]; simpl; [left; reflexivity|]. unfold gpair_set. simpl. destruct mm; simpl; [|left; reflexivity].
  destruct (String.eqb r0 r) eqn:E2; [|left; reflexivity]. apply String.eqb_eq in E2. subst r0. destruct (operandSet cx (operandOf cx sr)) as [t|]; [|left; reflexivity]. simpl.
  right. exists f, t. split; [reflexivity|]. exists (Run_RDo x). split; [reflexivity|]. exists x, sr. repeat split; try assumption. rewrite Es. left. reflexivity.
Qed.

Lemma given_pairs_src : forall cx r p, In p (given_m cx r) -> exists u, In (Rule_PRun u) (ctx_rules cx) /\ gv_src cx r (fst p) u.
Proof.
  intros cx r p H. rewrite given_m_flat in H. apply in_flat_map in H. destruct H as [ru [Hin Hp]].
  destruct (gp_shape cx r ru) as [E|[f [t [E [u [Hu Hs]]]]]]; [rewrite E in Hp; contradiction|].
  rewrite E in Hp. destruct Hp as [<-|[]]. subst ru. exists u. split; [exact Hin|exact Hs].
Qed.

Lemma gsrc_info : forall cx r f u n, gv_src cx r f u -> In (n, Rule_PRun u) (ixs 1 (ctx_rules cx)) ->
  In (runInfo (ctx_decls cx) n u) (infosOf (ctx_decls cx) (ctx_rules cx)) /\
  rInfo_action (runInfo (ctx_decls cx) n u) = actDecl_name (ctx_act cx) /\ rInfo_kind (runInfo (ctx_decls cx) n u) = "giveval" /\
  rInfo_rec (runInfo (ctx_decls cx) n u) = r /\ rInfo_fld (runInfo (ctx_decls cx) n u) = f /\ rInfo_at_ (runInfo (ctx_decls cx) n u) = n.
Proof.
  intros cx r f u n [x [v [-> [Ha [Hs Hc]]]]] Hn. destruct (info_giveval (ctx_decls cx) n x r f v Hs) as [K [R F]].
  repeat split; try assumption; [apply infos_in; exact Hn| |apply info_at]. rewrite info_act. exact (on_action_eq cx _ Ha).
Qed.

Lemma gsrc_holds : forall cx r f u, gv_src cx r f u -> rule_holds cx u = true.
Proof.
  intros cx r f u [x [v [-> [Ha [Hs Hc]]]]]. unfold rule_holds. rewrite (sets_giveval_eff _ _ _ _ Hs). simpl. exact Hc.
Qed.

Lemma gsrc_act : forall cx r f u, gv_src cx r f u -> on_action cx (run_act u) = true.
Proof. intros cx r f u [x [v [-> [Ha _]]]]. exact Ha. Qed.

Lemma nodup_gen_g : forall cx r rs c,
  (forall p q, In p (ixs c rs) -> In q (ixs c rs) -> fst p < fst q -> forall f t1 t2, gpair_rule cx r (snd p) = [(f, t1)] -> gpair_rule cx r (snd q) = [(f, t2)] -> False) ->
  NoDup (List.map fst (List.flat_map (gpair_rule cx r) rs)).
Proof.
  intros cx r rs. induction rs as [|ru t IH]; intros c H; simpl; [constructor|].
  destruct (gp_shape cx r ru) as [E|[f [t1 [E _]]]].
  - rewrite E. simpl. apply (IH (S c)). intros p q Hp Hq Hl f' t1' t2' E1' E2'. exact (H p q (or_intror Hp) (or_intror Hq) Hl f' t1' t2' E1' E2').
  - rewrite E. simpl. constructor.
    + intro Hin. apply in_map_iff in Hin. destruct Hin as [q' [Hq' Hin]]. apply in_flat_map in Hin. destruct Hin as [ru2 [Hru2 Hq]].
      destruct (gp_shape cx r ru2) as [E2|[f2 [t2 [E2 _]]]]; [rewrite E2 in Hq; contradiction|]. rewrite E2 in Hq. destruct Hq as [<-|[]]. simpl in Hq'. subst f2.
      destruct (ixs_of_in t ru2 (S c) Hru2) as [n2 Hn2]. pose proof (ixs_ge t (S c) _ Hn2) as Hge. simpl in Hge.
      assert (Hlt : fst (Z.of_nat c, ru) < fst (n2, ru2)) by (simpl; lia).
      exact (H (Z.of_nat c, ru) (n2, ru2) (or_introl eq_refl) (or_intror Hn2) Hlt _ _ _ E E2).
    + apply (IH (S c)). intros p q Hp Hq Hl f' t1' t2' E1' E2'. exact (H p q (or_intror Hp) (or_intror Hq) Hl f' t1' t2' E1' E2').
Qed.

Lemma c_given_distinct : forall cx, Pts cx -> Hexcl cx -> forall r, NoDup (List.map fst (given_m cx r)).
Proof.
  intros cx [Hw Hi] Hx r. rewrite given_m_flat. apply (nodup_gen_g cx r (ctx_rules cx) 1).
  intros [n1 ru1] [n2 ru2] H1 H2 Hlt f t1 t2 E1 E2. simpl in *.
  destruct (gp_shape cx r ru1) as [E|[f1 [s1 [E [u1 [-> Hs1]]]]]]; [rewrite E1 in E; discriminate|].
  rewrite E1 in E. injection E as <- _.
  destruct (gp_shape cx r ru2) as [E'|[f2 [s2 [E' [u2 [-> Hs2]]]]]]; [rewrite E2 in E'; discriminate|].
  rewrite E2 in E'. injection E' as <- _.
  destruct (gsrc_info cx r f u1 n1 Hs1 H1) as [A1 [A2 [A3 [A4 [A5 A6]]]]].
  destruct (gsrc_info cx r f u2 n2 Hs2 H2) as [B1 [B2 [B3 [B4 [B5 B6]]]]].
  destruct (wp_giveval_pair _ _ _ _ Hw A1 B1 A2 A3 B2 B3 (ltac:(rewrite A6, B6; exact Hlt)) (eq_trans A4 (eq_sym B4)) (eq_trans A5 (eq_sym B5))) as [Hc He].
  destruct (hex_apply cx Hx _ _ _ _ H1 H2 (gsrc_act cx _ _ _ Hs1) (gsrc_act cx _ _ _ Hs2) Hc He) as [F|F];
  [rewrite (gsrc_holds cx r f u1 Hs1) in F; discriminate|rewrite (gsrc_holds cx r f u2 Hs2) in F; discriminate].
Qed.

Lemma c_given_key : forall cx, Pts cx -> forall r p, In p (given_m cx r) -> keyField cx r <> Some (fst p).
Proof.
  intros cx [Hw Hi] r p Hp Hk. destruct (given_pairs_src cx r p Hp) as [u [Hin Hs]]. destruct (ixs_of_rule cx u Hin) as [n Hn].
  destruct (gsrc_info cx r (fst p) u n Hs Hn) as [H1 [H2 [H3 [H4 [H5 H6]]]]].
  assert (Hkf : keyFld (ctx_decls cx) (rInfo_rec (runInfo (ctx_decls cx) n u)) = Some (fst p)) by (rewrite H4; exact Hk).
  exact (id_giveval_key _ _ _ _ _ Hi H1 H2 H3 Hkf (eq_sym H5)).
Qed.

(* ------------------------------------------------------------------------------------------------ the tree-naming points *)
(* refusal-off-line and record-undeclared: a refusal rule stands at a place of its action's refuses line, and a given record is declared *)
Definition Pts_names (cx : Ctx) : Prop :=
  offLinePoints (ctx_act cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = [] /\
  undeclaredPoints (ctx_decls cx) (ctx_act cx) (infosOf (ctx_decls cx) (ctx_rules cx)) = [].

Lemma names_of_check : forall sp h st c cx, check sp = [] -> read_call sp h st c = Some cx -> Pts_names cx.
Proof.
  intros sp h st c cx Hc Hr. destruct (read_call_ctx sp h st c cx Hr) as [Hd [Hru [Ha [_ _]]]].
  pose proof (check_action sp _ Hc Ha) as CA. unfold Pts_names. rewrite Hd, Hru. split.
  - eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto.
  - eapply nil_sub; [exact CA|]. intros x Hx. unfold checkAction. unfold hydra.core.lib.lists.concat2. rewrite !in_app_iff. tauto.
Qed.

Lemma concat4_w : forall a b c d : string, hydra.core.lib.strings.concat [a; b; c; d] = (a ++ b ++ c ++ d)%string.
Proof. intros. unfold hydra.core.lib.strings.concat. simpl. rewrite !append_assoc_s. reflexivity. Qed.

Lemma off_line_ok : forall a infos i, offLinePoints a infos = [] -> In i infos -> rInfo_action i = actDecl_name a -> rInfo_kind i = "refuse" ->
  exists j, In j (indices (hydra.core.lib.lists.length (actDecl_refuses a))) /\ ("rfs_" ++ actDecl_no a ++ "_" ++ hydra.core.lib.literals.printInt32 j)%string = rInfo_rfs i.
Proof.
  intros a infos i Hn Hi Ha Hk.
  destruct (existsb (fun j => eqStr (rInfo_rfs i) (hydra.core.lib.strings.concat ["rfs_"; actDecl_no a; "_"; hydra.core.lib.literals.printInt32 j]))
                    (indices (hydra.core.lib.lists.length (actDecl_refuses a)))) eqn:E.
  - apply existsb_exists in E. destruct E as [j [Hj Ej]]. exists j. split; [exact Hj|]. rewrite eqStr_spec in Ej. apply String.eqb_eq in Ej.
    rewrite concat4_w in Ej. symmetry. exact Ej.
  - exfalso. assert (Hin : In (Build_Problem "refusal-off-line" (actDecl_name a) [rInfo_at_ i] []) (offLinePoints a infos)).
    { unfold offLinePoints. unfold hydra.core.lib.lists.bind. apply in_flat_map. exists i. split; [apply in_filter_ak; assumption|].
      unfold hydra.core.lib.logic.ifElse. rewrite any_of_gen. unfold hydra.core.lib.lists.cons_. rewrite E. left. reflexivity. }
    rewrite Hn in Hin. contradiction.
Qed.

Lemma undeclared_ok : forall ds a infos g, undeclaredPoints ds a infos = [] -> In g infos -> rInfo_action g = actDecl_name a -> rInfo_kind g = "give" ->
  exists d, List.find (fun d => eqStr (recDecl_name d) (rInfo_rec g)) (decls_recs ds) = Some d.
Proof.
  intros ds a infos g Hn Hg Ha Hk.
  destruct (List.find (fun d => eqStr (recDecl_name d) (rInfo_rec g)) (decls_recs ds)) as [d|] eqn:E; [exists d; reflexivity|exfalso].
  assert (Hin : In (Build_Problem "record-undeclared" (actDecl_name a) [rInfo_at_ g] []) (undeclaredPoints ds a infos)).
  { unfold undeclaredPoints. unfold hydra.core.lib.lists.bind. apply in_flat_map. exists g. split; [apply in_filter_ak; assumption|].
    unfold hydra.core.lib.logic.ifElse. unfold hydra.core.lib.lists.map. 
    assert (Hx : hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map (fun d : RecDecl => eqStr (recDecl_name d) (rInfo_rec g)) (decls_recs ds)) = false).
    { rewrite any_of_gen. destruct (existsb (fun d : RecDecl => eqStr (recDecl_name d) (rInfo_rec g)) (decls_recs ds)) eqn:E2; [|reflexivity].
      apply existsb_exists in E2. destruct E2 as [d [Hd Hd2]]. pose proof (List.find_none _ _ E d Hd) as H. rewrite H in Hd2. discriminate. }
    unfold hydra.core.lib.lists.map in Hx. rewrite Hx. left. reflexivity. }
  rewrite Hn in Hin. contradiction.
Qed.

Lemma c_refuse_on_line : forall cx, Pts_names cx -> forall x w, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> rDoArgs_eff x = Eff_ERefuse w -> on_action cx (rDoArgs_a x) = true ->
  exists j, In j (places cx) /\ rfs_name cx j = w.
Proof.
  intros cx [Ho _] x w Hin He Ha. destruct (ixs_of_rule cx _ Hin) as [n Hn]. destruct (in_act_infos cx (Run_RDo x) n Hn Ha) as [H1 [H2 _]].
  destruct (info_refuse (ctx_decls cx) n x w He) as [K R].
  destruct (off_line_ok _ _ _ Ho H1 H2 K) as [j [Hj E]]. exists j. split; [exact Hj|]. unfold rfs_name. rewrite E. exact R.
Qed.

Lemma c_give_declared : forall cx, Pts_names cx -> forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true ->
  exists d, recDecl cx r = Some d.
Proof.
  intros cx [_ Hu] x r fld Hin Hg Ha. destruct (ixs_of_rule cx _ Hin) as [n Hn]. destruct (in_act_infos cx (Run_RDo x) n Hn Ha) as [H1 [H2 _]].
  destruct (info_give (ctx_decls cx) n x r fld Hg) as [G1 [G2 _]].
  destruct (undeclared_ok _ _ _ _ Hu H1 H2 G1) as [d E]. exists d. unfold recDecl. rewrite lists_find. rewrite G2 in E. exact E.
Qed.

(* ------------------------------------------------------------------------------------------------ the link *)
Theorem writes_link : forall sp h st c cx, check sp = [] -> read_call sp h st c = Some cx -> Hexcl cx ->
  (forall x w, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> rDoArgs_eff x = Eff_ERefuse w -> on_action cx (rDoArgs_a x) = true ->
     exists j, In j (places cx) /\ rfs_name cx j = w) /\ WfWrites cx.
Proof.
  intros sp h st c cx Hc Hr Hx. pose proof (pts_of_check sp h st c cx Hc Hr) as P. pose proof (names_of_check sp h st c cx Hc Hr) as N.
  split; [exact (c_refuse_on_line cx N)|].
  unfold WfWrites. refine (conj _ (conj _ (conj _ (conj _ (conj _ (conj _ (conj _ _))))))).
  - intros x r fld H Hg H0. exact (conj (c_give_declared cx N x r fld H Hg H0) (c_give_key cx P x r fld H Hg H0)).
  - intros r E. exact (c_distinct cx P Hx r E).
  - intros r p H. exact (c_replace_key cx P r p H).
  - intros x r fld H Hg H0. exact (c_give_and_name cx P x r fld H Hg H0).
  - intros x r H Ht H0 Hc0 E. exact (c_takeout_replace cx P Hx x r H Ht H0 Hc0 E).
  - intros ru H H0. exact (c_nowrite cx P Hx ru H H0).
  - intros r p H. exact (c_given_key cx P r p H).
  - intros r. exact (c_given_distinct cx P Hx r).
Qed.
Print Assumptions writes_link.
