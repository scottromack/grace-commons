(* writes.v: what the interpreter writes is what the rules of the action name (unit `spec-first: what each rule form means, the two theorems, and
   List checked, in Rocq`, step 5). Written by hand, once. *)
From Stdlib Require Import micromega.Lia.
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool hydra.lib.base.
Require Import grace.spec_tree grace.spec_interp meaning_i reading iface judge_new.
Import ListNotations. Open Scope string_scope. Open Scope Z_scope.

(* ------------------------------------------------------------------------------------------------ the sameness of records and of writes *)
Lemma cellOf_some_in : forall s f v, cellOf s f = Some v -> exists c, In c (stored_cells s) /\ cell_name c = f.
Proof.
  intros s f v H. unfold cellOf, hydra.core.lib.optionals.match_ in H. rewrite lists_find in H.
  destruct (List.find (fun c => eqStr (cell_name c) f) (stored_cells s)) as [c|] eqn:E; [|discriminate].
  apply find_some in E. destruct E as [Hin E]. rewrite eqStr_spec in E. apply String.eqb_eq in E. exists c. auto.
Qed.

Lemma stored_same_iff : forall s t, stored_same s t = true <-> stored_rec s = stored_rec t /\ forall f, cellOf s f = cellOf t f.
Proof.
  intros s t. unfold stored_same. rewrite andb_true_iff, String.eqb_eq, forallb_forall. split.
  - intros [Hr H]. split; [exact Hr|]. intros f.
    destruct (cellOf s f) as [v|] eqn:Es.
    + destruct (cellOf_some_in s f v Es) as [c [Hc Hn]]. specialize (H c (in_or_app _ _ _ (or_introl Hc))). unfold same_look_up in H. rewrite Hn, Es in H.
      destruct (cellOf t f) as [w|]; [|discriminate]. apply String.eqb_eq in H. rewrite H. reflexivity.
    + destruct (cellOf t f) as [w|] eqn:Et; [|reflexivity].
      destruct (cellOf_some_in t f w Et) as [c [Hc Hn]]. specialize (H c (in_or_app _ _ _ (or_intror Hc))). unfold same_look_up in H. rewrite Hn, Es, Et in H. discriminate.
  - intros [Hr H]. split; [exact Hr|]. intros c _. unfold same_look_up. rewrite (H (cell_name c)). destruct (cellOf t (cell_name c)); [apply eqb_reflx_str|reflexivity].
Qed.

Lemma stored_same_refl : forall s, stored_same s s = true.
Proof. intros s. apply stored_same_iff. split; reflexivity. Qed.

Lemma stored_same_sym : forall s t, stored_same s t = true -> stored_same t s = true.
Proof. intros s t H. apply stored_same_iff in H. destruct H as [H1 H2]. apply stored_same_iff. split; [symmetry; exact H1|intros f; symmetry; apply H2]. Qed.

