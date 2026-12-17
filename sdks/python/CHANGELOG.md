# Changelog — `octogen-ai-sdk`

## 0.23.0 — 2026-12-17

- `find_products_by_image` finds listings from a photo with an optional brand.
- Search supports `in_stock_only=True`. Product enrichment exposes `all_colors`.
- `count_product_facets` accepts `color`, `styles` and `tags` alongside
  `color_family` and `category_path.depth_0` in a single request.
  Use `FacetName.STYLES` and `FacetName.TAGS` to filter by exact phrases.

## 0.22.0 — 2026-12-12

- `lookup_product`, `lookup_product_markdown` and `parse_product_alias` wait
  190 seconds by default (`DEFAULT_LOOKUP_TIMEOUT`), because a lookup that
  resolves a product on demand can take up to 180 seconds. Every other
  operation still waits 30 seconds. A `timeout` passed to `OctogenClient(...)`,
  or an injected `http_client`, applies to every operation, lookup included; a
  per-call `timeout` always wins.

## 0.21.0 — 2026-12-08

- `list_taxonomy_categories()` takes `q`: words that name a category, such as
  `"couch"` or `"chelsea boots"`, return the categories they name, best match
  first. With `parent`, only its descendants are searched. No match is an
  empty page, not an error.
- `list_taxonomy_colors()` lists every value the `color_family` and `color`
  search facets accept (`GET /v1/taxonomy/colors`). New models:
  `TaxonomyColors`, `TaxonomyColorFamilyFacet`, `TaxonomyColorFacet`,
  `TaxonomyColorShade`.
- `search_products()` takes `include=["attributes"]`, which adds each result's
  taxonomy attribute values as `attributes`. Pages carry `total`
  (`ProgrammaticProductSearchTotal`), and results are
  `ProgrammaticProductSearchItem`, with `attributes` and `primary_color`.
- `search_products()` accepts `limit` up to 300, as the API does.
- Product `available_options` is now `ProductAvailableOptions` (the full
  selection, with `ProductOptionLink` per value) instead of a dict of
  `ProductOptionValue` lists. `ProductOptionValue` stays as a legacy model.
- Refresh the generated types from the published Platform v1 contract.

## 0.20.0 — 2026-11-19

- Add typed group relationships, selected and available options, scoped price
  ranges, and variant IDs, options, and image metadata (OCT-4980).
- Update the generated Platform v1 contract to accept opaque group and
  selected-product IDs in addition to legacy UUIDs.

## 0.19.0 — 2026-11-18

- Export 18 product model aliases, including `ProductSummary`, `ProductDetail`,
  and `ProductVariant`. Both old and new model names are supported.
- Refresh the generated types from the published Platform v1 OpenAPI contract.

## 0.18.0 — 2026-11-08

- `list_catalogs()` lists the catalogs your key may search
  (`GET /v1/catalogs`, OCT-4848): filter by `q` or `taxonomy_root`, page with
  `cursor`. Each `catalog` key is accepted in `catalogs` on `search_products`.
  The page's `taxonomy_root_counts` counts catalogs per dominant taxonomy
  category across the whole listing. `iter_catalog_pages()` is an async
  iterator that follows `next_cursor`. New models: `ProgrammaticCatalog`,
  `ProgrammaticCatalogPage`, `ProgrammaticCatalogTaxonomyRoot`,
  `ProgrammaticCatalogTaxonomyRootCount`.
- `count_product_facets()` takes `context_facets` (filters for attribute and
  facet value counts only, such as the category being browsed) and
  `derive_attributes` (count every filterable attribute under the category
  path in `context_facets` instead of naming `attributes`), both also on
  `ProgrammaticFacetCountsRequest` (OCT-4849). Sending `derive_attributes`
  with `attributes` is a `422` on the server and a `ValidationError` here.

## 0.17.0 — 2026-11-05

- **Breaking:** the MCP defaults now point at the StoreRouter Developer MCP
  server. `octogen-bq-autosubscribe` defaults `--mcp-url` to
  `https://mcp.dev.storerouter.ai/mcp/`, and `octogen-mcp-login` defaults
  `--resource` (the OAuth audience) to `https://mcp.dev.storerouter.ai/mcp`.
  The server accepts only that audience, and `mcp.storerouter.ai` and
  `mcp.octogen.ai` are being retired. Refresh tokens minted for the old
  audiences (`https://mcp.octogen.ai`, `https://mcp.storerouter.ai`) are
  rejected: re-run `octogen-mcp-login` to mint a new one before upgrading cron
  jobs, and update any explicit `--mcp-url` or `OCTOGEN_MCP_URL`.

