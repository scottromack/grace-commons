(* Generated from library/atoms/ordering.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.ordering_service). Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.ordering grace.ordering_seam grace.ordering_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_entries (rs : list (grace.ordering.Entry)) (w : grace.ordering_seam.Write) : list (grace.ordering.Entry) :=
  match w with
  | grace.ordering_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.ordering.entry_sequenceKey o) (grace.ordering.entry_sequenceKey r) && String.eqb (grace.ordering.entry_itemId o) (grace.ordering.entry_itemId r))) rs
  | grace.ordering_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.ordering.entry_sequenceKey o) (grace.ordering.entry_sequenceKey k) && String.eqb (grace.ordering.entry_itemId o) (grace.ordering.entry_itemId k))) rs
  | _ => rs
  end.
Definition after (r : grace.ordering_seam.Read) (ws : list grace.ordering_seam.Write) : grace.ordering_seam.Read :=
  grace.ordering_seam.Build_Read (grace.ordering_seam.read_now r) (List.fold_left put_entries ws (grace.ordering_seam.read_entries r)).

(* Invariant 1.1: Two entries one sequence carries MUST NOT share an item id. *)
Definition invariant_1_1 (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) : Prop :=
  forall a b : grace.ordering.Entry, In a (grace.ordering_seam.read_entries reads) -> In b (grace.ordering_seam.read_entries reads) -> grace.ordering.entry_sequenceKey a = grace.ordering.entry_sequenceKey b -> grace.ordering.entry_itemId a = grace.ordering.entry_itemId b -> a = b.

(* Invariant 1.1, kept by [Place Item]: Two entries one sequence carries MUST NOT share an item id. *)
Definition invariant_1_1_kept_by_place_item : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (out : grace.ordering_seam.PlaceItemOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.ordering_service.placeItem rt reads sequenceKey itemId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.ordering_seam.placeItemOutcome_writes out)).

(* Invariant 1.1, kept by [Move Item]: Two entries one sequence carries MUST NOT share an item id. *)
Definition invariant_1_1_kept_by_move_item : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (destination : Z) (out : grace.ordering_seam.MoveItemOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.ordering_service.moveItem rt reads sequenceKey itemId destination = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.ordering_seam.moveItemOutcome_writes out)).

(* Invariant 1.1, kept by [Remove Item]: Two entries one sequence carries MUST NOT share an item id. *)
Definition invariant_1_1_kept_by_remove_item : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (itemId : string) (out : grace.ordering_seam.RemoveItemOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.ordering_service.removeItem rt reads sequenceKey itemId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.ordering_seam.removeItemOutcome_writes out)).

(* Invariant 1.1, kept by [Remove Item Everywhere]: Two entries one sequence carries MUST NOT share an item id. *)
Definition invariant_1_1_kept_by_remove_item_everywhere : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (itemId : string) (out : grace.ordering_seam.RemoveItemEverywhereOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.ordering_service.removeItemEverywhere rt reads itemId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.ordering_seam.removeItemEverywhereOutcome_writes out)).

(* Invariant 1.1, kept by [Remove List Sequence]: Two entries one sequence carries MUST NOT share an item id. *)
Definition invariant_1_1_kept_by_remove_list_sequence : Prop :=
  forall (rt : grace.ordering_seam.Runtime) (reads : grace.ordering_seam.Read) (sequenceKey : string) (out : grace.ordering_seam.RemoveListSequenceOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    grace.ordering_service.removeListSequence rt reads sequenceKey = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.ordering_seam.removeListSequenceOutcome_writes out)).
