(* Generated from library/atoms/deletion-record.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.deletion_record_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.deletion_record grace.deletion_record_seam grace.deletion_record_service.

(* Operation 3: [Record Destruction] MUST answer recorded. *)
Definition operation_3 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)),
    (* an admitted call *)
    (* not Operation 4: a deletion record EXISTS for the destroyed pattern and the destroyed id *)
    ~ (exists o : grace.deletion_record.DeletionRecord, In o (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern o = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId o = destroyedId) ->
    (* not Operation 5: destroyed pattern EQUALS blank OR destroyed id EQUALS blank *)
    grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = false ->
    grace.deletion_record_seam.runtime_isBlank rt destroyedId = false ->
    (* not Operation 6: authority reference EQUALS blank OR actor reference EQUALS blank *)
    grace.deletion_record_seam.runtime_isBlank rt authorityRef = false ->
    grace.deletion_record_seam.runtime_isBlank rt actorRef = false ->
    (* not Operation 7: authority kind IS NOT IN the recognized kinds *)
    grace.deletion_record_seam.runtime_inRecognizedKinds rt authorityKind = true ->
    (* not Operation 8: destroyed pattern EXCEEDS the pattern name cap *)
    (Z.of_nat (String.length destroyedPattern) <= (grace.deletion_record_seam.runtime_patternNameCap rt))%Z ->
    (* not Operation 9: destroyed id EXCEEDS the reference cap OR authority reference EXCEEDS the reference cap OR actor reference EXCEEDS the reference cap *)
    (Z.of_nat (String.length destroyedId) <= (grace.deletion_record_seam.runtime_referenceCap rt))%Z ->
    (Z.of_nat (String.length authorityRef) <= (grace.deletion_record_seam.runtime_referenceCap rt))%Z ->
    (Z.of_nat (String.length actorRef) <= (grace.deletion_record_seam.runtime_referenceCap rt))%Z ->
    (* not Operation 28: a string input of the call is malformed *)
    ~ ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt destroyedId = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt authorityRef = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt actorRef = true) \/ ((exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isMalformed rt (grace.deletion_record.keyValue_keyWord p) = true)) \/ ((exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isMalformed rt (grace.deletion_record.keyValue_value p) = true))) ->
    (* not Operation 29: a key word EQUALS blank OR a key value's value EQUALS blank *)
    ~ (exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isBlank rt (grace.deletion_record.keyValue_keyWord p) = true) ->
    ~ (exists p : grace.deletion_record.KeyValue, In p keyValues /\ grace.deletion_record_seam.runtime_isBlank rt (grace.deletion_record.keyValue_value p) = true) ->
    (* not Operation 30: a key word EXCEEDS the reference cap OR a key value's value EXCEEDS the reference cap *)
    ~ (exists p : grace.deletion_record.KeyValue, In p keyValues /\ (Z.of_nat (String.length (grace.deletion_record.keyValue_keyWord p)) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z) ->
    ~ (exists p : grace.deletion_record.KeyValue, In p keyValues /\ (Z.of_nat (String.length (grace.deletion_record.keyValue_value p)) > (grace.deletion_record_seam.runtime_referenceCap rt))%Z) ->
    (* not Operation 31: two key values of the call share a key word *)
    ~ (exists p : grace.deletion_record.KeyValue, In p keyValues /\ (Z.of_nat (List.length (List.filter (fun q : grace.deletion_record.KeyValue => String.eqb (grace.deletion_record.keyValue_keyWord q) (grace.deletion_record.keyValue_keyWord p)) keyValues)) > 1)%Z) ->
    (* not Operation 32: the count of the call's key values EXCEEDS the key value cap *)
    (Z.of_nat (List.length keyValues) <= (grace.deletion_record_seam.runtime_keyValueCap rt))%Z ->
    (* not Operation 33: the call's key values are malformed *)
    grace.deletion_record_seam.runtime_isMalformedKeyValues rt keyValues = false ->
    (* not Execution Contract Input 3: the destroyed pattern is malformed OR the destroyed id is malformed OR the authority kind is malformed OR the authority ref is malformed OR the actor ref is malformed *)
    grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = false ->
    grace.deletion_record_seam.runtime_isMalformed rt destroyedId = false ->
    grace.deletion_record_seam.runtime_isMalformed rt authorityKind = false ->
    grace.deletion_record_seam.runtime_isMalformed rt authorityRef = false ->
    grace.deletion_record_seam.runtime_isMalformed rt actorRef = false ->
    exists out : grace.deletion_record_seam.RecordDestructionOutcome,
      grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues = inr out /\
      (* Operation 3: the call answers recorded *)
      grace.deletion_record_seam.recordDestructionOutcome_answer out = "recorded"%string.

(* Operation 12: [Read Deletion Record] MUST answer the deletion record the destroyed pattern and the destroyed id identify. *)
Definition operation_12 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (before after : list grace.deletion_record.DeletionRecord) (deletionRecord : grace.deletion_record.DeletionRecord),
    (* an admitted call *)
    (* not Operation 14: destroyed pattern EQUALS blank OR destroyed id EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR destroyed id EXCEEDS the reference cap OR a string input of the call is malformed *)
    grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = false ->
    grace.deletion_record_seam.runtime_isBlank rt destroyedId = false ->
    (Z.of_nat (String.length destroyedPattern) <= (grace.deletion_record_seam.runtime_patternNameCap rt))%Z ->
    (Z.of_nat (String.length destroyedId) <= (grace.deletion_record_seam.runtime_referenceCap rt))%Z ->
    ~ ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt destroyedId = true)) ->
    (* not Execution Contract Input 3: the destroyed pattern is malformed OR the destroyed id is malformed *)
    grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = false ->
    grace.deletion_record_seam.runtime_isMalformed rt destroyedId = false ->
    (* the deletion record the call addresses: the first of the read's deletion records that carries the destroyed pattern and destroyed id the call carries *)
    grace.deletion_record_seam.read_deletionRecords reads = before ++ deletionRecord :: after ->
    Forall (fun r : grace.deletion_record.DeletionRecord => ~ (grace.deletion_record.deletionRecord_destroyedPattern r = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId r = destroyedId)) before ->
    grace.deletion_record.deletionRecord_destroyedPattern deletionRecord = destroyedPattern ->
    grace.deletion_record.deletionRecord_destroyedId deletionRecord = destroyedId ->
    exists out : grace.deletion_record_seam.ReadDeletionRecordOutcome,
      grace.deletion_record_service.readDeletionRecord rt reads destroyedPattern destroyedId = inr out /\
      (* Operation 12: the call answers deletionrecord, carrying the deletion record the call addresses *)
      grace.deletion_record_seam.readDeletionRecordOutcome_answer out = (grace.deletion_record_seam.ReadDeletionRecordAnswer_DeletionRecord deletionRecord).

(* Operation 13: IF no deletion record EXISTS for the destroyed pattern and the destroyed id THEN [Read Deletion Record] MUST answer none. *)
Definition operation_13 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string),
    (* an admitted call *)
    (* not Operation 14: destroyed pattern EQUALS blank OR destroyed id EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR destroyed id EXCEEDS the reference cap OR a string input of the call is malformed *)
    grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = false ->
    grace.deletion_record_seam.runtime_isBlank rt destroyedId = false ->
    (Z.of_nat (String.length destroyedPattern) <= (grace.deletion_record_seam.runtime_patternNameCap rt))%Z ->
    (Z.of_nat (String.length destroyedId) <= (grace.deletion_record_seam.runtime_referenceCap rt))%Z ->
    ~ ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true) \/ (grace.deletion_record_seam.runtime_isMalformed rt destroyedId = true)) ->
    (* not Execution Contract Input 3: the destroyed pattern is malformed OR the destroyed id is malformed *)
    grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = false ->
    grace.deletion_record_seam.runtime_isMalformed rt destroyedId = false ->
    (* Operation 13: no deletion record EXISTS for the destroyed pattern and the destroyed id *)
    Forall (fun r : grace.deletion_record.DeletionRecord => ~ (grace.deletion_record.deletionRecord_destroyedPattern r = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId r = destroyedId)) (grace.deletion_record_seam.read_deletionRecords reads) ->
    exists out : grace.deletion_record_seam.ReadDeletionRecordOutcome,
      grace.deletion_record_service.readDeletionRecord rt reads destroyedPattern destroyedId = inr out /\
      (* Operation 13: the call answers none *)
      grace.deletion_record_seam.readDeletionRecordOutcome_answer out = (grace.deletion_record_seam.ReadDeletionRecordAnswer_None tt).

(* Operation 15: [List Destroyed] MUST answer the matching deletion records with the earliest listing keys, up to the page size. *)
Definition operation_15 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* an admitted call *)
    (* not Operation 18: window end PRECEDES window start *)
    ~ (hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt windowEnd) (grace.deletion_record_seam.runtime_instantKey rt windowStart) = true) ->
    (* not Operation 19: destroyed pattern EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR a string input of the call is malformed *)
    grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = false ->
    (Z.of_nat (String.length destroyedPattern) <= (grace.deletion_record_seam.runtime_patternNameCap rt))%Z ->
    ~ ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true)) ->
    (* not Operation 25: window start EQUALS blank OR window end EQUALS blank *)
    grace.deletion_record_seam.runtime_isBlank rt windowStart = false ->
    grace.deletion_record_seam.runtime_isBlank rt windowEnd = false ->
    (* not Operation 26: continuation key DOES NOT EQUAL blank AND the continuation key is malformed *)
    ~ (grace.deletion_record_seam.runtime_isBlankContinuationKey rt continuationKey = false /\ grace.deletion_record_seam.runtime_isMalformedContinuationKey rt continuationKey = true) ->
    (* not Operation 27: window start is malformed OR window end is malformed *)
    grace.deletion_record_seam.runtime_isMalformedInstant rt windowStart = false ->
    grace.deletion_record_seam.runtime_isMalformedInstant rt windowEnd = false ->
    (* not Execution Contract Input 3: the destroyed pattern is malformed *)
    grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = false ->
    exists out : grace.deletion_record_seam.ListDestroyedOutcome,
      grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey = inr out /\
      (* Operation 15: no more than the page size, none of the matching deletion records left out before one answered, and every one where fewer than the page size are answered *)
      (Z.of_nat (List.length (grace.deletion_record_seam.listDestroyedOutcome_answer out)) <= (grace.deletion_record_seam.runtime_pageSize rt))%Z /\
      (forall t : grace.deletion_record.DeletionRecord, In t (grace.deletion_record_seam.listDestroyedOutcome_answer out) -> forall m : grace.deletion_record.DeletionRecord, In m (grace.deletion_record_seam.read_deletionRecords reads) -> grace.deletion_record.deletionRecord_destroyedPattern m = destroyedPattern /\ hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant m)) (grace.deletion_record_seam.runtime_instantKey rt windowStart) = false /\ hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant m)) (grace.deletion_record_seam.runtime_instantKey rt windowEnd) = true /\ (grace.deletion_record_seam.runtime_isBlankContinuationKey rt continuationKey = true \/ grace.deletion_record_seam.runtime_listingKeyAfter rt continuationKey (grace.deletion_record.deletionRecord_destructionInstant m) (grace.deletion_record.deletionRecord_destroyedId m) = true) -> ~ In m (grace.deletion_record_seam.listDestroyedOutcome_answer out) -> ~ (hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant m)) (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant t)) = true \/ ((grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant m)) = (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant t)) /\ hydra.core.lib.ordering.lt (grace.deletion_record.deletionRecord_destroyedId m) (grace.deletion_record.deletionRecord_destroyedId t) = true))) /\
      ((Z.of_nat (List.length (grace.deletion_record_seam.listDestroyedOutcome_answer out)) < (grace.deletion_record_seam.runtime_pageSize rt))%Z -> forall m : grace.deletion_record.DeletionRecord, In m (grace.deletion_record_seam.read_deletionRecords reads) -> grace.deletion_record.deletionRecord_destroyedPattern m = destroyedPattern /\ hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant m)) (grace.deletion_record_seam.runtime_instantKey rt windowStart) = false /\ hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant m)) (grace.deletion_record_seam.runtime_instantKey rt windowEnd) = true /\ (grace.deletion_record_seam.runtime_isBlankContinuationKey rt continuationKey = true \/ grace.deletion_record_seam.runtime_listingKeyAfter rt continuationKey (grace.deletion_record.deletionRecord_destructionInstant m) (grace.deletion_record.deletionRecord_destroyedId m) = true) -> In m (grace.deletion_record_seam.listDestroyedOutcome_answer out)).

