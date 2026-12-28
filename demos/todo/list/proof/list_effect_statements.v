(* Generated from library/atoms/list.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.list_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.list grace.list_seam grace.list_service.

Section AnyBuild.
Variable deleteList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , (sum) (grace.list_seam.DeleteListRejection) (grace.list_seam.DeleteListOutcome).
Variable makeList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.MakeListRejection) (grace.list_seam.MakeListOutcome).
Variable renameList : forall (_ : grace.list_seam.Runtime) , forall (_ : grace.list_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.list_seam.RenameListRejection) (grace.list_seam.RenameListOutcome).

(* List 1: [Make List] MUST give the list the list id the host allocated for the call. *)
Definition list_1 : Prop :=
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
      (* List 1: every list the call writes carries the list id it is given, and it writes one at least *)
      (exists w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.makeListOutcome_writes out)) /\
      (forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.makeListOutcome_writes out) -> grace.list.list_listId w = (grace.list_seam.read_allocatedListId reads)).

(* List 4: IF the name the call carries DOES NOT EQUAL the list's name THEN [Rename List] MUST replace the list's name with the name the call carries. *)
Definition list_4 : Prop :=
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
    (* not Operation 7: the name the call carries EQUALS the list's name *)
    name <> grace.list.list_name list ->
    exists out : grace.list_seam.RenameListOutcome,
      renameList rt reads listId name = inr out /\
      (* List 4: every list the call writes carries the name it is given, and it writes one at least *)
      (exists w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.renameListOutcome_writes out)) /\
      (forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.renameListOutcome_writes out) -> grace.list.list_name w = name).

(* List 6: [Delete List] MUST take out the list. *)
Definition list_6 : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (before after : list grace.list.List) (list : grace.list.List),
    (* an admitted call *)
    (* not Execution Contract Input 3: the list id is malformed OR the list id EXCEEDS the string cap *)
    grace.list_seam.runtime_isMalformed rt listId = false ->
    (Z.of_nat (String.length listId) <= (grace.list_seam.runtime_stringCap rt))%Z ->
    (* not Operation 1: the list id EQUALS blank *)
    grace.list_seam.runtime_isBlank rt listId = false ->
    (* not Operation 9: no list EXISTS for the list id *)
    (exists o : grace.list.List, In o (grace.list_seam.read_lists reads) /\ grace.list.list_listId o = listId) ->
    (* the list the call addresses: the first of the read's lists that carries the list id the call carries *)
    grace.list_seam.read_lists reads = before ++ list :: after ->
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->
    grace.list.list_listId list = listId ->
    exists out : grace.list_seam.DeleteListOutcome,
      deleteList rt reads listId = inr out /\
      (* List 6: the call takes the list it addresses out *)
      In (grace.list_seam.Write_TakeOut (grace.list.list_listId list)) (grace.list_seam.deleteListOutcome_writes out).

(* Execution Contract Input 4, for [Make List]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_make_list : Prop :=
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
      (* Execution Contract Input 4: every list the call writes carries the name the call carries and the author the call carries *)
      (forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.makeListOutcome_writes out) -> grace.list.list_name w = name) /\
      (forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.makeListOutcome_writes out) -> grace.list.list_author w = author).

(* Execution Contract Input 4, for [Rename List]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_rename_list : Prop :=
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
    (* not Operation 7: the name the call carries EQUALS the list's name *)
    name <> grace.list.list_name list ->
    exists out : grace.list_seam.RenameListOutcome,
      renameList rt reads listId name = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the list id the call carries and the name the call carries *)
      (forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.renameListOutcome_writes out) -> grace.list.list_listId w = listId) /\
      (forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.renameListOutcome_writes out) -> grace.list.list_name w = name).

(* Execution Contract Read 8, for [Make List]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_make_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (name : string) (author : string) (out : grace.list_seam.MakeListOutcome),
    makeList rt reads name author = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.list_seam.makeListOutcome_writes out) -> (exists r : grace.list.List, w = grace.list_seam.Write_Record r).

(* Execution Contract Read 8, for [Rename List]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_rename_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string) (out : grace.list_seam.RenameListOutcome),
    renameList rt reads listId name = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.list_seam.renameListOutcome_writes out) -> (exists r : grace.list.List, w = grace.list_seam.Write_Record r).

(* Execution Contract Read 8, the fields, for [Rename List]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (list id, name named). *)
Definition execution_contract_read_8_fields_rename_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (name : string) (before after : list grace.list.List) (list : grace.list.List) (out : grace.list_seam.RenameListOutcome),
    (* the list the call addresses: the first of the read's lists that carries the list id the call carries *)
    grace.list_seam.read_lists reads = before ++ list :: after ->
    Forall (fun r : grace.list.List => grace.list.list_listId r <> listId) before ->
    grace.list.list_listId list = listId ->
    renameList rt reads listId name = inr out ->
    forall w : grace.list.List, In (grace.list_seam.Write_Record w) (grace.list_seam.renameListOutcome_writes out) -> grace.list.list_listId w = grace.list.list_listId list ->
      grace.list.list_author w = grace.list.list_author list.

(* Execution Contract Read 8, for [Delete List]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_delete_list : Prop :=
  forall (rt : grace.list_seam.Runtime) (reads : grace.list_seam.Read) (listId : string) (out : grace.list_seam.DeleteListOutcome),
    deleteList rt reads listId = inr out ->
    (* every write the call makes is one a rule of the action names: a take out *)
    forall w, In w (grace.list_seam.deleteListOutcome_writes out) -> w = grace.list_seam.Write_TakeOut listId.


End AnyBuild.