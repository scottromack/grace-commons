(* The witnesses of the key promises (unit `proof: the key check asks about the value the write carries`, steps 1d and 5).
   A promise about every step function is true of a step that never makes the call it is about, or whose check can never
   say the parent is absent; and a planted bug is shown false only by an input and answers on which it fails. Both need one
   small world to run a step in, written once here: a value is a string, a field of a value answers its own name (`W true`)
   or the value (`W false`), two values are the same where the strings are, and a find answers the record only where the
   record is the value looked for. Nothing here is a promise about the app: each statement below is printed beside the
   others from the same moves, and the answers a witness gives are a hint Rocq checks by running the step on them. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals hydra.core.lib.ordering.
Require Import grace.shared_todo_seam grace.shared_todo_service equality refusal_form key_form.
Import ListNotations. Open Scope string_scope.

Definition W (names : bool) : Runtime := {|
  runtime_tagOf := fun v => v; runtime_valueOf := fun v => v;
  runtime_field := fun r v => if names then r else v; runtime_omitted := fun r v => if names then r else v;
  runtime_text := fun s => s; runtime_arm := fun s => s;
  runtime_isText := fun _ => true; runtime_isWhole := fun _ => true; runtime_same := String.eqb;
  runtime_filter := fun _ _ => "x"; runtime_items := fun v => [v]; runtime_dropSuffix := fun _ v => v;
  runtime_isAbsent := fun v => String.eqb v "absent"; runtime_isBlank := fun _ => false; runtime_join := fun _ => "x";
  runtime_find := fun _ a key => if String.eqb a key then a else "absent";
  runtime_seconds := fun _ => "secs"; runtime_wholeSeconds := fun _ => "secs"; runtime_beforeLast := fun _ v => v; runtime_afterLast := fun _ v => v;
  runtime_record := fun _ _ => "x"; runtime_listOf := fun _ => "x"; runtime_once := fun vs => vs; runtime_ordered := fun vs => vs; runtime_precedes := fun _ _ => true; runtime_number := fun _ => "x"; runtime_truth := fun _ => "x"; runtime_blank := "none"; runtime_nothing := "absent"; runtime_noExpiry := "never"; runtime_normalizedEmail := fun v => v;
  runtime_trimmed := fun v => v; runtime_domainOf := fun v => v; runtime_inValidEmails := fun _ => false;
  runtime_longerThan := fun _ _ => false; runtime_shorterThan := fun _ _ => false |}.

(* Run a step function on a world and its inputs. *)
Ltac settle h := unfold h; cbv beta;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal, hydra.core.lib.ordering.gt;
  cbn -[hydra_eq hydra_compare Z.compare String.eqb hydra.core.lib.lists.length]; rewrite ?equal_string, ?compare_z; vm_compute.

Ltac settle_in H h := unfold h in H; cbv beta in H;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal, hydra.core.lib.ordering.gt in H;
  cbn -[hydra_eq hydra_compare Z.compare String.eqb hydra.core.lib.lists.length] in H; rewrite ?equal_string, ?compare_z in H; vm_compute in H.

(* Step 1d: the call the promise is about is reached: some inputs and answers make the step make it. *)
Definition reached (f : Runtime -> Value -> Value -> Value -> list Value -> Next) (atom action : string) : Prop :=
  exists rt input session injected answers args, made_by (f rt input session injected answers) atom action args.
Ltac reach names ans :=
  lazymatch goal with |- reached ?f _ _ =>
    exists (W names), "x", "x", "x", ans; eexists; let h := head_of f in settle h; repeat split; try reflexivity; try (left; reflexivity) end.

(* Step 1d: the check can say the parent is absent: some answers, the check's among them at place `p` after the call
   `ckAtom`'s `ckAction` the step makes on the first `p`, make the application's `absent` true. *)
Definition says_absent (f : Runtime -> Value -> Value -> Value -> list Value -> Next) (p : nat) (ckAtom ckAction : string)
  (absent : Runtime -> Value -> Value -> Value -> list Value -> Prop) : Prop :=
  exists rt input session injected answers c, List.length answers = S p /\ f rt input session injected (List.firstn p answers) = Next_Call c /\
    call_atom c = ckAtom /\ call_action c = ckAction /\ absent rt input session injected answers.
Ltac say_absent names ans :=
  lazymatch goal with |- says_absent ?f _ _ _ _ =>
    exists (W names), "x", "x", "x", ans; eexists; split; [reflexivity|]; split; [cbn [firstn]; let h := head_of f in settle h; reflexivity|];
    cbv beta; unfold hydra.core.lib.logic.not; cbn [call_atom call_action]; vm_compute; repeat split; reflexivity end.

(* Step 5: a planted bug is false: the negation of each statement it fails, by an input and answers it fails on. *)
Ltac refute_kept names ans :=
  lazymatch goal with |- ~ key_kept ?f ?p ?abs =>
    intros H; let h := head_of f in
    assert (Hn : (p < hydra.core.lib.lists.length ans)%Z) by (vm_compute; reflexivity);
    assert (Ha : abs (W names) "x" "x" "x" ans) by (cbv beta; unfold hydra.core.lib.logic.not; vm_compute; reflexivity);
    pose proof (H (W names) "x" "x" "x" ans Hn Ha) as HH; unfold is_refusal in HH; settle_in HH h; contradiction end.
Ltac refute_precedes names ans :=
  lazymatch goal with |- ~ key_precedes ?f ?p ?a ?b =>
    intros H; let h := head_of f in
    destruct (H (W names) "x" "x" "x" ans) as [Hc He];
    first [ (assert (HH : (p < hydra.core.lib.lists.length ans)%Z) by (eapply Hc; [settle h; reflexivity | vm_compute; reflexivity | vm_compute; reflexivity]);
             vm_compute in HH; discriminate HH)
          | (assert (HH : (p < hydra.core.lib.lists.length ans)%Z) by (eapply He; [settle h; reflexivity | vm_compute; reflexivity | vm_compute; reflexivity]);
             vm_compute in HH; discriminate HH) ] end.

(* The value-twin and read-twin of the third promise are false on the statement they plant against: a step that asks about
   another value, or another atom's read, fails `key_same` or `key_held` on inputs and answers the step is run on. *)
Ltac refute_same names ans :=
  lazymatch goal with |- ~ key_same ?f ?p _ _ _ _ _ _ =>
    intros H; let h := head_of f in
    edestruct (H (W names) "x" "x" "x" ans) as (c0 & v & E & Ha & Hb & Hr & Hi & Hk);
    [ settle h; repeat split; try reflexivity; try (left; reflexivity)
    | revert E Ha Hb Hr Hi Hk; cbn [firstn]; settle h; intros E Ha Hb Hr Hi Hk; injection E as <-;
      vm_compute in Ha, Hb, Hr, Hi, Hk; first [discriminate Ha | discriminate Hb | discriminate Hr | congruence] ] end.
Ltac refute_held names ans :=
  lazymatch goal with |- ~ key_held ?f ?p _ _ _ _ _ _ =>
    intros H; let h := head_of f in
    edestruct (H (W names) "x" "x" "x" ans) as (c0 & key & E & Ha & Hb & Hr & Hk & Hok);
    [ settle h; repeat split; try reflexivity; try (left; reflexivity)
    | revert E Ha Hb Hr Hk Hok; cbn [firstn]; settle h; intros E Ha Hb Hr Hk Hok; injection E as <-;
      vm_compute in Ha, Hb, Hr, Hk; first [discriminate Ha | discriminate Hb | discriminate Hr | (injection Hk as <-; vm_compute in Hok; discriminate Hok)] ] end.
