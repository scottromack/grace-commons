import { defineConfig, devices } from "@playwright/test";

// Playwright's own test runner, stock, Chromium alone. One worker: the stories share one XTDB the run holds (store/xtdb.sh run),
// and a story that signs up a person leaves the person there. No retry: a story that fails once is red.
export default defineConfig({
  testDir: ".",
  outputDir: ".run/test-results",
  testMatch: "*.spec.ts",
  workers: 1,
  fullyParallel: false,
  retries: 0,
  timeout: 90_000,
  reporter: [["list"]],
  use: { ...devices["Desktop Chrome"], trace: "off", screenshot: "off", video: "off" },
  projects: [{ name: "chromium", use: { browserName: "chromium" } }],
});
