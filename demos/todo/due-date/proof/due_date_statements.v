(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.due_date_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.

Section AnyBuild.
Variable set : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome).

(* Operation 1: IF the item reference EQUALS blank OR the item reference EXCEEDS the string cap THEN [Set] MUST answer invalid-item-reference. *)
Definition operation_1 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string),
    (* Operation 1: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    (grace.due_date_seam.runtime_isBlank rt itemReference = true \/ (Z.of_nat (String.length itemReference) > (grace.due_date_seam.runtime_stringCap rt))%Z) ->
    set rt reads itemReference dueDay = inl (grace.due_date_seam.SetRejection_InvalidItemReference tt).

(* Operation 2: IF the item reference is malformed THEN [Set] MUST answer invalid-item-reference (Execution Contract Input 1). *)
Definition operation_2 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string),
    (* Operation 2: the item reference is malformed *)
    grace.due_date_seam.runtime_isMalformed rt itemReference = true ->
    set rt reads itemReference dueDay = inl (grace.due_date_seam.SetRejection_InvalidItemReference tt).

(* Operation 3: IF the due day EQUALS blank OR the due day IS NOT IN the date range THEN [Set] MUST answer invalid-date. *)
Definition operation_3 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string),
    (* not Operation 1: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    grace.due_date_seam.runtime_isBlank rt itemReference = false ->
    (Z.of_nat (String.length itemReference) <= (grace.due_date_seam.runtime_stringCap rt))%Z ->
    (* not Operation 2: the item reference is malformed *)
    grace.due_date_seam.runtime_isMalformed rt itemReference = false ->
    (* Operation 3: the due day EQUALS blank OR the due day IS NOT IN the date range *)
    (grace.due_date_seam.runtime_isBlank rt dueDay = true \/ grace.due_date_service.inDateRange (grace.due_date_seam.runtime_readDate rt dueDay) = false) ->
    set rt reads itemReference dueDay = inl (grace.due_date_seam.SetRejection_InvalidDate tt).

(* Operation 4: IF the due day is malformed THEN [Set] MUST answer invalid-date (Execution Contract Input 1). *)
Definition operation_4 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string),
    (* not Operation 1: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    grace.due_date_seam.runtime_isBlank rt itemReference = false ->
    (Z.of_nat (String.length itemReference) <= (grace.due_date_seam.runtime_stringCap rt))%Z ->
    (* not Operation 2: the item reference is malformed *)
    grace.due_date_seam.runtime_isMalformed rt itemReference = false ->
    (* Operation 4: the due day is malformed *)
    grace.due_date_seam.runtime_isMalformed rt dueDay = true ->
    set rt reads itemReference dueDay = inl (grace.due_date_seam.SetRejection_InvalidDate tt).


End AnyBuild.