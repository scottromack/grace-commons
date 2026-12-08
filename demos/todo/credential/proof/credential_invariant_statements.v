(* Generated from library/atoms/credential.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.credential_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.credential grace.credential_seam grace.credential_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_credentials (rs : list (grace.credential.Credential)) (w : grace.credential_seam.Write) : list (grace.credential.Credential) :=
  match w with
  | grace.credential_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.credential.credential_credentialId o) (grace.credential.credential_credentialId r))) rs
  | grace.credential_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.credential.credential_credentialId o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.credential_seam.Read) (ws : list grace.credential_seam.Write) : grace.credential_seam.Read :=
  grace.credential_seam.Build_Read (grace.credential_seam.read_now r) (grace.credential_seam.read_allocatedCredentialId r) (List.fold_left put_credentials ws (grace.credential_seam.read_credentials r)) (grace.credential_seam.read_derivationFunction r) (grace.credential_seam.read_derivedVerifier r) (grace.credential_seam.read_checkFunction r).

(* Invariant 7.1: EVERY rotated credential's successor credential id MUST name a credential. *)
Definition invariant_7_1 (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) : Prop :=
  forall t : grace.credential.Credential, In t (grace.credential_seam.read_credentials reads) -> grace.credential.credential_status t = (grace.credential.CredentialState_Rotated tt) -> exists x : string, grace.credential.credential_successorCredentialId t = Some x /\ exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_credentialId o = x.

(* Invariant 7.2: EVERY rotated credential's successor MUST carry the rotated credential's pair. *)
Definition invariant_7_2 (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) : Prop :=
  forall t : grace.credential.Credential, In t (grace.credential_seam.read_credentials reads) -> grace.credential.credential_status t = (grace.credential.CredentialState_Rotated tt) -> forall x : string, grace.credential.credential_successorCredentialId t = Some x -> forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> grace.credential.credential_credentialId o = x -> grace.credential.credential_principalRef o = grace.credential.credential_principalRef t /\ grace.credential.credential_credentialType o = grace.credential.credential_credentialType t.

(* Invariant 9.1: EVERY revoked credential MUST carry a revoked by reference that DOES NOT EQUAL blank. *)
Definition invariant_9_1 (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) : Prop :=
  forall t : grace.credential.Credential, In t (grace.credential_seam.read_credentials reads) -> grace.credential.credential_status t = (grace.credential.CredentialState_Revoked tt) -> exists x : string, grace.credential.credential_revokedByRef t = Some x /\ grace.credential_seam.runtime_isBlank rt x = false.

(* Invariant 9.2: EVERY revoked credential MUST carry a revocation reason that DOES NOT EQUAL blank. *)
Definition invariant_9_2 (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) : Prop :=
  forall t : grace.credential.Credential, In t (grace.credential_seam.read_credentials reads) -> grace.credential.credential_status t = (grace.credential.CredentialState_Revoked tt) -> exists x : string, grace.credential.credential_revocationReason t = Some x /\ grace.credential_seam.runtime_isBlank rt x = false.

(* Invariant 9.3: EVERY revoked credential MUST carry a revocation instant. *)
Definition invariant_9_3 (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) : Prop :=
  forall t : grace.credential.Credential, In t (grace.credential_seam.read_credentials reads) -> grace.credential.credential_status t = (grace.credential.CredentialState_Revoked tt) -> grace.credential.credential_revokedAt t <> None.

(* Invariant 7.1, kept by [Register]: EVERY rotated credential's successor credential id MUST name a credential. *)
Definition invariant_7_1_kept_by_register : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string) (out : grace.credential_seam.RegisterOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.credential_seam.registerOutcome_writes out)).

(* Invariant 7.1, kept by [Rotate]: EVERY rotated credential's successor credential id MUST name a credential. *)
Definition invariant_7_1_kept_by_rotate : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (out : grace.credential_seam.RotateOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.credential_seam.rotateOutcome_writes out)).

(* Invariant 7.1, kept by [Revoke]: EVERY rotated credential's successor credential id MUST name a credential. *)
Definition invariant_7_1_kept_by_revoke : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (out : grace.credential_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_7_1 rt reads ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_1 rt (after reads (grace.credential_seam.revokeOutcome_writes out)).

(* Invariant 7.2, kept by [Register]: EVERY rotated credential's successor MUST carry the rotated credential's pair. *)
Definition invariant_7_2_kept_by_register : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string) (out : grace.credential_seam.RegisterOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    (* Invariant 7.1 holds of the read too *)
    invariant_7_1 rt reads ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.credential_seam.registerOutcome_writes out)).

