// ai-built (reaction.sdd): Reaction's React, Withdraw, Clear, Look Up and Count, where the lowering stops on the page
// (library/atoms/reaction.idd at bfd400bf). Each function takes what a lowered one takes (the runtime, the read the
// runner hands it, the call's inputs) and answers as one does: right with its answer and writes, or left with the refusal.

type Status = { tag: "held" } | { tag: "withdrawn" };
type Reaction = { personReference: string; itemReference: string; reactionName: string; firstReactedInstant: string; status: Status };
const left = (tag: string) => ({ tag: "left", value: { tag } });
const right = (answer: unknown, writes: unknown[] = []) => ({ tag: "right", value: { answer, writes } });

/** Term string cap: 1,024 code points where the deployment declares none; Execution Contract Input 2 counts code points. */
const capOf = (rt: any) => (typeof rt?.stringCap === "number" ? rt.stringCap : 1024);
/** Term reaction set: the single name like where the deployment declares none (Capability requirement 7). */
const setOf = (rt: any): string[] => (Array.isArray(rt?.reactionSet) ? rt.reactionSet : ["like"]);
/** A cap a deployment declares: a whole number of one or more and no more than 1,000,000 (Term bounds), else none. */
const declared = (v: unknown, otherwise: number) =>
  (typeof v === "number" && Number.isInteger(v) && v >= 1 && v <= 1_000_000 ? v : otherwise);
/** Term person cap: 1 where the deployment declares none (Capability requirement 8). */
const personCapOf = (rt: any) => declared(rt?.personCap, 1);
/** Term item cap: 1,000,000 where the deployment declares none (Capability requirement 11). */
const itemCapOf = (rt: any) => declared(rt?.itemCap, 1_000_000);
/** Term blank (GRACE-lang): the empty string or White_Space code points alone. */
const blank = (rt: any, s: string) => (typeof rt?.isBlank === "function" ? rt.isBlank(s) : /^\s*$/u.test(s));
/** Execution Contract Input 1: a reference or a name is malformed where it is no string (or ill-formed text). */
const malformed = (rt: any, s: unknown) => typeof s !== "string" || (typeof rt?.isMalformed === "function" && rt.isMalformed(s));
const over = (rt: any, s: string) => [...s].length > capOf(rt);
/** Operation 1 to 3, 23 to 25, 33, 34: one input's refusal, malformed, blank or over the cap. */
const bad = (rt: any, s: unknown) => malformed(rt, s) || blank(rt, s as string) || over(rt, s as string);
/** Code point order (Execution Contract Logic confinement 10): code point by code point, a prefix first. */
const byCodePoint = (a: string, b: string) => {
  const x = [...a], y = [...b];
  for (let i = 0; i < Math.min(x.length, y.length); i++) { const d = x[i].codePointAt(0)! - y[i].codePointAt(0)!; if (d) return d; }
  return x.length - y.length;
};
/** Which of two instants is the later: by the instant each names, by code point order where one names none. */
const byInstant = (a: string, b: string) => {
  const x = Date.parse(a), y = Date.parse(b);
  return Number.isFinite(x) && Number.isFinite(y) ? x - y : byCodePoint(a, b);
};

const recs = (reads: any): Reaction[] => (Array.isArray(reads?.reactions) ? reads.reactions : []);
const held = (r: Reaction) => r.status?.tag === "held";
// Execution Contract Input 5: two references or two names compare code point for code point; each reference comes
// in canonicalized at the seam by the deployment (Execution Contract Logic confinement 13), so none is normalized here
const ofPair = (r: Reaction, p: unknown, i: unknown) => r.personReference === p && r.itemReference === i;
const ofTriple = (r: Reaction, p: unknown, i: unknown, n: unknown) => ofPair(r, p, i) && r.reactionName === n;

/** Term surplus rival: of the rivals (Term rival: a held reaction carrying the pair of the call and a reaction name
 *  other than the call's), each one that no fewer than the person cap less 1 other rivals follow; a rival follows
 *  another where its first reacted instant is the later, the greater reaction name in code point order deciding a tie. */
function surplusRivals(rt: any, rs: Reaction[], p: string, i: string, n: string): Reaction[] {
  const rivals = rs.filter((r) => held(r) && ofPair(r, p, i) && r.reactionName !== n);
  const follows = (b: Reaction, a: Reaction) => {
    const d = byInstant(b.firstReactedInstant, a.firstReactedInstant);
    return d !== 0 ? d > 0 : byCodePoint(b.reactionName, a.reactionName) > 0;
  };
  return rivals.filter((x) => rivals.filter((y) => y !== x && follows(y, x)).length >= personCapOf(rt) - 1)
    .sort((a, b) => (follows(a, b) ? 1 : follows(b, a) ? -1 : 0));
}

/** [React] (Operation 1 to 12, 23 to 25, 36): the triple's reaction held, every surplus rival withdrawn, in one
 *  commit. Refuses in its refuses line's order (Execution Contract Refusal 1): invalid-person-reference |
 *  invalid-item-reference | invalid-reaction-name | already-reacted | storage-failure (the last the runner's). */
