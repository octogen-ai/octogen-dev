import type { RequestContextDefaults, RequestOptions } from "./request-context.js";
import {
  REQUEST_CONTEXT_HEADER,
  contextHeader,
  snapshotDefaults,
} from "./request-context.js";
import {
  InvalidImageRequest,
  MissingAPIKeyError,
  OctogenAPIError,
  OctogenAuthenticationError,
  OctogenConnectionError,
  OctogenForbiddenError,
  OctogenNotFoundError,
  OctogenValidationError,
} from "./errors.js";
import { normalizeHost } from "./hosts.js";
import type { HttpMethod, OperationId } from "./operations.js";
import { OPERATIONS, resolveOperationPath } from "./operations.js";
import type {
  BrandDetailsView,
  BrandDirectoryResponse,
  BrandCoverageResponse,
  BrandProductsPage,
  BrandTextSearchRequest,
  BrandTopCategoriesPage,
  BrowseBrandProductsParams,
  CountProductFacetsParams,
  CoverageContainsResponse,
  CoveragePaginationParams,
  CoverageUrlList,
  CoverageUrlListPage,
  CoverageUrlListUrlsPage,
  CoverageUrlMutationResponse,
  StoreCoverageResponse,
  StoreSearchRequest,
  StoreSearchResponse,
  FindByImageRequest,
  FindByImageResponse,
  GetBrandTopCategoriesParams,
  ListCatalogsParams,
  ListTaxonomyCategoriesParams,
  MeResponse,
  MoreLikeThisProductsParams,
  MoreLikeThisProductsResponse,
  MoreLikeThisSource,
  LookupProductOptions,
  MerchantProductUrlLookupResponse,
  ProgrammaticCatalogPage,
  ProgrammaticFacetCountsRequest,
  ProgrammaticFacetCountsResponse,
  ProgrammaticMoreLikeThisRequest,
  ProgrammaticProductLookupRequestBody,
  ProgrammaticProductSearchPage,
  ProgrammaticProductSearchRequest,
  ProgrammaticResolveFromHtmlRequest,
  ProductRetrieveBatchResponse,
  ProductRetrieveResult,
  ResolveProductFromHtmlParams,
  SearchBrandPrefixParams,
  SearchBrandsParams,
  SearchProductsParams,
  SearchSimilarBrandsParams,
  SearchSimilarStoresParams,
  SearchStoresParams,
  SimilarBrandsRequest,
  SimilarBrandsResponse,
  SimilarStoresRequest,
  Facet,
  TaxonomyAttributePage,
  TaxonomyAttributeValuePage,
  TaxonomyColors,
  TaxonomyCategoryPage,
  TaxonomyPageParams,
} from "./models.js";
import { EmbeddingColumn } from "./models.js";

export const DEFAULT_BASE_URL = "https://api.storerouter.ai/v1";
export const DEFAULT_TIMEOUT_MS = 30_000;
/**
 * How long product lookup and parse wait when neither the call nor the client
 * sets `timeoutMs`: Platform may resolve a product on demand for up to 180 s.
 */
export const DEFAULT_LOOKUP_TIMEOUT_MS = 190_000;
export const SDK_VERSION = "0.18.0";
export const USER_AGENT = `octogen-ai-sdk-typescript/${SDK_VERSION}`;

/**
 * The environment variable every Octogen document, skill, and CLI command
 * names. Prefer it in code and in docs.
 */
export const API_KEY_ENV_VAR = "OCTOGEN_PLATFORM_API_KEY";

/**
 * Read for backwards compatibility only. It never appeared in any Octogen
 * document — early SDK builds read it and nothing else did — so it is a
 * deprecated fallback that warns once and will be dropped.
 */
export const DEPRECATED_API_KEY_ENV_VAR = "OCTO_API_KEY";

export type FetchLike = (input: string, init?: RequestInit) => Promise<Response>;

/**
 * The three routes the keyless metered trial answers without a credential,
 * as `operationId`s. 30 requests per IP per day, complete untruncated
 * payloads; everything else on `/v1` refuses a credential-free request with
 * `401 keyless_trial_endpoint_not_included`.
 *
 * Exported so a caller can ask *before* spending a request whether the call it
 * is about to make is even eligible.
 */
export const KEYLESS_TRIAL_OPERATIONS: readonly OperationId[] = Object.freeze([
  "lookupProduct",
  "searchProducts",
]);

/** Operations that wait {@link DEFAULT_LOOKUP_TIMEOUT_MS} by default. */
const LOOKUP_OPERATIONS: ReadonlySet<OperationId> = new Set<OperationId>([
  "lookupProduct",
  "parseProductAlias",
]);

export interface OctogenClientOptions {
  apiKey?: string;
  baseUrl?: string;
  /**
   * How long every call waits, in milliseconds. Unset, product lookup and
   * parse wait {@link DEFAULT_LOOKUP_TIMEOUT_MS} and every other operation
   * {@link DEFAULT_TIMEOUT_MS}. A call's own `timeoutMs` wins over this.
   */
  timeoutMs?: number;
  fetch?: FetchLike;
  /**
   * Permit a client with no API key, for the keyless metered trial.
   *
   * Off by default: a client built without a key is only useful against
   * {@link KEYLESS_TRIAL_OPERATIONS}, and silently degrading to it would turn
   * a misconfigured deployment into a 30-request-a-day one. With it on and no
   * key resolved, requests carry **no** `Authorization` header at all —
   * sending a placeholder instead earns `401 Invalid API key`, because the
   * trial is entered by presenting nothing rather than by presenting
   * something empty.
   */
  allowKeyless?: boolean;
  defaultContext?: RequestContextDefaults;
}

export class OctogenClient {
  private readonly apiKey: string | undefined;
  private readonly baseUrl: string;
  private readonly fetchFn: FetchLike;
  private readonly timeoutMs: number | undefined;
  private readonly defaultContext: Record<string, unknown> | undefined;

  constructor(options: OctogenClientOptions = {}) {
    const resolvedApiKey = options.apiKey ?? readEnvApiKey();
    if (!resolvedApiKey && options.allowKeyless !== true) {
      throw new MissingAPIKeyError();
    }

    this.defaultContext = snapshotDefaults(options.defaultContext);
    this.apiKey = resolvedApiKey === "" ? undefined : resolvedApiKey;
    this.baseUrl = trimTrailingSlash(options.baseUrl ?? DEFAULT_BASE_URL);
    this.fetchFn = options.fetch ?? globalThis.fetch.bind(globalThis);
    this.timeoutMs = options.timeoutMs;
  }

  /** True when this client sends no credential — the keyless trial. */
  get isKeyless(): boolean {
    return this.apiKey === undefined;
  }

