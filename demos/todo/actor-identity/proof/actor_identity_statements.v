(* Generated from library/atoms/actor-identity.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.actor_identity_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.

(* Operation 6: IF action reference EQUALS blank THEN [Attest] MUST answer invalid-request. *)
Definition operation_6 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* Operation 6: action reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actionRef = true ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_InvalidRequest tt).

(* Operation 7: IF actor reference EQUALS blank THEN [Attest] MUST answer invalid-request. *)
Definition operation_7 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* Operation 7: actor reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actorRef = true ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_InvalidRequest tt).

(* Operation 8: IF the credential EQUALS blank THEN [Attest] MUST answer invalid-request. *)
Definition operation_8 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* Operation 8: the credential EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt credential = true ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_InvalidRequest tt).

(* Operation 9: IF registry answer EQUALS material AND credential check EQUALS failed THEN [Attest] MUST answer invalid-credential. *)
Definition operation_9 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* not Operation 6: action reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actionRef = false ->
    (* not Operation 7: actor reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actorRef = false ->
    (* not Operation 8: the credential EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt credential = false ->
    (* not Operation 37: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length actionRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actorRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length credential) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the action ref is malformed OR the actor ref is malformed OR the credential is malformed *)
    grace.actor_identity_seam.runtime_isMalformed rt actionRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt actorRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt credential = false ->
    (* not Operation 33: registry answer EQUALS unreachable *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_Unreachable tt) ->
    (* not Operation 40: registry answer EQUALS material AND credential check EQUALS unavailable *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Unavailable tt)) ->
    (* Operation 9: registry answer EQUALS material AND credential check EQUALS failed *)
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) ->
    grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Failed tt) ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_InvalidCredential tt).

(* Operation 31: IF registry answer EQUALS unknown-actor THEN [Attest] MUST answer invalid-credential. *)
Definition operation_31 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* not Operation 6: action reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actionRef = false ->
    (* not Operation 7: actor reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actorRef = false ->
    (* not Operation 8: the credential EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt credential = false ->
    (* not Operation 37: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length actionRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actorRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length credential) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the action ref is malformed OR the actor ref is malformed OR the credential is malformed *)
    grace.actor_identity_seam.runtime_isMalformed rt actionRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt actorRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt credential = false ->
    (* not Operation 33: registry answer EQUALS unreachable *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_Unreachable tt) ->
    (* not Operation 40: registry answer EQUALS material AND credential check EQUALS unavailable *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Unavailable tt)) ->
    (* Operation 31: registry answer EQUALS unknown-actor *)
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_UnknownActor tt) ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_InvalidCredential tt).

(* Operation 33: IF registry answer EQUALS unreachable THEN [Attest] MUST answer registry-unavailable. *)
Definition operation_33 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* not Operation 6: action reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actionRef = false ->
    (* not Operation 7: actor reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actorRef = false ->
    (* not Operation 8: the credential EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt credential = false ->
    (* not Operation 37: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length actionRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actorRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length credential) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the action ref is malformed OR the actor ref is malformed OR the credential is malformed *)
    grace.actor_identity_seam.runtime_isMalformed rt actionRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt actorRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt credential = false ->
    (* Operation 33: registry answer EQUALS unreachable *)
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Unreachable tt) ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_RegistryUnavailable tt).

(* Operation 36: IF a revocation status names the credential revoked THEN [Attest] MUST answer invalid-credential. *)
Definition operation_36 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* not Operation 6: action reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actionRef = false ->
    (* not Operation 7: actor reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actorRef = false ->
    (* not Operation 8: the credential EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt credential = false ->
    (* not Operation 37: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length actionRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actorRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length credential) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the action ref is malformed OR the actor ref is malformed OR the credential is malformed *)
    grace.actor_identity_seam.runtime_isMalformed rt actionRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt actorRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt credential = false ->
    (* not Operation 33: registry answer EQUALS unreachable *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_Unreachable tt) ->
    (* not Operation 40: registry answer EQUALS material AND credential check EQUALS unavailable *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Unavailable tt)) ->
    (* Operation 36: a revocation status names the credential revoked *)
    (exists from : string, grace.actor_identity_seam.read_revocationStatusRevokedFrom reads = Some from /\ hydra.core.lib.ordering.lt (grace.actor_identity_seam.runtime_instantKey rt (grace.actor_identity_seam.read_now reads)) (grace.actor_identity_seam.runtime_instantKey rt from) = false) ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_InvalidCredential tt).

(* Operation 37: IF a string input EXCEEDS the string cap THEN [Attest] MUST answer invalid-request. *)
Definition operation_37 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* Operation 37: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length actionRef) > (grace.actor_identity_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length actorRef) > (grace.actor_identity_seam.runtime_stringCap rt))%Z) \/ ((Z.of_nat (String.length credential) > (grace.actor_identity_seam.runtime_stringCap rt))%Z) ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_InvalidRequest tt).

(* Operation 40: IF registry answer EQUALS material AND credential check EQUALS unavailable THEN [Attest] MUST answer mechanism-unavailable. *)
Definition operation_40 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* not Operation 6: action reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actionRef = false ->
    (* not Operation 7: actor reference EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt actorRef = false ->
    (* not Operation 8: the credential EQUALS blank *)
    grace.actor_identity_seam.runtime_isBlank rt credential = false ->
    (* not Operation 37: a string input EXCEEDS the string cap *)
    ((Z.of_nat (String.length actionRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length actorRef) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) /\ ((Z.of_nat (String.length credential) <= (grace.actor_identity_seam.runtime_stringCap rt))%Z) ->
    (* not Execution Contract Input 3: the action ref is malformed OR the actor ref is malformed OR the credential is malformed *)
    grace.actor_identity_seam.runtime_isMalformed rt actionRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt actorRef = false ->
    grace.actor_identity_seam.runtime_isMalformed rt credential = false ->
    (* not Operation 33: registry answer EQUALS unreachable *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_Unreachable tt) ->
    (* Operation 40: registry answer EQUALS material AND credential check EQUALS unavailable *)
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) ->
    grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Unavailable tt) ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inl (grace.actor_identity_seam.AttestRejection_MechanismUnavailable tt).
