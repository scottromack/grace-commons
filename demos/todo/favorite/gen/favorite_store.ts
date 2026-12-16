// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/favorite.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; records: string } } = {"name": "favorites", "record": "favorite", "key": ["personReference", "itemReference"], "columns": [{"field": "personReference", "column": "person_reference", "kind": "text"}, {"field": "itemReference", "column": "item_reference", "kind": "text"}, {"field": "firstMarkedInstant", "column": "first_marked_instant", "kind": "text"}, {"field": "status", "column": "status", "kind": "member", "members": ["marked", "unmarked"]}], "read": {"now": "now", "records": "favorites"}};

export const plans: Record<string, Plan> = {
  mark: {"inputs": ["personReference", "itemReference"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemReference", "from": {"input": "itemReference"}}, {"field": "personReference", "from": {"input": "personReference"}}]}]},
  unmark: {"inputs": ["personReference", "itemReference"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemReference", "from": {"input": "itemReference"}}, {"field": "personReference", "from": {"input": "personReference"}}]}]},
  lookUp: {"inputs": ["personReference", "itemReference"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "itemReference", "from": {"input": "itemReference"}}, {"field": "personReference", "from": {"input": "personReference"}}]}]},
  list: {"inputs": ["personReference"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "personReference", "from": {"input": "personReference"}}, {"field": "status", "from": {"member": "marked"}}]}]},
};
