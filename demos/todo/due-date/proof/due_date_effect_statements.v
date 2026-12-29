(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.due_date_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.

Section AnyBuild.
Variable clear : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome).
Variable set : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome).

(* Operation 5: IF no due date EXISTS for the item reference THEN [Set] MUST record EXACTLY ONE due date carrying the item reference AND the due day the call carries. *)
Definition operation_5 : Prop :=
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
    (* Operation 5: no due date EXISTS for the item reference *)
    ~ (exists o : grace.due_date.DueDate, In o (grace.due_date_seam.read_dueDates reads) /\ grace.due_date.dueDate_itemReference o = itemReference) ->
    exists out : grace.due_date_seam.SetOutcome,
      set rt reads itemReference dueDay = inr out /\
      (* Operation 5: the call writes exactly one due date, carrying the item reference and the due day it is given *)
      List.length (List.filter (fun w => match w with grace.due_date_seam.Write_Record _ => true | _ => false end) (grace.due_date_seam.setOutcome_writes out)) = 1 /\
      (forall w : grace.due_date.DueDate, In (grace.due_date_seam.Write_Record w) (grace.due_date_seam.setOutcome_writes out) -> grace.due_date.dueDate_itemReference w = itemReference /\ grace.due_date.dueDate_dueDay w = dueDay).

(* Operation 6: IF a due date EXISTS for the item reference AND the due date's due day DOES NOT EQUAL the due day the call carries THEN [Set] MUST replace the due date's due day with the due day the call carries. *)
Definition operation_6 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string) (before after : list grace.due_date.DueDate) (dueDate : grace.due_date.DueDate),
    (* an admitted call *)
    (* the due date the call addresses: the first of the read's due dates that carries the item reference the call carries *)
    grace.due_date_seam.read_dueDates reads = before ++ dueDate :: after ->
    Forall (fun r : grace.due_date.DueDate => grace.due_date.dueDate_itemReference r <> itemReference) before ->
    grace.due_date.dueDate_itemReference dueDate = itemReference ->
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
    (* not Operation 7: a due date EXISTS for the item reference AND the due date's due day EQUALS the due day the call carries *)
    ~ (grace.due_date.dueDate_itemReference dueDate = itemReference /\ grace.due_date.dueDate_dueDay dueDate = dueDay) ->
    grace.due_date.dueDate_dueDay dueDate <> dueDay ->
    exists out : grace.due_date_seam.SetOutcome,
      set rt reads itemReference dueDay = inr out /\
      (* Operation 6: every due date the call writes carries the due day it is given, and it writes one at least *)
      (exists w : grace.due_date.DueDate, In (grace.due_date_seam.Write_Record w) (grace.due_date_seam.setOutcome_writes out)) /\
      (forall w : grace.due_date.DueDate, In (grace.due_date_seam.Write_Record w) (grace.due_date_seam.setOutcome_writes out) -> grace.due_date.dueDate_dueDay w = dueDay).

(* Operation 9: [Clear] MUST take out the due date carrying the item reference. *)
Definition operation_9 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (before after : list grace.due_date.DueDate) (dueDate : grace.due_date.DueDate),
    (* an admitted call *)
    (* not Operation 10: no due date EXISTS for the item reference *)
    (exists o : grace.due_date.DueDate, In o (grace.due_date_seam.read_dueDates reads) /\ grace.due_date.dueDate_itemReference o = itemReference) ->
    (* the due date the call addresses: the first of the read's due dates that carries the item reference the call carries *)
    grace.due_date_seam.read_dueDates reads = before ++ dueDate :: after ->
    Forall (fun r : grace.due_date.DueDate => grace.due_date.dueDate_itemReference r <> itemReference) before ->
    grace.due_date.dueDate_itemReference dueDate = itemReference ->
    exists out : grace.due_date_seam.ClearOutcome,
      clear rt reads itemReference = inr out /\
      (* Operation 9: the call takes the due date it addresses out *)
      In (grace.due_date_seam.Write_TakeOut dueDate) (grace.due_date_seam.clearOutcome_writes out).

(* Execution Contract Input 4, for [Set]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_set : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string) (before after : list grace.due_date.DueDate) (dueDate : grace.due_date.DueDate),
    (* an admitted call *)
    (* the due date the call addresses: the first of the read's due dates that carries the item reference the call carries *)
    grace.due_date_seam.read_dueDates reads = before ++ dueDate :: after ->
    Forall (fun r : grace.due_date.DueDate => grace.due_date.dueDate_itemReference r <> itemReference) before ->
    grace.due_date.dueDate_itemReference dueDate = itemReference ->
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
    (* not Operation 7: a due date EXISTS for the item reference AND the due date's due day EQUALS the due day the call carries *)
    ~ (grace.due_date.dueDate_itemReference dueDate = itemReference /\ grace.due_date.dueDate_dueDay dueDate = dueDay) ->
    exists out : grace.due_date_seam.SetOutcome,
      set rt reads itemReference dueDay = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the item reference the call carries and the due day the call carries *)
      (forall w : grace.due_date.DueDate, In (grace.due_date_seam.Write_Record w) (grace.due_date_seam.setOutcome_writes out) -> grace.due_date.dueDate_itemReference w = itemReference) /\
      (forall w : grace.due_date.DueDate, In (grace.due_date_seam.Write_Record w) (grace.due_date_seam.setOutcome_writes out) -> grace.due_date.dueDate_dueDay w = dueDay).

(* Execution Contract Read 8, for [Set]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_set : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string) (out : grace.due_date_seam.SetOutcome),
    set rt reads itemReference dueDay = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.due_date_seam.setOutcome_writes out) -> (exists r : grace.due_date.DueDate, w = grace.due_date_seam.Write_Record r).

(* Execution Contract Read 8, for [Clear]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_clear : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (before after : list grace.due_date.DueDate) (dueDate : grace.due_date.DueDate) (out : grace.due_date_seam.ClearOutcome),
    (* the due date the call addresses: the first of the read's due dates that carries the item reference the call carries *)
    grace.due_date_seam.read_dueDates reads = before ++ dueDate :: after ->
    Forall (fun r : grace.due_date.DueDate => grace.due_date.dueDate_itemReference r <> itemReference) before ->
    grace.due_date.dueDate_itemReference dueDate = itemReference ->
    clear rt reads itemReference = inr out ->
    (* every write the call makes is the take out of the due date the call addresses *)
    forall w, In w (grace.due_date_seam.clearOutcome_writes out) -> w = grace.due_date_seam.Write_TakeOut dueDate.


End AnyBuild.