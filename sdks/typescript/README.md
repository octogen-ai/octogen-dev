# Octogen TypeScript SDK

Async TypeScript SDK for the Octogen AI commerce API.

## Brand serving

Use `getBrandDirectory(), getBrandDetails(brand), getBrandCoverage(brand)` for the complete directory, lightweight profile and
separate approximate coverage snapshot. Profiles include typed articles and
Product Search navigation facets, which describe recorded brand-wide assortment.
Brand products stay scoped to the customer's catalogs. Follow the returned
`nextOffset` even when a projected page is empty; offsets end at 11976.

## Install

```bash
npm install @octogen-ai/sdk
```

During local repo development, install dependencies from this package directory:

```bash
npm --prefix sdks/typescript install
```

## Usage

The client reads **`OCTOGEN_PLATFORM_API_KEY`** from the environment by default —
the same variable the Octogen agent-onboarding skill and CLI use. You can also
pass `apiKey` explicitly.

```ts
import { OctogenClient } from "@octogen-ai/sdk";

const client = new OctogenClient({ baseUrl: "https://api.storerouter.ai/v1" });
const results = await client.searchProducts({
  limit: 3,
  q: "paisley jackets",
});

for (const product of results.items) {
  console.log(product.title, product.productUrl);
}
```

`OCTO_API_KEY` is still read as a **deprecated** fallback: it warns once and
will be removed. Set `OCTOGEN_PLATFORM_API_KEY`.

### Product lookup

Look up a product URL directly. A missing product does not prove that its whole
merchant domain is unsupported. Use `getMe` (Python: `get_me`) to check credentials.

### Timeouts

`lookupProduct` and `parseProductAlias` wait 190 seconds by default, because a
lookup that resolves a product on demand can take up to 180 seconds. Every
other method waits 30 seconds.

`timeoutMs` on the client sets the wait for every method, lookup included.
`timeoutMs` on one call wins over both:

```ts
const client = new OctogenClient({ timeoutMs: 60_000 }); // every call: 60 s

await client.lookupProduct(url, { timeoutMs: 10_000 }); // this call: 10 s
await client.searchProducts({ q: "linen dress" }, { timeoutMs: 5_000 });
```

`fetchRaw` takes `timeoutMs` too. It applies no per-path default, so it waits
30 seconds unless you set one.

## API

> The [snapshot provenance](../../tests/fixtures/openapi/platform-v1.provenance.json)
> records the Platform API commit used to generate these models.

Every published `/v1` operation has a method. `tests/contract` fails the build
if that stops being true — see [Contract conformance](../../tests/contract/README.md).

- `getMe()` returns the calling organization, key id and provenance, quotas, and
  rate-limit posture. Read-only and side-effect free: safe on startup and in CI.
- `getStore(urlOrHost)` returns one store's coverage snapshot
  (`GET /v1/stores/{domain}`): every catalog serving the host, with product
  counts, populated facets and a price histogram. A URL is normalized to its
  host first. An uncovered host throws `OctogenNotFoundError` with
  `detail` `domain_not_covered`. There is no list of covered hosts.
- `searchStores({ text, limit })` ranks profiled stores against a
  plain-language description (`POST /v1/stores/search`). It searches the stores
  with published profiles, not every covered store, so results may underfill;
  there is no pagination. `searchSimilarStores({ stores })` ranks the same
  stores by resemblance to one or more stores (`POST /v1/stores/similar`).
- `searchProducts({ stores: [domain] })` searches every catalog serving a store
  domain, as `getStore` resolves it, instead of naming `catalogs`.
- Brand discovery (`/v1/brands`): `searchBrands({ q, similarToBrands, facets, excludeFacets, understand })`
  and `searchSimilarBrands({ brands })` rank brands, `searchBrandPrefix(prefix)`
  completes a canonical name, `getBrandDetails(brand)` and
  `getBrandTopCategories(brand)` describe one, and `browseBrandProducts(brand,
{ limit, offset })` pages its products within your key's catalogs. A brand is
  a slug or case-insensitive name; an unknown one throws `OctogenNotFoundError`
  with `detail` `brand_not_found`.

`searchBrands` also accepts reference-only, inclusion-only, or exclusion-only
requests. Omit `q` for those modes; empty requests fail locally. Without `q`,
understanding is skipped. Explicit filters are never relaxed and filter-only
order is unspecified. Each filter list allows 20 clauses with 1–100 values
each, sent without merging or truncation. `q` is at most 500 characters,
`similarToBrands` accepts 1–20 names of at most 200 characters, and `limit` is
1–100 (server default 24). The convenience fields serialize to `q`, `facets`,
`exclude_facets`, `similar_to_brands`, `understand`, and `limit`.

