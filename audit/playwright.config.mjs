import { defineConfig } from "@playwright/test";

export default defineConfig({
  testDir: "./playwright",
  timeout: 45_000,
  workers: 4,
  reporter: [["list"]],
  use: {
    browserName: "chromium",
    // The local Worker (wrangler dev --local-protocol https) uses a self-signed certificate.
    ignoreHTTPSErrors: true,
  },
});
