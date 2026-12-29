(* The permission kind's promise over the entries the runner keeps (unit `proof: the permission gate is stated over the entries the
   runner keeps`; gate_form.v's promise restated for a step that takes a list of entries and answers a plan, as `bond_in_step` does
   in runner_form.v; Execution Contract Refusal 3).

   The rules of library/bonds.md this file states are gate_form.v's and no others: the file below says the same promises of the
   other shape of step, and the text of each rule stays in key_rules.txt, copied from the page by tools/grace/rocq-check.sh.
   (* states: permission 2, permission 3, permission 4, permission 6 *)

   A step over entries takes the call's inputs, its session, the values the host draws at the seam and the entries so far (the
   answers of its own calls so far, each call's in the entry of that call: runner_form.v's `Entry`), and answers a Plan: the
   calls to make now, a refusal, or the action's answer. A check's place is the number of entries before it, and the answer of a
   check is the first of its entry's own answers. The step makes a list of calls at once: a permission check stands alone in its
   list, and `check_made` is the promise that keeps it so (a step that made one beside another call has no `Plan_Make [c]` for
   the check, and the check is not made). The file names no action: an application (shared_todo_gate_entry_statements.v) names the
   step, the place of the check, the subject and the scope the need names for it, and the answer the step goes on with.

   The promise, as gate_form.v has it, in the same four parts and the two that keep a promise from being true of a step that
   never asks (`check_made`, `goes_on_e`):
     1. gate_ends_e: where the entries hold the check and its answer is not the one the page needs, the step answers a refusal:
        no call, no answer of the action.
     2. gate_denies_e: where the step, given the entries before the check, asks it alone, and its answer is not the one the page
        needs, the step's answer is the refusal `denied`, carrying nothing.
     3. gate_first_e: with no more entries than the check's place, the step makes no call but the session's check and a
        permission check, answers nothing of the action, and refuses or asks.
     4. gate_asks_e: wherever the step does the action's own work, the step on the entries before place `g` asks the permission
        check with, as its subject, the known caller and, as its scope, the scope the need names.
   Their proofs are the printed function's own shape and take gate_form.v's tactics over a plan. They rest on what `equal` and `gt`
   mean on strings and whole numbers (equality.v, the Task folder's: trusted, not proved) and on Hydra's library, and on nothing
   else. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals
  hydra.core.lib.ordering.
Require Import grace.shared_todo_seam grace.shared_todo_runner.
Require Import equality refusal_form key_form gate_form.
Import ListNotations. Open Scope string_scope.

Definition StepE := Runtime -> Value -> Value -> Value -> list Entry -> Plan.

(* What a step answers where it refuses: the plan that ends the action with a refusal. *)
Definition stops (n : Plan) : Prop := match n with Plan_Refuse _ => True | _ => False end.

(* The known caller of a call: the actor id Session's Validate answers for the session, the answer in the first entry. *)
Definition caller_of_e (rt : Runtime) (d : list Entry) : Value :=
  runtime_field rt "principalRef" (runtime_valueOf rt (withDefault (runtime_nothing rt)
    (at_ 0%Z (entry_own (withDefault (Build_Entry [] []) (at_ 0%Z d)))))).

(* The calls a plan makes are the session's check or a permission check alone. *)
Definition is_gate (c : Call) : Prop :=
  (call_atom c = "Session" /\ call_action c = "Validate") \/ (call_atom c = "Permissions" /\ call_action c = "Permitted").

(* The action's own work: a call that is neither the session's check nor a permission check, the action's answer. *)
Definition guarded_e (n : Plan) : Prop :=
  match n with
  | Plan_Make qs => ~ Forall is_gate qs
  | Plan_Answer _ => True
  | Plan_Refuse _ => False
  end.

(* 1 *)
Definition gate_ends_e (f : StepE) (g : nat) (blocked : Runtime -> Value -> Value -> Value -> list Entry -> Prop) : Prop :=
  forall (rt : Runtime) (input session injected : Value) (d : list Entry),
    (Z.of_nat g < hydra.core.lib.lists.length d)%Z -> blocked rt input session injected d -> stops (f rt input session injected d).

(* 2 *)
Definition gate_denies_e (f : StepE) (g : nat) (blocked : Runtime -> Value -> Value -> Value -> list Entry -> Prop) : Prop :=
  forall rt input session injected d c,
    (Z.of_nat g < hydra.core.lib.lists.length d)%Z -> f rt input session injected (List.firstn g d) = Plan_Make [c] ->
    call_atom c = "Permissions" -> call_action c = "Permitted" ->
    blocked rt input session injected d -> f rt input session injected d = Plan_Refuse (Build_Stop "denied" None).

(* 3 *)
Definition gate_first_e (f : StepE) (g : nat) : Prop :=
  forall rt input session injected d,
    (hydra.core.lib.lists.length d <= Z.of_nat g)%Z ->
    match f rt input session injected d with
    | Plan_Make qs => Forall is_gate qs
    | Plan_Answer _ => False
    | Plan_Refuse _ => True
    end.

(* 4 *)
Definition gate_asks_e (f : StepE) (g : nat) (subject scope : Runtime -> Value -> list Entry -> Value) : Prop :=
  forall rt input session injected d, guarded_e (f rt input session injected d) ->
    exists c0, f rt input session injected (List.firstn g d) = Plan_Make [c0] /\ call_atom c0 = "Permissions" /\
      call_action c0 = "Permitted" /\ call_args c0 = [subject rt input d; scope rt input d].

(* The check is asked: some inputs and entries make the step ask it alone, with the entries before it. *)
Definition check_made_e (f : StepE) (g : nat) : Prop :=
  exists rt input session injected d c, hydra.core.lib.lists.length d = Z.of_nat g /\
    f rt input session injected d = Plan_Make [c] /\ call_atom c = "Permissions" /\ call_action c = "Permitted".

(* The step goes on: some entries, the check's among them and not blocked, make the step do the action's own work. *)
Definition goes_on_e (f : StepE) (g : nat) (blocked : Runtime -> Value -> Value -> Value -> list Entry -> Prop) : Prop :=
  exists rt input session injected d, (Z.of_nat g < hydra.core.lib.lists.length d)%Z /\
    ~ blocked rt input session injected d /\ guarded_e (f rt input session injected d).

(* The proofs: gate_form.v's, over a plan. *)
Ltac ends_proof_e :=
  unfold gate_ends_e; hnf; intros rt input session injected answers Hlen Habs;
  unfold hydra.core.lib.logic.not, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.equality.equal in Habs;
  cbv beta in Habs;
  lazymatch goal with |- stops (?g) => let h := head_of g in unfold h end;
  cbv beta;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not,
         hydra.core.lib.equality.equal;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => key_split b
          end; cbn [andb orb negb] in *; try exact I; try solve [no_branch]).

Ltac first_proof_e :=
  unfold gate_first_e; hnf; intros rt input session injected answers Hlen;
  lazymatch goal with |- match ?g with _ => _ end => let h := head_of g in unfold h end;
  cbv beta;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not,
         hydra.core.lib.equality.equal;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => key_split b
          end; cbn [andb orb negb] in *;
          try (cbn; first [ exact I | (apply Forall_cons; [first [left; split; reflexivity | right; split; reflexivity] | apply Forall_nil]) ]);
          try solve [no_branch]).

Ltac denies_proof_e :=
  unfold gate_denies_e; intros rt input session injected answers c Hl Hf Ha Hb Hbl;
  lazymatch type of Hf with ?g = _ => let h := head_of g in unfold h in Hf; unfold h end;
  cbv beta in Hf |- *;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal in Hf |- *;
  cbv beta zeta iota in Hf |- *;
  lazymatch type of Hf with context [List.firstn ?p answers] =>
    rewrite !(len_firstn p answers Hl) in Hf;
    rewrite ?(at_firstn p) in Hf by (cbn; lia) end;
  repeat (match type of Hf with context [if ?b then _ else _] => key_split b end; cbn [andb orb negb] in Hf;
          try (discriminate Hf); try solve [exfalso; hydra_facts; lia]);
  cbn [andb orb negb];
  repeat (match goal with |- context [if ?b then _ else _] => key_split b end; cbn [andb orb negb];
          try solve [exfalso; hydra_facts; first [congruence | lia | intuition congruence | intuition lia]]);
  try reflexivity.

Ltac asks_proof_e :=
  unfold gate_asks_e; hnf; intros rt input session injected answers Hg;
  destruct (_ rt input session injected answers) eqn:Hf in Hg; try contradiction;
  lazymatch type of Hf with ?g = _ => let h := head_of g in
    unfold h in Hf |- * end;
  cbv beta in Hf |- *;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal in Hf |- *;
  cbv beta zeta iota in Hf |- *;
  repeat (match type of Hf with context [if ?b then _ else _] => key_split b end; cbn [andb orb negb] in Hf; try (discriminate Hf);
          try (injection Hf as <-; cbn in Hg;
            try (exfalso; apply Hg; apply Forall_cons; [first [left; split; reflexivity | right; split; reflexivity] | apply Forall_nil])));
  lazymatch goal with |- context [List.firstn ?p answers] =>
    let L := fresh "L" in
    assert (L : (Z.of_nat p < hydra.core.lib.lists.length answers)%Z) by (hydra_facts; lia);
    rewrite !(len_firstn p answers L); gt_eval; cbv iota;
    rewrite ?(at_firstn p) by (cbn; lia);
    repeat match goal with E : ?b = _ |- context [if ?b then _ else _] => rewrite E; cbn [andb orb negb]; cbv iota end;
    repeat match goal with E : ?b = _ |- context [?b] => rewrite E; cbn [andb orb negb]; cbv iota end;
    eexists; split; [reflexivity|]; repeat split; try reflexivity
  end.
