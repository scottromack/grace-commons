(* Generated from library/atoms/ordering.idd by tools/grace/rocq_statements.py --proofs: beside each
   statement of the five statement modules that no other file of the proof folder proves or shows false, the proof
   that is the same one line for every statement, by_form, which tries every form in the order Task's forms.v writes
   once and stops at the first that closes the goal (Task's proof folder). A statement Rocq refuses by_form is named
   in a comment, with Rocq's first line, as tools/grace/rocq_forms.py recorded it (ordering_form_refused.tsv). Never
   edited (unit `proof: the form's name printed for every open statement`). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.optionals hydra.core.lib.equality.
Require Import grace.ordering grace.ordering_seam grace.ordering_service.
Require Import equality host_laws refusal_form call_form invariant_form forms ordering_statements ordering_effect_statements ordering_answer_statements ordering_frame_statements ordering_invariant_statements.
Import ListNotations.

(* What equal and gt mean on strings and on whole numbers, from equality.v's statements, as the forms take them. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

Theorem operation_1_place_item_by_form : ordering_statements.operation_1_place_item. Proof. by_form. Qed.
Theorem operation_1_move_item_by_form : ordering_statements.operation_1_move_item. Proof. by_form. Qed.
Theorem operation_1_remove_item_by_form : ordering_statements.operation_1_remove_item. Proof. by_form. Qed.
Theorem operation_1_remove_item_everywhere_by_form : ordering_statements.operation_1_remove_item_everywhere. Proof. by_form. Qed.
Theorem operation_1_remove_list_sequence_by_form : ordering_statements.operation_1_remove_list_sequence. Proof. by_form. Qed.
(* operation_3: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 8 goals left, the first: inr {| moveItemOutcome_answer := entry_place e; moveItemOutcome_writes := [] |} = inl (MoveItemRejection_UnknownItem tt) *)
(* operation_4: Rocq refuses by_form. — No applicable tactic.; refusal_form alone: 10 goals left, the first: inr {| moveItemOutcome_answer := entry_place e; moveItemOutcome_writes := [] |} = inl (MoveItemRejection_InvalidPlace tt) *)
(* ordering_2: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : PlaceItemOutcome, inr {| placeItemOutcome_answer := entry_place {| entry_itemId := itemId; entry_place := math.add (length (sortBy (fun r : Entry => entry_place r) (List.filter (fun r : Entry => hydra_eq (entry_sequenceKey r) sequenceKey) (read_entries reads)))) 1; entry_sequenceKey :=  *)
(* ordering_3: Rocq refuses by_form. — No applicable tactic.; call_form alone: 14 goals left, the first: exists out : MoveItemOutcome, inr {| moveItemOutcome_answer := entry_place e; moveItemOutcome_writes := [] |} = inr out /\ exists w : Entry, In (Write_Record w) (moveItemOutcome_writes out) /\ entry_sequenceKey w = entry_sequenceKey entry /\ entry_itemId w = entry_itemId entry /\ entry_place w = des *)
(* ordering_4: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : RemoveItemOutcome, inr {| removeItemOutcome_answer := "ok"; removeItemOutcome_writes := concat2 (cons_ (Write_TakeOut e) []) (concat (zipWith (fun (r : Entry) (n : Z) => if hydra_eq (entry_place r) n then [] else cons_ (Write_Record {| entry_itemId := entry_itemId r; entry_place := n; e *)
(* operation_14: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : RemoveItemEverywhereOutcome, inr {| removeItemEverywhereOutcome_answer := "ok"; removeItemEverywhereOutcome_writes := concat2 (concat (lists.map (fun taken : Entry => cons_ (Write_TakeOut taken) []) (List.filter (fun r : Entry => hydra_eq (entry_itemId r) itemId) (read_entries reads)))) *)
(* operation_17: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : RemoveListSequenceOutcome, inr {| removeListSequenceOutcome_answer := "ok"; removeListSequenceOutcome_writes := concat2 (concat (lists.map (fun taken : Entry => cons_ (Write_TakeOut taken) []) (List.filter (fun r : Entry => hydra_eq (entry_sequenceKey r) sequenceKey) (read_entries reads *)
(* operation_2: Rocq refuses by_form. — No applicable tactic.; call_form alone: 2 goals left, the first: exists out : PlaceItemOutcome, inr {| placeItemOutcome_answer := entry_place e; placeItemOutcome_writes := [] |} = inr out /\ ((exists w : Entry, In (Write_Record w) (placeItemOutcome_writes out) /\ entry_sequenceKey w = sequenceKey /\ entry_itemId w = itemId /\ placeItemOutcome_answer out = entry_p *)
(* operation_10: Rocq refuses by_form. — No applicable tactic.; call_form alone: 14 goals left, the first: exists out : MoveItemOutcome, inr {| moveItemOutcome_answer := entry_place e; moveItemOutcome_writes := [] |} = inr out /\ ((exists w : Entry, In (Write_Record w) (moveItemOutcome_writes out) /\ entry_sequenceKey w = sequenceKey /\ entry_itemId w = itemId /\ moveItemOutcome_answer out = entry_place  *)
Theorem operation_5_by_form : ordering_answer_statements.operation_5. Proof. by_form. Qed.
Theorem operation_15_by_form : ordering_answer_statements.operation_15. Proof. by_form. Qed.
Theorem operation_18_by_form : ordering_answer_statements.operation_18. Proof. by_form. Qed.
(* operation_7: Rocq refuses by_form. — No applicable tactic.; call_form alone: 1 goal left, the first: exists out : ReadOrderOutcome, inr {| readOrderOutcome_answer := lists.map (fun t : Entry => entry_itemId t) (sortBy (fun o : Entry => entry_place o) (List.filter (fun t : Entry => hydra_eq (entry_sequenceKey t) sequenceKey) (read_entries reads))); readOrderOutcome_writes := [] |} = inr out /\ readO *)
(* operation_9: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 1 goal left, the first: placeItemOutcome_writes {| placeItemOutcome_answer := entry_place {| entry_itemId := itemId; entry_place := math.add (length (sortBy (fun r : Entry => entry_place r) (List.filter (fun r : Entry => hydra_eq (entry_sequenceKey r) sequenceKey) (read_entries reads)))) 1; entry_sequenceKey := sequenceKey *)
(* operation_12: Rocq refuses by_form. — No applicable tactic.; frame_form alone: 2 goals left, the first: moveItemOutcome_writes {| moveItemOutcome_answer := entry_place {| entry_itemId := entry_itemId e; entry_place := destination; entry_sequenceKey := entry_sequenceKey e |}; moveItemOutcome_writes := concat2 [] (concat (zipWith (fun (r : Entry) (n : Z) => if hydra_eq (entry_place r) n then [] else con *)
Theorem operation_11_by_form : ordering_frame_statements.operation_11. Proof. by_form. Qed.
Theorem operation_16_by_form : ordering_frame_statements.operation_16. Proof. by_form. Qed.
Theorem operation_19_by_form : ordering_frame_statements.operation_19. Proof. by_form. Qed.
Theorem operation_8_by_form : ordering_frame_statements.operation_8. Proof. by_form. Qed.
Theorem invariant_1_1_kept_by_place_item_by_form : ordering_invariant_statements.invariant_1_1_kept_by_place_item. Proof. by_form. Qed.
(* invariant_1_1_kept_by_move_item: Rocq refuses by_form. — stopped at 4.1 GB, over the 4 GB a Rocq job may take; kept_form alone: stopped at 4.0 GB, over the 4 GB a Rocq job may take *)
(* invariant_1_1_kept_by_remove_item: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
(* invariant_1_1_kept_by_remove_item_everywhere: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
(* invariant_1_1_kept_by_remove_list_sequence: Rocq refuses by_form. — No applicable tactic.; kept_form alone: No applicable tactic. *)
