(* The key kind's promise, stated once for every step function of an app and proved once for every check the printed
   steps make (unit `proof: the key bond proved once in Rocq (Shared Todo)`; unit `proof: the key check asks about the
   value the write carries`; Execution Contract Refusal 3).

   The rules of library/bonds.md this file states, by the page's own names: the one hand-written statement, once for the
   kind. tools/grace/rocq-check.sh copies each rule's text from the page into key_rules.txt beside this file and, on
   every run, fails naming the rule whose text on the page is no longer the text this file was written from.
   (* states: Key 22, Key 24, Key 33, Key 34 *)
   Key 22 is the check for every take, inside the action's transaction, ahead of the write (`key_precedes`) and through
   the offering atom's existence check on the very value taken (`key_same`, `key_held`). Key 24 and Key 34 are its
   refusal: not-known, and nothing committed (`key_kept`). Key 33 is the same of a child row: the confirm ahead of the
   atom's call. Key 21, that an atom takes a key only if a record carries it, is the atoms' own, not stated here.

   Nothing of one bond is named here: an application (shared_todo_key_statements.v, printed from the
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

(* ------------------------------------------------------------------------------------------------------------------
   The third promise (unit `proof: the key check asks about the value the write carries`; Bonds Key 21, Key 22). The
   two before it say that the check stands ahead of the write and that its refusal is the step's answer; neither says
   what the check was asked. A step that checked one list and wrote to another would pass both. This one says it: wherever
   the step makes a call that writes the foreign key value, the same step on the first `p` of those answers makes the
   check's call, its atom and its read named by the page's names, and as the read's own argument `i` the very value the
   write carries as its argument `k`. Where the check reads many records (App check 1: Task's Read answers a list's
   tasks), the call's answer holds the value: `key_held`, its `ok` saying what holding means. A call made for each
   record (`Next_Each`) is read the same as one call. Stated once over any step function; each application is a line
   (shared_todo_key_statements.v) and the one tactic `same_proof` proves it. *)
(* The arguments of every call of that atom's action the step makes: the one call, or the call for each record. *)
Definition made_by (n : Next) (atom action : string) (args : list Value) : Prop :=
  match n with
  | Next_Call c => call_atom c = atom /\ call_action c = action /\ args = call_args c
  | Next_Each e => each_atom e = atom /\ each_action e = action /\ List.In args (each_args e)
  | _ => False
  end.

Definition key_same (f : Runtime -> Value -> Value -> Value -> list Value -> Next) (p : nat)
  (ckAtom ckAction : string) (i : nat) (wAtom wAction : string) (k : nat) : Prop :=
  forall rt input session injected answers args, made_by (f rt input session injected answers) wAtom wAction args ->
    exists c0 v, f rt input session injected (List.firstn p answers) = Next_Call c0 /\ call_atom c0 = ckAtom /\ call_action c0 = ckAction /\
      call_answersRefusal c0 = false /\ List.nth_error (call_args c0) i = Some v /\ List.nth_error args k = Some v.

(* The check's answer holds the very value the write carries: where the check reads many records and the step looks for
   the key among them. ok says what holding means. *)
Definition key_held (f : Runtime -> Value -> Value -> Value -> list Value -> Next) (p : nat) (ckAtom ckAction : string)
  (ok : Runtime -> Value -> Value -> Prop) (wAtom wAction : string) (k : nat) : Prop :=
  forall rt input session injected answers args, made_by (f rt input session injected answers) wAtom wAction args ->
    exists c0 key, f rt input session injected (List.firstn p answers) = Next_Call c0 /\ call_atom c0 = ckAtom /\ call_action c0 = ckAction /\
      call_answersRefusal c0 = false /\ List.nth_error args k = Some key /\
      ok rt (hydra.core.lib.optionals.withDefault (runtime_nothing rt) (at_ (Z.of_nat p) answers)) key.
Definition found (field : string) (rt : Runtime) (a key : Value) : Prop := runtime_isAbsent rt (runtime_find rt field a key) = false.
Definition field_is (field : string) (rt : Runtime) (a key : Value) : Prop := runtime_same rt (runtime_field rt field a) key = true.

Lemma len_firstn {A} (p : nat) (l : list A) : (Z.of_nat p < hydra.core.lib.lists.length l)%Z ->
  hydra.core.lib.lists.length (List.firstn p l) = Z.of_nat p.
Proof. unfold hydra.core.lib.lists.length. intros H. rewrite List.length_firstn. lia. Qed.

Lemma atNat_firstn {A} (l : list A) : forall p j, (j < p)%nat -> atNat j (List.firstn p l) = atNat j l.
Proof. induction l as [|a l IH]; intros [|p] [|j] H; cbn; try reflexivity; try lia. apply IH. lia. Qed.

Lemma at_firstn {A} (p : nat) (j : Z) (l : list A) : (0 <= j < Z.of_nat p)%Z -> at_ j (List.firstn p l) = at_ j l.
Proof. intros H. unfold at_. destruct (Z.ltb j 0) eqn:E; [reflexivity|]. apply atNat_firstn. lia. Qed.

Ltac gt_eval := repeat match goal with |- context [hydra.core.lib.ordering.gt (Z.of_nat ?a) ?b] =>
   rewrite (gt_means (Z.of_nat a) b); let r := eval vm_compute in (Z.gtb (Z.of_nat a) b) in change (Z.gtb (Z.of_nat a) b) with r end.

Ltac same_proof :=
  hnf; intros rt input session injected answers x Hm; unfold made_by in Hm; destruct (_ rt input session injected answers) eqn:Hf in Hm; try contradiction; destruct Hm as (Ha & Hb & Hx);
  lazymatch type of Hf with ?g = _ => let h := head_of g in
    lazymatch goal with |- context [List.firstn ?p answers] =>
    assert (Hlen : forall q : (Z.of_nat p < hydra.core.lib.lists.length answers)%Z, True) by trivial;
    unfold h in Hf |- * end end;
  cbv beta in Hf |- *;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal in Hf |- *;
  cbv beta zeta iota in Hf |- *;
  repeat (match type of Hf with context [if ?b then _ else _] => key_split b end; cbn [andb orb negb] in Hf; try (discriminate Hf);
          try (injection Hf as <-; cbn in Ha, Hb; try discriminate Ha; try discriminate Hb; cbn in Hx; try subst x));
  lazymatch goal with |- context [List.firstn ?p answers] =>
    let L := fresh "L" in
    assert (L : (Z.of_nat p < hydra.core.lib.lists.length answers)%Z) by (hydra_facts; lia);
    rewrite !(len_firstn p answers L); gt_eval; cbv iota;
    rewrite ?(at_firstn p) by (cbn; lia);
    repeat match goal with E : ?b = _ |- context [if ?b then _ else _] => rewrite E; cbn [andb orb negb]; cbv iota end;
    repeat match goal with E : ?b = _ |- context [?b] => rewrite E; cbn [andb orb negb]; cbv iota end;
    eexists; eexists; split; [reflexivity|]; repeat split; first [reflexivity | cbn; unfold found, field_is; cbn; assumption]
  end.


