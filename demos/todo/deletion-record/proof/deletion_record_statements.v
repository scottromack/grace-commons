(* Generated from library/atoms/deletion-record.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.deletion_record_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.deletion_record grace.deletion_record_seam grace.deletion_record_service.

(* Operation 4: IF a deletion record EXISTS for the destroyed pattern and the destroyed id THEN [Record Destruction] MUST answer duplicate. *)
Definition operation_4 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_Duplicate tt).

(* Operation 5: IF destroyed pattern EQUALS blank OR destroyed id EQUALS blank THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_5 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 5: destroyed pattern EQUALS blank OR destroyed id EQUALS blank *)
    (grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = true \/ grace.deletion_record_seam.runtime_isBlank rt destroyedId = true) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 6: IF authority reference EQUALS blank OR actor reference EQUALS blank THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_6 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 6: authority reference EQUALS blank OR actor reference EQUALS blank *)
    (grace.deletion_record_seam.runtime_isBlank rt authorityRef = true \/ grace.deletion_record_seam.runtime_isBlank rt actorRef = true) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 7: IF authority kind IS NOT IN the recognized kinds THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_7 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 7: authority kind IS NOT IN the recognized kinds *)
    grace.deletion_record_seam.runtime_inRecognizedKinds rt authorityKind = false ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 8: IF destroyed pattern EXCEEDS the pattern name cap THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_8 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 8: destroyed pattern EXCEEDS the pattern name cap *)
    (Z.of_nat (String.length destroyedPattern) > (grace.deletion_record_seam.runtime_patternNameCap rt))%Z ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 9: IF destroyed id EXCEEDS the reference cap OR authority reference EXCEEDS the reference cap OR actor reference EXCEEDS the reference cap THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_9 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 9: destroyed id EXCEEDS the reference cap OR authority reference EXCEEDS the reference cap OR actor reference EXCEEDS the reference cap *)
    ((Z.of_nat (String.length destroyedId) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z \/ (Z.of_nat (String.length authorityRef) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z \/ (Z.of_nat (String.length actorRef) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 28: IF a string input of the call is malformed THEN [Record Destruction] MUST answer invalid-request (Execution Contract Input 1). *)
Definition operation_28 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 28: a string input of the call is malformed *)
    ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt destroyedId = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt authorityRef = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt actorRef = true) \/ ((exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isMalformed rt (grace.deletion_record.keyValue_keyWord p) = true)) \/ ((exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isMalformed rt (grace.deletion_record.keyValue_value p) = true))) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 29: IF a key word EQUALS blank OR a key value's value EQUALS blank THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_29 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 29: a key word EQUALS blank OR a key value's value EQUALS blank *)
    ((exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isBlank rt (grace.deletion_record.keyValue_keyWord p) = true) \/ (exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isBlank rt (grace.deletion_record.keyValue_value p) = true)) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 30: IF a key word EXCEEDS the reference cap OR a key value's value EXCEEDS the reference cap THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_30 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 30: a key word EXCEEDS the reference cap OR a key value's value EXCEEDS the reference cap *)
    ((exists p : grace.deletion_record.KeyValue, In p keyValues /\ (Z.of_nat (String.length (grace.deletion_record.keyValue_keyWord p)) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z) \/ (exists p : grace.deletion_record.KeyValue, In p keyValues /\ (Z.of_nat (String.length (grace.deletion_record.keyValue_value p)) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z)) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 31: IF two key values of the call share a key word THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_31 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 31: two key values of the call share a key word *)
    (exists p : grace.deletion_record.KeyValue, In p keyValues /\ (Z.of_nat (List.length (List.filter (fun q : grace.deletion_record.KeyValue => String.eqb (grace.deletion_record.keyValue_keyWord q) (grace.deletion_record.keyValue_keyWord p)) keyValues)) > 1)%Z) ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 32: IF the count of the call's key values EXCEEDS the key value cap THEN [Record Destruction] MUST answer invalid-request. *)
Definition operation_32 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 32: the count of the call's key values EXCEEDS the key value cap *)
    (Z.of_nat (List.length keyValues) > (grace.deletion_record_seam.runtime_keyValueCap rt))%Z ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 33: IF the call's key values are malformed THEN [Record Destruction] MUST answer invalid-request (Execution Contract Input 1). *)
Definition operation_33 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* Operation 33: the call's key values are malformed *)
    grace.deletion_record_seam.runtime_isMalformedKeyValues rt keyValues = true ->
    grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inl (grace.deletion_record_seam.RecordDestructionRejection_InvalidRequest tt).

(* Operation 14: IF destroyed pattern EQUALS blank OR destroyed id EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR destroyed id EXCEEDS the reference cap OR a string input of the call is malformed THEN [Read Deletion Record] MUST answer invalid-request (Execution Contract Query 1, Execution Contract Query 5). *)
Definition operation_14 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string),
    (* Operation 14: destroyed pattern EQUALS blank OR destroyed id EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR destroyed id EXCEEDS the reference cap OR a string input of the call is malformed *)
    (grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = true \/ grace.deletion_record_seam.runtime_isBlank rt destroyedId = true \/ (Z.of_nat (String.length destroyedPattern) > (grace.deletion_record_seam.runtime_patternNameCap rt))%Z \/ (Z.of_nat (String.length destroyedId) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z \/ ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt destroyedId = true))) ->
    grace.deletion_record_service.readDeletionRecord rt reads destroyedPattern destroyedId = inl (grace.deletion_record_seam.ReadDeletionRecordRejection_InvalidRequest tt).

