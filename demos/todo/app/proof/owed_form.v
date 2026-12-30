(* What the whole table of owed calls is proved with (units `proof: every call a bond owes is made once, and no other`, step 4, and `proof: the
   whole table of owed calls is one printed function, and the app runs it`).

   The calls the bonds owe after a call (Bonds Term owed call) are one printed function, `owedAfter` of `grace.shared_todo_owing`
   (tools/grace/lower_app.py --step and --step-rocq, by stock Hydra, to TypeScript as gen/shared_todo_owing.ts, which app.ts calls, and
   to Rocq): of the atom, the action, the app action, the inputs and the answer, the functions of the three actions that end a key (Key 3),
   the two a follow-up offer names (Follow-up 1) and nothing for any other call. shared_todo_owed_statements.v says, of each, what the
   bond lines say it owes (Key 3, Key 22, Follow-up 1, Follow-up 2, Follow-up 8), and shared_todo_owed_proofs.v proves each by a tactic
   below. The runner takes the owed function as an argument (runner_form.v's `all_owed_once` holds of any), so what these statements say of
   the table is what the runner owes after it.

   `owed_proof` and `owed_dispatch` rest on one trusted statement, equality.v's `equal_string` (what `equal` means on strings): a person
   reads it. What the runtime's `ordered` does (the keys in code-point order, each once) is the runtime's own, and is not proved: the
   statements read the keys as the list it gives. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.logic.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_owing.
Require Import equality.
Import ListNotations.
Open Scope string_scope.

(* an owed call that is a follow-up call, one that is a referential integrity check, and one that is an on end call *)
Definition is_follow_up (o : Owed) : bool := match owed_tag o with Tag_FollowUp _ => true | _ => false end.
Definition is_check (o : Owed) : bool := match owed_tag o with Tag_Check _ => true | _ => false end.
Definition is_on_end (o : Owed) : bool := match owed_tag o with Tag_OnEnd _ => true | _ => false end.

(* The row is read by running it: the answer's tag is the one a hypothesis names, or not; the app action is a literal. *)
Ltac owed_proof :=
  intros; try unfold owedAfterCredentialVerify; try unfold owedAfterInvitationAccept;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.equality.equal;
  repeat match goal with
  | H : runtime_tagOf ?rt ?a = ?s |- context [ @hydra_eq string (runtime_tagOf ?rt ?a) ?s ] => rewrite equal_string, H, String.eqb_refl
  | H : runtime_tagOf ?rt ?a <> ?s |- context [ @hydra_eq string (runtime_tagOf ?rt ?a) ?s ] =>
      rewrite equal_string; destruct (String.eqb_spec (runtime_tagOf rt a) s) as [E|]; [exfalso; apply H, E|]
  end;
  rewrite ?equal_string; cbn; try reflexivity.

(* The on end functions (Bonds Key 3): a call owed for each key, a list of lists of calls made one after another. *)
Ltac owed_end_unfold := cbn; unfold hydra.core.lib.lists.concat, hydra.core.lib.lists.map; cbn.
Ltac owed_end_equal := owed_end_unfold; rewrite ?map_app, ?map_map; reflexivity.
Ltac owed_end_key xs i := owed_end_unfold; destruct (nth_error xs i); rewrite ?map_app, ?map_map; reflexivity.
Ltac owed_end_none H := owed_end_unfold; rewrite H; cbn; reflexivity.
Lemma forallb_map_on_end : forall {A : Type} (f : A -> Owed) (l : list A), (forall a, is_on_end (f a) = true) -> forallb is_on_end (map f l) = true.
Proof. intros A f l H. induction l; cbn; [reflexivity|]. rewrite H, IHl. reflexivity. Qed.
Ltac owed_end_on_end :=
  owed_end_unfold; rewrite ?forallb_app;
  repeat (apply andb_true_intro; split); try (apply forallb_map_on_end; intros; reflexivity); try reflexivity.

(* The table, one function over the atom, the action, the app action, the inputs and the answer: a name is read by running the equality of
   texts, a literal against a literal by computing it and a variable against a literal by cases. *)
Ltac owed_dispatch :=
  intros; unfold owedAfter, owedUnnamed;
  unfold hydra.core.lib.logic.ifElse, hydra.core.lib.logic.and, hydra.core.lib.logic.or, hydra.core.lib.logic.not, hydra.core.lib.equality.equal;
  repeat rewrite equal_string;
  repeat match goal with
  | |- context [ String.eqb (String ?a ?b) (String ?c ?d) ] =>
      let r := eval vm_compute in (String.eqb (String a b) (String c d)) in change (String.eqb (String a b) (String c d)) with r
  | |- context [ String.eqb ?a ?s ] =>
      let E := fresh "E" in destruct (String.eqb a s) eqn:E;
      [ apply String.eqb_eq in E; try subst | apply String.eqb_neq in E ]
  end;
  cbv iota beta; try reflexivity; try (exfalso; congruence).
(* a call the table does not name: the pair is one of those it names, or the call owes nothing *)
Ltac owed_dispatch_other :=
  intros; owed_dispatch;
  (exfalso; match goal with H : ~ In _ _ |- _ => apply H; cbn; repeat first [ left; reflexivity | right ] end).
