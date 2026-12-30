// ai-built (capability.sdd): Capability's Allocate, Redeem, Revoke Capabilities For Scope and Read, from library/atoms/capability.idd,
// where the lowering stops on every action of the page. Each function takes what a lowered one takes (the runtime,
// the read the runner hands it, the call's inputs in the page's signature order) and answers as one does: right with
// its answer and writes, or left with the refusal. Revoke is left on purpose (Shared Todo calls Allocate, Redeem,
// Revoke Capabilities For Scope and Read; the app page's Atoms section).

type Status = { tag: "allocated" } | { tag: "redeemed" } | { tag: "revoked" };
type Opt<T> = { tag: "given"; value: T } | { tag: "none" };
type Capability = {
  tokenDigest: string; capabilityId: string; allocatorRef: string; scope: string; maxRedemptions: number;
  remainingRedemptions: number; allocatedAt: string; expiresAt: Opt<string>; status: Status; redeemedAt: Opt<string>;
  revokedAt: Opt<string>; revokedByRef: Opt<string>; revocationReason: Opt<string>;
};
const none = { tag: "none" } as const;
const given = <T>(value: T) => ({ tag: "given" as const, value });
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });

/** Term maximum length: 1,024 code points where the deployment declares none (String 6), counted PER Execution
 *  Contract Input 2. */
const capOf = (rt: any) => (typeof rt?.stringCap === "number" ? rt.stringCap : 1024);
/** Term window length: a whole number of seconds, carried as a number and never as text (Execution Contract Input 1). */
const windowLength = (n: unknown): n is number => typeof n === "number" && Number.isInteger(n);
/** Term cap on the window length: the longest window length a supplied lifespan or the default capability lifespan may
 *  carry, 31,536,000 seconds (365 days) where the deployment declares none (Capability requirement 16). */
const windowCapOf = (rt: any): number => (typeof rt?.capOnTheWindowLength === "number" ? rt.capOnTheWindowLength : 31536000);
/** Term default capability lifespan: 24 hours, in whole seconds, where the deployment configures none; the deployment
 *  may configure another ONLY IF it is a window length above the zero duration and within the cap on the window length
 *  (Capability requirement 6). */
// Operation 11, Operation 80: an instance whose default capability lifespan is no window length, does not exceed the
// zero duration or exceeds the cap on the window length does not start (Execution Contract Logic confinement 17). The
// render has no start step for this piece, so the instance's first call stops here, before any read is judged and with
// nothing written.
const defaultLifespanOf = (rt: any): number => {
  const d = rt?.defaultCapabilityLifespan;
  if (d == null) return 86400;   // the deployment declares none
  if (!windowLength(d) || d <= 0 || d > windowCapOf(rt))
    throw new Error(`Capability Operation 11, Operation 80: the default capability lifespan ${JSON.stringify(d)} is no ` +
                    "window length above the zero duration within the cap on the window length, so the instance does not start");
  return d;
};
/** Term no expiry: the string `no-expiry`, the one value of the lifespan input that is no window length and is not
 *  malformed (Execution Contract Input 3). */
export const NO_EXPIRY = "no-expiry";
/** GRACE-lang Term blank: the empty string or White_Space code points alone. */
const blank = (rt: any, s: string) => (typeof rt?.isBlank === "function" ? rt.isBlank(s) : /^\s*$/u.test(s));
/** Execution Contract Input 1 and Input 3: a string input is malformed where it is no string (or ill-formed text). */
const malformed = (rt: any, s: unknown) => typeof s !== "string" || (typeof rt?.isMalformed === "function" && rt.isMalformed(s));
const over = (rt: any, s: string) => [...s].length > capOf(rt);
/** GRACE-lang Term blank, of a whole number: the call carries none (Max Redemptions, Lifespan). */
const blankNumber = (n: unknown) => n == null;
/** Term whole count: a whole number of one or more, with no fractional part. */
const whole = (n: unknown): n is number => typeof n === "number" && Number.isInteger(n);
/** Execution Contract Logic confinement 10: an instant's order. */
const at = (i: string) => Date.parse(i);
const plusSeconds = (rt: any, i: string, n: number) =>
  typeof rt?.instantPlusSeconds === "function" ? rt.instantPlusSeconds(i, n) : new Date(at(i) + n * 1000).toISOString();

