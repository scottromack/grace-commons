(* Generated from library/atoms/actor-identity.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.actor_identity_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.

(* Operation 1: [Attest] MUST record the proof the deployment supplies at the seam. *)
Definition operation_1 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* an admitted call *)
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
    (* not Operation 9: registry answer EQUALS material AND credential check EQUALS failed *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Failed tt)) ->
    (* not Operation 31: registry answer EQUALS unknown-actor *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_UnknownActor tt) ->
    (* not Operation 36: a revocation status names the credential revoked *)
    ~ (exists from : string, grace.actor_identity_seam.read_revocationStatusRevokedFrom reads = Some from /\ hydra.core.lib.ordering.lt (grace.actor_identity_seam.runtime_instantKey rt (grace.actor_identity_seam.read_now reads)) (grace.actor_identity_seam.runtime_instantKey rt from) = false) ->
    exists out : grace.actor_identity_seam.AttestOutcome,
      grace.actor_identity_service.attest rt reads actionRef actorRef credential = inr out /\
      (* Operation 1: the call writes exactly one attestation, carrying the proof it is given *)
      List.length (List.filter (fun w => match w with grace.actor_identity_seam.Write_Record _ => true | _ => false end) (grace.actor_identity_seam.attestOutcome_writes out)) = 1 /\
      (forall w : grace.actor_identity.Attestation, In (grace.actor_identity_seam.Write_Record w) (grace.actor_identity_seam.attestOutcome_writes out) -> grace.actor_identity.attestation_proof w = (grace.actor_identity_seam.read_proof reads)).

(* Operation 2: [Attest] MUST record EXACTLY ONE attestation per admitted attest. *)
Definition operation_2 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* an admitted call *)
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
    (* not Operation 9: registry answer EQUALS material AND credential check EQUALS failed *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Failed tt)) ->
    (* not Operation 31: registry answer EQUALS unknown-actor *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_UnknownActor tt) ->
    (* not Operation 36: a revocation status names the credential revoked *)
    ~ (exists from : string, grace.actor_identity_seam.read_revocationStatusRevokedFrom reads = Some from /\ hydra.core.lib.ordering.lt (grace.actor_identity_seam.runtime_instantKey rt (grace.actor_identity_seam.read_now reads)) (grace.actor_identity_seam.runtime_instantKey rt from) = false) ->
    exists out : grace.actor_identity_seam.AttestOutcome,
      grace.actor_identity_service.attest rt reads actionRef actorRef credential = inr out /\
      (* Operation 2: the call writes exactly one attestation *)
      List.length (List.filter (fun w => match w with grace.actor_identity_seam.Write_Record _ => true | _ => false end) (grace.actor_identity_seam.attestOutcome_writes out)) = 1.

(* Operation 3: [Attest] MUST stamp attestation instant from the injected now. *)
Definition operation_3 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* an admitted call *)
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
    (* not Operation 9: registry answer EQUALS material AND credential check EQUALS failed *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Failed tt)) ->
    (* not Operation 31: registry answer EQUALS unknown-actor *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_UnknownActor tt) ->
    (* not Operation 36: a revocation status names the credential revoked *)
    ~ (exists from : string, grace.actor_identity_seam.read_revocationStatusRevokedFrom reads = Some from /\ hydra.core.lib.ordering.lt (grace.actor_identity_seam.runtime_instantKey rt (grace.actor_identity_seam.read_now reads)) (grace.actor_identity_seam.runtime_instantKey rt from) = false) ->
    exists out : grace.actor_identity_seam.AttestOutcome,
      grace.actor_identity_service.attest rt reads actionRef actorRef credential = inr out /\
      (* Operation 3: every attestation the call writes carries the attestation instant it is given, and it writes one at least *)
      (exists w : grace.actor_identity.Attestation, In (grace.actor_identity_seam.Write_Record w) (grace.actor_identity_seam.attestOutcome_writes out)) /\
      (forall w : grace.actor_identity.Attestation, In (grace.actor_identity_seam.Write_Record w) (grace.actor_identity_seam.attestOutcome_writes out) -> grace.actor_identity.attestation_attestedAt w = grace.actor_identity_seam.read_now reads).

