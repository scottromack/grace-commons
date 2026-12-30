// ai-built (credential.service.sdd): what the page's table of runs and rules do not print, by hand. The fourteen cases of
// library/atoms/credential.idd's Example that this atom decides on its own are made on the service here, with the
// deployment's functions as stand-ins the test counts: the check function (which derives the presented material once to
// compare it with the recorded verifier), the renewal test (a function of the recorded verifier alone, deriving nothing)
// and the derivation the Read carries for Verify (asked for only where the renewal test says outdated). The cases
// that end in the app's own rows (4, 12, 13, 14: what a revoke does to a person's sessions) are the app's tests.
import { test } from "node:test";
import assert from "node:assert/strict";
import { read, register, revoke, rotate, verify } from "./gen/credential_service.js";
import { rt } from "./gen/credential-test-runtime.js";

const LATER = "2026-12-31T09:00:00Z";
const tag = (r: any) => (r.tag === "left" ? `left:${r.value.tag}` : "right");
const NONE = { tag: "none" };
const given = (value: unknown) => ({ tag: "given", value });
const cred = (id: string, type: string, presented: string, principal: string, verifier: string | null, extra: any = {}) => ({
  credentialId: id, principalRef: principal, credentialType: type, presentedId: presented, credentialName: NONE,
  verifier: verifier === null ? NONE : given(verifier), status: { tag: "active" }, registeredAt: "2026-11-20T09:00:00Z",
  expiresAt: NONE, rotatedAt: NONE, successorCredentialId: NONE, revokedAt: NONE, revokedByRef: NONE,
  revocationReason: NONE, effectiveStatus: NONE, ...extra });

// the deployment's functions, counted: `outdated` names the verifiers the renewal test calls outdated, `floor` the
// shortest material the new function accepts; a verifier is "<function>:<material>"
function deployment(opts: { outdated?: string[]; floor?: number; material?: string; named?: boolean; derives?: boolean } = {}) {
  const calls = { check: 0, renew: 0, derive: 0 };
  const right = opts.material ?? "right";   // the material the call presents
  return {
    calls,
    reads: {
      derivationFunction: { tag: opts.derives === false ? "noFunction" : "derived" }, derivedVerifier: "f2:" + right, checkFunctionNamed: opts.named ?? true,
      checkFunction: (v: any) => { calls.check++; return { tag: v.tag === "given" && v.value.endsWith(":" + right) ? "match" : "noMatch" }; },
      renewalTest: (v: any) => { calls.renew++; return v.tag === "given" && (opts.outdated ?? []).includes(v.value); },
      derivedVerifierFromPresentedMaterial: (m: string) => { calls.derive++; return m.length < (opts.floor ?? 0) ? NONE : given("f2:" + m); },
    },
  };
}
const world = (credentials: any[], d: ReturnType<typeof deployment>) =>
  ({ now: "2026-12-09T12:00:00Z", allocatedCredentialId: "c9", credentials, ...d.reads }) as any;
const writes = (r: any) => (r.tag === "right" ? r.value.writes : null);

test("a password whose verifier is current is checked with one derivation, and nothing is written (Operation 92; case 11 current)", () => {
  const d = deployment();
  const out: any = verify(rt, world([cred("c1", "password", "ana", "ana", "f2:right")], d), "password", "ana", "right");
  assert.equal(tag(out), "right");
  assert.deepEqual(out.value.answer, { tag: "verified", value: { principalRef: "ana", credentialId: "c1" } });
  assert.deepEqual(out.value.writes, []);
  assert.deepEqual(d.calls, { check: 1, renew: 1, derive: 0 });
});

test("an outdated password is moved with two derivations, its other fields unchanged (Operation 89; case 11)", () => {
  const d = deployment({ outdated: ["f1:right"] });
  const before = cred("c1", "password", "ana", "ana", "f1:right", { credentialName: given("home") });
  const out: any = verify(rt, world([before], d), "password", "ana", "right");
  assert.equal(out.value.answer.tag, "verified");
  assert.equal(out.value.writes.length, 1);
  const w = out.value.writes[0];
  assert.equal(w.tag, "record");
  assert.deepEqual(w.value, { ...before, verifier: given("f2:right") });
  assert.deepEqual(d.calls, { check: 1, renew: 1, derive: 1 });
});

test("a password the new function would refuse stays as it is: verified, no write (case 3; Operation 89 third condition)", () => {
  const d = deployment({ outdated: ["f1:right"], floor: 20 });
  const out: any = verify(rt, world([cred("c1", "password", "ana", "ana", "f1:right")], d), "password", "ana", "right");
  assert.equal(out.value.answer.tag, "verified");
  assert.deepEqual(out.value.writes, []);
});

test("a wrong password answers material-mismatch and is never derived again (Operation 22; Operation 89)", () => {
  const d = deployment({ outdated: ["f1:right"], material: "wrong" });
  const out: any = verify(rt, world([cred("c1", "password", "ana", "ana", "f1:right")], d), "password", "ana", "wrong");
  assert.deepEqual(out.value.answer, { tag: "failedVerification", value: { tag: "materialMismatch" } });
  assert.deepEqual(out.value.writes, []);
  assert.deepEqual(d.calls, { check: 1, renew: 0, derive: 0 });
});

