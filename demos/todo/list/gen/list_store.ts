// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/list.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; records: string } } = {"name": "lists", "record": "list", "key": "listId", "columns": [{"field": "name", "column": "name", "kind": "text"}, {"field": "author", "column": "author", "kind": "text"}, {"field": "listId", "column": "_id", "kind": "text"}], "read": {"now": "now", "allocated": "allocatedListId", "records": "lists"}};

export const plans: Record<string, Plan> = {
  makeList: {"inputs": ["name", "author"], "reads": []},
  renameList: {"inputs": ["listId", "name"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "listId", "from": {"input": "listId"}}]}]},
  deleteList: {"inputs": ["listId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "listId", "from": {"input": "listId"}}]}]},
  readList: {"inputs": ["listId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "listId", "from": {"input": "listId"}}]}]},
};
