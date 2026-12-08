(* Generated from library/atoms/actor-identity.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.actor_identity_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.

(* Operation 4: [Attest] MUST answer attestation id. *)
Definition operation_4 : Prop :=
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
      (* Operation 4: the call answers the attestation id of the attestation it writes, and it writes one at least *)
      (exists w : grace.actor_identity.Attestation, In (grace.actor_identity_seam.Write_Record w) (grace.actor_identity_seam.attestOutcome_writes out)) /\
      (forall w : grace.actor_identity.Attestation, In (grace.actor_identity_seam.Write_Record w) (grace.actor_identity_seam.attestOutcome_writes out) -> grace.actor_identity_seam.attestOutcome_answer out = grace.actor_identity.attestation_attestationId w).

(* Operation 15: IF no attestation EXISTS for the attestation id THEN [Verify] MUST answer not-known. *)
Definition operation_15 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string),
    (* an admitted call *)
    (* Operation 15: no attestation EXISTS for the attestation id *)
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) (grace.actor_identity_seam.read_attestations reads) ->
    exists out : grace.actor_identity_seam.VerifyOutcome,
      grace.actor_identity_service.verify rt reads attestationId = inr out /\
      (* Operation 15: the call answers not-known *)
      grace.actor_identity_seam.verifyOutcome_answer out = (grace.actor_identity_seam.VerifyAnswer_NotKnown tt).

(* Operation 16: IF an attestation EXISTS for the attestation id AND registry answer EQUALS unknown-actor THEN [Verify] MUST answer actor-unknown-in-registry. *)
Definition operation_16 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string) (before after : list grace.actor_identity.Attestation) (attestation : grace.actor_identity.Attestation),
    (* an admitted call *)
    (* the attestation the call addresses: the first of the read's attestations that carries the attestation id the call carries *)
    grace.actor_identity_seam.read_attestations reads = before ++ attestation :: after ->
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) before ->
    grace.actor_identity.attestation_attestationId attestation = attestationId ->
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_UnknownActor tt) ->
    exists out : grace.actor_identity_seam.VerifyOutcome,
      grace.actor_identity_service.verify rt reads attestationId = inr out /\
      (* Operation 16: the call answers failedverification, carrying actor-unknown-in-registry *)
      grace.actor_identity_seam.verifyOutcome_answer out = (grace.actor_identity_seam.VerifyAnswer_FailedVerification (grace.actor_identity_seam.VerificationFailure_ActorUnknownInRegistry tt)).

(* Operation 17: IF an attestation EXISTS for the attestation id AND registry answer EQUALS unreachable THEN [Verify] MUST answer registry-unavailable. *)
Definition operation_17 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string) (before after : list grace.actor_identity.Attestation) (attestation : grace.actor_identity.Attestation),
    (* an admitted call *)
    (* the attestation the call addresses: the first of the read's attestations that carries the attestation id the call carries *)
    grace.actor_identity_seam.read_attestations reads = before ++ attestation :: after ->
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) before ->
    grace.actor_identity.attestation_attestationId attestation = attestationId ->
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Unreachable tt) ->
    exists out : grace.actor_identity_seam.VerifyOutcome,
      grace.actor_identity_service.verify rt reads attestationId = inr out /\
      (* Operation 17: the call answers failedverification, carrying registry-unavailable *)
      grace.actor_identity_seam.verifyOutcome_answer out = (grace.actor_identity_seam.VerifyAnswer_FailedVerification (grace.actor_identity_seam.VerificationFailure_RegistryUnavailable tt)).