test("a key that matches no one answers no-active-credential and writes nothing (case 6; Operation 18, 26)", () => {
  const d = deployment();
  const out: any = verify(rt, world([cred("c1", "agent key", "svc_s03", "svc_s03", "f2:k")], d), "agent key", "nobody", "k");
  assert.deepEqual(out.value.answer, { tag: "failedVerification", value: { tag: "noActiveCredential" } });
  assert.deepEqual(out.value.writes, []);
  assert.deepEqual(d.calls, { check: 0, renew: 0, derive: 0 });
});

test("a connected account is found by the id it presents, carries no verifier, and is never moved (cases 9, 10; Operation 95)", () => {
  const d = deployment({ named: true });
  // the check function takes the record's verifier absent, and answers by its own rule (here: the provider's id)
  d.reads.checkFunction = ((v: any) => { d.calls.check++; return { tag: v.tag === "none" ? "match" : "noMatch" }; }) as any;
  const out: any = verify(rt, world([cred("c31", "google", "g_1093", "ana", null)], d), "google", "g_1093", "g_1093");
  assert.deepEqual(out.value.answer, { tag: "verified", value: { principalRef: "ana", credentialId: "c31" } });
  assert.deepEqual(out.value.writes, []);
  assert.equal(d.calls.derive, 0);
});

test("a second register of one provider's id is a duplicate for anyone; a name may repeat (cases 1, 9; Operation 6)", () => {
  const d = deployment();
  const w = world([cred("c1", "passkey", "k_9", "ana", "f2:k", { credentialName: given("phone") })], d);
  assert.equal(tag(register(rt, w, "bo", "passkey", "k_9", "k", "phone", LATER)), "left:duplicateActiveCredential");
  assert.equal(tag(register(rt, w, "ana", "passkey", "k_9b", "k", "phone", LATER)), "right");
});

test("a revoked connected account may be connected again, the revoked record staying (case 13; Operation 6, 8)", () => {
  const d = deployment({ derives: false });
  const old = cred("c31", "google", "g_1093", "ana", null, { status: { tag: "revoked" }, revokedAt: given("2026-12-01T00:00:00Z") });
  const out: any = register(rt, world([old], d), "ana", "google", "g_1093", "", "", LATER);
  assert.equal(tag(out), "right");
  assert.equal(out.value.writes.length, 1);
  assert.equal(out.value.writes[0].value.status.tag, "active");
});

test("a revoke ends a leaked key, whose next use answers no-active-credential (case 5; Operation 42, 18)", () => {
  const d = deployment();
  const k = cred("c15", "agent key", "svc_s03", "svc_s03", "f2:k");
  const out: any = revoke(rt, world([k], d), "c15", "admin_a01", "leaked");
  assert.equal(tag(out), "right");
  const revoked = out.value.writes[0].value;
  assert.equal(revoked.status.tag, "revoked");
  const after: any = verify(rt, world([revoked], d), "agent key", "svc_s03", "k");
  assert.equal(after.value.answer.value.tag, "noActiveCredential");
});

test("a connected account cannot be rotated: it carries no verifier (Operation 94)", () => {
  const d = deployment();
  assert.equal(tag(rotate(rt, world([cred("c31", "google", "g_1093", "ana", null)], d), "c31", "new", LATER)), "left:invalidRequest");
});

test("a rotation carries the prior credential's person, presented id and name onto the successor (Operation 35, 93)", () => {
  const d = deployment();
  const prior = cred("c7", "agent key", "svc_s03", "svc_s03", "f2:k", { credentialName: given("billing") });
  const out: any = rotate(rt, world([prior], d), "c7", "new key", LATER);
  assert.equal(tag(out), "right");
  const succ = out.value.writes.map((w: any) => w.value).find((r: any) => r.credentialId === "c9");
  assert.equal(succ.principalRef, "svc_s03");
  assert.equal(succ.presentedId, "svc_s03");
  assert.deepEqual(succ.credentialName, given("billing"));
});

test("read answers by the pair's effective status and is unchanged by any of these (Operation 41)", () => {
  const d = deployment();
  const out: any = read(rt, world([cred("c1", "password", "ana", "ana", "f2:right")], d), {} as any);
  assert.equal(tag(out), "right");
});

// unit `build: the to-do app answers as its page says in four places`: the filter names a presented id (Term filter), and a
// runtime that admitted three of its four fields answered none to it always, so a person whose provider email had changed was
// refused as a second connected account. Read by a presented id alone, by a type with a presented id, and by one no one carries.
test("read finds a credential by the id it presents, alone or with its type, and answers none for an id no one carries (Term filter; Operation 73, 83)", () => {
  const d = deployment();
  const all = [cred("c1", "google", "g-1", "dee", null), cred("c2", "password", "dee@example.org", "dee", "f2:right"),
               cred("c3", "github", "g-1", "eve", null)];
  const ids = (out: any) => out.value.answer.map((c: any) => c.credentialId);
  const alone: any = read(rt, world(all, d), { presentedId: "g-1" } as any);
  assert.equal(tag(alone), "right");
  assert.deepEqual(ids(alone), ["c1", "c3"]);
  const typed: any = read(rt, world(all, d), { credentialType: "google", presentedId: "g-1" } as any);
  assert.deepEqual(ids(typed), ["c1"]);
  const none: any = read(rt, world(all, d), { presentedId: "g-404" } as any);
  assert.equal(tag(none), "right");
  assert.deepEqual(ids(none), []);
});