/** Term lapsed: the capability's status EQUALS allocated, the capability carries an expiry instant and now DOES NOT
 *  PRECEDE that expiry instant; a capability carrying no expiry instant never lapses (Invariant 10.1). */
// Expiry 2, Expiry 3, Expiry 4, Invariant 6.3, Invariant 6.4, Invariant 7.3, Invariant 7.4, Invariant 13.1,
// Invariant 13.2, Invariant 13.3: a lapse is derived here and never written: no stored expired status, no stamp, no
// write, the counter untouched, the record standing allocated; Expiry 5: nothing schedules it
const lapsed = (c: Capability, now: string) =>
  c.status.tag === "allocated" && c.expiresAt?.tag === "given" && !(at(now) < at(c.expiresAt.value));
/** Term effective status: expired where the capability is lapsed, the stored status otherwise (Expiry 6, Expiry 7). */
// Invariant 13.4: the effective status rests on the stored status, the expiry instant and now alone
const effective = (c: Capability, now: string) => (lapsed(c, now) ? "expired" : c.status.tag);

/** Code point order (Execution Contract Logic confinement 10): code point by code point, a prefix first. */
const byCodePoint = (a: string, b: string) => {
  const x = [...a], y = [...b];
  for (let i = 0; i < Math.min(x.length, y.length); i++) { const d = x[i].codePointAt(0)! - y[i].codePointAt(0)!; if (d) return d; }
  return x.length - y.length;
};

const recs = (reads: any): Capability[] => (Array.isArray(reads?.capabilities) ? reads.capabilities : []);

/** [Allocate] (Operation 1, 2, 4 to 17, 70, 72, 73, 79, 81, 91; String 7): one capability recorded in allocated, carrying
 *  the token digest and the capability id the host supplied at the seam (Identity 4, 14, 17; Operation 72, 79),
 *  answering the token material the seam supplied, unchanged, and the capability id (Operation 73). `allocate(
 *  allocator_ref, scope, optional max_redemptions, optional lifespan)`, refusing invalid-request | storage-failure, the
 *  one listed first answering (Execution Contract Refusal 1). */
