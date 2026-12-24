(* Generated from library/atoms/credential.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.credential_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.credential grace.credential_seam grace.credential_service.

(* Operation 16: An admitted register MUST answer the credential id. *)
Definition operation_16 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialMaterial : string) (credentialType : string) (expiresAt : string),
    (* an admitted call *)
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
    (* not Operation 6: an effective-active credential EXISTS for the pair *)
    ~ ((exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true))) ->
    exists out : grace.credential_seam.RegisterOutcome,
      grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out /\
      (* Operation 16: the call answers the credential id of the credential it writes, and it writes one at least *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out)) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential_seam.registerOutcome_answer out = grace.credential.credential_credentialId w).

(* Operation 18: IF no effective-active credential EXISTS for the pair THEN [Verify] MUST answer no-active-credential. *)
Definition operation_18 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string),
    (* an admitted call *)
    (* Operation 18: no effective-active credential EXISTS for the pair *)
    ~ ((exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true))) ->
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* Operation 18: the call answers failedverification, carrying no-active-credential *)
      grace.credential_seam.verifyOutcome_answer out = (grace.credential_seam.VerifyAnswer_FailedVerification (grace.credential_seam.VerificationFailure_NoActiveCredential tt)).

(* Operation 21: A proceeding verify MUST check the presented material against the recorded verifier PER the credential type's check function. *)
Definition operation_21 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string),
    (* an admitted call *)
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* Operation 21: the call answers verified only where the check function answers a match on the verifier of a credential of the pair, effective-active credential *)
      match grace.credential_seam.verifyOutcome_answer out with grace.credential_seam.VerifyAnswer_Verified _ => exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) /\ grace.credential_seam.read_checkFunction reads (grace.credential.credential_verifier o) = (grace.credential_seam.CheckFunction_Match tt) | _ => True end.

(* Operation 22: IF the check function answers no match THEN [Verify] MUST answer material-mismatch. *)
Definition operation_22 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string) (c : grace.credential.Credential),
    (* an admitted call *)
    (* not String 11: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length credentialType) <= (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    (* the credential a proceeding [Verify] checks against (Operation 70): one the read holds, of the pair the call carries, effective-active credential *)
    In c (grace.credential_seam.read_credentials reads) ->
    grace.credential.credential_principalRef c = principalRef /\ grace.credential.credential_credentialType c = credentialType ->
    grace.credential.credential_status c = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt c = None \/ exists e : string, grace.credential.credential_expiresAt c = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* the latest registration instant of them, and the first credential id of those that share it *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType -> grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) -> hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = false /\ ((grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) -> hydra.core.lib.ordering.lt (grace.credential.credential_credentialId o) (grace.credential.credential_credentialId c) = false)) ->
    (* Identity 5: no other credential the read holds carries its credential id *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> (grace.credential.credential_credentialId o) = (grace.credential.credential_credentialId c) -> o = c) ->
    (* Operation 22: the check function answers no match *)
    grace.credential_seam.read_checkFunction reads (grace.credential.credential_verifier c) = (grace.credential_seam.CheckFunction_NoMatch tt) ->
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* Operation 22: the call answers failedverification, carrying material-mismatch *)
      grace.credential_seam.verifyOutcome_answer out = (grace.credential_seam.VerifyAnswer_FailedVerification (grace.credential_seam.VerificationFailure_MaterialMismatch tt)).

(* Operation 23: IF the check function answers a match THEN [Verify] MUST answer verified. *)
Definition operation_23 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string) (c : grace.credential.Credential),
    (* an admitted call *)
    (* not String 11: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length credentialType) <= (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    (* the credential a proceeding [Verify] checks against (Operation 70): one the read holds, of the pair the call carries, effective-active credential *)
    In c (grace.credential_seam.read_credentials reads) ->
    grace.credential.credential_principalRef c = principalRef /\ grace.credential.credential_credentialType c = credentialType ->
    grace.credential.credential_status c = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt c = None \/ exists e : string, grace.credential.credential_expiresAt c = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* the latest registration instant of them, and the first credential id of those that share it *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType -> grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) -> hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = false /\ ((grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) -> hydra.core.lib.ordering.lt (grace.credential.credential_credentialId o) (grace.credential.credential_credentialId c) = false)) ->
    (* Identity 5: no other credential the read holds carries its credential id *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> (grace.credential.credential_credentialId o) = (grace.credential.credential_credentialId c) -> o = c) ->
    (* Operation 23: the check function answers a match *)
    grace.credential_seam.read_checkFunction reads (grace.credential.credential_verifier c) = (grace.credential_seam.CheckFunction_Match tt) ->
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* Operation 23: the call answers verified *)
      match grace.credential_seam.verifyOutcome_answer out with grace.credential_seam.VerifyAnswer_Verified _ => True | _ => False end.

