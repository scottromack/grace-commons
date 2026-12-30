(* Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step-rocq; never edited. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import hydra.lib.base hydra.core.lib.lists hydra.core.lib.logic hydra.core.lib.optionals.
Require Import grace.shared_todo_seam grace.shared_todo_service key_form key_witness shared_todo_value_statements.
Import ListNotations. Open Scope string_scope.

Theorem value_key_invite_4_w1_holds : value_key_invite_4_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_invite_4_w1_holds.

Theorem reach_invite_Invitation_Initiate_holds : reach_invite_Invitation_Initiate.
Proof. unfold reach_invite_Invitation_Initiate. reach true ["valid"; "x"; "permitted"; "x"; "x"; "none"; "x"]. Qed.
Print Assumptions reach_invite_Invitation_Initiate_holds.

Theorem value_key_invite_4_w2_holds : value_key_invite_4_w2.
Proof. same_proof. Qed.
Print Assumptions value_key_invite_4_w2_holds.

Theorem reach_invite_list_Ordering_Place_Item_holds : reach_invite_list_Ordering_Place_Item.
Proof. unfold reach_invite_list_Ordering_Place_Item. reach true ["valid"; "x"; "permitted"; "x"; "x"; "none"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_invite_list_Ordering_Place_Item_holds.

Theorem absent_key_invite_4_holds : absent_key_invite_4.
Proof. unfold absent_key_invite_4. say_absent true ["valid"; "x"; "permitted"; "x"; "none"]. Qed.
Print Assumptions absent_key_invite_4_holds.

Theorem value_key_acceptAndSignUp_7_w1_holds : value_key_acceptAndSignUp_7_w1.
Proof. same_proof. Qed.
Print Assumptions value_key_acceptAndSignUp_7_w1_holds.

Theorem reach_acceptAndSignUp_list_Ordering_Place_Item_holds : reach_acceptAndSignUp_list_Ordering_Place_Item.
Proof. unfold reach_acceptAndSignUp_list_Ordering_Place_Item. reach false ["x"; "x"; "x"; "x"; "x"; "x"; "x"; "x"]. Qed.
Print Assumptions reach_acceptAndSignUp_list_Ordering_Place_Item_holds.

Theorem absent_key_acceptAndSignUp_7_holds : absent_key_acceptAndSignUp_7.
Proof. unfold absent_key_acceptAndSignUp_7. say_absent false ["x"; "x"; "x"; "x"; "x"; "x"; "x"; "none"]. Qed.
Print Assumptions absent_key_acceptAndSignUp_7_holds.

