(* Generated from library/atoms/list.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.list_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.

Section AnyBuild.
Variable deleteList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome).
Variable makeList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome).
Variable readList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome).
Variable renameList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome).

(* Identity 3: [Make List] MUST NOT take a list id from the business caller. *)
Definition identity_3 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (name : string) (author : string) (name' : string) (author' : string),
    (* two calls on one read, each carrying any inputs *)
    match makeList rt reads name author, grace.list_service.makeList rt reads name' author' with
    | inr out, inr out' => (* Identity 3: every list the two calls write carries one list id, whatever each carries *)
        forall w w' : grace.list_seam.Write, In w (grace.list_seam.makeListOutcome_writes out) -> In w' (grace.list_seam.makeListOutcome_writes out') ->
        match w, w' with grace.list_seam.Write_Record r, grace.list_seam.Write_Record r' => grace.list.list_listId r = grace.list.list_listId r' | _, _ => True end
    | _, _ => True
    end.

(* Operation 7: IF the name the call carries EQUALS the list's name THEN [Rename List] MUST NOT write. *)
Definition operation_7 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string) (before after : list grace.list.List) (list : grace.list.List),
    (* every call *)
    (* the list the call addresses: the first of the read's lists that carries the list id the call carries *)
    grace.list_seam.read_lists reads = before ++ list :: after ->
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->
    grace.list.list_listId list = listId ->
    (* Operation 7: the name the call carries EQUALS the list's name *)
    name = grace.list.list_name list ->
    match renameList rt reads listId name with
    | inr out => (* Operation 7: the call writes nothing *)
        grace.list_seam.renameListOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 9: IF no list carries the list id THEN [Delete List] MUST NOT write. *)
Definition operation_9 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string),
    (* every call *)
    (* Operation 9: no list carries the list id *)
    ~ (exists o : grace.list.List, In o (grace.list_seam.read_lists reads) /\ grace.list.list_listId o = listId) ->
    match deleteList rt reads listId with
    | inr out => (* Operation 9: the call writes nothing *)
        grace.list_seam.deleteListOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 12: [Read List] MUST NOT write. *)
Definition operation_12 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string),
    (* every call *)
    match readList rt reads listId with
    | inr out => (* Operation 12: the call writes nothing *)
        grace.list_seam.readListOutcome_writes out = nil
    | inl _ => True
    end.


End AnyBuild.