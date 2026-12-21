(* Generated from library/atoms/ordering.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.ordering_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.ordering grace.ordering_seam grace.ordering_service.

(* Operation 1, for [Place Item]: IF a sequence key OR an item id a writing action is given EQUALS blank THEN the writing action MUST answer invalid-id. *)
Definition operation_1_place_item : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string),
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    (grace.ordering_seam.runtime_isBlank rt sequenceKey = true \/ grace.ordering_seam.runtime_isBlank rt itemId = true) ->
    grace.ordering_service.placeItem rt reads sequenceKey itemId = inl (grace.ordering_seam.PlaceItemRejection_InvalidId tt).

(* Operation 1, for [Move Item]: IF a sequence key OR an item id a writing action is given EQUALS blank THEN the writing action MUST answer invalid-id. *)
Definition operation_1_move_item : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (destination : Z),
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed OR the destination is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    grace.ordering_seam.runtime_isMalformedInt rt destination = false ->
    (* Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    (grace.ordering_seam.runtime_isBlank rt sequenceKey = true \/ grace.ordering_seam.runtime_isBlank rt itemId = true) ->
    grace.ordering_service.moveItem rt reads sequenceKey itemId destination = inl (grace.ordering_seam.MoveItemRejection_InvalidId tt).

(* Operation 1, for [Remove Item]: IF a sequence key OR an item id a writing action is given EQUALS blank THEN the writing action MUST answer invalid-id. *)
Definition operation_1_remove_item : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string),
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    (grace.ordering_seam.runtime_isBlank rt sequenceKey = true \/ grace.ordering_seam.runtime_isBlank rt itemId = true) ->
    grace.ordering_service.removeItem rt reads sequenceKey itemId = inl (grace.ordering_seam.RemoveItemRejection_InvalidId tt).

(* Operation 1, for [Remove Item Everywhere]: IF a sequence key OR an item id a writing action is given EQUALS blank THEN the writing action MUST answer invalid-id. *)
Definition operation_1_remove_item_everywhere : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (itemId : string),
    (* not Execution Contract Input 3: the item id is malformed *)
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    (* Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    (grace.ordering_seam.runtime_isBlank rt itemId = true) ->
    grace.ordering_service.removeItemEverywhere rt reads itemId = inl (grace.ordering_seam.RemoveItemEverywhereRejection_InvalidId tt).

(* Operation 1, for [Remove List Sequence]: IF a sequence key OR an item id a writing action is given EQUALS blank THEN the writing action MUST answer invalid-id. *)
Definition operation_1_remove_list_sequence : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string),
    (* not Execution Contract Input 3: the sequence key is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    (* Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    (grace.ordering_seam.runtime_isBlank rt sequenceKey = true) ->
    grace.ordering_service.removeListSequence rt reads sequenceKey = inl (grace.ordering_seam.RemoveListSequenceRejection_InvalidId tt).

(* Operation 3: IF no entry EXISTS for the item in the sequence THEN [Move Item] MUST answer unknown-item. *)
Definition operation_3 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (destination : Z),
    (* not Execution Contract Input 3: the sequence key is malformed OR the item id is malformed OR the destination is malformed *)
    grace.ordering_seam.runtime_isMalformed rt sequenceKey = false ->
    grace.ordering_seam.runtime_isMalformed rt itemId = false ->
    grace.ordering_seam.runtime_isMalformedInt rt destination = false ->
    (* not Operation 1: a sequence key OR an item id a writing action is given EQUALS blank *)
    grace.ordering_seam.runtime_isBlank rt sequenceKey = false ->
    grace.ordering_seam.runtime_isBlank rt itemId = false ->
    (* Operation 3: no entry EXISTS for the item in the sequence *)
    Forall (fun r : grace.ordering.Entry => ~ (grace.ordering.entry_sequenceKey r = sequenceKey /\ grace.ordering.entry_itemId r = itemId)) (grace.ordering_seam.read_entries reads) ->
    grace.ordering_service.moveItem rt reads sequenceKey itemId destination = inl (grace.ordering_seam.MoveItemRejection_UnknownItem tt).

(* Operation 4: IF the destination IS NOT IN the whole numbers from the first place to the last THEN [Move Item] MUST answer invalid-place. *)
Definition operation_4 : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (destination : Z) (before after : list grace.ordering.Entry) (entry : grace.ordering.Entry),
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
    (* Operation 4: the destination IS NOT IN the whole numbers from the first place to the last *)
    ((destination < 1)%Z \/ (Z.of_nat (List.length (List.filter (fun r : grace.ordering.Entry => String.eqb (grace.ordering.entry_sequenceKey r) sequenceKey) (grace.ordering_seam.read_entries reads))) < destination)%Z) ->
    grace.ordering_service.moveItem rt reads sequenceKey itemId destination = inl (grace.ordering_seam.MoveItemRejection_InvalidPlace tt).
