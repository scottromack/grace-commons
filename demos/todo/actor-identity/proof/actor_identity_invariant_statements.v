(* Generated from library/atoms/actor-identity.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.actor_identity_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.actor_identity grace.actor_identity_seam grace.actor_identity_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_attestations (rs : list (grace.actor_identity.Attestation)) (w : grace.actor_identity_seam.Write) : list (grace.actor_identity.Attestation) :=
  match w with
  | grace.actor_identity_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.actor_identity.attestation_attestationId o) (grace.actor_identity.attestation_attestationId r))) rs
  | grace.actor_identity_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.actor_identity.attestation_attestationId o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.actor_identity_seam.Read) (ws : list grace.actor_identity_seam.Write) : grace.actor_identity_seam.Read :=
  grace.actor_identity_seam.Build_Read (grace.actor_identity_seam.read_now r) (grace.actor_identity_seam.read_allocatedAttestationId r) (grace.actor_identity_seam.read_allocatedActorId r) (List.fold_left put_attestations ws (grace.actor_identity_seam.read_attestations r)) (grace.actor_identity_seam.read_proof r) (grace.actor_identity_seam.read_credentialCheck r) (grace.actor_identity_seam.read_proofCheck r) (grace.actor_identity_seam.read_registryAnswer r) (grace.actor_identity_seam.read_revocationStatusRevokedFrom r) (grace.actor_identity_seam.read_actors r).

(* Invariant 5.1: Two attestations MUST NOT share an attestation id. *)
Definition invariant_5_1 (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) : Prop :=
  forall a b : grace.actor_identity.Attestation, In a (grace.actor_identity_seam.read_attestations reads) -> In b (grace.actor_identity_seam.read_attestations reads) -> grace.actor_identity.attestation_attestationId a = grace.actor_identity.attestation_attestationId b -> a = b.

(* Invariant 5.1, kept by [Attest]: Two attestations MUST NOT share an attestation id. *)
Definition invariant_5_1_kept_by_attest : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (actionRef : string) (actorRef : string) (credential : string) (out : grace.actor_identity_seam.AttestOutcome),
    (* the invariant holds of the read *)
    invariant_5_1 rt reads ->
    grace.actor_identity_service.attest rt reads actionRef actorRef credential = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_5_1 rt (after reads (grace.actor_identity_seam.attestOutcome_writes out)).

(* Invariant 5.1, kept by [Mint Actor Id]: Two attestations MUST NOT share an attestation id. *)
Definition invariant_5_1_kept_by_mint_actor_id : Prop :=
  forall (rt : grace.actor_identity_seam.Runtime) (reads : grace.actor_identity_seam.Read) (out : grace.actor_identity_seam.MintActorIdOutcome),
    (* the invariant holds of the read *)
    invariant_5_1 rt reads ->
    grace.actor_identity_service.mintActorId rt reads = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_5_1 rt (after reads (grace.actor_identity_seam.mintActorIdOutcome_writes out)).
