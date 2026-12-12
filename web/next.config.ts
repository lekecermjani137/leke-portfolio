import path from "node:path";
import type { NextConfig } from "next";

// Fully static build (out/) served by Cloudflare Workers static assets.
// trailingSlash keeps the existing leke.dev URLs (/blog/, /services/...) unchanged.
const nextConfig: NextConfig = {
  output: "export",
  trailingSlash: true,
  images: { unoptimized: true },
  turbopack: { root: path.join(__dirname) },
  experimental: { inlineCss: true, globalNotFound: true },
};

export default nextConfig;
