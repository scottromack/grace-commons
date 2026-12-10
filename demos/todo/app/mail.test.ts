// ai-built: the mail transport's tests (mail.sdd).
import { test } from "node:test";
import assert from "node:assert/strict";
import { createServer } from "node:net";
import nodemailer from "nodemailer";
import { mailer, message, settingsFromEnv } from "./mail.js";
import type { Mail } from "./host.js";

const signUp: Mail = { kind: "sign-up link", email: "ann@example.com", actorId: "a1", token: "t1" };
const reset: Mail = { kind: "reset link", email: "ann@example.com", actorId: "a1", token: "t2" };
const link = "https://todo.example/signup/finish?a=a1&t=t1&e=ann%40example.com";
const quiet = () => { const lines: string[] = []; return { lines, log: { log: (s: string) => lines.push(s), error: (s: string) => lines.push(s) } }; };

test("settings by environment, with their defaults", () => {
  const s = settingsFromEnv({ SMTP_HOST: "smtp.resend.com", SMTP_PORT: "465", SMTP_SECURE: "true", SMTP_USER: "resend",
                              SMTP_FROM: "Grace To-do <todo@mail.gracecommons.dev>" });
  assert.deepEqual(s, { host: "smtp.resend.com", port: 465, secure: true, user: "resend", pass: undefined,
                        from: "Grace To-do <todo@mail.gracecommons.dev>" });
  const d = settingsFromEnv({});
  assert.equal(d.host, undefined); assert.equal(d.port, 587); assert.equal(d.secure, false);
});

test("no SMTP_HOST: skipped, and the link printed", async () => {
  const q = quiet();
  const out = await mailer(settingsFromEnv({}), { log: q.log })(signUp, link);
  assert.deepEqual(out, { status: "skipped", reason: "smtp not configured" });
  assert.ok(q.lines.some((l) => l.includes(link)));
});

test("SMTP_USER set and SMTP_PASS not: skipped, and the link printed", async () => {
  const q = quiet();
  const out = await mailer(settingsFromEnv({ SMTP_HOST: "127.0.0.1", SMTP_USER: "resend" }), { log: q.log })(signUp, link);
  assert.deepEqual(out, { status: "skipped", reason: "smtp password not set" });
  assert.ok(q.lines.some((l) => l.includes(link)));
});

test("the email is plain text: the subject the link's page is titled, and the link alone", () => {
  assert.deepEqual(message(signUp, link, "F <f@x.dev>"), { from: "F <f@x.dev>", to: "ann@example.com", subject: "Set your password", text: `${link}\n` });
  assert.equal(message(reset, link, "F <f@x.dev>").subject, "Choose a new password");
  assert.equal(message({ ...signUp, kind: "list invitation", minted: true }, link, "F <f@x.dev>").subject, "Join a shared list");
});

test("sent: the transport takes the message, and the log holds no link", async () => {
  const q = quiet();
  const sent: any[] = [];
  const json = nodemailer.createTransport({ jsonTransport: true });
  const transport = { sendMail: async (m: any) => { sent.push(m); return json.sendMail(m); } };
  const out = await mailer(settingsFromEnv({ SMTP_FROM: "F <f@x.dev>" }), { log: q.log, transport })(reset, link);
  assert.deepEqual(out, { status: "sent" });
  assert.equal(sent.length, 1);
  assert.equal(sent[0].text, `${link}\n`);
  assert.equal(sent[0].html, undefined);
  assert.ok(!q.lines.some((l) => l.includes(link)));
});

test("a server that refuses: failed, never thrown, and the log holds no link", async () => {
  const q = quiet();
  const server = createServer((sock) => sock.destroy());
  await new Promise<void>((r) => server.listen(0, "127.0.0.1", r));
  const port = (server.address() as any).port;
  try {
    const out = await mailer(settingsFromEnv({ SMTP_HOST: "127.0.0.1", SMTP_PORT: String(port), SMTP_USER: "u", SMTP_PASS: "secret-pass" }),
                             { log: q.log })(signUp, link);
    assert.equal(out.status, "failed");
    assert.ok(!q.lines.some((l) => l.includes(link) || l.includes("secret-pass")));
  } finally {
    server.close();
  }
});
