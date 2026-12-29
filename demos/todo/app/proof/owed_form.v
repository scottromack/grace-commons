(* What the follow-up rows of the owed calls are proved with (unit `proof: every call a bond owes is made once, and no other`, step 4).

   gen/shared_todo_owed.ts holds the calls the bonds owe after a call (Bonds Term owed call). Its follow-up rows are printed again as
   `grace.shared_todo_owed` (tools/grace/lower_app.py --step-rocq, by stock Hydra): for each call a follow-up offer names under after,
   a function of the runtime, the app action and the answer that gives the calls owed after that answer, read from the same rows.
   shared_todo_owed_statements.v says, of each, what the bond lines say it owes (Follow-up 1, Follow-up 2, Follow-up 8, Key 22), and
   shared_todo_owed_proofs.v proves each by `owed_proof` below. The runner takes the owed function as an argument (runner_form.v's
   `all_owed_once` holds of any), so what these statements say of these two rows is what the runner owes after them.

   `owed_proof` rests on one trusted statement, equality.v's `equal_string` (what `equal` means on strings): a person reads it. *)
Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import hydra.lib.base hydra.core.lib.equality hydra.core.lib.logic.
Require Import grace.shared_todo_seam grace.shared_todo_runner grace.shared_todo_owed.
Require Import equality.
Import ListNotations.
Open Scope string_scope.

(* an owed call that is a follow-up call, and one that is a referential integrity check *)
Definition is_follow_up (o : Owed) : bool := match owed_tag o with Tag_FollowUp _ => true | _ => false end.
Definition is_check (o : Owed) : bool := match owed_tag o with Tag_Check _ => true | _ => false end.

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
