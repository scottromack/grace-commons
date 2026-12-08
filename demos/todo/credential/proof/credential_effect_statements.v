(* Generated from library/atoms/credential.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.credential_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.credential grace.credential_seam grace.credential_service.

(* Operation 9: An admitted register MUST assign a fresh credential id. *)
Definition operation_9 : Prop :=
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
      (* Operation 9: the call writes exactly one credential, carrying the credential id the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_credentialId w = grace.credential_seam.read_allocatedCredentialId reads).

(* Operation 10: An admitted register MUST record principal reference and credential type. *)
Definition operation_10 : Prop :=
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
      (* Operation 10: the call writes exactly one credential, carrying the principal reference, the credential type the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_principalRef w = principalRef /\ grace.credential.credential_credentialType w = credentialType).

(* Operation 11: An admitted register MUST record the derived verifier. *)
Definition operation_11 : Prop :=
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
      (* Operation 11: the call writes exactly one credential, carrying the verifier the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_verifier w = grace.credential_seam.read_derivedVerifier reads).

(* Operation 12: An admitted register MUST record a supplied expiry instant. *)
Definition operation_12 : Prop :=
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
    (* a supplied expiry instant *)
    grace.credential_seam.runtime_isBlank rt expiresAt = false ->
    expiresAt <> (grace.credential_seam.runtime_noExpiry rt) ->
    exists out : grace.credential_seam.RegisterOutcome,
      grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out /\
      (* Operation 12: the call writes exactly one credential, carrying the expiry instant the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_expiresAt w = Some (expiresAt)).

(* Operation 13: IF expiry instant EQUALS blank AND the default validity DOES NOT EQUAL unbounded THEN an admitted register MUST record the default expiry. *)
Definition operation_13 : Prop :=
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
    (* Operation 13: expiry instant EQUALS blank AND the default validity DOES NOT EQUAL unbounded *)
    grace.credential_seam.runtime_isBlank rt expiresAt = true ->
    (grace.credential_seam.runtime_defaultValidity rt) <> None ->
    exists out : grace.credential_seam.RegisterOutcome,
      grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out /\
      (* Operation 13: the call writes exactly one credential, carrying the expiry instant the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> (exists d : Z, (grace.credential_seam.runtime_defaultValidity rt) = Some d /\ grace.credential.credential_expiresAt w = Some (grace.credential_seam.runtime_instantPlusSeconds rt (grace.credential_seam.read_now reads) d))).

(* Operation 14: An admitted register MUST record now as registration instant. *)
Definition operation_14 : Prop :=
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
      (* Operation 14: the call writes exactly one credential, carrying the registration instant the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_registeredAt w = grace.credential_seam.read_now reads).

(* Operation 15: An admitted register MUST stand the credential in active. *)
Definition operation_15 : Prop :=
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
      (* Operation 15: every credential the call writes stands in active, and it writes one at least *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out)) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_status w = (grace.credential.CredentialState_Active tt)).

(* Operation 71: IF expiry instant EQUALS blank AND the default validity EQUALS unbounded THEN an admitted register MUST record no expiry instant. *)
Definition operation_71 : Prop :=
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
    (* Operation 71: expiry instant EQUALS blank AND the default validity EQUALS unbounded *)
    grace.credential_seam.runtime_isBlank rt expiresAt = true ->
    (grace.credential_seam.runtime_defaultValidity rt) = None ->
    exists out : grace.credential_seam.RegisterOutcome,
      grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out /\
      (* Operation 71: the call writes exactly one credential, carrying no expiry instant the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_expiresAt w = None).

(* Operation 85: IF expiry instant EQUALS no expiry THEN an admitted register MUST record no expiry instant. *)
Definition operation_85 : Prop :=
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
    (* Operation 85: expiry instant EQUALS no expiry *)
    expiresAt = (grace.credential_seam.runtime_noExpiry rt) ->
    exists out : grace.credential_seam.RegisterOutcome,
      grace.credential_service.register rt reads principalRef credentialMaterial credentialType expiresAt = inr out /\
      (* Operation 85: the call writes exactly one credential, carrying no expiry instant the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.registerOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.registerOutcome_writes out) -> grace.credential.credential_expiresAt w = None).

(* Operation 35: An admitted rotate MUST record a successor credential carrying the prior credential's pair. *)
Definition operation_35 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 35: the call writes the successor credential, under another key than the one it addresses, and it carries the principal reference, the credential type the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_principalRef w = grace.credential.credential_principalRef credential /\ grace.credential.credential_credentialType w = grace.credential.credential_credentialType credential).

(* Operation 36: An admitted rotate MUST stand the successor credential in active. *)
Definition operation_36 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 36: the call writes the successor credential, under another key than the one it addresses, and it carries the status the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_status w = (grace.credential.CredentialState_Active tt)).

(* Operation 37: An admitted rotate MUST stand the prior credential in rotated. *)
Definition operation_37 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 37: the call writes the prior credential, under the key it addresses, and it carries the status the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w = grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w = grace.credential.credential_credentialId credential -> grace.credential.credential_status w = (grace.credential.CredentialState_Rotated tt)).

(* Operation 38: An admitted rotate MUST record now as the prior credential's rotation instant. *)
Definition operation_38 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 38: the call writes the prior credential, under the key it addresses, and it carries the rotation instant the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w = grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w = grace.credential.credential_credentialId credential -> grace.credential.credential_rotatedAt w = Some (grace.credential_seam.read_now reads)).

