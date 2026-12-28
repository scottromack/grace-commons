(* Generated from library/atoms/notification.idd by tools/grace/rocq_statements.py: one statement for each rule
   of the form `[Action] MUST NOT <verb>`, about the function Hydra's coder
   printed (grace.notification_service), or of any build of the action's type: the function is a Variable, and a theorem about the printed one applies it. Never edited: a statement changes only when its rule or the printer does. *)

Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith.
Require Import grace.notification grace.notification_seam grace.notification_service.

(* Identity 5: The atom MUST NOT reuse a notification id. Owed by the atom's invariants: a later form proves that every action keeps it. *)
Definition identity_5 (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) : Prop :=
  forall a b : grace.notification.Notification, In a (grace.notification_seam.read_notifications reads) -> In b (grace.notification_seam.read_notifications reads) -> grace.notification.notification_notificationId a = grace.notification.notification_notificationId b -> a = b.

Section AnyBuild.
Variable create : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , forall (_ : string) , (sum) (grace.notification_seam.CreateRejection) (grace.notification_seam.CreateOutcome).
Variable pendingFor : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (unit) (grace.notification_seam.PendingForOutcome).
Variable statusOf : forall (_ : grace.notification_seam.Runtime) , forall (_ : grace.notification_seam.Read) , forall (_ : string) , (sum) (grace.notification_seam.StatusOfRejection) (grace.notification_seam.StatusOfOutcome).

(* Identity 4: [Create] MUST NOT accept a notification id from the business caller. *)
Definition identity_4 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string) (payload : string) (recipientRef' : string) (payload' : string),
    (* two calls on one read, each carrying any inputs *)
    match create rt reads recipientRef payload, create rt reads recipientRef' payload' with
    | inr out, inr out' => (* Identity 4: every notification the two calls write carries one notification id, whatever each carries *)
        forall w w' : grace.notification_seam.Write, In w (grace.notification_seam.createOutcome_writes out) -> In w' (grace.notification_seam.createOutcome_writes out') ->
        match w, w' with grace.notification_seam.Write_Record r, grace.notification_seam.Write_Record r' => grace.notification.notification_notificationId r = grace.notification.notification_notificationId r' | _, _ => True end
    | _, _ => True
    end.

(* Operation 22: [Status Of] MUST NOT write. *)
Definition operation_22 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (notificationId : string),
    (* every call *)
    match statusOf rt reads notificationId with
    | inr out => (* Operation 22: the call writes nothing *)
        grace.notification_seam.statusOfOutcome_writes out = nil
    | inl _ => True
    end.

(* Operation 20: [Pending For] MUST NOT answer a terminal notification's notification id. *)
Definition operation_20 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string),
    (* every call *)
    (* owed by the atom's invariants: Identity 5 *)
    identity_5 rt reads ->
    match pendingFor rt reads recipientRef with
    | inr out => (* Operation 20: no delivered or failed or expired notification's notification id is among those the call answers *)
        (forall t : grace.notification.Notification, In t (grace.notification_seam.read_notifications reads) -> (grace.notification.notification_status t = (grace.notification.NotificationState_Delivered tt) \/ grace.notification.notification_status t = (grace.notification.NotificationState_Failed tt) \/ grace.notification.notification_status t = (grace.notification.NotificationState_Expired tt)) -> ~ In (grace.notification.notification_notificationId t) (grace.notification_seam.pendingForOutcome_answer out))
    | inl _ => True
    end.

(* Operation 23: [Pending For] MUST NOT write. *)
Definition operation_23 : Prop :=
  forall (rt : grace.notification_seam.Runtime) (reads : grace.notification_seam.Read) (recipientRef : string),
    (* every call *)
    match pendingFor rt reads recipientRef with
    | inr out => (* Operation 23: the call writes nothing *)
        grace.notification_seam.pendingForOutcome_writes out = nil
    | inl _ => True
    end.


End AnyBuild.