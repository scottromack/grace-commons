// ai-built (delegation.sdd): Delegation's Grant, Add Token, Validate Token and Revoke Delegations For Client, where the
// lowering stops on Validate Token, List Delegations and Read Delegation of the page (library/atoms/delegation.idd).
// Each function takes what a lowered one takes (the runtime, the read the runner hands it, the call's inputs) and
// answers as one does: right with its answer and writes, or left with the refusal. Revoke, List Delegations and Read
// Delegation are left on purpose (Shared Todo calls none of them).

type Status = { tag: "granted" } | { tag: "revoked" };
type Opt<T> = { tag: "given"; value: T } | { tag: "none" };
type Delegation = { delegationId: string; personReference: string; credentialId: string; scope: string;
                    grantInstant: string; status: Status; revocationInstant: Opt<string> };
type Token = { capabilityId: string; delegationId: string };
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });

/** Term string cap: 1,024 code points where the deployment declares none; Execution Contract Input 2 counts code
 *  points. */
const capOf = (rt: any) => (typeof rt?.stringCap === "number" ? rt.stringCap : 1024);
/** Term scope set: the single scope `all` where the deployment declares none (Capability requirement 4). */
const setOf = (rt: any): string[] => (Array.isArray(rt?.scopeSet) ? rt.scopeSet : ["all"]);
/** Term blank (GRACE-lang): the empty string or White_Space code points alone. */
const blank = (rt: any, s: string) => (typeof rt?.isBlank === "function" ? rt.isBlank(s) : /^\s*$/u.test(s));
/** Execution Contract Input 1 and Input 3: an input is malformed where it is no string (or ill-formed text). */
const malformed = (rt: any, s: unknown) => typeof s !== "string" || (typeof rt?.isMalformed === "function" && rt.isMalformed(s));
const over = (rt: any, s: string) => [...s].length > capOf(rt);

const delegations = (reads: any): Delegation[] => (Array.isArray(reads?.delegations) ? reads.delegations : []);
const tokens = (reads: any): Token[] => (Array.isArray(reads?.tokens) ? reads.tokens : []);

/** [Grant] (Operation 1 to 12): one delegation in granted, carrying the delegation id the host allocated at the seam
 *  (Identity 2), the call's person reference, credential id and scope, its grant instant now. */
export function grant(rt: any, reads: any, personReference: string, credentialId: string, scope: string): any {
  // Operation 4: a malformed or over-cap input (Execution Contract Input 1, Input 2)
  for (const s of [personReference, credentialId, scope]) if (malformed(rt, s) || over(rt, s)) return left("invalidRequest");
  if (blank(rt, personReference) || blank(rt, credentialId)) return left("invalidRequest");   // Operation 1, 2
  if (!setOf(rt).includes(scope)) return left("invalidRequest");                             // Operation 3
  // Invariant 1.1: the delegation id is the host's, one no delegation has carried (Identity 2; Capability requirement 6)
  const d: Delegation = { delegationId: reads.allocatedDelegationId, personReference, credentialId, scope,
                          grantInstant: reads.now, status: { tag: "granted" }, revocationInstant: { tag: "none" } };
  return right({ tag: "granted", value: { delegationId: d.delegationId } }, [{ tag: "record", value: d }]);
}

/** [Add Token] (Operation 24 to 31), in its refuses line's order (invalid-request, not-known, already-terminal;
 *  Execution Contract Refusal 1): one token joining the delegation id and the capability id, or none where the same
 *  delegation's token already carries it. */
export function addToken(rt: any, reads: any, delegationId: string, capabilityId: string): any {
  // Operation 24: a blank, malformed or over-cap capability id; an over-cap delegation id (Every action, Input 2)
  if (malformed(rt, capabilityId) || blank(rt, capabilityId) || over(rt, capabilityId)) return left("invalidRequest");
  if (typeof delegationId === "string" && over(rt, delegationId)) return left("invalidRequest");
  const t = tokens(reads).find((x) => x.capabilityId === capabilityId);
  // Invariant 1.2, Invariant 4.5: a capability id names one token, whose delegation id never changes
  if (t && t.delegationId !== delegationId) return left("invalidRequest");                    // Operation 25
  if (malformed(rt, delegationId)) return left("notKnown");                                  // Operation 27
  const d = delegations(reads).find((x) => x.delegationId === delegationId);
  if (!d) return left("notKnown");                                                            // Operation 26
  if (d.status.tag === "revoked") return left("alreadyTerminal");                             // Operation 28
  if (t) return right("added");                                                               // Operation 30, 31
  return right("added", [{ tag: "token", value: { capabilityId, delegationId } }]);          // Operation 29, 31
}

/** [Validate Token] (Operation 32 to 38): valid, with the token's delegation's delegation id, person reference,
 *  credential id and scope, while that delegation stands granted; revoked once it stands revoked; not-known where no
 *  token carries the capability id. Writes nothing. */
export function validateToken(rt: any, reads: any, capabilityId: string): any {
  const invalid = (tag: string) => right({ tag: "invalid", value: { tag } });
  if (malformed(rt, capabilityId) || over(rt, capabilityId)) return invalid("notKnown");      // Operation 33
  const t = tokens(reads).find((x) => x.capabilityId === capabilityId);
  if (!t) return invalid("notKnown");                                                         // Operation 32
  const d = delegations(reads).find((x) => x.delegationId === t.delegationId);
  // Invariant 1.3: every token's delegation id names a delegation; Invariant 2.1: valid only while it stands granted
  if (!d || d.status.tag === "revoked") return invalid(d ? "revoked" : "notKnown");           // Operation 34
  return right({ tag: "valid", value: { delegationId: d.delegationId, personReference: d.personReference,
                                        credentialId: d.credentialId, scope: d.scope } });     // Operation 35, 36
}

/** [Revoke Delegations For Client] (Operation 19 to 23, 48): every granted delegation carrying the credential id
 *  stands revoked, stamped now; no other delegation and no token is written. */
export function revokeDelegationsForClient(rt: any, reads: any, credentialId: string): any {
  if (malformed(rt, credentialId) || over(rt, credentialId)) return left("invalidRequest");   // Operation 48
  // Invariant 4.1, Invariant 4.2, Invariant 4.3, Invariant 4.4: only the status and the revocation instant change;
  // Invariant 5.1, Invariant 5.2: only a granted delegation is written, so a revoked one keeps its status and instant
  const writes = delegations(reads).filter((d) => d.status.tag === "granted" && d.credentialId === credentialId)
    .map((d) => ({ tag: "record", value: { ...d, status: { tag: "revoked" }, revocationInstant: { tag: "given", value: reads.now } } }));
  return right("ok", writes);                                                                 // Operation 22, 23
}
