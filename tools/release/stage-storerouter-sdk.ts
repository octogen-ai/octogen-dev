/**
 * Stages `@storerouter/sdk` for publishing.
 *
 * Usage: tsx tools/release/stage-storerouter-sdk.ts <output-dir>
 *
 * Packs the built `@octogen-ai/sdk` workspace (run `npm run build` first),
 * unpacks it into <output-dir>, and renames it there. Publish with
 * `npm publish` from <output-dir>. The files under `dist` are not touched.
 */
import { execFileSync } from "node:child_process";
import {
  existsSync,
  mkdirSync,
  mkdtempSync,
  readdirSync,
  readFileSync,
  rmSync,
  writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";

import {
  type Manifest,
  SOURCE_NAME,
  storerouterManifest,
  storerouterReadme,
} from "./storerouter-sdk.js";

const [outputArg] = process.argv.slice(2);
if (outputArg === undefined) {
  console.error("Usage: tsx tools/release/stage-storerouter-sdk.ts <output-dir>");
  process.exit(2);
}
const output = resolve(outputArg);
const root = resolve(import.meta.dirname, "../..");

if (!existsSync(join(root, "sdks/typescript/dist/index.js"))) {
  console.error("sdks/typescript/dist is missing. Run `npm run build` first.");
  process.exit(1);
}

const packDir = mkdtempSync(join(tmpdir(), "storerouter-sdk-"));
try {
  // Read the tarball name from the empty pack folder, not from `--json`: the
  // shape of that output changed between npm 11 (an array) and npm 12 (an
  // object keyed by package name), and the release job runs npm@latest.
  execFileSync(
    "npm",
    [
      "pack",
      "--workspace",
      SOURCE_NAME,
      "--pack-destination",
      packDir,
      "--loglevel",
      "warn",
    ],
    {
      cwd: root,
      stdio: ["ignore", "ignore", "inherit"],
    },
  );
  const tarballs = readdirSync(packDir).filter((name) => name.endsWith(".tgz"));
  const [tarball] = tarballs;
  if (tarball === undefined || tarballs.length !== 1) {
    throw new Error(
      `Expected one tarball from npm pack, found ${String(tarballs.length)}`,
    );
  }

  rmSync(output, { recursive: true, force: true });
  mkdirSync(output, { recursive: true });
  execFileSync("tar", [
    "-xzf",
    join(packDir, tarball),
    "-C",
    output,
    "--strip-components=1",
  ]);
} finally {
  rmSync(packDir, { recursive: true, force: true });
}

const manifestPath = join(output, "package.json");
const manifest = storerouterManifest(
  JSON.parse(readFileSync(manifestPath, "utf8")) as Manifest,
);
writeFileSync(manifestPath, `${JSON.stringify(manifest, null, 2)}\n`);

const readmePath = join(output, "README.md");
writeFileSync(
  readmePath,
  storerouterReadme(readFileSync(readmePath, "utf8"), manifest.version),
);

console.log(`Staged ${manifest.name}@${manifest.version} in ${output}`);
