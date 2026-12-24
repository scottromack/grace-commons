(* Generated from library/atoms/favorite.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (favorite_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.favorite grace.favorite_seam grace.favorite_service.
Require Import equality host_laws refusal_form call_form invariant_form forms favorite_statements favorite_effect_statements favorite_answer_statements favorite_frame_statements favorite_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_1_mark_by_form : favorite_statements.operation_1_mark. Proof. by_form. Qed.
Theorem operation_1_unmark_by_form : favorite_statements.operation_1_unmark. Proof. by_form. Qed.
Theorem operation_2_mark_by_form : favorite_statements.operation_2_mark. Proof. by_form. Qed.
Theorem operation_2_unmark_by_form : favorite_statements.operation_2_unmark. Proof. by_form. Qed.
Theorem operation_20_mark_by_form : favorite_statements.operation_20_mark. Proof. by_form. Qed.
Theorem operation_20_unmark_by_form : favorite_statements.operation_20_unmark. Proof. by_form. Qed.
Theorem operation_21_mark_by_form : favorite_statements.operation_21_mark. Proof. by_form. Qed.
Theorem operation_21_unmark_by_form : favorite_statements.operation_21_unmark. Proof. by_form. Qed.
Theorem operation_3_by_form : favorite_effect_statements.operation_3. Proof. by_form. Qed.
Theorem operation_4_by_form : favorite_effect_statements.operation_4. Proof. by_form. Qed.
Theorem operation_5_by_form : favorite_effect_statements.operation_5. Proof. by_form. Qed.
(* operation_6: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : MarkOutcome, inr {| markOutcome_answer := "ok"; markOutcome_writes := [] |} = inr out /\ (exists w : Favorite, In (Write_Record w) (markOutcome_writes out)) /\ (forall w : Favorite, In (Write_Record w) (markOutcome_writes out) -> favorite_status w = FavoriteState_Marked tt) *)
(* operation_9: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : UnmarkOutcome, inr {| unmarkOutcome_answer := "ok"; unmarkOutcome_writes := [] |} = inr out /\ (exists w : Favorite, In (Write_Record w) (unmarkOutcome_writes out)) /\ (forall w : Favorite, In (Write_Record w) (unmarkOutcome_writes out) -> favorite_status w = FavoriteState_Unmarked tt) *)
Theorem operation_8_by_form : favorite_answer_statements.operation_8. Proof. by_form. Qed.
Theorem operation_12_by_form : favorite_answer_statements.operation_12. Proof. by_form. Qed.
(* operation_13: Rocq refuses by_form. — No applicable tactic.; call_form alone: 8 goals left, the first: exists out : LookUpOutcome, inr {| lookUpOutcome_answer := "unmarked"; lookUpOutcome_writes := [] |} = inr out /\ (lookUpOutcome_answer out = "marked"%string \/ lookUpOutcome_answer out = "unmarked"%string) *)
(* operation_14: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : LookUpOutcome, inr {| lookUpOutcome_answer := "marked"; lookUpOutcome_writes := [] |} = inr out /\ (lookUpOutcome_answer out = "marked"%string -> exists o : Favorite, In o (read_favorites reads) /\ favorite_personReference o = personReference /\ favorite_itemReference o = itemReference  *)
Theorem operation_22_by_form : favorite_answer_statements.operation_22. Proof. by_form. Qed.
Theorem operation_23_by_form : favorite_answer_statements.operation_23. Proof. by_form. Qed.
(* operation_26: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : LookUpOutcome, inr {| lookUpOutcome_answer := "unmarked"; lookUpOutcome_writes := [] |} = inr out /\ lookUpOutcome_answer out = "marked"%string *)
(* operation_16: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ListOutcome, inr {| listOutcome_answer := lists.map (fun t : Favorite => {| listFavorites_itemReference := favorite_itemReference t; listFavorites_firstMarkedInstant := favorite_firstMarkedInstant t |}) (sortBy (fun o : Favorite => runtime_instantKey rt (favorite_firstMarkedInstant o))  *)
(* operation_17: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ListOutcome, inr {| listOutcome_answer := lists.map (fun t : Favorite => {| listFavorites_itemReference := favorite_itemReference t; listFavorites_firstMarkedInstant := favorite_firstMarkedInstant t |}) (sortBy (fun o : Favorite => runtime_instantKey rt (favorite_firstMarkedInstant o))  *)
(* operation_18: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ListOutcome, inr {| listOutcome_answer := lists.map (fun t : Favorite => {| listFavorites_itemReference := favorite_itemReference t; listFavorites_firstMarkedInstant := favorite_firstMarkedInstant t |}) (sortBy (fun o : Favorite => runtime_instantKey rt (favorite_firstMarkedInstant o))  *)
Theorem operation_24_by_form : favorite_answer_statements.operation_24. Proof. by_form. Qed.
(* operation_25: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ListOutcome, inr {| listOutcome_answer := lists.map (fun t : Favorite => {| listFavorites_itemReference := favorite_itemReference t; listFavorites_firstMarkedInstant := favorite_firstMarkedInstant t |}) (sortBy (fun o : Favorite => runtime_instantKey rt (favorite_firstMarkedInstant o))  *)
(* operation_7: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 2 goals left, the first: markOutcome_writes {| markOutcome_answer := "ok"; markOutcome_writes := cons_ (Write_Record {| favorite_personReference := favorite_personReference f; favorite_itemReference := favorite_itemReference f; favorite_firstMarkedInstant := favorite_firstMarkedInstant f; favorite_status := FavoriteState_Ma *)
(* operation_10: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 1 goal left, the first: unmarkOutcome_writes {| unmarkOutcome_answer := "ok"; unmarkOutcome_writes := cons_ (Write_Record {| favorite_personReference := favorite_personReference f; favorite_itemReference := favorite_itemReference f; favorite_firstMarkedInstant := favorite_firstMarkedInstant f; favorite_status := FavoriteSt *)
Theorem operation_11_by_form : favorite_frame_statements.operation_11. Proof. by_form. Qed.
Theorem operation_15_by_form : favorite_frame_statements.operation_15. Proof. by_form. Qed.
Theorem operation_19_by_form : favorite_frame_statements.operation_19. Proof. by_form. Qed.
(* operation_27: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 1 goal left, the first: forall a : ListFavorites, In a (listOutcome_answer {| listOutcome_answer := lists.map (fun t : Favorite => {| listFavorites_itemReference := favorite_itemReference t; listFavorites_firstMarkedInstant := favorite_firstMarkedInstant t |}) (sortBy (fun o : Favorite => runtime_instantKey rt (favorite_fi *)
(* operation_28: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 1 goal left, the first: forall a : ListFavorites, In a (listOutcome_answer {| listOutcome_answer := lists.map (fun t : Favorite => {| listFavorites_itemReference := favorite_itemReference t; listFavorites_firstMarkedInstant := favorite_firstMarkedInstant t |}) (sortBy (fun o : Favorite => runtime_instantKey rt (favorite_fi *)
(* invariant_1_1_kept_by_mark: Rocq refuses by_form. — no answer in 300 s (the run was stopped); kept_form alone: no answer in 300 s *)
(* invariant_1_1_kept_by_unmark: Rocq refuses by_form. — no answer in 300 s (the run was stopped); kept_form alone: no answer in 300 s *)
