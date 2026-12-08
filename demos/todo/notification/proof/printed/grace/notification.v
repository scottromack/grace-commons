(* Generated from library/atoms/notification.idd by tools/grace/lower_types.py *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.
Inductive NotificationState : Type :=
| NotificationState_Pending : forall (_ : unit) , NotificationState
| NotificationState_Delivered : forall (_ : unit) , NotificationState
| NotificationState_Failed : forall (_ : unit) , NotificationState
| NotificationState_Expired : forall (_ : unit) , NotificationState.

Record Notification : Type := Build_Notification {
notification_notificationId : string ;
notification_recipientRef : string ;
notification_payload : string ;
notification_createdAt : string ;
notification_status : grace.notification.NotificationState ;
notification_deliveredAt : (option) (string) ;
notification_failedAt : (option) (string) ;
notification_expiredAt : (option) (string) ;
}.