(* Operation 18: IF window end PRECEDES window start THEN [List Destroyed] MUST answer invalid-request. *)
Definition operation_18 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* Operation 18: window end PRECEDES window start *)
    hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt windowEnd) (grace.deletion_record_seam.runtime_instantKey rt windowStart) = true ->
    grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey = inl (grace.deletion_record_seam.ListDestroyedRejection_InvalidRequest tt).

(* Operation 19: IF destroyed pattern EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR a string input of the call is malformed THEN [List Destroyed] MUST answer invalid-request (Execution Contract Query 1, Execution Contract Query 5). *)
Definition operation_19 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* Operation 19: destroyed pattern EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR a string input of the call is malformed *)
    (grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = true \/ (Z.of_nat (String.length destroyedPattern) > (grace.deletion_record_seam.runtime_patternNameCap rt))%Z \/ ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true))) ->
    grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey = inl (grace.deletion_record_seam.ListDestroyedRejection_InvalidRequest tt).

(* Operation 25: IF window start EQUALS blank OR window end EQUALS blank THEN [List Destroyed] MUST answer invalid-request. *)
Definition operation_25 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* Operation 25: window start EQUALS blank OR window end EQUALS blank *)
    (grace.deletion_record_seam.runtime_isBlank rt windowStart = true \/ grace.deletion_record_seam.runtime_isBlank rt windowEnd = true) ->
    grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey = inl (grace.deletion_record_seam.ListDestroyedRejection_InvalidRequest tt).

(* Operation 26: IF continuation key DOES NOT EQUAL blank AND the continuation key is malformed THEN [List Destroyed] MUST answer invalid-request. *)
Definition operation_26 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* Operation 26: continuation key DOES NOT EQUAL blank AND the continuation key is malformed *)
    grace.deletion_record_seam.runtime_isBlankContinuationKey rt continuationKey = false ->
    grace.deletion_record_seam.runtime_isMalformedContinuationKey rt continuationKey = true ->
    grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey = inl (grace.deletion_record_seam.ListDestroyedRejection_InvalidRequest tt).

(* Operation 27: IF window start is malformed OR window end is malformed THEN [List Destroyed] MUST answer invalid-request (Execution Contract Query 1). *)
Definition operation_27 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* Operation 27: window start is malformed OR window end is malformed *)
    (grace.deletion_record_seam.runtime_isMalformedInstant rt windowStart = true \/ grace.deletion_record_seam.runtime_isMalformedInstant rt windowEnd = true) ->
    grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey = inl (grace.deletion_record_seam.ListDestroyedRejection_InvalidRequest tt).
