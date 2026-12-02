(* What equal means for the types Task's proved rules compare, and what Hydra's ordering means on whole
   numbers, and for no other. Hydra's library declares hydra_eq and hydra_compare as axioms over every
   type, so a proof about `equal` or `gt` stops there; these statements say what they mean for these types.
   They are trusted, not proved: a person reads them. Statement 3 came with Task's refusals (Description 5 and
   Operation 33 compare a description's length with the cap). (Proof trial, demos/todo/task/proof.) *)

Require Import Stdlib.Strings.String Stdlib.ZArith.ZArith.
Require Import hydra.lib.base.
Require Import grace.task.
Require Export equality.   (* statements 1 and 3, which name no atom, stand there *)

(* 2. Two task states are equal exactly when they are the same state. *)
Axiom equal_task_state : forall a b : grace.task.TaskState, @hydra_eq grace.task.TaskState a b = true <-> a = b.