(* Operation 68: IF the check function refuses the presented material THEN [Verify] MUST answer material-mismatch. *)
Definition operation_68 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string) (c : grace.credential.Credential),
    (* an admitted call *)
    (* not String 11: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length credentialType) <= (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    (* the credential a proceeding [Verify] checks against (Operation 70): one the read holds, of the pair the call carries, effective-active credential *)
    In c (grace.credential_seam.read_credentials reads) ->
    grace.credential.credential_principalRef c = principalRef /\ grace.credential.credential_credentialType c = credentialType ->
    grace.credential.credential_status c = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt c = None \/ exists e : string, grace.credential.credential_expiresAt c = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* the latest registration instant of them, and the first credential id of those that share it *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType -> grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) -> hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = false /\ ((grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) -> hydra.core.lib.ordering.lt (grace.credential.credential_credentialId o) (grace.credential.credential_credentialId c) = false)) ->
    (* Identity 5: no other credential the read holds carries its credential id *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> (grace.credential.credential_credentialId o) = (grace.credential.credential_credentialId c) -> o = c) ->
    (* Operation 68: the check function refuses the presented material *)
    grace.credential_seam.read_checkFunction reads (grace.credential.credential_verifier c) = (grace.credential_seam.CheckFunction_Refused tt) ->
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* Operation 68: the call answers failedverification, carrying material-mismatch *)
      grace.credential_seam.verifyOutcome_answer out = (grace.credential_seam.VerifyAnswer_FailedVerification (grace.credential_seam.VerificationFailure_MaterialMismatch tt)).

(* Operation 70: A proceeding verify MUST check against the credential carrying the latest registration instant among the pair's credentials effective-active at the verify's reading, and, where two such credentials share that instant, against the one whose credential id comes first in ascending order (Execution Contract Logic confinement 10). *)
Definition operation_70 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string) (c : grace.credential.Credential),
    (* an admitted call *)
    (* not String 11: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length credentialType) <= (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    (* the credential a proceeding [Verify] checks against (Operation 70): one the read holds, of the pair the call carries, effective-active credential *)
    In c (grace.credential_seam.read_credentials reads) ->
    grace.credential.credential_principalRef c = principalRef /\ grace.credential.credential_credentialType c = credentialType ->
    grace.credential.credential_status c = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt c = None \/ exists e : string, grace.credential.credential_expiresAt c = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* the latest registration instant of them, and the first credential id of those that share it *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType -> grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) -> hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = false /\ ((grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) -> hydra.core.lib.ordering.lt (grace.credential.credential_credentialId o) (grace.credential.credential_credentialId c) = false)) ->
    (* Identity 5: no other credential the read holds carries its credential id *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> (grace.credential.credential_credentialId o) = (grace.credential.credential_credentialId c) -> o = c) ->
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* Operation 70: the call answers what the check function answers on the verifier of the credential chosen: verified carrying it on a match, material-mismatch otherwise *)
      (grace.credential_seam.read_checkFunction reads (grace.credential.credential_verifier c) = (grace.credential_seam.CheckFunction_Match tt) -> grace.credential_seam.verifyOutcome_answer out = (grace.credential_seam.VerifyAnswer_Verified (grace.credential_seam.Build_VerifyVerified principalRef (grace.credential.credential_credentialId c)))) /\
      (grace.credential_seam.read_checkFunction reads (grace.credential.credential_verifier c) <> (grace.credential_seam.CheckFunction_Match tt) -> grace.credential_seam.verifyOutcome_answer out = (grace.credential_seam.VerifyAnswer_FailedVerification (grace.credential_seam.VerificationFailure_MaterialMismatch tt))).

