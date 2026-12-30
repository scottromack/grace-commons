// The provider stand-in of the browser stories (unit `tests: the to-do app's screens are walked in a browser, from an old
// account and a new one`). `bun --preload e2e/stand-in.ts screen/serve.ts` starts the app as the Dockerfile does, with this
// one file read first: it answers the addresses of Google's and GitHub's token, key and user calls as those providers do
// (app/provider.ts takes its fetch as an argument and uses the global one by default), and passes every other address on.
// screen/serve.ts does not import it, so the deployed app has no way in that a person does not have.
import { createSign, generateKeyPairSync } from "node:crypto";

const real = globalThis.fetch;
const { privateKey, publicKey } = generateKeyPairSync("rsa", { modulusLength: 2048 });
const jwk = { ...publicKey.export({ format: "jwk" }), kid: "e2e-key", alg: "RS256", use: "sig" };
const b64 = (o: unknown) => Buffer.from(typeof o === "string" ? o : JSON.stringify(o)).toString("base64url");
const reply = (body: unknown) => Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { "content-type": "application/json" } }));

/** Google's ID token for the person the story signs in as, signed with the key this file publishes under Google's address. */
const idToken = (clientId: string) => {
  const head = b64({ alg: "RS256", kid: "e2e-key", typ: "JWT" });
  const claims = b64({ iss: "https://accounts.google.com", aud: clientId, sub: "google-e2e-1", email: "gina.google@example.com",
                       email_verified: true, name: "Gina Google", exp: Math.floor(Date.now() / 1000) + 600 });
  const sig = createSign("RSA-SHA256").update(`${head}.${claims}`).sign(privateKey).toString("base64url");
  return `${head}.${claims}.${sig}`;
};

globalThis.fetch = (async (input: any, init?: any) => {
  const url = String(input?.url ?? input);
  if (url === "https://oauth2.googleapis.com/token") return reply({ id_token: idToken(new URLSearchParams(String(init?.body)).get("client_id")!) });
  if (url === "https://www.googleapis.com/oauth2/v3/certs") return reply({ keys: [jwk] });
  if (url === "https://github.com/login/oauth/access_token") return reply({ access_token: "e2e-github-token" });
  if (url === "https://api.github.com/user") return reply({ id: 4242, login: "pat-github", name: "Pat Github" });
  if (url === "https://api.github.com/user/emails") return reply([{ email: "pat.github@example.com", primary: true, verified: true }]);
  return real(input, init);
}) as typeof fetch;