  async lookupProduct(
    url: string,
    options: LookupProductOptions = {},
  ): Promise<MerchantProductUrlLookupResponse> {
    assertNonEmptyString(url, "url");
    const resolutionMode = options.resolutionMode ?? "auto";
    const onDemandCachePolicy = options.onDemandCachePolicy ?? "prefer_cache";
    if (resolutionMode === "index_only" && onDemandCachePolicy !== "prefer_cache") {
      throw new TypeError("onDemandCachePolicy does not apply to index_only");
    }
    const body: ProgrammaticProductLookupRequestBody = {
      url,
      resolutionMode,
      onDemandCachePolicy,
    };
    // Omitted rather than defaulted: the server's own default is `loose`, and
    // sending it explicitly would freeze this SDK to today's default.
    if (options.matchMode !== undefined) {
      body.matchMode = options.matchMode;
    }
    const data = await this.json("lookupProduct", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as MerchantProductUrlLookupResponse;
  }

  /** Exact alias of lookupProduct, using POST /v1/products/parse. */
  async parseProductAlias(
    url: string,
    options: LookupProductOptions = {},
  ): Promise<MerchantProductUrlLookupResponse> {
    assertNonEmptyString(url, "url");
    const resolutionMode = options.resolutionMode ?? "auto";
    const onDemandCachePolicy = options.onDemandCachePolicy ?? "prefer_cache";
    if (resolutionMode === "index_only" && onDemandCachePolicy !== "prefer_cache") {
      throw new TypeError("onDemandCachePolicy does not apply to index_only");
    }
    const body: ProgrammaticProductLookupRequestBody = {
      url,
      resolutionMode,
      onDemandCachePolicy,
    };
    // Omitted rather than defaulted: the server's own default is `loose`, and
    // sending it explicitly would freeze this SDK to today's default.
    if (options.matchMode !== undefined) {
      body.matchMode = options.matchMode;
    }
    const data = await this.json("parseProductAlias", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as MerchantProductUrlLookupResponse;
  }

  /**
   * Read back one product you already hold an id for
   * (`GET /v1/products/retrieve/{uuid}`), such as a `uuid` from search or
   * lookup. Index-only and unbilled: nothing is fetched from the merchant, so
   * a miss is final. An older id for the same product resolves to it, and the
   * result's `uuid` is the current one to store.
   *
   * Unlike lookup, a product that is no longer offered is returned, with
   * `isActive: false` and `lastDeactivatedAt`. An unknown id, a product that
   * left the index, and a product outside your key's catalog access are all
   * a `404` with `detail` `product_not_found` ({@link OctogenNotFoundError}).
   * A malformed id is a `422`.
   */
  async retrieveProduct(
    uuid: string,
    options: RequestOptions = {},
  ): Promise<ProductRetrieveResult> {
    assertNonEmptyString(uuid, "uuid");
    const data = await this.json("retrieveProduct", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { uuid },
    });
    return data as ProductRetrieveResult;
  }

  /**
   * Read back 1–50 products by id in one call (`POST /v1/products/retrieve`).
   * Returns one result per id, in request order, duplicates included: `found`
   * with the product (and its current `uuid`), or `not_found`. Same rules as
   * {@link retrieveProduct}; misses never raise.
   */
  async retrieveProducts(
    uuids: readonly string[],
    options: RequestOptions = {},
  ): Promise<ProductRetrieveBatchResponse> {
    if (uuids.length === 0 || uuids.length > MAX_RETRIEVE_IDS) {
      throw new TypeError(
        `uuids accepts 1 to ${String(MAX_RETRIEVE_IDS)} ids, got ${String(uuids.length)}`,
      );
    }
    for (const uuid of uuids) assertNonEmptyString(uuid, "uuids[]");
    const data = await this.json("retrieveProducts", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body: { uuids: [...uuids] },
    });
    return data as ProductRetrieveBatchResponse;
  }

  /**
   * Resolve a product from page HTML you already have
   * (`POST /v1/products/resolve-from-html`).
   *
   * No index read and no outbound fetch: the answer is derived entirely from
   * the document you submit. Pass `url` whenever you have it.
   */
  async resolveProductFromHtml(
    params: ResolveProductFromHtmlParams,
    options: RequestOptions = {},
  ): Promise<MerchantProductUrlLookupResponse> {
    assertNonEmptyString(params.html, "html");
    const body: ProgrammaticResolveFromHtmlRequest = { html: params.html };
    if (params.url !== undefined) {
      assertNonEmptyString(params.url, "url");
      body.url = params.url;
    }
    const data = await this.json("resolveProductFromHtml", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as MerchantProductUrlLookupResponse;
  }

  /**
   * The calling organization, key, quotas, and rate-limit posture
   * (`GET /v1/me`).
   *
   * Read-only and side-effect free: safe on startup and in CI. Never contains
   * key material — only the key id and its non-secret display prefix.
   */
  async getMe(options: RequestOptions = {}): Promise<MeResponse> {
    const data = await this.json("getMe", {
      context: options.context,
      timeoutMs: options.timeoutMs,
    });
    return data as MeResponse;
  }

  /**
   * One covered store's coverage snapshot (`GET /v1/stores/{domain}`): every
   * catalog serving the domain, with product counts, populated facets and a
   * price histogram.
   *
   * Takes a bare host or a URL and normalizes it the way the server does
   * (lowercased, port and leading `www.` dropped), so
   * `https://www.Reformation.com/p/x` asks about `reformation.com`. A host no
   * catalog claims is a `404` with `detail.code` `domain_not_covered`. There is
   * deliberately no way to list hosts: ask about the one you have.
   */
  async getStore(
    urlOrHost: string,
    options: RequestOptions = {},
  ): Promise<StoreCoverageResponse> {
    const host = normalizeHost(urlOrHost);
    if (host === undefined) {
      throw new TypeError(`getStore: no host in ${JSON.stringify(urlOrHost)}`);
    }
    const data = await this.json("getStore", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { domain: host },
    });
    return data as StoreCoverageResponse;
  }

