// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/profile.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; records: string } } = {"name": "profiles", "record": "profile", "key": ["actorId"], "columns": [{"field": "actorId", "column": "actor_id", "kind": "text"}, {"field": "email", "column": "email", "kind": "text"}, {"field": "userName", "column": "user_name", "kind": "optional"}, {"field": "creationInstant", "column": "creation_instant", "kind": "text"}], "read": {"now": "now", "records": "profiles"}};

export const plans: Record<string, Plan> = {
  create: {"inputs": ["actorId", "email", "userName"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "actorId", "from": {"input": "actorId"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "email", "from": {"rt": "normalizeEmail", "input": "email"}}]}]},
  setUserName: {"inputs": ["actorId", "userName"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "actorId", "from": {"input": "actorId"}}]}]},
  readProfile: {"inputs": ["actorId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "actorId", "from": {"input": "actorId"}}]}]},
  findByEmail: {"inputs": ["email"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "email", "from": {"rt": "normalizeEmail", "input": "email"}}]}]},
  destroy: {"inputs": ["actorId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "actorId", "from": {"input": "actorId"}}]}]},
};
