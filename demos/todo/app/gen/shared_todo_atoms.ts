// Generated from library/apps/shared-todo/index.md by tools/grace/lower_app.py --step; never edited.
/** The atoms the app calls, by the names its Atoms section gives them, each the module its render builds (an instance's words before the atom's name, Bonds Term instance name), and each row of the settings table by atom and setting. */
import * as task_service from "../../task/gen/task_service.js";
import * as task_store from "../../task/gen/task_store.js";
import * as list_service from "../../list/gen/list_service.js";
import * as list_store from "../../list/gen/list_store.js";
import * as ordering_service from "../../ordering/gen/ordering_service.js";
import * as ordering_store from "../../ordering/gen/ordering_store.js";
import * as assignment_service from "../../assignment/gen/assignment_service.js";
import * as assignment_store from "../../assignment/gen/assignment_store.js";
import * as permissions_service from "../../permissions/gen/permissions_service.js";
import * as permissions_store from "../../permissions/gen/permissions_store.js";
import * as invitation_service from "../../invitation/gen/invitation_service.js";
import * as invitation_store from "../../invitation/gen/invitation_store.js";
import * as actor_identity_service from "../../actor-identity/gen/actor_identity_service.js";
import * as actor_identity_store from "../../actor-identity/gen/actor_identity_store.js";
import * as session_service from "../../session/gen/session_service.js";
import * as session_store from "../../session/gen/session_store.js";
import * as credential_service from "../../credential/gen/credential_service.js";
import * as credential_store from "../../credential/gen/credential_store.js";
import * as event_log_service from "../../event-log/gen/event_log_service.js";
import * as event_log_store from "../../event-log/gen/event_log_store.js";
import * as profile_service from "../../profile/gen/profile_service.js";
import * as profile_store from "../../profile/gen/profile_store.js";
import * as notification_service from "../../notification/gen/notification_service.js";
import * as notification_store from "../../notification/gen/notification_store.js";
import * as due_date_service from "../../due-date/gen/due_date_service.js";
import * as due_date_store from "../../due-date/gen/due_date_store.js";
import * as reaction_service from "../../reaction/reaction.service.js";
import * as reaction_store from "../../reaction/reaction.store.js";
import * as calendar_time_service from "../../calendar-time/calendar-time.service.js";
import * as calendar_time_store from "../../calendar-time/calendar-time.store.js";
import * as deletion_record_service from "../../deletion-record/gen/deletion_record_service.js";
import * as deletion_record_store from "../../deletion-record/gen/deletion_record_store.js";
import * as capability_service from "../../capability/capability.service.js";
import * as capability_store from "../../capability/capability.store.js";
import * as delegation_service from "../../delegation/delegation.service.js";
import * as delegation_store from "../../delegation/delegation.store.js";
import * as idempotency_result_memo_service from "../../idempotency-result-memo/gen/idempotency_result_memo_service.js";
import * as idempotency_result_memo_store from "../../idempotency-result-memo/gen/idempotency_result_memo_store.js";

export const PICKS = [
  { name: "Task", atom: "Task", service: task_service, store: task_store, instanceWords: "" },
  { name: "List", atom: "List", service: list_service, store: list_store, instanceWords: "" },
  { name: "task Ordering", atom: "Ordering", service: ordering_service, store: ordering_store, instanceWords: "task" },
  { name: "list Ordering", atom: "Ordering", service: ordering_service, store: ordering_store, instanceWords: "list" },
  { name: "Assignment", atom: "Assignment", service: assignment_service, store: assignment_store, instanceWords: "" },
  { name: "Permissions", atom: "Permissions", service: permissions_service, store: permissions_store, instanceWords: "" },
  { name: "Invitation", atom: "Invitation", service: invitation_service, store: invitation_store, instanceWords: "" },
  { name: "Actor Identity", atom: "Actor Identity", service: actor_identity_service, store: actor_identity_store, instanceWords: "" },
  { name: "Session", atom: "Session", service: session_service, store: session_store, instanceWords: "" },
  { name: "Credential", atom: "Credential", service: credential_service, store: credential_store, instanceWords: "" },
  { name: "Event Log", atom: "Event Log", service: event_log_service, store: event_log_store, instanceWords: "" },
  { name: "Profile", atom: "Profile", service: profile_service, store: profile_store, instanceWords: "" },
  { name: "Notification", atom: "Notification", service: notification_service, store: notification_store, instanceWords: "" },
  { name: "Due Date", atom: "Due Date", service: due_date_service, store: due_date_store, instanceWords: "" },
  { name: "Reaction", atom: "Reaction", service: reaction_service, store: reaction_store, instanceWords: "" },
  { name: "Calendar Time", atom: "Calendar Time", service: calendar_time_service, store: calendar_time_store, instanceWords: "" },
  { name: "Deletion Record", atom: "Deletion Record", service: deletion_record_service, store: deletion_record_store, instanceWords: "" },
  { name: "Capability", atom: "Capability", service: capability_service, store: capability_store, instanceWords: "" },
  { name: "Delegation", atom: "Delegation", service: delegation_service, store: delegation_store, instanceWords: "" },
  { name: "Idempotency Result Memo", atom: "Idempotency Result Memo", service: idempotency_result_memo_service, store: idempotency_result_memo_store, instanceWords: "" },
] as const;

export const SETTINGS: Record<string, Record<string, unknown>> = {
 "Credential": {
  "derivation registry": [
   "password",
   "agent key",
   "google",
   "github"
  ]
 },
 "Notification": {
  "fail-versus-expire policy": "every delivery outcome other than confirmed receipt, none included: neither"
 },
 "Reaction": {
  "reaction set": [
   "heart",
   "fire",
   "ice",
   "thumbs-up",
   "thumbs-down",
   "eyes"
  ],
  "person cap": 1000000
 },
 "Delegation": {
  "scope set": [
   "all"
  ]
 },
 "Dropped Connection": {
  "reply window": 30
 },
 "Execution Contract": {
  "irreversible actions": "request sign up, request reset, delete account"
 }
};
