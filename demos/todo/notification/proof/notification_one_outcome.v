(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: any two builds that
   pass every statement of the folder about an action give the same answer and the same set of writes on every call of it,
   each through the printed function (outcome_form.v, one line an action). The statements are the printed ones, each a
   function of the build, the frame rule (Execution Contract Read 8) among them. "The same writes" is the same set: no
   statement says the order, or that a write is not repeated. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.notification grace.notification_seam grace.notification_service.
Require Import notification_statements notification_effect_statements notification_answer_statements notification_frame_statements notification_invariant_statements.
Require Import hydra.lib.base hydra.core.lib.ordering equality refusal_form outcome_form.
Import ListNotations.

(* What equal and gt mean on the two types the rules compare, from equality.v's statements. *)
#[local] Instance equal_means_string : Equal_means string.
Proof. intros a b. rewrite equal_string. apply String.eqb_eq. Qed.
#[local] Instance gt_means_z : Gt_means.
Proof. intros a b. unfold hydra.core.lib.ordering.gt. rewrite compare_z. unfold Z.gtb. destruct (Z.compare a b); reflexivity. Qed.

(* What equal means on NotificationState, a value set the rules compare: two of its values are equal exactly when they are the same value. Trusted, not proved; a person reads it. *)
Axiom equal_notification_state : forall a b : grace.notification.NotificationState, @hydra_eq grace.notification.NotificationState a b = true <-> a = b.
#[export] Instance equal_means_notification_state : Equal_means grace.notification.NotificationState := equal_notification_state.

(* What it is for a build to pass [Create]: every statement the page makes about it alone. *)
Definition passes_create (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.notification_seam.CreateRejection) (grace.notification_seam.CreateOutcome)) : Prop :=
  operation_4 f /\
  operation_31 f /\
  string_6 f /\
  state_7 f /\
  operation_1 f /\
  operation_2 f /\
  execution_contract_input_4_create f /\
  execution_contract_read_8_create f /\
  operation_3 f /\
  identity_4 f /\
  identity_5_kept_by_create f /\
  invariant_3_1_kept_by_create f /\
  invariant_4_2_kept_by_create f /\
  invariant_4_4_kept_by_create f /\
  invariant_4_6_kept_by_create f /\
  invariant_6_1_kept_by_create f /\
  invariant_8_1_kept_by_create f /\
  invariant_8_2_kept_by_create f /\
  invariant_8_3_kept_by_create f.

(* [Create]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 1 branch open (tools/grace/outcome_try.py, notification_one_outcome_open.txt):
   - (inr {| createOutcome_answer := notification_notificationId {| notification_notificationId := read_allocatedNotificationId reads; notification_recipientRef := recipientRef; notification_payload := payload; notification_createdAt := read_now reads; notification_status := NotificationState_Pending tt; notification_deliveredAt := None; notification_failedAt := None; notification_expiredAt := None |}; createOutcome_writes := lists.cons_ (Write_Record {| notification_notificationId := read_allocatedNotificationId reads; notification_recipientRef := recipientRef; notification_payload := payload; not
   *)
Definition create_one_outcome (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.notification_seam.CreateRejection) (grace.notification_seam.CreateOutcome)) : Prop := passes_create f ->
  forall rt reads recipientRef payload, agree grace.notification_seam.createOutcome_answer grace.notification_seam.createOutcome_writes (f rt reads recipientRef payload) (create rt reads recipientRef payload).

(* What it is for a build to pass [Deliver]: every statement the page makes about it alone. *)
Definition passes_deliver (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.DeliverRejection) (grace.notification_seam.DeliverOutcome)) : Prop :=
  operation_8_deliver f /\
  operation_9_deliver f /\
  operation_32_deliver f /\
  state_8_deliver f /\
  operation_10 f /\
  execution_contract_input_4_deliver f /\
  execution_contract_read_8_deliver f /\
  execution_contract_read_8_fields_deliver f /\
  identity_5_kept_by_deliver f /\
  invariant_1_1_unchanging_deliver f /\
  invariant_3_1_kept_by_deliver f /\
  invariant_4_2_kept_by_deliver f /\
  invariant_4_4_kept_by_deliver f /\
  invariant_4_6_kept_by_deliver f /\
  invariant_6_1_kept_by_deliver f /\
  invariant_8_1_kept_by_deliver f /\
  invariant_8_2_kept_by_deliver f /\
  invariant_8_3_kept_by_deliver f.

(* [Deliver]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, notification_one_outcome_open.txt):
   - (inr {| deliverOutcome_answer := "ok"; deliverOutcome_writes := lists.cons_ (Write_Record {| notification_notificationId := notification_notificationId found; notification_recipientRef := notification_recipientRef found; notification_payload := notification_payload found; notification_createdAt := notification_createdAt found; notification_status := NotificationState_Delivered tt; notification_deliveredAt := Some (read_now reads); notification_failedAt := notification_failedAt found; notification_expiredAt := notification_expiredAt found |}) [] |}
   - (inl (DeliverRejection_NotPending tt
   *)
Definition deliver_one_outcome (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.DeliverRejection) (grace.notification_seam.DeliverOutcome)) : Prop := passes_deliver f ->
  forall rt reads notificationId, agree grace.notification_seam.deliverOutcome_answer grace.notification_seam.deliverOutcome_writes (f rt reads notificationId) (deliver rt reads notificationId).

(* What it is for a build to pass [Fail]: every statement the page makes about it alone. *)
Definition passes_fail (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.FailRejection) (grace.notification_seam.FailOutcome)) : Prop :=
  operation_8_fail f /\
  operation_9_fail f /\
  operation_32_fail f /\
  state_8_fail f /\
  operation_11 f /\
  execution_contract_input_4_fail f /\
  execution_contract_read_8_fail f /\
  execution_contract_read_8_fields_fail f /\
  identity_5_kept_by_fail f /\
  invariant_1_1_unchanging_fail f /\
  invariant_3_1_kept_by_fail f /\
  invariant_4_2_kept_by_fail f /\
  invariant_4_4_kept_by_fail f /\
  invariant_4_6_kept_by_fail f /\
  invariant_6_1_kept_by_fail f /\
  invariant_8_1_kept_by_fail f /\
  invariant_8_2_kept_by_fail f /\
  invariant_8_3_kept_by_fail f.

(* [Fail]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, notification_one_outcome_open.txt):
   - (inr {| failOutcome_answer := "ok"; failOutcome_writes := lists.cons_ (Write_Record {| notification_notificationId := notification_notificationId found; notification_recipientRef := notification_recipientRef found; notification_payload := notification_payload found; notification_createdAt := notification_createdAt found; notification_status := NotificationState_Failed tt; notification_deliveredAt := notification_deliveredAt found; notification_failedAt := Some (read_now reads); notification_expiredAt := notification_expiredAt found |}) [] |}
   - (inl (FailRejection_NotPending tt
   *)
Definition fail_one_outcome (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.FailRejection) (grace.notification_seam.FailOutcome)) : Prop := passes_fail f ->
  forall rt reads notificationId, agree grace.notification_seam.failOutcome_answer grace.notification_seam.failOutcome_writes (f rt reads notificationId) (fail rt reads notificationId).

(* What it is for a build to pass [Expire]: every statement the page makes about it alone. *)
Definition passes_expire (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.ExpireRejection) (grace.notification_seam.ExpireOutcome)) : Prop :=
  operation_8_expire f /\
  operation_9_expire f /\
  operation_32_expire f /\
  state_8_expire f /\
  operation_12 f /\
  execution_contract_input_4_expire f /\
  execution_contract_read_8_expire f /\
  execution_contract_read_8_fields_expire f /\
  identity_5_kept_by_expire f /\
  invariant_1_1_unchanging_expire f /\
  invariant_3_1_kept_by_expire f /\
  invariant_4_2_kept_by_expire f /\
  invariant_4_4_kept_by_expire f /\
  invariant_4_6_kept_by_expire f /\
  invariant_6_1_kept_by_expire f /\
  invariant_8_1_kept_by_expire f /\
  invariant_8_2_kept_by_expire f /\
  invariant_8_3_kept_by_expire f.

(* [Expire]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 2 branches open (tools/grace/outcome_try.py, notification_one_outcome_open.txt):
   - (inr {| expireOutcome_answer := "ok"; expireOutcome_writes := lists.cons_ (Write_Record {| notification_notificationId := notification_notificationId found; notification_recipientRef := notification_recipientRef found; notification_payload := notification_payload found; notification_createdAt := notification_createdAt found; notification_status := NotificationState_Expired tt; notification_deliveredAt := notification_deliveredAt found; notification_failedAt := notification_failedAt found; notification_expiredAt := Some (read_now reads) |}) [] |}
   - (inl (ExpireRejection_NotPending tt
   *)
Definition expire_one_outcome (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.ExpireRejection) (grace.notification_seam.ExpireOutcome)) : Prop := passes_expire f ->
  forall rt reads notificationId, agree grace.notification_seam.expireOutcome_answer grace.notification_seam.expireOutcome_writes (f rt reads notificationId) (expire rt reads notificationId).

(* What it is for a build to pass [Status Of]: every statement the page makes about it alone. *)
Definition passes_status_of (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome)) : Prop :=
  operation_18 f /\
  operation_18b f /\
  operation_17 f /\
  operation_22 f.

(* [Status Of]: a build that passes answers as the printed one does, on every call. *)
Theorem status_of_one_outcome (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome)) : passes_status_of f ->
  forall rt reads notificationId, agree grace.notification_seam.statusOfOutcome_answer grace.notification_seam.statusOfOutcome_writes (f rt reads notificationId) (statusOf rt reads notificationId).
Proof. intros (H0 & H1 & H2 & H3). hnf in H0, H1, H2, H3. one_outcome statusOf. Unshelve. Qed.
Print Assumptions status_of_one_outcome.

(* [Status Of]: two builds that pass give one outcome. *)
Theorem status_of_two_builds (f g : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome)) : passes_status_of f -> passes_status_of g ->
  forall rt reads notificationId, agree grace.notification_seam.statusOfOutcome_answer grace.notification_seam.statusOfOutcome_writes (f rt reads notificationId) (g rt reads notificationId).
Proof. intros Pf Pg rt reads notificationId. exact (agree_trans _ _ _ _ _ (status_of_one_outcome f Pf rt reads notificationId) (status_of_one_outcome g Pg rt reads notificationId)). Qed.

(* What it is for a build to pass [Pending For]: every statement the page makes about it alone. *)
Definition passes_pending_for (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (unit) (grace.notification_seam.PendingForOutcome)) : Prop :=
  operation_19 f /\
  operation_33 f /\
  string_8 f /\
  string_9 f /\
  operation_20 f /\
  operation_23 f.

(* [Pending For]: a build that passes answers as the printed one does, on every call. Stated, not proved: the
   proof leaves 1 branch open (tools/grace/outcome_try.py, notification_one_outcome_open.txt):
   - (inr {| pendingForOutcome_answer := lists.map (fun o : Notification => notification_notificationId o) (lists.sortBy (fun o : Notification => runtime_instantKey rt (notification_createdAt o)) (lists.sortBy (fun o : Notification => notification_notificationId o) (lists.filter (fun t : Notification => (hydra_eq (notification_status t) (NotificationState_Pending tt) && hydra_eq (notification_recipientRef t) recipientRef)%bool) (read_notifications reads)))); pendingForOutcome_writes := [] |}
   *)
Definition pending_for_one_outcome (f : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (unit) (grace.notification_seam.PendingForOutcome)) : Prop := passes_pending_for f ->
  forall rt reads recipientRef, identity_5 rt reads -> agree grace.notification_seam.pendingForOutcome_answer grace.notification_seam.pendingForOutcome_writes (f rt reads recipientRef) (pendingFor rt reads recipientRef).
