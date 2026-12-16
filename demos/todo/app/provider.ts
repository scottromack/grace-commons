// ai-built: the host's check of a sign-in provider's signed answer at the seam (app.sdd; Shared Todo App permission 15,
// App permission 34, Term provider check). The host confirms the provider's answer BEFORE it calls `sign in with a
// provider`, and hands that action only the email the answer marks verified, the provider's id for the person and the
// provider's name for the person. For `google`: the ID token's signature (RS256, against the keys Google publishes),
// issuer, audience and expiry, and the email the token marks verified. For `github`: the OAuth exchange of the authorization
// code, then the person's id and name and the primary email GitHub's programming interface marks verified. A provider
// with no client settings is not offered (no button, no route).
// Form that replaces it: the deployment's provider registry, read from its declaration (App permission 35).
import { createPublicKey, createVerify } from "node:crypto";

export type Provider = "google" | "github";
/** What the host hands `sign in with a provider`: the checked answer's email, id and name. */
export type Checked = { email: string; id: string; name: string };
export type Settings = Partial<Record<Provider, { id: string; secret: string }>>;
type Fetch = (url: string, init?: any) => Promise<{ ok: boolean; status: number; json(): Promise<any> }>;

/** The settings the environment holds: a provider is on only where both of its values are set. */
export function settingsOf(env: Record<string, string | undefined>): Settings {
  const out: Settings = {};
  if (env.GOOGLE_CLIENT_ID && env.GOOGLE_CLIENT_SECRET) out.google = { id: env.GOOGLE_CLIENT_ID, secret: env.GOOGLE_CLIENT_SECRET };
  if (env.GITHUB_CLIENT_ID && env.GITHUB_CLIENT_SECRET) out.github = { id: env.GITHUB_CLIENT_ID, secret: env.GITHUB_CLIENT_SECRET };
  return out;
}

const b64 = (s: string) => Buffer.from(s, "base64url");

export function providers(settings: Settings, fetchImpl: Fetch = fetch as any, now: () => number = () => Date.now()) {
  /** The address the person is sent to at the provider, `state` carried back unchanged. */
  const authorizeUrl = (p: Provider, redirectUri: string, state: string): string | undefined => {
    const cfg = settings[p];
    if (!cfg) return undefined;
    const q = new URLSearchParams({ client_id: cfg.id, redirect_uri: redirectUri, state });
    if (p === "google") {
      q.set("response_type", "code"); q.set("scope", "openid email profile");
      return `https://accounts.google.com/o/oauth2/v2/auth?${q}`;
    }
    q.set("scope", "read:user user:email");
    return `https://github.com/login/oauth/authorize?${q}`;
  };
  const post = async (url: string, body: Record<string, string>) => {
    const r = await fetchImpl(url, { method: "POST", headers: { "content-type": "application/x-www-form-urlencoded", accept: "application/json" },
                                     body: new URLSearchParams(body).toString() });
    return r.ok ? r.json() : undefined;
  };
  const get = async (url: string, headers: Record<string, string> = {}) => {
    const r = await fetchImpl(url, { headers: { accept: "application/json", ...headers } });
    return r.ok ? r.json() : undefined;
  };

  async function google(code: string, redirectUri: string): Promise<Checked | undefined> {
    const cfg = settings.google!;
    const tok = await post("https://oauth2.googleapis.com/token",
      { code, client_id: cfg.id, client_secret: cfg.secret, redirect_uri: redirectUri, grant_type: "authorization_code" });
    const jwt: string | undefined = tok?.id_token;
    const [h, p, sig] = String(jwt ?? "").split(".");
    if (!h || !p || !sig) return undefined;
    const head = JSON.parse(b64(h).toString()), claims = JSON.parse(b64(p).toString());
    if (head.alg !== "RS256") return undefined;
    const keys = await get("https://www.googleapis.com/oauth2/v3/certs");
    const jwk = (keys?.keys ?? []).find((k: any) => k.kid === head.kid);
    if (!jwk) return undefined;
    const ok = createVerify("RSA-SHA256").update(`${h}.${p}`).verify(createPublicKey({ key: jwk, format: "jwk" }), b64(sig));
    const aud = Array.isArray(claims.aud) ? claims.aud : [claims.aud];
    if (!ok || !["https://accounts.google.com", "accounts.google.com"].includes(claims.iss) || !aud.includes(cfg.id)
        || !(claims.exp * 1000 > now()) || claims.email_verified !== true && claims.email_verified !== "true"
        || !claims.email || !claims.sub) return undefined;
    return { email: String(claims.email), id: String(claims.sub), name: String(claims.name ?? "") };
  }

  async function github(code: string, redirectUri: string): Promise<Checked | undefined> {
    const cfg = settings.github!;
    const tok = await post("https://github.com/login/oauth/access_token",
      { code, client_id: cfg.id, client_secret: cfg.secret, redirect_uri: redirectUri });
    const at: string | undefined = tok?.access_token;
    if (!at) return undefined;
    const auth = { authorization: `Bearer ${at}`, "x-github-api-version": "2022-11-28" };
    const [user, emails] = await Promise.all([get("https://api.github.com/user", auth), get("https://api.github.com/user/emails", auth)]);
    const primary = (Array.isArray(emails) ? emails : []).find((e: any) => e.primary === true && e.verified === true);
    if (!user?.id || !primary?.email) return undefined;
    return { email: String(primary.email), id: String(user.id), name: String(user.name ?? user.login ?? "") };
  }

  /** The provider's checked answer, or none where any part of the check fails: nothing is handed to the action. */
  const check = async (p: Provider, code: string, redirectUri: string): Promise<Checked | undefined> => {
    if (!settings[p] || !code) return undefined;
    try { return p === "google" ? await google(code, redirectUri) : await github(code, redirectUri); } catch { return undefined; }
  };
  return { authorizeUrl, check, offered: (Object.keys(settings) as Provider[]) };
}
export type Providers = ReturnType<typeof providers>;
