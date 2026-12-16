// ai-built: the provider check at the seam, against stand-ins for Google's and GitHub's answers (App permission 15, 34).
import { test } from "node:test";
import assert from "node:assert/strict";
import { generateKeyPairSync, createSign } from "node:crypto";
import { providers, settingsOf } from "./provider.js";

const { publicKey, privateKey } = generateKeyPairSync("rsa", { modulusLength: 2048 });
const jwk = { ...(publicKey.export({ format: "jwk" }) as any), kid: "k1", alg: "RS256" };
const NOW = Date.parse("2026-12-16T12:00:00Z");
const enc = (o: unknown) => Buffer.from(JSON.stringify(o)).toString("base64url");
const token = (claims: Record<string, unknown>, key = privateKey) => {
  const body = `${enc({ alg: "RS256", kid: "k1" })}.${enc(claims)}`;
  return `${body}.${createSign("RSA-SHA256").update(body).sign(key).toString("base64url")}`;
};
const good = { iss: "https://accounts.google.com", aud: "gid", sub: "g-123", email: "dee@example.com", email_verified: true,
               name: "Dee Dee", exp: NOW / 1000 + 600 };
const reply = (body: unknown, ok = true) => ({ ok, status: ok ? 200 : 400, json: async () => body });
const googleFetch = (idToken: string) => async (url: string) =>
  url.includes("oauth2.googleapis.com") ? reply({ id_token: idToken }) : reply({ keys: [jwk] });
const settings = settingsOf({ GOOGLE_CLIENT_ID: "gid", GOOGLE_CLIENT_SECRET: "gs", GITHUB_CLIENT_ID: "hid", GITHUB_CLIENT_SECRET: "hs" });

test("settings: a provider is offered only where both of its values are set", () => {
  assert.deepEqual(providers(settingsOf({})).offered, []);
  assert.deepEqual(providers(settingsOf({ GOOGLE_CLIENT_ID: "x" })).offered, []);
  assert.deepEqual(providers(settings).offered.sort(), ["github", "google"]);
  assert.equal(providers(settingsOf({})).authorizeUrl("google", "https://x/cb", "s"), undefined);
});

test("google: a good ID token answers the email, the id and the name", async () => {
  const p = providers(settings, googleFetch(token(good)) as any, () => NOW);
  assert.deepEqual(await p.check("google", "code", "https://x/cb"), { email: "dee@example.com", id: "g-123", name: "Dee Dee" });
  assert.match(p.authorizeUrl("google", "https://x/cb", "st")!, /client_id=gid.*state=st/);
});

test("google: a bad signature, issuer, audience, expiry or an unverified email answers none", async () => {
  const other = generateKeyPairSync("rsa", { modulusLength: 2048 }).privateKey;
  for (const t of [token(good, other), token({ ...good, iss: "https://evil.example" }), token({ ...good, aud: "other" }),
                   token({ ...good, exp: NOW / 1000 - 1 }), token({ ...good, email_verified: false }), token({ ...good, email: undefined }), "not.a.jwt", ""]) {
    const p = providers(settings, googleFetch(t) as any, () => NOW);
    assert.equal(await p.check("google", "code", "https://x/cb"), undefined, t.slice(0, 20));
  }
});

const githubFetch = (emails: unknown, user: unknown = { id: 99, name: null, login: "dee" }, access: unknown = { access_token: "at" }) =>
  async (url: string) => url.includes("login/oauth/access_token") ? reply(access) : url.endsWith("/user") ? reply(user) : reply(emails);

test("github: the primary verified email, the id and the name (the login where no name)", async () => {
  const p = providers(settings, githubFetch([{ email: "a@x.io", primary: false, verified: true }, { email: "dee@example.com", primary: true, verified: true }]) as any);
  assert.deepEqual(await p.check("github", "code", "https://x/cb"), { email: "dee@example.com", id: "99", name: "dee" });
});

test("github: no verified primary email, no token or a failed call answers none; an unset provider answers none", async () => {
  assert.equal(await providers(settings, githubFetch([{ email: "a@x.io", primary: true, verified: false }]) as any).check("github", "c", "r"), undefined);
  assert.equal(await providers(settings, githubFetch([], undefined, { error: "bad_verification_code" }) as any).check("github", "c", "r"), undefined);
  assert.equal(await providers(settings, (async () => { throw new Error("down"); }) as any).check("github", "c", "r"), undefined);
  assert.equal(await providers(settingsOf({})).check("github", "c", "r"), undefined);
});
