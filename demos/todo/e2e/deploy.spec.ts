// deploy.sh whole, with no Fly (unit `build: one command takes a build of the to-do app to staging or live, its one-time steps
// first`; deploy.sdd). `fly` is a stand-in on the PATH (e2e/stand-in-fly/fly): it records what it is called with, keeps one app's
// machines in a file, forwards `fly proxy` to the XTDB this run holds, and starts today's build as `fly deploy` would. The store is
// filled by the last build deployed, as old-account.spec.ts fills it. The script runs in a scratch repository (a clone of a bare
// origin that holds this copy of demos/todo, on main as pushed), with a HOME of its own, so the copies it makes stay in scratch.
import { execFileSync, spawnSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, readdirSync, renameSync, rmSync, statSync, symlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test, expect, password } from "./test";
import { nextPort, startApp, todo } from "./app";
import { makeList, signIn, signUp } from "./ui";

const commit = process.env.E2E_OLD_COMMIT ?? "8c146f4e6f";
const canary = "canary-not-a-token-0b7f";
const xtdbPort = process.env.XTDB_PORT ?? "5439";

type Scratch = { root: string; work: string; home: string; fly: string; app: string; appPort: number };
let s: Scratch;
let mine: string, mine2: string;

function sh(cmd: string, args: string[], cwd: string) { return execFileSync(cmd, args, { cwd, stdio: "pipe" }).toString(); }

function scratch(): Scratch {
  const root = mkdtempSync(join(tmpdir(), "deploy-spec-"));
  const origin = join(root, "origin.git"), work = join(root, "work"), home = join(root, "home"), fly = join(root, "fly");
  mkdirSync(home); mkdirSync(fly);
  sh("git", ["init", "-q", "--bare", "-b", "main", origin], root);
  sh("git", ["clone", "-q", origin, work], root);
  sh("git", ["checkout", "-q", "-b", "main"], work);
  mkdirSync(join(work, "demos/todo"), { recursive: true });
  execFileSync("bash", ["-c", `tar -C '${todo}' -cf - --exclude=node_modules --exclude=.run . | tar -C '${join(work, "demos/todo")}' -xf -`]);
  writeFileSync(join(work, ".gitignore"), "node_modules\nscreen/screen.built.css\n.run\n");
  symlinkSync(join(todo, "node_modules"), join(work, "demos/todo/node_modules"));
  sh("git", ["add", "-A"], work);
  sh("git", ["-c", "user.name=t", "-c", "user.email=t@example.org", "commit", "-q", "-m", "the build under test"], work);
  sh("git", ["push", "-q", "origin", "main"], work);
  return { root, work, home, fly, app: join(work, "demos/todo"), appPort: nextPort() };
}