  /**
   * Stores whose observed assortment matches a plain-language description
   * (`POST /v1/stores/search`), ranked by their precomputed profiles plus an
   * exact store-name or domain match. Unbilled. Searches a configured cohort
   * of profiled stores, not every covered store, so results may underfill and
   * there is no pagination. Unconfigured search is a `503` with `detail`
   * `store_search_unavailable`. Pass a result's `store.primaryDomain` to
   * {@link getStore} for its coverage.
   */
  async searchStores(
    params: SearchStoresParams,
    options: RequestOptions = {},
  ): Promise<StoreSearchResponse> {
    assertNonEmptyString(params.text.trim(), "text");
    const body: StoreSearchRequest = { text: params.text };
    if (params.limit !== undefined) body.limit = params.limit;
    const data = await this.json("searchStores", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as StoreSearchResponse;
  }

  /**
   * Profiled stores most like one or more stores (`POST /v1/stores/similar`),
   * ranked by their averaged overall profiles. Unbilled, over the same cohort
   * as {@link searchStores}; the given stores never appear in their own
   * results, which may underfill. An uncovered domain is a `404` with `detail`
   * `domain_not_covered`; one with no published profile, `store_not_profiled`.
   */
  async searchSimilarStores(
    params: SearchSimilarStoresParams,
    options: RequestOptions = {},
  ): Promise<StoreSearchResponse> {
    assertStores(params.stores, 10);
    const body: SimilarStoresRequest = { stores: [...params.stores] };
    if (params.limit !== undefined) body.limit = params.limit;
    const data = await this.json("searchSimilarStores", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as StoreSearchResponse;
  }

  /**
   * Canonical brand names starting with `prefix`
   * (`GET /v1/brands/prefix`), for autocomplete. Corpus-wide metadata: not
   * limited to the catalogs your key can browse.
   */
  async searchBrandPrefix(
    prefix: string,
    params: SearchBrandPrefixParams = {},
    options: RequestOptions = {},
  ): Promise<string[]> {
    assertNonEmptyString(prefix.trim(), "prefix");
    const data = await this.json("searchBrandPrefix", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      query: { prefix, limit: params.limit },
    });
    return data as string[];
  }

  /**
   * Discover brands from a query, references, or structured filters.
   * Explicit filters are never relaxed. Without `q`, understanding is skipped
   * and filter-only ordering is unspecified. Reference brands merge with
   * inferred references; sources with usable embeddings are excluded.
   * If no explicit source has embeddings, the server returns 400.
   */
  async searchBrands(
    params: SearchBrandsParams,
    options: RequestOptions = {},
  ): Promise<SimilarBrandsResponse> {
    if (params.q !== undefined && typeof params.q !== "string") {
      throw new TypeError("q must be a string");
    }
    const q = params.q?.trim();
    if (params.similarToBrands !== undefined) {
      assertStringArray(params.similarToBrands, "similarToBrands");
      if (params.similarToBrands.length === 0) {
        throw new TypeError("similarToBrands must contain at least one brand");
      }
      for (const brand of params.similarToBrands)
        assertNonEmptyString(brand.trim(), "similarToBrands[]");
    }
    if (
      !q &&
      !params.similarToBrands?.length &&
      !params.facets?.length &&
      !params.excludeFacets?.length
    ) {
      throw new TypeError("provide q, similarToBrands, facets, or excludeFacets");
    }
    const body: BrandTextSearchRequest = {};
    if (q) body.q = q;
    if (params.similarToBrands !== undefined)
      body.similar_to_brands = params.similarToBrands;
    if (params.facets !== undefined) body.facets = params.facets;
    if (params.excludeFacets !== undefined) body.exclude_facets = params.excludeFacets;
    if (params.understand !== undefined) body.understand = params.understand;
    if (params.limit !== undefined) body.limit = params.limit;
    const data = await this.json("searchBrandsFromText", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as SimilarBrandsResponse;
  }

  /**
   * Brands similar to one or more source brands (`POST /v1/brands/similar`).
   * An unknown source brand is a `404` with `detail` `brand_not_found`.
   */
  async searchSimilarBrands(
    params: SearchSimilarBrandsParams,
    options: RequestOptions = {},
  ): Promise<SimilarBrandsResponse> {
    if (params.brands.length === 0) {
      throw new TypeError("brands must contain at least one brand");
    }
    for (const brand of params.brands) assertNonEmptyString(brand.trim(), "brands[]");
    const body: SimilarBrandsRequest = { brands: params.brands };
    if (params.facets !== undefined) body.facets = params.facets;
    if (params.exclusionFacets !== undefined)
      body.exclusionFacets = params.exclusionFacets;
    if (params.limit !== undefined) body.limit = params.limit;
    const data = await this.json("searchSimilarBrands", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as SimilarBrandsResponse;
  }

  /** Complete alphabetical directory; one response, independent of product scope. */
  async getBrandDirectory(
    options: RequestOptions = {},
  ): Promise<BrandDirectoryResponse> {
    return (await this.json("getBrandDirectory", {
      context: options.context,
      timeoutMs: options.timeoutMs,
    })) as BrandDirectoryResponse;
  }

  /** Public profile, articles and recorded assortment navigation; coverage is separate. */
  async getBrandDetails(
    brand: string,
    options: RequestOptions = {},
  ): Promise<BrandDetailsView> {
    return (await this.json("getBrandDetails", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { brand },
    })) as BrandDetailsView;
  }

  /** Approximate corpus-wide coverage snapshot, independent of profile availability. */
  async getBrandCoverage(
    brand: string,
    options: RequestOptions = {},
  ): Promise<BrandCoverageResponse> {
    return (await this.json("getBrandCoverage", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { brand },
    })) as BrandCoverageResponse;
  }

  /**
   * One page of a brand's active products (`GET /v1/brands/{brand}/products`),
   * within the catalogs your key can browse. Items are shaped like
   * `searchProducts` items in UUID ascending order. Follow `nextOffset`, even
   * when products is empty. Source totals precede projection; offset is 0–11976.
   */
  async browseBrandProducts(
    brand: string,
    params: BrowseBrandProductsParams = {},
    options: RequestOptions = {},
  ): Promise<BrandProductsPage> {
    const data = await this.json("browseBrandProducts", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { brand },
      query: { limit: params.limit, offset: params.offset },
    });
    return data as BrandProductsPage;
  }

