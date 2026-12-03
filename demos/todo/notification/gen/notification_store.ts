// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/notification.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {"name": "notifications", "record": "notification", "key": "notificationId", "columns": [{"field": "notificationId", "column": "_id", "kind": "text"}, {"field": "recipientRef", "column": "recipient_ref", "kind": "text"}, {"field": "payload", "column": "payload", "kind": "text"}, {"field": "createdAt", "column": "created_at", "kind": "text"}, {"field": "status", "column": "status", "kind": "member", "members": ["pending", "delivered", "failed", "expired"]}, {"field": "deliveredAt", "column": "delivered_at", "kind": "optional"}, {"field": "failedAt", "column": "failed_at", "kind": "optional"}, {"field": "expiredAt", "column": "expired_at", "kind": "optional"}], "read": {"now": "now", "allocated": "allocatedNotificationId", "records": "notifications"}};

export const plans: Record<string, Plan> = {
  create: {"inputs": ["recipientRef", "payload"], "reads": []},
  deliver: {"inputs": ["notificationId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "notificationId", "from": {"input": "notificationId"}}]}]},
  fail: {"inputs": ["notificationId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "notificationId", "from": {"input": "notificationId"}}]}]},
  expire: {"inputs": ["notificationId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "notificationId", "from": {"input": "notificationId"}}]}]},
  statusOf: {"inputs": ["notificationId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "notificationId", "from": {"input": "notificationId"}}]}]},
  pendingFor: {"inputs": ["recipientRef"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "recipientRef", "from": {"input": "recipientRef"}}, {"field": "status", "from": {"member": "pending"}}]}]},
};
