(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.permissions_service), or any build of the action's type. Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.
Require Import permissions_answer_statements.   (* the invariants the answers take as owed *)

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_grants (rs : list (grace.permissions.Grant)) (w : grace.permissions_seam.Write) : list (grace.permissions.Grant) :=
  match w with
  | grace.permissions_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.permissions.grant_grantId o) (grace.permissions.grant_grantId r))) rs
  | grace.permissions_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.permissions.grant_grantId o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.permissions_seam.Read) (ws : list grace.permissions_seam.Write) : grace.permissions_seam.Read :=
  grace.permissions_seam.Build_Read (grace.permissions_seam.read_now r) (grace.permissions_seam.read_allocatedGrantId r) (List.fold_left put_grants ws (grace.permissions_seam.read_grants r)).

(* Invariant 5.1: Two grants MUST NOT share a grant id. *)
Definition invariant_5_1 (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) : Prop :=
  forall a b : grace.permissions.Grant, In a (grace.permissions_seam.read_grants reads) -> In b (grace.permissions_seam.read_grants reads) -> grace.permissions.grant_grantId a = grace.permissions.grant_grantId b -> a = b.

Section AnyBuild.
Variable grant : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.permissions_seam.GrantRejection) (grace.permissions_seam.GrantOutcome).
Variable revoke : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (grace.permissions_seam.RevokeRejection) (grace.permissions_seam.RevokeOutcome).

(* Invariant 4.2, of [Revoke]: A grant id MUST NOT change. *)
Definition invariant_4_2_unchanging_revoke : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant) (out : grace.permissions_seam.RevokeOutcome),
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    revoke rt reads grantId = inr out ->
    (* every grant the call writes carries the addressed one's value of each field *)
    forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out) -> grace.permissions.grant_grantId w = grace.permissions.grant_grantId grant.

(* Invariant 5.1, kept by [Grant]: Two grants MUST NOT share a grant id. *)
Definition invariant_5_1_kept_by_grant : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string) (out : grace.permissions_seam.GrantOutcome),
    (* the invariant holds of the read *)
    invariant_5_1 rt reads ->
    grant rt reads subjectRef actionScope = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_5_1 rt (after reads (grace.permissions_seam.grantOutcome_writes out)).

(* Invariant 5.1, kept by [Revoke]: Two grants MUST NOT share a grant id. *)
Definition invariant_5_1_kept_by_revoke : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (out : grace.permissions_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_5_1 rt reads ->
    revoke rt reads grantId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_5_1 rt (after reads (grace.permissions_seam.revokeOutcome_writes out)).

(* Invariant 11.1, kept by [Grant]: The active grant set MUST NOT hold two grants over one pair (Identity 7). *)
Definition invariant_11_1_kept_by_grant : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string) (out : grace.permissions_seam.GrantOutcome),
    (* the invariant holds of the read *)
    invariant_11_1 rt reads ->
    grant rt reads subjectRef actionScope = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_11_1 rt (after reads (grace.permissions_seam.grantOutcome_writes out)).

(* Invariant 11.1, kept by [Revoke]: The active grant set MUST NOT hold two grants over one pair (Identity 7). *)
Definition invariant_11_1_kept_by_revoke : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (out : grace.permissions_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_11_1 rt reads ->
    revoke rt reads grantId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_11_1 rt (after reads (grace.permissions_seam.revokeOutcome_writes out)).

(* Invariant 1.1, of [Revoke]: A recorded grant's grant id, subject reference, action scope and grant instant MUST NOT change. *)
Definition invariant_1_1_unchanging_revoke : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant) (out : grace.permissions_seam.RevokeOutcome),
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    revoke rt reads grantId = inr out ->
    (* every grant the call writes carries the addressed one's value of each field *)
    forall w : grace.permissions.Grant, In (grace.permissions_seam.Write_Record w) (grace.permissions_seam.revokeOutcome_writes out) -> grace.permissions.grant_grantId w = grace.permissions.grant_grantId grant /\ grace.permissions.grant_subjectRef w = grace.permissions.grant_subjectRef grant /\ grace.permissions.grant_actionScope w = grace.permissions.grant_actionScope grant /\ grace.permissions.grant_grantedAt w = grace.permissions.grant_grantedAt grant.


End AnyBuild.