(* Generated from library/atoms/list.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.list_service), or any build of the action's type. Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_lists (rs : list (grace.list.List)) (w : grace.list_seam.Write) : list (grace.list.List) :=
  match w with
  | grace.list_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.list.list_listId o) (grace.list.list_listId r))) rs
  | grace.list_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.list.list_listId o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.list_seam.Read) (ws : list grace.list_seam.Write) : grace.list_seam.Read :=
  grace.list_seam.Build_Read (grace.list_seam.read_now r) (grace.list_seam.read_allocatedListId r) (List.fold_left put_lists ws (grace.list_seam.read_lists r)).

(* Invariant 1.1: A list id MUST NOT name two list records. *)
Definition invariant_1_1 (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) : Prop :=
  forall a b : grace.list.List, In a (grace.list_seam.read_lists reads) -> In b (grace.list_seam.read_lists reads) -> grace.list.list_listId a = grace.list.list_listId b -> a = b.

Section AnyBuild.
Variable deleteList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome).
Variable makeList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome).
Variable renameList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome).

(* Invariant 1.1, kept by [Make List]: A list id MUST NOT name two list records. *)
Definition invariant_1_1_kept_by_make_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (name : string) (author : string) (out : grace.list_seam.MakeListOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    makeList rt reads name author = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.list_seam.makeListOutcome_writes out)).

(* Invariant 1.1, kept by [Rename List]: A list id MUST NOT name two list records. *)
Definition invariant_1_1_kept_by_rename_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string) (out : grace.list_seam.RenameListOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    renameList rt reads listId name = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.list_seam.renameListOutcome_writes out)).

(* Invariant 1.1, kept by [Delete List]: A list id MUST NOT name two list records. *)
Definition invariant_1_1_kept_by_delete_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (out : grace.list_seam.DeleteListOutcome),
    (* the invariant holds of the read *)
    invariant_1_1 rt reads ->
    deleteList rt reads listId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_1_1 rt (after reads (grace.list_seam.deleteListOutcome_writes out)).

(* Invariant 2.1, of [Rename List]: A list's author MUST NOT change between two versions of the list. *)
Definition invariant_2_1_unchanging_rename_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string) (before after : list grace.list.List) (list : grace.list.List) (out : grace.list_seam.RenameListOutcome),
    (* the list the call addresses: the first of the read's lists that carries the list id the call carries *)
    grace.list_seam.read_lists reads = before ++ list :: after ->
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->
    grace.list.list_listId list = listId ->
    renameList rt reads listId name = inr out ->
    (* every list the call writes carries the addressed one's value of each field *)
    forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.renameListOutcome_writes out) -> grace.list.list_author w = grace.list.list_author list.

(* Invariant 2.1, of [Delete List]: A list's author MUST NOT change between two versions of the list. *)
Definition invariant_2_1_unchanging_delete_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (before after : list grace.list.List) (list : grace.list.List) (out : grace.list_seam.DeleteListOutcome),
    (* the list the call addresses: the first of the read's lists that carries the list id the call carries *)
    grace.list_seam.read_lists reads = before ++ list :: after ->
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->
    grace.list.list_listId list = listId ->
    deleteList rt reads listId = inr out ->
    (* every list the call writes carries the addressed one's value of each field *)
    forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.deleteListOutcome_writes out) -> grace.list.list_author w = grace.list.list_author list.


End AnyBuild.