export function allocate(rt: any, reads: any, allocatorRef: string, scope: string, maxRedemptions?: unknown,
                         lifespan?: unknown): any {
  const defaultLife = defaultLifespanOf(rt);   // Operation 11, Operation 80
  // Operation 4, Operation 5, String 7, Execution Contract Input 3: a blank, over-long or malformed allocator
  // reference or scope (String 1 to 4: compared as given, nothing trimmed, normalized or case-folded)
  for (const s of [allocatorRef, scope]) if (malformed(rt, s) || blank(rt, s) || over(rt, s)) return left("invalidRequest");
  // Operation 7, Operation 8, Operation 9, Operation 70: a supplied max redemptions is a whole count above zero
  if (!blankNumber(maxRedemptions) && (!whole(maxRedemptions) || maxRedemptions <= 0)) return left("invalidRequest");
  // Operation 12, Operation 13, Operation 70, Operation 91: a lifespan is blank, no expiry, or a window length above the
  // zero duration and within the cap on the window length; any other text, or a number that is no whole number of
  // seconds, is malformed
  const noExpiry = lifespan === NO_EXPIRY;
  if (!blankNumber(lifespan) && !noExpiry && (!windowLength(lifespan) || lifespan <= 0 || lifespan > windowCapOf(rt)))
    return left("invalidRequest");
  const max = blankNumber(maxRedemptions) ? 1 : (maxRedemptions as number);   // Operation 6: the single-use default
  const life = blankNumber(lifespan) ? defaultLife : (lifespan as number);    // Operation 10: the default lifespan
  // Identity 6, Invariant 12.1, Invariant 12.2, Invariant 12.4: Allocate reads the token digest the seam supplied (its
  // plan's key read, checked again at commit); one a retained capability carries is refused, and nothing is written
  // (Term token material: Allocate answers storage-failure; Execution Contract Read 4, Logic confinement 21)
  if (recs(reads).some((r) => r.tokenDigest === reads.allocatedTokenDigest)) return left("storageFailure");
  // State 2, State 16, Invariant 5.1: every capability carries its token digest, capability id, allocator reference,
  // scope, max redemptions, remaining redemptions, allocation instant and status; State 17: no capability token stored
  const capability: Capability = {
    tokenDigest: reads.allocatedTokenDigest,       // Operation 79
    capabilityId: reads.allocatedCapabilityId,     // Operation 72
    allocatorRef, scope,                           // Identity 12, Non-goal 1, Non-goal 3: neither one interpreted
    maxRedemptions: max, remainingRedemptions: max,   // Operation 17; Invariant 2.3: never above the max from here on
    allocatedAt: reads.now,                        // Operation 14: from the injected now (Logic confinement 11)
    // Operation 15, Term expiry deadline (allocated_at + lifespan), computed once (Operation 16); Operation 81,
    // Invariant 10.2: no expiry instant only where the call carried no expiry
    expiresAt: noExpiry ? none : given(plusSeconds(rt, reads.now, life)),
    status: { tag: "allocated" },                  // Operation 2
    // State 6, State 7: an allocated capability carries no redemption instant and no revocation field; Invariant 6.2,
    // Invariant 6.5, Invariant 6.6, Invariant 6.7, Invariant 9.1, Invariant 9.2, Invariant 9.3: no action held here
    // writes a revocation field (Revoke is not held)
    redeemedAt: none, revokedAt: none, revokedByRef: none, revocationReason: none,
  };
  return right({ tag: "allocated", value: { capabilityToken: reads.allocatedCapabilityToken, capabilityId: reads.allocatedCapabilityId } },
               [{ tag: "record", value: capability }]);   // Operation 1, Operation 73
}

/** [Redeem] (Operation 19, 21 to 29, 31 to 33, 69, 71, 75): by the token digest the host supplied at the seam for the
 *  token the call carries (Term token digest); `redeem(capability_token)` answers redeemed(scope, allocator_ref) |
 *  invalid(redemption failure), refusing storage-failure where the database refuses its write (lowering nothing). */
// Operation 21, Operation 22, Invariant 3.1, Invariant 3.2, Invariant 3.3, Invariant 3.4, Invariant 5.3: the token is
// the whole call; no identity is taken, checked, inferred or recorded
export function redeem(rt: any, reads: any, capabilityToken: string): any {
  defaultLifespanOf(rt);   // Operation 11, Operation 80: no call of an instance that does not start
  const invalid = (tag: string) => right({ tag: "invalid", value: { tag } });
  // Operation 75: a malformed or over-cap token names no capability
  if (malformed(rt, capabilityToken) || over(rt, capabilityToken)) return invalid("notKnown");
  const c = recs(reads).find((r) => r.tokenDigest === reads.tokenDigest);
  if (!c) return invalid("notKnown");                                   // Operation 23
  // State 11, State 12, Invariant 7.1, Invariant 7.2: a redeemed or revoked capability is never written again; each of
  // Operation 24, 25 and 26 holds in one status, so no two apply to one call
  if (c.status.tag === "redeemed") return invalid("exhausted");          // Operation 24
  if (c.status.tag === "revoked") return invalid("revoked");             // Operation 25
  if (lapsed(c, reads.now)) return invalid("expired");                   // Operation 26, 27; Operation 31: nothing lowered
  // Operation 28, Operation 69: here the effective status is allocated, so Redeem answers redeemed; Operation 71: the
  // counter falls by one; Operation 32, Operation 33: at zero the capability stands redeemed, stamped from the injected
  // now (State 4, Invariant 6.1); Invariant 1.1, Invariant 8.1: every other recorded field stands as read;
  // Invariant 2.1: the counter only falls; Invariant 2.5: a live capability's counter is above zero (Check 2.4), so it stops at
  // zero; Invariant 4.4: each success lowers it by one, so the successes never exceed the max; Invariant 11.1,
  // Invariant 11.2, State 13: no action held here removes a capability
  const remaining = c.remainingRedemptions - 1;
  const after: Capability = remaining === 0
    ? { ...c, remainingRedemptions: 0, status: { tag: "redeemed" }, redeemedAt: given(reads.now) }
    : { ...c, remainingRedemptions: remaining };
  return right({ tag: "redeemed", value: { scope: c.scope, allocatorRef: c.allocatorRef } },   // Operation 29
               [{ tag: "record", value: after }]);
}

