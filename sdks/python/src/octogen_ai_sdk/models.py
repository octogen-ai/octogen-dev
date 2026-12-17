"""Pydantic models for the Octogen merchant programmatic API.

Response models for the newer operations are **re-exported from**
:mod:`octogen_ai_sdk.generated.models`, which ``npm run codegen`` emits from the
published OpenAPI document: a field the server adds shows up as a reviewable
diff rather than as a runtime surprise. Request models with a rule the contract
cannot express — "exactly one of ``url`` or ``uuid``", say — stay hand-written
here so a bad call fails locally instead of as a server ``422``.
"""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime
from enum import StrEnum
from typing import Annotated, Any, Literal
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from octogen_ai_sdk.generated import models as _contract

# Context lives outside generated request/response bodies.
from octogen_ai_sdk.request_context import RequestContext as RequestContext
from octogen_ai_sdk.request_context import (
    RequestContextDefaults as RequestContextDefaults,
)
from octogen_ai_sdk.request_context import RequestVisitor as RequestVisitor

# ── Contract mirror ─────────────────────────────────────────────────────────
#
# **Response** models come straight from the generated mirror of the published
# OpenAPI document, so a field the server adds arrives as a reviewable
# `npm run codegen` diff instead of being silently dropped. They are re-bound
# here, under the contract's own names, because `octogen_ai_sdk.models` is the
# public home for every model this SDK returns.
#
# **Request** models stay hand-written below. Two reasons: rules the contract
# cannot express (`extra="forbid"` catches a bad key, but not "exactly one of
# `url` or `uuid`"), and constructor ergonomics — the generator turns a
# `minLength`/`maxLength` string into a constrained root-model alias, so a
# generated request body would not accept a plain `str`.
EnrichmentColor = _contract.EnrichmentColor
FindByImageResponse = _contract.FindByImageResponse
ImageMatch = _contract.ImageMatch
BrandArticleView = _contract.BrandArticleView
BrandDetailsView = _contract.BrandDetailsView
BrandDirectoryEntry = _contract.BrandDirectoryEntry
BrandDirectoryResponse = _contract.BrandDirectoryResponse
BrandCatalog = _contract.BrandCatalog
BrandCoverageResponse = _contract.BrandCoverageResponse
BrandFacet = _contract.BrandFacet
BrandProductsPage = _contract.BrandProductsPage
BrandTopCategoriesPage = _contract.BrandTopCategoriesPage
BrandTopCategoryView = _contract.BrandTopCategoryView
StoreCatalogCoverage = _contract.StoreCatalogCoverage
StoreCoverageResponse = _contract.StoreCoverageResponse
StoreSearchResponse = _contract.StoreSearchResponse
StoreSearchResult = _contract.StoreSearchResult
DomainField = _contract.DomainField
DomainFieldValue = _contract.DomainFieldValue
MeKey = _contract.MeKey
MeOrganization = _contract.MeOrganization
MeQuotas = _contract.MeQuotas
MeRateLimit = _contract.MeRateLimit
MeResponse = _contract.MeResponse
PriceBucket = _contract.PriceBucket
ProgrammaticCatalog = _contract.ProgrammaticCatalog
ProgrammaticCatalogPage = _contract.ProgrammaticCatalogPage
ProgrammaticCatalogTaxonomyRoot = _contract.ProgrammaticCatalogTaxonomyRoot
ProgrammaticCatalogTaxonomyRootCount = _contract.ProgrammaticCatalogTaxonomyRootCount
PriceDistribution = _contract.PriceDistribution
ProgrammaticProductSearchEffectiveFacet = (
    _contract.ProgrammaticProductSearchEffectiveFacet
)
ProgrammaticProductSearchEffectiveQuery = (
    _contract.ProgrammaticProductSearchEffectiveQuery
)
ProgrammaticProductSearchRelaxation = _contract.ProgrammaticProductSearchRelaxation
ProgrammaticAttributeCounts = _contract.ProgrammaticAttributeCounts
ProgrammaticCategoryCount = _contract.ProgrammaticCategoryCount
ProgrammaticFacetCountsResponse = _contract.ProgrammaticFacetCountsResponse
ProgrammaticFacetValueCount = _contract.ProgrammaticFacetValueCount
ProgrammaticFacetValueCounts = _contract.ProgrammaticFacetValueCounts
SimilarBrandView = _contract.SimilarBrandView
SimilarBrandsResponse = _contract.SimilarBrandsResponse
TaxonomyAttribute = _contract.TaxonomyAttribute
TaxonomyAttributePage = _contract.TaxonomyAttributePage
TaxonomyAttributeValue = _contract.TaxonomyAttributeValue
TaxonomyAttributeValuePage = _contract.TaxonomyAttributeValuePage
TaxonomyCategory = _contract.TaxonomyCategory
TaxonomyCategoryPage = _contract.TaxonomyCategoryPage
TaxonomyColorFacet = _contract.TaxonomyColorFacet
TaxonomyColorFamilyFacet = _contract.TaxonomyColorFamilyFacet
TaxonomyColorShade = _contract.TaxonomyColorShade
TaxonomyColors = _contract.TaxonomyColors
ProgrammaticProductSearchPrimaryColor = _contract.ProgrammaticProductSearchPrimaryColor
ProgrammaticProductSearchTotal = _contract.ProgrammaticProductSearchTotal


class _ResponseModel(BaseModel):
    model_config = ConfigDict(populate_by_name=True, extra="allow")


class _RequestModel(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
        extra="forbid",
        use_enum_values=True,
    )


class AgeGroup(StrEnum):
    INFANT = "infant"
    TODDLER = "toddler"
    KIDS = "kids"
    ADULT = "adult"


class Gender(StrEnum):
    MALE = "male"
    FEMALE = "female"
    UNISEX = "unisex"


class ColorFamily(StrEnum):
    PINK = "Pink"
    RED = "Red"
    ORANGE = "Orange"
    BROWN = "Brown"
    YELLOW = "Yellow"
    GREEN = "Green"
    BLUE = "Blue"
    PURPLE = "Purple"
    WHITE = "White"
    GRAY = "Gray"
    BLACK = "Black"


