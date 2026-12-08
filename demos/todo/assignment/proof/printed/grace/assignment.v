(* Generated from library/atoms/assignment.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive AssignmentState : Type :=
| AssignmentState_Active : forall (_ : unit) , AssignmentState
| AssignmentState_Recalled : forall (_ : unit) , AssignmentState
| AssignmentState_Transferred : forall (_ : unit) , AssignmentState.

Record Assignment : Type := Build_Assignment {
assignment_taskRef : string ;
assignment_assigneeRef : string ;
assignment_assignedAt : string ;
assignment_recalledAt : (option) (string) ;
assignment_transferredAt : (option) (string) ;
assignment_status : grace.assignment.AssignmentState ;
assignment_assignmentId : string ;
}.

