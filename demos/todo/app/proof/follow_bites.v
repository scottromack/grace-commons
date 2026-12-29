(* The equation of runner_form.v's `all_owed_once` refuses what the old promise let through (the council's assets/design/bond-proof/
   follow_bites.v, over the printed types). `Made` says what an action that answers put to the world IS: the steps' own calls in
   order, each with the calls its answer owes right behind it, and nothing else. The promise it replaces said only that a call
   owed was among those made, so a runner that issues two sessions for one sign-in passed it. One sign-in: Verify owes one Issue. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import grace.shared_todo_seam grace.shared_todo_runner runner_form.
Import ListNotations.
Local Open Scope string_scope. Local Open Scope list_scope.
Definition A (n : string) : Call := Build_Call n n [] false "".
Definition owed (q : Call) (v : Value) : list Owed := if String.eqb (call_atom q) "Verify" then [Build_Owed (Tag_FollowUp tt) (A "Issue")] else [].
Definition once := [Build_Said (A "Verify") (Reply_Ok "1"); Build_Said (A "Issue") (Reply_Ok "2")].
Definition twice := once ++ [Build_Said (A "Issue") (Reply_Ok "3")].
Example once_is_made : Made owed [A "Verify"] once.
Proof. unfold once. repeat (constructor; cbn). Qed.
Example twice_is_not : ~ Made owed [A "Verify"] twice.
Proof. intros H. inversion H as [|? ? ? ? H1]; subst. cbn in H1. inversion H1 as [|? ? ? ? H2]; subst. cbn in H2. inversion H2. Qed.
(* and the old promise holds of it: each call owed is among those made *)
Example twice_passes_the_old : forall q v x, In (Build_Said q (Reply_Ok v)) twice -> call_answersRefusal q = false -> In x (owed q v) -> exists r, In (Build_Said (owed_ask x) r) twice.
Proof. intros q v x [E|[E|[E|[]]]] _ I; injection E as <- <-; cbn in I; try contradiction. destruct I as [I|[]]. subst x. exists (Reply_Ok "2"). right. left. reflexivity. Qed.
Example none_is_not : ~ Made owed [A "Verify"] [Build_Said (A "Verify") (Reply_Ok "1")].
Proof. intros H. inversion H as [|? ? ? ? H1]; subst. cbn in H1. inversion H1. Qed.
Print Assumptions once_is_made. Print Assumptions twice_is_not. Print Assumptions twice_passes_the_old. Print Assumptions none_is_not.
