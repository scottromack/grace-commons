// The browser stories' hold on the app: start a build on the XTDB the run holds, read the links it prints in place of mail,
// and stop it. The address of the app is one variable (E2E_URL): where it is set, no app is started and the stories that
// need the mail or the provider's stand-in are skipped (staging, report.md).
import { spawn, type ChildProcess } from "node:child_process";
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath } from "node:url";

export const todo = resolve(dirname(fileURLToPath(import.meta.url)), "..");
export const external = process.env.E2E_URL;
export type Running = { url: string; log: () => string; stop: () => Promise<void> };

/** The links an app has printed in place of mail, oldest first, each with the email it was for and its kind. */
export const mails = (log: string) =>
  [...log.matchAll(/\[mail to ([^\]]+)\] your ([a-z -]+) \(not sent: [^)]*\): (\S+)/g)].map((m) => ({ email: m[1], kind: m[2], link: m[3] }));

let ports = 4100 + (process.pid % 400);
export const nextPort = () => ++ports;

/** Start `bun screen/serve.ts` as the Dockerfile does, from `dir` (a checkout of the demo), on the run's XTDB, with the stand-in
 *  read first where `standIn` names one. It answers when the app prints its address. */
export async function startApp(opts: { dir?: string; port?: number; standIn?: string; env?: Record<string, string>; name?: string; cmd?: string[] } = {}): Promise<Running> {
  const dir = opts.dir ?? todo, port = opts.port ?? nextPort();
  mkdirSync(resolve(todo, "e2e/.run"), { recursive: true });
  const file = resolve(todo, `e2e/.run/${opts.name ?? "app"}-${port}.log`);
  writeFileSync(file, "");
  const cmd = opts.cmd ?? ["bun", ...(opts.standIn ? ["--preload", opts.standIn] : []), "screen/serve.ts"];
  const child: ChildProcess = spawn(cmd[0], cmd.slice(1), { cwd: dir, stdio: ["ignore", "pipe", "pipe"], env: {
    ...process.env, GRACE_STORE: "xtdb", NODE_ENV: "production", PORT: String(port), GRACE_DEMO: "", APP_ORIGIN: "",
    GITHUB_CLIENT_ID: "e2e-github", GITHUB_CLIENT_SECRET: "e2e-secret", GOOGLE_CLIENT_ID: "e2e-google", GOOGLE_CLIENT_SECRET: "e2e-secret",
    ...opts.env } });
  const add = (b: Buffer) => writeFileSync(file, readFileSync(file, "utf8") + b.toString());
  child.stdout!.on("data", add); child.stderr!.on("data", add);
  let exited = false; child.on("exit", () => { exited = true; });
  for (let i = 0; i < 300 && !readFileSync(file, "utf8").includes("the to-do app:"); i++) {
    if (exited) throw new Error(`the app ended before it answered:\n${readFileSync(file, "utf8")}`);
    await new Promise((r) => setTimeout(r, 200));
  }
  if (!readFileSync(file, "utf8").includes("the to-do app:")) { child.kill(); throw new Error(`the app did not answer in 60 s:\n${readFileSync(file, "utf8")}`); }
  return { url: `http://localhost:${port}`, log: () => readFileSync(file, "utf8"),
    stop: () => new Promise<void>((done) => { if (exited) return done(); child.once("exit", () => done()); child.kill("SIGTERM"); }) };
}
