(* Generated from library/atoms/deletion-record.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.deletion_record_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.deletion_record grace.deletion_record_seam grace.deletion_record_service.

(* Operation 20: [Read Deletion Record] MUST NOT write. *)
Definition operation_20 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string),
    (* every call *)
    match grace.deletion_record_service.readDeletionRecord rt reads destroyedPattern destroyedId with
    | inr out => (* Operation 20: the call writes nothing *)
        grace.deletion_record_seam.readDeletionRecordOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 21: [List Destroyed] MUST NOT write. *)
Definition operation_21 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* every call *)
    match grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey with
    | inr out => (* Operation 21: the call writes nothing *)
        grace.deletion_record_seam.listDestroyedOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 24: [List Destroyed] MUST NOT answer a deletion record that is not a matching deletion record. *)
Definition operation_24 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (windowStart : string) (windowEnd : string) (continuationKey : grace.deletion_record_seam.ContinuationKey),
    (* every call *)
    match grace.deletion_record_service.listDestroyed rt reads destroyedPattern windowStart windowEnd continuationKey with
    | inr out => (* Operation 24: every deletion record the call answers is a matching one the read holds *)
        (forall t : grace.deletion_record.DeletionRecord, In t (grace.deletion_record_seam.listDestroyedOutcome_answer out) -> In t (grace.deletion_record_seam.read_deletionRecords reads) /\ grace.deletion_record.deletionRecord_destroyedPattern t = destroyedPattern /\ hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant t)) (grace.deletion_record_seam.runtime_instantKey rt windowStart) = false /\ hydra.core.lib.ordering.lt (grace.deletion_record_seam.runtime_instantKey rt (grace.deletion_record.deletionRecord_destructionInstant t)) (grace.deletion_record_seam.runtime_instantKey rt windowEnd) = true /\ (grace.deletion_record_seam.runtime_isBlankContinuationKey rt continuationKey = true \/ grace.deletion_record_seam.runtime_listingKeyAfter rt continuationKey (grace.deletion_record.deletionRecord_destructionInstant t) (grace.deletion_record.deletionRecord_destroyedId t) = true))
    | inl _ => True
    end.

(* Clock dependence 2: [Record Destruction] MUST NOT accept a caller-supplied destruction instant. *)
Definition clock_dependence_2 : Prop :=
  forall (rt : grace.deletion_record_seam.Runtime) (reads : grace.deletion_record_seam.Read) (destroyedPattern : string) (destroyedId : string) (authorityKind : string) (authorityRef : string) (actorRef : string) (keyValues : (list) (grace.deletion_record.KeyValue)) (destroyedPattern' : string) (destroyedId' : string) (authorityKind' : string) (authorityRef' : string) (actorRef' : string) (keyValues' : (list) (grace.deletion_record.KeyValue)),
    (* two calls on one read, each carrying any inputs *)
    match grace.deletion_record_service.recordDestruction rt reads destroyedPattern destroyedId authorityKind authorityRef actorRef keyValues, grace.deletion_record_service.recordDestruction rt reads destroyedPattern' destroyedId' authorityKind' authorityRef' actorRef' keyValues' with
    | inr out, inr out' => (* Clock dependence 2: every deletion record the two calls write carries one destruction instant, whatever each carries *)
        forall w w' : grace.deletion_record_seam.Write, In w (grace.deletion_record_seam.recordDestructionOutcome_writes out) -> In w' (grace.deletion_record_seam.recordDestructionOutcome_writes out') ->
        match w, w' with grace.deletion_record_seam.Write_Record r, grace.deletion_record_seam.Write_Record r' => grace.deletion_record.deletionRecord_destructionInstant r = grace.deletion_record.deletionRecord_destructionInstant r' | _, _ => True end
    | _, _ => True
    end.
