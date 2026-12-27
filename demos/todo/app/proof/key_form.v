(* The key kind's promise, stated once for every step function of an app and proved once for every check the printed
   steps make (unit `proof: the key bond proved once in Rocq (Shared Todo)`; Bonds Key 21 to 24, Execution Contract
   Refusal 3). Nothing of one bond is named here: an application (shared_todo_key_statements.v, printed from the
   bond lines by tools/grace/lower_app.py --step-rocq) names the step, the place of the check among the answers and what
   the check's answer says where the parent is absent.

   The promise. The step function `f` takes the call's inputs, its session, the values the host draws at the seam (`injected`,
   opaque to the step) and the answers of the calls made so far, and answers what comes next. The app calls the offering atom's existence check, which lands among the answers at place
   `p`. The promise: wherever the answers hold that check (`p` is a place among them) and say the parent is absent, the
   step answers a refusal, and no call after the check, and no answer of the action, is made. So wherever the step
   makes a call that writes a foreign key value, or answers at all, the check stands answered as standing.

   Its proof is the printed function's own shape: the step tests how many answers it has, one test for each call it
   made, in order, and each refusal on an answer stands between the call that answered and the next call. With `p`
   among the answers every earlier test of the count is true, the test of the check's answer is the application's
   `absent`, and a refusal stands where it is true. It rests on what `equal` and `gt` mean on strings and whole numbers
   (equality.v, the Task folder's: trusted, not proved) and on Hydra's library, and on nothing else. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals
  hydra.core.lib.ordering.
Require Import grace.shared_todo_seam.
Require Import equality refusal_form.

(* What equal means on the strings the steps compare, and what gt means on whole numbers. *)
#[export] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[export] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* What a step answers where it refuses. *)
Definition is_refusal (n : Next) : Prop :=
  match n with Next_Refuse _ | Next_RefuseCarrying _ => True | _ => False end.

(* The promise, for one step function, one place among the answers and what the answer there says where the parent is
   absent. *)
Definition key_kept (f : Runtime -> Value -> Value -> Value -> list Value -> Next) (p : Z)
  (absent : Runtime -> Value -> Value -> Value -> list Value -> Prop) : Prop :=
  forall (rt : Runtime) (input session injected : Value) (answers : list Value),
    (p < hydra.core.lib.lists.length answers)%Z -> absent rt input session injected answers ->
    is_refusal (f rt input session injected answers).

(* Its consequence, once for every application: where the step makes a call, or answers, with the check among the
   answers, the check did not say the parent is absent. *)
Lemma key_kept_call_standing f p absent : key_kept f p absent ->
  forall rt input session injected answers n,
    (p < hydra.core.lib.lists.length answers)%Z -> f rt input session injected answers = n -> ~ is_refusal n ->
    ~ absent rt input session injected answers.
Proof. intros K rt input session injected answers n Hl Hf Hn Ha. apply Hn. rewrite <- Hf. apply K; assumption. Qed.

(* The proof of an application: the printed function unfolded, each test split, a refusal closed, and a branch that
   the facts rule out (a count that is not above a place the answers hold, a check answered as standing though the
   application says it is absent) closed by the facts. *)
Ltac key_split b :=
  lazymatch b with
  | andb ?x _ => key_split x
  | orb ?x _ => key_split x
  | negb ?x => key_split x
  | _ => let E := fresh "E" in destruct b eqn:E
  end.

Ltac key_proof :=
  hnf; intros rt input session injected answers Hlen Habs;
  unfold hydra.core.lib.logic.not, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.equality.equal in Habs;
  cbv beta in Habs;
  lazymatch goal with |- is_refusal (?g) => let h := head_of g in unfold h end;
  cbv beta;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not,
         hydra.core.lib.equality.equal;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => key_split b
          end; cbn [andb orb negb] in *; try exact I; try solve [no_branch]).

(* The promise's other half: the step makes a call that takes the checked value only with the check among the answers
   (the check stands ahead of the write, Bonds Key 22 and Key 33: `in the action's one transaction before the write`).
   `atom` and `action` name the call by the page's names; a call made for each record (`Next_Each`) is read the same. *)
Definition key_precedes (f : Runtime -> Value -> Value -> Value -> list Value -> Next) (p : Z) (atom action : string) : Prop :=
  forall (rt : Runtime) (input session injected : Value) (answers : list Value),
    (forall c, f rt input session injected answers = Next_Call c -> call_atom c = atom -> call_action c = action ->
       (p < hydra.core.lib.lists.length answers)%Z) /\
    (forall e, f rt input session injected answers = Next_Each e -> each_atom e = atom -> each_action e = action ->
       (p < hydra.core.lib.lists.length answers)%Z).

Ltac precedes_proof :=
  hnf; intros rt input session injected answers;
  split; intros x Hf Ha Hb;
  lazymatch type of Hf with ?g = _ => let h := head_of g in unfold h in Hf end;
  cbv beta in Hf;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not,
         hydra.core.lib.equality.equal in Hf;
  cbv beta zeta iota in Hf;
  repeat (match goal with
          | H : context [if ?b then _ else _] |- _ => key_split b
          end; cbn [andb orb negb] in *;
          try (discriminate Hf);
          try (injection Hf as <-; cbn in Ha, Hb; try discriminate Ha; try discriminate Hb;
               try solve [hydra_facts; lia])).