/** Run deploy.sh staging in the scratch repository; `typed` is what is typed at the prompt. */
function deploy(env: Record<string, string> = {}, typed = "staging\n") {
  const r = spawnSync("bash", ["demos/todo/deploy.sh", "staging"], {
    cwd: s.work, input: typed, encoding: "utf8", timeout: 280_000,
    env: { ...process.env, HOME: s.home, PATH: `${join(todo, "e2e/stand-in-fly")}:${process.env.PATH}`, FLY_API_TOKEN: canary,
           FLY_STAND_DIR: s.fly, FLY_STAND_XTDB_PORT: xtdbPort, FLY_STAND_APP_PORT: String(s.appPort), FLY_STAND_APP_DIR: s.app,
           DEPLOY_ORIGIN: `http://localhost:${s.appPort}`, XTDB_PORT: xtdbPort, ...env },
  });
  return { status: r.status, out: r.stdout, err: r.stderr, all: r.stdout + r.stderr };
}
const calls = () => (existsSync(join(s.fly, "calls.log")) ? readFileSync(join(s.fly, "calls.log"), "utf8").trim().split("\n").filter(Boolean) : []);
const machines = () => JSON.parse(readFileSync(join(s.fly, "machines.json"), "utf8"));
const reset = () => { rmSync(join(s.fly, "calls.log"), { force: true }); rmSync(join(s.fly, "machines.json"), { force: true }); };
const stopApp = () => { const f = join(s.fly, "app.pid"); if (existsSync(f)) { try { process.kill(Number(readFileSync(f, "utf8")), "SIGTERM"); } catch { /* gone */ } rmSync(f); } };
const alive = (pid: number) => { try { process.kill(pid, 0); return true; } catch { return false; } };
/** What the scripts report on the store as it stands, read without writing: the credentials and the actors and the lists they would carry. */
function wouldDo() {
  const run = (f: string) => execFileSync("npx", ["tsx", f, "--dry-run"], { cwd: todo, env: { ...process.env, GRACE_STORE: "xtdb" }, stdio: "pipe" }).toString();
  return { credentials: JSON.parse(run("app/migrate-credentials.ts")), actorTypes: JSON.parse(run("app/migrate-actor-types.ts")),
           ordering: JSON.parse(run("app/migrate-ordering.ts")), lists: placing() };
}
/** What the placing would do; where it refuses (an entry still in the old column), the refusal. */
function placing() {
  try { return JSON.parse(execFileSync("npx", ["tsx", "app/place-lists.ts", "--dry-run"], { cwd: todo, env: { ...process.env, GRACE_STORE: "xtdb" }, stdio: "pipe" }).toString()); }
  catch (e: any) { return { refused: String(e.stderr), placed: [] as unknown[] }; }
}
/** The rows list Ordering's table holds, as the store keeps them (the column `list_id` of the build before the sequence key, or `sequence_key`). */
function listEntryRows(): any[] {
  const out = execFileSync("npx", ["tsx", "--eval", `(async () => {
    const { connect, VALID } = await import("./store/xtdb.js");
    const { ATOMS } = await import("./app/app.js");
    const sql = connect({ host: process.env.XTDB_HOST, port: Number(process.env.XTDB_PORT) });
    try { console.log(JSON.stringify(await sql.unsafe("SELECT * FROM " + ATOMS["list Ordering"].table.name + " " + VALID))); } finally { await sql.end(); }
  })().catch((e) => { console.error(String(e)); process.exit(1); });`],
    { cwd: todo, env: { ...process.env, GRACE_STORE: "xtdb", XTDB_HOST: "127.0.0.1", XTDB_PORT: xtdbPort }, stdio: "pipe" }).toString();
  return JSON.parse(out.trim().split("\n").pop()!);
}

/** The lists a person holds stand in their order from the first (the old build places them); take that order out, as it was before list
 *  Ordering kept one, so that the placing has a list to place. */
function unplace() {
  execFileSync("npx", ["tsx", "--eval", `(async () => {
    const { connect } = await import("./store/xtdb.js");
    const { ATOMS } = await import("./app/app.js");
    const sql = connect({ host: process.env.XTDB_HOST, port: Number(process.env.XTDB_PORT) });
    try { await sql.unsafe("ERASE FROM " + ATOMS["list Ordering"].table.name + " WHERE _id IS NOT NULL"); } finally { await sql.end(); }
  })().catch((e) => { console.error(String(e)); process.exit(1); });`],
    { cwd: todo, env: { ...process.env, GRACE_STORE: "xtdb", XTDB_HOST: "127.0.0.1", XTDB_PORT: xtdbPort }, stdio: "pipe" });
}

/** One person's order that holds both forms, as a build that read the new column left it beside the entries the builds before the
 *  sequence key wrote (the sequence in the column list_id, no sequence_key): old-item in the old form at 1, new-item in the new at 1. */
