(* Generated from library/atoms/list.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.list_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.

Section AnyBuild.
Variable deleteList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome).
Variable makeList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome).
Variable renameList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome).

(* Execution Contract Input 3, for [Make List]: IF the name is malformed OR the author is malformed THEN [Make List] MUST answer invalid-request (Execution Contract Input 2 and Input 3). *)
Definition execution_contract_input_3_make_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (name : string) (author : string),
    (* Execution Contract Input 3: the name is malformed OR the author is malformed *)
    (grace.list_seam.runtime_isMalformed rt name = true \/ grace.list_seam.runtime_isMalformed rt author = true) ->
    makeList rt reads name author = inl (grace.list_seam.MakeListRejection_InvalidRequest tt).

(* Execution Contract Input 3, for [Rename List]: IF the list id is malformed OR the name is malformed OR the list id EXCEEDS the string cap THEN [Rename List] MUST answer invalid-request (Execution Contract Input 2 and Input 3). *)
Definition execution_contract_input_3_rename_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string),
    (* Execution Contract Input 3: the list id is malformed OR the name is malformed OR the list id EXCEEDS the string cap *)
    (grace.list_seam.runtime_isMalformed rt listId = true \/ grace.list_seam.runtime_isMalformed rt name = true \/ (Z.of_nat (String.length listId) > (grace.list_seam.runtime_stringCap rt))%Z) ->
    renameList rt reads listId name = inl (grace.list_seam.RenameListRejection_InvalidRequest tt).

(* Execution Contract Input 3, for [Delete List]: IF the list id is malformed OR the list id EXCEEDS the string cap THEN [Delete List] MUST answer invalid-request (Execution Contract Input 2 and Input 3). *)
Definition execution_contract_input_3_delete_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string),
    (* Execution Contract Input 3: the list id is malformed OR the list id EXCEEDS the string cap *)
    (grace.list_seam.runtime_isMalformed rt listId = true \/ (Z.of_nat (String.length listId) > (grace.list_seam.runtime_stringCap rt))%Z) ->
    deleteList rt reads listId = inl (grace.list_seam.DeleteListRejection_InvalidRequest tt).

(* Operation 1, for [Rename List]: IF the list id EQUALS blank THEN [Rename List] and [Delete List] MUST answer invalid-id. *)
Definition operation_1_rename_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string),
    (* not Execution Contract Input 3: the list id is malformed OR the name is malformed OR the list id EXCEEDS the string cap *)
    grace.list_seam.runtime_isMalformed rt listId = false ->
    grace.list_seam.runtime_isMalformed rt name = false ->
    (Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* Operation 1: the list id EQUALS blank *)
    grace.list_seam.runtime_isBlank rt listId = true ->
    renameList rt reads listId name = inl (grace.list_seam.RenameListRejection_InvalidId tt).

(* Operation 1, for [Delete List]: IF the list id EQUALS blank THEN [Rename List] and [Delete List] MUST answer invalid-id. *)
Definition operation_1_delete_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string),
    (* not Execution Contract Input 3: the list id is malformed OR the list id EXCEEDS the string cap *)
    grace.list_seam.runtime_isMalformed rt listId = false ->
    (Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* Operation 1: the list id EQUALS blank *)
    grace.list_seam.runtime_isBlank rt listId = true ->
    deleteList rt reads listId = inl (grace.list_seam.DeleteListRejection_InvalidId tt).

(* Operation 2, for [Make List]: IF the name EQUALS blank OR the name EXCEEDS the string cap THEN [Make List] and [Rename List] MUST answer invalid-name. *)
Definition operation_2_make_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (name : string) (author : string),
    (* not Execution Contract Input 3: the name is malformed OR the author is malformed *)
    grace.list_seam.runtime_isMalformed rt name = false ->
    grace.list_seam.runtime_isMalformed rt author = false ->
    (* Operation 2: the name EQUALS blank OR the name EXCEEDS the string cap *)
    (grace.list_seam.runtime_isBlank rt name = true \/ (Z.of_nat (String.length name) > (grace.list_seam.runtime_stringCap rt))%Z) ->
    makeList rt reads name author = inl (grace.list_seam.MakeListRejection_InvalidName tt).

(* Operation 2, for [Rename List]: IF the name EQUALS blank OR the name EXCEEDS the string cap THEN [Make List] and [Rename List] MUST answer invalid-name. *)
Definition operation_2_rename_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string),
    (* not Execution Contract Input 3: the list id is malformed OR the name is malformed OR the list id EXCEEDS the string cap *)
    grace.list_seam.runtime_isMalformed rt listId = false ->
    grace.list_seam.runtime_isMalformed rt name = false ->
    (Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* not Operation 1: the list id EQUALS blank *)
    grace.list_seam.runtime_isBlank rt listId = false ->
    (* Operation 2: the name EQUALS blank OR the name EXCEEDS the string cap *)
    (grace.list_seam.runtime_isBlank rt name = true \/ (Z.of_nat (String.length name) > (grace.list_seam.runtime_stringCap rt))%Z) ->
    renameList rt reads listId name = inl (grace.list_seam.RenameListRejection_InvalidName tt).

(* Operation 3: IF the author EQUALS blank OR the author EXCEEDS the string cap THEN [Make List] MUST answer invalid-author. *)
Definition operation_3 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (name : string) (author : string),
    (* not Execution Contract Input 3: the name is malformed OR the author is malformed *)
    grace.list_seam.runtime_isMalformed rt name = false ->
    grace.list_seam.runtime_isMalformed rt author = false ->
    (* not Operation 2: the name EQUALS blank OR the name EXCEEDS the string cap *)
    grace.list_seam.runtime_isBlank rt name = false ->
    (Z.of_nat (String.length name) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* Operation 3: the author EQUALS blank OR the author EXCEEDS the string cap *)
    (grace.list_seam.runtime_isBlank rt author = true \/ (Z.of_nat (String.length author) > (grace.list_seam.runtime_stringCap rt))%Z) ->
    makeList rt reads name author = inl (grace.list_seam.MakeListRejection_InvalidAuthor tt).

(* Operation 5: IF no list EXISTS for the list id THEN [Rename List] MUST answer unknown-list. *)
Definition operation_5 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string),
    (* not Execution Contract Input 3: the list id is malformed OR the name is malformed OR the list id EXCEEDS the string cap *)
    grace.list_seam.runtime_isMalformed rt listId = false ->
    grace.list_seam.runtime_isMalformed rt name = false ->
    (Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* not Operation 1: the list id EQUALS blank *)
    grace.list_seam.runtime_isBlank rt listId = false ->
    (* not Operation 2: the name EQUALS blank OR the name EXCEEDS the string cap *)
    grace.list_seam.runtime_isBlank rt name = false ->
    (Z.of_nat (String.length name) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* Operation 5: no list EXISTS for the list id *)
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) (grace.list_seam.read_lists reads) ->
    renameList rt reads listId name = inl (grace.list_seam.RenameListRejection_UnknownList tt).


End AnyBuild.