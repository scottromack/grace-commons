(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST answer <its answer or fields>`, about the function Hydra's coder
   printed (grace.notification_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.notification grace.notification_seam grace.notification_service.
Require Import Stdlib.Sorting.Sorted.   (* a list in one strict order *)

(* Execution Contract Database 8: a read lists each notification once, no two entries of it carry one notification id. Owed by the store: a write keeps it, which no statement of this folder says. *)
Definition notification_ids_listed_once (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  NoDup (List.map (fun o : grace.notification.Notification => grace.notification.notification_notificationId o) (grace.notification_seam.read_notifications reads)).

Section AnyBuild.
Variable create : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.notification_seam.CreateRejection) (grace.notification_seam.CreateOutcome).
Variable deliver : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.DeliverRejection) (grace.notification_seam.DeliverOutcome).
Variable expire : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.ExpireRejection) (grace.notification_seam.ExpireOutcome).
Variable fail : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.FailRejection) (grace.notification_seam.FailOutcome).
Variable pendingFor : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (unit) (grace.notification_seam.PendingForOutcome).
Variable statusOf : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome).

(* Operation 3: [Create] MUST answer notification id. *)
Definition operation_3 : Prop :=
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
      (* Operation 3: the call answers the notification id of the notification it writes, and it writes one at least *)
      (exists w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.createOutcome_writes out)) /\
      (forall w : grace.notification.Notification, In (grace.notification_seam.Write_Record w) (grace.notification_seam.createOutcome_writes out) -> grace.notification_seam.createOutcome_answer out = grace.notification.notification_notificationId w).

(* Deliver signature 1: [Deliver] MUST answer ok. *)
Definition deliver_signature_1 : Prop :=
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
      (* Deliver signature 1: the call answers ok *)
      grace.notification_seam.deliverOutcome_answer out = "ok"%string.

(* Fail signature 1: [Fail] MUST answer ok. *)
Definition fail_signature_1 : Prop :=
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
      (* Fail signature 1: the call answers ok *)
      grace.notification_seam.failOutcome_answer out = "ok"%string.

(* Expire signature 1: [Expire] MUST answer ok. *)
Definition expire_signature_1 : Prop :=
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
      (* Expire signature 1: the call answers ok *)
      grace.notification_seam.expireOutcome_answer out = "ok"%string.

(* Operation 17: [Status Of] MUST answer the notification's stored fields. *)
Definition operation_17 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string) (before after : list grace.notification.Notification) (notification : grace.notification.Notification),
    (* an admitted call *)
    (* the notification the call addresses: the first of the read's notifications that carries the notification id the call carries *)
    grace.notification_seam.read_notifications reads = before ++ notification :: after ->
    Forall (fun r : grace.notification.Notification => grace.notification.notification_notificationId r <> notificationId) before ->
    grace.notification.notification_notificationId notification = notificationId ->
    (* not Operation 18b: a notification id is malformed *)
    grace.notification_seam.runtime_isMalformed rt notificationId = false ->
    exists out : grace.notification_seam.StatusOfOutcome,
      statusOf rt reads notificationId = inr out /\
      (* Operation 17: the call answers the notification it addresses, every field as stored *)
      grace.notification_seam.statusOfOutcome_answer out = notification.

(* Operation 19: [Pending For] MUST answer the notification id of EVERY pending notification carrying the recipient reference. *)
Definition operation_19 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string),
    (* an admitted call *)
    (* owed by the store: Execution Contract Database 8: a read lists each notification once, no two entries of it carry one notification id *)
    notification_ids_listed_once rt reads ->
    (* not Operation 33: a recipient reference is malformed *)
    grace.notification_seam.runtime_isMalformed rt recipientRef = false ->
    (* not String 8: recipient reference EXCEEDS string cap *)
    (Z.of_nat (String.length recipientRef) <= (grace.notification_seam.runtime_stringCap rt))%Z ->
    (* not String 9: recipient reference EQUALS blank *)
    grace.notification_seam.runtime_isBlank rt recipientRef = false ->
    exists out : grace.notification_seam.PendingForOutcome,
      pendingFor rt reads recipientRef = inr out /\
      (* Operation 19: the notification ids answered are those of every pending notification carrying the recipient reference the call carries, every one; their order is Execution Contract Read 5's: the ids of one list of the records, in the order of their creation instants, earliest first, then by id *)
      (forall t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) -> grace.notification.notification_status t = (grace.notification.NotificationState_Pending tt) -> grace.notification.notification_recipientRef t = recipientRef -> In (grace.notification.notification_notificationId t) (grace.notification_seam.pendingForOutcome_answer out)) /\
      (forall k : string, In k (grace.notification_seam.pendingForOutcome_answer out) -> exists t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) /\ grace.notification.notification_status t = (grace.notification.NotificationState_Pending tt) /\ grace.notification.notification_recipientRef t = recipientRef /\ grace.notification.notification_notificationId t = k) /\
      (exists l : list grace.notification.Notification, (grace.notification_seam.pendingForOutcome_answer out) = List.map (fun o : grace.notification.Notification => grace.notification.notification_notificationId o) l /\
        Stdlib.Sorting.Sorted.StronglySorted (fun a b : grace.notification.Notification => hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt a)) (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt b)) = true \/ (hydra.core.lib.ordering.lt (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt b)) (grace.notification_seam.runtime_instantKey rt (grace.notification.notification_createdAt a)) = false /\ hydra.core.lib.ordering.lt (grace.notification.notification_notificationId a) (grace.notification.notification_notificationId b) = true)) l /\
        forall t : grace.notification.Notification, In t l <-> In t (grace.notification_seam.read_notifications reads) /\ grace.notification.notification_status t = (grace.notification.NotificationState_Pending tt) /\ grace.notification.notification_recipientRef t = recipientRef).

(* Operation 33: IF a recipient reference is malformed THEN [Pending For] MUST answer an empty list (Execution Contract Query 1). *)
Definition operation_33 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string),
    (* an admitted call *)
    (* Operation 33: a recipient reference is malformed *)
    grace.notification_seam.runtime_isMalformed rt recipientRef = true ->
    exists out : grace.notification_seam.PendingForOutcome,
      pendingFor rt reads recipientRef = inr out /\
      (* Operation 33: the call answers no notification ids *)
      (grace.notification_seam.pendingForOutcome_answer out) = nil.

(* String 8: [Pending For] MUST read an over-length recipient reference as matching nothing. *)
Definition string_8 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string),
    (* an admitted call *)
    (* String 8: recipient reference EXCEEDS string cap *)
    (Z.of_nat (String.length recipientRef) > (grace.notification_seam.runtime_stringCap rt))%Z ->
    exists out : grace.notification_seam.PendingForOutcome,
      pendingFor rt reads recipientRef = inr out /\
      (* String 8: the call answers no notification ids *)
      (grace.notification_seam.pendingForOutcome_answer out) = nil.

(* String 9: [Pending For] MUST read a blank recipient reference as matching nothing. *)
Definition string_9 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string),
    (* an admitted call *)
    (* String 9: recipient reference EQUALS blank *)
    grace.notification_seam.runtime_isBlank rt recipientRef = true ->
    exists out : grace.notification_seam.PendingForOutcome,
      pendingFor rt reads recipientRef = inr out /\
      (* String 9: the call answers no notification ids *)
      (grace.notification_seam.pendingForOutcome_answer out) = nil.


End AnyBuild.