(* Operation 18: IF an attestation EXISTS for the attestation id AND registry answer EQUALS material AND proof check EQUALS failed AND no cached verification result EXISTS for the attestation id, the registry view and the credential mechanism THEN [Verify] MUST answer proof-invalid. *)
Definition operation_18 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string) (before after : list grace.actor_identity.Attestation) (attestation : grace.actor_identity.Attestation),
    (* an admitted call *)
    (* the attestation the call addresses: the first of the read's attestations that carries the attestation id the call carries *)
    grace.actor_identity_seam.read_attestations reads = before ++ attestation :: after ->
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) before ->
    grace.actor_identity.attestation_attestationId attestation = attestationId ->
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) ->
    grace.actor_identity_seam.read_proofCheck reads = (grace.actor_identity_seam.ProofCheck_Failed tt) ->
    exists out : grace.actor_identity_seam.VerifyOutcome,
      grace.actor_identity_service.verify rt reads attestationId = inr out /\
      (* Operation 18: the call answers failedverification, carrying proof-invalid *)
      grace.actor_identity_seam.verifyOutcome_answer out = (grace.actor_identity_seam.VerifyAnswer_FailedVerification (grace.actor_identity_seam.VerificationFailure_ProofInvalid tt)).

(* Operation 19: IF an attestation EXISTS for the attestation id AND registry answer EQUALS material AND proof check EQUALS held AND no cached verification result EXISTS for the attestation id, the registry view and the credential mechanism THEN [Verify] MUST answer verified. *)
Definition operation_19 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string) (before after : list grace.actor_identity.Attestation) (attestation : grace.actor_identity.Attestation),
    (* an admitted call *)
    (* the attestation the call addresses: the first of the read's attestations that carries the attestation id the call carries *)
    grace.actor_identity_seam.read_attestations reads = before ++ attestation :: after ->
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) before ->
    grace.actor_identity.attestation_attestationId attestation = attestationId ->
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) ->
    grace.actor_identity_seam.read_proofCheck reads = (grace.actor_identity_seam.ProofCheck_Held tt) ->
    exists out : grace.actor_identity_seam.VerifyOutcome,
      grace.actor_identity_service.verify rt reads attestationId = inr out /\
      (* Operation 19: the call answers verified *)
      grace.actor_identity_seam.verifyOutcome_answer out = (grace.actor_identity_seam.VerifyAnswer_Verified tt).

(* Operation 32: IF no cached verification result EXISTS for the attestation id, the registry view and the credential mechanism THEN [Verify] MUST answer verified ONLY IF proof check EQUALS held. *)
Definition operation_32 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string),
    (* an admitted call *)
    exists out : grace.actor_identity_seam.VerifyOutcome,
      grace.actor_identity_service.verify rt reads attestationId = inr out /\
      (* Operation 32: the call answers verified, only where proof check EQUALS held *)
      (grace.actor_identity_seam.verifyOutcome_answer out = (grace.actor_identity_seam.VerifyAnswer_Verified tt) -> grace.actor_identity_seam.read_proofCheck reads = (grace.actor_identity_seam.ProofCheck_Held tt)).

(* Operation 41: IF an attestation EXISTS for the attestation id AND registry answer EQUALS material AND proof check EQUALS unavailable AND no cached verification result EXISTS for the attestation id, the registry view and the credential mechanism THEN [Verify] MUST answer mechanism-unavailable. *)
Definition operation_41 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string) (before after : list grace.actor_identity.Attestation) (attestation : grace.actor_identity.Attestation),
    (* an admitted call *)
    (* the attestation the call addresses: the first of the read's attestations that carries the attestation id the call carries *)
    grace.actor_identity_seam.read_attestations reads = before ++ attestation :: after ->
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) before ->
    grace.actor_identity.attestation_attestationId attestation = attestationId ->
    grace.actor_identity_seam.read_registryAnswer reads = (grace.actor_identity_seam.RegistryAnswer_Material tt) ->
    grace.actor_identity_seam.read_proofCheck reads = (grace.actor_identity_seam.ProofCheck_Unavailable tt) ->
    exists out : grace.actor_identity_seam.VerifyOutcome,
      grace.actor_identity_service.verify rt reads attestationId = inr out /\
      (* Operation 41: the call answers failedverification, carrying mechanism-unavailable *)
      grace.actor_identity_seam.verifyOutcome_answer out = (grace.actor_identity_seam.VerifyAnswer_FailedVerification (grace.actor_identity_seam.VerificationFailure_MechanismUnavailable tt)).

