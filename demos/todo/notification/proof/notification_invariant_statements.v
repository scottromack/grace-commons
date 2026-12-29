(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: one statement for each invariant
   read as a property of one read, and each action that writes, of the form `IF <invariant> holds of the read THEN it holds of the read after the call's writes`,
   about the function Hydra's coder printed (grace.notification_service), or any build of the action's type. Never edited: a statement changes only when its rule
   or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.notification grace.notification_seam grace.notification_service.
Require Import host_laws.

(* The read after a call's writes, as the store keeps them (demos/todo/store/store.sdd: a put stands the
   record under its key in place of any record the key named, a remove takes out the record the key names;
   Database 4 and 6): a record write puts, a take out removes, a row of another of the atom's tables puts
   under its own key, and an append is the journal's, no record of the read. *)
Definition put_notifications (rs : list (grace.notification.Notification)) (w : grace.notification_seam.Write) : list (grace.notification.Notification) :=
  match w with
  | grace.notification_seam.Write_Record r => r :: List.filter (fun o => negb (String.eqb (grace.notification.notification_notificationId o) (grace.notification.notification_notificationId r))) rs
  | grace.notification_seam.Write_TakeOut k => List.filter (fun o => negb (String.eqb (grace.notification.notification_notificationId o) k)) rs
  | _ => rs
  end.
Definition after (r : grace.notification_seam.Read) (ws : list grace.notification_seam.Write) : grace.notification_seam.Read :=
  grace.notification_seam.Build_Read (grace.notification_seam.read_now r) (grace.notification_seam.read_allocatedNotificationId r) (List.fold_left put_notifications ws (grace.notification_seam.read_notifications r)).

(* Identity 5: The atom MUST NOT reuse a notification id. *)
Definition identity_5 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall a b : grace.notification.Notification, In a (grace.notification_seam.read_notifications reads) -> In b (grace.notification_seam.read_notifications reads) -> grace.notification.notification_notificationId a = grace.notification.notification_notificationId b -> a = b.

(* Invariant 4.2: A notification carrying delivery instant MUST stand in delivered. *)
Definition invariant_4_2 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_deliveredAt t <> None -> grace.notification.notification_status t = (grace.notification.NotificationState_Delivered tt).

(* Invariant 4.4: A notification carrying failure instant MUST stand in failed. *)
Definition invariant_4_4 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_failedAt t <> None -> grace.notification.notification_status t = (grace.notification.NotificationState_Failed tt).

(* Invariant 4.6: A notification carrying lapse instant MUST stand in expired. *)
Definition invariant_4_6 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_expiredAt t <> None -> grace.notification.notification_status t = (grace.notification.NotificationState_Expired tt).

(* Invariant 3.1: A notification whose status DOES NOT EQUAL pending MUST carry EXACTLY ONE terminal stamp. *)
Definition invariant_3_1 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_status t <> (grace.notification.NotificationState_Pending tt) -> List.length (List.filter (fun o : option string => match o with Some _ => true | None => false end) (grace.notification.notification_deliveredAt t :: grace.notification.notification_failedAt t :: grace.notification.notification_expiredAt t :: nil)) = 1%nat.

(* Invariant 6.1: Two notifications MUST NOT share a notification id. *)
Definition invariant_6_1 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall a b : grace.notification.Notification, In a (grace.notification_seam.read_notifications reads) -> In b (grace.notification_seam.read_notifications reads) -> grace.notification.notification_notificationId a = grace.notification.notification_notificationId b -> a = b.

(* Invariant 8.1: IF delivery instant DOES NOT EQUAL blank THEN delivery instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_1 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall (t : grace.notification.Notification) (x0 : string), In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_deliveredAt t = Some x0 -> hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt x0) (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt t)) = false.

(* Invariant 8.2: IF failure instant DOES NOT EQUAL blank THEN failure instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_2 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall (t : grace.notification.Notification) (x0 : string), In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_failedAt t = Some x0 -> hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt x0) (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt t)) = false.

(* Invariant 8.3: IF lapse instant DOES NOT EQUAL blank THEN lapse instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_3 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall (t : grace.notification.Notification) (x0 : string), In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_expiredAt t = Some x0 -> hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt x0) (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt t)) = false.

Section AnyBuild.
Variable create : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.notification_seam.CreateRejection) (grace.notification_seam.CreateOutcome).
Variable deliver : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.DeliverRejection) (grace.notification_seam.DeliverOutcome).
Variable expire : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.ExpireRejection) (grace.notification_seam.ExpireOutcome).
Variable fail : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.FailRejection) (grace.notification_seam.FailOutcome).