class EmbeddingColumn(StrEnum):
    EMBEDDING = "embedding"
    STYLE_EMBEDDING = "style_embedding"
    TAGS_EMBEDDING = "tags_embedding"
    ATTRIBUTES_EMBEDDING = "attributes_embedding"


class PricePreference(StrEnum):
    LOWER = "lower"
    ANY = "any"
    HIGHER = "higher"


class ProductLookupResolutionMode(StrEnum):
    AUTO = "auto"
    INDEX_ONLY = "index_only"
    ON_DEMAND_ONLY = "on_demand_only"


class ProductLookupCachePolicy(StrEnum):
    PREFER_CACHE = "prefer_cache"
    REFRESH = "refresh"


class ProductLookupMatchMode(StrEnum):
    """Index match strictness for ``POST /v1/products/lookup``.

    ``LOOSE`` is the server default: it also resolves URLs differing from the
    indexed product only by path case, a non-indexed query parameter, or a
    Shopify collection-scoped path.
    """

    STRICT = "strict"
    LOOSE = "loose"


class FacetName(StrEnum):
    BRAND_NAME = "brand_name"
    BRAND_SLUG = "brand_slug"
    RAW_BRAND_NAME = "raw_brand_name"
    PRODUCT_TYPE = "product_type"
    GENDER = "gender"
    AGE_GROUPS = "age_groups"
    COLOR = "color"
    COLOR_FAMILY = "color_family"
    IS_ACTIVEWEAR = "is_activewear"
    STYLES = "styles"
    TAGS = "tags"
    CATEGORY_PATH_DEPTH_0 = "category_path.depth_0"
    CATEGORY_PATH_DEPTH_1 = "category_path.depth_1"
    CATEGORY_PATH_DEPTH_2 = "category_path.depth_2"
    CATEGORY_PATH_DEPTH_3 = "category_path.depth_3"
    CATEGORY_PATH_DEPTH_4 = "category_path.depth_4"
    CATEGORY_PATH_DEPTH_5 = "category_path.depth_5"
    CATEGORY_PATH_DEPTH_6 = "category_path.depth_6"


class Facet(_RequestModel):
    """Facet filter accepted by product search."""

    name: FacetName | str = Field(
        description=(
            "Base facet name or dynamic attribute facet, such as "
            "'fit' or 'attribute_facets.fit'."
        )
    )
    values: list[str]


class SearchFacet(Facet):
    """A search ``facets`` entry: a :class:`Facet` with the caller's say on
    relaxation.

    ``relaxable=True`` lets ``relax`` drop the facet. It still replaces an
    understood facet of the same name and filters until a relaxation stage
    drops it; with ``relax=False`` it is never dropped. Only a name a
    relaxation stage covers may be marked (brand profile facets, taxonomy
    attributes, ``color``, ``color_family``, ``category_path.depth_2`` and
    deeper); the server refuses any other name with a ``422``. Sent only when
    set, so a plain facet goes out as before.
    """

    relaxable: bool | None = None


def _validate_catalog_keys(catalogs: list[str] | None) -> list[str] | None:
    # Length bounds live on the field; this rejects the blank key the contract
    # would accept and then match nothing with. Keys are otherwise sent as given.
    if catalogs is not None and any(not key.strip() for key in catalogs):
        raise ValueError("catalogs must contain only non-empty catalog keys")
    return catalogs


def _validate_store_domains(stores: list[str] | None) -> list[str] | None:
    if stores is not None and any(not store.strip() for store in stores):
        raise ValueError("stores must contain only non-empty domains")
    return stores


def _validate_brand_names(brands: list[str] | None) -> list[str] | None:
    if brands is not None and any(not brand.strip() for brand in brands):
        raise ValueError("similar_to_brands must contain only non-empty brand names")
    return brands


def _validate_fallback_category(path: list[str] | None) -> list[str] | None:
    if path is not None and any(not part.strip() for part in path):
        raise ValueError("fallback_category must contain only non-empty category names")
    return path


def _facet_names(facets: Sequence[Facet] | None, field: str) -> set[str]:
    """Reject a repeated facet name; return the names for cross-field checks."""
    names: set[str] = set()
    for facet in facets or ():
        if facet.name in names:
            raise ValueError(
                f"{field} lists facet {facet.name!r} more than once; "
                "put every value in one entry"
            )
        names.add(facet.name)
    return names