- `searchProducts(params)` searches every active catalog by default, or only
  the catalogs in `catalogs` (1–500 keys) when it is provided. The query field
  is `q`, understood by default; `understand`, `facets`, `excludeFacets`, the
  price and brand-quality bounds, `relax`, and `debug` refine it (see below).
  Results come back as `items` + `nextCursor`, each item carrying `productUrl`,
  plus `effectiveQuery`, the search that ran.
- `moreLikeThisProducts(params)` finds products similar to a source product URL
  or UUID, or to a set of 1–20 product UUIDs passed as `sources`, optionally
  restricted to `catalogs` (1–100 keys). `facets`,
  `excludeFacets` and the price and brand-quality bounds work as on search.
  `relax` defaults to `true` on the server: a short page 1 is retried with
  Platform's generated facets dropped, never yours, and reported in
  `effectiveQuery.relaxation` with `debug: true`. `facets` replaced `includeFacets` in 0.6.0.
  `omitGeneratedFacets` and the embedding-column lists tune what is generated
  and how candidates are retrieved and ranked.
- `lookupProduct(url, options?)` resolves a product URL from the index or on
  demand. `matchMode`, `resolutionMode`, and `onDemandCachePolicy` are optional;
  the request field is `url`.
- `resolveProductFromHtml(params)` resolves a product from page HTML you already
  have — no index read, no outbound fetch.
- `retrieveProduct(uuid)` reads back a product you already hold an id for (from
  search or lookup), and `retrieveProducts(uuids)` does 1-50 at once, in
  request order. Index-only and unbilled. An older id resolves to the product;
  store the result's `uuid`. A product no longer offered still comes back, with
  `isActive: false` and `lastDeactivatedAt`. A miss is a `404`
  (`OctogenNotFoundError`) from `retrieveProduct` and `status: "not_found"` in
  a batch.
- `listTaxonomyCategories(params?)`, `listTaxonomyAttributes(category, params?)`
  and `listTaxonomyAttributeValues(handle, params?)` discover categories, their
  attributes and the attributes' value handles, paged with `offset`/`limit`.
  `listTaxonomyCategories({ q: "couch" })` finds categories by name instead,
  best match first. A category's `facets` and an attribute's `facetName` plus
  value `handle` go back into `searchProducts` unchanged. `listTaxonomyColors()`
  lists every `color_family` and `color` facet value.
- `countProductFacets(params?)` counts the products `searchProducts` would
  filter to — by `categories`, `attributes` and `facetNames` — under the same
  `q`, facets, bounds and `catalogs`. `contextFacets` (such as the category
  being browsed) narrow attribute and facet value counts but not category
  counts. `deriveAttributes: true` counts every filterable attribute under the
  category path in `contextFacets` instead of naming `attributes`; sending
  both is a `422`, so the SDK throws a `TypeError` before the request.
  Use `facetNames` to count `color_family`, `color`, `category_path.depth_0`,
  `styles` and `tags` together. Keep the spelling and case of returned phrases
  when filtering. Counting `color` switches counts to color variants.
- `listCatalogs(params?)` lists the catalogs your key may search, by display
  name, filtered by `q` or `taxonomyRoot`; each `catalog` key goes in
  `catalogs` on `searchProducts`. The page's `taxonomyRootCounts` counts
  catalogs per dominant taxonomy category across the whole listing.
  `iterCatalogPages(params?)` is an async generator that follows `nextCursor`.

- `createCoverageUrlList(name)`, `listCoverageUrlLists(params?)`,
  `getCoverageUrlList(urlListId)`, and `deleteCoverageUrlList(urlListId)`
  manage coverage URL lists — named sets of product URLs that Octogen
  continuously joins against its crawled index and shares back as a BigQuery
  listing.
- `addCoverageUrlListUrls(urlListId, urls)`,
  `removeCoverageUrlListUrls(urlListId, urls)`,
  `checkCoverageUrlListUrls(urlListId, urls)`, and
  `listCoverageUrlListUrls(urlListId, params?)` mutate and inspect a list's
  membership with per-URL accepted/rejected outcomes.

Requests are authenticated with `Authorization: Bearer <api-key>`.

```ts
const similar = await client.moreLikeThisProducts({
  source: { url: "https://warrenlotas.com/products/black-hoodie" },
  pricePreference: "any",
  limit: 12,
});

for (const product of similar.items) {
  console.log(product.title, product.productUrl);
}
```