(* Operation 84: A [Verify] answering verified MUST carry the principal reference AND the credential id of the credential Operation 70 checks against. *)
Definition operation_84 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string) (c : grace.credential.Credential),
    (* an admitted call *)
    (* not String 11: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length credentialType) <= (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    (* the credential a proceeding [Verify] checks against (Operation 70): one the read holds, of the pair the call carries, effective-active credential *)
    In c (grace.credential_seam.read_credentials reads) ->
    grace.credential.credential_principalRef c = principalRef /\ grace.credential.credential_credentialType c = credentialType ->
    grace.credential.credential_status c = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt c = None \/ exists e : string, grace.credential.credential_expiresAt c = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* the latest registration instant of them, and the first credential id of those that share it *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> grace.credential.credential_principalRef o = principalRef /\ grace.credential.credential_credentialType o = credentialType -> grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) -> hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = false /\ ((grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt o)) = (grace.credential_seam.runtime_instantKey rt (grace.credential.credential_registeredAt c)) -> hydra.core.lib.ordering.lt (grace.credential.credential_credentialId o) (grace.credential.credential_credentialId c) = false)) ->
    (* Identity 5: no other credential the read holds carries its credential id *)
    (forall o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) -> (grace.credential.credential_credentialId o) = (grace.credential.credential_credentialId c) -> o = c) ->
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* Operation 84: a verified answer carries the principal ref, credential id of the call and the credential it checks against *)
      match grace.credential_seam.verifyOutcome_answer out with grace.credential_seam.VerifyAnswer_Verified v => grace.credential_seam.verifyVerified_principalRef v = principalRef /\ grace.credential_seam.verifyVerified_credentialId v = (grace.credential.credential_credentialId c) | _ => True end.

(* Operation 41: An admitted rotate MUST answer the successor's credential id. *)
Definition operation_41 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 28: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* not Operation 65: a credential beside the credential id is effective-active for the pair *)
    ~ (exists o : grace.credential.Credential, In o (grace.credential_seam.read_credentials reads) /\ grace.credential.credential_credentialId o <> grace.credential.credential_credentialId credential /\ grace.credential.credential_principalRef o = grace.credential.credential_principalRef credential /\ grace.credential.credential_credentialType o = grace.credential.credential_credentialType credential /\ grace.credential.credential_status o = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt o = None \/ exists e : string, grace.credential.credential_expiresAt o = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true)) ->
    (* not Operation 31: new credential material IS IN the empty materials *)
    grace.credential_seam.runtime_inEmptyMaterial rt newCredentialMaterial = false ->
    (* not Operation 63: now DOES NOT PRECEDE a supplied expiry instant *)
    ~ (grace.credential_seam.runtime_isBlank rt expiresAt = false /\ expiresAt <> (grace.credential_seam.runtime_noExpiry rt) /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt expiresAt) = false) ->
    (* not Operation 67: the derivation function refuses the new credential material *)
    grace.credential_seam.read_derivationFunction reads <> (grace.credential_seam.DerivationFunction_Refused tt) ->
    (* not Operation 81: a supplied expiry instant is malformed *)
    grace.credential_seam.runtime_isMalformed rt expiresAt = false ->
    (* not Execution Contract Input 3: the credential id is malformed OR the new credential material is malformed *)
    grace.credential_seam.runtime_isMalformed rt credentialId = false ->
    grace.credential_seam.runtime_isMalformed rt newCredentialMaterial = false ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 41: the call answers the credential id of the successor credential it writes *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential_seam.rotateOutcome_answer out = grace.credential.credential_credentialId w).

