// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/task.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {"name": "tasks", "record": "task", "key": "taskId", "columns": [{"field": "description", "column": "description", "kind": "text"}, {"field": "note", "column": "note", "kind": "optional"}, {"field": "addedAt", "column": "added_at", "kind": "text"}, {"field": "lastEditedAt", "column": "last_edited_at", "kind": "optional"}, {"field": "completedAt", "column": "completed_at", "kind": "optional"}, {"field": "completedBy", "column": "completed_by", "kind": "optional"}, {"field": "removedAt", "column": "removed_at", "kind": "optional"}, {"field": "taskId", "column": "_id", "kind": "text"}, {"field": "listId", "column": "list_id", "kind": "text"}, {"field": "state", "column": "state", "kind": "member", "members": ["pending", "done"]}], "read": {"now": "now", "allocated": "allocatedTaskId", "records": "tasks"}};

export const plans: Record<string, Plan> = {
  add: {"inputs": ["listId", "description", "note"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}, {"field": "state", "from": {"member": "pending"}}]}]},
  edit: {"inputs": ["taskId", "newDescription", "newNote"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "taskId", "from": {"input": "taskId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"read": "r1", "field": "listId"}}, {"field": "state", "from": {"member": "pending"}}], "after": ["r1"]}]},
  complete: {"inputs": ["taskId", "completer"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "taskId", "from": {"input": "taskId"}}]}]},
  reopen: {"inputs": ["taskId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "taskId", "from": {"input": "taskId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"read": "r1", "field": "listId"}}, {"field": "state", "from": {"member": "pending"}}], "after": ["r1"]}]},
  delete: {"inputs": ["taskId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "taskId", "from": {"input": "taskId"}}]}]},
  restore: {"inputs": ["taskId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "taskId", "from": {"input": "taskId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"read": "r1", "field": "listId"}}, {"field": "state", "from": {"member": "pending"}}], "after": ["r1"]}]},
  move: {"inputs": ["taskId", "listId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "taskId", "from": {"input": "taskId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}, {"field": "state", "from": {"member": "pending"}}]}]},
  deleteListTasks: {"inputs": ["listId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}]}]},
  read: {"inputs": ["listId", "window"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}, {"field": "state", "from": {"member": "pending"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}, {"field": "state", "from": {"member": "done"}}]}]},
  readActive: {"inputs": ["listId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "listId", "from": {"input": "listId"}}, {"field": "state", "from": {"member": "pending"}}]}]},
  readTask: {"inputs": ["taskId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "taskId", "from": {"input": "taskId"}}]}]},
};