Lemma stored_same_trans : forall s t u, stored_same s t = true -> stored_same t u = true -> stored_same s u = true.
Proof.
  intros s t u H H'. apply stored_same_iff in H. apply stored_same_iff in H'. destruct H as [H1 H2]. destruct H' as [H1' H2'].
  apply stored_same_iff. split; [congruence|intros f; rewrite (H2 f); apply H2'].
Qed.

(* the effect of a write on its record: put as this, or taken out *)
Definition eff (w : Write) : option Stored := match w with Write_Put s => Some s | Write_Remove _ => None end.
Definition eqe (a b : option Stored) : bool := opt_eqb stored_same a b.

Lemma eqe_refl : forall a, eqe a a = true.
Proof. intros [s|]; unfold eqe, opt_eqb; [apply stored_same_refl|reflexivity]. Qed.
Lemma eqe_sym : forall a b, eqe a b = true -> eqe b a = true.
Proof. intros [s|] [t|]; unfold eqe, opt_eqb; auto using stored_same_sym. Qed.
Lemma eqe_trans : forall a b c, eqe a b = true -> eqe b c = true -> eqe a c = true.
Proof. intros [s|] [t|] [u|]; unfold eqe, opt_eqb; try discriminate; eauto using stored_same_trans. Qed.

Lemma same_final_eqe : forall a b, same_final a b = true -> match a, b with Some x, Some y => eqe x y = true | None, None => True | _, _ => False end.
Proof. intros [x|] [y|]; unfold same_final; simpl; auto; discriminate. Qed.
Lemma same_final_of : forall x y, eqe x y = true -> same_final (Some x) (Some y) = true.
Proof. intros. unfold same_final. exact H. Qed.
Lemma same_final_refl : forall a, same_final a a = true.
Proof. intros [x|]; [apply same_final_of, eqe_refl|reflexivity]. Qed.
Lemma same_final_sym : forall a b, same_final a b = true -> same_final b a = true.
Proof. intros [x|] [y|]; unfold same_final; simpl; auto using eqe_sym. Qed.
Lemma same_final_trans : forall a b c, same_final a b = true -> same_final b c = true -> same_final a c = true.
Proof. intros [x|] [y|] [z|]; unfold same_final; simpl; try discriminate; eauto using eqe_trans. Qed.

(* ------------------------------------------------------------------------------------------------ what a list of writes leaves of one record *)
Definition kmatch (cx : Ctx) (w : Write) (k : string * string) : bool := match wkey cx w with Some k' => key_same k' k | None => false end.
Definition step_fin (cx : Ctx) (k : string * string) (acc : option (option Stored)) (w : Write) : option (option Stored) :=
  match wkey cx w with Some k' => if key_same k' k then Some (eff w) else acc | None => acc end.
Lemma final_fold : forall cx ws k, final cx ws k = List.fold_left (step_fin cx k) ws None.
Proof. intros. unfold final, step_fin, eff. reflexivity. Qed.

Lemma key_same_eq : forall a b, key_same a b = true <-> a = b.
Proof.
  intros [a1 a2] [b1 b2]. unfold key_same. simpl. rewrite andb_true_iff, !String.eqb_eq. split; [intros [H1 H2]; congruence|intros H; inversion H; auto].
Qed.

Lemma fold_class : forall cx k e0 ws acc,
  (forall w, In w ws -> kmatch cx w k = true -> eqe (eff w) e0 = true) ->
  (match acc with None => True | Some e => eqe e e0 = true end) ->
  match List.fold_left (step_fin cx k) ws acc with
  | None => acc = None /\ forall w, In w ws -> kmatch cx w k = false
  | Some e => eqe e e0 = true end.
Proof.
  intros cx k e0. induction ws as [|w ws IH]; intros acc Hw Hacc; simpl.
  - destruct acc as [e|]; [exact Hacc|split; [reflexivity|intros w []]].
  - assert (Hstep : match step_fin cx k acc w with None => acc = None /\ kmatch cx w k = false | Some e => eqe e e0 = true end).
    {
      unfold step_fin, kmatch. destruct (wkey cx w) as [k'|] eqn:Ew.
      - destruct (key_same k' k) eqn:E.
        + apply (Hw w (or_introl eq_refl)). unfold kmatch. rewrite Ew, E. reflexivity.
        + destruct acc as [e|]; [exact Hacc|split; reflexivity].
      - destruct acc as [e|]; [exact Hacc|split; reflexivity]. }
    assert (Hws : forall w', In w' ws -> kmatch cx w' k = true -> eqe (eff w') e0 = true) by (intros w' H1 H2; apply Hw; [right; exact H1|exact H2]).
    specialize (IH (step_fin cx k acc w) Hws).
    destruct (step_fin cx k acc w) as [e|] eqn:Es.
    + specialize (IH Hstep). destruct (List.fold_left (step_fin cx k) ws (Some e)) as [r|]; [exact IH|]. destruct IH as [C _]; discriminate C.
    + destruct Hstep as [Ha Hk]. specialize (IH I). destruct (List.fold_left (step_fin cx k) ws None) as [e|] eqn:Ef; [exact IH|].
      destruct IH as [_ IH]. split; [exact Ha|]. intros w' [<-|Hin]; [exact Hk|apply IH; exact Hin].
Qed.

Lemma fold_some : forall cx k ws acc w, In w ws -> kmatch cx w k = true -> List.fold_left (step_fin cx k) ws acc <> None.
Proof.
  intros cx k. induction ws as [|v ws IH]; intros acc w Hin Hk; [destruct Hin|]. simpl.
  destruct Hin as [<-|Hin].
  - assert (Hs : step_fin cx k acc v <> None) by (unfold step_fin, kmatch in *; destruct (wkey cx v); [rewrite Hk; discriminate|discriminate]).
    clear IH. generalize dependent (step_fin cx k acc v). intros a Ha. revert a Ha. induction ws as [|u ws IH]; intros a Ha; simpl; [exact Ha|].
    apply IH. unfold step_fin. destruct (wkey cx u) as [k'|]; [destruct (key_same k' k); [discriminate|exact Ha]|exact Ha].
  - eapply IH; eauto.
Qed.

Lemma fold_none : forall cx k ws, (forall w, In w ws -> kmatch cx w k = false) -> List.fold_left (step_fin cx k) ws None = None.
Proof.
  intros cx k. induction ws as [|w ws IH]; intros H; simpl; [reflexivity|].
  assert (step_fin cx k None w = None) by (unfold step_fin, kmatch in *; specialize (H w (or_introl eq_refl)); destruct (wkey cx w) as [k'|]; [simpl in H; rewrite H; reflexivity|reflexivity]).
  rewrite H0. apply IH. intros w' Hw'; apply H; right; exact Hw'.
Qed.

Lemma final_none_iff : forall cx ws k, final cx ws k = None <-> forall w, In w ws -> kmatch cx w k = false.
Proof.
  intros cx ws k. rewrite final_fold. split.
  - intros H w Hin. destruct (kmatch cx w k) eqn:E; [|reflexivity]. exfalso. exact (fold_some cx k ws None w Hin E H).
  - apply fold_none.
Qed.

Lemma kmatch_iff : forall cx w k, kmatch cx w k = true <-> wkey cx w = Some k.
Proof.
  intros cx w k. unfold kmatch. destruct (wkey cx w) as [k'|]; [rewrite key_same_eq; split; intros H; [congruence|inversion H; reflexivity]|split; [discriminate|discriminate]].
Qed.

Lemma keyed_iff : forall cx ws, keyed cx ws = true <-> forall w, In w ws -> exists k, wkey cx w = Some k.
Proof.
  intros cx ws. unfold keyed. rewrite forallb_forall. split.
  - intros H w Hw. specialize (H w Hw). destruct (wkey cx w) as [k|]; [exists k; reflexivity|discriminate].
  - intros H w Hw. destruct (H w Hw) as [k Hk]. rewrite Hk. reflexivity.
Qed.

Lemma same_writes_iff : forall cx a b, same_writes cx a b = true <->
  keyed cx a = true /\ keyed cx b = true /\ forall w k, In w (a ++ b) -> wkey cx w = Some k -> same_final (final cx a k) (final cx b k) = true.
Proof.
  intros cx a b. unfold same_writes. rewrite !andb_true_iff, forallb_forall. split.
  - intros [[Ha Hb] H]. split; [exact Ha|]. split; [exact Hb|]. intros w k Hw Hk. specialize (H w Hw). rewrite Hk in H. exact H.
  - intros [Ha [Hb H]]. split; [split; assumption|]. intros w Hw.
    assert (Hwk : exists k, wkey cx w = Some k).
    { apply in_app_or in Hw. destruct Hw as [Hw|Hw]; [apply (proj1 (keyed_iff cx a) Ha w Hw)|apply (proj1 (keyed_iff cx b) Hb w Hw)]. }
    destruct Hwk as [k Hk]. rewrite Hk. apply (H w k Hw Hk).
Qed.

Lemma same_writes_refl : forall cx a, keyed cx a = true -> same_writes cx a a = true.
Proof.
  intros cx a H. apply same_writes_iff. split; [exact H|]. split; [exact H|]. intros. apply same_final_refl.
Qed.

Lemma same_writes_sym : forall cx a b, same_writes cx a b = true -> same_writes cx b a = true.
Proof.
  intros cx a b H. apply same_writes_iff in H. destruct H as [Ha [Hb H]]. apply same_writes_iff. split; [exact Hb|]. split; [exact Ha|].
  intros w k Hw Hk. apply same_final_sym. apply (H w k); [|exact Hk]. apply in_app_or in Hw. apply in_or_app. tauto.
Qed.

Lemma final_some_of_in : forall cx ws w k, In w ws -> wkey cx w = Some k -> final cx ws k <> None.
Proof.
  intros cx ws w k Hw Hk. rewrite final_fold. apply (fold_some cx k ws None w Hw). apply kmatch_iff. exact Hk.
Qed.
Lemma in_of_final_some : forall cx ws k, final cx ws k <> None -> exists w, In w ws /\ wkey cx w = Some k.
Proof.
  intros cx ws k H. destruct (List.existsb (fun w => kmatch cx w k) ws) eqn:E.
  - apply existsb_exists in E. destruct E as [w [Hw E]]. exists w. split; [exact Hw|]. apply kmatch_iff. exact E.
  - exfalso. apply H. apply final_none_iff. intros w Hw. destruct (kmatch cx w k) eqn:Ek; [|reflexivity].
    assert (existsb (fun w => kmatch cx w k) ws = true) by (apply existsb_exists; exists w; auto). congruence.
Qed.
Lemma same_final_some_r : forall a b, same_final a b = true -> a <> None -> b <> None.
Proof. intros [x|] [y|] H Ha; [discriminate|discriminate|discriminate|exfalso; apply Ha; reflexivity]. Qed.

Lemma same_writes_trans : forall cx a b c, same_writes cx a b = true -> same_writes cx b c = true -> same_writes cx a c = true.
Proof.
  intros cx a b c H1 H2. apply same_writes_iff in H1. apply same_writes_iff in H2. destruct H1 as [Ha [Hb H1]]. destruct H2 as [_ [Hc H2]].
  apply same_writes_iff. split; [exact Ha|]. split; [exact Hc|]. intros w k Hw Hk.
  apply in_app_or in Hw. destruct Hw as [Hw|Hw].
  - pose proof (H1 w k (in_or_app _ _ _ (or_introl Hw)) Hk) as E1.
    pose proof (same_final_some_r _ _ E1 (final_some_of_in cx a w k Hw Hk)) as Hnb.
    destruct (in_of_final_some cx b k Hnb) as [w' [Hw' Hk']].
    pose proof (H2 w' k (in_or_app _ _ _ (or_introl Hw')) Hk') as E2. eapply same_final_trans; eauto.
  - pose proof (H2 w k (in_or_app _ _ _ (or_intror Hw)) Hk) as E2.
    pose proof (same_final_some_r _ _ (same_final_sym _ _ E2) (final_some_of_in cx c w k Hw Hk)) as Hnb.
    destruct (in_of_final_some cx b k Hnb) as [w' [Hw' Hk']].
    pose proof (H1 w' k (in_or_app _ _ _ (or_intror Hw')) Hk') as E1. eapply same_final_trans; eauto.
Qed.

(* two keyed lists of writes are the same where every write of one has a write of the other that leaves its record the same way, and the writes of one
   record in the second list agree among themselves *)
Definition covered (cx : Ctx) (a b : list Write) : Prop :=
  forall w, In w a -> exists v, In v b /\ wkey cx w = wkey cx v /\ eqe (eff w) (eff v) = true.
Definition agreeing (cx : Ctx) (b : list Write) : Prop :=
  forall v1 v2 k, In v1 b -> In v2 b -> wkey cx v1 = Some k -> wkey cx v2 = Some k -> eqe (eff v1) (eff v2) = true.

Lemma same_writes_cover : forall cx a b, keyed cx a = true -> keyed cx b = true -> covered cx a b -> covered cx b a -> agreeing cx b ->
  same_writes cx a b = true.
Proof.
  intros cx a b Ka Kb Cab Cba Ag. apply same_writes_iff. split; [exact Ka|]. split; [exact Kb|]. intros w k Hw Hk.
  (* a representative of the key in b *)
  assert (Hrep : exists v, In v b /\ wkey cx v = Some k).
  { apply in_app_or in Hw. destruct Hw as [Hw|Hw]; [|exists w; auto].
    destruct (Cab w Hw) as [v [Hv [E1 E2]]]. exists v. split; [exact Hv|]. rewrite <- E1. exact Hk. }
  destruct Hrep as [v0 [Hv0 Hk0]]. set (e0 := eff v0).
  assert (Hb : forall v, In v b -> kmatch cx v k = true -> eqe (eff v) e0 = true) by (intros v Hv Hm; apply kmatch_iff in Hm; apply (Ag v v0 k Hv Hv0 Hm Hk0)).
  assert (Ha : forall w', In w' a -> kmatch cx w' k = true -> eqe (eff w') e0 = true).
  { intros w' Hw' Hm. apply kmatch_iff in Hm. destruct (Cab w' Hw') as [v [Hv [E1 E2]]]. rewrite Hm in E1. symmetry in E1.
    eapply eqe_trans; [exact E2|]. apply (Ag v v0 k Hv Hv0 E1 Hk0). }
  assert (Hna : final cx a k <> None).
  { destruct (Cba v0 Hv0) as [w' [Hw' [E1 E2]]]. eapply final_some_of_in; [exact Hw'|]. rewrite <- E1. exact Hk0. }
  assert (Hnb : final cx b k <> None) by (eapply final_some_of_in; [exact Hv0|exact Hk0]).
  pose proof (fold_class cx k e0 a None Ha I) as CA. pose proof (fold_class cx k e0 b None Hb I) as CB.
  rewrite <- final_fold in CA, CB.
  destruct (final cx a k) as [ea|]; [|exfalso; apply Hna; reflexivity]. destruct (final cx b k) as [eb|]; [|exfalso; apply Hnb; reflexivity].
  apply same_final_of. eapply eqe_trans; [exact CA|]. apply eqe_sym. exact CB.
Qed.

(* ------------------------------------------------------------------------------------------------ the interpreter's writes, taken apart *)
(* what one rule of one call, whose condition holds, writes, apart from the replacements: the put of the record a field set the host allocates is of, the removal of a record taken out *)
Definition give_put (cx : Ctx) (f : FieldSet) : list Write :=
  match fieldSet_becomes f with Becomes_Allocated _ => [put_of_give cx (fieldSet_rec f) (fieldSet_fld f)] | Becomes_Value _ => [] end.
Definition eff_do (cx : Ctx) (x : RDoArgs) : list Write :=
  if cndHolds cx (rDoArgs_cnd x) then
    (List.flat_map (give_put cx) (setsOf (rDoArgs_eff x)) ++
     match rDoArgs_eff x with
     | Eff_ETakeOut r => match remove_of cx r with Some w => [w] | None => [] end
     | _ => []
     end)%list
  else [].
Definition eff_rule (cx : Ctx) (ru : Rule) : list Write :=
  match ru with
  | Rule_PRun (Run_RDo x) => if on_action cx (rDoArgs_a x) then eff_do cx x else []
  | _ => []
  end.

Lemma writesOf_split : forall cx, writesOf cx = (List.flat_map (eff_rule cx) (ctx_rules cx) ++ List.flat_map (replacedPut cx) (replRecs cx))%list.
Proof.
  intros cx. unfold writesOf, hydra.core.lib.lists.concat2. f_equal.
  - rewrite bind_actionRules. apply flat_map_ext. intros ru. destruct ru as [u|u|u|u|u]; try reflexivity. destruct u as [x]. unfold eff_rule.
    unfold on_action. destruct (String.eqb (rDoArgs_a x) (actDecl_name (ctx_act cx))); [|reflexivity]. unfold eff_do.
    unfold hydra.core.lib.logic.ifElse. destruct (cndHolds cx (rDoArgs_cnd x)); [|reflexivity].
    f_equal.
    all: first [ (apply flat_map_ext; intros f; unfold give_put; destruct (fieldSet_becomes f); reflexivity)
               | (destruct (rDoArgs_eff x) as [w|p|y|r|u0]; try reflexivity;
                  unfold remove_of, hydra.core.lib.optionals.match_; destruct (keyText cx r) as [k|]; [|reflexivity]; destruct (storedFor cx r k); reflexivity) ].
Qed.

(* ------------------------------------------------------------------------------------------------ the replacements *)
Lemma replaceCell_spec : forall cs f v, replaceCell cs f v =
  if existsb (fun c => String.eqb (cell_name c) f) cs
  then List.map (fun c => if String.eqb (cell_name c) f then Build_Cell f v else c) cs
  else (cs ++ [Build_Cell f v])%list.
Proof.
  intros cs f v. unfold replaceCell. change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map (fun c => eqStr (cell_name c) f) cs))
    with (any_b (List.map (fun c => eqStr (cell_name c) f) cs)).
  rewrite any_b_map. unfold hydra.core.lib.logic.ifElse, hydra.core.lib.lists.map, hydra.core.lib.lists.concat2.
  assert (E : existsb (fun c => eqStr (cell_name c) f) cs = existsb (fun c => String.eqb (cell_name c) f) cs) by (apply existsb_congr; intros; apply eqStr_spec).
  rewrite E. destruct (existsb (fun c => String.eqb (cell_name c) f) cs); [|reflexivity].
  apply map_ext. intros c. rewrite eqStr_spec. reflexivity.
Qed.

Lemma filter_congr_in : forall {A} (f g : A -> bool) l, (forall x, In x l -> f x = g x) -> List.filter f l = List.filter g l.
Proof.
  intros A f g l. induction l as [|x l IH]; intros H; simpl; [reflexivity|].
  rewrite (H x (or_introl eq_refl)). rewrite IH; [reflexivity|]. intros y Hy. apply H. right. exact Hy.
Qed.

Definition rc (cs : list Cell) (p : string * string) : list Cell := replaceCell cs (fst p) (snd p).
Definition mkc (p : string * string) : Cell := Build_Cell (fst p) (snd p).
Definition mapc (ps : list (string * string)) (c : Cell) : Cell :=
  match List.find (fun p => String.eqb (fst p) (cell_name c)) ps with Some p => Build_Cell (cell_name c) (snd p) | None => c end.
Definition has_name (cs : list Cell) (f : string) : bool := existsb (fun c => String.eqb (cell_name c) f) cs.

Lemma existsb_map' : forall {A B} (f : B -> bool) (g : A -> B) l, existsb f (List.map g l) = existsb (fun x => f (g x)) l.
Proof. intros A B f g l. induction l as [|x l IH]; simpl; [reflexivity|]. rewrite IH. reflexivity. Qed.

Lemma has_name_replace : forall cs f t x, has_name (List.map (fun c => if String.eqb (cell_name c) f then Build_Cell f t else c) cs) x = has_name cs x.
Proof.
  intros cs f t x. unfold has_name. rewrite existsb_map'. apply existsb_congr. intros c. destruct (String.eqb (cell_name c) f) eqn:E; [|reflexivity].
  apply String.eqb_eq in E. simpl. rewrite E. reflexivity.
Qed.

Lemma fold_rc : forall ps cs, NoDup (List.map fst ps) ->
  List.fold_left rc ps cs = (List.map (mapc ps) cs ++ List.map mkc (List.filter (fun p => negb (has_name cs (fst p))) ps))%list.
Proof.
  induction ps as [|[f t] ps IH]; intros cs Hnd; simpl.
  - rewrite app_nil_r. induction cs as [|c cs IHc]; simpl; [reflexivity|]. rewrite <- IHc. reflexivity.
  - simpl in Hnd. inversion Hnd as [|? ? Hnotin Hnd']; subst. change (List.fold_left rc ps (rc cs (f, t))) with (List.fold_left rc ps (replaceCell cs f t)). rewrite replaceCell_spec. fold (has_name cs f).
    assert (Hfind : forall c, List.find (fun p => String.eqb (fst p) (cell_name c)) ps = None -> String.eqb f (cell_name c) = true -> mapc ((f, t) :: ps) c = Build_Cell f t).
    { intros c Hn He. unfold mapc. simpl. rewrite He. apply String.eqb_eq in He. rewrite <- He. reflexivity. }
    destruct (has_name cs f) eqn:Hh.
    + rewrite IH by exact Hnd'. f_equal.
      * rewrite map_map. apply map_ext_in. intros c Hc. unfold mapc at 2. simpl. destruct (String.eqb f (cell_name c)) eqn:E.
        -- apply String.eqb_eq in E. rewrite (proj2 (String.eqb_eq (cell_name c) f) (eq_sym E)). simpl.
           assert (Hn : List.find (fun p => String.eqb (fst p) f) ps = None).
           { destruct (List.find (fun p => String.eqb (fst p) f) ps) as [q|] eqn:Eq; [|reflexivity]. apply find_some in Eq. destruct Eq as [Hq Hqe]. apply String.eqb_eq in Hqe.
             exfalso. apply Hnotin. rewrite <- Hqe. apply in_map. exact Hq. }
           unfold mapc. simpl. rewrite Hn. rewrite <- E. reflexivity.
        -- assert (E' : String.eqb (cell_name c) f = false) by (rewrite String.eqb_sym; exact E). rewrite E'. reflexivity.
      * f_equal. apply filter_congr_in. intros q Hq. rewrite has_name_replace. reflexivity.
    + rewrite IH by exact Hnd'. rewrite map_app. simpl. 
      assert (Hmc : List.map (mapc ps) (List.map (fun c => c) cs) = List.map (mapc ((f, t) :: ps)) cs).
      { rewrite map_id. apply map_ext_in. intros c Hc. unfold mapc. simpl.
        assert (E : String.eqb f (cell_name c) = false).
        { destruct (String.eqb f (cell_name c)) eqn:E; [|reflexivity]. exfalso. apply String.eqb_eq in E. subst. unfold has_name in Hh. 
          assert (existsb (fun c0 => String.eqb (cell_name c0) (cell_name c)) cs = true) by (apply existsb_exists; exists c; split; [exact Hc|apply eqb_reflx_str]). congruence. }
        rewrite E. reflexivity. }
      rewrite map_id in Hmc. 
      assert (Hlast : mapc ps (Build_Cell f t) = Build_Cell f t).
      { unfold mapc. simpl. destruct (List.find (fun p => String.eqb (fst p) f) ps) as [q|] eqn:Eq; [|reflexivity]. apply find_some in Eq. destruct Eq as [Hq Hqe]. apply String.eqb_eq in Hqe.
        exfalso. apply Hnotin. rewrite <- Hqe. apply in_map. exact Hq. }
      rewrite Hlast, Hmc. rewrite <- app_assoc. simpl. f_equal. f_equal.
      destruct (negb (has_name cs f)) eqn:Hn; [|rewrite Hh in Hn; discriminate]. simpl. f_equal.
      apply filter_congr_in. intros q Hq. 
      assert (Hne : String.eqb f (fst q) = false).
      { destruct (String.eqb f (fst q)) eqn:E; [|reflexivity]. exfalso. apply String.eqb_eq in E. apply Hnotin. rewrite E. apply in_map. exact Hq. }
      assert (Hhn : has_name (cs ++ [Build_Cell f t]) (fst q) = has_name cs (fst q)).
      { unfold has_name. rewrite existsb_app. simpl. rewrite Hne. rewrite orb_false_r. reflexivity. }
      rewrite Hhn. reflexivity.
Qed.

Definition step_set (cx : Ctx) (f : FieldSet) : list Repl :=
  if fieldSet_made f then [] else
  match fieldSet_becomes f with
  | Becomes_Value v =>
      match operandText (operandOf cx v) with
      | Some t => match addressed cx (fieldSet_rec f) with Some _ => [Build_Repl (fieldSet_rec f) (fieldSet_fld f) t] | None => [] end
      | None => [] end
  | Becomes_Allocated _ => []
  end.
Definition step_rule (cx : Ctx) (ru : Rule) : list Repl :=
  match ru with
  | Rule_PRun (Run_RDo x) =>
      if on_action cx (rDoArgs_a x)
      then if cndHolds cx (rDoArgs_cnd x) then List.flat_map (step_set cx) (setsOf (rDoArgs_eff x)) else []
      else []
  | _ => []
  end.

Definition pair_set (cx : Ctx) (r : string) (f : FieldSet) : list (string * string) :=
  match fieldSet_becomes f with
  | Becomes_Value v =>
      if negb (fieldSet_made f) && String.eqb (fieldSet_rec f) r
      then match operandText (operandOf cx v) with Some t => [(fieldSet_fld f, t)] | None => [] end else []
  | Becomes_Allocated _ => []
  end.
Definition pair_rule (cx : Ctx) (r : string) (ru : Rule) : list (string * string) :=
  match ru with
  | Rule_PRun (Run_RDo x) =>
      if on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x) then List.flat_map (pair_set cx r) (setsOf (rDoArgs_eff x)) else []
  | _ => []
  end.

Lemma repl_pairs_flat : forall cx r, repl_pairs cx r = List.flat_map (pair_rule cx r) (ctx_rules cx).
Proof. intros. reflexivity. Qed.

Lemma replSteps_flat : forall cx, replSteps cx = List.flat_map (step_rule cx) (ctx_rules cx).
Proof.
  intros cx. unfold replSteps. rewrite bind_actionRules. apply flat_map_ext. intros ru.
  destruct ru as [x|x|x|x|x]; reflexivity.
Qed.

Definition step_pair (r : string) (p : Repl) : list (string * string) := if String.eqb (repl_rec p) r then [(repl_fld p, repl_value p)] else [].

Lemma step_pair_set : forall cx r f, List.flat_map (step_pair r) (step_set cx f) = match addressed cx r with Some _ => pair_set cx r f | None => [] end.
Proof.
  intros cx r f. unfold step_set, pair_set. destruct (fieldSet_made f) eqn:Em; simpl.
  - destruct (fieldSet_becomes f) as [u|v]; destruct (addressed cx r); reflexivity.
  - destruct (fieldSet_becomes f) as [u|v]; [destruct (addressed cx r); reflexivity|].
    destruct (String.eqb (fieldSet_rec f) r) eqn:E.
    + apply String.eqb_eq in E. rewrite E. destruct (operandText (operandOf cx v)) as [t|]; destruct (addressed cx r) as [s|]; simpl; try reflexivity.
      all: unfold step_pair; cbn; rewrite ?eqb_reflx_str; try reflexivity.
    + destruct (operandText (operandOf cx v)) as [t|]; destruct (addressed cx (fieldSet_rec f)) as [s|]; destruct (addressed cx r) as [s'|]; simpl; try reflexivity.
      all: unfold step_pair; cbn; rewrite ?E; try reflexivity.
Qed.

Lemma step_pair_rule : forall cx r ru, List.flat_map (step_pair r) (step_rule cx ru) = match addressed cx r with Some _ => pair_rule cx r ru | None => [] end.
Proof.
  intros cx r ru. destruct ru as [x|x|x|x|x]; try (destruct (addressed cx r); reflexivity). destruct x as [x].
  unfold step_rule, pair_rule. destruct (on_action cx (rDoArgs_a x)); [|destruct (addressed cx r); reflexivity]. simpl.
  destruct (cndHolds cx (rDoArgs_cnd x)); [|destruct (addressed cx r); reflexivity]. simpl.
  rewrite flat_map_flat. destruct (addressed cx r) as [s|] eqn:Ea.
  - apply flat_map_ext. intros f. rewrite step_pair_set, Ea. reflexivity.
  - induction (setsOf (rDoArgs_eff x)) as [|f l IH]; simpl; [reflexivity|]. rewrite step_pair_set, Ea. exact IH.
Qed.

Lemma steps_for_spec : forall cx r, List.flat_map (step_pair r) (replSteps cx) = match addressed cx r with Some _ => repl_pairs cx r | None => [] end.
Proof.
  intros cx r. rewrite replSteps_flat, flat_map_flat, repl_pairs_flat.
  transitivity (List.flat_map (fun ru => match addressed cx r with Some _ => pair_rule cx r ru | None => [] end) (ctx_rules cx)).
  { apply flat_map_ext. intros ru. apply step_pair_rule. }
  destruct (addressed cx r); [reflexivity|]. induction (ctx_rules cx); simpl; [reflexivity|exact IHl].
Qed.

Lemma fold_steps : forall r ps cs,
  List.fold_left (fun cs p => hydra.core.lib.logic.ifElse (eqStr (repl_rec p) r) (replaceCell cs (repl_fld p) (repl_value p)) cs) ps cs = List.fold_left rc (List.flat_map (step_pair r) ps) cs.
Proof.
  intros r. induction ps as [|p ps IH]; intros cs; simpl; [reflexivity|]. unfold step_pair, hydra.core.lib.logic.ifElse. rewrite eqStr_spec. destruct (String.eqb (repl_rec p) r); simpl; apply IH.
Qed.

Lemma replacedPut_spec : forall cx r, replacedPut cx r = match addressed cx r with
  | Some s => [Write_Put (Build_Stored r (List.fold_left rc (repl_pairs cx r) (stored_cells s)))]
  | None => [] end.
Proof.
  intros cx r. unfold replacedPut, hydra.core.lib.optionals.match_. destruct (addressed cx r) as [s|] eqn:Ea; [|reflexivity].
  unfold hydra.core.lib.lists.foldl, hydra.core.lib.lists.cons_. rewrite fold_steps, steps_for_spec, Ea. reflexivity.
Qed.

Lemma replRecs_fold : forall (ps : list Repl) acc x,
  In x (List.fold_left (fun acc p => hydra.core.lib.logic.ifElse (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false
                                                  (hydra.core.lib.lists.map (fun y => eqStr y (repl_rec p)) acc)) acc
                                                (hydra.core.lib.lists.concat2 acc [repl_rec p])) ps acc)
  <-> In x acc \/ In x (List.map repl_rec ps).
Proof.
  induction ps as [|p ps IH]; intros acc x; simpl.
  - tauto.
  - rewrite IH. unfold hydra.core.lib.logic.ifElse, hydra.core.lib.lists.concat2.
    change (hydra.core.lib.lists.foldl (fun a b => hydra.core.lib.logic.or a b) false (hydra.core.lib.lists.map (fun y => eqStr y (repl_rec p)) acc))
      with (any_b (List.map (fun y => eqStr y (repl_rec p)) acc)).
    rewrite any_b_map. 
    assert (E : existsb (fun y => eqStr y (repl_rec p)) acc = existsb (fun y => String.eqb y (repl_rec p)) acc) by (apply existsb_congr; intros; apply eqStr_spec).
    rewrite E. destruct (existsb (fun y => String.eqb y (repl_rec p)) acc) eqn:Ex.
    + apply existsb_exists in Ex. destruct Ex as [y [Hy Hb]]. apply String.eqb_eq in Hb. subst y.
      split.
      * intros [H|H]; [left; exact H|right; right; exact H].
      * intros [H|[H|H]]; [left; exact H|left; rewrite <- H; exact Hy|right; exact H].
    + split.
      * intros [H|H]; [|right; right; exact H]. apply in_app_or in H. destruct H as [H|[H|[]]]; [left; exact H|right; left; exact H].
      * intros [H|[H|H]]; [left; apply in_or_app; left; exact H|left; apply in_or_app; right; left; exact H|right; exact H].
Qed.

Lemma step_pair_nonempty : forall r (ps : list Repl), List.flat_map (step_pair r) ps <> [] <-> In r (List.map repl_rec ps).
Proof.
  intros r. induction ps as [|p ps IH]; simpl; [split; [intros H; exfalso; apply H; reflexivity|intros []]|].
  unfold step_pair. destruct (String.eqb (repl_rec p) r) eqn:E.
  - apply String.eqb_eq in E. split; [intros _; left; exact E|intros _; simpl; discriminate].
  - simpl. rewrite IH. split; [intros H; right; exact H|intros [H|H]; [apply String.eqb_neq in E; contradiction|exact H]].
Qed.

Lemma replRecs_in : forall cx r, In r (replRecs cx) <-> (addressed cx r <> None /\ repl_pairs cx r <> []).
Proof.
  intros cx r. unfold replRecs. unfold hydra.core.lib.lists.foldl. rewrite (replRecs_fold (replSteps cx) [] r).
  split.
  - intros [[]|H]. pose proof (proj2 (step_pair_nonempty r (replSteps cx)) H) as Hn. rewrite steps_for_spec in Hn.
    destruct (addressed cx r); [split; [discriminate|exact Hn]|exfalso; apply Hn; reflexivity].
  - intros [Ha Hp]. right. apply step_pair_nonempty. rewrite steps_for_spec. destruct (addressed cx r); [exact Hp|exfalso; apply Ha; reflexivity].
Qed.

(* a rule's effect sets at most one field, today: a give of what the host allocates, or a replace with a value, or nothing (unit `spec-first: every rule that sets a field is read
   as a list of fields set`, step 3) *)
Lemma sets_le1 : forall e, match setsOf e with [] | [_] => True | _ => False end.
Proof. intros e. unfold setsOf. destruct e as [w|p|y|r|w]; try exact I. destruct y as [v r f sr]. destruct v as [v|v], sr as [sr|sr]; exact I. Qed.

(* the two forms the check's own reading (runInfo) opens, given back from a field set on the list *)
Lemma sets_value_eff : forall e r f v, In (Build_FieldSet r f false (Becomes_Value v)) (setsOf e) -> e = Eff_ESet (Build_ESetArgs (Verb_VReplace tt) r f (Src_SVal v)).
Proof.
  intros e r f v H. destruct e as [w|p|y|r0|w]; try (destruct H). destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in H; try contradiction;
    destruct H as [H|[]]; try discriminate H; inversion H; subst; destruct vb; reflexivity.
Qed.
Lemma sets_allocated_eff : forall e r f, In (Build_FieldSet r f true (Becomes_Allocated tt)) (setsOf e) -> e = Eff_ESet (Build_ESetArgs (Verb_VGive tt) r f (Src_SHost tt)).
Proof.
  intros e r f H. destruct e as [w|p|y|r0|w]; try (destruct H). destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in H; try contradiction;
    destruct H as [H|[]]; try discriminate H; inversion H; subst; destruct vb, sr; reflexivity.
Qed.
(* what the host allocates is only ever given to the new record *)
Lemma sets_allocated_made : forall e r f m, In (Build_FieldSet r f m (Becomes_Allocated tt)) (setsOf e) -> m = true.
Proof.
  intros e r f m H. destruct e as [w|p|y|r0|w]; try (destruct H). destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in H; try contradiction;
    destruct H as [H|[]]; try discriminate H; inversion H; reflexivity.
Qed.
(* a give of a value is a set of the new record: made, with the value *)
Lemma sets_giveval_eff : forall e r f v, In (Build_FieldSet r f true (Becomes_Value v)) (setsOf e) -> e = Eff_ESet (Build_ESetArgs (Verb_VGive tt) r f (Src_SVal v)).
Proof.
  intros e r f v H. destruct e as [w|p|y|r0|w]; try (destruct H). destruct y as [vb r0 f0 sr]. destruct vb as [vb|vb], sr as [sr|sr]; simpl in H; try contradiction;
    destruct H as [H|[]]; try discriminate H; inversion H; subst; destruct vb; reflexivity.
Qed.

Definition repl_set (cx : Ctx) (a : string) (f : FieldSet) : list Write :=
  match fieldSet_becomes f with
  | Becomes_Value _ => if fieldSet_made f then [] else match put_of_replace cx (fieldSet_rec f) with Some w => if on_action cx a then [w] else [] | None => [] end
  | Becomes_Allocated _ => []
  end.
Definition repl_rule (cx : Ctx) (ru : Rule) : list Write :=
  match ru with
  | Rule_PRun (Run_RDo x) => List.flat_map (repl_set cx (rDoArgs_a x)) (setsOf (rDoArgs_eff x))
  | _ => []
  end.

Lemma named_split : forall cx, named_writes cx = List.flat_map (fun ru => (eff_rule cx ru ++ repl_rule cx ru)%list) (ctx_rules cx).
Proof.
  intros cx. unfold named_writes. apply flat_map_ext. intros ru. destruct ru as [x|x|x|x|x]; try reflexivity. destruct x as [x]. unfold eff_rule, repl_rule, eff_do.
  pose proof (sets_le1 (rDoArgs_eff x)) as H1.
  destruct (setsOf (rDoArgs_eff x)) as [|f [|g l]] eqn:Es; [| |destruct H1].
  - simpl. destruct (rDoArgs_eff x) as [w|p|y|r|u0]; simpl; destruct (on_action cx (rDoArgs_a x)); try destruct (cndHolds cx (rDoArgs_cnd x)); simpl; rewrite ?app_nil_r; reflexivity.
  - destruct (rDoArgs_eff x) as [w|p|y|r|u0]; simpl in Es; try discriminate.
    destruct f as [rr ff mm b]. simpl. destruct b as [u|v]; unfold repl_set; simpl; destruct mm; simpl; destruct (on_action cx (rDoArgs_a x)); try destruct (cndHolds cx (rDoArgs_cnd x)); simpl; rewrite ?app_nil_r; reflexivity.
Qed.

Lemma replaced_record_fold : forall cx r s, NoDup (List.map fst (repl_pairs cx r)) ->
  Build_Stored r (List.fold_left rc (repl_pairs cx r) (stored_cells s)) = replaced_record cx r s.
Proof.
  intros cx r s Hnd. rewrite fold_rc by exact Hnd. unfold replaced_record. f_equal. f_equal.
  apply map_ext. intros c. unfold mapc, replacement. destruct (List.find (fun p => String.eqb (fst p) (cell_name c)) (repl_pairs cx r)); reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ the cells of a replaced record *)
Lemma find_app : forall {A} (p : A -> bool) l1 l2, List.find p (l1 ++ l2) = match List.find p l1 with Some x => Some x | None => List.find p l2 end.
Proof. intros A p l1 l2. induction l1 as [|x l1 IH]; simpl; [reflexivity|]. destruct (p x); [reflexivity|exact IH]. Qed.

Lemma cellOf_spec : forall s f, cellOf s f = match List.find (fun c => String.eqb (cell_name c) f) (stored_cells s) with Some c => Some (cell_value c) | None => None end.
Proof.
  intros s f. unfold cellOf, hydra.core.lib.optionals.match_. rewrite lists_find. 
  rewrite (find_congr (fun c => eqStr (cell_name c) f) (fun c => String.eqb (cell_name c) f)) by (intros; apply eqStr_spec). reflexivity.
Qed.

Lemma mapc_name : forall ps c, cell_name (mapc ps c) = cell_name c.
Proof. intros ps c. unfold mapc. destruct (List.find (fun p => String.eqb (fst p) (cell_name c)) ps); reflexivity. Qed.

Lemma find_mapc_same : forall ps cs kf, List.find (fun p => String.eqb (fst p) kf) ps = None ->
  List.find (fun c => String.eqb (cell_name c) kf) (List.map (mapc ps) cs) = List.find (fun c => String.eqb (cell_name c) kf) cs.
Proof.
  intros ps cs kf Hn. induction cs as [|c cs IH]; simpl; [reflexivity|]. rewrite mapc_name. destruct (String.eqb (cell_name c) kf) eqn:E; [|exact IH].
  f_equal. unfold mapc. apply String.eqb_eq in E. rewrite E, Hn. reflexivity.
Qed.

Lemma cellOf_kept : forall ps cs extra r r' kf v, List.find (fun p => String.eqb (fst p) kf) ps = None ->
  cellOf (Build_Stored r cs) kf = Some v -> cellOf (Build_Stored r' (List.map (mapc ps) cs ++ extra)) kf = Some v.
Proof.
  intros ps cs extra r r' kf v Hn H. rewrite cellOf_spec in *. simpl in *. rewrite find_app, find_mapc_same by exact Hn.
  destruct (List.find (fun c => String.eqb (cell_name c) kf) cs) as [c|]; [exact H|discriminate].
Qed.

Lemma nodup_fst_inj : forall (ps : list (string * string)) p q, NoDup (List.map fst ps) -> In p ps -> In q ps -> fst p = fst q -> p = q.
Proof.
  induction ps as [|a ps IH]; intros p q Hnd Hp Hq E; [destruct Hp|]. simpl in Hnd. inversion Hnd as [|? ? Hn Hnd']; subst.
  destruct Hp as [<-|Hp]; destruct Hq as [<-|Hq]; [reflexivity| |  |apply IH; auto].
  - exfalso. apply Hn. rewrite E. apply in_map. exact Hq.
  - exfalso. apply Hn. rewrite <- E. apply in_map. exact Hp.
Qed.

Lemma cellOf_new : forall ps cs r f t, NoDup (List.map fst ps) -> In (f, t) ps ->
  cellOf (Build_Stored r (List.map (mapc ps) cs ++ List.map mkc (List.filter (fun p => negb (has_name cs (fst p))) ps))) f = Some t.
Proof.
  intros ps cs r f t Hnd Hin. rewrite cellOf_spec. simpl. rewrite find_app.
  destruct (List.find (fun c => String.eqb (cell_name c) f) (List.map (mapc ps) cs)) as [c|] eqn:Ef.
  - apply find_some in Ef. destruct Ef as [Hc He]. apply in_map_iff in Hc. destruct Hc as [c0 [<- Hc0]]. rewrite mapc_name in He.
    unfold mapc. destruct (List.find (fun p => String.eqb (fst p) (cell_name c0)) ps) as [q|] eqn:Eq.
    + apply find_some in Eq. destruct Eq as [Hq Hqe]. apply String.eqb_eq in Hqe. apply String.eqb_eq in He.
      assert (Hpq : (f, t) = q) by (apply (nodup_fst_inj ps); [exact Hnd|exact Hin|exact Hq|simpl; rewrite Hqe; symmetry; exact He]). rewrite <- Hpq. reflexivity.
    + exfalso. apply find_none with (x := (f, t)) in Eq; [|exact Hin]. apply String.eqb_eq in He. simpl in Eq. rewrite He in Eq. rewrite eqb_reflx_str in Eq. discriminate.
  - assert (Hnm : has_name cs f = false).
    { destruct (has_name cs f) eqn:Eh; [|reflexivity]. exfalso. unfold has_name in Eh. apply existsb_exists in Eh. destruct Eh as [c0 [Hc0 He]].
      assert (Hm : In (mapc ps c0) (List.map (mapc ps) cs)) by (apply in_map; exact Hc0).
      assert (Hfi : List.find (fun c => String.eqb (cell_name c) f) (List.map (mapc ps) cs) <> None).
      { intros Hn. apply find_none with (x := mapc ps c0) in Hn; [|exact Hm]. rewrite mapc_name in Hn. congruence. }
      congruence. }
    destruct (List.find (fun c => String.eqb (cell_name c) f) (List.map mkc (List.filter (fun p => negb (has_name cs (fst p))) ps))) as [c|] eqn:Eg.
    + apply find_some in Eg. destruct Eg as [Hc He]. apply in_map_iff in Hc. destruct Hc as [p [<- Hp]]. apply filter_In in Hp. destruct Hp as [Hp Hh].
      apply String.eqb_eq in He. simpl in He. assert (Hpq : (f, t) = p) by (apply (nodup_fst_inj ps); [exact Hnd|exact Hin|exact Hp|simpl; symmetry; exact He]).
      rewrite <- Hpq. reflexivity.
    + exfalso. assert (Hi : In (mkc (f, t)) (List.map mkc (List.filter (fun p => negb (has_name cs (fst p))) ps))).
      { apply in_map. apply filter_In. split; [exact Hin|]. simpl. rewrite Hnm. reflexivity. }
      apply find_none with (x := mkc (f, t)) in Eg; [|exact Hi]. simpl in Eg. rewrite eqb_reflx_str in Eg. discriminate.
Qed.

(* ------------------------------------------------------------------------------------------------ the premises: what the check owes *)
(* the rules of one call by their effect: the host gives a field of a record, a record is taken out *)
Definition is_give (x : RDoArgs) (r fld : string) : Prop := In (Build_FieldSet r fld true (Becomes_Allocated tt)) (setsOf (rDoArgs_eff x)).
Definition is_takeout (x : RDoArgs) (r : string) : Prop := rDoArgs_eff x = Eff_ETakeOut r.
Definition is_repl (x : RDoArgs) (r : string) : Prop := exists f v, In (Build_FieldSet r f false (Becomes_Value v)) (setsOf (rDoArgs_eff x)).
Definition names_record (cx : Ctx) (r : string) : bool :=
  existsb (fun ru => match ru with
                     | Rule_PRun (Run_RDo x) =>
                         on_action cx (rDoArgs_a x) &&
                         match rDoArgs_eff x with
                         | Eff_ETakeOut r' => String.eqb r' r
                         | Eff_ESet _ => existsb (fun f => match fieldSet_becomes f with Becomes_Value _ => negb (fieldSet_made f) && String.eqb (fieldSet_rec f) r | Becomes_Allocated _ => false end) (setsOf (rDoArgs_eff x))
                         | _ => false end
                     | _ => false end) (ctx_rules cx).
Definition nowrite_holds (cx : Ctx) (ru : Rule) : bool :=
  match ru with
  | Rule_PRun (Run_RDo x) => match rDoArgs_eff x with Eff_ENoWrite _ => on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x) | _ => false end
  | _ => false
  end.

(* What a spec the check passes owes the writes of one call (the check's points are named beside each). *)
Definition WfWrites (cx : Ctx) : Prop :=
  (* identify-twice, host-gives-nonkey: a record an action gives is declared, and the field the host gives is the one the atom identifies it by *)
  (forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true ->
     (exists d, recDecl cx r = Some d) /\ keyField cx r = Some fld) /\
  (* two-writes-one-field: the rules of one call that hold replace each field of a record the call names once. A record the call does not name (none
     stands under the key it gives) is written by no rule: the check says nothing of what rules do there, since two rules that replace it can be exclusive
     only through the record's absence. *)
  (forall r, names_one cx r = true -> NoDup (List.map fst (repl_pairs cx r))) /\
  (* replace-key: no rule replaces the field a record is identified by *)
  (forall r p, In p (repl_pairs cx r) -> keyField cx r <> Some (fst p)) /\
  (* give-and-name: an action that gives a record names no record of its kind to take out or replace *)
  (forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true -> names_record cx r = false) /\
  (* takeout-and-replace: where a rule takes out a record the call names, no rule that holds replaces a field of it *)
  (forall x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_takeout x r -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true ->
     names_one cx r = true -> repl_pairs cx r = []) /\
  (* nowrite-over-effect: where a MUST NOT write rule holds, no effect rule of the action takes effect *)
  (forall ru, In ru (ctx_rules cx) -> nowrite_holds cx ru = true ->
     (forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = false) /\
     (forall x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_takeout x r -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true -> remove_of cx r = None) /\
     (forall r, put_of_replace cx r = None)) /\
  (* replace-key, for a give of a value (credential-meanings.md, 1): no rule gives the new record a value of the field it is identified by *)
  (forall r p, In p (given_m cx r) -> keyField cx r <> Some (fst p)) /\
  (* two-writes-one-field, for a give of a value: the rules of one call that hold give each field of the new record once *)
  (forall r, NoDup (List.map fst (given_m cx r))).

Lemma wf_give : forall cx, WfWrites cx -> forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true ->
  (exists d, recDecl cx r = Some d) /\ keyField cx r = Some fld.
Proof. intros cx [H _]. exact H. Qed.
Lemma wf_distinct : forall cx, WfWrites cx -> forall r, names_one cx r = true -> NoDup (List.map fst (repl_pairs cx r)).
Proof. intros cx [_ [H _]]. exact H. Qed.
Lemma wf_distinct_a : forall cx, WfWrites cx -> forall r s, addressed cx r = Some s -> NoDup (List.map fst (repl_pairs cx r)).
Proof. intros cx Wf r s Ha. apply (wf_distinct cx Wf). unfold names_one. rewrite Ha. reflexivity. Qed.
Lemma wf_replkey : forall cx, WfWrites cx -> forall r p, In p (repl_pairs cx r) -> keyField cx r <> Some (fst p).
Proof. intros cx [_ [_ [H _]]]. exact H. Qed.
Lemma wf_giveandname : forall cx, WfWrites cx -> forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true -> names_record cx r = false.
Proof. intros cx [_ [_ [_ [H _]]]]. exact H. Qed.
Lemma wf_takeoutrepl : forall cx, WfWrites cx -> forall x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_takeout x r -> on_action cx (rDoArgs_a x) = true ->
  cndHolds cx (rDoArgs_cnd x) = true -> names_one cx r = true -> repl_pairs cx r = [].
Proof. intros cx [_ [_ [_ [_ [H _]]]]]. exact H. Qed.
Lemma wf_nowrite : forall cx, WfWrites cx -> forall ru, In ru (ctx_rules cx) -> nowrite_holds cx ru = true ->
     (forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = false) /\
     (forall x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_takeout x r -> on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true -> remove_of cx r = None) /\
     (forall r, put_of_replace cx r = None).
Proof. intros cx [_ [_ [_ [_ [_ [H _]]]]]]. exact H. Qed.
Lemma wf_givekey : forall cx, WfWrites cx -> forall r p, In p (given_m cx r) -> keyField cx r <> Some (fst p).
Proof. intros cx [_ [_ [_ [_ [_ [_ [H _]]]]]]]. exact H. Qed.
Lemma wf_givedistinct : forall cx, WfWrites cx -> forall r, NoDup (List.map fst (given_m cx r)).
Proof. intros cx [_ [_ [_ [_ [_ [_ [_ H]]]]]]]. exact H. Qed.

(* ------------------------------------------------------------------------------------------------ the record the call names *)
Lemma storedFor_some : forall cx r k s, storedFor cx r k = Some s ->
  exists kf, keyField cx r = Some kf /\ In s (ctx_store cx) /\ stored_rec s = r /\ cellOf s kf = Some k.
Proof.
  intros cx r k s H. unfold storedFor, hydra.core.lib.optionals.match_ in H. destruct (keyField cx r) as [kf|] eqn:Ekf; [|discriminate].
  exists kf. split; [reflexivity|]. rewrite lists_find in H. apply find_some in H. destruct H as [Hin H]. split; [exact Hin|].
  unfold hydra.core.lib.logic.and in H. apply andb_prop in H. destruct H as [H1 H2]. rewrite eqStr_spec in H1. apply String.eqb_eq in H1. split; [exact H1|].
  destruct (cellOf s kf) as [v|] eqn:Ec; [|discriminate]. rewrite eqStr_spec in H2. apply String.eqb_eq in H2. rewrite H2. reflexivity.
Qed.

Lemma addressed_some : forall cx r s, addressed cx r = Some s ->
  exists kf k, keyField cx r = Some kf /\ keyText cx r = Some k /\ stored_rec s = r /\ cellOf s kf = Some k.
Proof.
  intros cx r s H. unfold addressed, hydra.core.lib.optionals.match_ in H. destruct (keyText cx r) as [k|] eqn:Ek; [|discriminate].
  destruct (storedFor_some cx r k s H) as [kf [H1 [H2 [H3 H4]]]]. exists kf, k. auto.
Qed.

Lemma put_of_replace_some : forall cx r w, put_of_replace cx r = Some w <->
  exists s0, addressed cx r = Some s0 /\ repl_pairs cx r <> [] /\ w = Write_Put (replaced_record cx r s0).
Proof.
  intros cx r w. unfold put_of_replace, replaces_any. split.
  - intros H. destruct (repl_pairs cx r) as [|p ps] eqn:Ep; [discriminate|]. destruct (addressed cx r) as [s0|] eqn:Ea; [|discriminate].
    inversion H. exists s0. split; [reflexivity|]. split; [discriminate|reflexivity].
  - intros [s0 [Ha [Hp ->]]]. destruct (repl_pairs cx r) as [|p ps]; [exfalso; apply Hp; reflexivity|]. rewrite Ha. reflexivity.
Qed.

Lemma replaced_record_cells : forall cx r s, replaced_record cx r s =
  Build_Stored r (List.map (mapc (repl_pairs cx r)) (stored_cells s) ++ List.map mkc (List.filter (fun p => negb (has_name (stored_cells s) (fst p))) (repl_pairs cx r)))%list.
Proof.
  intros cx r s. unfold replaced_record. f_equal. f_equal.
  apply map_ext. intros c. unfold mapc, replacement. destruct (List.find (fun p => String.eqb (fst p) (cell_name c)) (repl_pairs cx r)); reflexivity.
Qed.

(* the key of a record put by a replacement is the key of the record the call names *)
Lemma wkey_replaced : forall cx, WfWrites cx -> forall r s0 k, addressed cx r = Some s0 -> keyText cx r = Some k ->
  wkey cx (Write_Put (replaced_record cx r s0)) = Some (r, k).
Proof.
  intros cx Wf r s0 k Ha Hk. destruct (addressed_some cx r s0 Ha) as [kf [k' [Hkf [Hk' [Hr Hc]]]]]. rewrite Hk in Hk'. inversion Hk'. subst k'.
  unfold wkey. simpl. rewrite Hkf.
  assert (Hn : List.find (fun p => String.eqb (fst p) kf) (repl_pairs cx r) = None).
  { destruct (List.find (fun p => String.eqb (fst p) kf) (repl_pairs cx r)) as [p|] eqn:E; [|reflexivity]. apply find_some in E. destruct E as [Hp He].
    apply String.eqb_eq in He. exfalso. apply (wf_replkey cx Wf r p Hp). rewrite He. exact Hkf. }
  destruct s0 as [rr cs]. simpl in Hr. subst rr.
  assert (Hc2 : cellOf (replaced_record cx r (Build_Stored r cs)) kf = Some k).
  { rewrite replaced_record_cells. simpl. eapply (cellOf_kept (repl_pairs cx r) cs _ r r kf k Hn). exact Hc. }
  rewrite Hc2. reflexivity.
Qed.

Lemma put_cell_head : forall c cs p, fst p <> cell_name c -> exists cs', put_cell (c :: cs) p = c :: cs'.
Proof.
  intros c cs p Hne. unfold put_cell. destruct (existsb (fun c0 => String.eqb (cell_name c0) (fst p)) (c :: cs)) eqn:E.
  - simpl. destruct (String.eqb (cell_name c) (fst p)) eqn:Ec; [exfalso; apply Hne; apply String.eqb_eq in Ec; symmetry; exact Ec|]. eexists. reflexivity.
  - simpl. eexists. reflexivity.
Qed.

Lemma fold_put_head : forall ps c cs, (forall p, In p ps -> fst p <> cell_name c) -> exists cs', List.fold_left put_cell ps (c :: cs) = c :: cs'.
Proof.
  induction ps as [|p ps IH]; intros c cs H; simpl; [eexists; reflexivity|].
  destruct (put_cell_head c cs p (H p (or_introl eq_refl))) as [cs1 E]. rewrite E. apply IH. intros q Hq. apply H. right. exact Hq.
Qed.

Lemma givenCells_head : forall cx r kf k d, recDecl cx r = Some d -> (forall p, In p (given_m cx r) -> fst p <> kf) -> exists rest, givenCells cx r kf k = Build_Cell kf k :: rest.
Proof.
  intros cx r kf k d H Hg. rewrite <- new_record_eq. unfold new_record_m. rewrite H. apply fold_put_head. intros p Hp. exact (Hg p Hp).
Qed.

Lemma wkey_give : forall cx, WfWrites cx -> forall x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld -> on_action cx (rDoArgs_a x) = true ->
  wkey cx (put_of_give cx r fld) = Some (r, ctx_allocated cx).
Proof.
  intros cx Wf x r fld Hin Hg Ha. destruct (wf_give cx Wf x r fld Hin Hg Ha) as [[d Hd] Hk].
  destruct (givenCells_head cx r fld (ctx_allocated cx) d Hd) as [rest Hr].
  { intros p Hp Hpf. apply (wf_givekey cx Wf r p Hp). rewrite Hpf. exact Hk. }
  unfold put_of_give, wkey. simpl. rewrite Hk. rewrite cellOf_spec. simpl. rewrite Hr. simpl. rewrite eqb_reflx_str. reflexivity.
Qed.

(* ------------------------------------------------------------------------------------------------ the cells of a new record a rule gives *)
Lemma find_map_name : forall (h : Cell -> Cell) (g : string) (cs : list Cell), (forall c, cell_name (h c) = cell_name c) ->
  List.find (fun c => String.eqb (cell_name c) g) (List.map h cs) = match List.find (fun c => String.eqb (cell_name c) g) cs with Some c => Some (h c) | None => None end.
Proof.
  intros h g cs Hh. induction cs as [|c cs IH]; simpl; [reflexivity|]. rewrite Hh. destruct (String.eqb (cell_name c) g); [reflexivity|exact IH].
Qed.

Lemma cell_put_cell : forall r cs p g, cellOf (Build_Stored r (put_cell cs p)) g = if String.eqb g (fst p) then Some (snd p) else cellOf (Build_Stored r cs) g.
Proof.
  intros r cs p g. rewrite !cellOf_spec. simpl. unfold put_cell. destruct (existsb (fun c => String.eqb (cell_name c) (fst p)) cs) eqn:Ex.
  - rewrite (find_map_name (fun c => if String.eqb (cell_name c) (fst p) then Build_Cell (fst p) (snd p) else c)).
    + destruct (String.eqb g (fst p)) eqn:Egp.
      * apply String.eqb_eq in Egp. subst g. apply existsb_exists in Ex. destruct Ex as [c [Hc He]]. destruct (List.find (fun c0 => String.eqb (cell_name c0) (fst p)) cs) as [c0|] eqn:Ef.
        -- apply find_some in Ef. destruct Ef as [_ Ef]. rewrite Ef. reflexivity.
        -- exfalso. apply find_none with (x := c) in Ef; [congruence|exact Hc].
      * destruct (List.find (fun c0 => String.eqb (cell_name c0) g) cs) as [c0|] eqn:Ef; [|reflexivity]. apply find_some in Ef. destruct Ef as [_ Ef]. apply String.eqb_eq in Ef.
        assert (E : String.eqb (cell_name c0) (fst p) = false) by (destruct (String.eqb (cell_name c0) (fst p)) eqn:E; [exfalso; apply String.eqb_eq in E; rewrite Ef in E; rewrite E in Egp; rewrite eqb_reflx_str in Egp; discriminate|reflexivity]).
        rewrite E. reflexivity.
    + intros c. destruct (String.eqb (cell_name c) (fst p)) eqn:E; [apply String.eqb_eq in E; simpl; symmetry; exact E|reflexivity].
  - rewrite find_app. destruct (String.eqb g (fst p)) eqn:Egp.
    + apply String.eqb_eq in Egp. subst g. destruct (List.find (fun c => String.eqb (cell_name c) (fst p)) cs) as [c|] eqn:Ef.
      * apply find_some in Ef. destruct Ef as [Hc Ef]. exfalso. assert (existsb (fun c0 => String.eqb (cell_name c0) (fst p)) cs = true) by (apply existsb_exists; exists c; auto). congruence.
      * simpl. rewrite eqb_reflx_str. reflexivity.
    + destruct (List.find (fun c => String.eqb (cell_name c) g) cs) as [c|] eqn:Ef; [reflexivity|]. simpl.
      assert (E : String.eqb (fst p) g = false) by (rewrite String.eqb_sym; exact Egp). rewrite E. reflexivity.
Qed.

Lemma cell_fold_put_other : forall r ps cs g, ~ In g (List.map fst ps) -> cellOf (Build_Stored r (List.fold_left put_cell ps cs)) g = cellOf (Build_Stored r cs) g.
Proof.
  intros r ps. induction ps as [|p ps IH]; intros cs g H; simpl; [reflexivity|]. rewrite IH.
  - rewrite cell_put_cell. destruct (String.eqb g (fst p)) eqn:E; [exfalso; apply H; left; apply String.eqb_eq in E; symmetry; exact E|reflexivity].
  - intros Hin. apply H. right. exact Hin.
Qed.

Lemma cell_fold_put_in : forall r ps cs f t, NoDup (List.map fst ps) -> In (f, t) ps -> cellOf (Build_Stored r (List.fold_left put_cell ps cs)) f = Some t.
Proof.
  intros r ps. induction ps as [|p ps IH]; intros cs f t Hnd Hin; [destruct Hin|]. simpl. inversion Hnd as [|? ? Hnotin Hnd']; subst. destruct Hin as [Hp|Hin].
  - subst p. simpl in *. rewrite cell_fold_put_other by exact Hnotin. rewrite cell_put_cell. simpl. rewrite eqb_reflx_str. reflexivity.
  - apply IH; assumption.
Qed.

Lemma wkey_remove : forall cx r k, wkey cx (Write_Remove (Build_Removal r k)) = Some (r, k).
Proof. reflexivity. Qed.

Lemma remove_of_some : forall cx r w, remove_of cx r = Some w -> exists k s, keyText cx r = Some k /\ storedFor cx r k = Some s /\ w = Write_Remove (Build_Removal r k).
Proof.
  intros cx r w H. unfold remove_of in H. destruct (keyText cx r) as [k|] eqn:Ek; [|discriminate]. destruct (storedFor cx r k) as [s|] eqn:Es; [|discriminate].
  inversion H. exists k, s. auto.
Qed.

(* ------------------------------------------------------------------------------------------------ the writes are keyed *)
Lemma in_eff_rule : forall cx ru w, In w (eff_rule cx ru) ->
  (exists x r fld, ru = Rule_PRun (Run_RDo x) /\ is_give x r fld /\ on_action cx (rDoArgs_a x) = true /\ cndHolds cx (rDoArgs_cnd x) = true /\ w = put_of_give cx r fld) \/
  (exists x r, ru = Rule_PRun (Run_RDo x) /\ is_takeout x r /\ on_action cx (rDoArgs_a x) = true /\ cndHolds cx (rDoArgs_cnd x) = true /\ remove_of cx r = Some w).
Proof.
  intros cx ru w H. destruct ru as [u|u|u|u|u]; try (destruct H). destruct u as [x]. unfold eff_rule in H.
  destruct (on_action cx (rDoArgs_a x)) eqn:Ha; [|destruct H]. unfold eff_do in H. destruct (cndHolds cx (rDoArgs_cnd x)) eqn:Hc; [|destruct H].
  apply in_app_or in H. destruct H as [H|H].
  - apply in_flat_map in H. destruct H as [f [Hf Hw]]. destruct f as [r fld mm b]. destruct b as [u|v]; simpl in Hw; [|destruct Hw]. destruct u. destruct Hw as [<-|[]]. rewrite (sets_allocated_made _ _ _ _ Hf) in Hf.
    left. exists x, r, fld. repeat split; auto.
  - destruct (rDoArgs_eff x) as [e|e|y|r|e] eqn:Ee; try (destruct H).
    destruct (remove_of cx r) as [v|] eqn:Er; [|destruct H]. destruct H as [<-|[]]. right. exists x, r. repeat split; auto.
Qed.

Definition rep_names (cx : Ctx) (ru : Rule) (r : string) : Prop :=
  exists x, ru = Rule_PRun (Run_RDo x) /\ on_action cx (rDoArgs_a x) = true /\ is_repl x r.

Lemma in_repl_rule : forall cx ru w, In w (repl_rule cx ru) -> exists r, rep_names cx ru r /\ put_of_replace cx r = Some w.
Proof.
  intros cx ru w H. destruct ru as [u|u|u|u|u]; try (destruct H). destruct u as [x]. unfold repl_rule in H.
  apply in_flat_map in H. destruct H as [f [Hf Hw]]. destruct f as [r fld mm b]. destruct b as [u|v]; unfold repl_set in Hw; simpl in Hw; [destruct Hw|]. destruct mm; [destruct Hw|].
  destruct (put_of_replace cx r) as [q|] eqn:Ep; [|destruct Hw]. destruct (on_action cx (rDoArgs_a x)) eqn:Ha; [|destruct Hw]. destruct Hw as [<-|[]].
  exists r. split; [|exact Ep]. exists x. split; [reflexivity|]. split; [exact Ha|]. exists fld, v. exact Hf.
Qed.

Lemma keyed_eff_rule : forall cx, WfWrites cx -> forall ru w, In ru (ctx_rules cx) -> In w (eff_rule cx ru) -> exists k, wkey cx w = Some k.
Proof.
  intros cx Wf ru w Hru H. destruct (in_eff_rule cx ru w H) as [[x [r [fld [-> [Hg [Ha [_ ->]]]]]]]|[x [r [-> [Ht [Ha [_ Hr]]]]]]].
  - eexists. apply (wkey_give cx Wf x r fld Hru Hg Ha).
  - destruct (remove_of_some cx _ _ Hr) as [k [s [_ [_ ->]]]]. exists (r, k). reflexivity.
Qed.

Lemma keyed_put_of_replace : forall cx, WfWrites cx -> forall r w, put_of_replace cx r = Some w -> exists k, wkey cx w = Some k.
Proof.
  intros cx Wf r w H. apply put_of_replace_some in H. destruct H as [s0 [Ha [_ ->]]].
  destruct (addressed_some cx r s0 Ha) as [kf [k [_ [Hk _]]]]. exists (r, k). apply (wkey_replaced cx Wf r s0 k Ha Hk).
Qed.

Lemma replacedPut_in : forall cx, WfWrites cx -> forall r w, In w (replacedPut cx r) ->
  exists s0, addressed cx r = Some s0 /\ w = Write_Put (replaced_record cx r s0).
Proof.
  intros cx Wf r w H. rewrite replacedPut_spec in H. destruct (addressed cx r) as [s0|] eqn:Ea; [|destruct H]. destruct H as [<-|[]].
  exists s0. split; [reflexivity|]. f_equal. apply replaced_record_fold. apply (wf_distinct_a cx Wf _ _ Ea).
Qed.

Lemma keyed_writesOf : forall cx, WfWrites cx -> keyed cx (writesOf cx) = true.
Proof.
  intros cx Wf. apply keyed_iff. intros w Hw. rewrite writesOf_split in Hw. apply in_app_or in Hw. destruct Hw as [Hw|Hw].
  - apply in_flat_map in Hw. destruct Hw as [ru [Hru Hw]]. apply (keyed_eff_rule cx Wf ru w Hru Hw).
  - apply in_flat_map in Hw. destruct Hw as [r [Hr Hw]]. destruct (replacedPut_in cx Wf r w Hw) as [s0 [Ha ->]].
    destruct (addressed_some cx r s0 Ha) as [kf [k [_ [Hk _]]]]. exists (r, k). apply (wkey_replaced cx Wf r s0 k Ha Hk).
Qed.

Lemma keyed_named : forall cx, WfWrites cx -> keyed cx (named_writes cx) = true.
Proof.
  intros cx Wf. apply keyed_iff. intros w Hw. rewrite named_split in Hw. apply in_flat_map in Hw. destruct Hw as [ru [Hru Hw]].
  apply in_app_or in Hw. destruct Hw as [Hw|Hw].
  - apply (keyed_eff_rule cx Wf ru w Hru Hw).
  - destruct (in_repl_rule cx ru w Hw) as [r [_ Hp]]. apply (keyed_put_of_replace cx Wf r w Hp).
Qed.

(* ------------------------------------------------------------------------------------------------ the writes the rules name, and the writes made, are the same writes *)
Lemma sets_eff_set : forall e f, In f (setsOf e) -> exists y, e = Eff_ESet y.
Proof. intros e f H. destruct e as [w|p|y|r|w]; try (destruct H). exists y. reflexivity. Qed.

Lemma rep_names_names : forall cx ru r, In ru (ctx_rules cx) -> rep_names cx ru r -> names_record cx r = true.
Proof.
  intros cx ru r Hin [x [-> [Ha [f [v He]]]]]. unfold names_record. apply existsb_exists. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|].
  rewrite Ha. destruct (sets_eff_set _ _ He) as [y Hy]. rewrite Hy in He |- *. simpl. apply existsb_exists. exists (Build_FieldSet r f false (Becomes_Value v)). split; [exact He|]. simpl. apply eqb_reflx_str.
Qed.

Lemma names_record_in : forall cx r, names_record cx r = true -> exists ru, In ru (ctx_rules cx) /\
  ((exists x, ru = Rule_PRun (Run_RDo x) /\ on_action cx (rDoArgs_a x) = true /\ is_takeout x r) \/ rep_names cx ru r).
Proof.
  intros cx r H. unfold names_record in H. apply existsb_exists in H. destruct H as [ru [Hin H]]. exists ru. split; [exact Hin|].
  destruct ru as [u|u|u|u|u]; try discriminate. destruct u as [x]. apply andb_prop in H. destruct H as [Ha H].
  destruct (rDoArgs_eff x) as [e|e|y|r0|e] eqn:Ee; try discriminate.
  - apply existsb_exists in H. destruct H as [f [Hf Hb]]. destruct f as [rr ff mm b]. destruct b as [u|v]; simpl in Hb; try discriminate. destruct mm; simpl in Hb; try discriminate.
    apply String.eqb_eq in Hb. subst rr. right. exists x. split; [reflexivity|]. split; [exact Ha|]. exists ff, v. first [exact Hf | (rewrite Ee; exact Hf)].
  - apply String.eqb_eq in H. subst r0. left. exists x. split; [reflexivity|]. split; [exact Ha|]. exact Ee.
Qed.

Lemma pairs_nonempty_rule : forall cx r, repl_pairs cx r <> [] -> exists ru, In ru (ctx_rules cx) /\ rep_names cx ru r.
Proof.
  intros cx r H. rewrite repl_pairs_flat in H. destruct (List.flat_map (pair_rule cx r) (ctx_rules cx)) eqn:E; [exfalso; apply H; reflexivity|]. clear H.
  assert (Hin : In p (List.flat_map (pair_rule cx r) (ctx_rules cx))) by (rewrite E; left; reflexivity).
  apply in_flat_map in Hin. destruct Hin as [ru [Hru Hp]]. exists ru. split; [exact Hru|].
  destruct ru as [u|u|u|u|u]; try (destruct Hp). destruct u as [x]. unfold pair_rule in Hp.
  destruct (on_action cx (rDoArgs_a x) && cndHolds cx (rDoArgs_cnd x)) eqn:E1; [|destruct Hp].
  apply andb_prop in E1. destruct E1 as [E1 _]. apply in_flat_map in Hp. destruct Hp as [f [Hf Hp]]. destruct f as [rr ff mm b]. unfold pair_set in Hp. simpl in Hp.
  destruct b as [u|v]; [destruct Hp|]. destruct mm; simpl in Hp; [destruct Hp|]. destruct (String.eqb rr r) eqn:E2; [|destruct Hp]. apply String.eqb_eq in E2. subst rr.
  exists x. split; [reflexivity|]. split; [exact E1|]. exists ff, v. exact Hf.
Qed.

Lemma put_of_replace_of_names : forall cx r s0, addressed cx r = Some s0 -> repl_pairs cx r <> [] -> put_of_replace cx r = Some (Write_Put (replaced_record cx r s0)).
Proof. intros cx r s0 Ha Hp. apply put_of_replace_some. exists s0. auto. Qed.

Lemma writes_in_named : forall cx, WfWrites cx -> forall w, In w (writesOf cx) -> In w (named_writes cx).
Proof.
  intros cx Wf w Hw. rewrite writesOf_split in Hw. rewrite named_split. apply in_app_or in Hw. destruct Hw as [Hw|Hw].
  - apply in_flat_map in Hw. destruct Hw as [ru [Hru Hw]]. apply in_flat_map. exists ru. split; [exact Hru|]. apply in_or_app. left. exact Hw.
  - apply in_flat_map in Hw. destruct Hw as [r [Hr Hw]]. destruct (replacedPut_in cx Wf r w Hw) as [s0 [Ha ->]].
    apply replRecs_in in Hr. destruct Hr as [_ Hp]. destruct (pairs_nonempty_rule cx r Hp) as [ru [Hru Hn]]. apply in_flat_map. exists ru. split; [exact Hru|].
    apply in_or_app. right. destruct Hn as [x [-> [Ha' [f [v He]]]]]. unfold repl_rule. apply in_flat_map. exists (Build_FieldSet r f false (Becomes_Value v)). split; [exact He|].
    unfold repl_set. simpl. rewrite (put_of_replace_of_names cx _ s0 Ha Hp), Ha'. left. reflexivity.
Qed.

Lemma named_in_writes : forall cx, WfWrites cx -> forall w, In w (named_writes cx) -> In w (writesOf cx).
Proof.
  intros cx Wf w Hw. rewrite named_split in Hw. rewrite writesOf_split. apply in_flat_map in Hw. destruct Hw as [ru [Hru Hw]]. apply in_app_or in Hw. destruct Hw as [Hw|Hw].
  - apply in_or_app. left. apply in_flat_map. exists ru. split; assumption.
  - destruct (in_repl_rule cx ru w Hw) as [r [Hn Hp]]. apply put_of_replace_some in Hp. destruct Hp as [s0 [Ha [Hpn ->]]].
    apply in_or_app. right. apply in_flat_map. exists r. split; [apply replRecs_in; split; [rewrite Ha; discriminate|exact Hpn]|].
    rewrite replacedPut_spec, Ha. left. f_equal. apply replaced_record_fold. apply (wf_distinct_a cx Wf _ _ Ha).
Qed.

(* what a write the rules name is, and the key it has *)
Definition kind_ok (cx : Ctx) (w : Write) : Prop :=
  (exists x r fld, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) /\ is_give x r fld /\ on_action cx (rDoArgs_a x) = true /\ cndHolds cx (rDoArgs_cnd x) = true /\
     w = put_of_give cx r fld /\ wkey cx w = Some (r, ctx_allocated cx)) \/
  (exists x r kk, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) /\ is_takeout x r /\ on_action cx (rDoArgs_a x) = true /\ cndHolds cx (rDoArgs_cnd x) = true /\
     remove_of cx r = Some w /\ w = Write_Remove (Build_Removal r kk)) \/
  (exists r s0 kk, names_record cx r = true /\ repl_pairs cx r <> [] /\ addressed cx r = Some s0 /\ w = Write_Put (replaced_record cx r s0) /\ wkey cx w = Some (r, kk)).

Lemma named_kind : forall cx, WfWrites cx -> forall w, In w (named_writes cx) -> kind_ok cx w.
Proof.
  intros cx Wf w Hw. rewrite named_split in Hw. apply in_flat_map in Hw. destruct Hw as [ru [Hru Hw]]. apply in_app_or in Hw. destruct Hw as [Hw|Hw].
  - destruct (in_eff_rule cx ru w Hw) as [[x [r [fld [-> [Hg [Ha [Hc ->]]]]]]]|[x [r [-> [Ht [Ha [Hc Hr]]]]]]].
    + left. exists x, r, fld. repeat split; auto. apply (wkey_give cx Wf x r fld Hru Hg Ha).
    + right. left. destruct (remove_of_some cx _ _ Hr) as [k [s [_ [_ ->]]]]. exists x, r, k. repeat split; auto.
  - destruct (in_repl_rule cx ru w Hw) as [r [Hn Hp]]. right. right. apply put_of_replace_some in Hp as Hp'. destruct Hp' as [s0 [Ha [Hpn ->]]].
    destruct (addressed_some cx r s0 Ha) as [kf [k [_ [Hk _]]]]. exists r, s0, k. split; [exact (rep_names_names cx ru r Hru Hn)|]. repeat split; auto.
    apply (wkey_replaced cx Wf r s0 k Ha Hk).
Qed.

Lemma some_pair_inj : forall (a b c d : string) k, Some (a, b) = Some k -> Some (c, d) = Some k -> a = c /\ b = d.
Proof. intros a b c d k H1 H2. assert (H : (a, b) = (c, d)) by congruence. inversion H. auto. Qed.

Lemma takeout_names : forall cx x r, on_action cx (rDoArgs_a x) = true -> is_takeout x r -> In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> names_record cx r = true.
Proof.
  intros cx x r Ha Ht Hin. unfold names_record. apply existsb_exists. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|]. rewrite Ha. unfold is_takeout in Ht. rewrite Ht. simpl. apply eqb_reflx_str.
Qed.

Lemma gives_clash : forall cx, WfWrites cx -> forall x1 r1 f1 x2 r2, In (Rule_PRun (Run_RDo x1)) (ctx_rules cx) -> is_give x1 r1 f1 -> on_action cx (rDoArgs_a x1) = true ->
  In (Rule_PRun (Run_RDo x2)) (ctx_rules cx) -> is_takeout x2 r2 -> on_action cx (rDoArgs_a x2) = true -> r1 = r2 -> False.
Proof.
  intros cx Wf x1 r1 f1 x2 r2 Hi1 Hg1 Ha1 Hi2 Ht2 Ha2 Hr. pose proof (wf_giveandname cx Wf x1 r1 f1 Hi1 Hg1 Ha1) as Hf.
  subst r2. rewrite (takeout_names cx x2 r1 Ha2 Ht2 Hi2) in Hf. discriminate.
Qed.

Lemma agreeing_named : forall cx, WfWrites cx -> agreeing cx (named_writes cx).
Proof.
  intros cx Wf v1 v2 k H1 H2 K1 K2. apply (named_kind cx Wf) in H1. apply (named_kind cx Wf) in H2.
  destruct H1 as [[x1 [r1 [f1 [Hi1 [Hg1 [Ha1 [Hc1 [E1 W1]]]]]]]]|[[x1 [r1 [kk1 [Hi1 [Ht1 [Ha1 [Hc1 [_ E1]]]]]]]]|[r1 [s1 [kk1 [Hn1 [Hp1 [Hs1 [E1 W1]]]]]]]]];
  destruct H2 as [[x2 [r2 [f2 [Hi2 [Hg2 [Ha2 [Hc2 [E2 W2]]]]]]]]|[[x2 [r2 [kk2 [Hi2 [Ht2 [Ha2 [Hc2 [_ E2]]]]]]]]|[r2 [s2 [kk2 [Hn2 [Hp2 [Hs2 [E2 W2]]]]]]]]].
  - (* give, give *)
    rewrite W1 in K1. rewrite W2 in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _].
    destruct (wf_give cx Wf x1 r1 f1 Hi1 Hg1 Ha1) as [_ Hk1]. destruct (wf_give cx Wf x2 r2 f2 Hi2 Hg2 Ha2) as [_ Hk2]. rewrite Hr in Hk1. rewrite Hk1 in Hk2. inversion Hk2. subst f2. subst r2.
    rewrite E1, E2. apply eqe_refl.
  - (* give, take out *)
    exfalso. rewrite W1 in K1. rewrite E2 in K2. simpl in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _]. exact (gives_clash cx Wf x1 r1 f1 x2 r2 Hi1 Hg1 Ha1 Hi2 Ht2 Ha2 Hr).
  - (* give, replace *)
    exfalso. rewrite W1 in K1. rewrite W2 in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _].
    pose proof (wf_giveandname cx Wf x1 r1 f1 Hi1 Hg1 Ha1) as Hf. rewrite Hr in Hf. congruence.
  - (* take out, give *)
    exfalso. rewrite E1 in K1. simpl in K1. rewrite W2 in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _]. exact (gives_clash cx Wf x2 r2 f2 x1 r1 Hi2 Hg2 Ha2 Hi1 Ht1 Ha1 (eq_sym Hr)).
  - (* take out, take out *)
    rewrite E1, E2. reflexivity.
  - (* take out, replace *)
    exfalso. rewrite E1 in K1. simpl in K1. rewrite W2 in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _].
    pose proof (wf_takeoutrepl cx Wf x1 r1 Hi1 Ht1 Ha1 Hc1 (ltac:(unfold names_one; rewrite Hr; rewrite Hs2; reflexivity))) as Ht. rewrite Hr in Ht. congruence.
  - (* replace, give *)
    exfalso. rewrite W1 in K1. rewrite W2 in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _].
    pose proof (wf_giveandname cx Wf x2 r2 f2 Hi2 Hg2 Ha2) as Hf. rewrite <- Hr in Hf. congruence.
  - (* replace, take out *)
    exfalso. rewrite W1 in K1. rewrite E2 in K2. simpl in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _].
    pose proof (wf_takeoutrepl cx Wf x2 r2 Hi2 Ht2 Ha2 Hc2 (ltac:(unfold names_one; rewrite <- Hr; rewrite Hs1; reflexivity))) as Ht. rewrite <- Hr in Ht. congruence.
  - (* replace, replace *)
    rewrite W1 in K1. rewrite W2 in K2. destruct (some_pair_inj _ _ _ _ _ K1 K2) as [Hr _]. subst r2. rewrite Hs1 in Hs2. inversion Hs2. subst s2. rewrite E1, E2. apply eqe_refl.
Qed.

Theorem writes_named : forall cx, WfWrites cx -> same_writes cx (writesOf cx) (named_writes cx) = true.
Proof.
  intros cx Wf. apply same_writes_cover.
  - apply keyed_writesOf, Wf.
  - apply keyed_named, Wf.
  - intros w Hw. exists w. split; [apply (writes_in_named cx Wf w Hw)|]. split; [reflexivity|apply eqe_refl].
  - intros w Hw. exists w. split; [apply (named_in_writes cx Wf w Hw)|]. split; [reflexivity|apply eqe_refl].
  - apply agreeing_named, Wf.
Qed.
Print Assumptions writes_named.

(* ------------------------------------------------------------------------------------------------ the forms, kept by the interpreter's own outcome *)
Definition interp_out (cx : Ctx) (ans : Answer) : Outcome := Outcome_Answered (Build_Answered ans (writesOf cx)).

Theorem writes_named_kept : forall cx ans, WfWrites cx -> keeps_writes_named cx (interp_out cx ans) = true.
Proof. intros cx ans Wf. unfold keeps_writes_named, interp_out. simpl. apply writes_named, Wf. Qed.

Lemma has_write_of_in : forall cx o w, keyed cx [w] = true -> In w (writes_of o) -> has_write cx o w = true.
Proof.
  intros cx o w Hk Hin. unfold has_write. apply existsb_exists. exists w. split; [exact Hin|]. apply same_writes_refl. exact Hk.
Qed.

Theorem give_kept : forall cx ans x r fld, WfWrites cx -> In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_give x r fld ->
  keeps_give cx (rDoArgs_a x) (cndHolds cx (rDoArgs_cnd x)) r fld (interp_out cx ans) = true.
Proof.
  intros cx ans x r fld Wf Hin Hg. unfold keeps_give. destruct (on_action cx (rDoArgs_a x)) eqn:Ha; [|reflexivity]. destruct (cndHolds cx (rDoArgs_cnd x)) eqn:Hc; [|reflexivity]. simpl.
  apply has_write_of_in.
  - apply keyed_iff. intros w [<-|[]]. exists (r, ctx_allocated cx). apply (wkey_give cx Wf x r fld Hin Hg Ha).
  - unfold interp_out. simpl. rewrite writesOf_split. apply in_or_app. left. apply in_flat_map. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|].
    unfold eff_rule, eff_do. rewrite Ha, Hc. apply in_or_app. left. apply in_flat_map. exists (Build_FieldSet r fld true (Becomes_Allocated tt)). split; [exact Hg|]. simpl. left. reflexivity.
Qed.

(* a give of a value: the put of the new record, which the action's give of the key makes, carries the field with the text (credential-meanings.md, 1) *)
Lemma giveval_in_given : forall cx x r f v t, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> In (Build_FieldSet r f true (Becomes_Value v)) (setsOf (rDoArgs_eff x)) ->
  on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true -> operandText (operandOf cx v) = Some t -> In (f, t) (given_m cx r).
Proof.
  intros cx x r f v t Hin Hs Ha Hc Ht. pose proof (sets_giveval_eff _ _ _ _ Hs) as He. unfold given_m. apply in_flat_map. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|].
  unfold acts_on. unfold on_action in Ha. rewrite Ha. rewrite cnd_holds_is in Hc. rewrite Hc. simpl. apply in_flat_map. exists (f, v). split.
  - unfold gives_value. rewrite He. simpl. rewrite eqb_reflx_str. left. reflexivity.
  - simpl. rewrite Ht. left. reflexivity.
Qed.

Theorem giveval_kept : forall cx ans x r f v, WfWrites cx -> In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> In (Build_FieldSet r f true (Becomes_Value v)) (setsOf (rDoArgs_eff x)) ->
  keeps_giveval cx (rDoArgs_a x) (cndHolds cx (rDoArgs_cnd x)) r f v (interp_out cx ans) = true.
Proof.
  intros cx ans x r f v Wf Hin Hs. unfold keeps_giveval. destruct (on_action cx (rDoArgs_a x)) eqn:Ha; [|reflexivity]. destruct (cndHolds cx (rDoArgs_cnd x)) eqn:Hc; [|reflexivity]. simpl.
  destruct (operandText (operandOf cx v)) as [t|] eqn:Ht; [|reflexivity]. destruct (makes_rec cx r) eqn:Em; [|reflexivity].
  unfold makes_rec in Em. apply existsb_exists in Em. destruct Em as [ru [Hru Em]]. destruct ru as [u|u|u|u|u]; try discriminate. destruct u as [x']. apply andb_prop in Em. destruct Em as [Em Hex].
  apply andb_prop in Em. destruct Em as [Ha' Hc']. apply existsb_exists in Hex. destruct Hex as [f' [Hf' Hb]]. destruct f' as [r' fld' mm b]. simpl in Hb.
  destruct b as [u|v1]; [|discriminate]. destruct mm; simpl in Hb; [|discriminate]. apply String.eqb_eq in Hb. subst r'.
  destruct u. assert (Hg : is_give x' r fld') by exact Hf'.
  destruct (wf_give cx Wf x' r fld' Hru Hg Ha') as [[d Hd] Hk].
  apply existsb_exists. exists (put_of_give cx r fld'). split.
  - unfold interp_out. simpl. rewrite writesOf_split. apply in_or_app. left. apply in_flat_map. exists (Rule_PRun (Run_RDo x')). split; [exact Hru|].
    unfold eff_rule, eff_do. rewrite Ha', Hc'. apply in_or_app. left. apply in_flat_map. exists (Build_FieldSet r fld' true (Becomes_Allocated tt)). split; [exact Hg|]. simpl. left. reflexivity.
  - unfold put_of_give. simpl. rewrite eqb_reflx_str. simpl. rewrite <- new_record_eq. unfold new_record_m. rewrite Hd.
    rewrite (cell_fold_put_in r (given_m cx r) _ f t (wf_givedistinct cx Wf r) (giveval_in_given cx x r f v t Hin Hs Ha Hc Ht)). simpl. rewrite eqb_reflx_str. reflexivity.
Qed.

Theorem takeout_kept : forall cx ans x r, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> is_takeout x r ->
  keeps_takeout cx (rDoArgs_a x) (cndHolds cx (rDoArgs_cnd x)) r (interp_out cx ans) = true.
Proof.
  intros cx ans x r Hin Ht. unfold keeps_takeout. destruct (on_action cx (rDoArgs_a x)) eqn:Ha; [|reflexivity]. destruct (cndHolds cx (rDoArgs_cnd x)) eqn:Hc; [|reflexivity]. simpl.
  unfold has_opt_write. destruct (remove_of cx r) as [w|] eqn:Er; [|reflexivity].
  apply has_write_of_in.
  - apply keyed_iff. intros v [<-|[]]. destruct (remove_of_some cx _ _ Er) as [k [s [_ [_ ->]]]]. exists (r, k). reflexivity.
  - unfold interp_out. simpl. rewrite writesOf_split. apply in_or_app. left. apply in_flat_map. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|].
    unfold eff_rule, eff_do. rewrite Ha, Hc. unfold is_takeout in Ht. rewrite Ht. rewrite Er. left. reflexivity.
Qed.

Lemma flat_map_nil_all : forall {A B} (f : A -> list B) l, (forall x, In x l -> f x = []) -> List.flat_map f l = [].
Proof. intros A B f l H. induction l as [|a l IH]; [reflexivity|]. simpl. rewrite (H a (or_introl eq_refl)). simpl. apply IH. intros x Hx. apply H. right. exact Hx. Qed.

Lemma writesOf_nil : forall cx, WfWrites cx -> forall ru, In ru (ctx_rules cx) -> nowrite_holds cx ru = true -> writesOf cx = [].
Proof.
  intros cx Wf ru Hru Hh. destruct (wf_nowrite cx Wf ru Hru Hh) as [Hg [Ht Hp]]. rewrite writesOf_split.
  assert (E1 : List.flat_map (eff_rule cx) (ctx_rules cx) = []).
  { apply flat_map_nil_all. intros ru' Hr'. destruct ru' as [u|u|u|u|u]; try reflexivity. destruct u as [x]. unfold eff_rule.
    destruct (on_action cx (rDoArgs_a x)) eqn:Ha; [|reflexivity]. unfold eff_do. destruct (cndHolds cx (rDoArgs_cnd x)) eqn:Hc; [|reflexivity].
    assert (G : List.flat_map (give_put cx) (setsOf (rDoArgs_eff x)) = []).
    { apply flat_map_nil_all. intros f Hf. destruct f as [r fld mm b]. destruct b as [u|v]; [|reflexivity]. destruct u. exfalso.
      rewrite (sets_allocated_made _ _ _ _ Hf) in Hf. pose proof (Hg x r fld Hr' Hf Ha) as H. congruence. }
    rewrite G. simpl. destruct (rDoArgs_eff x) as [e|e|y|r|e] eqn:Ee; try reflexivity.
    pose proof (Ht x r Hr' Ee Ha Hc) as H. rewrite H. reflexivity. }
  assert (E2 : replRecs cx = []).
  { destruct (replRecs cx) as [|r rs] eqn:Er; [reflexivity|]. exfalso. assert (Hin : In r (replRecs cx)) by (rewrite Er; left; reflexivity).
    apply replRecs_in in Hin. destruct Hin as [Ha Hq]. destruct (addressed cx r) as [s0|] eqn:Ea; [|apply Ha; reflexivity].
    pose proof (Hp r) as H. rewrite (put_of_replace_of_names cx r s0 Ea Hq) in H. discriminate. }
  rewrite E1, E2. reflexivity.
Qed.

Lemma keeps_nowrite_of : forall cx ans a c ru, WfWrites cx -> In ru (ctx_rules cx) -> (on_action cx a && c = true -> nowrite_holds cx ru = true) ->
  keeps_nowrite cx a c (interp_out cx ans) = true.
Proof.
  intros cx ans a c ru Wf Hru H. unfold keeps_nowrite. destruct (on_action cx a && c) eqn:E; [|reflexivity]. simpl.
  rewrite (writesOf_nil cx Wf ru Hru (H eq_refl)). reflexivity.
Qed.

Theorem nowrite_kept : forall cx ans x w, WfWrites cx -> In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> rDoArgs_eff x = Eff_ENoWrite w ->
  keeps_nowrite cx (rDoArgs_a x) (cndHolds cx (rDoArgs_cnd x)) (interp_out cx ans) = true.
Proof.
  intros cx ans x w Wf Hin Hw. apply (keeps_nowrite_of cx ans _ _ (Rule_PRun (Run_RDo x)) Wf Hin). intros H. unfold nowrite_holds. rewrite Hw. exact H.
Qed.

(* a replacement that holds is among the writes, with its field changed and the record's key untouched *)
Lemma keeps_replace_of : forall cx ans a r f v c, WfWrites cx ->
  (on_action cx a = true -> c = true -> forall t, operandText (operandOf cx v) = Some t -> In (f, t) (repl_pairs cx r)) ->
  keeps_replace cx a r f v c (interp_out cx ans) = true.
Proof.
  intros cx ans a r f v c Wf H. unfold keeps_replace. destruct (on_action cx a) eqn:Ha; [|reflexivity]. destruct c eqn:Hc; [|reflexivity]. simpl.
  destruct (operandText (operandOf cx v)) as [t|] eqn:Ho; [|reflexivity]. destruct (addressed cx r) as [s0|] eqn:Ea; [|reflexivity].
  specialize (H eq_refl eq_refl t eq_refl) as Hin.
  assert (Hp : repl_pairs cx r <> []) by (destruct (repl_pairs cx r); [destruct Hin|discriminate]).
  apply existsb_exists. exists (Write_Put (replaced_record cx r s0)). split.
  - unfold interp_out. simpl. rewrite writesOf_split. apply in_or_app. right. apply in_flat_map. exists r. split; [apply replRecs_in; split; [rewrite Ea; discriminate|exact Hp]|].
    rewrite replacedPut_spec, Ea. left. f_equal. apply replaced_record_fold. apply (wf_distinct_a cx Wf _ _ Ea).
  - destruct (addressed_some cx r s0 Ea) as [kf [k [Hkf [Hk [Hr Hcl]]]]]. simpl.
    assert (Hn : List.find (fun p => String.eqb (fst p) kf) (repl_pairs cx r) = None).
    { destruct (List.find (fun p => String.eqb (fst p) kf) (repl_pairs cx r)) as [p|] eqn:E; [|reflexivity]. apply find_some in E. destruct E as [Hp' He].
      apply String.eqb_eq in He. exfalso. apply (wf_replkey cx Wf r p Hp'). rewrite He. exact Hkf. }
    rewrite eqb_reflx_str. simpl. rewrite replaced_record_cells. simpl.
    rewrite (cellOf_new (repl_pairs cx r) (stored_cells s0) r f t (wf_distinct_a cx Wf r s0 Ea) Hin). simpl. rewrite eqb_reflx_str. simpl.
    unfold key_text_of. simpl. rewrite Hkf. 
    destruct s0 as [rr cs]. simpl in Hr. subst rr. simpl in Hcl |- *. rewrite Hkf.
    rewrite (cellOf_kept (repl_pairs cx r) cs _ r r kf k Hn Hcl). rewrite Hcl. simpl. apply eqb_reflx_str.
Qed.

Lemma replace_pair_in : forall cx x r f v t, In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> In (Build_FieldSet r f false (Becomes_Value v)) (setsOf (rDoArgs_eff x)) ->
  on_action cx (rDoArgs_a x) = true -> cndHolds cx (rDoArgs_cnd x) = true -> operandText (operandOf cx v) = Some t -> In (f, t) (repl_pairs cx r).
Proof.
  intros cx x r f v t Hin He Ha Hc Ho. rewrite repl_pairs_flat. apply in_flat_map. exists (Rule_PRun (Run_RDo x)). split; [exact Hin|].
  unfold pair_rule. rewrite Ha, Hc. simpl. apply in_flat_map. exists (Build_FieldSet r f false (Becomes_Value v)). split; [exact He|]. unfold pair_set. simpl. rewrite eqb_reflx_str, Ho. left. reflexivity.
Qed.

Theorem replace_kept : forall cx ans x r f v, WfWrites cx -> In (Rule_PRun (Run_RDo x)) (ctx_rules cx) -> In (Build_FieldSet r f false (Becomes_Value v)) (setsOf (rDoArgs_eff x)) ->
  keeps_replace cx (rDoArgs_a x) r f v (cndHolds cx (rDoArgs_cnd x)) (interp_out cx ans) = true.
Proof.
  intros cx ans x r f v Wf Hin He. apply keeps_replace_of; [exact Wf|]. intros Ha Hc t Ho. apply (replace_pair_in cx x r f v t Hin He Ha Hc Ho).
Qed.

(* ------------------------------------------------------------------------------------------------ the second theorem's half for writes *)
Lemma writes_complete : forall cx o, WfWrites cx -> answered o = true -> keeps_writes_named cx o = true -> same_writes cx (writes_of o) (writesOf cx) = true.
Proof.
  intros cx o Wf Ha Hk. unfold keeps_writes_named in Hk. rewrite Ha in Hk. eapply same_writes_trans; [exact Hk|]. apply same_writes_sym, writes_named, Wf.
Qed.

(* ------------------------------------------------------------------------------------------------ what an answer reads of the writes *)
Definition puts_of (ws : list Write) (r : string) : list Stored :=
  List.flat_map (fun w => match w with Write_Put s => if String.eqb (stored_rec s) r then [s] else [] | Write_Remove _ => [] end) ws.

Lemma leftRecord_spec : forall cx ws r, leftRecord cx ws r = match puts_of ws r with s :: _ => Some s | [] => addressed cx r end.
Proof.
  intros cx ws r. unfold leftRecord, puts_of, hydra.core.lib.optionals.match_, hydra.core.lib.lists.bind.
  assert (E : List.flat_map (fun w => match w with Write_Put s => hydra.core.lib.logic.ifElse (eqStr (stored_rec s) r) (hydra.core.lib.lists.cons_ s []) [] | Write_Remove _ => [] end) ws =
              List.flat_map (fun w => match w with Write_Put s => if String.eqb (stored_rec s) r then [s] else [] | Write_Remove _ => [] end) ws).
  { apply flat_map_ext. intros [s|s]; [|reflexivity]. unfold hydra.core.lib.logic.ifElse, hydra.core.lib.lists.cons_. rewrite eqStr_spec. reflexivity. }
  rewrite E. destruct (List.flat_map (fun w => match w with Write_Put s => if String.eqb (stored_rec s) r then [s] else [] | Write_Remove _ => [] end) ws) as [|s ss]; reflexivity.
Qed.

Lemma in_puts_of : forall ws r s, In s (puts_of ws r) <-> In (Write_Put s) ws /\ stored_rec s = r.
Proof.
  intros ws r s. unfold puts_of. rewrite in_flat_map. split.
  - intros [w [Hw H]]. destruct w as [s0|s0]; [|destruct H]. destruct (String.eqb (stored_rec s0) r) eqn:E; [|destruct H]. destruct H as [<-|[]]. apply String.eqb_eq in E. auto.
  - intros [Hw E]. exists (Write_Put s). split; [exact Hw|]. rewrite E, eqb_reflx_str. left. reflexivity.
Qed.

Lemma puts_all_equal : forall cx, WfWrites cx -> forall r s1 s2, In (Write_Put s1) (named_writes cx) -> In (Write_Put s2) (named_writes cx) -> stored_rec s1 = r -> stored_rec s2 = r -> s1 = s2.
Proof.
  intros cx Wf r s1 s2 H1 H2 R1 R2. apply (named_kind cx Wf) in H1. apply (named_kind cx Wf) in H2.
  destruct H1 as [[x1 [r1 [f1 [Hi1 [Hg1 [Ha1 [Hc1 [E1 W1]]]]]]]]|[[x1 [r1 [kk1 [Hi1 [Ht1 [Ha1 [Hc1 [_ E1]]]]]]]]|[r1 [t1 [kk1 [Hn1 [Hp1 [Hs1 [E1 W1]]]]]]]]]; [|discriminate|];
  destruct H2 as [[x2 [r2 [f2 [Hi2 [Hg2 [Ha2 [Hc2 [E2 W2]]]]]]]]|[[x2 [r2 [kk2 [Hi2 [Ht2 [Ha2 [Hc2 [_ E2]]]]]]]]|[r2 [t2 [kk2 [Hn2 [Hp2 [Hs2 [E2 W2]]]]]]]]]; try discriminate.
  - (* give, give *)
    assert (Hr : r1 = r2).
    { assert (K1 : stored_rec s1 = r1) by (unfold put_of_give in E1; inversion E1; reflexivity). assert (K2 : stored_rec s2 = r2) by (unfold put_of_give in E2; inversion E2; reflexivity). congruence. }
    destruct (wf_give cx Wf x1 r1 f1 Hi1 Hg1 Ha1) as [_ Hk1]. destruct (wf_give cx Wf x2 r2 f2 Hi2 Hg2 Ha2) as [_ Hk2]. rewrite Hr in Hk1. rewrite Hk1 in Hk2. inversion Hk2. subst f2. subst r2.
    rewrite <- E2 in E1. inversion E1. reflexivity.
  - (* give, replace *)
    exfalso. inversion E2. subst s2. simpl in R2. unfold put_of_give in E1. inversion E1. subst s1. simpl in R1. pose proof (wf_giveandname cx Wf x1 r1 f1 Hi1 Hg1 Ha1) as Hf.
    rewrite <- R2 in R1. subst r2. congruence.
  - (* replace, give *)
    exfalso. inversion E1. subst s1. simpl in R1. unfold put_of_give in E2. inversion E2. subst s2. simpl in R2. pose proof (wf_giveandname cx Wf x2 r2 f2 Hi2 Hg2 Ha2) as Hf.
    rewrite <- R1 in R2. subst r2. congruence.
  - (* replace, replace *)
    inversion E1. inversion E2. subst s1 s2. simpl in R1, R2. subst r1 r2. rewrite Hs1 in Hs2. inversion Hs2. subst. reflexivity.
Qed.

Lemma leftRecord_agree : forall cx, WfWrites cx -> forall r, leftRecord cx (writesOf cx) r = leftRecord cx (named_writes cx) r.
Proof.
  intros cx Wf r. rewrite !leftRecord_spec.
  assert (Hiff : forall s, In s (puts_of (writesOf cx) r) <-> In s (puts_of (named_writes cx) r)).
  { intros s. rewrite !in_puts_of. split; intros [H E]; split; try exact E; [apply (writes_in_named cx Wf)|apply (named_in_writes cx Wf)]; exact H. }
  destruct (puts_of (writesOf cx) r) as [|a A] eqn:EA; destruct (puts_of (named_writes cx) r) as [|b B] eqn:EB.
  - reflexivity.
  - exfalso. specialize (Hiff b). try rewrite EA in Hiff; try rewrite EB in Hiff. destruct (proj2 Hiff (or_introl eq_refl)).
  - exfalso. specialize (Hiff a). try rewrite EA in Hiff; try rewrite EB in Hiff. destruct (proj1 Hiff (or_introl eq_refl)).
  - f_equal. pose proof (Hiff a) as Ha. try rewrite EA in Ha; try rewrite EB in Ha. destruct (proj1 Ha (or_introl eq_refl)) as [H|H].
    + rewrite H. reflexivity.
    + assert (Hin : In a (puts_of (named_writes cx) r)) by (rewrite EB; right; exact H).
      assert (Hin' : In b (puts_of (named_writes cx) r)) by (rewrite EB; left; reflexivity).
      apply in_puts_of in Hin. apply in_puts_of in Hin'. destruct Hin as [H1 E1]. destruct Hin' as [H2 E2]. rewrite (puts_all_equal cx Wf r a b H1 H2 E1 E2). reflexivity.
Qed.

Lemma payAnswer_congr : forall cx ws1 ws2 arm, (forall r, leftRecord cx ws1 r = leftRecord cx ws2 r) -> payAnswer cx ws1 arm = payAnswer cx ws2 arm.
Proof.
  intros cx ws1 ws2 arm H. unfold payAnswer. destruct arm as [m|x|x|?|?|?|?|?|?|?|?|?]; simpl.
  4-12: reflexivity.
  - reflexivity.
  - rewrite (H (armFldArgs_r x)). reflexivity.
  - rewrite (H (armCallArgs_r x)). reflexivity.
Qed.

Lemma combine_self : forall (l : list string) p, In p (combine l l) -> String.eqb (fst p) (snd p) = true.
Proof.
  induction l as [|y l IH]; intros p Hp; [destruct Hp|]. destruct Hp as [<-|Hp]; [apply eqb_reflx_str|apply IH; exact Hp].
Qed.

Lemma answer_same_refl : forall a, answer_same a a = true.
Proof.
  intros [m|v|f]; unfold answer_same; [apply eqb_reflx_str|apply eqb_reflx_str|].
  rewrite eqb_reflx_str. rewrite Nat.eqb_refl. simpl. apply forallb_forall. intros p Hp. exact (combine_self _ p Hp).
Qed.

Definition interp_says (cx : Ctx) (pay : string) : option Answer :=
  match arm_of cx pay with Some arm => payAnswer cx (writesOf cx) arm | None => None end.

Theorem says_interface : forall cx pay, WfWrites cx -> opt_eqb answer_same (interp_says cx pay) (arm_says cx pay) = true.
Proof.
  intros cx pay Wf. unfold interp_says, arm_says. destruct (arm_of cx pay) as [arm|]; [|reflexivity].
  rewrite (payAnswer_congr cx (writesOf cx) (named_writes cx) arm (leftRecord_agree cx Wf)).
  destruct (payAnswer cx (named_writes cx) arm) as [a|]; [apply answer_same_refl|reflexivity].
Qed.

Print Assumptions writes_named_kept.
Print Assumptions give_kept.
Print Assumptions takeout_kept.
Print Assumptions nowrite_kept.
Print Assumptions replace_kept.
Print Assumptions writes_complete.
Print Assumptions says_interface.
