(* Generated from library/atoms/list.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.list_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.

Section AnyBuild.
Variable deleteList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome).
Variable makeList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome).
Variable readList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (unit) (grace.list_seam.ReadListOutcome).
Variable renameList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome).

(* Operation 4: [Make List] MUST answer the list's list id. *)
Definition operation_4 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (name : string) (author : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the name is malformed OR the author is malformed *)
    grace.list_seam.runtime_isMalformed rt name = false ->
    grace.list_seam.runtime_isMalformed rt author = false ->
    (* not Operation 2: the name EQUALS blank OR the name EXCEEDS the string cap *)
    grace.list_seam.runtime_isBlank rt name = false ->
    (Z.of_nat (String.length name) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* not Operation 3: the author EQUALS blank OR the author EXCEEDS the string cap *)
    grace.list_seam.runtime_isBlank rt author = false ->
    (Z.of_nat (String.length author) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    exists out : grace.list_seam.MakeListOutcome,
      makeList rt reads name author = inr out /\
      (* Operation 4: the call answers the list id of the list it writes, and it writes one at least *)
      (exists w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.makeListOutcome_writes out)) /\
      (forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.makeListOutcome_writes out) -> grace.list_seam.makeListOutcome_answer out = grace.list.list_listId w).

(* Operation 6: [Rename List] MUST answer ok. *)
Definition operation_6 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string) (before after : list grace.list.List) (list : grace.list.List),
    (* an admitted call *)
    (* not Execution Contract Input 3: the list id is malformed OR the name is malformed OR the list id EXCEEDS the string cap *)
    grace.list_seam.runtime_isMalformed rt listId = false ->
    grace.list_seam.runtime_isMalformed rt name = false ->
    (Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* not Operation 1: the list id EQUALS blank *)
    grace.list_seam.runtime_isBlank rt listId = false ->
    (* not Operation 2: the name EQUALS blank OR the name EXCEEDS the string cap *)
    grace.list_seam.runtime_isBlank rt name = false ->
    (Z.of_nat (String.length name) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* the list the call addresses: the first of the read's lists that carries the list id the call carries *)
    grace.list_seam.read_lists reads = before ++ list :: after ->
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->
    grace.list.list_listId list = listId ->
    exists out : grace.list_seam.RenameListOutcome,
      renameList rt reads listId name = inr out /\
      (* Operation 6: the call answers ok *)
      grace.list_seam.renameListOutcome_answer out = "ok"%string.

(* Operation 8: [Delete List] MUST answer ok. *)
Definition operation_8 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string),
    (* an admitted call *)
    (* not Execution Contract Input 3: the list id is malformed OR the list id EXCEEDS the string cap *)
    grace.list_seam.runtime_isMalformed rt listId = false ->
    (Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* not Operation 1: the list id EQUALS blank *)
    grace.list_seam.runtime_isBlank rt listId = false ->
    exists out : grace.list_seam.DeleteListOutcome,
      deleteList rt reads listId = inr out /\
      (* Operation 8: the call answers ok *)
      grace.list_seam.deleteListOutcome_answer out = "ok"%string.

(* Operation 10: IF a list EXISTS for the list id THEN [Read List] MUST answer the list's name AND author. *)
Definition operation_10 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (before after : list grace.list.List) (list : grace.list.List),
    (* an admitted call *)
    (* Operation 10: a list EXISTS for the list id; the list the call addresses: the first of the read's lists that carries the list id the call carries *)
    grace.list_seam.read_lists reads = before ++ list :: after ->
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->
    grace.list.list_listId list = listId ->
    exists out : grace.list_seam.ReadListOutcome,
      readList rt reads listId = inr out /\
      (* Operation 10: the call answers found, carrying the name, author of the list the call addresses *)
      grace.list_seam.readListOutcome_answer out = (grace.list_seam.ReadListAnswer_Found (grace.list_seam.Build_ReadListFound (grace.list.list_name list) (grace.list.list_author list))).

(* Operation 11: IF no list EXISTS for the list id THEN [Read List] MUST answer none. *)
Definition operation_11 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string),
    (* an admitted call *)
    (* Operation 11: no list EXISTS for the list id *)
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) (grace.list_seam.read_lists reads) ->
    exists out : grace.list_seam.ReadListOutcome,
      readList rt reads listId = inr out /\
      (* Operation 11: the call answers none *)
      grace.list_seam.readListOutcome_answer out = (grace.list_seam.ReadListAnswer_None tt).


End AnyBuild.