// ai-built: a page driven in headless Chrome over the DevTools protocol, for the list page's browser tests
// (screen.sdd): the screen's app served on node, Chrome started with no profile of its own, and the few commands the
// tests need (evaluate, keys, typed text, the mouse, script off, colour scheme and hover, a screenshot). Nothing is installed: Chrome is
// the one on the machine (CHROME names another), and a test with no Chrome is skipped, saying so.
import { spawn, type ChildProcess } from "node:child_process";
import { createServer, type Server } from "node:http";
import { existsSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

export const CHROME = process.env.CHROME ?? "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";
export const hasChrome = existsSync(CHROME);
const here = (f: string) => fileURLToPath(new URL(f, import.meta.url));

/** The app on node's http server, with the page's static files, each POST held while `hold` is set. */
export async function serve(app: { fetch: (r: Request) => Response | Promise<Response> }, files: Record<string, [string, string]>) {
  const gate = { hold: false, waiting: [] as (() => void)[], release() { this.hold = false; this.waiting.splice(0).forEach((f) => f()); } };
  const server: Server = createServer(async (req, res) => {
    const chunks: Buffer[] = [];
    for await (const c of req) chunks.push(c as Buffer);
    if (req.method === "POST" && gate.hold) await new Promise<void>((r) => gate.waiting.push(r));
    const f = files[req.url ?? ""];
    if (f) { res.writeHead(200, { "content-type": f[1] }); res.end(readFileSync(here(f[0]))); return; }
    const r = await app.fetch(new Request(`http://localhost${req.url}`, {
      method: req.method, headers: req.headers as any, body: req.method === "GET" ? undefined : Buffer.concat(chunks) }));
    res.writeHead(r.status, Object.fromEntries(r.headers));
    res.end(Buffer.from(await r.arrayBuffer()));
  });
  await new Promise<void>((r) => server.listen(0, "127.0.0.1", r));
  return { url: `http://127.0.0.1:${(server.address() as any).port}`, gate, close: () => new Promise((r) => server.close(r)) };
}

export class Browser {
  private ws!: WebSocket; private n = 0; private wait = new Map<number, (m: any) => void>();
  private events: ((m: any) => void)[] = []; private session = ""; private proc!: ChildProcess; private dir = "";

  static async start(): Promise<Browser> {
    const b = new Browser();
    b.dir = mkdtempSync(join(tmpdir(), "screen-chrome-"));
    b.proc = spawn(CHROME, ["--headless=new", "--remote-debugging-port=0", `--user-data-dir=${b.dir}`, "--no-first-run",
      "--no-default-browser-check", "--window-size=480,800", "about:blank"], { stdio: ["ignore", "ignore", "pipe"] });
    const wsUrl = await new Promise<string>((ok, no) => {
      let err = "";
      b.proc.stderr!.on("data", (d) => { err += d; const m = /DevTools listening on (ws:\S+)/.exec(err); if (m) ok(m[1]); });
      b.proc.on("exit", () => no(new Error("Chrome exited: " + err.slice(0, 300))));
    });
    b.ws = new WebSocket(wsUrl);
    await new Promise((r) => b.ws.addEventListener("open", r, { once: true }));
    b.ws.addEventListener("message", (e) => {
      const m = JSON.parse(String(e.data));
      if (m.id && b.wait.has(m.id)) { b.wait.get(m.id)!(m); b.wait.delete(m.id); } else b.events.forEach((f) => f(m));
    });
    const { targetId } = await b.send("Target.createTarget", { url: "about:blank" }, false);
    b.session = (await b.send("Target.attachToTarget", { targetId, flatten: true }, false)).sessionId;
    await b.send("Page.enable"); await b.send("Runtime.enable");
    return b;
  }

  send(method: string, params: object = {}, inSession = true): Promise<any> {
    const id = ++this.n;
    this.ws.send(JSON.stringify({ id, method, params, ...(inSession ? { sessionId: this.session } : {}) }));
    return new Promise((ok, no) => this.wait.set(id, (m) => (m.error ? no(new Error(`${method}: ${m.error.message}`)) : ok(m.result))));
  }

  private once(method: string): Promise<any> {
    return new Promise((ok) => { const f = (m: any) => { if (m.method === method) { this.events.splice(this.events.indexOf(f), 1); ok(m); } }; this.events.push(f); });
  }

  /** Go to an address, or wait for the load a submitted form makes, and return when the page has loaded. */
  async go(url?: string) {
    const loaded = this.once("Page.loadEventFired");
    if (url) await this.send("Page.navigate", { url });
    await loaded;
  }
  async loadOf(act: () => Promise<unknown>) { const loaded = this.once("Page.loadEventFired"); await act(); await loaded; }

  async eval<T = any>(expression: string): Promise<T> {
    const r = await this.send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) throw new Error(`in the page: ${r.exceptionDetails.exception?.description ?? r.exceptionDetails.text}`);
    return r.result.value;
  }
  /** Wait until an expression in the page is true (a reply swapped in, a dialog open), up to two seconds. */
  async until(expression: string, ms = 2000) {
    const end = Date.now() + ms;
    while (Date.now() < end) { if (await this.eval(`!!(${expression})`)) return; await new Promise((r) => setTimeout(r, 25)); }
    throw new Error(`never true: ${expression}`);
  }

  async key(key: "Tab" | "Enter" | " " | "Escape", shift = false) {
    const code = { Tab: 9, Enter: 13, " ": 32, Escape: 27 }[key];
    const base = { key, code: key === " " ? "Space" : key, windowsVirtualKeyCode: code, modifiers: shift ? 8 : 0 };
    await this.send("Input.dispatchKeyEvent", { type: "keyDown", ...base, ...(key === "Enter" ? { text: "\r" } : key === " " ? { text: " " } : {}) });
    await this.send("Input.dispatchKeyEvent", { type: "keyUp", ...base });
  }
  async type(text: string) { await this.send("Input.insertText", { text }); }
  async scriptOff(off: boolean) { await this.send("Emulation.setScriptExecutionDisabled", { value: off }); }
  async scheme(dark: boolean) { await this.send("Emulation.setEmulatedMedia", { features: [{ name: "prefers-color-scheme", value: dark ? "dark" : "light" }] }); }
  /** Whether the device hovers: a touch screen's does not. Chrome takes no `hover` media feature to emulate, but its
   *  touch emulation answers `(hover: none)`. */
  async hover(can: boolean) { await this.send("Emulation.setTouchEmulationEnabled", { enabled: !can, ...(can ? {} : { maxTouchPoints: 1 }) }); }
  /** The mouse moved to a point of the page. */
  async mouse(x: number, y: number) { await this.send("Input.dispatchMouseEvent", { type: "mouseMoved", x, y }); }
  /** The window's width and height in CSS pixels, a computer's screen's; none puts back the window Chrome opened with
   *  (480 by 800, a phone's). */
  async size(width?: number, height = 800) {
    if (width === undefined) await this.send("Emulation.clearDeviceMetricsOverride");
    else await this.send("Emulation.setDeviceMetricsOverride", { width, height, deviceScaleFactor: 1, mobile: false });
  }
  async shot(): Promise<Buffer> { return Buffer.from((await this.send("Page.captureScreenshot", { format: "png" })).data, "base64"); }

  async close() {
    try { this.ws.close(); } catch {}
    this.proc.kill();
    await new Promise((r) => this.proc.once("exit", r));
    rmSync(this.dir, { recursive: true, force: true, maxRetries: 5, retryDelay: 100 });
  }
}