class ProgrammaticProductSearchRequest(_RequestModel):
    """Body for ``POST /v1/products/search``: free text, filters, or both.

    Each field controls one thing. The combinations the server refuses with a
    ``422`` and that are cheap to mirror — ``relax`` without a ``q``, or with
    ``understand=False`` and no ``relaxable`` facet, a facet name sent twice,
    ``price_min`` above ``price_max`` — fail here instead. The server stays
    the source of truth for everything else.
    """

    q: str | None = None
    understand: bool | None = None
    facets: list[SearchFacet] | None = Field(default=None, max_length=50)
    exclude_facets: list[Facet] | None = Field(default=None, max_length=50)

    @field_validator("facets", mode="before")
    @classmethod
    def _plain_facets_become_search_facets(cls, facets: Any) -> Any:
        """Accept plain :class:`Facet` instances in ``facets``.

        The field is typed :class:`SearchFacet` so an entry can carry
        ``relaxable``, but a :class:`Facet` — what every release before 0.11
        took here, and what responses hand back — must keep working. Each
        becomes a :class:`SearchFacet` that sends exactly what it did.
        """
        if not isinstance(facets, list | tuple):
            return facets
        return [
            SearchFacet.model_validate(
                facet.model_dump(mode="json", by_alias=True, exclude_none=True)
            )
            if isinstance(facet, Facet) and not isinstance(facet, SearchFacet)
            else facet
            for facet in facets
        ]

    omit_generated_facets: list[str] | None = Field(default=None, max_length=50)
    price_min: float | None = Field(default=None, ge=0)
    price_max: float | None = Field(default=None, ge=0)
    brand_quality_min: float | None = Field(default=None, ge=1, le=6)
    brand_quality_max: float | None = Field(default=None, ge=1, le=6)
    similar_to_brands: list[str] | None = Field(
        default=None, min_length=1, max_length=10
    )
    #: Category path, root first (1-4 names as the ``category_path.depth_N``
    #: facets accept them), searched when understanding finds no category.
    fallback_category: list[str] | None = Field(
        default=None, min_length=1, max_length=4
    )
    # An empty list is refused rather than sent: omitting the field already
    # means every catalog.
    catalogs: list[str] | None = Field(default=None, min_length=1, max_length=500)
    #: Store domains, each searching every catalog serving it; not with ``catalogs``.
    stores: list[str] | None = Field(default=None, min_length=1, max_length=20)
    limit: int = Field(default=50, ge=1, le=300)
    cursor: str | None = None
    relax: bool | None = None
    in_stock_only: bool | None = None
    diversity: bool | None = None
    debug: bool | None = None
    #: Per-result detail: ``["attributes"]`` adds each result's taxonomy
    #: attribute values, keyed by attribute handle.
    include: list[Literal["attributes"]] | None = Field(default=None, max_length=1)

    _check_catalog_keys = field_validator("catalogs")(_validate_catalog_keys)
    _check_store_domains = field_validator("stores")(_validate_store_domains)
    _check_brand_names = field_validator("similar_to_brands")(_validate_brand_names)
    _check_fallback_category = field_validator("fallback_category")(
        _validate_fallback_category
    )

    @model_validator(mode="after")
    def reject_contradictions(self) -> ProgrammaticProductSearchRequest:
        # The server treats a blank `q` as omitted.
        has_query = self.q is not None and bool(self.q.strip())
        understood = self.understand is not False
        if not understood and not has_query:
            raise ValueError("understand=False requires q")
        if self.catalogs is not None and self.stores is not None:
            raise ValueError("send catalogs or stores, not both")
        if self.relax and not has_query:
            raise ValueError("relax requires q")
        relaxable_sent = any(facet.relaxable for facet in self.facets or ())
        if self.relax and not understood and not relaxable_sent:
            raise ValueError(
                "relax requires an understood q (q set, understand not False) "
                "or a facet marked relaxable"
            )
        if self.omit_generated_facets and not (has_query and understood):
            raise ValueError(
                "omit_generated_facets requires an understood q "
                "(q set, understand not False)"
            )
        if self.fallback_category is not None and not (has_query and understood):
            raise ValueError(
                "fallback_category requires an understood q "
                "(q set, understand not False)"
            )

        facet_names = _facet_names(self.facets, "facets")
        _facet_names(self.exclude_facets, "exclude_facets")
        for name in self.omit_generated_facets or ():
            if name in facet_names:
                raise ValueError(
                    f"facet {name!r} is in both facets and omit_generated_facets; "
                    "a facet you send already replaces the understood one"
                )

        for field in ("price", "brand_quality"):
            low = getattr(self, f"{field}_min")
            high = getattr(self, f"{field}_max")
            if low is not None and high is not None and low > high:
                raise ValueError(f"{field}_min must not exceed {field}_max")
        return self


FacetCountName = Literal[
    "color_family", "color", "category_path.depth_0", "styles", "tags"
]


class ProgrammaticFacetCountCategory(_RequestModel):
    """One category to count, named by the facets that select it.

    A :class:`TaxonomyCategory`'s ``facets`` go here unchanged.
    """

    key: str = Field(min_length=1, max_length=200)
    facets: list[Facet] = Field(min_length=1, max_length=10)

    @model_validator(mode="after")
    def reject_repeated_facets(self) -> ProgrammaticFacetCountCategory:
        _facet_names(self.facets, f"category {self.key!r}")
        return self


class ProgrammaticFacetCountsRequest(_RequestModel):
    """Body for ``POST /v1/products/facet-counts``.

    The filter fields mean what they mean on
    :class:`ProgrammaticProductSearchRequest`; ``q`` is always understood, and
    only its understood filters narrow the counts. ``categories``,
    ``attributes`` (or ``derive_attributes``) and ``facet_names`` say what to
    count. ``context_facets`` narrow attribute and facet value counts only,
    so sibling categories keep their own counts. The contradictions the server
    refuses with a ``422`` and that are cheap to mirror, such as
    ``derive_attributes`` together with ``attributes``, fail here.
    """

    q: str | None = None
    facets: list[Facet] | None = Field(default=None, max_length=50)
    exclude_facets: list[Facet] | None = Field(default=None, max_length=50)
    omit_generated_facets: list[str] | None = Field(default=None, max_length=50)
    fallback_category: list[str] | None = Field(
        default=None, min_length=1, max_length=4
    )
    price_min: float | None = Field(default=None, ge=0)
    price_max: float | None = Field(default=None, ge=0)
    brand_quality_min: float | None = Field(default=None, ge=1, le=6)
    brand_quality_max: float | None = Field(default=None, ge=1, le=6)
    catalogs: list[str] | None = Field(default=None, min_length=1, max_length=500)
    categories: list[ProgrammaticFacetCountCategory] | None = Field(
        default=None, max_length=100
    )
    #: Filters for attribute and facet value counts only, such as the category
    #: being browsed; category counts ignore them. Each name at most once.
    context_facets: list[Facet] | None = Field(default=None, max_length=50)
    attributes: list[str] | None = Field(default=None, max_length=50)
    #: Count every filterable attribute under the category path in
    #: ``context_facets`` instead of naming ``attributes``; not with
    #: ``attributes``. ``None`` sends nothing (the server default is off).
    derive_attributes: bool | None = None
    #: ``None`` sends nothing, and the server counts ``color_family``.
    facet_names: list[FacetCountName] | None = Field(default=None, max_length=5)
    value_limit: int | None = Field(default=None, ge=1, le=1000)

    _check_catalog_keys = field_validator("catalogs")(_validate_catalog_keys)
    _check_fallback_category = field_validator("fallback_category")(
        _validate_fallback_category
    )

    @model_validator(mode="after")
    def reject_contradictions(self) -> ProgrammaticFacetCountsRequest:
        has_query = self.q is not None and bool(self.q.strip())
        if self.omit_generated_facets and not has_query:
            raise ValueError("omit_generated_facets requires q")
        if self.fallback_category is not None and not has_query:
            raise ValueError("fallback_category requires q")

        facet_names = _facet_names(self.facets, "facets")
        _facet_names(self.exclude_facets, "exclude_facets")
        _facet_names(self.context_facets, "context_facets")
        for name in self.omit_generated_facets or ():
            if name in facet_names:
                raise ValueError(
                    f"facet {name!r} is in both facets and omit_generated_facets; "
                    "a facet you send already replaces the understood one"
                )
        for field in ("price", "brand_quality"):
            low = getattr(self, f"{field}_min")
            high = getattr(self, f"{field}_max")
            if low is not None and high is not None and low > high:
                raise ValueError(f"{field}_min must not exceed {field}_max")

        keys = [category.key for category in self.categories or ()]
        if len(set(keys)) != len(keys):
            raise ValueError("categories keys must be unique")
        for field in ("attributes", "facet_names"):
            values = getattr(self, field) or []
            if len(set(values)) != len(values):
                raise ValueError(f"{field} lists a value more than once")
        if self.derive_attributes and self.attributes:
            raise ValueError("send attributes or derive_attributes, not both")
        if self.facet_names == [] and not (
            self.categories or self.attributes or self.derive_attributes
        ):
            raise ValueError(
                "nothing to count: send categories, attributes, "
                "derive_attributes or facet_names"
            )
        return self


