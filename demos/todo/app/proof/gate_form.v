(* The permission kind's promise, stated once for every step function of an app and proved once for every permission check the
   printed steps make (unit `proof: the permission gate proved in Rocq (Shared Todo)`; the second bond proof, after
   key_form.v's; Execution Contract Refusal 3).

   The rules of library/bonds.md this file states, by the page's own names: the one hand-written statement, once for the
   kind. tools/grace/rocq-check.sh copies each rule's text from the page into key_rules.txt beside this file and, on every
   run, fails naming the rule whose text on the page is no longer the text this file was written from.
   (* states: permission 2, permission 3, permission 4, permission 6 *)
   Permission 2 is the order of the gate: ahead of every call of a gated action a check for each scope, and nothing asked after
   a check that did not answer permitted, and the action not taken where one answers denied (`gate_first`, `gate_ends`,
   `gate_denies`, and `gate_asks` for the check being asked). Permission 3 is the subject, the known caller (`gate_asks`). Of
   permission 4 this file states its second clause: no check's answer is read under a second scope, because each check is asked
   for its own scope at its own place (`gate_asks`) and read at that place (`gate_ends`); its first clause, that no answer of an
   earlier call is read, is the runner's, which gives each call's step the answers of that call alone. Permission 6 is the call
   with no known caller (`gate_ends` at the session's check). Not stated here, and the runner's: permission 5, a check that
   answers no answer (the runner has no answer to give the step), and a partial failure (Term partial failure); the step is
   given the answers there are, and each `gate_ends` reads any answer that is not `permitted`, a refusal of any other arm too.

   Nothing of one app is named here: an application (shared_todo_gate_statements.v, printed from the need line and the moves by
   tools/grace/lower_app.py --step-rocq) names the step, the place of the check among the answers, the subject and the scope
   the need names for it, and the answer the step goes on with.

   The promise. The step function `f` takes the call's inputs, its session, the values the host draws at the seam and the
   answers of the calls made so far, and answers what comes next. The app asks a permission check at place `g` among the
   answers, and goes on only where its answer is the one the page needs.
     1. gate_ends: wherever the answers hold the check and its answer is not the one the page needs, the step answers a refusal:
        no call, no call for each record, no answer of the action.
     2. gate_denies: where the step on the answers before the check asks it, and its answer is not the one the page needs, the
        step's answer is the refusal `denied`.
     3. gate_first: with fewer answers than the check's place and the check's own, the step makes no call but the session's
        check and a permission check, answers nothing of the action, and refuses or asks.
     4. gate_asks: wherever the step makes a call that is the action's own work (a call that is neither the session's check nor a
        permission check, a call for each record, the action's answer), the step on the answers before place `g` asks the
        permission check with, as its subject, the known caller and, as its scope, the scope the need names.
   Their proofs are the printed function's own shape: the step tests how many answers it has, one test for each call it made,
   in order, and each refusal on an answer stands between the call that answered and the next call. They rest on what `equal`
   and `gt` mean on strings and whole numbers (equality.v, the Task folder's: trusted, not proved) and on Hydra's library,
   and on nothing else. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.micromega.Lia Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals
  hydra.core.lib.ordering.
Require Import grace.shared_todo_seam.
Require Import equality refusal_form key_form.
Import ListNotations. Open Scope string_scope.

Definition Step := Runtime -> Value -> Value -> Value -> list Value -> Next.

(* The known caller of a call: the actor id Session's Validate answers for the session, the answer at place 0 (Term caller). *)
Definition caller_of (rt : Runtime) (answers : list Value) : Value :=
  runtime_field rt "principalRef" (runtime_valueOf rt (withDefault (runtime_nothing rt) (at_ 0%Z answers))).

(* 1: where the answers hold the check at place `g` and `blocked` says its answer is not the one the page needs, the step refuses. *)
Definition gate_ends (f : Step) (g : nat) (blocked : Runtime -> Value -> Value -> Value -> list Value -> Prop) : Prop :=
  key_kept f (Z.of_nat g) blocked.

(* 2: where the step, given the answers before the check, asks it, and its answer is blocked, the step's answer is `denied`. *)
Definition gate_denies (f : Step) (g : nat) (blocked : Runtime -> Value -> Value -> Value -> list Value -> Prop) : Prop :=
  forall rt input session injected answers c,
    (Z.of_nat g < hydra.core.lib.lists.length answers)%Z -> f rt input session injected (List.firstn g answers) = Next_Call c ->
    call_atom c = "Permissions" -> call_action c = "Permitted" ->
    blocked rt input session injected answers -> f rt input session injected answers = Next_Refuse "denied".

(* 3: before the check's answer is among the answers the step makes only the session's check or a permission check, or refuses. *)
Definition gate_first (f : Step) (g : nat) : Prop :=
  forall rt input session injected answers,
    (hydra.core.lib.lists.length answers <= Z.of_nat g)%Z ->
    match f rt input session injected answers with
    | Next_Call c => (call_atom c = "Session" /\ call_action c = "Validate") \/ (call_atom c = "Permissions" /\ call_action c = "Permitted")
    | Next_Each _ => False
    | Next_Answer _ => False
    | _ => True
    end.

(* The action's own work: a call that is neither the session's check nor a permission check, a call for each record, the answer. *)
Definition guarded (n : Next) : Prop :=
  match n with
  | Next_Call c => ~ (call_atom c = "Session" /\ call_action c = "Validate") /\ ~ (call_atom c = "Permissions" /\ call_action c = "Permitted")
  | Next_Each _ | Next_Answer _ => True
  | _ => False
  end.

(* 4: wherever the step does the action's own work, the step on the answers before `g` asks the permission check for the
   subject and the scope named. *)
Definition gate_asks (f : Step) (g : nat) (subject scope : Runtime -> Value -> list Value -> Value) : Prop :=
  forall rt input session injected answers, guarded (f rt input session injected answers) ->
    exists c0, f rt input session injected (List.firstn g answers) = Next_Call c0 /\ call_atom c0 = "Permissions" /\
      call_action c0 = "Permitted" /\ call_args c0 = [subject rt input answers; scope rt input answers].

(* The proofs. `ends_proof` is key_form.v's: a step that refuses where an answer says so. *)
Ltac ends_proof := unfold gate_ends; key_proof.

Ltac first_proof :=
  hnf; intros rt input session injected answers Hlen;
  lazymatch goal with |- match ?g with _ => _ end => let h := head_of g in unfold h end;
  cbv beta;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not,
         hydra.core.lib.equality.equal;
  cbv beta zeta iota;
  repeat (match goal with
          | |- context [if ?b then _ else _] => key_split b
          end; cbn [andb orb negb] in *;
          try (cbn; first [ left; split; reflexivity | right; split; reflexivity | exact I ]); try solve [no_branch]).

Ltac denies_proof :=
  unfold gate_denies; intros rt input session injected answers c Hl Hf Ha Hb Hbl;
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

Ltac asks_proof :=
  hnf; intros rt input session injected answers Hg;
  destruct (_ rt input session injected answers) eqn:Hf in Hg; try contradiction;
  lazymatch type of Hf with ?g = _ => let h := head_of g in
    unfold h in Hf |- * end;
  cbv beta in Hf |- *;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal in Hf |- *;
  cbv beta zeta iota in Hf |- *;
  repeat (match type of Hf with context [if ?b then _ else _] => key_split b end; cbn [andb orb negb] in Hf; try (discriminate Hf);
          try (injection Hf as <-; cbn in Hg;
            try (match type of Hg with _ /\ _ => let Hg1 := fresh "Hg" in let Hg2 := fresh "Hg" in destruct Hg as [Hg1 Hg2]; exfalso;
                   first [(apply Hg1; split; reflexivity) | (apply Hg2; split; reflexivity)] end)));
  lazymatch goal with |- context [List.firstn ?p answers] =>
    let L := fresh "L" in
    assert (L : (Z.of_nat p < hydra.core.lib.lists.length answers)%Z) by (hydra_facts; lia);
    rewrite !(len_firstn p answers L); gt_eval; cbv iota;
    rewrite ?(at_firstn p) by (cbn; lia);
    repeat match goal with E : ?b = _ |- context [if ?b then _ else _] => rewrite E; cbn [andb orb negb]; cbv iota end;
    repeat match goal with E : ?b = _ |- context [?b] => rewrite E; cbn [andb orb negb]; cbv iota end;
    eexists; split; [reflexivity|]; repeat split; try reflexivity
  end.
