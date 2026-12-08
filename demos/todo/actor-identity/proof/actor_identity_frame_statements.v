(* Generated from library/atoms/actor-identity.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.actor_identity_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.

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