class ProgrammaticProductLookupRequest(_RequestModel):
    """Product lookup request."""

    url: str = Field(min_length=1)
    match_mode: ProductLookupMatchMode | None = Field(
        default=None,
        alias="matchMode",
    )
    resolution_mode: ProductLookupResolutionMode = Field(
        default=ProductLookupResolutionMode.AUTO,
        alias="resolutionMode",
    )
    on_demand_cache_policy: ProductLookupCachePolicy = Field(
        default=ProductLookupCachePolicy.PREFER_CACHE,
        alias="onDemandCachePolicy",
    )

    @model_validator(mode="after")
    def validate_cache_policy(self) -> ProgrammaticProductLookupRequest:
        if (
            self.resolution_mode == ProductLookupResolutionMode.INDEX_ONLY
            and self.on_demand_cache_policy != ProductLookupCachePolicy.PREFER_CACHE
        ):
            raise ValueError("onDemandCachePolicy does not apply to index_only")
        return self


class ProgrammaticResolveFromHtmlRequest(_RequestModel):
    """Body for ``POST /v1/products/resolve-from-html``."""

    html: str = Field(min_length=1, max_length=5_242_880)
    url: str | None = Field(default=None, min_length=1)


class ImageSource(_RequestModel):
    """One public HTTPS URL or standard base64 bytes, without a data URI prefix."""

    url: str | None = Field(default=None, min_length=1, max_length=2048)
    b64: str | None = Field(default=None, min_length=1, repr=False)

    @model_validator(mode="after")
    def check_source(self) -> ImageSource:
        if len(self.model_fields_set) != 1 or (self.url is None and self.b64 is None):
            raise ValueError("Supply exactly one of image.url or image.b64")
        if self.url is not None:
            parts = urlsplit(self.url)
            if (
                parts.scheme != "https"
                or not parts.hostname
                or parts.username is not None
                or parts.port not in (None, 443)
                or "#" in self.url
                or "\\" in self.url
                or not self.url.isprintable()
                or any(c.isspace() for c in self.url)
            ):
                raise ValueError(
                    "Use a direct HTTPS image URL without credentials or fragments"
                )
        if self.b64 is not None and self.b64.startswith("data:"):
            raise ValueError("Supply image.b64 without a data URI prefix")
        return self


class FindByImageRequest(_RequestModel):
    image: ImageSource
    brand: str | None = Field(default=None, min_length=1, max_length=128)

    @field_validator("brand")
    @classmethod
    def check_brand(cls, value: str | None) -> str | None:
        if value is not None and (not value.isprintable() or not value.strip()):
            raise ValueError("Supply a printable brand name")
        return value.strip() if value is not None else None


class ProgrammaticMoreLikeThisSource(_RequestModel):
    """Source product identifier for a More Like This request."""

    url: str | None = Field(default=None, min_length=1)
    uuid: str | None = Field(default=None, min_length=1)

    @model_validator(mode="after")
    def require_exactly_one_identifier(self) -> ProgrammaticMoreLikeThisSource:
        identifiers = [self.url is not None, self.uuid is not None]
        if sum(identifiers) != 1:
            raise ValueError("Exactly one of url or uuid is required")
        return self


