// Note: this is an automatically generated file. Do not edit.
// Generated from library/atoms/invitation.idd by tools/grace/lower_store.py: the atom's table (Execution
// Contract, Data layer contract) and the read plan of each action, read off the lowered actions' terms.

import type { Table, Plan } from "../../store/store.js";

export const table: Table & { read: { now: string; allocated: string; allocatedMore: string[]; records: string } } = {"name": "invitations", "record": "invitation", "key": "tokenDigest", "columns": [{"field": "tokenDigest", "column": "_id", "kind": "text"}, {"field": "invitationId", "column": "invitation_id", "kind": "text"}, {"field": "inviterRef", "column": "inviter_ref", "kind": "text"}, {"field": "inviteeRef", "column": "invitee_ref", "kind": "optional"}, {"field": "context", "column": "context", "kind": "text"}, {"field": "offeredScope", "column": "offered_scope", "kind": "text"}, {"field": "initiatedAt", "column": "initiated_at", "kind": "text"}, {"field": "expiresAt", "column": "expires_at", "kind": "text"}, {"field": "status", "column": "status", "kind": "member", "members": ["pending", "accepted", "declined", "revoked"]}, {"field": "acceptingIdentityRef", "column": "accepting_identity_ref", "kind": "optional"}, {"field": "acceptedAt", "column": "accepted_at", "kind": "optional"}, {"field": "declinedAt", "column": "declined_at", "kind": "optional"}, {"field": "revokedAt", "column": "revoked_at", "kind": "optional"}, {"field": "revokedByRef", "column": "revoked_by_ref", "kind": "optional"}, {"field": "revocationReason", "column": "revocation_reason", "kind": "optional"}, {"field": "effectiveStatus", "column": "effective_status", "kind": "optional"}], "read": {"now": "now", "allocated": "allocatedTokenDigest", "records": "invitations", "allocatedMore": ["allocatedInvitationId", "allocatedInvitationToken"]}};

export const plans: Record<string, Plan> = {
  initiate: {"inputs": ["inviterRef", "inviteeRef", "context", "offeredScope", "lifespan"], "reads": []},
  accept: {"inputs": ["invitationToken", "acceptingIdentityRef"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "tokenDigest", "from": {"seam": "tokenDigest"}}]}]},
  decline: {"inputs": ["invitationToken"], "reads": [{"name": "r1", "kind": "key", "where": [{"field": "tokenDigest", "from": {"seam": "tokenDigest"}}]}]},
  revoke: {"inputs": ["invitationId", "revokedByRef", "reason"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "invitationId", "from": {"input": "invitationId"}}]}]},
  revokeListInvitations: {"inputs": ["context"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "context", "from": {"input": "context"}}]}]},
  read: {"inputs": ["filter"], "reads": [{"name": "r1", "kind": "set", "where": [{"field": "status", "from": {"member": "pending"}}]}, {"name": "r2", "kind": "set", "where": [{"field": "status", "from": {"member": "accepted"}}]}, {"name": "r3", "kind": "set", "where": [{"field": "status", "from": {"member": "declined"}}]}, {"name": "r4", "kind": "set", "where": [{"field": "status", "from": {"member": "revoked"}}]}]},
};