  /**
   * A brand's top categories by product count
   * (`GET /v1/brands/{brand}/top-categories`), from `minLevel` down.
   */
  async getBrandTopCategories(
    brand: string,
    params: GetBrandTopCategoriesParams = {},
    options: RequestOptions = {},
  ): Promise<BrandTopCategoriesPage> {
    const data = await this.json("getBrandTopCategories", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { brand },
      query: { minLevel: params.minLevel, limit: params.limit },
    });
    return data as BrandTopCategoriesPage;
  }

  /**
   * Search indexed products by free text, filters, or both
   * (`POST /v1/products/search`).
   *
   * Contradictory combinations the server would refuse with `422` — `relax`
   * without an understood `q`, a facet name sent twice, `priceMin` above
   * `priceMax` — throw a `TypeError` here instead, before any request.
   */
  async searchProducts(
    params: SearchProductsParams,
    options: RequestOptions = {},
  ): Promise<ProgrammaticProductSearchPage> {
    const body = toSearchPayload(params);
    const data = await this.json("searchProducts", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as ProgrammaticProductSearchPage;
  }

  /**
   * Find up to ten listings from one image. A brand with no matches falls
   * back to image-only search, reported in `brandStatus`.
   */
  async findProductsByImage(
    { image, brand }: FindByImageRequest,
    options: RequestOptions = {},
  ): Promise<FindByImageResponse> {
    if (Object.keys(image).length !== 1) {
      throw new InvalidImageRequest("Supply exactly one of image.url or image.b64");
    }
    if (typeof image.url === "string") {
      const url = image.url;
      // URL normalizes empty userinfo away. Inspect the original authority
      // without rejecting an @ in a path or signed query string.
      const authority = /^https:\/\/([^/?#]+)/iu.exec(url)?.[1];
      if (
        !authority ||
        authority.includes("@") ||
        url.length > 2048 ||
        /[\s#\\]/u.test(url)
      ) {
        throw new InvalidImageRequest("Use a direct HTTPS image URL");
      }
      let parsed: URL;
      try {
        parsed = new URL(url);
      } catch {
        throw new InvalidImageRequest("Use a direct HTTPS image URL");
      }
      if (parsed.port) {
        throw new InvalidImageRequest("Use HTTPS port 443 without credentials");
      }
    } else if (
      typeof image.b64 !== "string" ||
      !image.b64 ||
      image.b64.startsWith("data:")
    ) {
      throw new InvalidImageRequest("Supply image.b64 without a data URI prefix");
    }
    if (
      brand !== undefined &&
      (typeof brand !== "string" ||
        !brand.trim() ||
        Array.from(brand).length > 128 ||
        /[\p{C}\p{Zl}\p{Zp}]/u.test(brand))
    ) {
      throw new InvalidImageRequest(
        "Supply a printable brand name of up to 128 characters",
      );
    }
    if (this.isKeyless) throw new MissingAPIKeyError();
    const data = await this.json("findProductsByImage", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body: { image, brand: brand?.trim() },
    });
    return data as FindByImageResponse;
  }

  /**
   * Count the products {@link searchProducts} would filter to, by category,
   * attribute value and facet value (`POST /v1/products/facet-counts`).
   *
   * The filter params mean what they mean on `searchProducts`; counts span
   * every catalog your key can access unless `catalogs` narrows them.
   * Contradictions the server would refuse with `422` throw a `TypeError`.
   */
  async countProductFacets(
    params: CountProductFacetsParams = {},
    options: RequestOptions = {},
  ): Promise<ProgrammaticFacetCountsResponse> {
    const body = toFacetCountsPayload(params);
    const data = await this.json("countProductFacets", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as ProgrammaticFacetCountsResponse;
  }

  /**
   * One page of the catalogs your key may search, ordered by display name
   * (`GET /v1/catalogs`). Every `catalog` returned is accepted in `catalogs`
   * on {@link searchProducts} for the same key.
   *
   * `taxonomyRootCounts` counts every catalog `q` matches, before
   * `taxonomyRoot` narrows them, so `limit: 1` reads the counts alone.
   * Continue with `nextCursor`, or let {@link iterCatalogPages} do it.
   * Not billed.
   */
  async listCatalogs(
    params: ListCatalogsParams = {},
    options: RequestOptions = {},
  ): Promise<ProgrammaticCatalogPage> {
    const data = await this.json("listCatalogs", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      query: {
        q: params.q,
        taxonomyRoot: params.taxonomyRoot,
        cursor: params.cursor,
        limit: params.limit,
      },
    });
    return data as ProgrammaticCatalogPage;
  }

  /**
   * Every page of {@link listCatalogs}, following `nextCursor` until it is
   * null. `params.cursor` resumes a listing.
   *
   * ```ts
   * for await (const page of client.iterCatalogPages({ q: "allbirds" })) {
   *   for (const catalog of page.items ?? []) console.log(catalog.catalog);
   * }
   * ```
   */
  async *iterCatalogPages(
    params: ListCatalogsParams = {},
    options: RequestOptions = {},
  ): AsyncGenerator<ProgrammaticCatalogPage, void, undefined> {
    let pageParams = params;
    for (;;) {
      const page = await this.listCatalogs(pageParams, options);
      yield page;
      const next = page.nextCursor;
      if (
        next === undefined ||
        next === null ||
        next === "" ||
        next === pageParams.cursor
      ) {
        return;
      }
      pageParams = { ...params, cursor: next };
    }
  }

  /**
   * Root taxonomy categories, or one category's children
   * (`GET /v1/taxonomy/categories`). With `q`, the categories those words
   * name instead, best match first; with `q` and `parent`, only `parent`'s
   * descendants. Each category's `facets` select it in `searchProducts` and
   * `countProductFacets` unchanged.
   */
  async listTaxonomyCategories(
    params: ListTaxonomyCategoriesParams = {},
    options: RequestOptions = {},
  ): Promise<TaxonomyCategoryPage> {
    const data = await this.json("listTaxonomyCategories", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      query: {
        parent: params.parent,
        q: params.q,
        offset: params.offset,
        limit: params.limit,
      },
    });
    return data as TaxonomyCategoryPage;
  }

  /**
   * Every value the `color_family` and `color` search facets accept
   * (`GET /v1/taxonomy/colors`): 12 families and their shades. Send them
   * unchanged, such as `{ name: "color", values: ["navy"] }`.
   */
  async listTaxonomyColors(options: RequestOptions = {}): Promise<TaxonomyColors> {
    const data = await this.json("listTaxonomyColors", {
      context: options.context,
      timeoutMs: options.timeoutMs,
    });
    return data as TaxonomyColors;
  }

  /**
   * The attributes a category carries (`GET /v1/taxonomy/attributes`).
   * `category` takes a UUID, section handle or category path.
   */
  async listTaxonomyAttributes(
    category: string,
    params: TaxonomyPageParams = {},
    options: RequestOptions = {},
  ): Promise<TaxonomyAttributePage> {
    assertNonEmptyString(category.trim(), "category");
    const data = await this.json("listTaxonomyAttributes", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      query: { category, offset: params.offset, limit: params.limit },
    });
    return data as TaxonomyAttributePage;
  }

  /**
   * An attribute's canonical values (`GET /v1/taxonomy/attributes/{handle}/values`).
   * Filter search with `{ name: page.attribute.facetName, values: [value.handle] }`.
   */
  async listTaxonomyAttributeValues(
    handle: string,
    params: TaxonomyPageParams = {},
    options: RequestOptions = {},
  ): Promise<TaxonomyAttributeValuePage> {
    const data = await this.json("listTaxonomyAttributeValues", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { handle },
      query: { offset: params.offset, limit: params.limit },
    });
    return data as TaxonomyAttributeValuePage;
  }

  async moreLikeThisProducts(
    params: MoreLikeThisProductsParams,
    options: RequestOptions = {},
  ): Promise<MoreLikeThisProductsResponse> {
    const body = toMoreLikeThisPayload(params);
    const data = await this.json("moreLikeThisProducts", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body,
    });
    return data as MoreLikeThisProductsResponse;
  }

  /** Create a coverage URL list (returned in `provisioning`). */
  async createCoverageUrlList(
    name: string,
    options: RequestOptions = {},
  ): Promise<CoverageUrlList> {
    assertNonEmptyString(name, "name");
    const data = await this.json("createUrlList", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body: { name },
    });
    return data as CoverageUrlList;
  }

  /** List your organization's coverage URL lists, newest first. */
  async listCoverageUrlLists(
    params: CoveragePaginationParams = {},
    options: RequestOptions = {},
  ): Promise<CoverageUrlListPage> {
    const data = await this.json("listUrlLists", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      query: { cursor: params.cursor, limit: params.limit },
    });
    return data as CoverageUrlListPage;
  }

  /** Get one coverage URL list by id. */
  async getCoverageUrlList(
    urlListId: string,
    options: RequestOptions = {},
  ): Promise<CoverageUrlList> {
    const data = await this.json("getUrlList", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { urlListId },
    });
    return data as CoverageUrlList;
  }

  /**
   * Delete a coverage URL list (returned in `delete_pending`). Deletion is
   * asynchronous and permanent: there is no grace window and no restore.
   */
  async deleteCoverageUrlList(
    urlListId: string,
    options: RequestOptions = {},
  ): Promise<CoverageUrlList> {
    const data = await this.json("deleteUrlList", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { urlListId },
    });
    return data as CoverageUrlList;
  }

  /** Add URLs to a list — an idempotent set-add with per-URL outcomes. */
  async addCoverageUrlListUrls(
    urlListId: string,
    urls: string[],
    options: RequestOptions = {},
  ): Promise<CoverageUrlMutationResponse> {
    assertUrlBatch(urls);
    const data = await this.json("addUrlListUrls", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body: { urls },
      pathParams: { urlListId },
    });
    return data as CoverageUrlMutationResponse;
  }

  /** Remove URLs from a list — an idempotent set-remove. */
  async removeCoverageUrlListUrls(
    urlListId: string,
    urls: string[],
    options: RequestOptions = {},
  ): Promise<CoverageUrlMutationResponse> {
    assertUrlBatch(urls);
    const data = await this.json("removeUrlListUrls", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body: { urls },
      pathParams: { urlListId },
    });
    return data as CoverageUrlMutationResponse;
  }

  /** Check which URLs are members of a list (normalized server-side). */
  async checkCoverageUrlListUrls(
    urlListId: string,
    urls: string[],
    options: RequestOptions = {},
  ): Promise<CoverageContainsResponse> {
    assertUrlBatch(urls);
    const data = await this.json("checkUrlListUrls", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      body: { urls },
      pathParams: { urlListId },
    });
    return data as CoverageContainsResponse;
  }

  /** Enumerate a list's URLs in stable insertion order. */
  async listCoverageUrlListUrls(
    urlListId: string,
    params: CoveragePaginationParams = {},
    options: RequestOptions = {},
  ): Promise<CoverageUrlListUrlsPage> {
    const data = await this.json("listUrlListUrls", {
      context: options.context,
      timeoutMs: options.timeoutMs,
      pathParams: { urlListId },
      query: { cursor: params.cursor, limit: params.limit },
    });
    return data as CoverageUrlListUrlsPage;
  }

  /**
   * Issue an arbitrary `/v1` request. **Unstable by construction.**
   *
   * Every other method on this client names an `operationId` and takes its
   * verb and path from {@link OPERATIONS}, so it cannot reach a route the
   * published contract does not define. This one takes the path from you, and
   * that is the point: it exists so a `/v1` route published tomorrow is
   * reachable today, and so surfaces that are live but deliberately outside
   * the contract stay usable without freezing them into typed methods.
   *
   * What you still get: credential resolution (including keyless), the timeout,
   * `User-Agent`, JSON encoding, and the same typed error classes the rest of
   * the client throws — so retry and error handling are shared rather than
   * reimplemented. What you do not get: request or response types, defaults,
   * or any promise that the route exists. You own the body.
   *
   * `path` is relative to the `/v1` base (`"/products/lookup"`,
   * `"products/lookup"`, or a full URL on the configured base).
   */
  async fetchRaw(
    method: HttpMethod,
    path: string,
    options: {
      context?: RequestOptions["context"];
      body?: unknown;
      headers?: Record<string, string>;
      query?: Record<string, string | number | undefined>;
      timeoutMs?: number;
    } = {},
  ): Promise<RawResponse> {
    assertNonEmptyString(path.trim(), "path");
    assertTimeoutMs(options.timeoutMs);
    const { data, response } = await this.send({
      context: options.context,
      timeoutMs: options.timeoutMs ?? this.timeoutMs ?? DEFAULT_TIMEOUT_MS,
      body: options.body,
      headers: options.headers,
      method,
      path: relativeToBase(path, this.baseUrl),
      query: options.query,
    });
    return {
      data,
      headers: headerRecord(response.headers),
      status: response.status,
    };
  }

  /**
   * Issue one registry-declared operation.
   *
   * Requests name an `operationId`, never a path: the verb and path template
   * come from {@link OPERATIONS}, whose `path` is typed against the generated
   * contract. There is no way to reach a route the published API does not
   * define without a compile error.
   */
  private request(
    operationId: OperationId,
    options: {
      context?: RequestOptions["context"];
      body?: object;
      headers?: Record<string, string>;
      pathParams?: Record<string, string>;
      query?: Record<string, string | number | undefined>;
      timeoutMs?: number | undefined;
    } = {},
  ): Promise<{ data: unknown; response: Response }> {
    assertTimeoutMs(options.timeoutMs);
    const operation = OPERATIONS[operationId];
    return this.send({
      context: options.context,
      timeoutMs:
        options.timeoutMs ??
        this.timeoutMs ??
        (LOOKUP_OPERATIONS.has(operationId)
          ? DEFAULT_LOOKUP_TIMEOUT_MS
          : DEFAULT_TIMEOUT_MS),
      body: options.body,
      headers: options.headers,
      method: operation.method,
      path: resolveOperationPath(operation.path, options.pathParams),
      query: options.query,
    });
  }

  /** The one place a `/v1` request is actually issued. */
  private async send(options: {
    context?: RequestOptions["context"];
    body?: unknown;
    headers?: Record<string, string> | undefined;
    method: HttpMethod;
    path: string;
    query?: Record<string, string | number | undefined> | undefined;
    timeoutMs: number;
  }): Promise<{ data: unknown; response: Response }> {
    const encodedContext = contextHeader(this.defaultContext, options.context);
    const headers: Record<string, string> = {};
    for (const [key, value] of Object.entries({
      ...this.headers(options.body !== undefined),
      ...options.headers,
    })) {
      if (
        (encodedContext !== undefined || options.context === null) &&
        key.toLowerCase() === REQUEST_CONTEXT_HEADER.toLowerCase()
      )
        continue;
      headers[key] = value;
    }
    if (encodedContext !== undefined) headers[REQUEST_CONTEXT_HEADER] = encodedContext;
    const controller = new AbortController();
    const timeout = setTimeout(() => {
      controller.abort();
    }, options.timeoutMs);

    try {
      const init: RequestInit = {
        headers,
        method: options.method,
        signal: controller.signal,
      };
      if (options.body !== undefined) {
        init.body = JSON.stringify(options.body);
      }

      const response = await this.fetchFn(this.url(options.path, options.query), init);

      if (response.status >= 400) {
        throw await apiErrorFromResponse(response);
      }

      // 204 (no content) and 304 (revalidated) both carry no body.
      if (response.status === 204 || response.status === 304) {
        return { data: undefined, response };
      }

      return { data: await parseJsonResponse(response), response };
    } catch (error) {
      if (error instanceof OctogenAPIError) {
        throw error;
      }
      if (error instanceof Error) {
        throw new OctogenConnectionError(error.message, { cause: error });
      }
      throw new OctogenConnectionError("Octogen API request failed", {
        cause: error,
      });
    } finally {
      clearTimeout(timeout);
    }
  }

  /** {@link request} for the common case: return the decoded JSON body. */
  private async json(
    operationId: OperationId,
    options: {
      context?: RequestOptions["context"];
      body?: object;
      pathParams?: Record<string, string>;
      query?: Record<string, string | number | undefined>;
      timeoutMs?: number | undefined;
    } = {},
  ): Promise<unknown> {
    const { data } = await this.request(operationId, options);
    return data;
  }

  private url(
    path: string,
    query?: Record<string, string | number | undefined>,
  ): string {
    const base = `${this.baseUrl}/${path.replace(/^\/+/, "")}`;
    const params = new URLSearchParams();
    for (const [key, value] of Object.entries(query ?? {})) {
      if (value !== undefined) {
        params.set(key, String(value));
      }
    }
    const search = params.toString();
    return search ? `${base}?${search}` : base;
  }

  private headers(hasJsonBody: boolean): Record<string, string> {
    const headers: Record<string, string> = {
      Accept: "application/json",
      "User-Agent": USER_AGENT,
    };
    // Omitted, not blank, when keyless: `Authorization: Bearer ` is a
    // credential the gateway rejects, while no header at all is how the
    // metered trial is entered.
    if (this.apiKey !== undefined) {
      headers["Authorization"] = `Bearer ${this.apiKey}`;
    }
    if (hasJsonBody) {
      headers["Content-Type"] = "application/json";
    }
    return headers;
  }
}

