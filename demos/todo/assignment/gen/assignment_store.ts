// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/assignment.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {"name": "assignments", "record": "assignment", "key": "assignmentId", "columns": [{"field": "taskRef", "column": "task_ref", "kind": "text"}, {"field": "assigneeRef", "column": "assignee_ref", "kind": "text"}, {"field": "assignedAt", "column": "assigned_at", "kind": "text"}, {"field": "recalledAt", "column": "recalled_at", "kind": "optional"}, {"field": "transferredAt", "column": "transferred_at", "kind": "optional"}, {"field": "status", "column": "status", "kind": "member", "members": ["active", "recalled", "transferred"]}, {"field": "assignmentId", "column": "_id", "kind": "text"}], "read": {"now": "now", "allocated": "allocatedAssignmentId", "records": "assignments"}};

export const plans: Record<string, Plan> = {
  assign: {"inputs": ["taskRef", "assigneeRef"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "status", "from": {"member": "active"}}, {"field": "taskRef", "from": {"input": "taskRef"}}]}]},
  recall: {"inputs": ["assignmentId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "assignmentId", "from": {"input": "assignmentId"}}]}]},
  recallForTask: {"inputs": ["taskRef"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "taskRef", "from": {"input": "taskRef"}}]}]},
  release: {"inputs": ["taskRef", "assigneeRef"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "status", "from": {"member": "active"}}, {"field": "taskRef", "from": {"input": "taskRef"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "taskRef", "from": {"input": "taskRef"}}]}]},
  reassign: {"inputs": ["assignmentId", "newAssigneeRef"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "assignmentId", "from": {"input": "assignmentId"}}]}]},
  reassignForTask: {"inputs": ["taskRef", "newAssigneeRef"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "status", "from": {"member": "active"}}, {"field": "taskRef", "from": {"input": "taskRef"}}]}]},
  activeFor: {"inputs": ["taskRef"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "status", "from": {"member": "active"}}, {"field": "taskRef", "from": {"input": "taskRef"}}]}]},
  historyFor: {"inputs": ["taskRef"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "taskRef", "from": {"input": "taskRef"}}]}]},
  readAssignment: {"inputs": ["assignmentId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "assignmentId", "from": {"input": "assignmentId"}}]}]},
};