(* Operation 38: [Attest] MUST record the action reference the call carries PER Execution Contract Input 4. *)
Definition operation_38 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* an admitted call *)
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
    (* not Operation 9: registry answer EQUALS material AND credential check EQUALS failed *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Failed tt)) ->
    (* not Operation 31: registry answer EQUALS unknown-actor *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_UnknownActor tt) ->
    (* not Operation 36: a revocation status names the credential revoked *)
    ~ (exists from : string, grace.actor_identity_seam.read_revocationStatusRevokedFrom reads = Some from /\ hydra.core.lib.ordering.lt (grace.actor_identity_seam.runtime_instantKey rt (grace.actor_identity_seam.read_now reads)) (grace.actor_identity_seam.runtime_instantKey rt from) = false) ->
    exists out : grace.actor_identity_seam.AttestOutcome,
      grace.actor_identity_service.attest rt reads actionRef actorRef credential = inr out /\
      (* Operation 38: the call writes exactly one attestation, carrying the action reference it is given *)
      List.length (List.filter (fun w => match w with grace.actor_identity_seam.Write_Record _ => true | _ => false end) (grace.actor_identity_seam.attestOutcome_writes out)) = 1 /\
      (forall w : grace.actor_identity.Attestation, In (grace.actor_identity_seam.Write_Record w) (grace.actor_identity_seam.attestOutcome_writes out) -> grace.actor_identity.attestation_actionRef w = actionRef).

(* Operation 39: [Attest] MUST record the actor reference the call carries PER Execution Contract Input 4. *)
Definition operation_39 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string),
    (* an admitted call *)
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
    (* not Operation 9: registry answer EQUALS material AND credential check EQUALS failed *)
    ~ (grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) /\ grace.actor_identity_seam.read_credentialCheck reads = (grace.actor_identity_seam.CredentialCheck_Failed tt)) ->
    (* not Operation 31: registry answer EQUALS unknown-actor *)
    grace.actor_identity_seam.read_registryAnswer reads <> (grace.actor_identity_seam.RegistryAnswer_UnknownActor tt) ->
    (* not Operation 36: a revocation status names the credential revoked *)
    ~ (exists from : string, grace.actor_identity_seam.read_revocationStatusRevokedFrom reads = Some from /\ hydra.core.lib.ordering.lt (grace.actor_identity_seam.runtime_instantKey rt (grace.actor_identity_seam.read_now reads)) (grace.actor_identity_seam.runtime_instantKey rt from) = false) ->
    exists out : grace.actor_identity_seam.AttestOutcome,
      grace.actor_identity_service.attest rt reads actionRef actorRef credential = inr out /\
      (* Operation 39: the call writes exactly one attestation, carrying the actor reference it is given *)
      List.length (List.filter (fun w => match w with grace.actor_identity_seam.Write_Record _ => true | _ => false end) (grace.actor_identity_seam.attestOutcome_writes out)) = 1 /\
      (forall w : grace.actor_identity.Attestation, In (grace.actor_identity_seam.Write_Record w) (grace.actor_identity_seam.attestOutcome_writes out) -> grace.actor_identity.attestation_actorRef w = actorRef).

(* Operation 43: [Mint Actor Id] MUST record EXACTLY ONE actor per admitted call. *)
Definition operation_43 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read),
    (* an admitted call *)
    exists out : grace.actor_identity_seam.MintActorIdOutcome,
      grace.actor_identity_service.mintActorId rt reads = inr out /\
      (* Operation 43: the call writes exactly one actor *)
      List.length (List.filter (fun w => match w with grace.actor_identity_seam.Write_Actor _ => true | _ => false end) (grace.actor_identity_seam.mintActorIdOutcome_writes out)) = 1.
