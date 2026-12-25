(* Deletion Record's rules of the form `[Action] MUST NOT <verb>`: each statement generated from its rule's tree
   (deletion_record_frame_statements.v). Clock dependence 2 is proved here by the shared proof for the caller form
   (caller_form, call_form.v, Task's); the other statements of the module are not proved yet. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.Bool.Bool.
Require Import hydra.lib.base hydra.core.lib.ordering hydra.core.lib.lists hydra.core.lib.equality.
Require Import grace.deletion_record grace.deletion_record_seam grace.deletion_record_service.
Require Import refusal_form call_form deletion_record_frame_statements.
Import ListNotations.

Theorem clock_dependence_2_holds : deletion_record_frame_statements.clock_dependence_2. Proof. caller_form. Qed.

Print Assumptions clock_dependence_2_holds.
