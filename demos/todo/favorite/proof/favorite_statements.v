(* Generated from library/atoms/favorite.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.favorite_service). Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.favorite grace.favorite_seam grace.favorite_service.

(* Operation 1, for [Mark]: IF the person reference EQUALS blank OR the person reference EXCEEDS the string cap THEN a writing action MUST answer invalid-person-reference. *)
Definition operation_1_mark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    (grace.favorite_seam.runtime_isBlank rt personReference = true \/ (Z.of_nat (String.length personReference) > (grace.favorite_seam.runtime_stringCap rt))%Z) ->
    grace.favorite_service.mark rt reads personReference itemReference = inl (grace.favorite_seam.MarkRejection_InvalidPersonReference tt).

(* Operation 1, for [Unmark]: IF the person reference EQUALS blank OR the person reference EXCEEDS the string cap THEN a writing action MUST answer invalid-person-reference. *)
Definition operation_1_unmark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    (grace.favorite_seam.runtime_isBlank rt personReference = true \/ (Z.of_nat (String.length personReference) > (grace.favorite_seam.runtime_stringCap rt))%Z) ->
    grace.favorite_service.unmark rt reads personReference itemReference = inl (grace.favorite_seam.UnmarkRejection_InvalidPersonReference tt).

(* Operation 2, for [Mark]: IF the item reference EQUALS blank OR the item reference EXCEEDS the string cap THEN a writing action MUST answer invalid-item-reference. *)
Definition operation_2_mark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* not Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    (* Operation 2: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    (grace.favorite_seam.runtime_isBlank rt itemReference = true \/ (Z.of_nat (String.length itemReference) > (grace.favorite_seam.runtime_stringCap rt))%Z) ->
    grace.favorite_service.mark rt reads personReference itemReference = inl (grace.favorite_seam.MarkRejection_InvalidItemReference tt).

(* Operation 2, for [Unmark]: IF the item reference EQUALS blank OR the item reference EXCEEDS the string cap THEN a writing action MUST answer invalid-item-reference. *)
Definition operation_2_unmark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* not Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    (* Operation 2: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    (grace.favorite_seam.runtime_isBlank rt itemReference = true \/ (Z.of_nat (String.length itemReference) > (grace.favorite_seam.runtime_stringCap rt))%Z) ->
    grace.favorite_service.unmark rt reads personReference itemReference = inl (grace.favorite_seam.UnmarkRejection_InvalidItemReference tt).

(* Operation 20, for [Mark]: IF the person reference is malformed THEN a writing action MUST answer invalid-person-reference (Execution Contract Input 1). *)
Definition operation_20_mark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = true ->
    grace.favorite_service.mark rt reads personReference itemReference = inl (grace.favorite_seam.MarkRejection_InvalidPersonReference tt).

(* Operation 20, for [Unmark]: IF the person reference is malformed THEN a writing action MUST answer invalid-person-reference (Execution Contract Input 1). *)
Definition operation_20_unmark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = true ->
    grace.favorite_service.unmark rt reads personReference itemReference = inl (grace.favorite_seam.UnmarkRejection_InvalidPersonReference tt).

(* Operation 21, for [Mark]: IF the item reference is malformed THEN a writing action MUST answer invalid-item-reference (Execution Contract Input 1). *)
Definition operation_21_mark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* not Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    (* Operation 21: the item reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt itemReference = true ->
    grace.favorite_service.mark rt reads personReference itemReference = inl (grace.favorite_seam.MarkRejection_InvalidItemReference tt).

(* Operation 21, for [Unmark]: IF the item reference is malformed THEN a writing action MUST answer invalid-item-reference (Execution Contract Input 1). *)
Definition operation_21_unmark : Prop :=
  forall (rt : grace.favorite_seam.Runtime) (reads : grace.favorite_seam.Read) (personReference : string) (itemReference : string),
    (* not Operation 1: the person reference EQUALS blank OR the person reference EXCEEDS the string cap *)
    grace.favorite_seam.runtime_isBlank rt personReference = false ->
    (Z.of_nat (String.length personReference) <= (grace.favorite_seam.runtime_stringCap rt))%Z ->
    (* not Operation 20: the person reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt personReference = false ->
    (* Operation 21: the item reference is malformed *)
    grace.favorite_seam.runtime_isMalformed rt itemReference = true ->
    grace.favorite_service.unmark rt reads personReference itemReference = inl (grace.favorite_seam.UnmarkRejection_InvalidItemReference tt).