## 0.16.0 — 2026-11-04

- **Breaking:** brand details now returns the lightweight profile, typed articles and
  navigation facets. Read the approximate snapshot with the separate coverage method.
- Add the complete alphabetical brand directory operation.
- Brand browsing exposes server `nextOffset` and supports offset 11976 inclusive.
  Follow that offset through empty projected pages; totals count source rows.


## 0.15.0 — 2026-11-03

- Add the canonical `q`, `facets`, `exclude_facets`, `similar_to_brands`,
  `understand`, and `limit` request fields, including reference/filter-only modes.
  No public quality controls or ranking changes. Package release requires the
  canonical server and live-contract parity.
- **Breaking:** replace `search_brands_from_text` with `search_brands`; no legacy wrapper.

## 0.14.0 — 2026-11-02

- `BrandCoverageResponse` declares `target_audience`, the brand's recorded audience
  or fit category from `GET /v1/brands/{brand}` (OCT-4729). It remains optional
  and nullable, accepts future category strings, and preserves older responses
  that omit the field. The existing profile and coverage fields are unchanged.
- Refresh the generated models from the deployed public contract. `Facet` and
  `SearchFacet` now reject unknown properties instead of silently discarding them,
  matching server validation; documented `brand_name` relaxation is retained.

## 0.13.0 — 2026-10-29

- `MerchantProductView` declares the product-detail fields Platform added in
  octogen#14347: `availability` (the schema.org term the product's own offer
  states, e.g. `"PreOrder"`), `item_condition`, `offer_sku`, `language_code`
  and `additional_attributes` (merchant name/value pairs, as
  `AdditionalAttributeView`).
- `MerchantVariantView` gains `current_price`, `original_price` and
  `currency` from the variant's own offer, `availability` and `offer_sku`.
- `ReviewView` gains `rating_count` and `rating_type`; `VideoView` gains
  `content_url` and `embed_url`. `BreadcrumbView.url` now also carries the
  item's schema.org `@id`.

## 0.12.0 — 2026-10-29

