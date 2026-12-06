import type { NextConfig } from "next";
import { readFileSync } from "node:fs";
const datasetVersion =
  process.env.UFC_PREVIEW_DATASET_VERSION ??
  JSON.parse(readFileSync("public/data/current.json", "utf8")).datasetVersion;
if (!/^\d{4}-\d{2}-\d{2}-[a-f0-9]{16}$/.test(datasetVersion))
  throw new Error("Invalid dataset pointer.");
const base = `./public/data/v1/${datasetVersion}`;
const registry = JSON.parse(readFileSync(`${base}/divisions.json`, "utf8"));
const rankedIds = new Set<string>(
  registry.divisions
    .filter(
      (d: { publicationState: string }) => d.publicationState === "published",
    )
    .flatMap((d: { entries: { fighterId: string }[] }) =>
      d.entries.map((e) => e.fighterId),
    ),
);
const config: NextConfig = {
  reactStrictMode: true,
  distDir: process.env.UFC_PREVIEW_BUILD_DIR ?? ".next",
  agentRules: false,
  env: { UFC_DATASET_VERSION: datasetVersion },
  outputFileTracingExcludes: {
    "/rankings": [
      `./public/data/v1/!(${datasetVersion})/**`,
      `${base}/media/**`,
      `${base}/bouts/**`,
      `${base}/bout-references/**`,
      `${base}/fighters/!(${Array.from(rankedIds).join("|")}).json`,
    ],
  },
  outputFileTracingIncludes: {
    "/rankings": [
      `./work/runtime/${datasetVersion}.json`,
      ...Array.from(rankedIds, (id) => `${base}/fighters/${id}.json`),
    ],
  },
  async headers() {
    return [
      {
        source: "/(.*)",
        headers: [
          {
            key: "Content-Security-Policy",
            value:
              "frame-ancestors 'self' https://cyrusyin.dev https://www.cyrusyin.dev http://127.0.0.1:5180 http://localhost:5180 http://127.0.0.1:5181 http://localhost:5181; object-src 'none'; base-uri 'none'; form-action 'self'",
          },
          { key: "X-Content-Type-Options", value: "nosniff" },
          {
            key: "Referrer-Policy",
            value: "strict-origin-when-cross-origin",
          },
          {
            key: "Permissions-Policy",
            value: "camera=(), geolocation=(), microphone=()",
          },
          {
            key: "Cross-Origin-Opener-Policy",
            value: "same-origin-allow-popups",
          },
          {
            key: "Cross-Origin-Resource-Policy",
            value: "same-origin",
          },
          {
            key: "Strict-Transport-Security",
            value: "max-age=31536000; includeSubDomains",
          },
        ],
      },
      {
        source: "/fonts/:path*",
        headers: [
          {
            key: "Cache-Control",
            value: "public, max-age=31536000, immutable",
          },
        ],
      },
      {
        source: "/data/v1/:version/:path*",
        headers: [
          {
            key: "Cache-Control",
            value: "public, max-age=31536000, immutable",
          },
        ],
      },
      {
        source: "/data/current.json",
        headers: [{ key: "Cache-Control", value: "no-store" }],
      },
    ];
  },
};
export default config;
