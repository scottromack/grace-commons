(* The witnesses over entries (unit `proof: the permission gate is stated over the entries the runner keeps`, step 6): gate_witness.v's,
   for a step that takes entries, and the one world serves the gate's planted bugs and the bond statements' (`refute_bond`). A promise about every step function is true of a step that never asks
   the check, or never goes on; and a planted bug is shown false only by inputs and entries on which it fails. The world is
   gate_witness.v's `G`; the entries a witness gives are the answers it names, each in an entry of its own (`ents`), the way the
   runner keeps the answer of a call that has none to follow it. The answers are a hint Rocq checks by running the step on them. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals hydra.core.lib.ordering.
Require Import Stdlib.micromega.Lia.
Require Import grace.shared_todo_seam grace.shared_todo_runner equality refusal_form key_form key_witness gate_form gate_witness gate_entries_form runner_form.
Import ListNotations. Open Scope string_scope.

Definition ents (ans : list Value) : list Entry := List.map (fun a => Build_Entry [a] []) ans.

(* The check is asked: some inputs and entries make the step ask it alone, with the entries before it. *)
Ltac made_check_e names ans :=
  lazymatch goal with |- check_made_e ?f _ =>
    exists (G names), "x", "x", "x", (ents ans); eexists; split; [vm_compute; reflexivity|]; split;
    [let h := head_of f in settle h; reflexivity | vm_compute; split; reflexivity] end.

(* The action's own work: not a call of the session's check or a permission check alone. *)
Ltac own_work :=
  first [exact I |
    let Hf := fresh "Hf" in intro Hf; inversion Hf as [|? ? Hga Hgz]; destruct Hga as [[Hga Hgb]|[Hga Hgb]]; try (vm_compute in Hga, Hgb); first [discriminate Hga | discriminate Hgb]].

(* The step goes on: some entries, the check's among them and not blocked, make the step do the action's own work. *)
Ltac go_on_e names ans :=
  lazymatch goal with |- goes_on_e ?f _ _ =>
    exists (G names), "x", "x", "x", (ents ans); split; [vm_compute; reflexivity|]; split;
    [cbv beta; let Hb := fresh "Hb" in intro Hb; vm_compute in Hb; first [exact (Hb eq_refl) | discriminate Hb] |
     let h := head_of f in settle h; own_work] end.

(* A planted bug is false: the negation of the statement it fails, by inputs and entries it fails on. *)
Ltac refute_ends_e names ans :=
  lazymatch goal with |- ~ gate_ends_e ?f ?g ?abs =>
    intros H; unfold gate_ends_e in H; let h := head_of f in
    assert (Hn : (Z.of_nat g < hydra.core.lib.lists.length (ents ans))%Z) by (vm_compute; reflexivity);
    assert (Ha : abs (G names) "x" "x" "x" (ents ans)) by (cbv beta; vm_compute; first [reflexivity | not_equal]);
    pose proof (H (G names) "x" "x" "x" (ents ans) Hn Ha) as HH; unfold stops in HH; settle_in HH h; contradiction end.
Ltac refute_first_e names ans :=
  lazymatch goal with |- ~ gate_first_e ?f ?g =>
    intros H; unfold gate_first_e in H; let h := head_of f in
    assert (Hn : (hydra.core.lib.lists.length (ents ans) <= Z.of_nat g)%Z) by (vm_compute; not_equal);
    pose proof (H (G names) "x" "x" "x" (ents ans) Hn) as HH; settle_in HH h;
    first [contradiction | (inversion HH as [|? ? Hga Hgz]; destruct Hga as [[Hga Hgb]|[Hga Hgb]]; try (vm_compute in Hga, Hgb); first [discriminate Hga | discriminate Hgb])] end.
Ltac refute_asks_e names ans :=
  lazymatch goal with |- ~ gate_asks_e ?f ?g _ _ =>
    intros H; unfold gate_asks_e in H; let h := head_of f in
    edestruct (H (G names) "x" "x" "x" (ents ans)) as (c0 & E & Ha & Hb & Hargs);
    [ settle h; own_work
    | revert E Ha Hb Hargs; cbn [firstn]; settle h; intros E Ha Hb Hargs;
      first [discriminate E | (inversion E; subst; vm_compute in Ha, Hb, Hargs; first [discriminate Ha | discriminate Hb | congruence])] ] end.

(* A planted bug of a bond statement is false (runner_form.v's `bond_in_step`): the step, run on the entries named, makes the write the
   statement is about, and no place before it holds a check that read that key and whose answer is not absent. Each place of the entries
   is looked at in turn: the step on the entries before it makes another call than the check, or its answer there is the absent one. *)
Ltac bond_case :=
  match goal with [ Sp : ?g = Plan_Make [_], Ck : _ /\ _, Not : forall a kept, _ |- False ] =>
    let h := head_of g in settle_in Sp h;
    first [ discriminate Sp |
      (inversion Sp; subst; vm_compute in Ck; let A := fresh "A" in let B := fresh "B" in let C := fresh "C" in
         lazymatch type of Ck with _ /\ _ /\ _ => destruct Ck as (A & B & C) | _ /\ _ => destruct Ck as [A B] end;
         first [discriminate A | discriminate B |
           (eapply (Not _ []); [ reflexivity | reflexivity ])]) ] end.
Ltac bond_cases p Lp :=
  first [ (exfalso; vm_compute in Lp; lia) | (destruct p as [|p]; [ bond_case | bond_cases p Lp ]) ].
Ltac refute_bond names ans :=
  unfold bond_in_step; intros H;
  edestruct (H ("x", "x", "x") (ents ans)) as (p & ck & Lp & Sp & Ck & See & Not);
  [ cbv beta iota; lazymatch goal with |- ?g = _ => let h := head_of g in settle h; reflexivity end
  | left; reflexivity
  | vm_compute; repeat split; reflexivity
  | bond_cases p Lp ].