class ProgrammaticMoreLikeThisRequest(_RequestModel):
    """More Like This request, optionally restricted to a catalog allowlist.

    ``catalogs`` restricts the *results*; the source product may live outside it.
    ``facets``, ``exclude_facets`` and the price and brand-quality bounds mean
    what they mean on search, and the same cheap ``422`` rules fail here: a
    facet name sent twice, a minimum above its maximum. ``include_facets`` is
    gone; ``facets`` replaces it and the server refuses the old name.

    ``relax`` is left out unless set, so the server default (``True``) applies:
    a short page 1 is retried with Platform's generated facets dropped, never
    the ones you sent.

    Send exactly one of ``source`` and ``sources``. ``sources`` is 1-20
    distinct indexed product UUIDs treated as one set: results exclude every
    source, and a facet is generated only when every source has it.

    ``omit_generated_facets`` drops generated facets by name; unknown names
    are ignored, and unlike search it needs no ``q``. The embedding-column
    lists override which embeddings retrieve and rank candidates.
    """

    source: ProgrammaticMoreLikeThisSource | None = None
    sources: list[Annotated[str, Field(min_length=1)]] | None = Field(
        default=None, min_length=1, max_length=20
    )
    catalogs: list[str] | None = Field(default=None, min_length=1, max_length=100)
    cursor: str | None = None
    limit: int = Field(default=12, ge=1, le=100)
    facets: list[Facet] | None = Field(default=None, max_length=50)
    exclude_facets: list[Facet] | None = Field(default=None, max_length=50)
    omit_generated_facets: list[str] | None = None
    retrieval_embedding_columns: list[EmbeddingColumn] | None = Field(
        default=None, min_length=1
    )
    ranking_embedding_columns: list[EmbeddingColumn] | None = Field(
        default=None, min_length=1
    )
    price_min: float | None = Field(default=None, ge=0)
    price_max: float | None = Field(default=None, ge=0)
    brand_quality_min: float | None = Field(default=None, ge=1, le=6)
    brand_quality_max: float | None = Field(default=None, ge=1, le=6)
    price_preference: PricePreference = PricePreference.ANY
    relax: bool | None = None
    debug: bool = False

    _check_catalog_keys = field_validator("catalogs")(_validate_catalog_keys)

    @model_validator(mode="after")
    def reject_contradictions(self) -> ProgrammaticMoreLikeThisRequest:
        if (self.source is None) == (self.sources is None):
            raise ValueError("Exactly one of source or sources is required")
        if self.sources is not None and len(set(self.sources)) != len(self.sources):
            raise ValueError("sources lists a product UUID more than once")
        _facet_names(self.facets, "facets")
        _facet_names(self.exclude_facets, "exclude_facets")
        for field in ("price", "brand_quality"):
            low = getattr(self, f"{field}_min")
            high = getattr(self, f"{field}_max")
            if low is not None and high is not None and low > high:
                raise ValueError(f"{field}_min must not exceed {field}_max")
        return self


class ProgrammaticMoreLikeThisSourceResponse(_ResponseModel):
    """Source product identity returned by More Like This."""

    catalog_key: str = Field(alias="catalogKey")
    uuid: str
    product_url: str = Field(alias="productUrl")
    title: str | None = None
    product_group_uuid: str | None = Field(default=None, alias="productGroupUuid")
    selected_options: dict[str, str] | None = Field(
        default=None, alias="selectedOptions"
    )


class ProgrammaticMoreLikeThisSourceImageResponse(_ResponseModel):
    """Identity of an image source, which has no indexed product."""

    #: Content hash of the submitted image bytes.
    hash: str


class ProgrammaticMoreLikeThisEffectiveFacet(_ResponseModel):
    name: str
    values: list[str]


class ProgrammaticMoreLikeThisEffectiveQuery(_ResponseModel):
    text: str
    retrieval_embedding_columns: list[str] | None = Field(
        default=None,
        alias="retrievalEmbeddingColumns",
    )
    ranking_embedding_columns: list[str] | None = Field(
        default=None,
        alias="rankingEmbeddingColumns",
    )
    facets: list[ProgrammaticMoreLikeThisEffectiveFacet] | None = None
    exclusion_facets: list[ProgrammaticMoreLikeThisEffectiveFacet] | None = Field(
        default=None,
        alias="exclusionFacets",
    )
    price_min: float | None = Field(default=None, alias="priceMin")
    price_max: float | None = Field(default=None, alias="priceMax")
    brand_quality_min: float | None = Field(default=None, alias="brandQualityMin")
    brand_quality_max: float | None = Field(default=None, alias="brandQualityMax")
    #: What relaxation did, in search's shape (``rounds`` is 0 when page 1
    #: needed none). ``None`` with ``relax=False``.
    relaxation: ProgrammaticProductSearchRelaxation | None = None
    limit: int


class ProgrammaticMoreLikeThisResponse(_ResponseModel):
    #: The resolved ``source``; ``None`` when the request sent ``sources``.
    source: ProgrammaticMoreLikeThisSourceResponse | None = None
    #: The resolved ``sources``, in request order; ``None`` unless the request
    #: sent ``sources``.
    sources: list[ProgrammaticMoreLikeThisSourceResponse] | None = None
    #: The image source's identity; ``None`` for product sources.
    source_image: ProgrammaticMoreLikeThisSourceImageResponse | None = Field(
        default=None,
        alias="sourceImage",
    )
    #: How an image source was resolved (``"image_query_generation"`` or
    #: ``"cached_image_query"``); ``None`` for product sources.
    resolution: str | None = None
    items: list[MerchantProductListItem] = Field(default_factory=list)
    next_cursor: str | None = Field(default=None, alias="nextCursor")
    effective_query: ProgrammaticMoreLikeThisEffectiveQuery | None = Field(
        default=None,
        alias="effectiveQuery",
    )
    #: Server-generated id for this execution, matching ``X-Request-ID``.
    request_id: str | None = Field(default=None, alias="requestId")


class AttributeValue(_ResponseModel):
    name: str
    handle: str


EnrichmentAttributeValue = AttributeValue


class Attribute(_ResponseModel):
    handle: str
    name: str
    values: list[EnrichmentAttributeValue] = Field(default_factory=list)


EnrichmentAttribute = Attribute


class BrandView(_ResponseModel):
    name: str
    slug: str | None = None
    url: str | None = None
    description: str | None = None


class ColorView(_ResponseModel):
    label: str
    swatch_url: str | None = Field(default=None, alias="swatchUrl")
    hex_code: str | None = Field(default=None, alias="hexCode")


ProductColor = ColorView


class CategoryView(_ResponseModel):
    name: str
    url: str | None = None


class RatingView(_ResponseModel):
    average: float | None = None
    count: int | None = None


class AudienceView(_ResponseModel):
    genders: list[str] = Field(default_factory=list)
    age_groups: list[str] = Field(default_factory=list, alias="ageGroups")


class BreadcrumbView(_ResponseModel):
    name: str
    #: The item's ``url``, else its schema.org ``@id``.
    url: str | None = None


class PromotionView(_ResponseModel):
    description: str | None = None
    code: str | None = None


class ReviewView(_ResponseModel):
    author: str | None = None
    rating: float | None = None
    rating_count: int | None = Field(default=None, alias="ratingCount")
    #: Schema.org type of the review's rating: ``"Rating"`` or
    #: ``"AggregateRating"``.
    rating_type: str | None = Field(default=None, alias="ratingType")
    body: str | None = None
    published_at: datetime | None = Field(default=None, alias="publishedAt")