function writeMixedOrder() {
  execFileSync("npx", ["tsx", "--eval", `(async () => {
    const { connect } = await import("./store/xtdb.js");
    const { ATOMS } = await import("./app/app.js");
    const sql = connect({ host: process.env.XTDB_HOST, port: Number(process.env.XTDB_PORT) });
    try { await sql.unsafe("INSERT INTO " + ATOMS["list Ordering"].table.name + " RECORDS {_id: '[\\"old-sequence\\",\\"old-item\\"]', item_id: 'old-item', place: '1', list_id: 'old-sequence'}, {_id: '[\\"old-sequence\\",\\"new-item\\"]', item_id: 'new-item', place: '1', sequence_key: 'old-sequence'}"); } finally { await sql.end(); }
  })().catch((e) => { console.error(String(e)); process.exit(1); });`],
    { cwd: todo, env: { ...process.env, GRACE_STORE: "xtdb", XTDB_HOST: "127.0.0.1", XTDB_PORT: xtdbPort }, stdio: "pipe" });
}

test.describe.configure({ mode: "serial" });

test("the store is filled by the last deployed build, which signs in on it before the carry", async ({ page }) => {
  test.setTimeout(240_000);
  s = scratch();
  const old = await startApp({ cmd: ["bash", "e2e/old-build.sh", commit], name: "old-fill" });
  try {
    mine = await signUp(page, old, "dora");
    const list = await makeList(page);
    for (const t of ["Milk", "Eggs"]) {
      const add = list.getByRole("textbox", { name: /^New task in/ });
      await add.fill(t); await add.press("Enter");
      await expect(page.getByRole("checkbox", { name: `Complete: ${t}` })).toBeVisible();
    }
    await page.context().clearCookies();
    await signIn(page, old, mine);   // the control: before the carry, a person signs in on the old build
  } finally { await old.stop(); }
  unplace();
  expect(wouldDo().credentials.carried).toBeGreaterThan(0);
  expect(wouldDo().actorTypes.carried).toBeGreaterThan(0);   // the old build wrote the actor id alone
  expect(wouldDo().lists.placed.length).toBeGreaterThan(0);
  // the builds before the sequence key kept an order in the column list_id: one such entry, and beside it an entry of the same person's order
  // in the new form, as a build that read the new column left it. The placing refuses it (the stop of 2026-12-31, `a check no longer holds:
  // check:2`, was this) and the carry of Ordering's entries comes first, the old entry after the new one.
  writeMixedOrder();
  const refused = wouldDo();
  expect(refused.lists.refused).toMatch(/with no sequence key.*migrate-ordering/s);
  expect(refused.ordering.tables.map((t: any) => [t.table, t.carried, t.mixed])).toEqual([["entries", 0, []], ["list_entries", 1, [{ sequence: "old-sequence", kept: 1, toBottom: 1 }]]]);
});

