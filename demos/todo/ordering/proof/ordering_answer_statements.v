(* Generated from library/atoms/ordering.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.ordering_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.ordering grace.ordering_seam grace.ordering_service.

(* Operation 2: [Place Item] MUST answer the place of the item's entry. *)
Definition operation_2 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    exists out : grace.ordering_seam.PlaceItemOutcome,
      grace.ordering_service.placeItem rt reads sequenceKey itemId = inr out /\
      (* Operation 2: the call answers the place of the entry carrying its key after the call: the one it writes under the key, or, writing none, the one the read holds *)
      ((exists w : grace.ordering.Entry, In (grace.ordering_seam.Write_Record w) (grace.ordering_seam.placeItemOutcome_writes out) /\ grace.ordering.entry_sequenceKey w = sequenceKey /\ grace.ordering.entry_itemId w = itemId /\ grace.ordering_seam.placeItemOutcome_answer out = grace.ordering.entry_place w) \/ ((forall w : grace.ordering.Entry, In (grace.ordering_seam.Write_Record w) (grace.ordering_seam.placeItemOutcome_writes out) -> ~ (grace.ordering.entry_sequenceKey w = sequenceKey /\ grace.ordering.entry_itemId w = itemId)) /\ exists e : grace.ordering.Entry, In e (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey e = sequenceKey /\ grace.ordering.entry_itemId e = itemId /\ grace.ordering_seam.placeItemOutcome_answer out = grace.ordering.entry_place e)).

(* Operation 10: [Move Item] MUST answer the entry's new place. *)
Definition operation_10 : Prop :=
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
    exists out : grace.ordering_seam.MoveItemOutcome,
      grace.ordering_service.moveItem rt reads sequenceKey itemId destination = inr out /\
      (* Operation 10: the call answers the place of the entry carrying its key after the call: the one it writes under the key, or, writing none, the one the read holds *)
      ((exists w : grace.ordering.Entry, In (grace.ordering_seam.Write_Record w) (grace.ordering_seam.moveItemOutcome_writes out) /\ grace.ordering.entry_sequenceKey w = sequenceKey /\ grace.ordering.entry_itemId w = itemId /\ grace.ordering_seam.moveItemOutcome_answer out = grace.ordering.entry_place w) \/ ((forall w : grace.ordering.Entry, In (grace.ordering_seam.Write_Record w) (grace.ordering_seam.moveItemOutcome_writes out) -> ~ (grace.ordering.entry_sequenceKey w = sequenceKey /\ grace.ordering.entry_itemId w = itemId)) /\ exists e : grace.ordering.Entry, In e (grace.ordering_seam.read_entries reads) /\ grace.ordering.entry_sequenceKey e = sequenceKey /\ grace.ordering.entry_itemId e = itemId /\ grace.ordering_seam.moveItemOutcome_answer out = grace.ordering.entry_place e)).

(* Operation 5: [Remove Item] MUST answer ok. *)
Definition operation_5 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    exists out : grace.ordering_seam.RemoveItemOutcome,
      grace.ordering_service.removeItem rt reads sequenceKey itemId = inr out /\
      (* Operation 5: the call answers ok *)
      grace.ordering_seam.removeItemOutcome_answer out = "ok"%string.

(* Operation 15: [Remove Item Everywhere] MUST answer ok. *)
Definition operation_15 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (itemId : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    exists out : grace.ordering_seam.RemoveItemEverywhereOutcome,
      grace.ordering_service.removeItemEverywhere rt reads itemId = inr out /\
      (* Operation 15: the call answers ok *)
      grace.ordering_seam.removeItemEverywhereOutcome_answer out = "ok"%string.

(* Operation 18: [Remove List Sequence] MUST answer ok. *)
Definition operation_18 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the sequence key is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    exists out : grace.ordering_seam.RemoveListSequenceOutcome,
      grace.ordering_service.removeListSequence rt reads sequenceKey = inr out /\
      (* Operation 18: the call answers ok *)
      grace.ordering_seam.removeListSequenceOutcome_answer out = "ok"%string.

(* Operation 7: [Read Order] MUST answer an empty list for a sequence key whose sequence holds no entry. *)
Definition operation_7 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string),
    (* an admitted call *)
    (* Operation 7: no entry the read holds carries the sequence key *)
    Forall (fun e : grace.ordering.Entry => grace.ordering.entry_sequenceKey e <> sequenceKey) (grace.ordering_seam.read_entries reads) ->
    exists out : grace.ordering_seam.ReadOrderOutcome,
      grace.ordering_service.readOrder rt reads sequenceKey = inr out /\
      (* Operation 7: the call answers an empty sequence *)
      (grace.ordering_seam.readOrderOutcome_answer out) = nil.
