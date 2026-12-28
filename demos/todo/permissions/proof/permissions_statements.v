(* Generated from library/atoms/permissions.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.permissions_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.permissions grace.permissions_seam grace.permissions_service.

Section AnyBuild.
Variable grant : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.permissions_seam.GrantRejection) (grace.permissions_seam.GrantOutcome).
Variable revoke : forall (_ : grace.permissions_seam.Runtime) , forall (_ : grace.permissions_seam.Read) , forall (_ : string) , (sum) (grace.permissions_seam.RevokeRejection) (grace.permissions_seam.RevokeOutcome).

(* Execution Contract Input 3, for [Grant]: IF the subject ref is malformed OR the action scope is malformed THEN [Grant] MUST answer invalid-request (Execution Contract Input 2 and Input 3). *)
Definition execution_contract_input_3_grant : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* Execution Contract Input 3: the subject ref is malformed OR the action scope is malformed *)
    (grace.permissions_seam.runtime_isMalformed rt subjectRef = true \/ grace.permissions_seam.runtime_isMalformed rt actionScope = true) ->
    grant rt reads subjectRef actionScope = inl (grace.permissions_seam.GrantRejection_InvalidRequest tt).

(* Operation 4: IF subject reference EQUALS blank THEN [Grant] MUST answer invalid-request. *)
Definition operation_4 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* Operation 4: subject reference EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt subjectRef = true ->
    grant rt reads subjectRef actionScope = inl (grace.permissions_seam.GrantRejection_InvalidRequest tt).

(* Operation 5: IF action scope EQUALS blank THEN [Grant] MUST answer invalid-request. *)
Definition operation_5 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* Operation 5: action scope EQUALS blank *)
    grace.permissions_seam.runtime_isBlank rt actionScope = true ->
    grant rt reads subjectRef actionScope = inl (grace.permissions_seam.GrantRejection_InvalidRequest tt).

(* Operation 9: IF no grant EXISTS for the grant id THEN [Revoke] MUST answer not-known. *)
Definition operation_9 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string),
    (* Operation 9: no grant EXISTS for the grant id *)
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) (grace.permissions_seam.read_grants reads) ->
    revoke rt reads grantId = inl (grace.permissions_seam.RevokeRejection_NotKnown tt).

(* Operation 10: IF the grant's status EQUALS revoked THEN [Revoke] MUST answer not-active. *)
Definition operation_10 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string) (before after : list grace.permissions.Grant) (grant : grace.permissions.Grant),
    (* the grant the call addresses: the first of the read's grants that carries the grant id the call carries *)
    grace.permissions_seam.read_grants reads = before ++ grant :: after ->
    Forall (fun r : grace.permissions.Grant => grace.permissions.grant_grantId r <> grantId) before ->
    grace.permissions.grant_grantId grant = grantId ->
    (* not String 8: the grant id is malformed OR the grant id EXCEEDS the string cap *)
    grace.permissions_seam.runtime_isMalformed rt grantId = false ->
    (Z.of_nat (String.length grantId) <= (grace.permissions_seam.runtime_stringCap rt))%Z ->
    (* Operation 10: the grant's status EQUALS revoked *)
    grace.permissions.grant_status grant = (grace.permissions.GrantState_Revoked tt) ->
    revoke rt reads grantId = inl (grace.permissions_seam.RevokeRejection_NotActive tt).

(* String 6: IF a string input EXCEEDS the string cap THEN [Grant] MUST answer invalid-request. *)
Definition string_6 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (subjectRef : string) (actionScope : string),
    (* String 6: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length subjectRef) > (grace.permissions_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length actionScope) > (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    grant rt reads subjectRef actionScope = inl (grace.permissions_seam.GrantRejection_InvalidRequest tt).

(* String 8: IF the grant id is malformed OR the grant id EXCEEDS the string cap THEN [Revoke] MUST answer not-known. *)
Definition string_8 : Prop :=
  forall (rt : grace.permissions_seam.Runtime) (reads : grace.permissions_seam.Read) (grantId : string),
    (* String 8: the grant id is malformed OR the grant id EXCEEDS the string cap *)
    (grace.permissions_seam.runtime_isMalformed rt grantId = true \/ (Z.of_nat (String.length grantId) > (grace.permissions_seam.runtime_stringCap rt))%Z) ->
    revoke rt reads grantId = inl (grace.permissions_seam.RevokeRejection_NotKnown tt).


End AnyBuild.