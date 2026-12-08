(* Generated from library/atoms/actor-identity.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Record Actor : Type := Build_Actor {
actor_actorId : string ;
}.

Record Attestation : Type := Build_Attestation {
attestation_actionRef : string ;
attestation_actorRef : string ;
attestation_proof : string ;
attestation_attestedAt : string ;
attestation_attestationId : string ;
}.

