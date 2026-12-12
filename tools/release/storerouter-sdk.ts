/**
 * `@storerouter/sdk` is `@octogen-ai/sdk` published under the StoreRouter name.
 *
 * The code, the exports and the version are the same. Only the package name,
 * the description and the README's name and install lines change. These
 * functions make those changes; `stage-storerouter-sdk.ts` applies them to the
 * packed `@octogen-ai/sdk` tarball before `npm publish`.
 */

export const SOURCE_NAME = "@octogen-ai/sdk";
export const TARGET_NAME = "@storerouter/sdk";
export const TARGET_DESCRIPTION =
  "Async TypeScript SDK for the StoreRouter commerce API";

const SOURCE_TITLE = "# Octogen TypeScript SDK\n";
const TARGET_TITLE = "# StoreRouter TypeScript SDK\n";
const SOURCE_TAGLINE = "Async TypeScript SDK for the Octogen AI commerce API.\n";

export interface Manifest {
  name: string;
  version: string;
  description?: string;
  [key: string]: unknown;
}

/** The `@octogen-ai/sdk` manifest with the StoreRouter name and description. */
export function storerouterManifest(source: Manifest): Manifest {
  if (source.name !== SOURCE_NAME) {
    throw new Error(`Expected ${SOURCE_NAME}, got ${source.name}`);
  }
  return { ...source, name: TARGET_NAME, description: TARGET_DESCRIPTION };
}

/**
 * The `@octogen-ai/sdk` README with the StoreRouter title and tagline, a note
 * saying which `@octogen-ai/sdk` version it matches, and every package name
 * switched to `@storerouter/sdk`.
 */
export function storerouterReadme(source: string, version: string): string {
  return replaceOnce(
    replaceOnce(
      source.replaceAll(SOURCE_NAME, TARGET_NAME),
      SOURCE_TITLE,
      TARGET_TITLE,
    ),
    SOURCE_TAGLINE,
    `${TARGET_DESCRIPTION}.\n\n` +
      `This package is \`${SOURCE_NAME}@${version}\` under the StoreRouter name: ` +
      "the same code, API and exports, including `OctogenClient`. To migrate, " +
      `change the package dependency and import specifier to \`${TARGET_NAME}\`.\n`,
  );
}

/** Replaces exactly one occurrence, so a reworded README fails loudly. */
function replaceOnce(text: string, from: string, to: string): string {
  const parts = text.split(from);
  if (parts.length !== 2) {
    throw new Error(
      `Expected exactly one ${JSON.stringify(from)} in the SDK README. ` +
        "Update tools/release/storerouter-sdk.ts to match the README.",
    );
  }
  return parts.join(to);
}
