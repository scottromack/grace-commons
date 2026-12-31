// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/actor-identity.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; allocatedMore: string[]; records: string } } = {"name": "attestations", "record": "attestation", "key": "attestationId", "columns": [{"field": "actionRef", "column": "action_ref", "kind": "text"}, {"field": "actorRef", "column": "actor_ref", "kind": "text"}, {"field": "proof", "column": "proof", "kind": "text"}, {"field": "attestedAt", "column": "attested_at", "kind": "text"}, {"field": "attestationId", "column": "_id", "kind": "text"}], "read": {"now": "now", "allocated": "allocatedAttestationId", "records": "attestations", "allocatedMore": ["allocatedActorId"]}};

export const plans: Record<string, Plan> = {
  attest: {"inputs": ["actionRef", "actorRef", "credential"], "reads": [], "seam": ["credentialCheck", "proof", "registryAnswer", "revocationStatusRevokedFrom"]},
  verify: {"inputs": ["attestationId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "attestationId", "from": {"input": "attestationId"}}]}], "seam": ["proofCheck", "registryAnswer"]},
  read: {"inputs": [], "reads": [{"name": "r1", "kind": "set", "where": []}]},
  mintActorId: {"inputs": ["actorType"], "reads": []},
  readActor: {"inputs": ["actorId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "actorId", "from": {"input": "actorId"}}], "table": "actor"}]},
  readAttestation: {"inputs": ["attestationId"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "attestationId", "from": {"input": "attestationId"}}]}]},
};

// the atom's other tables, by the tag the generated Write gives a row of each (runner.ts, Atom.tables)
export const tables: Record<string, Table & { read: { records: string } }> = {"actor": {"name": "actors", "record": "actor", "key": "actorId", "columns": [{"field": "actorId", "column": "_id", "kind": "text"}, {"field": "actorType", "column": "actor_type", "kind": "text"}], "read": {"records": "actors"}}};