/** [Revoke Capabilities For Scope] (Operation 82 to 90, String 11): every revocable capability that carries the
 *  allocator reference and the scope stands revoked, with who, when and why; its counter untouched (Operation 87); no
 *  other capability is written (Operation 86), a lapsed one among them; ok whether or not one was live (Operation 88, 89). */
export function revokeCapabilitiesForScope(rt: any, reads: any, allocatorRef: string, scope: string, revokedByRef: string,
                                           reason: string): any {
  defaultLifespanOf(rt);   // Operation 11, Operation 80: no call of an instance that does not start
  for (const s of [allocatorRef, scope, revokedByRef, reason]) if (malformed(rt, s) || blank(rt, s) || over(rt, s)) return left("invalidRequest");
  return right({ tag: "ok" }, recs(reads)
    .filter((c) => c.allocatorRef === allocatorRef && c.scope === scope && c.status.tag === "allocated" && !lapsed(c, reads.now))
    .map((c) => ({ tag: "record", value: { ...c, status: { tag: "revoked" }, revokedAt: given(reads.now),
                                           revokedByRef: given(revokedByRef), revocationReason: given(reason) } })));
}

/** Term filter: capability id, capability token (matched by its token digest, the one the host supplied at the seam
 *  for the filter's token), allocator reference, any combination or none; a capability matches when it carries every
 *  value the filter names (String 1), and a filter naming no field matches every capability. A blank value or a value
 *  over the cap (Operation 68), a field other than the three (Operation 77), or two values for one field, carried as
 *  no string (Operation 78), matches none. */
function matches(rt: any, filter: unknown, c: Capability, digest: unknown): boolean {
  if (filter == null || typeof filter !== "object" || Array.isArray(filter)) return false;
  for (const [k, v] of Object.entries(filter as Record<string, unknown>)) {
    if (malformed(rt, v) || blank(rt, v as string) || over(rt, v as string)) return false;
    if (k === "capabilityId") { if (c.capabilityId !== v) return false; }
    else if (k === "capabilityToken") { if (typeof digest !== "string" || c.tokenDigest !== digest) return false; }
    else if (k === "allocatorRef") { if (c.allocatorRef !== v) return false; }
    else return false;
  }
  return true;
}

/** [Read] (Operation 51 to 54, 68, 74, 77, 78; Execution Contract Read 5, Read 6): `read(filter)` answers every
 *  capability the filter matches, uncapped (Read 6), each whole with its effective status and capability id, writing
 *  nothing; in Read 5's order, the page naming none: the allocation instant (the record's creation instant), earliest
 *  first, then the capability id ascending. */
// Operation 53, Operation 54: the liveness query rests on the effective status, never on the stored status alone
export function read(rt: any, reads: any, filter: unknown): any {
  defaultLifespanOf(rt);   // Operation 11, Operation 80: no call of an instance that does not start
  const out = recs(reads).filter((c) => matches(rt, filter, c, reads.tokenDigest))
    .sort((a, b) => at(a.allocatedAt) - at(b.allocatedAt) || byCodePoint(a.capabilityId, b.capabilityId))
    .map((c) => ({ ...c, effectiveStatus: effective(c, reads.now) }));   // Operation 51, Operation 74
  return right(out);   // Operation 52: no write
}