```ts
const groups = await client.listCatalogs({ limit: 1 });
console.log(groups.taxonomyRootCounts?.map((root) => [root.name, root.catalogCount]));

for await (const page of client.iterCatalogPages({ q: "allbirds" })) {
  for (const catalog of page.items ?? []) {
    console.log(catalog.catalog, catalog.displayName, catalog.productCount);
  }
}

// A shopper's words to a category filter: Sofas comes first.
const [sofas] = (await client.listTaxonomyCategories({ q: "couch", limit: 1 }))
  .categories;
const velvetSofas = await client.searchProducts({
  q: "velvet",
  facets: sofas?.facets ?? [],
});
console.log(velvetSofas.total?.value);

const clothing = (
  await client.listTaxonomyCategories({ parent: "Apparel & Accessories" })
).categories.find((category) => category.name === "Clothing");
// Every filterable attribute under Clothing, counted within Clothing.
const counts = await client.countProductFacets({
  contextFacets: clothing?.facets ?? [],
  deriveAttributes: true,
});
console.log(counts.attributes.slice(0, 5).map((attribute) => attribute.handle));
```

```ts
const urlList = await client.createCoverageUrlList("q3-campaign");
const result = await client.addCoverageUrlListUrls(urlList.urlListId, [
  "https://warrenlotas.com/products/black-hoodie",
]);

console.log(
  result.urlCount,
  result.rejected.map((r) => r.code),
);
```

### Find products by image

Pass a direct public HTTPS URL or use `b64` for standard base64 without a data URI
prefix. Use one JPEG, PNG or WebP up to 8 MiB and 16 million pixels. The optional
brand narrows matches. If no listings match that brand, the API searches by
image alone. Each successful search costs one More Like This unit, even when
there are no results. An eligible Developer API key is required.

```ts
const page = await client.findProductsByImage({
  image: { url: photoUrl },
  brand: "Reiss",
});
for (const match of page.items)
  console.log(match.product.productUrl, match.visualSimilarity);
```

### Search controls

Use `inStockOnly: true` to require confirmed stock. Products with unknown availability are excluded.

Each `searchProducts` field controls one thing. `q` says what to find and is
understood by default — rewritten for retrieval, with category, colour, brand,
price, and attribute filters derived from it. `facets`, `excludeFacets`, and the
bounds say what to keep; `catalogs` says where to look.

```ts
const page = await client.searchProducts({
  q: "black hoodie",
  catalogs: ["warrenlotas"], // omit to search every catalog your key can access
  facets: [{ name: "color", values: ["black"] }],
  excludeFacets: [{ name: "brand_name", values: ["acme"] }],
  priceMin: 50,
  priceMax: 300,
  brandQualityMin: 4, // 1 (very poor) to 6 (exceptional)
  similarToBrands: ["Warren Lotas"], // ranks, does not filter
  relax: true, // drop understood filters in stages if nothing matches
  debug: true,
});

for (const facet of page.effectiveQuery?.facets ?? []) {
  console.log(facet.name, facet.values, facet.source); // "caller" | "generated"
}
```

- `understand: false` matches `q` as written and filters only by what you send.
- `omitGeneratedFacets: ["fit"]` drops an understood facet that is wrong when
  you have no value of your own for it; to replace one, send a facet of that
  name instead. Use the names `effectiveQuery` reports.
- A facet sent as `{ name: "color_family", values: ["Red"], relaxable: true }`
  may be dropped by `relax`; every other facet you send never is. This is how a
  caller doing its own query understanding gets the server's staged fallback:
  `understand: false`, its guesses as `relaxable` facets, and `relax: true`.
  Only names a relaxation stage covers may be marked (brand profile facets,
  taxonomy attributes, `color`, `color_family`, `category_path.depth_2` and
  deeper).
- `effectiveQuery` reports the search that actually ran on every successful page,
  with or without `debug: true`.

Contradictions the API would refuse — `relax` without a `q` or with
`understand: false` and no `relaxable` facet, `understand: false` without a
`q`, a facet name sent twice, `priceMin` above `priceMax` — throw a `TypeError`
before any request.