- Add `retrieve_product(uuid)` for `GET /v1/products/retrieve/{uuid}` and
  `retrieve_products(uuids)` for `POST /v1/products/retrieve` (1-50 ids),
  returning `ProductRetrieveResult` and `ProductRetrieveBatchResponse`
  (octogen#14321). Retrieve reads back products by an id you already hold:
  index-only, unbilled, older ids resolve to the current one (`uuid`), and a
  product no longer offered is returned with `is_active=False` and
  `last_deactivated_at`.

## 0.11.1 — 2026-10-28

- `ProgrammaticProductSearchRequest(facets=...)` accepts plain `Facet`
  instances again, as every release before 0.11.0 did; each becomes a
  `SearchFacet` that sends exactly what it did. 0.11.0 rejected them with a
  `model_type` validation error.

## 0.11.0 — 2026-10-28

- Search `facets` take `SearchFacet`, a `Facet` with `relaxable`. A facet sent
  with `relaxable=True` may be dropped by `relax`; it still replaces an
  understood facet of the same name and is never dropped with `relax=False`.
  Only a name a relaxation stage covers may be marked (the server answers
  `422` otherwise). Plain facets and dicts still work and are sent unchanged.
- `relax` now requires `q`, and either an understood `q` or at least one
  `relaxable` facet, so `understand=False` with `relax=True` is valid when a
  facet is relaxable (octogen#14239). The client-side check mirrors that.
- `ProgrammaticProductSearchEffectiveFacet` declares `relaxable`, present as
  `True` on a caller facet marked relaxable, in `facets` and in
  `relaxation.dropped_facets`.
- `search_brands_from_text` takes `understand` (octogen#14245): `False`
  matches `text` as written with no query understanding and no generated
  facets, filtering only by the facets you send; reference brands still
  apply. Omitted unless set; the server defaults it to `True`.
- Add `search_similar_stores(stores, limit=...)` for `POST /v1/stores/similar`,
  returning `StoreSearchResponse`.
- `search_products` accepts `stores` (1-20 domains), searching every catalog
  serving each; send it or `catalogs`, not both.
- Add `search_stores(text, limit=...)` for `POST /v1/stores/search`, returning
  `StoreSearchResponse` (`StoreSearchResult` per store).
- **Breaking:** `get_domain` is now `get_store` (`GET /v1/stores/{domain}`),
  returning `StoreCoverageResponse`; `DomainCoverageResponse` and
  `DomainCatalogCoverage` are now `StoreCoverageResponse` and
  `StoreCatalogCoverage`.
- **Breaking:** `get_brand_details` returns `BrandCoverageResponse` (was
  `BrandDetailsView`): brand metadata plus a snapshot of the brand's products
  across catalogs and `catalogs`, each a `BrandCatalog` with `hosts` for
  `get_store`.

Brand discovery, for the six `/v1/brands` operations the API now publishes.

- Add `search_brand_prefix(prefix)` (`GET /v1/brands/prefix`), returning
  canonical brand names as a `list[str]`.
- Add `search_brands_from_text(text, reference_brands=..., facets=...)`
  (`POST /v1/brands/search`) and `search_similar_brands(brands, facets=...,
  exclusion_facets=...)` (`POST /v1/brands/similar`), both returning a
  `SimilarBrandsResponse`. Facets are `BrandFacet`s or `{"name", "values"}`
  dicts.
- Add `get_brand_details(brand)` (`GET /v1/brands/{brand}`),
  `browse_brand_products(brand, limit=..., offset=...)`
  (`GET /v1/brands/{brand}/products`) and
  `get_brand_top_categories(brand, min_level=..., limit=...)`
  (`GET /v1/brands/{brand}/top-categories`). `brand` is a slug or a
  case-insensitive name; an unknown brand raises `OctogenNotFoundError` with
  `detail == "brand_not_found"`.
- A blank `prefix`, `text` or `brand`, or an empty `brands` or
  `reference_brands` list, raises `ValueError` before any request.
- Adds the `BrandDetailsView`, `BrandFacet`, `BrandProductsPage`,
  `BrandTopCategoriesPage`, `BrandTopCategoryView`, `SimilarBrandView` and
  `SimilarBrandsResponse` models, re-exported from the contract mirror.

## 0.10.0 — 2026-10-20

- Add typed per-call `RequestContext` on every API operation, with stable
  application defaults, explicit override/clear semantics and isolated request
  headers. IDs, original user agent and visitor metadata are per call only.
- Validate the API's strict fields, vocabularies, Unicode character limits and
  4,096-byte ASCII-safe compact JSON budget without exposing input in errors.
- Refresh the deployed OpenAPI snapshot and generated mirrors for the context
  header. Resolve shared header parameters in codegen without adding CLI inputs.
- Preserve routes, bodies, transport/authentication, timeouts and retry policy.
  Shared synthetic contract fixtures and concurrent transport tests cover parity.
- Publication is a separate OCT-4518 step after merge; this change does not
  publish a package or activate context collection.

## 0.9.0 — 2026-10-20

**Breaking:** the covered-domain list is gone. The API no longer serves
`GET /v1/domains` (octogen#13525), so `list_domains` and
`fetch_domain_coverage` fail against it on every version that has them.

- Remove `list_domains`, `fetch_domain_coverage`, `DomainCoverage`,
  `coverage_hosts`, `DomainEntry`, `ListDomainsResponse` and
  `ListDomainsResult`. Call `lookup_product` directly instead of checking the
  host first, and use `get_me` to check credentials. A lookup miss does not
  mean the merchant is uncovered.
- `is_host_covered` and `normalize_host` stay, for host sets you supply
  yourself.
- Regenerate the contract mirror without the `listDomains` operation and its
  schemas.
- Add `get_domain(url_or_host)` for `GET /v1/domains/{host}`: one covered
  store's coverage snapshot (catalogs, product counts, populated facets, price
  histogram). It normalizes a URL to its host first, and an uncovered host
  raises `OctogenNotFoundError` with `detail == "domain_not_covered"`. It asks
  about one host; nothing lists hosts. Adds the `DomainCoverageResponse`,
  `DomainCatalogCoverage`, `DomainField`, `DomainFieldValue`,
  `PriceDistribution` and `PriceBucket` models.

More-like-this takes several source products at once.

- `more_like_this_products` takes `sources`, 1-20 distinct indexed product
  UUIDs treated as one set, for example a collection. Pass exactly one of
  `source_url`, `source_uuid` and `sources`. Results exclude every source; a
  facet is generated only when every source has it; and `price_preference`
  compares with the sources' median price.
- `ProgrammaticMoreLikeThisRequest` declares `sources`, and `source` is now
  optional. Both or neither, an empty or over-long list, an empty UUID or a
  UUID sent twice raises `ValidationError` before any request.
- `ProgrammaticMoreLikeThisResponse.sources` carries the resolved sources in
  request order when the request sent `sources`. `source` is then `None`, so
  it is now typed `ProgrammaticMoreLikeThisSourceResponse | None`.
- Regenerate the contract mirror for `sources`.
- `more_like_this_products` and `ProgrammaticMoreLikeThisRequest` take
  `omit_generated_facets` (generated facets to drop by name; unknown names are
  ignored and no `q` is needed) and `retrieval_embedding_columns` /
  `ranking_embedding_columns` (one or more `EmbeddingColumn`s). Before this the
  request model refused all three, so they could not be sent at all.
- `ProgrammaticMoreLikeThisResponse` declares `request_id` (`requestId`),
  `resolution` and `source_image` (`sourceImage`, the new
  `ProgrammaticMoreLikeThisSourceImageResponse`) instead of leaving them as
  extras. The more-like-this request and response models now declare every
  top-level contract property, and a test keeps it that way.

## 0.8.0 — 2026-10-19

More-like-this takes the same caller controls as search. **Breaking:** the
`include_facets` keyword is gone. The API now refuses `include_facets` with a
`422` that names `facets`, so 0.7.0 and older break on any call that passes it.
Upgrade before that API change deploys.

- `more_like_this_products` takes `facets` in place of `include_facets`. A facet
  you send replaces the generated facet of the same name and is never relaxed.
  `ProgrammaticMoreLikeThisRequest` declares `facets` and forbids
  `include_facets`.
- `more_like_this_products` takes `relax`. It is omitted unless set, and the
  server defaults it to `True`: a short page 1 is retried with Platform's own
  generated facets dropped, never the facets or bounds you sent. For a URL or
  UUID source, page 1 is short when it has fewer than `min(5, limit)` results
  and no `next_cursor`. An image source relaxes only an empty page. Search
  keeps its default of `False`. The rule is the same on both routes: what you
  send is never dropped, but the server may drop its own inferences.
- `more_like_this_products` takes `price_min`/`price_max` and
  `brand_quality_min`/`brand_quality_max`, with search's semantics. A
  minimum above its maximum, or a facet name sent twice in `facets` or
  `exclude_facets`, raises `ValidationError` before any request.
- `ProgrammaticMoreLikeThisEffectiveQuery` (returned with `debug=True`)
  reports `relaxation` in search's shape (`rounds`, `declined_rounds`, `dropped_facets`) and the applied
  `brand_quality_min`/`brand_quality_max`.
- Regenerate the contract mirror for these changes.

## 0.7.0 — 2026-10-19

- Add `list_taxonomy_categories`, `list_taxonomy_attributes` and
  `list_taxonomy_attribute_values` for `GET /v1/taxonomy/...`: categories with
  the `facets` that select them, a category's attributes with their
  `facet_name`, and value handles such as `neckline__halter`, paged with
  `offset`/`limit`.
- Add `count_product_facets` for `POST /v1/products/facet-counts`: counts by
  `categories`, `attributes` and `facet_names` under search's filters, with
  `ProgrammaticFacetCountsRequest` mirroring the server's `422` rules locally.
- Facet arguments (`facets`, `exclude_facets`, `include_facets`) also accept a
  facet a response returned, so a `TaxonomyCategory`'s `facets` go straight
  into `search_products` or `count_product_facets`.
- Regenerate the contract mirror with the four new operations.

## 0.6.0 — 2026-10-18

- **Breaking:** remove customer Voyage methods and types. Voyage is admin-only;
  customer applications must stop calling these retired endpoints.
- Regenerate the public contract mirror without Voyage operations and schemas.
- `search_products` takes `diversity` again, now that the API applies it:
  `diversity=True` spreads page 1 across retailers and drops repeated images.
  `ProgrammaticProductSearchRequest` declares the field. Omitted by default.
- `search_products` takes `fallback_category`, a category path root first
  (1-4 names as the `category_path.depth_N` facets accept them), searched when
  understanding finds no category in `q`. It requires an understood `q`; the
  request model raises `ValidationError` otherwise, or for an empty, blank or
  over-long path. Applied levels appear in `effective_query` as `generated`.
- `ProgrammaticProductSearchPage.effective_query` is present on every
  response, not only with `debug=True`. It stays optional so a page from an
  older server still parses. `debug` is now reserved for diagnostic detail.
- `MerchantProductListItem` declares the search and more-like-this card
  fields: `currency`, `in_stock`, `colors`, `sizes`, `gender`, `category_path`
  and `catalog_display_name` (wire names `inStock`, `categoryPath`,
  `catalogDisplayName`). Each is `None` when absent; `gender` is a plain `str`
  so a new value never fails parsing.
- Search cursors now carry page 1's query understanding, so they are longer
  (about 1-3 KB). They stay opaque; pass `next_cursor` back unchanged with the
  same `q`.
- Regenerate the contract mirror for these changes.
- Every operation with a request body also takes `request=`, a prebuilt request
  model (`ProgrammaticProductSearchRequest`, `ProgrammaticProductLookupRequest`,
  `ProgrammaticMoreLikeThisRequest`, `ProgrammaticResolveFromHtmlRequest`,
  `CoverageUrlListCreateRequest`, `CoverageUrlsRequest`), sent as
  `model_dump(mode="json", by_alias=True, exclude_none=True)`. A subclass's
  extra fields are sent, so a caller can send a field the API accepts before
  the SDK declares it. `request=` with any keyword argument is a `TypeError`.
  To allow this, keywords that had a non-`None` default (`limit`,
  `resolution_mode`, `on_demand_cache_policy`, `price_preference`, `debug` on
  `more_like_this_products`) now default to `None`, meaning the same value as
  before; `lookup_product`'s `url` and the coverage methods' `name`, `html` and
  `urls` are optional when `request=` is passed.
- Every operation takes `timeout` (seconds or an `httpx.Timeout`) for that call
  only. It applies to an injected `http_client` too; omitted, the client's own
  timeout stands.
- Typed errors, all subclasses of the existing ones:
  `OctogenRateLimitError` (`429`), `OctogenInsufficientCreditError` (`402`),
  `OctogenServerError` (`5xx`), and `OctogenTimeoutError`
  (an `OctogenConnectionError`) for `httpx` timeouts. A `504` raises
  `OctogenGatewayTimeoutError`, both an `OctogenTimeoutError` and an
  `OctogenServerError`. A refused or reset connection stays a plain
  `OctogenConnectionError`. The SDK still never retries.
- Every `OctogenAPIError` carries `request_id` (from `x-request-id`) and
  `retry_after` (whole seconds from `Retry-After`, delta-seconds or HTTP-date;
  `None` when absent), so callers need not read `.response`.
- Response models are forward compatible. Enums are open (`Literal[...] | str`),
  so a value the server adds later parses instead of failing the response:
  `MerchantProductUrlLookupResponse.source` and `cache_status`,
  `ProductResolutionMetadata.completeness` and `method`, `CoverageUrlList.status`,
  the effective facet's `source`, and every enum in the generated response
  mirror. The generated response models (`ProgrammaticProductSearchEffective*`,
  `ProgrammaticProductSearchRelaxation`, `Me*`, `DomainEntry`,
  `ListDomainsResponse`, …) keep unknown fields (`extra="allow"`), matching the
  hand-written ones. Codegen applies both to every schema reachable only from a
  response; request models keep closed enums and `extra="forbid"`. Code that
  matched these fields exhaustively should add a fallback branch.
- `lookup_product_markdown()` returns the product as Markdown
  (`format: "markdown"`, `Accept: text/markdown`) in a
  `ProductMarkdownLookupResult`, with the `x-request-id`,
  `x-octogen-product-uuid`, `x-octogen-catalog`, `x-octogen-matched-via` and
  `x-octogen-normalized-url` headers as fields. It takes the same arguments as
  `lookup_product`, including `request=` and `timeout`.
- `MerchantProductUrlLookupResponse.matched_via` (wire `matchedVia`): which
  index probe resolved the URL. Informational; `None` for on-demand results.

## 0.5.0 — 2026-10-14

`search_products` now exposes the redesigned `/v1` search contract: one control
per intent. **Breaking:** the keywords the API stopped accepting are gone from
the SDK, because every request carrying them now fails with a `422`.

### Added

- `search_products` takes `understand`, `exclude_facets`,
  `omit_generated_facets`, `brand_quality_min`, `brand_quality_max`,
  `similar_to_brands`, `relax`, and `debug`, sent under those wire names.
- `search_products` returns `ProgrammaticProductSearchPage`, a
  `MerchantProductListPage` subclass that adds `request_id` and, with
  `debug=True`, a typed `effective_query`
  (`ProgrammaticProductSearchEffectiveQuery`) — the text, facets (each with
  `source` `"caller"` or `"generated"`), bounds, catalogs, and `relaxation`
  (`rounds`, `dropped_facets`, `declined_rounds`) that actually ran. The
  effective-query models are re-exported from the generated contract mirror.
- `ProgrammaticProductSearchRequest` rejects the contradictions the API
  refuses, raising `pydantic.ValidationError` before any request:
  `understand=False`, `relax=True`, or a non-empty `omit_generated_facets`
  without a `q` (and the latter two with `understand=False`); a facet name
  repeated within `facets` or `exclude_facets`; a name in both `facets` and
  `omit_generated_facets`; more than 50 entries in any of the three; a
  negative price or `price_min > price_max`; brand quality outside 1–6 or
  min > max; and `similar_to_brands` that is empty, longer than 10, or has a
  blank name. The server remains the source of truth for everything else.

### Removed

- `search_products(catalog=...)`, deprecated in 0.4.0. Use `catalogs=[key]`.
- `search_products(text_search_query=...)`, deprecated in 0.4.0, and the
  `TextSearchQuery` model. Send `q` with `understand=False` to match the text
  as written, with your filters in `facets` and `exclude_facets` (formerly
  `exclusion_facets`), and the bounds and brands as top-level `price_min`,
  `price_max`, `brand_quality_min`, `brand_quality_max`, and
  `similar_to_brands`.
- `ProgrammaticProductSearchRequest` drops `catalog` and `text_search_query`;
  it forbids extra fields, so passing either is a `ValidationError`.

Passing a removed keyword to `search_products` is a `TypeError`.

### Migrating from 0.4.0

```python
# 0.4.0
await client.search_products(catalog="macys", q="linen dress")
await client.search_products(
    text_search_query={
        "text": "linen dress",
        "facets": [{"name": "color_family", "values": ["blue"]}],
        "exclusion_facets": [{"name": "brand_name", "values": ["acme"]}],
        "price_max": 200,
    }
)

# 0.5.0
await client.search_products(catalogs=["macys"], q="linen dress")
await client.search_products(
    q="linen dress",
    understand=False,
    facets=[{"name": "color_family", "values": ["blue"]}],
    exclude_facets=[{"name": "brand_name", "values": ["acme"]}],
    price_max=200,
)
```

`text_search_query`'s retrieval tuning (`search_id`, `ranking_text`, embedding
columns, similarity weights, `search_after`, `browse_menu_uuid`,
`compact_mode`) has no replacement on `/v1` search.

## 0.4.0 — 2026-10-14

The `/v1` search API is moving to one control per intent. Narrowing to catalogs
is the `catalogs` allowlist, and the single-valued `catalog` is being retired.
Upgrade before the platform stops accepting `catalog` on search.

### Added

- `search_products(catalogs=[...])`: restrict results to a list of 1–500
  catalog keys, sent verbatim. An empty list, or a blank key, raises
  `ValueError` rather than sending a request, and a bare string raises
  `TypeError`: omit `catalogs` to search every catalog.

### Changed

- `more_like_this_products` takes `catalogs` (1–100 keys) in place of
  `catalog`. The endpoint already refused `catalog` with a `422`, so this is a
  fix rather than a break.
- `ProgrammaticProductSearchRequest` gains `catalogs`;
  `ProgrammaticMoreLikeThisRequest` replaces `catalog` with `catalogs`.

### Deprecated

- `search_products(catalog=...)` — use `catalogs=[key]`. Still sent as
  `catalog` (not rewritten), with a `DeprecationWarning`. Passing both
  `catalog` and `catalogs` raises `ValueError`.
- `search_products(text_search_query=...)` — use `q` with `facets`,
  `price_min`, and `price_max`. Still sent, with a `DeprecationWarning`.

Both deprecated parameters will be removed in a later release, after the
platform stops accepting them.

## 0.3.0 and earlier

No changelog was kept; see the `sdk-py-v*` tags and the git history.
