(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.due_date_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.

Section AnyBuild.
Variable clear : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome).
Variable read : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome).
Variable set : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome).

(* Operation 8: [Set] MUST answer ok. *)
Definition operation_8 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string),
    (* an admitted call *)
    (* not Operation 1: the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    grace.due_date_seam.runtime_isBlank rt itemReference = false ->
    (Z.of_nat (String.length itemReference) <= (grace.due_date_seam.runtime_stringCap rt))%Z ->
    (* not Operation 2: the item reference is malformed *)
    grace.due_date_seam.runtime_isMalformed rt itemReference = false ->
    (* not Operation 3: the due day EQUALS blank OR the due day IS NOT IN the date range *)
    grace.due_date_seam.runtime_isBlank rt dueDay = false ->
    grace.due_date_service.inDateRange (grace.due_date_seam.runtime_readDate rt dueDay) = true ->
    (* not Operation 4: the due day is malformed *)
    grace.due_date_seam.runtime_isMalformed rt dueDay = false ->
    exists out : grace.due_date_seam.SetOutcome,
      set rt reads itemReference dueDay = inr out /\
      (* Operation 8: the call answers ok *)
      grace.due_date_seam.setOutcome_answer out = "ok"%string.

(* Operation 11: IF the item reference is malformed THEN [Clear] MUST answer ok (Execution Contract Input 3). *)
Definition operation_11 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string),
    (* an admitted call *)
    (* Operation 11: the item reference is malformed *)
    grace.due_date_seam.runtime_isMalformed rt itemReference = true ->
    exists out : grace.due_date_seam.ClearOutcome,
      clear rt reads itemReference = inr out /\
      (* Operation 11: the call answers ok *)
      grace.due_date_seam.clearOutcome_answer out = "ok"%string.

(* Operation 12: [Clear] MUST answer ok. *)
Definition operation_12 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string),
    (* an admitted call *)
    exists out : grace.due_date_seam.ClearOutcome,
      clear rt reads itemReference = inr out /\
      (* Operation 12: the call answers ok *)
      grace.due_date_seam.clearOutcome_answer out = "ok"%string.

(* Operation 13: IF a due date EXISTS for the item reference THEN [Read] MUST answer found, carrying the due date's due day. *)
Definition operation_13 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (before after : list grace.due_date.DueDate) (dueDate : grace.due_date.DueDate),
    (* an admitted call *)
    (* Operation 13: a due date EXISTS for the item reference; the due date the call addresses: the first of the read's due dates that carries the item reference the call carries *)
    grace.due_date_seam.read_dueDates reads = before ++ dueDate :: after ->
    Forall (fun r : grace.due_date.DueDate => grace.due_date.dueDate_itemReference r <> itemReference) before ->
    grace.due_date.dueDate_itemReference dueDate = itemReference ->
    (* not Operation 15: the item reference is malformed OR the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    grace.due_date_seam.runtime_isMalformed rt itemReference = false ->
    grace.due_date_seam.runtime_isBlank rt itemReference = false ->
    (Z.of_nat (String.length itemReference) <= (grace.due_date_seam.runtime_stringCap rt))%Z ->
    exists out : grace.due_date_seam.ReadOutcome,
      read rt reads itemReference = inr out /\
      (* Operation 13: the call answers found, carrying the due day of the due date the call addresses *)
      grace.due_date_seam.readOutcome_answer out = (grace.due_date_seam.ReadAnswer_Found (grace.due_date_seam.Build_ReadFound (grace.due_date.dueDate_dueDay dueDate))).

(* Operation 14: IF no due date EXISTS for the item reference THEN [Read] MUST answer none. *)
Definition operation_14 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string),
    (* an admitted call *)
    (* Operation 14: no due date EXISTS for the item reference *)
    Forall (fun r : grace.due_date.DueDate => grace.due_date.dueDate_itemReference r <> itemReference) (grace.due_date_seam.read_dueDates reads) ->
    exists out : grace.due_date_seam.ReadOutcome,
      read rt reads itemReference = inr out /\
      (* Operation 14: the call answers none *)
      grace.due_date_seam.readOutcome_answer out = (grace.due_date_seam.ReadAnswer_None tt).

(* Operation 15: IF the item reference is malformed OR the item reference EQUALS blank OR the item reference EXCEEDS the string cap THEN [Read] MUST answer none (Execution Contract Query 5). *)
Definition operation_15 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string),
    (* an admitted call *)
    (* Operation 15: the item reference is malformed OR the item reference EQUALS blank OR the item reference EXCEEDS the string cap *)
    (grace.due_date_seam.runtime_isMalformed rt itemReference = true) \/ (grace.due_date_seam.runtime_isBlank rt itemReference = true) \/ ((Z.of_nat (String.length itemReference) > (grace.due_date_seam.runtime_stringCap rt))%Z) ->
    exists out : grace.due_date_seam.ReadOutcome,
      read rt reads itemReference = inr out /\
      (* Operation 15: the call answers none *)
      grace.due_date_seam.readOutcome_answer out = (grace.due_date_seam.ReadAnswer_None tt).


End AnyBuild.