(* Operation 16: [List Destroyed] MUST order the answer by destruction instant, then by destroyed id (Execution Contract Read 5). *)
Definition operation_16 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* an admitted call *)
    (* not Operation 18: window end PRECEDES window start *)
    ~ (hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt windowEnd) (grace.deletion_record_seam.runtime_instantKey rt windowStart) = true) ->
    (* not Operation 19: destroyed pattern EQUALS blank OR destroyed pattern EXCEEDS the pattern name cap OR a string input of the call is malformed *)
    grace.deletion_record_seam.runtime_isBlank rt destroyedPattern = false ->
    (Z.of_nat (String.length destroyedPattern) <= (grace.deletion_record_seam.runtime_patternNameCap rt))%Z ->
    ~ ((grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = true)) ->
    (* not Operation 25: window start EQUALS blank OR window end EQUALS blank *)
    grace.deletion_record_seam.runtime_isBlank rt windowStart = false ->
    grace.deletion_record_seam.runtime_isBlank rt windowEnd = false ->
    (* not Operation 26: continuation key DOES NOT EQUAL blank AND the continuation key is malformed *)
    ~ (grace.deletion_record_seam.runtime_isBlankContinuationKey rt continuationKey = false /\ grace.deletion_record_seam.runtime_isMalformedContinuationKey rt continuationKey = true) ->
    (* not Operation 27: window start is malformed OR window end is malformed *)
    grace.deletion_record_seam.runtime_isMalformedInstant rt windowStart = false ->
    grace.deletion_record_seam.runtime_isMalformedInstant rt windowEnd = false ->
    (* not Execution Contract Input 3: the destroyed pattern is malformed *)
    grace.deletion_record_seam.runtime_isMalformed rt destroyedPattern = false ->
    exists out : grace.deletion_record_seam.ListDestroyedOutcome,
      grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey = inr out /\
      (* Operation 16: no deletion record the call answers comes, by destruction instant then destroyed id, before one it answers ahead of it *)
      (forall (before after : list grace.deletion_record.DeletionRecord) (a : grace.deletion_record.DeletionRecord), (grace.deletion_record_seam.listDestroyedOutcome_answer out) = before ++ a :: after -> Forall (fun b : grace.deletion_record.DeletionRecord => ~ (hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant b)) (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant a)) = true \/ ((grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant b)) = (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant a)) /\ hydra.core.lib.ordering.lt (grace.deletion_record.deletionRecord_destroyedId b) (grace.deletion_record.deletionRecord_destroyedId a) = true))) after).
