(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.due_date_service), or any build of the action's type. Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_dueDates (rs : list (grace.due_date.DueDate)) (w : grace.due_date_seam.Write) : list (grace.due_date.DueDate) :=
  match w with
  | grace.due_date_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.due_date.dueDate_itemReference o) (grace.due_date.dueDate_itemReference r))) rs
  | grace.due_date_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.due_date.dueDate_itemReference o) (grace.due_date.dueDate_itemReference k))) rs
  | _ => rs
  end.
Definition after (r : grace.due_date_seam.Read) (ws : list grace.due_date_seam.Write) : grace.due_date_seam.Read :=
  grace.due_date_seam.Build_Read (grace.due_date_seam.read_now r) (List.fold_left put_dueDates ws (grace.due_date_seam.read_dueDates r)).

(* Invariant 1.1: Two due dates MUST NOT share an item reference. *)
Definition invariant_1_1 (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) : Prop :=
  forall a b : grace.due_date.DueDate, In a (grace.due_date_seam.read_dueDates reads) -> In b (grace.due_date_seam.read_dueDates reads) -> grace.due_date.dueDate_itemReference a = grace.due_date.dueDate_itemReference b -> a = b.

(* Invariant 3.1: The atom MUST NOT hold a due day that IS NOT IN the date range. *)
Definition invariant_3_1 (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) : Prop :=
  forall (t : grace.due_date.DueDate), In t (grace.due_date_seam.read_dueDates reads) -> grace.due_date_service.inDateRange (grace.due_date_seam.runtime_readDate rt (grace.due_date.dueDate_dueDay t)) = true.

Section AnyBuild.
Variable clear : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome).
Variable set : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome).

(* Invariant 1.1, kept by [Set]: Two due dates MUST NOT share an item reference. *)
Definition invariant_1_1_kept_by_set : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string) (out : grace.due_date_seam.SetOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    set rt reads itemReference dueDay = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.due_date_seam.setOutcome_writes out)).

(* Invariant 1.1, kept by [Clear]: Two due dates MUST NOT share an item reference. *)
Definition invariant_1_1_kept_by_clear : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (out : grace.due_date_seam.ClearOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    clear rt reads itemReference = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.due_date_seam.clearOutcome_writes out)).

(* Invariant 3.1, kept by [Set]: The atom MUST NOT hold a due day that IS NOT IN the date range. *)
Definition invariant_3_1_kept_by_set : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string) (out : grace.due_date_seam.SetOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    set rt reads itemReference dueDay = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.due_date_seam.setOutcome_writes out)).

(* Invariant 3.1, kept by [Clear]: The atom MUST NOT hold a due day that IS NOT IN the date range. *)
Definition invariant_3_1_kept_by_clear : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (out : grace.due_date_seam.ClearOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    clear rt reads itemReference = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.due_date_seam.clearOutcome_writes out)).


End AnyBuild.