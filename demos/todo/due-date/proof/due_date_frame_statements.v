(* Generated from library/atoms/due-date.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.due_date_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.due_date grace.due_date_seam grace.due_date_service.

Section AnyBuild.
Variable clear : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ClearOutcome).
Variable read : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , (sum) (unit) (grace.due_date_seam.ReadOutcome).
Variable set : forall (_ : grace.due_date_seam.Runtime) , forall (_ : grace.due_date_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.due_date_seam.SetRejection) (grace.due_date_seam.SetOutcome).

(* Operation 7: IF a due date EXISTS for the item reference AND the due date's due day EQUALS the due day the call carries THEN [Set] MUST NOT write. *)
Definition operation_7 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string) (dueDay : string) (before after : list grace.due_date.DueDate) (dueDate : grace.due_date.DueDate),
    (* every call *)
    (* the due date the call addresses: the first of the read's due dates that carries the item reference the call carries *)
    grace.due_date_seam.read_dueDates reads = before ++ dueDate :: after ->
    Forall (fun r : grace.due_date.DueDate => grace.due_date.dueDate_itemReference r <> itemReference) before ->
    grace.due_date.dueDate_itemReference dueDate = itemReference ->
    grace.due_date.dueDate_dueDay dueDate = dueDay ->
    match set rt reads itemReference dueDay with
    | inr out => (* Operation 7: the call writes nothing *)
        grace.due_date_seam.setOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 10: IF no due date EXISTS for the item reference THEN [Clear] MUST NOT write. *)
Definition operation_10 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string),
    (* every call *)
    (* Operation 10: no due date EXISTS for the item reference *)
    ~ (exists o : grace.due_date.DueDate, In o (grace.due_date_seam.read_dueDates reads) /\ grace.due_date.dueDate_itemReference o = itemReference) ->
    match clear rt reads itemReference with
    | inr out => (* Operation 10: the call writes nothing *)
        grace.due_date_seam.clearOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 16: [Read] MUST NOT write. *)
Definition operation_16 : Prop :=
  forall (rt : grace.due_date_seam.Runtime) (reads : grace.due_date_seam.Read) (itemReference : string),
    (* every call *)
    match read rt reads itemReference with
    | inr out => (* Operation 16: the call writes nothing *)
        grace.due_date_seam.readOutcome_writes out = nil
    | inl _ => True
    end.


End AnyBuild.