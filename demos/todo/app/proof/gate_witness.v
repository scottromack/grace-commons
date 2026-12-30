(* The witnesses of the gate promises (unit `proof: the permission gate proved in Rocq (Shared Todo)`, steps 4 and 5). A promise
   about every step function is true of a step that never asks the check, or never goes on; and a planted bug is shown false
   only by inputs and answers on which it fails. Both need the one small world key_witness.v's `W` is, with one change: a join
   of values is their strings joined with `|`, so that two scopes are two strings. The answers a witness gives are a hint Rocq checks by
   running the step on them. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals hydra.core.lib.ordering.
Require Import grace.shared_todo_seam grace.shared_todo_service equality refusal_form key_form key_witness gate_form.
Import ListNotations. Open Scope string_scope.

Definition G (names : bool) : Runtime := {|
  runtime_tagOf := fun v => v; runtime_valueOf := fun v => v;
  runtime_field := fun r v => if names then r else v; runtime_omitted := fun r v => if names then r else v;
  runtime_text := fun s => s; runtime_arm := fun s => s;
  runtime_isText := fun _ => true; runtime_isWhole := fun _ => true; runtime_same := String.eqb;
  runtime_filter := fun _ _ => "x"; runtime_items := fun v => [v]; runtime_dropSuffix := fun _ v => v;
  runtime_isAbsent := fun v => String.eqb v "absent"; runtime_isBlank := fun _ => false; runtime_join := fun l => String.concat "|" l;
  runtime_find := fun _ a key => if String.eqb a key then a else "absent";
  runtime_seconds := fun _ => "secs"; runtime_wholeSeconds := fun _ => "secs"; runtime_beforeLast := fun _ v => v; runtime_afterLast := fun _ v => v;
  runtime_record := fun _ _ => "x"; runtime_listOf := fun _ => "x"; runtime_once := fun vs => vs; runtime_ordered := fun vs => vs; runtime_precedes := fun _ _ => true; runtime_number := fun _ => "x"; runtime_truth := fun _ => "x"; runtime_blank := "none"; runtime_nothing := "absent"; runtime_noExpiry := "never"; runtime_normalizedEmail := fun v => v;
  runtime_trimmed := fun v => v; runtime_domainOf := fun v => v; runtime_inValidEmails := fun _ => false;
  runtime_longerThan := fun _ _ => false; runtime_shorterThan := fun _ _ => false |}.

(* The check is asked: some inputs and answers make the step ask it, with the answers before it. *)
Definition check_made (f : Step) (g : nat) : Prop :=
  exists rt input session injected answers c, hydra.core.lib.lists.length answers = Z.of_nat g /\
    f rt input session injected answers = Next_Call c /\ call_atom c = "Permissions" /\ call_action c = "Permitted".
Ltac made_check names ans :=
  lazymatch goal with |- check_made ?f _ =>
    exists (G names), "x", "x", "x", ans; eexists; split; [vm_compute; reflexivity|]; split;
    [let h := head_of f in settle h; reflexivity | vm_compute; split; reflexivity] end.

(* The step goes on: some answers, the check's among them and not blocked, make the step do the action's own work. *)
Definition goes_on (f : Step) (g : nat) (blocked : Runtime -> Value -> Value -> Value -> list Value -> Prop) : Prop :=
  exists rt input session injected answers, (Z.of_nat g < hydra.core.lib.lists.length answers)%Z /\
    ~ blocked rt input session injected answers /\ guarded (f rt input session injected answers).
Ltac go_on names ans :=
  lazymatch goal with |- goes_on ?f _ _ =>
    exists (G names), "x", "x", "x", ans; split; [vm_compute; reflexivity|]; split;
    [cbv beta; let Hb := fresh "Hb" in intro Hb; vm_compute in Hb; first [exact (Hb eq_refl) | discriminate Hb] |
     let h := head_of f in settle h; split; intros [H1 H2]; first [discriminate H1 | discriminate H2]] end.

Ltac not_equal := let Hc := fresh "Hc" in intro Hc; discriminate Hc.

(* A planted bug is false: the negation of the statement it fails, by inputs and answers it fails on. *)
Ltac refute_ends names ans :=
  lazymatch goal with |- ~ gate_ends ?f ?g ?abs =>
    intros H; unfold gate_ends in H; let h := head_of f in
    assert (Hn : (Z.of_nat g < hydra.core.lib.lists.length ans)%Z) by (vm_compute; reflexivity);
    assert (Ha : abs (G names) "x" "x" "x" ans) by (cbv beta; vm_compute; first [reflexivity | not_equal]);
    pose proof (H (G names) "x" "x" "x" ans Hn Ha) as HH; unfold is_refusal in HH; settle_in HH h; contradiction end.
Ltac refute_first names ans :=
  lazymatch goal with |- ~ gate_first ?f ?g =>
    intros H; let h := head_of f in
    assert (Hn : (hydra.core.lib.lists.length ans <= Z.of_nat g)%Z) by (vm_compute; not_equal);
    pose proof (H (G names) "x" "x" "x" ans Hn) as HH; settle_in HH h;
    first [contradiction | (destruct HH as [[H1 H2] | [H1 H2]]; first [discriminate H1 | discriminate H2])] end.
Ltac refute_asks names ans :=
  lazymatch goal with |- ~ gate_asks ?f ?g _ _ =>
    intros H; let h := head_of f in
    edestruct (H (G names) "x" "x" "x" ans) as (c0 & E & Ha & Hb & Hargs);
    [ settle h; split; intros [H1 H2]; first [discriminate H1 | discriminate H2]
    | revert E Ha Hb Hargs; cbn [firstn]; settle h; intros E Ha Hb Hargs; injection E as <-;
      vm_compute in Ha, Hb, Hargs; first [discriminate Ha | discriminate Hb | congruence] ] end.