(* Invariant 7.2, kept by [Rotate]: EVERY rotated credential's successor MUST carry the rotated credential's pair. *)
Definition invariant_7_2_kept_by_rotate : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (out : grace.credential_seam.RotateOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    (* Invariant 7.1 holds of the read too *)
    invariant_7_1 rt reads ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.credential_seam.rotateOutcome_writes out)).

(* Invariant 7.2, kept by [Revoke]: EVERY rotated credential's successor MUST carry the rotated credential's pair. *)
Definition invariant_7_2_kept_by_revoke : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (out : grace.credential_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_7_2 rt reads ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_7_2 rt (after reads (grace.credential_seam.revokeOutcome_writes out)).

(* Invariant 9.1, kept by [Register]: EVERY revoked credential MUST carry a revoked by reference that DOES NOT EQUAL blank. *)
Definition invariant_9_1_kept_by_register : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string) (out : grace.credential_seam.RegisterOutcome),
    (* the invariant holds of the read *)
    invariant_9_1 rt reads ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_1 rt (after reads (grace.credential_seam.registerOutcome_writes out)).

(* Invariant 9.1, kept by [Rotate]: EVERY revoked credential MUST carry a revoked by reference that DOES NOT EQUAL blank. *)
Definition invariant_9_1_kept_by_rotate : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (out : grace.credential_seam.RotateOutcome),
    (* the invariant holds of the read *)
    invariant_9_1 rt reads ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_1 rt (after reads (grace.credential_seam.rotateOutcome_writes out)).

(* Invariant 9.1, kept by [Revoke]: EVERY revoked credential MUST carry a revoked by reference that DOES NOT EQUAL blank. *)
Definition invariant_9_1_kept_by_revoke : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (out : grace.credential_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_9_1 rt reads ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_1 rt (after reads (grace.credential_seam.revokeOutcome_writes out)).

(* Invariant 9.2, kept by [Register]: EVERY revoked credential MUST carry a revocation reason that DOES NOT EQUAL blank. *)
Definition invariant_9_2_kept_by_register : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string) (out : grace.credential_seam.RegisterOutcome),
    (* the invariant holds of the read *)
    invariant_9_2 rt reads ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_2 rt (after reads (grace.credential_seam.registerOutcome_writes out)).

(* Invariant 9.2, kept by [Rotate]: EVERY revoked credential MUST carry a revocation reason that DOES NOT EQUAL blank. *)
Definition invariant_9_2_kept_by_rotate : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (out : grace.credential_seam.RotateOutcome),
    (* the invariant holds of the read *)
    invariant_9_2 rt reads ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_2 rt (after reads (grace.credential_seam.rotateOutcome_writes out)).

(* Invariant 9.2, kept by [Revoke]: EVERY revoked credential MUST carry a revocation reason that DOES NOT EQUAL blank. *)
Definition invariant_9_2_kept_by_revoke : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (out : grace.credential_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_9_2 rt reads ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_2 rt (after reads (grace.credential_seam.revokeOutcome_writes out)).

(* Invariant 9.3, kept by [Register]: EVERY revoked credential MUST carry a revocation instant. *)
Definition invariant_9_3_kept_by_register : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string) (out : grace.credential_seam.RegisterOutcome),
    (* the invariant holds of the read *)
    invariant_9_3 rt reads ->
    grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_3 rt (after reads (grace.credential_seam.registerOutcome_writes out)).

(* Invariant 9.3, kept by [Rotate]: EVERY revoked credential MUST carry a revocation instant. *)
Definition invariant_9_3_kept_by_rotate : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (out : grace.credential_seam.RotateOutcome),
    (* the invariant holds of the read *)
    invariant_9_3 rt reads ->
    grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_3 rt (after reads (grace.credential_seam.rotateOutcome_writes out)).

(* Invariant 9.3, kept by [Revoke]: EVERY revoked credential MUST carry a revocation instant. *)
Definition invariant_9_3_kept_by_revoke : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (out : grace.credential_seam.RevokeOutcome),
    (* the invariant holds of the read *)
    invariant_9_3 rt reads ->
    grace.credential_service.revoke rt reads credentialId revokedByRef reason = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_9_3 rt (after reads (grace.credential_seam.revokeOutcome_writes out)).
