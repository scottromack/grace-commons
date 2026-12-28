(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST <effect>`, about the function Hydra's coder
   printed (grace.notification_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.notification grace.notification_seam grace.notification_service.

Section AnyBuild.
Variable create : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.notification_seam.CreateRejection) (grace.notification_seam.CreateOutcome).
Variable deliver : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.DeliverRejection) (grace.notification_seam.DeliverOutcome).
Variable expire : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.ExpireRejection) (grace.notification_seam.ExpireOutcome).
Variable fail : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.FailRejection) (grace.notification_seam.FailOutcome).

(* State 7: [Create] MUST stamp creation instant from the injected now. *)
Definition state_7 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string),
    (* an admitted call *)
    (* not Operation 4: recipient reference EQUALS blank *)
    grace.notification_seam.runtime_isBlank rt recipientRef = false ->
    (* not Operation 31: a recipient reference is malformed *)
    grace.notification_seam.runtime_isMalformed rt recipientRef = false ->
    (* not String 6: the recipient reference EXCEEDS the string cap *)
    (Z.of_nat (String.length recipientRef) <= (grace.notification_seam.runtime_stringCap rt))%Z ->
    exists out : grace.notification_seam.CreateOutcome,
      create rt reads recipientRef payload = inr out /\
      (* State 7: every notification the call writes carries the creation instant it is given, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.createOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.createOutcome_writes out) -> grace.notification.notification_createdAt w = grace.notification_seam.read_now reads).

(* State 8, for [Deliver]: A terminal transition MUST stamp the transition's terminal stamp from the injected now. *)
Definition state_8_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.DeliverOutcome,
      deliver rt reads notificationId = inr out /\
      (* State 8: every notification the call writes carries the delivery instant it is given, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.deliverOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.deliverOutcome_writes out) -> grace.notification.notification_deliveredAt w = Some (grace.notification_seam.read_now reads)).

(* State 8, for [Fail]: A terminal transition MUST stamp the transition's terminal stamp from the injected now. *)
Definition state_8_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.FailOutcome,
      fail rt reads notificationId = inr out /\
      (* State 8: every notification the call writes carries the failure instant it is given, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.failOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.failOutcome_writes out) -> grace.notification.notification_failedAt w = Some (grace.notification_seam.read_now reads)).

(* State 8, for [Expire]: A terminal transition MUST stamp the transition's terminal stamp from the injected now. *)
Definition state_8_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.ExpireOutcome,
      expire rt reads notificationId = inr out /\
      (* State 8: every notification the call writes carries the lapse instant it is given, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.expireOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.expireOutcome_writes out) -> grace.notification.notification_expiredAt w = Some (grace.notification_seam.read_now reads)).

(* Operation 1: [Create] MUST record EXACTLY ONE notification per successful call. *)
Definition operation_1 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string),
    (* an admitted call *)
    (* not Operation 4: recipient reference EQUALS blank *)
    grace.notification_seam.runtime_isBlank rt recipientRef = false ->
    (* not Operation 31: a recipient reference is malformed *)
    grace.notification_seam.runtime_isMalformed rt recipientRef = false ->
    (* not String 6: the recipient reference EXCEEDS the string cap *)
    (Z.of_nat (String.length recipientRef) <= (grace.notification_seam.runtime_stringCap rt))%Z ->
    exists out : grace.notification_seam.CreateOutcome,
      create rt reads recipientRef payload = inr out /\
      (* Operation 1: the call writes exactly one notification *)
      List.length (List.filter (fun w => match w with grace.notification_seam.Write_Record _ => true | _ => false end) (grace.notification_seam.createOutcome_writes out)) = 1.

(* Operation 2: [Create] MUST stand the notification in pending. *)
Definition operation_2 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string),
    (* an admitted call *)
    (* not Operation 4: recipient reference EQUALS blank *)
    grace.notification_seam.runtime_isBlank rt recipientRef = false ->
    (* not Operation 31: a recipient reference is malformed *)
    grace.notification_seam.runtime_isMalformed rt recipientRef = false ->
    (* not String 6: the recipient reference EXCEEDS the string cap *)
    (Z.of_nat (String.length recipientRef) <= (grace.notification_seam.runtime_stringCap rt))%Z ->
    exists out : grace.notification_seam.CreateOutcome,
      create rt reads recipientRef payload = inr out /\
      (* Operation 2: every notification the call writes stands in pending, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.createOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.createOutcome_writes out) -> grace.notification.notification_status w = (grace.notification.NotificationState_Pending tt)).

(* Operation 10: [Deliver] MUST stand the notification in delivered. *)
Definition operation_10 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.DeliverOutcome,
      deliver rt reads notificationId = inr out /\
      (* Operation 10: every notification the call writes stands in delivered, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.deliverOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.deliverOutcome_writes out) -> grace.notification.notification_status w = (grace.notification.NotificationState_Delivered tt)).

(* Operation 11: [Fail] MUST stand the notification in failed. *)
Definition operation_11 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.FailOutcome,
      fail rt reads notificationId = inr out /\
      (* Operation 11: every notification the call writes stands in failed, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.failOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.failOutcome_writes out) -> grace.notification.notification_status w = (grace.notification.NotificationState_Failed tt)).

(* Operation 12: [Expire] MUST stand the notification in expired. *)
Definition operation_12 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.ExpireOutcome,
      expire rt reads notificationId = inr out /\
      (* Operation 12: every notification the call writes stands in expired, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.expireOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.expireOutcome_writes out) -> grace.notification.notification_status w = (grace.notification.NotificationState_Expired tt)).

(* Execution Contract Input 4, for [Create]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string),
    (* an admitted call *)
    (* not Operation 4: recipient reference EQUALS blank *)
    grace.notification_seam.runtime_isBlank rt recipientRef = false ->
    (* not Operation 31: a recipient reference is malformed *)
    grace.notification_seam.runtime_isMalformed rt recipientRef = false ->
    (* not String 6: the recipient reference EXCEEDS the string cap *)
    (Z.of_nat (String.length recipientRef) <= (grace.notification_seam.runtime_stringCap rt))%Z ->
    exists out : grace.notification_seam.CreateOutcome,
      create rt reads recipientRef payload = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the payload the call carries *)
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.createOutcome_writes out) -> grace.notification.notification_payload w = payload).

(* Execution Contract Input 4, for [Deliver]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.DeliverOutcome,
      deliver rt reads notificationId = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the notification id the call carries *)
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.deliverOutcome_writes out) -> grace.notification.notification_notificationId w = notificationId).

(* Execution Contract Input 4, for [Fail]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.FailOutcome,
      fail rt reads notificationId = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the notification id the call carries *)
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.failOutcome_writes out) -> grace.notification.notification_notificationId w = notificationId).

(* Execution Contract Input 4, for [Expire]: an admitted call records the inputs its record keeps. *)
Definition execution_contract_input_4_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 32: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    (* not Operation 9: the notification's status DOES NOT EQUAL pending *)
    grace.notification.notification_status notification = (grace.notification.NotificationState_Pending tt) ->
    exists out : grace.notification_seam.ExpireOutcome,
      expire rt reads notificationId = inr out /\
      (* Execution Contract Input 4: every list the call writes carries the notification id the call carries *)
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.expireOutcome_writes out) -> grace.notification.notification_notificationId w = notificationId).

(* Execution Contract Read 8, for [Create]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_create : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (out : grace.notification_seam.CreateOutcome),
    create rt reads recipientRef payload = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.notification_seam.createOutcome_writes out) -> (exists r : grace.notification.Notification, w = grace.notification_seam.Write_Record r).

(* Execution Contract Read 8, for [Deliver]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.DeliverOutcome),
    deliver rt reads notificationId = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.notification_seam.deliverOutcome_writes out) -> (exists r : grace.notification.Notification, w = grace.notification_seam.Write_Record r).

(* Execution Contract Read 8, the fields, for [Deliver]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (notification id, status, terminal stamp named). *)
Definition execution_contract_read_8_fields_deliver : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification) (out : grace.notification_seam.DeliverOutcome),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    deliver rt reads notificationId = inr out ->
    forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.deliverOutcome_writes out) -> grace.notification.notification_notificationId w = grace.notification.notification_notificationId notification ->
      grace.notification.notification_recipientRef w = grace.notification.notification_recipientRef notification /\ grace.notification.notification_payload w = grace.notification.notification_payload notification /\ grace.notification.notification_createdAt w = grace.notification.notification_createdAt notification /\ grace.notification.notification_deliveredAt w = grace.notification.notification_deliveredAt notification /\ grace.notification.notification_failedAt w = grace.notification.notification_failedAt notification /\ grace.notification.notification_expiredAt w = grace.notification.notification_expiredAt notification.

(* Execution Contract Read 8, for [Fail]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.FailOutcome),
    fail rt reads notificationId = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.notification_seam.failOutcome_writes out) -> (exists r : grace.notification.Notification, w = grace.notification_seam.Write_Record r).

(* Execution Contract Read 8, the fields, for [Fail]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (notification id, status, terminal stamp named). *)
Definition execution_contract_read_8_fields_fail : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification) (out : grace.notification_seam.FailOutcome),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    fail rt reads notificationId = inr out ->
    forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.failOutcome_writes out) -> grace.notification.notification_notificationId w = grace.notification.notification_notificationId notification ->
      grace.notification.notification_recipientRef w = grace.notification.notification_recipientRef notification /\ grace.notification.notification_payload w = grace.notification.notification_payload notification /\ grace.notification.notification_createdAt w = grace.notification.notification_createdAt notification /\ grace.notification.notification_deliveredAt w = grace.notification.notification_deliveredAt notification /\ grace.notification.notification_failedAt w = grace.notification.notification_failedAt notification /\ grace.notification.notification_expiredAt w = grace.notification.notification_expiredAt notification.

(* Execution Contract Read 8, for [Expire]: an admitted call writes only what a rule of its action names. *)
Definition execution_contract_read_8_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (out : grace.notification_seam.ExpireOutcome),
    expire rt reads notificationId = inr out ->
    (* every write the call makes is one a rule of the action names: a record *)
    forall w, In w (grace.notification_seam.expireOutcome_writes out) -> (exists r : grace.notification.Notification, w = grace.notification_seam.Write_Record r).

(* Execution Contract Read 8, the fields, for [Expire]: a record the call writes under the key of the record it addresses keeps that record's value of each field no rule of the action names (notification id, status, terminal stamp named). *)
Definition execution_contract_read_8_fields_expire : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification) (out : grace.notification_seam.ExpireOutcome),
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    expire rt reads notificationId = inr out ->
    forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.expireOutcome_writes out) -> grace.notification.notification_notificationId w = grace.notification.notification_notificationId notification ->
      grace.notification.notification_recipientRef w = grace.notification.notification_recipientRef notification /\ grace.notification.notification_payload w = grace.notification.notification_payload notification /\ grace.notification.notification_createdAt w = grace.notification.notification_createdAt notification /\ grace.notification.notification_deliveredAt w = grace.notification.notification_deliveredAt notification /\ grace.notification.notification_failedAt w = grace.notification.notification_failedAt notification /\ grace.notification.notification_expiredAt w = grace.notification.notification_expiredAt notification.


End AnyBuild.