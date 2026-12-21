(* Generated from library/atoms/ordering.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.ordering_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.ordering grace.ordering_seam grace.ordering_service.

(* Ordering 2: IF the item holds no entry in the sequence THEN [Place Item] MUST record ONE entry, the entry carrying the bottom. *)
Definition ordering_2 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    (* not Operation 9: the item holds an entry in the sequence *)
    ~ (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey o = sequenceKey /\ grace.ordering.entry_itemId o = itemId) ->
    exists out : grace.ordering_seam.PlaceItemOutcome,
      grace.ordering_service.placeItem rt reads sequenceKey itemId = inr out /\
      (* Ordering 2: the call writes exactly one entry, carrying the place the bottom names *)
      List.length (List.filter (fun w => match w with grace.ordering_seam.Write_Record _ => true | _ => false end) (grace.ordering_seam.placeItemOutcome_writes out)) = 1 /\
      (forall w : grace.ordering.Entry, In (grace.ordering_seam.Write_Record w) (grace.ordering_seam.placeItemOutcome_writes out) -> grace.ordering.entry_place w = (Z.of_nat (List.length (List.filter (fun r : grace.ordering.Entry => String.eqb (grace.ordering.entry_sequenceKey r) sequenceKey) (grace.ordering_seam.read_entries reads))) + 1)%Z).

(* Ordering 3: IF the destination DOES NOT EQUAL the entry's place THEN [Move Item] MUST replace the entry's place with the destination. *)
Definition ordering_3 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (destination : Z) (before after : list grace.ordering.Entry) (entry : grace.ordering.Entry),
    (* an admitted call *)
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed OR the destination is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    grace.ordering_seam.runtime_isMalformedInt rt destination = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    (* the entry the call addresses: the first of the read's entries that carries the sequence key and item id the call carries *)
    grace.ordering_seam.read_entries reads = before ++ entry :: after ->
    Forall (fun r : grace.ordering.Entry => ~ (grace.ordering.entry_sequenceKey r = sequenceKey /\ grace.ordering.entry_itemId r = itemId)) before ->
    grace.ordering.entry_sequenceKey entry = sequenceKey ->
    grace.ordering.entry_itemId entry = itemId ->
    (* not Operation 4: the destination IS NOT IN the whole numbers from the first place to the last *)
    (1 <= destination)%Z /\ (destination <= Z.of_nat (List.length (List.filter (fun r : grace.ordering.Entry => String.eqb (grace.ordering.entry_sequenceKey r) sequenceKey) (grace.ordering_seam.read_entries reads))))%Z ->
    (* not Operation 12: the destination EQUALS the entry's place *)
    destination <> grace.ordering.entry_place entry ->
    exists out : grace.ordering_seam.MoveItemOutcome,
      grace.ordering_service.moveItem rt reads sequenceKey itemId destination = inr out /\
      (* Ordering 3: the call writes the entry it addresses carrying the place it is given (the others it writes are the run's renumbering) *)
      (exists w : grace.ordering.Entry, In (grace.ordering_seam.Write_Record w) (grace.ordering_seam.moveItemOutcome_writes out) /\ grace.ordering.entry_sequenceKey w = grace.ordering.entry_sequenceKey entry /\ grace.ordering.entry_itemId w = grace.ordering.entry_itemId entry /\ grace.ordering.entry_place w = destination).

(* Ordering 4: [Remove Item] MUST take out the item's entry. *)
Definition ordering_4 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (before after : list grace.ordering.Entry) (entry : grace.ordering.Entry),
    (* an admitted call *)
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    (* not Operation 11: the item holds no entry in the sequence *)
    (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey o = sequenceKey /\ grace.ordering.entry_itemId o = itemId) ->
    (* the entry the call addresses: the first of the read's entries that carries the sequence key and item id the call carries *)
    grace.ordering_seam.read_entries reads = before ++ entry :: after ->
    Forall (fun r : grace.ordering.Entry => ~ (grace.ordering.entry_sequenceKey r = sequenceKey /\ grace.ordering.entry_itemId r = itemId)) before ->
    grace.ordering.entry_sequenceKey entry = sequenceKey ->
    grace.ordering.entry_itemId entry = itemId ->
    exists out : grace.ordering_seam.RemoveItemOutcome,
      grace.ordering_service.removeItem rt reads sequenceKey itemId = inr out /\
      (* Ordering 4: the call takes the entry it addresses out *)
      In (grace.ordering_seam.Write_TakeOut entry) (grace.ordering_seam.removeItemOutcome_writes out).

(* Operation 14: [Remove Item Everywhere] MUST take out EVERY entry that carries the item id. *)
Definition operation_14 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (itemId : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    (* not Operation 16: no entry carries the item id *)
    (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_itemId o = itemId) ->
    exists out : grace.ordering_seam.RemoveItemEverywhereOutcome,
      grace.ordering_service.removeItemEverywhere rt reads itemId = inr out /\
      (* Operation 14: every entry the read holds that carries the item id the call carries is taken out *)
      (forall t : grace.ordering.Entry, In t (grace.ordering_seam.read_entries reads) -> grace.ordering.entry_itemId t = itemId -> In (grace.ordering_seam.Write_TakeOut t) (grace.ordering_seam.removeItemEverywhereOutcome_writes out)).

(* Operation 17: [Remove List Sequence] MUST take out EVERY entry that carries the sequence key. *)
Definition operation_17 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the sequence key is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    (* not Operation 19: no entry carries the sequence key *)
    (exists o : grace.ordering.Entry, In o (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey o = sequenceKey) ->
    exists out : grace.ordering_seam.RemoveListSequenceOutcome,
      grace.ordering_service.removeListSequence rt reads sequenceKey = inr out /\
      (* Operation 17: every entry the read holds that carries the sequence key the call carries is taken out *)
      (forall t : grace.ordering.Entry, In t (grace.ordering_seam.read_entries reads) -> grace.ordering.entry_sequenceKey t = sequenceKey -> In (grace.ordering_seam.Write_TakeOut t) (grace.ordering_seam.removeListSequenceOutcome_writes out)).