(* Identity 5, kept by [Create]: The atom MUST NOT reuse a notification id. *)
Definition identity_5_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Identity 5, kept by [Deliver]: The atom MUST NOT reuse a notification id. *)
Definition identity_5_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Identity 5, kept by [Fail]: The atom MUST NOT reuse a notification id. *)
Definition identity_5_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Identity 5, kept by [Expire]: The atom MUST NOT reuse a notification id. *)
Definition identity_5_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    identity_5 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    identity_5 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 1.1, of [Deliver]: A recorded notification's notification id, recipient reference, payload and creation instant MUST NOT change. *)
Definition invariant_1_1_unchanging_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification) (out : grace.notification_seam.DeliverOutcome),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    deliver rt reads notificationId = inr out ->
    (* every notification the call writes carries the addressed one's value of each field *)
    forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.deliverOutcome_writes out) -> grace.notification.notification_notificationId w = grace.notification.notification_notificationId notification /\ grace.notification.notification_recipientRef w = grace.notification.notification_recipientRef notification /\ grace.notification.notification_payload w = grace.notification.notification_payload notification /\ grace.notification.notification_createdAt w = grace.notification.notification_createdAt notification.

(* Invariant 1.1, of [Fail]: A recorded notification's notification id, recipient reference, payload and creation instant MUST NOT change. *)
Definition invariant_1_1_unchanging_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification) (out : grace.notification_seam.FailOutcome),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    fail rt reads notificationId = inr out ->
    (* every notification the call writes carries the addressed one's value of each field *)
    forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.failOutcome_writes out) -> grace.notification.notification_notificationId w = grace.notification.notification_notificationId notification /\ grace.notification.notification_recipientRef w = grace.notification.notification_recipientRef notification /\ grace.notification.notification_payload w = grace.notification.notification_payload notification /\ grace.notification.notification_createdAt w = grace.notification.notification_createdAt notification.

(* Invariant 1.1, of [Expire]: A recorded notification's notification id, recipient reference, payload and creation instant MUST NOT change. *)
Definition invariant_1_1_unchanging_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification) (out : grace.notification_seam.ExpireOutcome),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    expire rt reads notificationId = inr out ->
    (* every notification the call writes carries the addressed one's value of each field *)
    forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.expireOutcome_writes out) -> grace.notification.notification_notificationId w = grace.notification.notification_notificationId notification /\ grace.notification.notification_recipientRef w = grace.notification.notification_recipientRef notification /\ grace.notification.notification_payload w = grace.notification.notification_payload notification /\ grace.notification.notification_createdAt w = grace.notification.notification_createdAt notification.

(* Invariant 3.1, kept by [Create]: A notification whose status DOES NOT EQUAL pending MUST carry EXACTLY ONE terminal stamp. *)
Definition invariant_3_1_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    (* Invariant 4.2 holds of the read too *)
    invariant_4_2 rt reads ->
    (* Invariant 4.4 holds of the read too *)
    invariant_4_4 rt reads ->
    (* Invariant 4.6 holds of the read too *)
    invariant_4_6 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 3.1, kept by [Deliver]: A notification whose status DOES NOT EQUAL pending MUST carry EXACTLY ONE terminal stamp. *)
Definition invariant_3_1_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    (* Invariant 4.2 holds of the read too *)
    invariant_4_2 rt reads ->
    (* Invariant 4.4 holds of the read too *)
    invariant_4_4 rt reads ->
    (* Invariant 4.6 holds of the read too *)
    invariant_4_6 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 3.1, kept by [Fail]: A notification whose status DOES NOT EQUAL pending MUST carry EXACTLY ONE terminal stamp. *)
Definition invariant_3_1_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    (* Invariant 4.2 holds of the read too *)
    invariant_4_2 rt reads ->
    (* Invariant 4.4 holds of the read too *)
    invariant_4_4 rt reads ->
    (* Invariant 4.6 holds of the read too *)
    invariant_4_6 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 3.1, kept by [Expire]: A notification whose status DOES NOT EQUAL pending MUST carry EXACTLY ONE terminal stamp. *)
Definition invariant_3_1_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_3_1 rt reads ->
    (* Invariant 4.2 holds of the read too *)
    invariant_4_2 rt reads ->
    (* Invariant 4.4 holds of the read too *)
    invariant_4_4 rt reads ->
    (* Invariant 4.6 holds of the read too *)
    invariant_4_6 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_3_1 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 4.2, kept by [Create]: A notification carrying delivery instant MUST stand in delivered. *)
