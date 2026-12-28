(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `IF <condition> THEN [Action] MUST answer <refusal>`, about the function Hydra's coder
   printed (grace.notification_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.notification grace.notification_seam grace.notification_service.

Section AnyBuild.
Variable create : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.notification_seam.CreateRejection) (grace.notification_seam.CreateOutcome).
Variable deliver : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.DeliverRejection) (grace.notification_seam.DeliverOutcome).
Variable expire : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.ExpireRejection) (grace.notification_seam.ExpireOutcome).
Variable fail : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.FailRejection) (grace.notification_seam.FailOutcome).
Variable statusOf : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome).

(* Operation 8, for [Deliver]: IF no notification EXISTS for the notification id THEN a terminal transition MUST answer not-known. *)
Definition operation_8_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 8: no notification EXISTS for the notification id *)
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) (grace.notification_seam.read_notifications reads) ->
    deliver rt reads notificationId = inl (grace.notification_seam.DeliverRejection_NotKnown tt).

(* Operation 8, for [Fail]: IF no notification EXISTS for the notification id THEN a terminal transition MUST answer not-known. *)
Definition operation_8_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 8: no notification EXISTS for the notification id *)
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) (grace.notification_seam.read_notifications reads) ->
    fail rt reads notificationId = inl (grace.notification_seam.FailRejection_NotKnown tt).

(* Operation 8, for [Expire]: IF no notification EXISTS for the notification id THEN a terminal transition MUST answer not-known. *)
Definition operation_8_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 8: no notification EXISTS for the notification id *)
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) (grace.notification_seam.read_notifications reads) ->
    expire rt reads notificationId = inl (grace.notification_seam.ExpireRejection_NotKnown tt).

(* Operation 9, for [Deliver]: IF the notification's status DOES NOT EQUAL pending THEN a terminal transition MUST answer not-pending. *)
Definition operation_9_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification <> (grace.notification.NotificationState_Pending tt) ->
    deliver rt reads notificationId = inl (grace.notification_seam.DeliverRejection_NotPending tt).

(* Operation 9, for [Fail]: IF the notification's status DOES NOT EQUAL pending THEN a terminal transition MUST answer not-pending. *)
Definition operation_9_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification <> (grace.notification.NotificationState_Pending tt) ->
    fail rt reads notificationId = inl (grace.notification_seam.FailRejection_NotPending tt).

(* Operation 9, for [Expire]: IF the notification's status DOES NOT EQUAL pending THEN a terminal transition MUST answer not-pending. *)
Definition operation_9_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification <> (grace.notification.NotificationState_Pending tt) ->
    expire rt reads notificationId = inl (grace.notification_seam.ExpireRejection_NotPending tt).

(* Operation 32, for [Deliver]: IF a notification id is malformed THEN a terminal transition MUST answer not-known (Execution Contract Input 1). *)
Definition operation_32_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = true ->
    deliver rt reads notificationId = inl (grace.notification_seam.DeliverRejection_NotKnown tt).

(* Operation 32, for [Fail]: IF a notification id is malformed THEN a terminal transition MUST answer not-known (Execution Contract Input 1). *)
Definition operation_32_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = true ->
    fail rt reads notificationId = inl (grace.notification_seam.FailRejection_NotKnown tt).

(* Operation 32, for [Expire]: IF a notification id is malformed THEN a terminal transition MUST answer not-known (Execution Contract Input 1). *)
Definition operation_32_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = true ->
    expire rt reads notificationId = inl (grace.notification_seam.ExpireRejection_NotKnown tt).

(* Operation 4: IF recipient reference EQUALS blank THEN [Create] MUST answer invalid-request. *)
Definition operation_4 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string),
    (* Operation 4: recipient reference EQUALS blank *)
    grace.notification_seam.runtime_isBlank rt recipientRef = true ->
    create rt reads recipientRef payload = inl (grace.notification_seam.CreateRejection_InvalidRequest tt).

(* Operation 31: IF a recipient reference is malformed THEN [Create] MUST answer invalid-request (Execution Contract Input 1). *)
Definition operation_31 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string),
    (* Operation 31: a recipient reference is malformed *)
    grace.notification_seam.runtime_isMalformed rt recipientRef = true ->
    create rt reads recipientRef payload = inl (grace.notification_seam.CreateRejection_InvalidRequest tt).

(* Operation 18: IF no notification EXISTS for the notification id THEN [Status Of] MUST answer not-known. *)
Definition operation_18 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 18: no notification EXISTS for the notification id *)
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) (grace.notification_seam.read_notifications reads) ->
    statusOf rt reads notificationId = inl (grace.notification_seam.StatusOfRejection_NotKnown tt).

(* Operation 18b: IF a notification id is malformed THEN [Status Of] MUST answer not-known (Execution Contract Query 1, Query 5). *)
Definition operation_18b : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* Operation 18b: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = true ->
    statusOf rt reads notificationId = inl (grace.notification_seam.StatusOfRejection_NotKnown tt).

(* String 6: IF the recipient reference EXCEEDS the string cap THEN [Create] MUST answer invalid-request. *)
Definition string_6 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string),
    (* String 6: the recipient reference EXCEEDS the string cap *)
    (Z.of_nat (String.length recipientRef) > (grace.notification_seam.runtime_stringCap rt))%Z ->
    create rt reads recipientRef payload = inl (grace.notification_seam.CreateRejection_InvalidRequest tt).


End AnyBuild.