export function react(rt: any, reads: any, personReference: string, itemReference: string, reactionName: string): any {
  if (bad(rt, personReference)) return left("invalidPersonReference");   // Operation 1, Operation 23
  if (bad(rt, itemReference)) return left("invalidItemReference");   // Operation 2, Operation 24
  if (bad(rt, reactionName)) return left("invalidReactionName");   // Operation 3, Operation 25
  // Operation 4: a name the reaction set does not offer, compared code point for code point (Execution Contract Input 5)
  if (!setOf(rt).includes(reactionName)) return left("invalidReactionName");
  const rs = recs(reads);
  const surplus = surplusRivals(rt, rs, personReference, itemReference, reactionName);
  // Operation 36: the held reactions carrying the item reference number the item cap or more, no held reaction carries
  // the triple of the call, and no surplus rival exists (a person's other reaction the call withdraws leaves its place)
  const onItem = rs.filter((r) => held(r) && r.itemReference === itemReference);
  if (onItem.length >= itemCapOf(rt) && !onItem.some((r) => ofTriple(r, personReference, itemReference, reactionName))
      && surplus.length === 0)
    return left("alreadyReacted");
  const writes: unknown[] = [];
  // Invariant 1.1: two reactions never share a triple: React writes the triple's own reaction where one stands, and a
  // new one only where none does; the store's key is the triple, so a second record under it fails the commit's check
  const mine = rs.find((r) => ofTriple(r, personReference, itemReference, reactionName));
  if (!mine) {   // Operation 5, 6, 7: exactly one reaction, the triple of the call, stamped now, held
    writes.push({ tag: "record", value: { personReference, itemReference, reactionName,
                                          firstReactedInstant: reads.now, status: { tag: "held" } } });
  } else if (!held(mine)) {   // Operation 8: a withdrawn one stands held again
    // Invariant 2.1, Invariant 2.2, Invariant 2.3, Invariant 2.4: every write of a standing reaction copies its first
    // reacted instant, person reference, item reference and reaction name from the record read, the status alone new
    writes.push({ tag: "record", value: { ...mine, status: { tag: "held" } } });
  }   // Operation 9: a held one is not changed
  // Operation 10: every surplus rival withdrawn, in the same commit (Execution Contract Database 1); Operation 11: a
  // rival that is no surplus rival is left as it is
  for (const r of surplus)
    writes.push({ tag: "record", value: { ...r, status: { tag: "withdrawn" } } });
  return right("ok", writes);   // Operation 12
}

/** [Withdraw] (Operation 1 to 3, 13 to 16, 23 to 25): a held reaction stands withdrawn; a withdrawn one, or none,
 *  writes nothing. Refuses invalid-person-reference | invalid-item-reference | invalid-reaction-name | storage-failure. */
export function withdraw(rt: any, reads: any, personReference: string, itemReference: string, reactionName: string): any {
  if (bad(rt, personReference)) return left("invalidPersonReference");   // Operation 1, Operation 23
  if (bad(rt, itemReference)) return left("invalidItemReference");   // Operation 2, Operation 24
  if (bad(rt, reactionName)) return left("invalidReactionName");   // Operation 3, Operation 25
  const mine = recs(reads).find((r) => ofTriple(r, personReference, itemReference, reactionName));
  // Operation 13; State 3: the reaction stands withdrawn, removed never; Invariant 2.1 to 2.4: its other fields stand
  if (mine && held(mine)) return right("ok", [{ tag: "record", value: { ...mine, status: { tag: "withdrawn" } } }]);
  return right("ok");   // Operation 14, Operation 15: no write; Operation 16
}

/** [Clear] (Operation 31 to 35): every held reaction carrying the item reference, whoever holds it, stands withdrawn;
 *  an item with none writes nothing. Refuses invalid-item-reference | storage-failure (the last the runner's). */
export function clear(rt: any, reads: any, itemReference: string): any {
  if (bad(rt, itemReference)) return left("invalidItemReference");   // Operation 33, Operation 34
  // Operation 31; Operation 32: where no held reaction carries it, no write; State 3, Invariant 2.1 to 2.4 as Withdraw
  const writes = recs(reads).filter((r) => held(r) && r.itemReference === itemReference)
    .map((r) => ({ tag: "record", value: { ...r, status: { tag: "withdrawn" } } }));
  return right("ok", writes);   // Operation 35
}

/** [Look Up] (Operation 17 to 19, 26, 27, 29): the names of the held reactions carrying the pair, in code point
 *  order; an empty list for a blank, over-cap or malformed reference (Execution Contract Query 5). */
export function lookUp(rt: any, reads: any, personReference: string, itemReference: string): any {
  if (bad(rt, personReference) || bad(rt, itemReference)) return right([]);   // Operation 26, Operation 27
  return right(recs(reads).filter((r) => held(r) && ofPair(r, personReference, itemReference))   // Operation 17, 18
    .map((r) => r.reactionName).sort(byCodePoint));   // Operation 29; Operation 19: no write
}

/** [Count] (Operation 20 to 22, 28, 30): each reaction name held on the item with its tally (Term tally), in code
 *  point order of reaction name; an empty list for a blank, over-cap or malformed reference (Execution Contract Query 5). */
export function count(rt: any, reads: any, itemReference: string): any {
  if (bad(rt, itemReference)) return right([]);   // Operation 28
  const tally = new Map<string, number>();   // Operation 20, Operation 21
  for (const r of recs(reads)) if (held(r) && r.itemReference === itemReference) tally.set(r.reactionName, (tally.get(r.reactionName) ?? 0) + 1);
  // Operation 30; Operation 22: no write
  return right([...tally.keys()].sort(byCodePoint).map((reactionName) => ({ reactionName, tally: tally.get(reactionName)! })));
}
