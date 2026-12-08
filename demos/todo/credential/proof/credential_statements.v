(* Generated from library/atoms/credential.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.credential_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.credential grace.credential_seam grace.credential_service.

(* Operation 27, for [Rotate]: IF no credential EXISTS for the credential id THEN a transitioning write MUST answer not-known. *)
Definition operation_27_rotate : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string),
    (* Operation 27: no credential EXISTS for the credential id *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) (grace.credential_seam.read_credentials reads) ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inl (grace.credential_seam.RotateRejection_NotKnown tt).

(* Operation 27, for [Revoke]: IF no credential EXISTS for the credential id THEN a transitioning write MUST answer not-known. *)
Definition operation_27_revoke : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string),
    (* Operation 27: no credential EXISTS for the credential id *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) (grace.credential_seam.read_credentials reads) ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inl (grace.credential_seam.RevokeRejection_NotKnown tt).

(* Operation 1: IF principal reference EQUALS blank THEN [Register] MUST answer invalid-request. *)
Definition operation_1 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* Operation 1: principal reference EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt principalRef = true ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* Operation 2: IF credential material IS IN the empty materials THEN [Register] MUST answer invalid-request. *)
Definition operation_2 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* Operation 2: credential material IS IN the empty materials *)
    grace.credential_seam.runtime_inEmptyMaterial rt credentialMaterial = true ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* Operation 3: IF credential type EQUALS blank THEN [Register] MUST answer invalid-request. *)
Definition operation_3 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* Operation 3: credential type EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt credentialType = true ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* Operation 4: IF the credential type names no derivation function THEN [Register] MUST answer invalid-request. *)
Definition operation_4 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* Operation 4: the credential type names no derivation function *)
    grace.credential_seam.read_derivationFunction reads = (grace.credential_seam.DerivationFunction_NoFunction tt) ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* Operation 5: IF now DOES NOT PRECEDE a supplied expiry instant THEN [Register] MUST answer invalid-request. *)
Definition operation_5 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* Operation 5: now DOES NOT PRECEDE a supplied expiry instant *)
    grace.credential_seam.runtime_isBlank rt expiresAt = false /\ expiresAt <> (grace.credential_seam.runtime_noExpiry rt) /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt expiresAt) = false ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* Operation 6: IF an effective-active credential EXISTS for the pair THEN [Register] MUST answer duplicate-active-credential. *)
Definition operation_6 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* not Operation 1: principal reference EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt principalRef = false ->
    (* not Operation 2: credential material IS IN the empty materials *)
    grace.credential_seam.runtime_inEmptyMaterial rt credentialMaterial = false ->
    (* not Operation 3: credential type EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt credentialType = false ->
    (* not Operation 4: the credential type names no derivation function *)
    grace.credential_seam.read_derivationFunction reads <> (grace.credential_seam.DerivationFunction_NoFunction tt) ->
    (* not Operation 5: now DOES NOT PRECEDE a supplied expiry instant *)
    ~ (grace.credential_seam.runtime_isBlank rt expiresAt = false /\ expiresAt <> (grace.credential_seam.runtime_noExpiry rt) /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt expiresAt) = false) ->
    (* not Operation 66: the derivation function refuses the credential material *)
    grace.credential_seam.read_derivationFunction reads <> (grace.credential_seam.DerivationFunction_Refused tt) ->
    (* not Operation 80: a supplied expiry instant is malformed *)
    grace.credential_seam.runtime_isMalformed rt expiresAt = false ->
    (* not String 7: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length credentialType) <= (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    (* not Execution Contract Input 3: the principal ref is malformed OR the credential material is malformed OR the credential type is malformed *)
    grace.credential_seam.runtime_isMalformed rt principalRef = false ->
    grace.credential_seam.runtime_isMalformed rt credentialMaterial = false ->
    grace.credential_seam.runtime_isMalformed rt credentialType = false ->
    (* Operation 6: an effective-active credential EXISTS for the pair *)
    (exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_DuplicateActiveCredential tt).

(* Operation 66: IF the derivation function refuses the credential material THEN [Register] MUST answer invalid-request. *)
Definition operation_66 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* Operation 66: the derivation function refuses the credential material *)
    grace.credential_seam.read_derivationFunction reads = (grace.credential_seam.DerivationFunction_Refused tt) ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* Operation 80: IF a supplied expiry instant is malformed THEN [Register] MUST answer invalid-request (Execution Contract Input 1). *)
Definition operation_80 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* Operation 80: a supplied expiry instant is malformed *)
    grace.credential_seam.runtime_isMalformed rt expiresAt = true ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* Operation 28: IF no effective-active credential EXISTS for the credential id THEN [Rotate] MUST answer not-active. *)