class VideoView(_ResponseModel):
    #: ``content_url``, else ``embed_url``.
    url: str | None = None
    #: Schema.org ``contentUrl``: the media file.
    content_url: str | None = Field(default=None, alias="contentUrl")
    #: Schema.org ``embedUrl``: the embeddable player.
    embed_url: str | None = Field(default=None, alias="embedUrl")
    thumbnail_url: str | None = Field(default=None, alias="thumbnailUrl")
    name: str | None = None


class ProductDetailsView(_ResponseModel):
    materials: list[str] = Field(default_factory=list)
    fit: list[str] = Field(default_factory=list)
    dimensions: str | None = None
    patterns: list[str] = Field(default_factory=list)


class IdentifiersView(_ResponseModel):
    product_id: str | None = Field(default=None, alias="productId")
    gtin: str | None = None
    product_group_id: str | None = Field(default=None, alias="productGroupId")


class MerchantVariantView(_ResponseModel):
    sku: str | None = None
    product_url: str | None = Field(default=None, alias="productUrl")
    color: ProductColor | None = None
    size: str | None = None
    in_stock: bool | None = Field(default=None, alias="inStock")
    image_url: str | None = Field(default=None, alias="imageUrl")
    variant_uuid: str | None = Field(default=None, alias="variantUuid")
    options: dict[str, str] = Field(default_factory=dict)
    primary_image: ProductImage | None = Field(default=None, alias="primaryImage")
    images: list[ProductImage] = Field(default_factory=list)
    #: Schema.org ItemAvailability term of the variant's offer, e.g.
    #: ``"InStock"``, ``"PreOrder"``, ``"BackOrder"``.
    availability: str | None = None
    #: SKU on the variant's offer; ``sku`` is the variant's own identifier.
    offer_sku: str | None = Field(default=None, alias="offerSku")
    #: This variant's price: its sale price when it has one.
    current_price: float | None = Field(default=None, alias="currentPrice")
    #: This variant's list or regular price, when stated.
    original_price: float | None = Field(default=None, alias="originalPrice")
    #: ISO 4217 currency of this variant's prices.
    currency: str | None = None


class AdditionalAttributeView(_ResponseModel):
    """One merchant-stated name/value pair."""

    name: str
    value: str | float


class CanonicalBrandEnrichment(_ResponseModel):
    facet_origin_country: str | None = None
    facet_price_tier: str | None = None
    facet_target_audience: str | None = None
    facet_style_identity: list[str] | None = None
    facet_sustainability: list[str] | None = None
    facet_brand_ethics: list[str] | None = None
    facet_brand_inclusivity: list[str] | None = None
    facet_brand_cultural_anchors: list[str] | None = None
    facet_key_people_names: list[str] | None = None
    facet_key_people_nationalities: list[str] | None = None
    facet_brand_hype_cycle_stage: list[str] | None = None
    brand_quality_score: float | None = None
    domain: str | None = None
    founded_year: int | None = None
    directory_subheading: str | None = None
    brand_description: str | None = None
    brand_positioning: str | None = None
    occasion_fit: str | None = None
    brand_craft_production: str | None = None
    brand_accessibility_index: str | None = None
    brand_community_perception: str | None = None
    brand_popularity_level: str | None = None
    brand_popularity_trend_direction: str | None = None
    brand_quality_justification: str | None = None


class CanonicalBrand(_ResponseModel):
    brand_uuid: str
    brand_name: str
    brand_slug: str | None = None
    brand_synonyms: list[str] | None = None
    brand_enrichment: CanonicalBrandEnrichment | None = None


class ProductEnrichment(_ResponseModel):
    all_colors: list[EnrichmentColor] | None = None
    product_type: str | None = Field(default=None, alias="type")
    type_synonyms: list[str] | None = None
    tags: list[str] | None = None
    styles: list[str] | None = None
    image_with_single_product: bool | None = None
    gender: Gender | str | None = None
    is_activewear: bool | None = None
    age_groups: list[AgeGroup | str] | None = None
    color: list[str] | None = None
    color_family: list[ColorFamily | str] | None = None
    category_path: list[str] | None = None
    attributes: dict[str, list[str]] | None = None
    attribute_handles: dict[str, list[str]] | None = None
    structured_attributes: list[EnrichmentAttribute] | None = None
    brand_id: str | None = None
    canonical_brand: CanonicalBrand | None = None
    summary: str | None = None


class MerchantProductImageMetadataView(_ResponseModel):
    """One product image: source URL, Octogen-hosted copy, and display metadata.

    ``url`` is the merchant source; ``cdn_url`` is the hosted copy — prefer it
    and fall back to ``url``.
    """

    url: str
    cdn_url: str | None = Field(default=None, alias="cdnUrl")
    width: int | None = None
    height: int | None = None
    size_bytes: int | None = Field(default=None, alias="sizeBytes")
    mime_type: str | None = Field(default=None, alias="mimeType")


# Product schema names are aliases so existing imports and model identity stay stable.
MerchantProvidedAttribute = AdditionalAttributeView
ProductAudience = AudienceView
ProductBrand = BrandView
ProductBreadcrumb = BreadcrumbView
ProductCategory = CategoryView
ProductIdentifiers = IdentifiersView
ProductImage = MerchantProductImageMetadataView
ProductAvailableOptions = _contract.ProductAvailableOptions
ProductOptionLink = _contract.ProductOptionLink
ProductPriceRange = _contract.ProductPriceRange
ProductPromotion = PromotionView
ProductRatingSummary = RatingView
ProductReview = ReviewView
ProductSpecifications = ProductDetailsView
ProductVariant = MerchantVariantView
ProductVideo = VideoView


class ProductOptionValue(BaseModel):
    """Legacy per-value option. Read ProductOptionLink for scoped selections."""

    model_config = ConfigDict(extra="allow", populate_by_name=True)

    value: str
    product_uuid: str | None = Field(default=None, alias="productUuid")


