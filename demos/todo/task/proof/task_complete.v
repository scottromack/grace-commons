(* Task's [Complete] on a task that is not in [Pending] answers the refusal
   [Not Pending] and changes no task (the first check-off wins).
   The first proof's statement was written by hand against the function Hydra's Coq coder printed
   (printed/grace/task_service.v). Operation 16's statement is now generated from its rule's tree
   (task_statements.v); below, the first proof's script proves it, and a lemma shows the two statements say the
   same thing. It rests on task_equality.v and on Hydra's library. A refusal is the left side of the answer,
   which carries no write, so no task changes. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import hydra.lib.base.
Require Import hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality task_statements.

(* The statement as the first proof wrote it by hand, with one hypothesis added when Task gained [Restore]
   (8cb0c028): the task is not removed, since a removed task answers [Not Known] first (Operation 15). *)
Definition complete_refuses_a_task_not_pending_by_hand : Prop :=
  forall (rt : grace.task_seam.Runtime) (rd : grace.task_seam.Read)
         (taskId completer : string) (before after : list grace.task.Task) (t : grace.task.Task),
    runtime_isBlank rt completer = false ->
    runtime_isMalformed rt completer = false ->
    runtime_isMalformed rt taskId = false ->
    read_tasks rd = before ++ t :: after ->
    Forall (fun r => task_taskId r <> taskId) before ->
    task_taskId t = taskId ->
    task_removedAt t = None ->
    task_state t <> grace.task.TaskState_Pending tt ->
    grace.task_service.complete rt rd taskId completer
      = inl (grace.task_seam.CompleteRejection_NotPending tt).

Theorem complete_refuses_a_task_not_pending : complete_refuses_a_task_not_pending_by_hand.
Proof.
  intros rt rd taskId completer before after t Hblank Hmal Hid Htasks Hbefore Htid Hrem Hstate.
  assert (Hfind : hydra.core.lib.lists.find
                    (fun r => hydra.core.lib.equality.equal (task_taskId r) taskId)
                    (read_tasks rd) = Some t).
  { rewrite Htasks. clear Htasks.
    induction before as [| r before IH]; simpl.
    - unfold hydra.core.lib.equality.equal. rewrite equal_string, Htid, String.eqb_refl. reflexivity.
    - inversion Hbefore as [| r' before' Hr Hrest]; subst.
      unfold hydra.core.lib.equality.equal at 1. rewrite equal_string.
      destruct (String.eqb_spec (task_taskId r) (task_taskId t)) as [Heq | Hne].
      + contradiction.
      + apply IH. assumption. }
  assert (Hdone : hydra.core.lib.equality.equal (task_state t) (grace.task.TaskState_Done tt) = true).
  { unfold hydra.core.lib.equality.equal. apply equal_task_state.
    destruct (task_state t) as [[] | []]; [contradiction | reflexivity]. }
  unfold grace.task_service.complete, hydra.core.lib.logic.ifElse.
  rewrite Hblank, Hmal, Hid.
  cbv beta. rewrite Hfind. unfold hydra.core.lib.optionals.match_.
  unfold hydra.core.lib.optionals.isGiven. rewrite Hrem. cbv beta iota.
  rewrite Hdone. reflexivity.
Qed.

(* The generated statement, proved by the first proof's script. One line changed, and not for a name: the
   generated statement says the task state EQUALS done, as Operation 16 says, where the hand-written one said
   the task is not pending; the line that turned "not pending" into "done" became `exact Hstate`. *)
Theorem operation_16_by_the_first_script : task_statements.operation_16.
Proof.
  intros rt rd taskId completer before after t Hblank Hmal Hid Htasks Hbefore Htid Hrem Hstate.
  assert (Hfind : hydra.core.lib.lists.find
                    (fun r => hydra.core.lib.equality.equal (task_taskId r) taskId)
                    (read_tasks rd) = Some t).
  { rewrite Htasks. clear Htasks.
    induction before as [| r before IH]; simpl.
    - unfold hydra.core.lib.equality.equal. rewrite equal_string, Htid, String.eqb_refl. reflexivity.
    - inversion Hbefore as [| r' before' Hr Hrest]; subst.
      unfold hydra.core.lib.equality.equal at 1. rewrite equal_string.
      destruct (String.eqb_spec (task_taskId r) (task_taskId t)) as [Heq | Hne].
      + contradiction.
      + apply IH. assumption. }
  assert (Hdone : hydra.core.lib.equality.equal (task_state t) (grace.task.TaskState_Done tt) = true).
  { unfold hydra.core.lib.equality.equal. apply equal_task_state.
    exact Hstate. }
  unfold grace.task_service.complete, hydra.core.lib.logic.ifElse.
  rewrite Hblank, Hmal, Hid.
  cbv beta. rewrite Hfind. unfold hydra.core.lib.optionals.match_.
  unfold hydra.core.lib.optionals.isGiven. rewrite Hrem. cbv beta iota.
  rewrite Hdone. reflexivity.
Qed.

(* The two statements say the same thing: a task state is done exactly when it is not pending, since Task's
   state has the two members and no other. Proved, not trusted. *)
Lemma operation_16_says_what_the_hand_statement_says :
  task_statements.operation_16 <-> complete_refuses_a_task_not_pending_by_hand.
Proof.
  assert (Hs : forall s : grace.task.TaskState,
             s <> grace.task.TaskState_Pending tt <-> s = grace.task.TaskState_Done tt).
  { intros [[] | []]; split; intro H; congruence. }
  unfold task_statements.operation_16, complete_refuses_a_task_not_pending_by_hand.
  split; intros H rt rd taskId completer before after t H1 H2 H3 H4 H5 H6 Hr H7;
    apply (H rt rd taskId completer before after t H1 H2 H3 H4 H5 H6 Hr); apply Hs; exact H7.
Qed.

Print Assumptions complete_refuses_a_task_not_pending.
Print Assumptions operation_16_by_the_first_script.
Print Assumptions operation_16_says_what_the_hand_statement_says.
