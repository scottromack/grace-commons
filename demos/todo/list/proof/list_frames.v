(* List's rules of the form `[Action] MUST NOT <verb>`: each statement generated from its rule's tree
   (list_frame_statements.v) and proved here over every call by the shared proof for a frame (frame_form,
   call_form.v, Task's), Identity 3 by the shared proof for the caller form (caller_form, call_form.v). *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.list grace.list_seam grace.list_service.
Require Import equality refusal_form list_refusals call_form list_frame_statements.
Import ListNotations.

Theorem identity_3_holds : list_frame_statements.identity_3 grace.list_service.makeList. Proof. caller_form. Qed.
Theorem operation_7_holds : list_frame_statements.operation_7 grace.list_service.renameList. Proof. frame_form. Qed.
Theorem operation_9_holds : list_frame_statements.operation_9 grace.list_service.deleteList. Proof. frame_form. Qed.
Theorem operation_12_holds : list_frame_statements.operation_12 grace.list_service.readList. Proof. frame_form. Qed.

Print Assumptions identity_3_holds.
Print Assumptions operation_7_holds.
Print Assumptions operation_9_holds.
Print Assumptions operation_12_holds.