test("a full disk, a dirty tree and a word that is not the name each stop before anything is changed", async () => {
  test.setTimeout(240_000);
  reset();
  const before = wouldDo();
  // a full disk: stops after the proxy and the read, before the machines are stopped
  const full = deploy({ FLY_STAND_DISK_PCT: "95" });
  expect(full.status).not.toBe(0);
  expect(full.err).toMatch(/95% used.*Nothing was stopped/);
  expect(calls().some((c) => c.startsWith("machine stop") || c.startsWith("machine update") || c.startsWith("deploy"))).toBe(false);
  // no packages installed: stops in step 1, before fly is asked anything, and says so (the probe of step 2 would say the database took no write)
  reset();
  const modules = join(s.app, "node_modules"), held = join(s.app, "node_modules.held");
  renameSync(modules, held);
  try {
    const bare = deploy();
    expect(bare.status).not.toBe(0);
    expect(bare.err).toMatch(/the app's packages are not installed here: npm ci, in demos\/todo\. Nothing was changed\./);
    expect(calls()).toEqual([]);
  } finally { renameSync(held, modules); }
  // a dirty tree: stops before fly is asked anything
  reset();
  writeFileSync(join(s.app, "dirty.txt"), "x");
  const dirty = deploy();
  expect(dirty.status).not.toBe(0);
  expect(dirty.err).toMatch(/the tree is not clean/);
  expect(calls()).toEqual([]);
  rmSync(join(s.app, "dirty.txt"));
  // a word that is not the name
  const word = deploy({}, "yes\n");
  expect(word.status).not.toBe(0);
  expect(word.err).toMatch(/the word was not staging/);
  expect(calls().every((c) => c === "auth whoami")).toBe(true);
  // the store is as it was
  expect(wouldDo()).toEqual(before);
});

test("the stand-in refuses what fly refuses in a flag: --wait-timeout 60 is no duration, and a flag fly does not have is an error", () => {
  // the stop of 2027-01-01 (`Error: invalid argument "60" for "-w, --wait-timeout" flag: must be a duration like "30s" or "5m"`): the stand-in took any word
  const fly = (...args: string[]) => spawnSync("bash", [join(todo, "e2e/stand-in-fly/fly"), ...args], { encoding: "utf8", env: { ...process.env, FLY_STAND_DIR: s.fly } });
  reset();
  const bad = fly("machine", "stop", "m1", "-a", "grace-todo-staging", "--wait-timeout", "60");
  expect(bad.status).toBe(1);
  expect(bad.stderr).toContain('invalid argument "60" for "-w, --wait-timeout" flag: must be a duration like "30s" or "5m"');
  for (const good of ["60s", "5m", "1m30s"]) expect(fly("machine", "stop", "m1", "-a", "grace-todo-staging", "--wait-timeout", good).status, good).toBe(0);
  expect(fly("machine", "stop", "m1", "-a", "grace-todo-staging", "-w", "5m").status).toBe(0);
  expect(fly("machine", "stop", "m1", "--no-such-flag").stderr).toContain("unknown flag: --no-such-flag");
  expect(fly("machine", "update", "m1", "-a", "grace-todo-staging", "--autostart=maybe").stderr).toContain('invalid argument "maybe" for "--autostart" flag');
  expect(fly("machine", "update", "m1", "-a", "grace-todo-staging", "--autostart", "false").status).toBe(1);   // a boolean flag takes its value after `=` only
  expect(fly("machine", "update", "m1", "-a", "grace-todo-staging", "--autostart=false", "--skip-start", "--yes").status).toBe(0);
  reset();
});

test("a machine that will not stop stops the run before anything is carried, and the report says what it read of the machines, not that they are stopped", async () => {
  test.setTimeout(240_000);
  reset();
  const before = wouldDo();
  const r = deploy({ FLY_STAND_STOP_FAIL: "1" });
  writeFileSync(join(todo, "e2e/.run/deploy-stop-failed-run.txt"), r.all);
  expect(r.status).not.toBe(0);
  expect(r.err).toMatch(/could not stop machine m1 of grace-todo-staging/);
  // what it says: the machines were not all stopped, nothing was carried, and what `fly machine list` answered just now
  expect(r.err).toMatch(/Done before it stopped:\s+- nothing: no machine was stopped and nothing was carried/);
  expect(r.err).toMatch(/the machines were not all stopped, and nothing was carried or deployed/);
  expect(r.err).toMatch(/What it read of grace-todo-staging's machines just now:\s+machine m1: started, autostart true/);
  expect(r.err).toContain("(none: as read just now no machine is stopped and none has autostart off)");
  // what it does not say: that the machines are stopped, when none was
  expect(r.err).not.toMatch(/still stopped|are stopped/);
  expect(r.err).not.toMatch(/carried the credentials|cannot sign in on the old build/);
  expect(machines()).toEqual([{ id: "m1", state: "started", config: { services: [{ autostart: true }] } }]);
  const verbs = calls().map((c) => c.split(" ").slice(0, 2).join(" "));
  expect(verbs).not.toContain("deploy -c");
  expect(verbs.filter((v) => v === "machine update")).toEqual([]);
  expect(alive(Number(readFileSync(join(s.fly, "proxy.pid"), "utf8")))).toBe(false);
  expect(wouldDo()).toEqual(before);
  // where fly does not answer the list when the report reads it (the third list: the first two are the script's own): it says that, and not what state they are in
  reset();
  const dark = deploy({ FLY_STAND_STOP_FAIL: "1", FLY_STAND_LIST_FAIL_AFTER: "2" });
  expect(dark.status).not.toBe(0);
  expect(dark.err).toMatch(/fly did not answer the list of grace-todo-staging's machines, so what state they are in is not known/);
  expect(dark.err).not.toMatch(/still stopped|are stopped/);
  expect(wouldDo()).toEqual(before);
});

test("a whole run carries the store and places the lists, copies outside every repository, and deploys; a second run changes nothing before its deploy", async ({ page }) => {
  test.setTimeout(280_000);
  reset();
  const t0 = Date.now();
  const r = deploy();
  const took = Math.round((Date.now() - t0) / 1000);
  mkdirSync(join(todo, "e2e/.run"), { recursive: true });
  writeFileSync(join(todo, "e2e/.run/deploy-whole-run.txt"), r.all + `\n--- took ${took} s; fly was called with:\n` + calls().join("\n") + "\n");
  expect(r.status, r.all).toBe(0);
  for (let i = 1; i <= 7; i++) expect(r.out).toContain(`[${i}/7]`);
  // what `fly` was called with, in order
  const verbs = calls().map((c) => c.split(" ").slice(0, 2).join(" "));
  const order = ["auth whoami", "proxy 127.0.0.1:0", "ssh console", "machine list", "machine stop", "machine update", "machine list", "deploy -c", "machine list"];
  let at = 0;
  for (const v of verbs) if (at < order.length && (v === order[at] || (order[at].startsWith("proxy") && v.startsWith("proxy")))) at++;
  expect(at, verbs.join(" | ")).toBe(order.length);
  expect(calls().find((c) => c.startsWith("deploy"))).toBe("deploy -c fly.staging.toml --ha=false --remote-only");
  expect(calls().find((c) => c.startsWith("machine update"))).toBe("machine update m1 -a grace-todo-staging --autostart=false --skip-start --yes");
  expect(calls().find((c) => c.startsWith("proxy"))).toMatch(/^proxy \d+:5432 -a grace-todo-staging-xtdb$/);
  // the store carried and the lists placed
  // the reports in order: the credentials dry, the actors dry, Ordering's two tables dry, the credentials, the actors, Ordering's two tables
  const carried = [...r.out.matchAll(/"carried": (\d+)/g)].map((m) => Number(m[1]));
  expect(carried.length).toBe(8);
  expect(carried[0]).toBeGreaterThan(0);
  expect(carried[1]).toBeGreaterThan(0);
  expect(carried.slice(2, 4)).toEqual([0, 1]);     // task Ordering's entries, list Ordering's: the one old-form entry
  expect(carried[4]).toBe(carried[0]);
  expect(carried[5]).toBe(carried[1]);
  expect(carried.slice(6, 8)).toEqual([0, 1]);
  expect(wouldDo().ordering.tables.map((t: any) => t.carried)).toEqual([0, 0]);
  expect(listEntryRows().every((e) => e.sequence_key && e.list_id == null)).toBe(true);
  // the mixed order: the entry with a sequence key kept its place, the old one went after it
  expect(listEntryRows().filter((e) => e.sequence_key === "old-sequence").map((e) => [e.item_id, Number(e.place)]).sort((a, b) => a[1] - b[1]))
    .toEqual([["new-item", 1], ["old-item", 2]]);
  expect(wouldDo().credentials.carried).toBe(0);
  expect(wouldDo().actorTypes.carried).toBe(0);
  expect(r.out).toMatch(/"placed": \[\s*\{/);
  expect(wouldDo().lists.placed).toEqual([]);
  // the copies: a folder of the script's own outside every repository, readable by its owner alone
  const dir = join(s.home, "grace-todo-copies");
  const [made] = readdirSync(dir);
  expect(made).toMatch(/^grace-todo-staging-\d{8}T\d{6}Z$/);
  expect(statSync(join(dir, made)).mode & 0o077).toBe(0);
  const files = readdirSync(join(dir, made)).sort();
  expect(files).toEqual(["actor-types-dry-run.json", "actor-types.json", "credentials-dry-run.json", "credentials.json", "lists-dry-run.json", "lists.json",
                         "ordering-dry-run.json", "ordering.json"]);
  for (const f of files) expect(statSync(join(dir, made, f)).mode & 0o077).toBe(0);
  expect(r.out).toContain(join(dir, made));
  // no key, token or secret is read, printed or passed on a command line
  expect(r.all + calls().join("\n")).not.toContain(canary);
  expect(readFileSync(join(s.app, "deploy.sh"), "utf8")).not.toMatch(/FLY_API_TOKEN|FLY_ACCESS_TOKEN|SMTP_PASS|--access-token|-t "\$/);
  // the proxy is closed on the way out
  expect(alive(Number(readFileSync(join(s.fly, "proxy.pid"), "utf8")))).toBe(false);
  // the build deployed (today's, started on the carried store) shows the person's list and both tasks
  await page.context().clearCookies();
  const url = `http://localhost:${s.appPort}`;
  await page.goto(`${url}/signin`);
  await page.getByRole("textbox", { name: "Email" }).fill(mine);
  await page.getByRole("textbox", { name: "Password" }).fill(password);
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page.getByRole("region", { name: /^List [A-Z]/ })).toHaveCount(1);
  for (const t of ["Milk", "Eggs"]) await expect(page.getByRole("checkbox", { name: `Complete: ${t}` })).toBeVisible();
  stopApp();
  // a second run: every report says nothing to carry or place, and the deploy goes on
  reset();
  const again = deploy();
  expect(again.status, again.all).toBe(0);
  expect([...again.out.matchAll(/"carried": (\d+)/g)].map((m) => Number(m[1]))).toEqual([0, 0, 0, 0, 0, 0, 0, 0]);
  expect(again.out).toMatch(/"placed": \[\]/);
  expect(readdirSync(dir).length).toBe(2);
  stopApp();
});

test("a deploy that fails leaves the machines stopped and the store carried, says so, and the old build cannot sign in on it", async ({ page }) => {
  test.setTimeout(280_000);
  // a person the old build makes after the carry has an old-form credential again, which the next run carries
  const old = await startApp({ cmd: ["bash", "e2e/old-build.sh", commit], name: "old-fill2", port: nextPort() });
  try { mine2 = await signUp(page, old, "pam"); } finally { await old.stop(); }
  expect(wouldDo().credentials.carried).toBeGreaterThan(0);
  reset();
  const r = deploy({ FLY_STAND_DEPLOY_FAIL: "1" });
  writeFileSync(join(todo, "e2e/.run/deploy-failed-run.txt"), r.all);
  expect(r.status).not.toBe(0);
  expect(r.err).toMatch(/fly deploy failed, so grace-todo-staging is not the new build/);
  expect(r.err).toMatch(/carried the credentials/);
  expect(r.err).toMatch(/carried the actor types/);
  expect(r.err).toMatch(/cannot sign in on the old build/);
  expect(r.err).toContain("fly machine update m1 -a grace-todo-staging --autostart=true --yes");
  expect(r.err).toMatch(/bash deploy\.sh staging again/);
  expect(machines()).toEqual([{ id: "m1", state: "stopped", config: { services: [{ autostart: false }] } }]);
  expect(alive(Number(readFileSync(join(s.fly, "proxy.pid"), "utf8")))).toBe(false);
  expect(wouldDo().credentials.carried).toBe(0);
  expect(wouldDo().actorTypes.carried).toBe(0);
  // what the script says of the old build is tested here: it starts on the carried store, and a person cannot sign in
  const old3 = await startApp({ cmd: ["bash", "e2e/old-build.sh", commit], name: "old-after", port: nextPort() });
  try {
    await page.context().clearCookies();
    await page.goto(`${old3.url}/signin`);
    await page.getByRole("textbox", { name: "Email" }).fill(mine2);
    await page.getByRole("textbox", { name: "Password" }).fill(password);
    await page.getByRole("button", { name: "Sign in" }).click();
    await expect(page.getByRole("button", { name: "New list" })).not.toBeVisible({ timeout: 8000 });
    await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
  } finally { await old3.stop(); }
});
