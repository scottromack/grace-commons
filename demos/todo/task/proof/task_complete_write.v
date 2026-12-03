(* Task's Operation 17 with Operation 41, stated by hand against what the printed function writes: where no
   refusal holds (since [Restore], 8cb0c028, the task is also not removed: Operation 15), [Complete] answers ok, writes the task the call addresses, and every task it writes stands in
   done and carries the completer the call carries. A trial of what a write's statement needs. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists.
Require Import grace.task grace.task_seam grace.task_service.
Require Import task_equality refusal_form task_refusals.

Theorem complete_stands_the_task_in_done_with_the_completer :
  forall (rt : grace.task_seam.Runtime) (read : grace.task_seam.Read) (taskId completer : string)
         (before after : list grace.task.Task) (task : grace.task.Task),
    (* no refusal holds: not Operation 42, 43, 36, 15 or 16 *)
    grace.task_seam.runtime_isBlank rt completer = false ->
    grace.task_seam.runtime_isMalformed rt completer = false ->
    grace.task_seam.runtime_isMalformed rt taskId = false ->
    grace.task_seam.read_tasks read = before ++ task :: after ->
    Forall (fun r : grace.task.Task => grace.task.task_taskId r <> taskId) before ->
    grace.task.task_taskId task = taskId ->
    grace.task.task_removedAt task = None ->
    grace.task.task_state task <> grace.task.TaskState_Done tt ->
    exists out : grace.task_seam.CompleteOutcome,
      grace.task_service.complete rt read taskId completer = inr out /\
      (exists w, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out)) /\
      forall w, In (grace.task_seam.Write_Record w) (grace.task_seam.completeOutcome_writes out) ->
        grace.task.task_taskId w = taskId /\
        (* Operation 17: the task stands in done *)
        grace.task.task_state w = grace.task.TaskState_Done tt /\
        (* Operation 41: the task carries the completer the call carries *)
        grace.task.task_completedBy w = Some completer.
Proof.
  intros rt read taskId completer before after task H42 H43 H36 Hl Hb Hk Hrem H16.
  unfold grace.task_service.complete. cbv beta.
  rewrite Hl, (find_first _ before task after);
    [| apply key_differs; assumption | apply equal_means; assumption].
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.optionals.match_, hydra.core.lib.equality.equal.
  rewrite H42, H43, H36. cbv beta zeta iota.
  unfold hydra.core.lib.optionals.isGiven. rewrite Hrem. cbv iota.
  rewrite (proj2 (equal_false_means _ _) H16).
  eexists. split; [reflexivity |]. unfold hydra.core.lib.lists.cons_. cbn.
  split.
  - eexists. left. reflexivity.
  - intros w [Hw | [Hw | []]]; [| discriminate]. injection Hw as <-. cbn. auto.
Qed.

Print Assumptions complete_stands_the_task_in_done_with_the_completer.
