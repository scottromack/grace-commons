// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/session.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; allocatedMore: string[]; records: string } } = {"name": "sessions", "record": "session", "key": "sessionTokenDigest", "columns": [{"field": "sessionTokenDigest", "column": "_id", "kind": "text"}, {"field": "sessionId", "column": "session_id", "kind": "text"}, {"field": "principalRef", "column": "principal_ref", "kind": "text"}, {"field": "credentialId", "column": "credential_id", "kind": "text"}, {"field": "issuedByRef", "column": "issued_by_ref", "kind": "text"}, {"field": "issuedAt", "column": "issued_at", "kind": "text"}, {"field": "expiresAt", "column": "expires_at", "kind": "text"}, {"field": "status", "column": "status", "kind": "member", "members": ["active", "revoked"]}, {"field": "revokedAt", "column": "revoked_at", "kind": "optional"}, {"field": "revokedByRef", "column": "revoked_by_ref", "kind": "optional"}, {"field": "revocationReason", "column": "revocation_reason", "kind": "optional"}, {"field": "effectiveStatus", "column": "effective_status", "kind": "optional"}], "read": {"now": "now", "allocated": "allocatedSessionTokenDigest", "records": "sessions", "allocatedMore": ["allocatedSessionId"]}};

export const plans: Record<string, Plan> = {
  issue: {"inputs": ["principalRef", "credentialId", "issuedByRef", "sessionDuration"], "reads": []},
  validate: {"inputs": ["sessionTokenDigest"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "sessionTokenDigest", "from": {"input": "sessionTokenDigest"}}]}]},
  revoke: {"inputs": ["sessionTokenDigest", "revokedByRef", "reason"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "sessionTokenDigest", "from": {"input": "sessionTokenDigest"}}]}]},
  revokeSessionsForCredential: {"inputs": ["credentialId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "credentialId", "from": {"input": "credentialId"}}]}]},
  read: {"inputs": ["filter"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "status", "from": {"member": "active"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "status", "from": {"member": "revoked"}}]}]},
  readSession: {"inputs": ["sessionId"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "sessionId", "from": {"input": "sessionId"}}]}]},
};