Definition operation_28 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* Operation 28: no effective-active credential EXISTS for the credential id *)
    ~ (grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inl (grace.credential_seam.RotateRejection_NotActive tt).

(* Operation 31: IF new credential material IS IN the empty materials THEN [Rotate] MUST answer invalid-request. *)
Definition operation_31 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 28: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* not Operation 65: a credential beside the credential id is effective-active for the pair *)
    ~ (exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_credentialId o <> grace.credential.credential_credentialId credential /\ grace.credential.credential_principalRef o = grace.credential.credential_principalRef credential /\ grace.credential.credential_credentialType o = grace.credential.credential_credentialType credential /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    (* Operation 31: new credential material IS IN the empty materials *)
    grace.credential_seam.runtime_inEmptyMaterial rt newCredentialMaterial = true ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inl (grace.credential_seam.RotateRejection_InvalidRequest tt).

(* Operation 63: IF now DOES NOT PRECEDE a supplied expiry instant THEN [Rotate] MUST answer invalid-request. *)
Definition operation_63 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 28: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* not Operation 65: a credential beside the credential id is effective-active for the pair *)
    ~ (exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_credentialId o <> grace.credential.credential_credentialId credential /\ grace.credential.credential_principalRef o = grace.credential.credential_principalRef credential /\ grace.credential.credential_credentialType o = grace.credential.credential_credentialType credential /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    (* Operation 63: now DOES NOT PRECEDE a supplied expiry instant *)
    grace.credential_seam.runtime_isBlank rt expiresAt = false /\ expiresAt <> (grace.credential_seam.runtime_noExpiry rt) /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt expiresAt) = false ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inl (grace.credential_seam.RotateRejection_InvalidRequest tt).

(* Operation 65: IF a credential beside the credential id is effective-active for the pair THEN [Rotate] MUST answer not-active. *)
Definition operation_65 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* Operation 65: a credential beside the credential id is effective-active for the pair *)
    (exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_credentialId o <> grace.credential.credential_credentialId credential /\ grace.credential.credential_principalRef o = grace.credential.credential_principalRef credential /\ grace.credential.credential_credentialType o = grace.credential.credential_credentialType credential /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inl (grace.credential_seam.RotateRejection_NotActive tt).

(* Operation 67: IF the derivation function refuses the new credential material THEN [Rotate] MUST answer invalid-request. *)
Definition operation_67 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 28: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* not Operation 65: a credential beside the credential id is effective-active for the pair *)
    ~ (exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_credentialId o <> grace.credential.credential_credentialId credential /\ grace.credential.credential_principalRef o = grace.credential.credential_principalRef credential /\ grace.credential.credential_credentialType o = grace.credential.credential_credentialType credential /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    (* Operation 67: the derivation function refuses the new credential material *)
    grace.credential_seam.read_derivationFunction reads = (grace.credential_seam.DerivationFunction_Refused tt) ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inl (grace.credential_seam.RotateRejection_InvalidRequest tt).

(* Operation 81: IF a supplied expiry instant is malformed THEN [Rotate] MUST answer invalid-request (Execution Contract Input 1). *)
Definition operation_81 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 28: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* not Operation 65: a credential beside the credential id is effective-active for the pair *)
    ~ (exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_credentialId o <> grace.credential.credential_credentialId credential /\ grace.credential.credential_principalRef o = grace.credential.credential_principalRef credential /\ grace.credential.credential_credentialType o = grace.credential.credential_credentialType credential /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    (* Operation 81: a supplied expiry instant is malformed *)
    grace.credential_seam.runtime_isMalformed rt expiresAt = true ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inl (grace.credential_seam.RotateRejection_InvalidRequest tt).

(* Operation 29: IF no effective-active credential EXISTS for the credential id THEN [Revoke] MUST answer already-terminal. *)
Definition operation_29 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* Operation 29: no effective-active credential EXISTS for the credential id *)
    ~ (grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inl (grace.credential_seam.RevokeRejection_AlreadyTerminal tt).

(* Operation 32: IF revoked by reference EQUALS blank THEN [Revoke] MUST answer invalid-request. *)
Definition operation_32 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 29: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* Operation 32: revoked by reference EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt revokedByRef = true ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inl (grace.credential_seam.RevokeRejection_InvalidRequest tt).

(* Operation 33: IF reason EQUALS blank THEN [Revoke] MUST answer invalid-request. *)
Definition operation_33 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 29: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* Operation 33: reason EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt reason = true ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inl (grace.credential_seam.RevokeRejection_InvalidRequest tt).

(* String 7: IF a string input EXCEEDS the length bound THEN [Register] MUST answer invalid-request. *)
Definition string_7 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* String 7: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) > (grace.credential_seam.runtime_lengthBound rt))%Z) \/ ((Z.of_nat (String.length credentialType) > (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inl (grace.credential_seam.RegisterRejection_InvalidRequest tt).

(* String 9: IF a string input EXCEEDS the length bound THEN [Revoke] MUST answer invalid-request. *)
Definition string_9 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 29: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* String 9: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length credentialId) > (grace.credential_seam.runtime_lengthBound rt))%Z) \/ ((Z.of_nat (String.length revokedByRef) > (grace.credential_seam.runtime_lengthBound rt))%Z) \/ ((Z.of_nat (String.length reason) > (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inl (grace.credential_seam.RevokeRejection_InvalidRequest tt).
