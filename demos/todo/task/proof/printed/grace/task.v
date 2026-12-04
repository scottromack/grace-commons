(* Generated from library/atoms/task.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive TaskState : Type :=
| TaskState_Pending : forall (_ : unit) , TaskState
| TaskState_Done : forall (_ : unit) , TaskState.

Record Task : Type := Build_Task {
task_description : string ;
task_note : (option) (string) ;
task_addedAt : string ;
task_lastEditedAt : (option) (string) ;
task_completedAt : (option) (string) ;
task_completedBy : (option) (string) ;
task_removedAt : (option) (string) ;
task_taskId : string ;
task_listId : string ;
task_state : grace.task.TaskState ;
}.