/** What {@link OctogenClient.fetchRaw} answers: the whole response, untyped. */
export interface RawResponse {
  status: number;
  /** Lowercased header names, as `Headers` iterates them. */
  headers: Record<string, string>;
  /** The decoded JSON body, or `undefined` for `204`/`304`. */
  data: unknown;
}

function headerRecord(headers: Headers): Record<string, string> {
  const record: Record<string, string> = {};
  for (const [name, value] of headers) {
    record[name] = value;
  }
  return record;
}

/**
 * Reduce a caller-supplied path to one relative to the `/v1` base.
 *
 * Accepts `/products/lookup`, `products/lookup`, and a full URL on the
 * configured base (so pasting a URL out of a log works). A full URL on a
 * *different* origin is a `TypeError` rather than a silent redirect of the
 * credential to somebody else's host.
 */
function relativeToBase(path: string, baseUrl: string): string {
  const candidate = path.trim();
  if (!/^[a-z][a-z0-9+.-]*:\/\//i.test(candidate)) {
    return candidate;
  }
  const base = `${baseUrl}/`;
  if (!candidate.startsWith(base)) {
    throw new TypeError(
      `path must be relative to ${baseUrl}, or a URL on it; got ${candidate}`,
    );
  }
  return candidate.slice(base.length);
}

let warnedDeprecatedApiKeyEnvVar = false;

