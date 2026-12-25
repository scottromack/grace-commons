(* Generated from library/atoms/actor-identity.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.actor_identity_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.

(* Identity 4: The business caller MUST NOT supply an attestation id to [Attest]. *)
Definition identity_4 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string) (actionRef' : string) (actorRef' : string) (credential' : string),
    (* two calls on one read, each carrying any inputs *)
    match grace.actor_identity_service.attest rt reads actionRef actorRef credential, grace.actor_identity_service.attest rt reads actionRef' actorRef' credential' with
    | inr out, inr out' => (* Identity 4: every attestation the two calls write carries one attestation id, whatever each carries *)
        forall w w' : grace.actor_identity_seam.Write, In w (grace.actor_identity_seam.attestOutcome_writes out) -> In w' (grace.actor_identity_seam.attestOutcome_writes out') ->
        match w, w' with grace.actor_identity_seam.Write_Record r, grace.actor_identity_seam.Write_Record r' => grace.actor_identity.attestation_attestationId r = grace.actor_identity.attestation_attestationId r' | _, _ => True end
    | _, _ => True
    end.

(* Identity 12: [Mint Actor Id] MUST NOT take an actor id from the business caller. *)
Definition identity_12 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read),
    (* two calls on one read; the call carries no input, so the two are one *)
    match grace.actor_identity_service.mintActorId rt reads, grace.actor_identity_service.mintActorId rt reads with
    | inr out, inr out' => (* Identity 12: every actor the call writes carries one actor id, which the runtime and the read decide *)
        forall w w' : grace.actor_identity_seam.Write, In w (grace.actor_identity_seam.mintActorIdOutcome_writes out) -> In w' (grace.actor_identity_seam.mintActorIdOutcome_writes out') ->
        match w, w' with grace.actor_identity_seam.Write_Actor r, grace.actor_identity_seam.Write_Actor r' => grace.actor_identity.actor_actorId r = grace.actor_identity.actor_actorId r' | _, _ => True end
    | _, _ => True
    end.

(* Operation 26: The business caller MUST NOT supply attestation instant. *)
Definition operation_26 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string) (actionRef' : string) (actorRef' : string) (credential' : string),
    (* two calls on one read, each carrying any inputs *)
    match grace.actor_identity_service.attest rt reads actionRef actorRef credential, grace.actor_identity_service.attest rt reads actionRef' actorRef' credential' with
    | inr out, inr out' => (* Operation 26: every attestation the two calls write carries one attestation instant, whatever each carries *)
        forall w w' : grace.actor_identity_seam.Write, In w (grace.actor_identity_seam.attestOutcome_writes out) -> In w' (grace.actor_identity_seam.attestOutcome_writes out') ->
        match w, w' with grace.actor_identity_seam.Write_Record r, grace.actor_identity_seam.Write_Record r' => grace.actor_identity.attestation_attestedAt r = grace.actor_identity.attestation_attestedAt r' | _, _ => True end
    | _, _ => True
    end.

(* Operation 20: [Verify] MUST NOT write. *)
Definition operation_20 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string),
    (* every call *)
    match grace.actor_identity_service.verify rt reads attestationId with
    | inr out => (* Operation 20: the call writes nothing *)
        grace.actor_identity_seam.verifyOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 29: [Read] MUST NOT write. *)
Definition operation_29 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read),
    (* every call *)
    match grace.actor_identity_service.read rt reads with
    | inr out => (* Operation 29: the call writes nothing *)
        grace.actor_identity_seam.readOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 51: [Read Attestation] MUST NOT write. *)
Definition operation_51 : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (attestationId : string),
    (* every call *)
    match grace.actor_identity_service.readAttestation rt reads attestationId with
    | inr out => (* Operation 51: the call writes nothing *)
        grace.actor_identity_seam.readAttestationOutcome_writes out = nil
    | inl _ => True
    end.
