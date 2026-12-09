(* Generated from library/atoms/deletion-record.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.deletion_record_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.deletion_record grace.deletion_record_seam grace.deletion_record_service.

(* Operation 1: [Record Destruction] MUST record EXACTLY ONE deletion record per successful call, carrying the call's destroyed pattern, destroyed id, authority kind, authority reference, actor reference and key values. *)
Definition operation_1 : Prop :=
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
      (* Operation 1: the call writes exactly one deletion record, carrying the destroyed pattern, the destroyed id, the authority kind, the authority reference, the actor reference, the key values it is given *)
      List.length (List.filter (fun w => match w with grace.deletion_record_seam.Write_Record _ => true | _ => false end) (grace.deletion_record_seam.recordDestructionOutcome_writes out)) = 1 /\
      (forall w : grace.deletion_record.DeletionRecord, In (grace.deletion_record_seam.Write_Record w) (grace.deletion_record_seam.recordDestructionOutcome_writes out) -> grace.deletion_record.deletionRecord_destroyedPattern w = destroyedPattern /\ grace.deletion_record.deletionRecord_destroyedId w = destroyedId /\ grace.deletion_record.deletionRecord_authorityKind w = authorityKind /\ grace.deletion_record.deletionRecord_authorityRef w = authorityRef /\ grace.deletion_record.deletionRecord_actorRef w = actorRef /\ grace.deletion_record.deletionRecord_keyValues w = keyValues).

(* Operation 2: [Record Destruction] MUST stamp destruction instant from the injected now. *)
Definition operation_2 : Prop :=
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
      (* Operation 2: every deletion record the call writes carries the destruction instant it is given, and it writes one at least *)
      (exists w : grace.deletion_record.DeletionRecord, In (grace.deletion_record_seam.Write_Record w) (grace.deletion_record_seam.recordDestructionOutcome_writes out)) /\
      (forall w : grace.deletion_record.DeletionRecord, In (grace.deletion_record_seam.Write_Record w) (grace.deletion_record_seam.recordDestructionOutcome_writes out) -> grace.deletion_record.deletionRecord_destructionInstant w = grace.deletion_record_seam.read_now reads).
