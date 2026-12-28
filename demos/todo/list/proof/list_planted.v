(* Planted builds for list_one_outcome.v (unit `proof: List's statements hold any build to one outcome`, step 5): each is the
   printed build changed in one way, and shown to fail a statement by name while it passes the others. Nothing here is
   proved of the printed build but through the folder's own theorems. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import grace.list grace.list_seam grace.list_service.
Require Import equality refusal_form list_refusals call_form list_effects list_statements list_effect_statements list_answer_statements list_frame_statements list_invariant_statements list_one_outcome.
Import ListNotations. Open Scope string_scope.

Definition rt0 := Build_Runtime (fun s => String.eqb s "") (fun _ => false) (fun s => s) 1024%Z.
Definition rd0 := Build_Read "now" "l1" [].
Definition rd1 := Build_Read "now" "l2" [Build_List "Old" "a1" "l1"].
Lemma cap_ok (s : string) : (Z.of_nat (String.length s) <= 1024)%Z -> (Z.of_nat (String.length s) <= runtime_stringCap rt0)%Z. Proof. exact (fun H => H). Qed.
Notation real := grace.list_service.makeList.
Notation realR := grace.list_service.renameList.
Notation realD := grace.list_service.deleteList.
Ltac cap := apply (proj1 (Z.leb_le _ _)); reflexivity.

(* ---- Invariant 1.1, kept by: the statement says nothing about the build ---- *)
Definition uniq (rs : list grace.list.List) := forall a b, In a rs -> In b rs -> list_listId a = list_listId b -> a = b.
Lemma put_uniq rs w : uniq rs -> uniq (put_lists rs w).
Proof.
  intros U a b Ha Hb E. destruct w as [r|e|k]; cbn in *.
  - destruct Ha as [<-|Ha], Hb as [<-|Hb]; [reflexivity| | |].
    + apply filter_In in Hb as [_ N]. rewrite <- E, String.eqb_refl in N. discriminate N.
    + apply filter_In in Ha as [_ N]. rewrite E, String.eqb_refl in N. discriminate N.
    + apply filter_In in Ha as [Ha _]. apply filter_In in Hb as [Hb _]. exact (U a b Ha Hb E).
  - exact (U a b Ha Hb E).
  - apply filter_In in Ha as [Ha _]. apply filter_In in Hb as [Hb _]. exact (U a b Ha Hb E).
Qed.
Lemma fold_uniq ws : forall rs, uniq rs -> uniq (fold_left put_lists ws rs). Proof. induction ws as [|w ws IH]; intros rs U; [exact U|]. cbn. apply IH, put_uniq, U. Qed.
Theorem kept_by_any_make : forall mk, invariant_1_1_kept_by_make_list mk. Proof. intros mk rt reads n a out H _. exact (fold_uniq _ _ H). Qed.
Theorem kept_by_any_rename : forall mk, invariant_1_1_kept_by_rename_list mk. Proof. intros mk rt reads n a out H _. exact (fold_uniq _ _ H). Qed.
Theorem kept_by_any_delete : forall mk, invariant_1_1_kept_by_delete_list mk. Proof. intros mk rt reads n out H _. exact (fold_uniq _ _ H). Qed.
Print Assumptions kept_by_any_make.
Print Assumptions kept_by_any_rename.
Print Assumptions kept_by_any_delete.

(* ---- the printed build keeps the frame hypotheses of list_one_outcome.v (they are typed there, so proved here of it) ---- *)
Ltac frame_unfold E := cbv beta in E;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.optionals.match_,
    hydra.core.lib.strings.length, hydra.core.lib.equality.equal in E; cbv beta zeta iota in E.
Ltac frame_split E := repeat (match type of E with
  | context [if ?b then _ else _] => destruct b
  | context [match ?o with Some _ => _ | None => _ end] => destruct o
  end); try discriminate E.
Theorem real_frame_make : frame_make real.
Proof. intros rt reads n a out E w I. unfold grace.list_service.makeList in E. frame_unfold E. frame_split E. injection E as <-. cbn in I. destruct I as [<-|[]]. eexists. reflexivity. Qed.
Theorem real_frame_rename : frame_rename realR.
Proof. intros rt reads i n out E w I. unfold grace.list_service.renameList in E. frame_unfold E. frame_split E; injection E as <-; cbn in I; try contradiction; destruct I as [<-|[]]; eexists; reflexivity. Qed.
Theorem real_frame_delete : frame_delete realD.
Proof. intros rt reads i out E w I. unfold grace.list_service.deleteList in E. frame_unfold E.
  repeat (match type of E with
  | context [if ?b then _ else _] => destruct b
  | context [match ?o with Some _ => _ | None => _ end] => destruct o eqn:F
  end); try discriminate E; injection E as <-; cbn in I; try contradiction; destruct I as [<-|[]].
  apply find_some in F. destruct F as [_ F]. cbv beta in F. f_equal. exact (proj1 (equal_means _ _) F). Qed.
Print Assumptions real_frame_make. Print Assumptions real_frame_rename. Print Assumptions real_frame_delete.

(* ---- wrongMake: every new list saved under the wrong name and the wrong author ---- *)
Definition spoil (w : Write) : Write := match w with Write_Record r => Write_Record (Build_List "WRONG" "NOBODY" (list_listId r)) | x => x end.
Definition wrongMake rt reads n a : sum MakeListRejection MakeListOutcome := match makeList rt reads n a with
  | inr o => inr (Build_MakeListOutcome (makeListOutcome_answer o) (map spoil (makeListOutcome_writes o))) | inl e => inl e end.
Lemma in_spoil w ws : In (Write_Record w) (map spoil ws) -> exists w0, In (Write_Record w0) ws /\ list_listId w = list_listId w0.
Proof. intros H. apply in_map_iff in H. destruct H as (x & E & I). destruct x as [r|e|k]; cbn in E; try discriminate E. injection E as <-. exists r. split; [exact I|reflexivity]. Qed.
Lemma spoil_in w ws : In (Write_Record w) ws -> exists w1, In (Write_Record w1) (map spoil ws).
Proof. intros H. eexists. apply in_map_iff. exists (Write_Record w). split; [reflexivity|exact H]. Qed.
Theorem wrongMake_input_3 : execution_contract_input_3_make_list real -> execution_contract_input_3_make_list wrongMake.
Proof. unfold execution_contract_input_3_make_list. intros H. intros. unfold wrongMake. rewrite H by assumption. reflexivity. Qed.
Theorem wrongMake_operation_2 : operation_2_make_list real -> operation_2_make_list wrongMake.
Proof. unfold operation_2_make_list. intros H. intros. unfold wrongMake. rewrite H by assumption. reflexivity. Qed.
Theorem wrongMake_operation_3 : operation_3 real -> operation_3 wrongMake.
Proof. unfold operation_3. intros H. intros. unfold wrongMake. rewrite H by assumption. reflexivity. Qed.
Theorem wrongMake_list_1 : list_1 real -> list_1 wrongMake.
Proof. unfold list_1. intros H rt reads n a. intros. destruct (H rt reads n a) as (o & E & (w & I) & A); try assumption. unfold wrongMake. rewrite E. eexists. split; [reflexivity|]. cbn. split.
  - exact (spoil_in w _ I).
  - intros w1 I1. destruct (in_spoil _ _ I1) as (w0 & I0 & ->). exact (A w0 I0). Qed.
Theorem wrongMake_operation_4 : operation_4 real -> operation_4 wrongMake.
Proof. unfold operation_4. intros H rt reads n a. intros. destruct (H rt reads n a) as (o & E & (w & I) & A); try assumption. unfold wrongMake. rewrite E. eexists. split; [reflexivity|]. cbn. split.
  - exact (spoil_in w _ I).
  - intros w1 I1. destruct (in_spoil _ _ I1) as (w0 & I0 & ->). exact (A w0 I0). Qed.
Theorem wrongMake_identity_3 : identity_3 real -> identity_3 wrongMake.
Proof. unfold identity_3. intros H rt reads n a n' a'. specialize (H rt reads n a n' a'). unfold wrongMake. destruct (real rt reads n a) as [e|o]; [exact I|]. destruct (real rt reads n' a') as [e|o']; [exact I|]. cbn.
  intros w w' I1 I2. destruct w as [r|?|?], w' as [r'|?|?]; try exact I. destruct (in_spoil _ _ I1) as (x & J1 & ->). destruct (in_spoil _ _ I2) as (y & J2 & ->). exact (H _ _ J1 J2). Qed.
Theorem wrongMake_frame : frame_make real -> frame_make wrongMake.
Proof. unfold frame_make. intros H rt reads n a out E w I. unfold wrongMake in E. destruct (real rt reads n a) as [e|o] eqn:R; [discriminate E|]. injection E as <-. cbn in I.
  apply in_map_iff in I. destruct I as (x & <- & Ix). destruct (H rt reads n a o R x Ix) as (r & ->). eexists. reflexivity. Qed.
(* what it fails, by name: a make of Groceries by a1 saves a list named WRONG *)
Theorem wrongMake_fails_input_4 : ~ execution_contract_input_4_make_list wrongMake.
Proof.
  intros H. destruct (list_1_holds rt0 rd0 "Groceries" "a1" eq_refl eq_refl eq_refl ltac:(cap) eq_refl ltac:(cap)) as (o & E & (w & I) & _).
  destruct (H rt0 rd0 "Groceries" "a1" eq_refl eq_refl eq_refl ltac:(cap) eq_refl ltac:(cap)) as (out & E2 & Hn & _).
  unfold wrongMake in E2. rewrite E in E2. injection E2 as <-.
  specialize (Hn (Build_List "WRONG" "NOBODY" (list_listId w))). cbn in Hn. specialize (Hn ltac:(apply in_map_iff; exists (Write_Record w); split; [reflexivity|exact I])).
  discriminate Hn.
Qed.

(* ---- renameTakesOut: renaming a list also takes a second list ("other") out ---- *)
Definition tkw (ws : list Write) : list Write := match ws with nil => nil | _ => ws ++ [Write_TakeOut "other"] end.
Definition renameTakesOut rt reads i n : sum RenameListRejection RenameListOutcome := match renameList rt reads i n with
  | inr o => inr (Build_RenameListOutcome (renameListOutcome_answer o) (tkw (renameListOutcome_writes o))) | inl e => inl e end.
Lemma in_tkw r ws : In (Write_Record r) (tkw ws) <-> In (Write_Record r) ws.
Proof.
  destruct ws as [|x ws]; [split; intros H; exact H|]. unfold tkw. rewrite in_app_iff. split.
  - intros [H|[H|[]]]; [exact H|discriminate H].
  - intros H. left. exact H.
Qed.
Lemma tkw_nil ws : tkw ws = nil -> ws = nil. Proof. destruct ws; [reflexivity|discriminate]. Qed.
Theorem renameTakesOut_input_3 : execution_contract_input_3_rename_list realR -> execution_contract_input_3_rename_list renameTakesOut.
Proof. unfold execution_contract_input_3_rename_list. intros H. intros. unfold renameTakesOut. rewrite H by assumption. reflexivity. Qed.
Theorem renameTakesOut_operation_1 : operation_1_rename_list realR -> operation_1_rename_list renameTakesOut.
Proof. unfold operation_1_rename_list. intros H. intros. unfold renameTakesOut. rewrite H by assumption. reflexivity. Qed.
Theorem renameTakesOut_operation_2 : operation_2_rename_list realR -> operation_2_rename_list renameTakesOut.
Proof. unfold operation_2_rename_list. intros H. intros. unfold renameTakesOut. rewrite H by assumption. reflexivity. Qed.
Theorem renameTakesOut_operation_5 : operation_5 realR -> operation_5 renameTakesOut.
Proof. unfold operation_5. intros H. intros. unfold renameTakesOut. rewrite H by assumption. reflexivity. Qed.
Theorem renameTakesOut_operation_6 : operation_6 realR -> operation_6 renameTakesOut.
Proof. unfold operation_6. intros H rt reads i n b a l. intros. destruct (H rt reads i n b a l) as (o & E & A); try assumption. unfold renameTakesOut. rewrite E. eexists. split; [reflexivity|exact A]. Qed.
Theorem renameTakesOut_list_4 : list_4 realR -> list_4 renameTakesOut.
Proof. unfold list_4. intros H rt reads i n b a l. intros. destruct (H rt reads i n b a l) as (o & E & (w & I) & A); try assumption. unfold renameTakesOut. rewrite E. eexists. split; [reflexivity|]. cbn. split.
  - exists w. apply in_tkw. exact I.
  - intros w1 I1. apply (proj1 (in_tkw _ _)) in I1. exact (A w1 I1). Qed.
Theorem renameTakesOut_input_4 : execution_contract_input_4_rename_list realR -> execution_contract_input_4_rename_list renameTakesOut.
Proof. unfold execution_contract_input_4_rename_list. intros H rt reads i n b a l. intros. destruct (H rt reads i n b a l) as (o & E & A1 & A2); try assumption. unfold renameTakesOut. rewrite E. eexists. split; [reflexivity|]. cbn. split.
  - intros w1 I1. apply (proj1 (in_tkw _ _)) in I1. exact (A1 w1 I1).
  - intros w1 I1. apply (proj1 (in_tkw _ _)) in I1. exact (A2 w1 I1). Qed.
Theorem renameTakesOut_operation_7 : operation_7 realR -> operation_7 renameTakesOut.
Proof. unfold operation_7. intros H rt reads i n b a l. intros. specialize (H rt reads i n b a l). unfold renameTakesOut. destruct (realR rt reads i n) as [e|o]; [exact I|]. cbn. rewrite (H ltac:(assumption) ltac:(assumption) ltac:(assumption) ltac:(assumption)). reflexivity. Qed.
Theorem renameTakesOut_inv_2_1 : invariant_2_1_rename realR -> invariant_2_1_rename renameTakesOut.
Proof. unfold invariant_2_1_rename. intros H rt reads i n b l a out Hs Hb Hl E r I. unfold renameTakesOut in E. destruct (realR rt reads i n) as [e|o] eqn:R; [discriminate E|]. injection E as <-. cbn in I. apply (proj1 (in_tkw _ _)) in I. exact (H rt reads i n b l a o Hs Hb Hl R r I). Qed.
(* what it fails, by name: the frame rule (typed in list_one_outcome.v: the printed rules say nothing of a take out in a rename that changes the name),
   and it is another outcome than the printed build's on the same call *)
Lemma in_tkw_out ws : ws <> nil -> In (Write_TakeOut "other") (tkw ws).
Proof. destruct ws as [|x ws]; [intros H; exfalso; exact (H eq_refl)|intros _]. unfold tkw. rewrite in_app_iff. right. left. reflexivity. Qed.
Definition call_l := Build_List "Old" "a1" "l1".
Lemma call_ok : exists o, realR rt0 rd1 "l1" "New" = inr o /\ (exists w, In (Write_Record w) (renameListOutcome_writes o)).
Proof.
  destruct (list_4_holds rt0 rd1 "l1" "New" [] [] call_l eq_refl eq_refl ltac:(cap) eq_refl eq_refl ltac:(cap) eq_refl (Forall_nil _) eq_refl ltac:(discriminate)) as (o & E & W & _). exists o. split; [exact E|exact W].
Qed.
Theorem renameTakesOut_fails_frame : ~ frame_rename renameTakesOut.
Proof.
  intros H. destruct call_ok as (o & E & (w & I)). assert (E2 : renameTakesOut rt0 rd1 "l1" "New" = inr (Build_RenameListOutcome (renameListOutcome_answer o) (tkw (renameListOutcome_writes o)))) by (unfold renameTakesOut; rewrite E; reflexivity).
  destruct (H _ _ _ _ _ E2 (Write_TakeOut "other") (in_tkw_out _ ltac:(intros N; rewrite N in I; exact I))) as (r & Er). discriminate Er.
Qed.
Theorem renameTakesOut_is_another_outcome : ~ same_rename (realR rt0 rd1 "l1" "New") (renameTakesOut rt0 rd1 "l1" "New").
Proof.
  destruct call_ok as (o & E & (w & I)). unfold renameTakesOut. rewrite E. cbn. intros [_ H]. specialize (H (Write_TakeOut "other")). destruct H as [_ H].
  destruct (real_frame_rename rt0 rd1 "l1" "New" o E (Write_TakeOut "other") (H (in_tkw_out _ ltac:(intros N; rewrite N in I; exact I)))) as (r & Er). discriminate Er.
Qed.
Print Assumptions wrongMake_fails_input_4.
Print Assumptions renameTakesOut_fails_frame.
Print Assumptions renameTakesOut_is_another_outcome.

(* ---- badAuthorRename: renaming a list writes it back under another author ---- *)
Definition reauth (w : Write) : Write := match w with Write_Record r => Write_Record (Build_List (list_name r) "NOBODY" (list_listId r)) | x => x end.
Definition badAuthorRename rt reads i n : sum RenameListRejection RenameListOutcome := match renameList rt reads i n with
  | inr o => inr (Build_RenameListOutcome (renameListOutcome_answer o) (map reauth (renameListOutcome_writes o))) | inl e => inl e end.
Lemma in_reauth w ws : In (Write_Record w) (map reauth ws) -> exists w0, In (Write_Record w0) ws /\ list_name w = list_name w0 /\ list_listId w = list_listId w0.
Proof. intros H. apply in_map_iff in H. destruct H as (x & E & I). destruct x as [r|e|k]; cbn in E; try discriminate E. injection E as <-. exists r. split; [exact I|split; reflexivity]. Qed.
Theorem badAuthor_input_3 : execution_contract_input_3_rename_list realR -> execution_contract_input_3_rename_list badAuthorRename.
Proof. unfold execution_contract_input_3_rename_list. intros H. intros. unfold badAuthorRename. rewrite H by assumption. reflexivity. Qed.
Theorem badAuthor_operation_1 : operation_1_rename_list realR -> operation_1_rename_list badAuthorRename.
Proof. unfold operation_1_rename_list. intros H. intros. unfold badAuthorRename. rewrite H by assumption. reflexivity. Qed.
Theorem badAuthor_operation_2 : operation_2_rename_list realR -> operation_2_rename_list badAuthorRename.
Proof. unfold operation_2_rename_list. intros H. intros. unfold badAuthorRename. rewrite H by assumption. reflexivity. Qed.
Theorem badAuthor_operation_5 : operation_5 realR -> operation_5 badAuthorRename.
Proof. unfold operation_5. intros H. intros. unfold badAuthorRename. rewrite H by assumption. reflexivity. Qed.
Theorem badAuthor_operation_6 : operation_6 realR -> operation_6 badAuthorRename.
Proof. unfold operation_6. intros H rt reads i n b a l. intros. destruct (H rt reads i n b a l) as (o & E & A); try assumption. unfold badAuthorRename. rewrite E. eexists. split; [reflexivity|exact A]. Qed.
Theorem badAuthor_list_4 : list_4 realR -> list_4 badAuthorRename.
Proof. unfold list_4. intros H rt reads i n b a l. intros. destruct (H rt reads i n b a l) as (o & E & (w & I) & A); try assumption. unfold badAuthorRename. rewrite E. eexists. split; [reflexivity|]. cbn. split.
  - exists (Build_List (list_name w) "NOBODY" (list_listId w)). apply in_map_iff. exists (Write_Record w). split; [reflexivity|exact I].
  - intros w1 I1. destruct (in_reauth _ _ I1) as (w0 & I0 & -> & _). exact (A w0 I0). Qed.
Theorem badAuthor_input_4 : execution_contract_input_4_rename_list realR -> execution_contract_input_4_rename_list badAuthorRename.
Proof. unfold execution_contract_input_4_rename_list. intros H rt reads i n b a l. intros. destruct (H rt reads i n b a l) as (o & E & A1 & A2); try assumption. unfold badAuthorRename. rewrite E. eexists. split; [reflexivity|]. cbn. split.
  - intros w1 I1. destruct (in_reauth _ _ I1) as (w0 & I0 & _ & ->). exact (A1 w0 I0).
  - intros w1 I1. destruct (in_reauth _ _ I1) as (w0 & I0 & -> & _). exact (A2 w0 I0). Qed.
Theorem badAuthor_operation_7 : operation_7 realR -> operation_7 badAuthorRename.
Proof. unfold operation_7. intros H rt reads i n b a l. intros. specialize (H rt reads i n b a l). unfold badAuthorRename. destruct (realR rt reads i n) as [e|o]; [exact I|]. cbn. rewrite (H ltac:(assumption) ltac:(assumption) ltac:(assumption) ltac:(assumption)). reflexivity. Qed.
Theorem badAuthor_frame : frame_rename realR -> frame_rename badAuthorRename.
Proof. unfold frame_rename. intros H rt reads i n out E w I. unfold badAuthorRename in E. destruct (realR rt reads i n) as [e|o] eqn:R; [discriminate E|]. injection E as <-. cbn in I.
  apply in_map_iff in I. destruct I as (x & <- & Ix). destruct (H rt reads i n o R x Ix) as (r & ->). eexists. reflexivity. Qed.
(* what it fails: Invariant 2.1 (typed in list_one_outcome.v, since no printed statement states it): the call's list is left under another author.
   Every printed statement and the frame rule hold of it, and it is another outcome than the printed build's on the same call. *)
Theorem badAuthor_fails_invariant_2_1 : ~ invariant_2_1_rename badAuthorRename.
Proof.
  intros H. destruct call_ok as (o & E & (w & I)).
  assert (E2 : badAuthorRename rt0 rd1 "l1" "New" = inr (Build_RenameListOutcome (renameListOutcome_answer o) (map reauth (renameListOutcome_writes o)))) by (unfold badAuthorRename; rewrite E; reflexivity).
  specialize (H rt0 rd1 "l1" "New" [] call_l [] _ eq_refl (Forall_nil _) eq_refl E2 (Build_List (list_name w) "NOBODY" (list_listId w))
    (proj2 (in_map_iff _ _ _) (ex_intro _ (Write_Record w) (conj eq_refl I)))). discriminate H.
Qed.
Print Assumptions badAuthor_fails_invariant_2_1.