(* Operation 39: An admitted rotate MUST record the successor's credential id as the prior credential's successor credential id. *)
Definition operation_39 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 39: the call writes the prior credential, under the key it addresses, and it carries the successor credential id the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w = grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w = grace.credential.credential_credentialId credential -> (exists s : grace.credential.Credential, In (grace.credential_seam.Write_Record s) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId s <> grace.credential.credential_credentialId credential /\ grace.credential.credential_successorCredentialId w = Some (grace.credential.credential_credentialId s))).

(* Operation 58: An admitted rotate MUST assign the successor a fresh credential id. *)
Definition operation_58 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 58: the call writes the successor credential, under another key than the one it addresses, and it carries the credential id the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_credentialId w = grace.credential_seam.read_allocatedCredentialId reads).

(* Operation 59: An admitted rotate MUST record the successor's derived verifier. *)
Definition operation_59 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 59: the call writes the successor credential, under another key than the one it addresses, and it carries the verifier the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_verifier w = grace.credential_seam.read_derivedVerifier reads).

(* Operation 60: An admitted rotate MUST record now as the successor's registration instant. *)
Definition operation_60 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 60: the call writes the successor credential, under another key than the one it addresses, and it carries the registration instant the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_registeredAt w = grace.credential_seam.read_now reads).

(* Operation 61: An admitted rotate MUST record a supplied expiry instant on the successor. *)
Definition operation_61 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    (* a supplied expiry instant *)
    grace.credential_seam.runtime_isBlank rt expiresAt = false ->
    expiresAt <> (grace.credential_seam.runtime_noExpiry rt) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 61: the call writes the successor credential, under another key than the one it addresses, and it carries the expiry instant the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_expiresAt w = Some (expiresAt)).

(* Operation 62: IF expiry instant EQUALS blank AND the default validity DOES NOT EQUAL unbounded THEN an admitted rotate MUST record the default expiry on the successor. *)
Definition operation_62 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    (* Operation 62: expiry instant EQUALS blank AND the default validity DOES NOT EQUAL unbounded *)
    grace.credential_seam.runtime_isBlank rt expiresAt = true ->
    (grace.credential_seam.runtime_defaultValidity rt) <> None ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 62: the call writes the successor credential, under another key than the one it addresses, and it carries the expiry instant the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> (exists d : Z, (grace.credential_seam.runtime_defaultValidity rt) = Some d /\ grace.credential.credential_expiresAt w = Some (grace.credential_seam.runtime_instantPlusSeconds rt (grace.credential_seam.read_now reads) d))).

(* Operation 72: IF expiry instant EQUALS blank AND the default validity EQUALS unbounded THEN an admitted rotate MUST record no expiry instant on the successor. *)
Definition operation_72 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    (* Operation 72: expiry instant EQUALS blank AND the default validity EQUALS unbounded *)
    grace.credential_seam.runtime_isBlank rt expiresAt = true ->
    (grace.credential_seam.runtime_defaultValidity rt) = None ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 72: the call writes the successor credential, under another key than the one it addresses, and it carries no expiry instant the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_expiresAt w = None).

(* Operation 86: IF expiry instant EQUALS no expiry THEN an admitted rotate MUST record no expiry instant on the successor. *)
Definition operation_86 : Prop :=
  forall (rt : grace.credential_seam.Runtime) (reads : grace.credential_seam.Read) (credentialId : string) (newCredentialMaterial : string) (expiresAt : string) (before after : list grace.credential.Credential) (credential : grace.credential.Credential),
    (* an admitted call *)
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
    (* Capability requirement 34: the host supplies id material naming no credential *)
    Forall (fun r : grace.credential.Credential => grace.credential.credential_credentialId r <> grace.credential_seam.read_allocatedCredentialId reads) (grace.credential_seam.read_credentials reads) ->
    (* Operation 86: expiry instant EQUALS no expiry *)
    expiresAt = (grace.credential_seam.runtime_noExpiry rt) ->
    exists out : grace.credential_seam.RotateOutcome,
      grace.credential_service.rotate rt reads credentialId newCredentialMaterial expiresAt = inr out /\
      (* Operation 86: the call writes the successor credential, under another key than the one it addresses, and it carries no expiry instant the rule names *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) /\ grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.rotateOutcome_writes out) -> grace.credential.credential_credentialId w <> grace.credential.credential_credentialId credential -> grace.credential.credential_expiresAt w = None).

(* Operation 42: An admitted revoke MUST stand the credential in revoked. *)
Definition operation_42 : Prop :=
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
      (* Operation 42: every credential the call writes stands in revoked, and it writes one at least *)
      (exists w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.revokeOutcome_writes out)) /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.revokeOutcome_writes out) -> grace.credential.credential_status w = (grace.credential.CredentialState_Revoked tt)).

(* Operation 43: An admitted revoke MUST record revoked by reference, reason as revocation reason and now as revocation instant. *)
Definition operation_43 : Prop :=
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
      (* Operation 43: the call writes exactly one credential, carrying the revoked by reference, the revocation reason, the revocation instant the rule names *)
      List.length (List.filter (fun w => match w with grace.credential_seam.Write_Record _ => true | _ => false end) (grace.credential_seam.revokeOutcome_writes out)) = 1 /\
      (forall w : grace.credential.Credential, In (grace.credential_seam.Write_Record w) (grace.credential_seam.revokeOutcome_writes out) -> grace.credential.credential_revokedByRef w = Some (revokedByRef) /\ grace.credential.credential_revocationReason w = Some (reason) /\ grace.credential.credential_revokedAt w = Some (grace.credential_seam.read_now reads)).
