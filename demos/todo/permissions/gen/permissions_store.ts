// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/permissions.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {"name": "grants", "record": "grant", "key": "grantId", "columns": [{"field": "subjectRef", "column": "subject_ref", "kind": "text"}, {"field": "actionScope", "column": "action_scope", "kind": "text"}, {"field": "grantedAt", "column": "granted_at", "kind": "text"}, {"field": "revokedAt", "column": "revoked_at", "kind": "optional"}, {"field": "status", "column": "status", "kind": "member", "members": ["active", "revoked"]}, {"field": "grantId", "column": "_id", "kind": "text"}], "read": {"now": "now", "allocated": "allocatedGrantId", "records": "grants"}};

export const plans: Record<string, Plan> = {
  grant: {"inputs": ["subjectRef", "actionScope"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "actionScope", "from": {"input": "actionScope"}}, {"field": "status", "from": {"member": "active"}}, {"field": "subjectRef", "from": {"input": "subjectRef"}}]}]},
  revoke: {"inputs": ["grantId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "grantId", "from": {"input": "grantId"}}]}]},
  permitted: {"inputs": ["subjectRef", "actionScope"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "actionScope", "from": {"input": "actionScope"}}, {"field": "status", "from": {"member": "active"}}, {"field": "subjectRef", "from": {"input": "subjectRef"}}]}]},
  read: {"inputs": ["filter"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "status", "from": {"member": "active"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "status", "from": {"member": "revoked"}}]}]},
  readGrant: {"inputs": ["grantId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "grantId", "from": {"input": "grantId"}}]}]},
};