**Removed in 0.5.0** (the API now answers them with `422`): `catalog` → use
`catalogs: [key]`; `textSearchQuery` → use `q` with `understand: false` and your
filters in `facets` and `excludeFacets`. See the
[CHANGELOG](./CHANGELOG.md#050--2026-10-14) for the migration.

## Development

```bash
npm --prefix sdks/typescript run lint
npm --prefix sdks/typescript run format
npm --prefix sdks/typescript run typecheck
npm --prefix sdks/typescript run test
npm --prefix sdks/typescript run build
```

Run the complete TypeScript SDK quality suite:

```bash
npm --prefix sdks/typescript run check
```

Run the live example:

```bash
OCTOGEN_PLATFORM_API_KEY=... npm --prefix sdks/typescript run example:search-clothes
```

### Generated versus hand-written

`src/generated/types.ts` is emitted from the published contract by
`npm run codegen` (at the repository root) and committed, so a contract change
arrives as a reviewable diff. Response types come straight from it; request
bodies alias it where the generated shape works as an input and _derive_ from it
where it does not — a contract field with a default is `required` in the
generated type, so `ProgrammaticProductLookupRequestBody` relaxes those three
fields rather than forcing callers to send them.

Everything else — the method layer, the payload builders, the typed error
classes — is hand-written, because that ergonomics is the
reason to install an SDK instead of calling `fetch`.

`src/operations.ts` is the routing table. Its `path` is typed as `keyof paths`
from the generated contract, so naming a route the API does not publish is a
compile error, and `tests/contract` fails when a published operation has no
method here.

## Per-call RequestContext

From **0.8.0**, every typed API method accepts request options as its final
argument, outside the search/body parameters. `lookupProduct` and
`parseProductAlias` include `context` in their existing options argument;
`fetchRaw` includes it in its existing options object. Configure stable application
metadata once and supply visitor context per call. A Website/server example:

```typescript
import { OctogenClient, type RequestContext } from "@octogen-ai/sdk";

const client = new OctogenClient({
  defaultContext: { application: "website", feature: "brand-grid" },
});

// Inherit stable defaults for shared background work without a visitor.
await client.searchProducts({ q: "linen shirt" });
const context: RequestContext = {
  trigger: "page_load",
  session_id: "synthetic-session",
  page_view_id: "synthetic-view",
  user_agent: "Original Browser/1.0",
  visitor: { classification: "likely_human", provider: "website" },
};
await client.searchProducts({ q: "linen shirt" }, { context });
```

An external customer can override and clear defaults with the same API:

```typescript
const storefront = new OctogenClient({
  apiKey: process.env.OCTOGEN_PLATFORM_API_KEY,
  defaultContext: { application: "storefront", feature: "grid" },
});
await storefront.searchProducts(
  { q: "shirt" },
  {
    context: { feature: "search", trigger: "user_search", user_id: "synthetic-user" },
  },
);
// Clear one inherited field; other defaults remain (JSON null is sent).
await storefront.searchProducts({}, { context: { feature: null } });
// Suppress the whole inherited context header for this call.
await storefront.searchProducts({}, { context: null });
// Operations with existing pagination params retain their argument positions.
await storefront.listTaxonomyAttributes("apparel", { limit: 10 }, { context });
```

Omitted/`undefined` context inherits defaults; `{ context: {} }` also inherits
them. Without defaults, omission sends no new header and `{ context: {} }` sends
`{}`. An `undefined` field is omitted; an explicit `null` field clears that
default. Defaults accept only `application`, `feature`, `trigger`. Per-call
fields also include `user_id`, `session_id`, `page_view_id`, `user_agent`, `visitor`;
visitor fields are `classification`, `provider`, `bot_name`. Context uses wire
field names, including underscores, and IDs stay at its root.

The SDK snapshots inputs and builds fresh headers per request. Concurrent calls
never store another visitor's IDs or agents on the client. Injected fetch retries
reuse the logical call's encoded context; the SDK adds no retry policy. When
`fetchRaw` combines typed/default context with a manually supplied context header,
typed context wins regardless of header casing; `context: null` removes it. The
caller's header object is never mutated.

`X-Octogen-Request-Context` is compact ASCII-safe JSON, at most **4,096 serialized
bytes**. Strings allow **256 Unicode code points**, except `user_agent`
(**1,024**), within the same total budget. Emoji count once but their ASCII
surrogate escapes use twelve bytes. Unknown fields, incorrect types/enums,
unpaired surrogates and size violations throw `InvalidRequestContext` (a
`TypeError`) with no input values before fetch. `trigger` accepts `user_search`,
`page_load`, `filter_change`, `pagination`, `autoplay`, `prefetch`, `isr_refresh`,
`background`. Classification accepts `likely_human`, `verified_bot`,
`suspected_bot`, `unknown`. Every field is optional and nullable.

`context.user_agent` reports the original visitor's agent. HTTP `User-Agent`
continues to identify the SDK/transport; neither is synthesized from the other.
Omit original visitor context for shared background/ISR calls with no originating
visitor. Use opaque pseudonymous IDs, never email, names, cookies or tokens.
Application labels and even `verified_bot` remain caller reports, not authenticated
source or bot trust. Context stays outside request bodies and response/product
data. Publication (OCT-4518), consumer adoption and server collection activation
are separate steps; this change only prepares the SDK API.
