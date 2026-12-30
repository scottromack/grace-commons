// The stories' own `test`: `app` is the build under test, started once for the run on the XTDB it holds, or the address
// E2E_URL names (staging); `people` makes each story an email of its own, since the XTDB keeps every person a story signs up.
import { test as base, expect } from "@playwright/test";
import { external, startApp, type Running } from "./app";

export const password = "a long enough pass phrase";
let n = 0;
export const email = (who: string) => `${who}.${Date.now().toString(36)}${++n}@example.com`;

export const test = base.extend<{}, { app: Running }>({
  app: [async ({}, use) => {
    if (external) {
      await use({ url: external.replace(/\/$/, ""), log: () => "", stop: async () => {} });
      return;
    }
    const app = await startApp({ standIn: "./e2e/stand-in.ts", name: "today" });
    await use(app);
    await app.stop();
  }, { scope: "worker" }],
});
export { expect };