class MerchantProductListItem(_ResponseModel):
    uuid: str
    product_group_uuid: str | None = Field(default=None, alias="productGroupUuid")
    selected_options: dict[str, str] | None = Field(
        default=None, alias="selectedOptions"
    )
    available_options: ProductAvailableOptions | None = Field(
        default=None, alias="availableOptions"
    )
    price_range: ProductPriceRange | None = Field(default=None, alias="priceRange")
    catalog_key: str | None = Field(default=None, alias="catalogKey")
    product_url: str = Field(alias="productUrl")
    title: str | None = None
    brand: ProductBrand | None = None
    current_price: float | None = Field(default=None, alias="currentPrice")
    original_price: float | None = Field(default=None, alias="originalPrice")
    #: Deprecated: primary image CDN URL, kept populated during migration.
    #: Read ``primary_image`` instead.
    image_url: str | None = Field(default=None, alias="imageUrl")
    primary_image: ProductImage | None = Field(default=None, alias="primaryImage")
    images: list[ProductImage] = Field(default_factory=list)
    rating: ProductRatingSummary | None = None
    is_active: bool = Field(default=True, alias="isActive")
    raw_score: float | None = Field(default=None, alias="rawScore")
    display_match_score: int | None = Field(default=None, alias="displayMatchScore")
    updated_at: datetime | None = Field(default=None, alias="updatedAt")
    # Card fields on search and more-like-this results; ``None`` when the
    # product does not carry them or the server predates them.
    #: ISO 4217 currency of the prices; ``None`` when unknown or mixed.
    currency: str | None = None
    #: Product-family availability, not a particular color's or size's stock.
    in_stock: bool | None = Field(default=None, alias="inStock")
    #: Product-family color labels; the linked variant may differ.
    colors: list[str] | None = None
    sizes: list[str] | None = None
    #: ``"male"``, ``"female"`` or ``"unisex"``; ``None`` when unknown or
    #: when several are listed. Typed open so a new value never fails parsing.
    gender: str | None = None
    #: Taxonomy category path, root first, in the names the
    #: ``category_path.depth_N`` facets accept.
    category_path: list[str] | None = Field(default=None, alias="categoryPath")
    catalog_display_name: str | None = Field(default=None, alias="catalogDisplayName")


ProductSummary = MerchantProductListItem


class MerchantProductListPage(_ResponseModel):
    items: list[ProductSummary] = Field(default_factory=list)
    next_cursor: str | None = Field(default=None, alias="nextCursor")


class ProgrammaticProductSearchItem(MerchantProductListItem):
    """One ``search_products`` result: a product summary plus search-only detail."""

    #: Taxonomy attribute values keyed by attribute handle, such as
    #: ``{"material": ["material__suede"]}``. Only with ``include=["attributes"]``.
    attributes: dict[str, list[str]] | None = None
    #: Primary photo color, when available on a routed look.
    primary_color: ProgrammaticProductSearchPrimaryColor | None = Field(
        default=None, alias="primaryColor"
    )


class ProgrammaticProductSearchPage(MerchantProductListPage):
    """One page of ``search_products`` results."""

    items: list[ProgrammaticProductSearchItem] = Field(default_factory=list)
    request_id: str | None = Field(default=None, alias="requestId")
    #: How many products match ``effective_query``'s filters and bounds before
    #: paging: exact when ``relation`` is ``"eq"``, a lower bound when ``"gte"``.
    total: ProgrammaticProductSearchTotal | None = None
    #: The search that actually ran. Present on every response; servers that
    #: predate it send it only with ``debug=True``.
    effective_query: ProgrammaticProductSearchEffectiveQuery | None = Field(
        default=None,
        alias="effectiveQuery",
    )


class MerchantProductView(ProductSummary):
    uuid: str | None
    is_active: bool | None = Field(default=None, alias="isActive")
    currency: str | None = None
    description: str | None = None
    in_stock: bool | None = Field(default=None, alias="inStock")
    categories: list[ProductCategory] = Field(default_factory=list)
    sizes: list[str] = Field(default_factory=list)
    colors: list[ProductColor] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    variants: list[ProductVariant] = Field(default_factory=list)
    details: ProductSpecifications = Field(default_factory=ProductSpecifications)
    audience: ProductAudience | None = None
    identifiers: ProductIdentifiers = Field(default_factory=ProductIdentifiers)
    breadcrumbs: list[ProductBreadcrumb] = Field(default_factory=list)
    promotions: list[ProductPromotion] = Field(default_factory=list)
    reviews: list[ProductReview] = Field(default_factory=list)
    videos: list[ProductVideo] = Field(default_factory=list)
    enrichment: ProductEnrichment | None = None
    #: Schema.org ItemAvailability term the product's own offer states, e.g.
    #: ``"PreOrder"``. ``in_stock`` is the rollup over the variants.
    availability: str | None = None
    #: Schema.org OfferItemCondition term, e.g. ``"NewCondition"``.
    item_condition: str | None = Field(default=None, alias="itemCondition")
    #: SKU on the product's own offer.
    offer_sku: str | None = Field(default=None, alias="offerSku")
    #: Language of the title and description, e.g. ``"en-US"``.
    language_code: str | None = Field(default=None, alias="languageCode")
    #: Merchant-stated name/value pairs in the merchant's order; a name with
    #: several values repeats. Distinct from ``enrichment.attributes``.
    additional_attributes: list[MerchantProvidedAttribute] = Field(
        default_factory=list, alias="additionalAttributes"
    )


ProductDetail = MerchantProductView


# Response enums are open — `Literal[...] | str` — so a value the server adds
# after this SDK was released parses instead of failing the whole response.
class ProductResolutionMetadata(_ResponseModel):
    completeness: Literal["complete", "partial"] | str
    method: (
        Literal[
            "json_ld", "open_graph", "html_meta", "resolved_url", "catalog_extractor"
        ]
        | str
    )
    rendered: bool | None = None
    missing_fields: list[str] | None = Field(
        default_factory=list, alias="missingFields"
    )