function readEnvApiKey(): string | undefined {
  if (typeof process === "undefined") {
    return undefined;
  }
  const apiKey = process.env[API_KEY_ENV_VAR];
  if (apiKey !== undefined && apiKey.length > 0) {
    return apiKey;
  }

  const deprecated = process.env[DEPRECATED_API_KEY_ENV_VAR];
  if (deprecated !== undefined && deprecated.length > 0) {
    if (!warnedDeprecatedApiKeyEnvVar) {
      warnedDeprecatedApiKeyEnvVar = true;
      console.warn(
        `[octogen] ${DEPRECATED_API_KEY_ENV_VAR} is deprecated and will be ` +
          `removed; set ${API_KEY_ENV_VAR} instead.`,
      );
    }
    return deprecated;
  }
  return undefined;
}

/** `max-age` in seconds from a `Cache-Control` header, when present. */

function trimTrailingSlash(value: string): string {
  return value.replace(/\/+$/, "");
}

/** A per-call `timeoutMs`, when given, is a positive finite number. */
function assertTimeoutMs(value: number | undefined): void {
  if (value !== undefined && !(Number.isFinite(value) && value > 0)) {
    throw new TypeError("timeoutMs must be a positive number of milliseconds");
  }
}

function assertNonEmptyString(value: string, fieldName: string): void {
  if (value.length === 0) {
    throw new TypeError(`${fieldName} is required`);
  }
}

function assertUrlBatch(urls: string[]): void {
  if (urls.length < 1 || urls.length > 1000) {
    throw new TypeError("urls must contain between 1 and 1000 items");
  }
}

/**
 * Validate a `catalogs` allowlist. An empty list is refused rather than sent:
 * the server is retiring "empty means everything", and omitting the field is
 * the unambiguous way to search every catalog.
 */
function assertCatalogs(catalogs: unknown, max: number): void {
  if (!Array.isArray(catalogs) || catalogs.length < 1 || catalogs.length > max) {
    throw new TypeError(
      `catalogs must contain between 1 and ${String(max)} catalog keys; ` +
        "omit it to search every catalog",
    );
  }
  for (const key of catalogs) {
    if (typeof key !== "string" || key.trim().length === 0) {
      throw new TypeError("catalogs must contain only non-empty catalog keys");
    }
  }
}

function assertStores(stores: unknown, max: number): void {
  if (!Array.isArray(stores) || stores.length < 1 || stores.length > max) {
    throw new TypeError(`stores must contain between 1 and ${String(max)} domains`);
  }
  for (const store of stores) {
    if (typeof store !== "string" || store.trim().length === 0) {
      throw new TypeError("stores must contain only non-empty domains");
    }
  }
}

/**
 * Search fields removed in 0.5.0 because the API now answers them with `422`.
 * A JavaScript caller still passing one is told the replacement here rather
 * than having it dropped and the search silently widened.
 */
const REMOVED_SEARCH_PARAMS: Readonly<Record<string, string>> = Object.freeze({
  catalog: "searchProducts takes catalogs: [key], not catalog",
  textSearchQuery:
    "searchProducts no longer takes textSearchQuery; pass q with understand: false, " +
    "and your filters in facets and excludeFacets",
});

const MAX_SEARCH_FACETS = 50;
const MAX_RETRIEVE_IDS = 50;

function toSearchPayload(
  params: SearchProductsParams,
): ProgrammaticProductSearchRequest {
  for (const [name, message] of Object.entries(REMOVED_SEARCH_PARAMS)) {
    if (name in params) {
      throw new TypeError(message);
    }
  }
  if (params.catalogs !== undefined) {
    assertCatalogs(params.catalogs, 500);
  }
  if (params.stores !== undefined) {
    if (params.catalogs !== undefined) {
      throw new TypeError("send catalogs or stores, not both");
    }
    assertStores(params.stores, 20);
  }
  const limit = params.limit ?? 50;
  if (!Number.isInteger(limit) || limit < 1 || limit > 300) {
    throw new TypeError("limit must be an integer between 1 and 300");
  }
  assertSearchControls(params);

  const payload: ProgrammaticProductSearchRequest = { limit };
  if (params.inStockOnly !== undefined) payload.in_stock_only = params.inStockOnly;
  if (params.q !== undefined) {
    payload.q = params.q;
  }
  if (params.understand !== undefined) {
    payload.understand = params.understand;
  }
  if (params.facets !== undefined) {
    payload.facets = params.facets;
  }
  if (params.excludeFacets !== undefined) {
    payload.exclude_facets = params.excludeFacets;
  }
  if (params.omitGeneratedFacets !== undefined) {
    payload.omit_generated_facets = [...params.omitGeneratedFacets];
  }
  if (params.priceMin !== undefined) {
    payload.price_min = params.priceMin;
  }
  if (params.priceMax !== undefined) {
    payload.price_max = params.priceMax;
  }
  if (params.brandQualityMin !== undefined) {
    payload.brand_quality_min = params.brandQualityMin;
  }
  if (params.brandQualityMax !== undefined) {
    payload.brand_quality_max = params.brandQualityMax;
  }
  if (params.similarToBrands !== undefined) {
    payload.similar_to_brands = [...params.similarToBrands];
  }
  if (params.fallbackCategory !== undefined) {
    payload.fallback_category = [...params.fallbackCategory];
  }
  if (params.catalogs !== undefined) {
    payload.catalogs = [...params.catalogs];
  }
  if (params.stores !== undefined) {
    payload.stores = [...params.stores];
  }
  if (params.cursor !== undefined) {
    payload.cursor = params.cursor;
  }
  if (params.relax !== undefined) {
    payload.relax = params.relax;
  }
  if (params.diversity !== undefined) {
    payload.diversity = params.diversity;
  }
  if (params.debug !== undefined) {
    payload.debug = params.debug;
  }
  if (params.include !== undefined) {
    payload.include = [...params.include];
  }
  return payload;
}

/**
 * The search rules that are cheap and certain to mirror. The server stays the
 * source of truth — anything not checked here still comes back as a `422`.
 */
function assertSearchControls(params: SearchProductsParams): void {
  // The server treats a blank `q` as omitted.
  const hasQuery = params.q !== undefined && params.q.trim().length > 0;
  const understood = params.understand !== false;

  if (!understood && !hasQuery) {
    throw new TypeError("understand: false requires q");
  }
  if (params.relax === true) {
    if (!hasQuery) {
      throw new TypeError("relax requires q");
    }
    const relaxableSent = params.facets?.some((facet) => facet.relaxable === true);
    if (!understood && !relaxableSent) {
      throw new TypeError(
        "relax requires an understood q (q set, understand not false) " +
          "or a facet marked relaxable",
      );
    }
  }

  const facetNames = assertFacetList(params.facets, "facets");
  assertFacetList(params.excludeFacets, "excludeFacets");

  const omitted = params.omitGeneratedFacets;
  if (omitted !== undefined) {
    assertStringArray(omitted, "omitGeneratedFacets");
    if (omitted.length > MAX_SEARCH_FACETS) {
      throw new TypeError(
        `omitGeneratedFacets accepts at most ${String(MAX_SEARCH_FACETS)} names`,
      );
    }
    if (omitted.length > 0 && (!hasQuery || !understood)) {
      throw new TypeError(
        "omitGeneratedFacets requires an understood q (q set, understand not false)",
      );
    }
    for (const name of omitted) {
      if (facetNames.has(name)) {
        throw new TypeError(
          `facet ${JSON.stringify(name)} is in both facets and omitGeneratedFacets; ` +
            "a facet you send already replaces the understood one",
        );
      }
    }
  }

  assertBounds(params.priceMin, params.priceMax, "price", 0, undefined);
  assertBounds(params.brandQualityMin, params.brandQualityMax, "brandQuality", 1, 6);

  const brands = params.similarToBrands;
  if (brands !== undefined) {
    assertStringArray(brands, "similarToBrands");
    if (brands.length < 1 || brands.length > 10) {
      throw new TypeError("similarToBrands must contain between 1 and 10 brand names");
    }
    if (
      brands.some((brand) => typeof brand !== "string" || brand.trim().length === 0)
    ) {
      throw new TypeError("similarToBrands must contain only non-empty brand names");
    }
  }

  const fallback = params.fallbackCategory;
  if (fallback !== undefined) {
    assertStringArray(fallback, "fallbackCategory");
    if (fallback.length < 1 || fallback.length > 4) {
      throw new TypeError(
        "fallbackCategory must contain between 1 and 4 category names",
      );
    }
    if (fallback.some((part) => part.trim().length === 0)) {
      throw new TypeError(
        "fallbackCategory must contain only non-empty category names",
      );
    }
    if (!hasQuery || !understood) {
      throw new TypeError(
        "fallbackCategory requires an understood q (q set, understand not false)",
      );
    }
  }
}

