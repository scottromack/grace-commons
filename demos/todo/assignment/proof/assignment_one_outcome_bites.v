(* Generated from library/atoms/assignment.idd by tools/grace/rocq_statements.py: the method bites. Of each
   action, each statement taken away in turn, `one_outcome` leaves a branch open (`Fail`), so no statement of the page
   is idle in assignment_one_outcome.v. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.assignment grace.assignment_seam grace.assignment_service.
Require Import assignment_statements assignment_effect_statements assignment_answer_statements assignment_frame_statements assignment_invariant_statements assignment_one_outcome.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* [History For] without operation_27: a branch stays open. *)
Goal forall (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome)), operation_28 f -> operation_30 f -> forall rt reads taskRef, assignment_ids_listed_once rt reads -> assignments_read_by_commit rt reads -> agree grace.assignment_seam.historyForOutcome_answer grace.assignment_seam.historyForOutcome_writes (f rt reads taskRef) (historyFor rt reads taskRef).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome historyFor; fail). Abort.

(* [History For] without operation_28: a branch stays open. *)
Goal forall (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome)), operation_27 f -> operation_30 f -> forall rt reads taskRef, assignment_ids_listed_once rt reads -> assignments_read_by_commit rt reads -> agree grace.assignment_seam.historyForOutcome_answer grace.assignment_seam.historyForOutcome_writes (f rt reads taskRef) (historyFor rt reads taskRef).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome historyFor; fail). Abort.

(* [History For] without operation_30: a branch stays open. *)
Goal forall (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.HistoryForOutcome)), operation_27 f -> operation_28 f -> forall rt reads taskRef, assignment_ids_listed_once rt reads -> assignments_read_by_commit rt reads -> agree grace.assignment_seam.historyForOutcome_answer grace.assignment_seam.historyForOutcome_writes (f rt reads taskRef) (historyFor rt reads taskRef).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome historyFor; fail). Abort.

(* [Read Assignment] without operation_54: a branch stays open. *)
Goal forall (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome)), operation_55 f -> operation_56 f -> forall rt reads assignmentId, agree grace.assignment_seam.readAssignmentOutcome_answer grace.assignment_seam.readAssignmentOutcome_writes (f rt reads assignmentId) (readAssignment rt reads assignmentId).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome readAssignment; fail). Abort.

(* [Read Assignment] without operation_55: a branch stays open. *)
Goal forall (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome)), operation_54 f -> operation_56 f -> forall rt reads assignmentId, agree grace.assignment_seam.readAssignmentOutcome_answer grace.assignment_seam.readAssignmentOutcome_writes (f rt reads assignmentId) (readAssignment rt reads assignmentId).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome readAssignment; fail). Abort.

(* [Read Assignment] without operation_56: a branch stays open. *)
Goal forall (f : forall (_ : grace.assignment_seam.Runtime) , forall (_ : grace.assignment_seam.Read) , forall (_ : string) , (sum) (unit) (grace.assignment_seam.ReadAssignmentOutcome)), operation_54 f -> operation_55 f -> forall rt reads assignmentId, agree grace.assignment_seam.readAssignmentOutcome_answer grace.assignment_seam.readAssignmentOutcome_writes (f rt reads assignmentId) (readAssignment rt reads assignmentId).
Proof. intros f H0 H1; hnf in H0, H1.
Fail (one_outcome readAssignment; fail). Abort.