Definition invariant_4_2_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_4_2 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_2 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 4.2, kept by [Deliver]: A notification carrying delivery instant MUST stand in delivered. *)
Definition invariant_4_2_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_4_2 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_2 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 4.2, kept by [Fail]: A notification carrying delivery instant MUST stand in delivered. *)
Definition invariant_4_2_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_4_2 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_2 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 4.2, kept by [Expire]: A notification carrying delivery instant MUST stand in delivered. *)
Definition invariant_4_2_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_4_2 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_2 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 4.4, kept by [Create]: A notification carrying failure instant MUST stand in failed. *)
Definition invariant_4_4_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_4_4 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_4 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 4.4, kept by [Deliver]: A notification carrying failure instant MUST stand in failed. *)
Definition invariant_4_4_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_4_4 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_4 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 4.4, kept by [Fail]: A notification carrying failure instant MUST stand in failed. *)
Definition invariant_4_4_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_4_4 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_4 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 4.4, kept by [Expire]: A notification carrying failure instant MUST stand in failed. *)
Definition invariant_4_4_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_4_4 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_4 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 4.6, kept by [Create]: A notification carrying lapse instant MUST stand in expired. *)
Definition invariant_4_6_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_4_6 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_6 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 4.6, kept by [Deliver]: A notification carrying lapse instant MUST stand in expired. *)
Definition invariant_4_6_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_4_6 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_6 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 4.6, kept by [Fail]: A notification carrying lapse instant MUST stand in expired. *)
Definition invariant_4_6_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_4_6 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_6 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 4.6, kept by [Expire]: A notification carrying lapse instant MUST stand in expired. *)
Definition invariant_4_6_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_4_6 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_4_6 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 6.1, kept by [Create]: Two notifications MUST NOT share a notification id. *)
Definition invariant_6_1_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 6.1, kept by [Deliver]: Two notifications MUST NOT share a notification id. *)
Definition invariant_6_1_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 6.1, kept by [Fail]: Two notifications MUST NOT share a notification id. *)
Definition invariant_6_1_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 6.1, kept by [Expire]: Two notifications MUST NOT share a notification id. *)
Definition invariant_6_1_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_6_1 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_6_1 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 8.1, kept by [Create]: IF delivery instant DOES NOT EQUAL blank THEN delivery instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_1_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 8.1, kept by [Deliver]: IF delivery instant DOES NOT EQUAL blank THEN delivery instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_1_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt a) (grace.notification_seam.runtime_instantKey rt b)) (grace.notification_seam.read_now reads) (fun i : string => exists t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) /\ grace.notification.notification_createdAt t = i) ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 8.1, kept by [Fail]: IF delivery instant DOES NOT EQUAL blank THEN delivery instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_1_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 8.1, kept by [Expire]: IF delivery instant DOES NOT EQUAL blank THEN delivery instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_1_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_8_1 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_1 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 8.2, kept by [Create]: IF failure instant DOES NOT EQUAL blank THEN failure instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_2_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 8.2, kept by [Deliver]: IF failure instant DOES NOT EQUAL blank THEN failure instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_2_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 8.2, kept by [Fail]: IF failure instant DOES NOT EQUAL blank THEN failure instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_2_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt a) (grace.notification_seam.runtime_instantKey rt b)) (grace.notification_seam.read_now reads) (fun i : string => exists t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) /\ grace.notification.notification_createdAt t = i) ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 8.2, kept by [Expire]: IF failure instant DOES NOT EQUAL blank THEN failure instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_2_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_8_2 rt reads ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_2 rt (after reads (grace.notification_seam.expireOutcome_writes out)).

(* Invariant 8.3, kept by [Create]: IF lapse instant DOES NOT EQUAL blank THEN lapse instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_3_kept_by_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    create rt reads recipientRef payload = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.notification_seam.createOutcome_writes out)).

(* Invariant 8.3, kept by [Deliver]: IF lapse instant DOES NOT EQUAL blank THEN lapse instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_3_kept_by_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    deliver rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.notification_seam.deliverOutcome_writes out)).

(* Invariant 8.3, kept by [Fail]: IF lapse instant DOES NOT EQUAL blank THEN lapse instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_3_kept_by_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    fail rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.notification_seam.failOutcome_writes out)).

(* Invariant 8.3, kept by [Expire]: IF lapse instant DOES NOT EQUAL blank THEN lapse instant MUST NOT PRECEDE creation instant (Execution Contract Logic confinement 7). *)
Definition invariant_8_3_kept_by_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    (* the invariant holds of the read *)
    invariant_8_3 rt reads ->
    (* the host owes it: Execution Contract Logic confinement 24, cited by Term now: the call's reading is no earlier than an instant the read holds that a call stamped as its own reading *)
    host_laws.clock_never_back (fun a b : string => hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt a) (grace.notification_seam.runtime_instantKey rt b)) (grace.notification_seam.read_now reads) (fun i : string => exists t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) /\ grace.notification.notification_createdAt t = i) ->
    expire rt reads notificationId = inr out ->
    (* it holds of the read after the call's writes *)
    invariant_8_3 rt (after reads (grace.notification_seam.expireOutcome_writes out)).


End AnyBuild.