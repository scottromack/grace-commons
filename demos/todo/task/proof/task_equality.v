(* What equal means for the two types Task's Complete compares, and for no other.
   Hydra's library declares hydra_eq as an axiom over every type, so a proof about
   `equal` stops there; these two statements say what it means for these types.
   They are trusted, not proved: a person reads them. (Proof trial, demos/todo/task/proof.) *)

Require Import Stdlib.Strings.String.
Require Import hydra.lib.base.
Require Import grace.task.

(* 1. Two strings are equal exactly when they are the same string. *)
Axiom equal_string : forall a b : string, @hydra_eq string a b = String.eqb a b.

(* 2. Two task states are equal exactly when they are the same state. *)
Axiom equal_task_state : forall a b : grace.task.TaskState, @hydra_eq grace.task.TaskState a b = true <-> a = b.