class MerchantProductUrlLookupResponse(_ResponseModel):
    request_id: str | None = Field(default=None, alias="requestId")
    source: Literal["indexed", "on_demand", "client_html"] | str
    catalog_key: str | None = Field(default=None, alias="catalogKey")
    catalog_display_name: str | None = Field(default=None, alias="catalogDisplayName")
    source_base_url: str | None = Field(default=None, alias="sourceBaseUrl")
    product: ProductDetail
    requested_url: str | None = Field(default=None, alias="requestedUrl")
    resolved_url: str | None = Field(default=None, alias="resolvedUrl")
    normalized_url: str | None = Field(default=None, alias="normalizedUrl")
    canonical_url: str | None = Field(default=None, alias="canonicalUrl")
    resolution: ProductResolutionMetadata | None = None
    cache_status: Literal["hit", "miss", "refresh"] | str | None = Field(
        default=None,
        alias="cacheStatus",
    )
    #: Which index probe resolved the URL (``exact``, ``loose``,
    #: ``learned_alias:<rule_id>``, …). Informational; values may be extended.
    #: ``None`` for on-demand results.
    matched_via: str | None = Field(default=None, alias="matchedVia")
    warnings: list[str] | None = Field(default_factory=list)


class ProductRetrieveResult(_ResponseModel):
    """One product id read back by ``retrieve_product`` / ``retrieve_products``.

    ``not_found`` covers an unknown id, a product that left the index, and a
    product outside your key's catalog access; the three look the same. A
    found product that is no longer offered still comes back, with
    ``is_active=False`` and ``last_deactivated_at``.
    """

    #: The id you sent, in canonical lowercase form.
    requested_uuid: str = Field(alias="requestedUuid")
    status: Literal["found", "not_found"] | str
    #: The product's current id. Differs from ``requested_uuid`` when you sent
    #: an older id for the same product; store this one.
    uuid: str | None = None
    catalog_key: str | None = Field(default=None, alias="catalogKey")
    catalog_display_name: str | None = Field(default=None, alias="catalogDisplayName")
    source_base_url: str | None = Field(default=None, alias="sourceBaseUrl")
    is_active: bool | None = Field(default=None, alias="isActive")
    last_deactivated_at: datetime | None = Field(
        default=None, alias="lastDeactivatedAt"
    )
    product: ProductDetail | None = None


class ProductRetrieveBatchResponse(_ResponseModel):
    """``retrieve_products`` results: one per requested id, in request order."""

    results: list[ProductRetrieveResult]


class ProductMarkdownLookupResult(_ResponseModel):
    """A product rendered as Markdown, with the identity headers that name it.

    Returned by :meth:`OctogenClient.lookup_product_markdown`. Each header
    field is ``None`` when the response omits it.
    """

    markdown: str
    #: ``x-request-id``
    request_id: str | None = None
    #: ``x-octogen-product-uuid``
    product_uuid: str | None = None
    #: ``x-octogen-catalog``: the catalog key the product came from.
    catalog: str | None = None
    #: ``x-octogen-matched-via``: as ``MerchantProductUrlLookupResponse.matched_via``.
    matched_via: str | None = None
    #: ``x-octogen-normalized-url``
    normalized_url: str | None = None


class ValidationErrorModel(_ResponseModel):
    loc: list[str | int]
    msg: str
    type: str


class HTTPValidationError(_ResponseModel):
    detail: list[ValidationErrorModel] | None = None


# ── Coverage URL Lists (/v1/coverage/url-lists) ──────────────────────────────


class CoverageUrlListCreateRequest(_RequestModel):
    """Body for ``POST /v1/coverage/url-lists``."""

    name: str = Field(min_length=1, max_length=80)


class CoverageUrlsRequest(_RequestModel):
    """Shared body for the URL mutations and the membership check."""

    urls: list[str] = Field(min_length=1, max_length=1000)


class CoverageUrlListBigQuery(_ResponseModel):
    """BigQuery resources of an active URL list; ``last_exported_at`` /
    ``last_row_count`` stay ``None`` until the first daily export lands."""

    exchange_id: str = Field(alias="exchangeId")
    listing_id: str = Field(alias="listingId")
    shared_dataset_id: str = Field(alias="sharedDatasetId")
    view_id: str = Field(alias="viewId")
    last_exported_at: datetime | None = Field(default=None, alias="lastExportedAt")
    last_row_count: int | None = Field(default=None, alias="lastRowCount")
    reader_count: int = Field(alias="readerCount")


class CoverageUrlList(_ResponseModel):
    """The URL List object. ``big_query`` is ``None`` while the list is
    provisioning."""

    url_list_id: str = Field(alias="urlListId")
    name: str
    status: Literal["provisioning", "active", "delete_pending"] | str
    url_count: int = Field(alias="urlCount")
    big_query: CoverageUrlListBigQuery | None = Field(default=None, alias="bigQuery")
    created_at: datetime = Field(alias="createdAt")
    updated_at: datetime = Field(alias="updatedAt")


class CoverageUrlListPage(_ResponseModel):
    items: list[CoverageUrlList]
    next_cursor: str | None = Field(default=None, alias="nextCursor")


class CoverageAcceptedUrl(_ResponseModel):
    url: str
    normalized_url: str = Field(alias="normalizedUrl")


class CoverageRejectedUrl(_ResponseModel):
    url: str
    code: str
    message: str


class CoverageUrlMutationResponse(_ResponseModel):
    """Per-URL outcomes of an add/remove call. ``url_count`` is the list's
    total size after the mutation, not the size of the request."""

    accepted: list[CoverageAcceptedUrl]
    rejected: list[CoverageRejectedUrl]
    url_count: int = Field(alias="urlCount")
    request_id: str = Field(alias="requestId")


class CoverageContainsResult(_ResponseModel):
    url: str
    normalized_url: str = Field(alias="normalizedUrl")
    present: bool
    added_at: datetime | None = Field(default=None, alias="addedAt")


class CoverageContainsResponse(_ResponseModel):
    results: list[CoverageContainsResult]


class CoverageUrlListUrl(_ResponseModel):
    url: str
    normalized_url: str = Field(alias="normalizedUrl")
    added_at: datetime = Field(alias="addedAt")


class CoverageUrlListUrlsPage(_ResponseModel):
    items: list[CoverageUrlListUrl]
    next_cursor: str | None = Field(default=None, alias="nextCursor")
