(* Task's [Complete] on a task that is not in [Pending] answers the refusal
   [Not Pending] and changes no task (the first check-off wins).
   Stated by hand against the function Hydra's Coq coder printed
   (printed/grace/task_service.v); from release 0.4 a statement is generated
   from its rule's tree. It rests on task_equality.v and on Hydra's library.
   A refusal is the left side of the answer, which carries no write, so no
   task changes. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import hydra.lib.base.
Require Import hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality.

Theorem complete_refuses_a_task_not_pending :
  forall (rt : grace.task_seam.Runtime) (rd : grace.task_seam.Read)
         (taskId completer : string) (before after : list grace.task.Task) (t : grace.task.Task),
    runtime_isBlank rt completer = false ->
    runtime_isMalformed rt completer = false ->
    runtime_isMalformed rt taskId = false ->
    read_tasks rd = before ++ t :: after ->
    Forall (fun r => task_taskId r <> taskId) before ->
    task_taskId t = taskId ->
    task_state t <> grace.task.TaskState_Pending tt ->
    grace.task_service.complete rt rd taskId completer
      = inl (grace.task_seam.CompleteRejection_NotPending tt).
Proof.
  intros rt rd taskId completer before after t Hblank Hmal Hid Htasks Hbefore Htid Hstate.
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
  rewrite Hdone. reflexivity.
Qed.

Print Assumptions complete_refuses_a_task_not_pending.