const FACET_COUNT_NAMES: ReadonlySet<string> = new Set([
  "color_family",
  "color",
  "styles",
  "tags",
  "category_path.depth_0",
]);

function toFacetCountsPayload(
  params: CountProductFacetsParams,
): ProgrammaticFacetCountsRequest {
  // The server treats a blank `q` as omitted.
  const hasQuery = params.q !== undefined && params.q.trim().length > 0;
  if (params.catalogs !== undefined) {
    assertCatalogs(params.catalogs, 500);
  }
  const facetNames = assertFacetList(params.facets, "facets");
  assertFacetList(params.excludeFacets, "excludeFacets");
  const omitted = params.omitGeneratedFacets;
  if (omitted !== undefined) {
    assertStringArray(omitted, "omitGeneratedFacets");
    if (omitted.length > 0 && !hasQuery) {
      throw new TypeError("omitGeneratedFacets requires q");
    }
    for (const name of omitted) {
      if (facetNames.has(name)) {
        throw new TypeError(
          `facet ${JSON.stringify(name)} is in both facets and omitGeneratedFacets; ` +
            "a facet you send already replaces the understood one",
        );
      }
    }
  }
  if (params.fallbackCategory !== undefined) {
    assertStringArray(params.fallbackCategory, "fallbackCategory");
    if (!hasQuery) {
      throw new TypeError("fallbackCategory requires q");
    }
  }
  assertBounds(params.priceMin, params.priceMax, "price", 0, undefined);
  assertBounds(params.brandQualityMin, params.brandQualityMax, "brandQuality", 1, 6);

  const categories = params.categories;
  if (categories !== undefined) {
    if (!Array.isArray(categories) || categories.length > 100) {
      throw new TypeError("categories accepts at most 100 categories");
    }
    const keys = new Set<string>();
    for (const category of categories) {
      if (keys.has(category.key)) {
        throw new TypeError("categories keys must be unique");
      }
      keys.add(category.key);
      if (category.facets.length < 1 || category.facets.length > 10) {
        throw new TypeError(
          `category ${JSON.stringify(category.key)} needs 1-10 facets`,
        );
      }
      assertFacetList(category.facets, `category ${JSON.stringify(category.key)}`);
    }
  }
  for (const [field, values] of [
    ["attributes", params.attributes],
    ["facetNames", params.facetNames],
  ] as const) {
    if (values === undefined) {
      continue;
    }
    assertStringArray(values, field);
    if (new Set(values).size !== values.length) {
      throw new TypeError(`${field} lists a value more than once`);
    }
  }
  if (params.attributes !== undefined && params.attributes.length > 50) {
    throw new TypeError("attributes accepts at most 50 handles");
  }
  assertFacetList(params.contextFacets, "contextFacets");
  if (params.deriveAttributes === true && (params.attributes?.length ?? 0) > 0) {
    throw new TypeError("send attributes or deriveAttributes, not both");
  }
  if (params.facetNames?.some((name) => !FACET_COUNT_NAMES.has(name)) === true) {
    throw new TypeError(`facetNames accepts ${[...FACET_COUNT_NAMES].join(", ")}`);
  }
  if (
    params.facetNames?.length === 0 &&
    (categories?.length ?? 0) === 0 &&
    (params.attributes?.length ?? 0) === 0 &&
    params.deriveAttributes !== true
  ) {
    throw new TypeError(
      "nothing to count: send categories, attributes, deriveAttributes or facetNames",
    );
  }
  const valueLimit = params.valueLimit;
  if (
    valueLimit !== undefined &&
    (!Number.isInteger(valueLimit) || valueLimit < 1 || valueLimit > 1000)
  ) {
    throw new TypeError("valueLimit must be an integer between 1 and 1000");
  }

  const payload: ProgrammaticFacetCountsRequest = {};
  if (params.q !== undefined) payload.q = params.q;
  if (params.facets !== undefined) payload.facets = params.facets;
  if (params.excludeFacets !== undefined) payload.exclude_facets = params.excludeFacets;
  if (omitted !== undefined) payload.omit_generated_facets = [...omitted];
  if (params.fallbackCategory !== undefined) {
    payload.fallback_category = [...params.fallbackCategory];
  }
  if (params.priceMin !== undefined) payload.price_min = params.priceMin;
  if (params.priceMax !== undefined) payload.price_max = params.priceMax;
  if (params.brandQualityMin !== undefined) {
    payload.brand_quality_min = params.brandQualityMin;
  }
  if (params.brandQualityMax !== undefined) {
    payload.brand_quality_max = params.brandQualityMax;
  }
  if (params.catalogs !== undefined) payload.catalogs = [...params.catalogs];
  if (categories !== undefined) {
    payload.categories = categories.map((category) => ({
      key: category.key,
      facets: category.facets,
    }));
  }
  if (params.contextFacets !== undefined) {
    payload.context_facets = params.contextFacets;
  }
  if (params.attributes !== undefined) payload.attributes = [...params.attributes];
  if (params.deriveAttributes !== undefined) {
    payload.derive_attributes = params.deriveAttributes;
  }
  if (params.facetNames !== undefined) payload.facet_names = [...params.facetNames];
  if (valueLimit !== undefined) payload.value_limit = valueLimit;
  return payload;
}

/**
 * Refuse a bare string where a list is expected: spreading it would send one
 * entry per character instead of failing.
 */
function assertStringArray(value: unknown, field: string): void {
  if (!Array.isArray(value) || value.some((entry) => typeof entry !== "string")) {
    throw new TypeError(`${field} must be an array of strings, not a string`);
  }
}

/** Reject a repeated facet name; return the names for cross-list checks. */
function assertFacetList(facets: Facet[] | undefined, field: string): Set<string> {
  const names = new Set<string>();
  if (facets === undefined) {
    return names;
  }
  if (!Array.isArray(facets)) {
    throw new TypeError(`${field} must be an array of facets`);
  }
  if (facets.length > MAX_SEARCH_FACETS) {
    throw new TypeError(`${field} accepts at most ${String(MAX_SEARCH_FACETS)} facets`);
  }
  for (const facet of facets) {
    if (names.has(facet.name)) {
      throw new TypeError(
        `${field} lists facet ${JSON.stringify(facet.name)} more than once; ` +
          "put every value in one entry",
      );
    }
    names.add(facet.name);
  }
  return names;
}

function assertBounds(
  min: number | undefined,
  max: number | undefined,
  field: string,
  lowest: number,
  highest: number | undefined,
): void {
  const range =
    highest === undefined
      ? `>= ${String(lowest)}`
      : `between ${String(lowest)} and ${String(highest)}`;
  for (const [name, value] of [
    [`${field}Min`, min],
    [`${field}Max`, max],
  ] as const) {
    if (value === undefined) {
      continue;
    }
    if (
      !Number.isFinite(value) ||
      value < lowest ||
      (highest !== undefined && value > highest)
    ) {
      throw new TypeError(`${name} must be a number ${range}`);
    }
  }
  if (min !== undefined && max !== undefined && min > max) {
    throw new TypeError(`${field}Min must not exceed ${field}Max`);
  }
}