(* Operation 82: An admitted revoke MUST answer revoked. *)
Definition operation_82 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (revokedByRef : string) (reason : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
    (* the credential the call addresses: the first of the read's credentials that carries the credential id the call carries *)
    grace.credential_seam.read_credentials reads = before ++ credential :: after ->
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> credentialId) before ->
    grace.credential.credential_credentialId credential = credentialId ->
    (* not Operation 29: no effective-active credential EXISTS for the credential id *)
    grace.credential.credential_status credential = (grace.credential.CredentialState_Active tt) /\ (grace.credential.credential_expiresAt credential = None \/ exists e : string, grace.credential.credential_expiresAt credential = Some e /\ hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.read_now reads)) (grace.credential_seam.runtime_instantKey rt e) = true) ->
    (* not Operation 32: revoked by reference EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt revokedByRef = false ->
    (* not Operation 33: reason EQUALS blank *)
    grace.credential_seam.runtime_isBlank rt reason = false ->
    (* not String 9: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length credentialId) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length revokedByRef) <= (grace.credential_seam.runtime_lengthBound rt))%Z) /\ ((Z.of_nat (String.length reason) <= (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    (* not Execution Contract Input 3: the credential id is malformed OR the revoked by ref is malformed OR the reason is malformed *)
    grace.credential_seam.runtime_isMalformed rt credentialId = false ->
    grace.credential_seam.runtime_isMalformed rt revokedByRef = false ->
    grace.credential_seam.runtime_isMalformed rt reason = false ->
    exists out : grace.credential_seam.RevokeOutcome,
      grace.credential_service.revoke rt reads credentialId revokedByRef reason = inr out /\
      (* Operation 82: the call answers revoked *)
      grace.credential_seam.revokeOutcome_answer out = "revoked"%string.

(* Operation 51: [Read] MUST answer EVERY matching credential. *)
Definition operation_51 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (filter : grace.credential_seam.Filter),
    (* an admitted call *)
    exists out : grace.credential_seam.ReadOutcome,
      grace.credential_service.read rt reads filter = inr out /\
      (* Operation 51: every credential the read holds that the filter matches is among those the call answers, each field it carries (not the effective status, which the answer derives: the printed ReadCredential carries it at another type than the credential) *)
      (forall t : grace.credential.Credential, In t (grace.credential_seam.read_credentials reads) -> grace.credential_seam.runtime_credentialFilterMatches rt filter t = true -> exists a : grace.credential_seam.ReadCredential, In a (grace.credential_seam.readOutcome_answer out) /\ grace.credential_seam.readCredential_credentialId a = grace.credential.credential_credentialId t /\ grace.credential_seam.readCredential_principalRef a = grace.credential.credential_principalRef t /\ grace.credential_seam.readCredential_credentialType a = grace.credential.credential_credentialType t /\ grace.credential_seam.readCredential_status a = grace.credential.credential_status t /\ grace.credential_seam.readCredential_registeredAt a = grace.credential.credential_registeredAt t /\ grace.credential_seam.readCredential_expiresAt a = grace.credential.credential_expiresAt t /\ grace.credential_seam.readCredential_rotatedAt a = grace.credential.credential_rotatedAt t /\ grace.credential_seam.readCredential_successorCredentialId a = grace.credential.credential_successorCredentialId t /\ grace.credential_seam.readCredential_revokedAt a = grace.credential.credential_revokedAt t /\ grace.credential_seam.readCredential_revokedByRef a = grace.credential.credential_revokedByRef t /\ grace.credential_seam.readCredential_revocationReason a = grace.credential.credential_revocationReason t).

(* Operation 69: [Read] MUST order the answer by registration instant, earliest first, and two credentials sharing a registration instant by credential id ascending (Execution Contract Logic confinement 10). *)
Definition operation_69 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (filter : grace.credential_seam.Filter),
    (* an admitted call *)
    exists out : grace.credential_seam.ReadOutcome,
      grace.credential_service.read rt reads filter = inr out /\
      (* Operation 69: no credential answered comes before one with an earlier registration instant, or with the same and a credential id before its own *)
      (forall (before rest : list grace.credential_seam.ReadCredential) (a : grace.credential_seam.ReadCredential), (grace.credential_seam.readOutcome_answer out) = before ++ a :: rest -> forall b : grace.credential_seam.ReadCredential, In b rest -> hydra.core.lib.ordering.lt (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.readCredential_registeredAt b)) (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.readCredential_registeredAt a)) = false /\ ((grace.credential_seam.runtime_instantKey rt (grace.credential_seam.readCredential_registeredAt a)) = (grace.credential_seam.runtime_instantKey rt (grace.credential_seam.readCredential_registeredAt b)) -> hydra.core.lib.ordering.lt (grace.credential_seam.readCredential_credentialId b) (grace.credential_seam.readCredential_credentialId a) = false)).

(* String 11: IF a string input EXCEEDS the length bound THEN [Verify] MUST answer no-active-credential (Execution Contract Input 2). *)
Definition string_11 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (principalRef : string) (credentialType : string) (presentedMaterial : string),
    (* an admitted call *)
    (* String 11: a string input EXCEEDS the length bound *)
    ((Z.of_nat (String.length principalRef) > (grace.credential_seam.runtime_lengthBound rt))%Z) \/ ((Z.of_nat (String.length credentialType) > (grace.credential_seam.runtime_lengthBound rt))%Z) ->
    exists out : grace.credential_seam.VerifyOutcome,
      grace.credential_service.verify rt reads principalRef credentialType presentedMaterial = inr out /\
      (* String 11: the call answers failedverification, carrying no-active-credential *)
      grace.credential_seam.verifyOutcome_answer out = (grace.credential_seam.VerifyAnswer_FailedVerification (grace.credential_seam.VerificationFailure_NoActiveCredential tt)).
