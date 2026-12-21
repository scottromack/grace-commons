(* Generated from library/atoms/ordering.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.ordering_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.ordering grace.ordering_seam grace.ordering_service.

(* Operation 9: IF the item holds an entry in the sequence THEN [Place Item] MUST NOT write. *)
Definition operation_9 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string),
    (* every call *)
    (* Operation 9: the item holds an entry in the sequence *)
    (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey o = sequenceKey /\ grace.ordering.entry_itemId o = itemId) ->
    match grace.ordering_service.placeItem rt reads sequenceKey itemId with
    | inr out => (* Operation 9: the call writes nothing *)
        grace.ordering_seam.placeItemOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 12: IF the destination EQUALS the entry's place THEN [Move Item] MUST NOT write. *)
Definition operation_12 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (destination : Z) (before after : list grace.ordering.Entry) (entry : grace.ordering.Entry),
    (* every call *)
    (* the entry the call addresses: the first of the read's entries that carries the sequence key and item id the call carries *)
    grace.ordering_seam.read_entries reads = before ++ entry :: after ->
    Forall (fun r : grace.ordering.Entry => ~ (grace.ordering.entry_sequenceKey r = sequenceKey /\ grace.ordering.entry_itemId r = itemId)) before ->
    grace.ordering.entry_sequenceKey entry = sequenceKey ->
    grace.ordering.entry_itemId entry = itemId ->
    (* Operation 12: the destination EQUALS the entry's place *)
    destination = grace.ordering.entry_place entry ->
    match grace.ordering_service.moveItem rt reads sequenceKey itemId destination with
    | inr out => (* Operation 12: the call writes nothing *)
        grace.ordering_seam.moveItemOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 11: IF the item holds no entry in the sequence THEN [Remove Item] MUST NOT write. *)
Definition operation_11 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string),
    (* every call *)
    (* Operation 11: the item holds no entry in the sequence *)
    ~ (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey o = sequenceKey /\ grace.ordering.entry_itemId o = itemId) ->
    match grace.ordering_service.removeItem rt reads sequenceKey itemId with
    | inr out => (* Operation 11: the call writes nothing *)
        grace.ordering_seam.removeItemOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 16: IF no entry carries the item id THEN [Remove Item Everywhere] MUST NOT write. *)
Definition operation_16 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (itemId : string),
    (* every call *)
    (* Operation 16: no entry carries the item id *)
    ~ (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_itemId o = itemId) ->
    match grace.ordering_service.removeItemEverywhere rt reads itemId with
    | inr out => (* Operation 16: the call writes nothing *)
        grace.ordering_seam.removeItemEverywhereOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 19: IF no entry carries the sequence key THEN [Remove List Sequence] MUST NOT write. *)
Definition operation_19 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string),
    (* every call *)
    (* Operation 19: no entry carries the sequence key *)
    ~ (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey o = sequenceKey) ->
    match grace.ordering_service.removeListSequence rt reads sequenceKey with
    | inr out => (* Operation 19: the call writes nothing *)
        grace.ordering_seam.removeListSequenceOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 8: [Read Order] MUST NOT write. *)
Definition operation_8 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string),
    (* every call *)
    match grace.ordering_service.readOrder rt reads sequenceKey with
    | inr out => (* Operation 8: the call writes nothing *)
        grace.ordering_seam.readOrderOutcome_writes out = nil
    | inl _ => True
    end.