(* Operation 27: [Read] MUST answer EVERY attestation. *)
Definition operation_27 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read),
    (* an admitted call *)
    exists out : grace.actor_identity_seam.ReadOutcome,
      grace.actor_identity_service.read rt reads = inr out /\
      (* Operation 27: every attestation the read holds is among the attestations the call answers *)
      (forall t : grace.actor_identity.Attestation, In t (grace.actor_identity_seam.read_attestations reads) -> In t (grace.actor_identity_seam.readOutcome_answer out)).

(* Operation 28: [Read] MUST answer an attestation's attestation id, action reference, actor reference, proof AND attestation instant. *)
Definition operation_28 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read),
    (* every call *)
    match grace.actor_identity_service.read rt reads with
    | inr out => (* Operation 28: every attestation the call answers carries the attestation id, action reference, actor reference, proof, attestation instant of one the read holds *)
        (forall t : grace.actor_identity.Attestation, In t (grace.actor_identity_seam.readOutcome_answer out) -> exists o : grace.actor_identity.Attestation, In o (grace.actor_identity_seam.read_attestations reads) /\ grace.actor_identity.attestation_attestationId t = grace.actor_identity.attestation_attestationId o /\ grace.actor_identity.attestation_actionRef t = grace.actor_identity.attestation_actionRef o /\ grace.actor_identity.attestation_actorRef t = grace.actor_identity.attestation_actorRef o /\ grace.actor_identity.attestation_proof t = grace.actor_identity.attestation_proof o /\ grace.actor_identity.attestation_attestedAt t = grace.actor_identity.attestation_attestedAt o)
    | inl _ => True
    end.

(* Operation 44: [Mint Actor Id] MUST answer the actor id the host allocated for the call. *)
Definition operation_44 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read),
    (* an admitted call *)
    exists out : grace.actor_identity_seam.MintActorIdOutcome,
      grace.actor_identity_service.mintActorId rt reads = inr out /\
      (* Operation 44: the call answers the actor id the host allocated *)
      grace.actor_identity_seam.mintActorIdOutcome_answer out = (grace.actor_identity_seam.read_allocatedActorId reads).

(* Operation 49: IF an attestation carries the attestation id THEN [Read Attestation] MUST answer the attestation's attestation id, action reference, actor reference, proof AND attestation instant. *)
Definition operation_49 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string) (before after : list grace.actor_identity.Attestation) (attestation : grace.actor_identity.Attestation),
    (* an admitted call *)
    (* Operation 49: an attestation carries the attestation id; the attestation the call addresses: the first of the read's attestations that carries the attestation id the call carries *)
    grace.actor_identity_seam.read_attestations reads = before ++ attestation :: after ->
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) before ->
    grace.actor_identity.attestation_attestationId attestation = attestationId ->
    exists out : grace.actor_identity_seam.ReadAttestationOutcome,
      grace.actor_identity_service.readAttestation rt reads attestationId = inr out /\
      (* Operation 49: the call answers attestation, carrying the attestation the call addresses, every field *)
      grace.actor_identity_seam.readAttestationOutcome_answer out = (grace.actor_identity_seam.ReadAttestationAnswer_Attestation attestation).

(* Operation 50: IF no attestation EXISTS for the attestation id THEN [Read Attestation] MUST answer none, a blank or malformed attestation id included (Execution Contract Query 5). *)
Definition operation_50 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string),
    (* an admitted call *)
    (* Operation 50: no attestation EXISTS for the attestation id *)
    Forall (fun r : grace.actor_identity.Attestation => grace.actor_identity.attestation_attestationId r <> attestationId) (grace.actor_identity_seam.read_attestations reads) ->
    exists out : grace.actor_identity_seam.ReadAttestationOutcome,
      grace.actor_identity_service.readAttestation rt reads attestationId = inr out /\
      (* Operation 50: the call answers none *)
      grace.actor_identity_seam.readAttestationOutcome_answer out = (grace.actor_identity_seam.ReadAttestationAnswer_None tt).
