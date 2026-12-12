import { readFileSync } from "node:fs";
import { join, resolve } from "node:path";

import { describe, expect, it } from "vitest";

import {
  type Manifest,
  SOURCE_NAME,
  TARGET_DESCRIPTION,
  TARGET_NAME,
  storerouterManifest,
  storerouterReadme,
} from "../../tools/release/storerouter-sdk.js";

const sdkDir = resolve(import.meta.dirname, "../../sdks/typescript");
const sourceManifest = JSON.parse(
  readFileSync(join(sdkDir, "package.json"), "utf8"),
) as Manifest;
const sourceReadme = readFileSync(join(sdkDir, "README.md"), "utf8");

describe("@storerouter/sdk staging", () => {
  it("renames the manifest and keeps everything else", () => {
    const manifest = storerouterManifest(sourceManifest);
    expect(manifest.name).toBe(TARGET_NAME);
    expect(manifest.description).toBe(TARGET_DESCRIPTION);
    expect({ ...manifest, name: undefined, description: undefined }).toEqual({
      ...sourceManifest,
      name: undefined,
      description: undefined,
    });
  });

  it("refuses a manifest that is not @octogen-ai/sdk", () => {
    expect(() => storerouterManifest({ ...sourceManifest, name: "other" })).toThrow(
      SOURCE_NAME,
    );
  });

  it("renames the current SDK README", () => {
    const readme = storerouterReadme(sourceReadme, sourceManifest.version);
    expect(readme.startsWith("# StoreRouter TypeScript SDK\n")).toBe(true);
    expect(readme).toContain(`npm install ${TARGET_NAME}`);
    expect(readme).toContain(`from "${TARGET_NAME}"`);
    // The only remaining mention of the old name is the note naming the version.
    expect(readme.split(SOURCE_NAME)).toHaveLength(2);
    expect(readme).toContain(`\`${SOURCE_NAME}@${sourceManifest.version}\``);
  });

  it("fails loudly when the README title changes", () => {
    expect(() =>
      storerouterReadme(
        sourceReadme.replace("# Octogen TypeScript SDK", "# SDK"),
        "1.0.0",
      ),
    ).toThrow("tools/release/storerouter-sdk.ts");
  });
});