function toMoreLikeThisPayload(
  params: MoreLikeThisProductsParams,
): ProgrammaticMoreLikeThisRequest {
  // The endpoint replaced `catalog` with `catalogs` and refuses the old field,
  // so a JavaScript caller still passing it gets told here rather than having
  // it dropped and the results silently widened to every catalog.
  if ("catalog" in params) {
    throw new TypeError(
      "moreLikeThisProducts takes catalogs: [key], not catalog; the API no longer accepts catalog",
    );
  }
  if (params.catalogs !== undefined) {
    assertCatalogs(params.catalogs, 100);
  }

  // `facets` replaced `include_facets`, which the API now refuses with a 422.
  if ("includeFacets" in params || "include_facets" in params) {
    throw new TypeError(
      "moreLikeThisProducts takes facets, not includeFacets; the API no longer accepts include_facets",
    );
  }

  const limit = params.limit ?? 12;
  if (!Number.isInteger(limit) || limit < 1 || limit > 100) {
    throw new TypeError("limit must be an integer between 1 and 100");
  }
  assertFacetList(params.facets, "facets");
  assertFacetList(params.excludeFacets, "excludeFacets");
  assertBounds(params.priceMin, params.priceMax, "price", 0, undefined);
  assertBounds(params.brandQualityMin, params.brandQualityMax, "brandQuality", 1, 6);

  const payload: ProgrammaticMoreLikeThisRequest = {
    debug: params.debug ?? false,
    limit,
    price_preference: params.pricePreference ?? "any",
  };
  if (params.sources === undefined) {
    payload.source = toMoreLikeThisSourcePayload(params.source);
  } else {
    if (params.source !== undefined) {
      throw new TypeError("Exactly one of source or sources is required");
    }
    payload.sources = toMoreLikeThisSourcesPayload(params.sources);
  }

  if (params.catalogs !== undefined) {
    payload.catalogs = [...params.catalogs];
  }
  if (params.cursor !== undefined) {
    payload.cursor = params.cursor;
  }
  if (params.facets !== undefined) {
    payload.facets = params.facets;
  }
  if (params.excludeFacets !== undefined) {
    payload.exclude_facets = params.excludeFacets;
  }
  if (params.omitGeneratedFacets !== undefined) {
    assertStringArray(params.omitGeneratedFacets, "omitGeneratedFacets");
    payload.omit_generated_facets = [...params.omitGeneratedFacets];
  }
  if (params.retrievalEmbeddingColumns !== undefined) {
    payload.retrieval_embedding_columns = toEmbeddingColumns(
      params.retrievalEmbeddingColumns,
      "retrievalEmbeddingColumns",
    );
  }
  if (params.rankingEmbeddingColumns !== undefined) {
    payload.ranking_embedding_columns = toEmbeddingColumns(
      params.rankingEmbeddingColumns,
      "rankingEmbeddingColumns",
    );
  }
  if (params.priceMin !== undefined) {
    payload.price_min = params.priceMin;
  }
  if (params.priceMax !== undefined) {
    payload.price_max = params.priceMax;
  }
  if (params.brandQualityMin !== undefined) {
    payload.brand_quality_min = params.brandQualityMin;
  }
  if (params.brandQualityMax !== undefined) {
    payload.brand_quality_max = params.brandQualityMax;
  }
  if (params.relax !== undefined) {
    payload.relax = params.relax;
  }

  return payload;
}

const EMBEDDING_COLUMNS: ReadonlySet<string> = new Set(Object.values(EmbeddingColumn));

function toEmbeddingColumns(
  columns: readonly EmbeddingColumn[],
  field: string,
): EmbeddingColumn[] {
  assertStringArray(columns, field);
  if (columns.length === 0) {
    throw new TypeError(`${field} must name at least one embedding column`);
  }
  for (const column of columns) {
    if (!EMBEDDING_COLUMNS.has(column)) {
      throw new TypeError(
        `${field} has unknown embedding column ${JSON.stringify(column)}`,
      );
    }
  }
  return [...columns];
}

function toMoreLikeThisSourcePayload(
  source: MoreLikeThisSource | null | undefined,
): MoreLikeThisSource {
  if (source === undefined || source === null) {
    throw new TypeError("source is required");
  }

  const hasUrl = source.url !== undefined;
  const hasUuid = source.uuid !== undefined;
  if (Number(hasUrl) + Number(hasUuid) !== 1) {
    throw new TypeError("Exactly one of source.url or source.uuid is required");
  }

  if (source.url !== undefined) {
    assertNonEmptyString(source.url, "source.url");
    return { url: source.url };
  }

  if (source.uuid === undefined) {
    throw new TypeError("Exactly one of source.url or source.uuid is required");
  }
  assertNonEmptyString(source.uuid, "source.uuid");
  return { uuid: source.uuid };
}

function toMoreLikeThisSourcesPayload(sources: unknown): string[] {
  if (!Array.isArray(sources) || sources.length < 1 || sources.length > 20) {
    throw new TypeError("sources must contain between 1 and 20 product UUIDs");
  }
  const uuids: string[] = [];
  for (const uuid of sources) {
    if (typeof uuid !== "string" || uuid.length === 0) {
      throw new TypeError("sources must contain only non-empty product UUIDs");
    }
    uuids.push(uuid);
  }
  if (new Set(uuids).size !== uuids.length) {
    throw new TypeError("sources lists a product UUID more than once");
  }
  return uuids;
}

async function parseJsonResponse(response: Response): Promise<unknown> {
  try {
    return await response.json();
  } catch (error) {
    throw new OctogenAPIError("Octogen API returned a non-JSON response", {
      cause: error,
      response,
      statusCode: response.status,
    });
  }
}

async function apiErrorFromResponse(response: Response): Promise<OctogenAPIError> {
  const detail = await errorDetail(response);
  const message = errorMessage(response, detail);
  const options = {
    detail,
    response,
    statusCode: response.status,
  };

  if (response.status === 401) {
    return new OctogenAuthenticationError(message, options);
  }
  if (response.status === 403) {
    return new OctogenForbiddenError(message, options);
  }
  if (response.status === 404) {
    return new OctogenNotFoundError(message, options);
  }
  if (response.status === 422) {
    return new OctogenValidationError(message, options);
  }
  return new OctogenAPIError(message, options);
}

async function errorDetail(response: Response): Promise<unknown> {
  const text = await response.text();
  if (text.length === 0) {
    return undefined;
  }

  try {
    const data: unknown = JSON.parse(text);
    if (isRecord(data) && "detail" in data) {
      return data["detail"];
    }
    return data;
  } catch {
    return text;
  }
}

function errorMessage(response: Response, detail: unknown): string {
  if (typeof detail === "string" && detail.length > 0) {
    return detail;
  }
  if (!isEmptyDetail(detail)) {
    return `Octogen API request failed with status ${String(
      response.status,
    )}: ${formatDetail(detail)}`;
  }
  return `Octogen API request failed with status ${String(response.status)}`;
}

function isEmptyDetail(detail: unknown): boolean {
  if (detail === undefined || detail === null || detail === "") {
    return true;
  }
  if (Array.isArray(detail) && detail.length === 0) {
    return true;
  }
  return isRecord(detail) && Object.keys(detail).length === 0;
}

function formatDetail(detail: unknown): string {
  if (typeof detail === "string") {
    return detail;
  }
  return JSON.stringify(detail);
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}
