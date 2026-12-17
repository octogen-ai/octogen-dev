/** Exercise the installed CLI and its actual SDK, without source aliases or API traffic. */
import assert from "node:assert/strict";
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
import type { run as SourceRun } from "../src/run.js";
import type {
  validate as SourceValidate,
  requestSchema as SourceRequestSchema,
} from "../src/contract.js";

const prefix = process.argv[2];
if (prefix === undefined) throw new Error("Pass the scratch installation directory");
const moduleUrl = (file: string): string =>
  pathToFileURL(resolve(prefix, "node_modules/@storerouter/cli/dist", file)).href;
const { run } = (await import(moduleUrl("run.js"))) as { run: typeof SourceRun };
const { validate, requestSchema } = (await import(moduleUrl("contract.js"))) as {
  validate: typeof SourceValidate;
  requestSchema: typeof SourceRequestSchema;
};
const sourceManifest = JSON.parse(
  readFileSync(new URL("../package.json", import.meta.url), "utf8"),
) as { version: string; dependencies: { "@octogen-ai/sdk": string } };
const { CLI_VERSION, CLI_SDK_VERSION } = (await import(moduleUrl("version.js"))) as {
  CLI_VERSION: string;
  CLI_SDK_VERSION: string;
};
assert.equal(CLI_VERSION, sourceManifest.version);
assert.equal(CLI_SDK_VERSION, sourceManifest.dependencies["@octogen-ai/sdk"]);
const installedDist = resolve(prefix, "node_modules/@storerouter/cli/dist");
assert.ok(existsSync(resolve(installedDist, "contract.js")));
assert.ok(
  !readdirSync(installedDist, { recursive: true }).some((file) =>
    String(file).toLowerCase().includes("voyage"),
  ),
  "retired Voyage files must not ship",
);
assert.throws(() => {
  validate(requestSchema("searchProducts"), { price_min: -1 }, "searchProducts");
}, /searchProducts.price_min must be at least 0/);
const key =
  "octo_live_3f9c1a2b4d5e6f708192a3b4c5d6e7f8_sZ9wQ1x-Yv3TbN7mK2pRdL4gH6jF8cA0eU5iO1yW3qE";
const cases = [
  {
    operation: "searchBrandsFromText",
    argv: [
      "brands",
      "search",
      "--like",
      "Example",
      "--facet",
      "brand_style_identity=MINIMALIST",
      "--facet",
      "brand_style_identity=CONTEMPORARY",
      "--exclude-facet",
      "brand_name=Other",
    ],
    path: "/brands/search",
    response: { results: [], totalFound: 0 },
    exit: 6,
    body: {
      similar_to_brands: ["Example"],
      facets: [
        { name: "brand_style_identity", values: ["MINIMALIST"] },
        { name: "brand_style_identity", values: ["CONTEMPORARY"] },
      ],
      exclude_facets: [{ name: "brand_name", values: ["Other"] }],
      limit: 24,
    },
  },
  {
    operation: "findProductsByImage",
    argv: ["find-by-image", "--image", "https://example.com/coat.jpg"],
    path: "/products/find-by-image",
    body: { image: { url: "https://example.com/coat.jpg" } },
    response: {
      items: [],
      brandStatus: "not_requested",
      method: "visual-v1",
      requestId: "image",
    },
    exit: 6,
  },
  {
    operation: "searchProducts",
    argv: [
      "search",
      "dress",
      "--in-stock-only",
      "--price-min",
      "2",
      "--price-max",
      "20",
      "--catalog",
      "shop",
      "--facet",
      "color=red",
      "--cursor",
      "next",
    ],
    path: "/products/search",
    body: {
      q: "dress",
      in_stock_only: true,
      limit: 50,
      price_min: 2,
      price_max: 20,
      catalogs: ["shop"],
      facets: [{ name: "color", values: ["red"] }],
      cursor: "next",
    },
    response: { items: [], nextCursor: null },
    exit: 6,
  },
  ...["lookup", "parse"].map((name) => ({
    operation: "lookupProduct",
    argv: [
      name,
      "https://example.com/p",
      "--match-mode",
      "strict",
      "--resolution-mode",
      "index_only",
    ],
    path: "/products/lookup",
    body: {
      url: "https://example.com/p",
      matchMode: "strict",
      resolutionMode: "index_only",
      onDemandCachePolicy: "prefer_cache",
    },
    response: { product: {}, source: "indexed" },
    exit: 0,
  })),
  {
    operation: "moreLikeThisProducts",
    argv: [
      "similar",
      "https://example.com/p",
      "--catalog",
      "one",
      "--catalog",
      "two",
      "--price-preference",
      "higher",
      "--facet",
      "color=red",
      "--exclude-facet",
      "size=small",
    ],
    path: "/products/more-like-this",
    body: {
      source: { url: "https://example.com/p" },
      catalogs: ["one", "two"],
      limit: 12,
      price_preference: "higher",
      debug: false,
      relax: true,
      facets: [{ name: "color", values: ["red"] }],
      exclude_facets: [{ name: "size", values: ["small"] }],
    },
    response: { items: [], source: {} },
    exit: 6,
  },
  {
    operation: "resolveProductFromHtml",
    argv: ["resolve", "--html", "-", "--url", "https://example.com/p"],
    path: "/products/resolve-from-html",
    body: { html: "<html>product</html>", url: "https://example.com/p" },
    response: { product: {}, source: "html" },
    exit: 0,
  },
  {
    // A GET with a path parameter: `body` is the parameter set, read back off
    // the path, since a GET carries no request body.
    operation: "getStore",
    argv: ["stores", "show", "https://www.TheReformation.com/products/x"],
    path: "/stores/thereformation.com",
    body: { domain: "thereformation.com" },
    response: { host: "thereformation.com", catalogs: [] },
    exit: 0,
  },
];
for (const item of cases) {
  const requests: unknown[] = [];
  let stdout = "";
  const exit = await run({
    argv: [...item.argv, "--no-retry"],
    cwd: prefix,
    env: { STOREROUTER_API_KEY: key },
    isTty: false,
    readStdin: () => "<html>product</html>",
    stdout: (value) => {
      stdout += value;
    },
    stderr: () => {
      /* Diagnostics are not part of this stdout assertion. */
    },
    fetch: (input, init) => {
      const pathname = new URL(
        typeof input === "string"
          ? input
          : input instanceof URL
            ? input.href
            : input.url,
      ).pathname;
      assert.equal(pathname, `/v1${item.path}`);
      let body: unknown;
      if (item.operation === "getStore") {
        assert.equal(init?.method, "GET");
        assert.equal(init.body, undefined);
        body = { domain: decodeURIComponent(pathname.split("/").at(-1) ?? "") };
      } else {
        assert.equal(init?.method, "POST");
        assert.equal(typeof init.body, "string");
        body = JSON.parse(init.body as string);
      }
      requests.push(body);
      validate(requestSchema(item.operation), body, item.operation);
      return Promise.resolve(
        new Response(JSON.stringify(item.response), {
          headers: { "content-type": "application/json" },
        }),
      );
    },
  });
  assert.equal(exit, item.exit, stdout);
  assert.deepEqual(requests, [item.body]);
  const envelope = JSON.parse(stdout) as { exitCode: number };
  assert.equal(envelope.exitCode, exit);
}
process.stdout.write(
  `Packed contract conformance passed: ${String(cases.length)} commands, CLI ${CLI_VERSION}, SDK ${CLI_SDK_VERSION}.\n`,
);
