"""Generated from the published Octogen ``/v1`` contract. Do not edit.

Regenerate with ``npm run codegen`` (or ``uv run --project sdks/python --frozen
python tools/codegen/generate.py``). The snapshot lives in
``tests/fixtures/openapi/platform-v1.json``.

Only types are generated. The method layer in :mod:`octogen_ai_sdk.client` is
hand-written; these models are what it validates against.
"""

from __future__ import annotations
from pydantic import AwareDatetime, BaseModel, ConfigDict, Field, RootModel
from typing import Any, Literal
from uuid import UUID


class AdditionalAttributeView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    name: str = Field(..., title="Name")
    value: str | float = Field(..., title="Value")


class AttributeValue(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    handle: str = Field(..., title="Handle")
    name: str = Field(..., title="Name")


class AudienceView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    age_groups: list[str] | None = Field([], alias="ageGroups", title="Agegroups")
    genders: list[str] | None = Field([], title="Genders")


class BrandArticleView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    date: str = Field(
        ...,
        description="Source publication date, preserving precision (for example Month YYYY).",
        title="Date",
    )
    publication: str = Field(..., title="Publication")
    summary: str = Field(..., title="Summary")
    thumbnail_url: str | None = Field(None, alias="thumbnailUrl", title="Thumbnailurl")
    title: str = Field(..., title="Title")
    url: str = Field(..., title="Url")


class BrandCatalog(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalog: str = Field(..., description="Catalog key.", title="Catalog")
    catalog_display_name: str = Field(
        ...,
        alias="catalogDisplayName",
        description="Human-readable display name for the catalog.",
        title="Catalogdisplayname",
    )
    hosts: list[str] = Field(
        ...,
        description="Normalized hosts the catalog serves, each usable with `GET /v1/stores/{domain}`.",
        title="Hosts",
    )
    product_count: int = Field(
        ...,
        alias="productCount",
        description="Distinct active product URLs of this brand in the catalog.",
        title="Productcount",
    )


class BrandDirectoryEntry(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_name: str = Field(
        ...,
        alias="brandName",
        description="Canonical name of the brand.",
        title="Brandname",
    )
    brand_slug: str | None = Field(
        None,
        alias="brandSlug",
        description="Canonical slug for the brand.",
        title="Brandslug",
    )


class BrandDirectoryResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    entries: list[BrandDirectoryEntry] = Field(
        ...,
        description="Every canonical brand entry, sorted by brand name.",
        title="Entries",
    )
    total: int = Field(
        ..., description="Total number of directory entries.", title="Total"
    )


class BrandTopCategoryView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    category_level: int = Field(
        ...,
        alias="categoryLevel",
        description="Depth level of the category in the taxonomy.",
        title="Categorylevel",
    )
    category_name: str = Field(
        ...,
        alias="categoryName",
        description="Name of the category.",
        title="Categoryname",
    )


class BrandView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    description: str | None = Field(None, title="Description")
    name: str = Field(..., title="Name")
    slug: str | None = Field(None, title="Slug")
    url: str | None = Field(None, title="Url")


class BreadcrumbView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    name: str = Field(..., title="Name")
    url: str | None = Field(
        None,
        description="Link of the breadcrumb item: its `url`, else its schema.org `@id`.",
        title="Url",
    )


class CanonicalBrandEnrichment(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_accessibility_index: str | None = Field(
        None, title="Brand Accessibility Index"
    )
    brand_community_perception: str | None = Field(
        None, title="Brand Community Perception"
    )
    brand_craft_production: str | None = Field(None, title="Brand Craft Production")
    brand_description: str | None = Field(None, title="Brand Description")
    brand_popularity_level: str | None = Field(None, title="Brand Popularity Level")
    brand_popularity_trend_direction: str | None = Field(
        None, title="Brand Popularity Trend Direction"
    )
    brand_positioning: str | None = Field(None, title="Brand Positioning")
    brand_quality_justification: str | None = Field(
        None, title="Brand Quality Justification"
    )
    brand_quality_score: float | None = Field(None, title="Brand Quality Score")
    directory_subheading: str | None = Field(None, title="Directory Subheading")
    domain: str | None = Field(None, title="Domain")
    facet_brand_cultural_anchors: list[str] | None = Field(
        None, title="Facet Brand Cultural Anchors"
    )
    facet_brand_ethics: list[str] | None = Field(None, title="Facet Brand Ethics")
    facet_brand_hype_cycle_stage: list[str] | None = Field(
        None, title="Facet Brand Hype Cycle Stage"
    )
    facet_brand_inclusivity: list[str] | None = Field(
        None, title="Facet Brand Inclusivity"
    )
    facet_key_people_names: list[str] | None = Field(
        None, title="Facet Key People Names"
    )
    facet_key_people_nationalities: list[str] | None = Field(
        None, title="Facet Key People Nationalities"
    )
    facet_origin_country: str | None = Field(None, title="Facet Origin Country")
    facet_price_tier: str | None = Field(None, title="Facet Price Tier")
    facet_style_identity: list[str] | None = Field(None, title="Facet Style Identity")
    facet_sustainability: list[str] | None = Field(None, title="Facet Sustainability")
    facet_target_audience: str | None = Field(None, title="Facet Target Audience")
    founded_year: int | None = Field(None, title="Founded Year")
    occasion_fit: str | None = Field(None, title="Occasion Fit")


class CategoryView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    name: str = Field(..., title="Name")
    url: str | None = Field(None, title="Url")


class ColorView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    hex_code: str | None = Field(None, alias="hexCode", title="Hexcode")
    label: str = Field(..., title="Label")
    swatch_url: str | None = Field(None, alias="swatchUrl", title="Swatchurl")


class CoverageAcceptedUrl(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    normalized_url: str = Field(..., alias="normalizedUrl", title="Normalizedurl")
    url: str = Field(..., title="Url")


class CoverageContainsResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    added_at: AwareDatetime | None = Field(..., alias="addedAt", title="Addedat")
    normalized_url: str = Field(..., alias="normalizedUrl", title="Normalizedurl")
    present: bool = Field(..., title="Present")
    url: str = Field(..., title="Url")


class CoverageRejectedUrl(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    code: str = Field(..., title="Code")
    message: str = Field(..., title="Message")
    url: str = Field(..., title="Url")


class CoverageUrlListBigQuery(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    exchange_id: str = Field(..., alias="exchangeId", title="Exchangeid")
    last_exported_at: AwareDatetime | None = Field(
        ..., alias="lastExportedAt", title="Lastexportedat"
    )
    last_row_count: int | None = Field(..., alias="lastRowCount", title="Lastrowcount")
    listing_id: str = Field(..., alias="listingId", title="Listingid")
    reader_count: int = Field(..., alias="readerCount", title="Readercount")
    shared_dataset_id: str = Field(
        ..., alias="sharedDatasetId", title="Shareddatasetid"
    )
    view_id: str = Field(..., alias="viewId", title="Viewid")


class CoverageUrlListCreateRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    name: str = Field(
        ...,
        description="List name, unique among your live (provisioning/active) lists. Surrounding whitespace is trimmed. The name is released when a list is deleted.",
        title="Name",
    )


class CoverageUrlListUrl(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    added_at: AwareDatetime = Field(..., alias="addedAt", title="Addedat")
    normalized_url: str = Field(..., alias="normalizedUrl", title="Normalizedurl")
    url: str = Field(..., title="Url")


class CoverageUrlListUrlsResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    items: list[CoverageUrlListUrl] = Field(..., title="Items")
    next_cursor: str | None = Field(..., alias="nextCursor", title="Nextcursor")


class CoverageUrlMutationResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    accepted: list[CoverageAcceptedUrl] = Field(..., title="Accepted")
    rejected: list[CoverageRejectedUrl] = Field(..., title="Rejected")
    request_id: str = Field(..., alias="requestId", title="Requestid")
    url_count: int = Field(..., alias="urlCount", title="Urlcount")


class CoverageUrlsRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    urls: list[str] = Field(
        ...,
        description="Product URLs, each at most 2,048 characters. Each entry must be an http(s) URL with a dotted hostname; invalid entries are rejected per-URL, not as a request error.",
        title="Urls",
    )


class DomainFieldValue(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    count: int = Field(
        ..., description="Approximate number of products with the value.", title="Count"
    )
    label: str = Field(..., description="Human-readable value label.", title="Label")
    value: str = Field(
        ...,
        description="Canonical search value: pass it with the field `name` as a `/v1/products/search` facet.",
        title="Value",
    )


class EnrichmentAttributeValue(AttributeValue):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class EnrichmentColor(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    color: (
        Literal[
            "aliceblue",
            "antiquewhite",
            "aqua",
            "aquamarine",
            "azure",
            "beige",
            "bisque",
            "black",
            "blanchedalmond",
            "blue",
            "blueviolet",
            "bronze",
            "brown",
            "burlywood",
            "cadetblue",
            "chartreuse",
            "chocolate",
            "coral",
            "cornflowerblue",
            "cornsilk",
            "crimson",
            "cyan",
            "darkblue",
            "darkcyan",
            "darkgoldenrod",
            "darkgray",
            "darkgreen",
            "darkgrey",
            "darkkhaki",
            "darkmagenta",
            "darkolivegreen",
            "darkorange",
            "darkorchid",
            "darkred",
            "darksalmon",
            "darkseagreen",
            "darkslateblue",
            "darkslategray",
            "darkslategrey",
            "darkturquoise",
            "darkviolet",
            "deeppink",
            "deepskyblue",
            "dimgray",
            "dimgrey",
            "dodgerblue",
            "firebrick",
            "floralwhite",
            "forestgreen",
            "fuchsia",
            "gainsboro",
            "ghostwhite",
            "gold",
            "goldenrod",
            "gray",
            "green",
            "greenyellow",
            "grey",
            "honeydew",
            "hotpink",
            "indianred",
            "indigo",
            "ivory",
            "khaki",
            "lavender",
            "lavenderblush",
            "lawngreen",
            "lemonchiffon",
            "lightblue",
            "lightcoral",
            "lightcyan",
            "lightgoldenrodyellow",
            "lightgray",
            "lightgreen",
            "lightgrey",
            "lightpink",
            "lightsalmon",
            "lightseagreen",
            "lightskyblue",
            "lightslategray",
            "lightslategrey",
            "lightsteelblue",
            "lightyellow",
            "lime",
            "limegreen",
            "linen",
            "magenta",
            "maroon",
            "mediumaquamarine",
            "mediumblue",
            "mediumorchid",
            "mediumpurple",
            "mediumseagreen",
            "mediumslateblue",
            "mediumspringgreen",
            "mediumturquoise",
            "mediumvioletred",
            "midnightblue",
            "mintcream",
            "mistyrose",
            "multi",
            "moccasin",
            "navajowhite",
            "navy",
            "oldlace",
            "olive",
            "olivedrab",
            "orange",
            "orangered",
            "orchid",
            "palegoldenrod",
            "palegreen",
            "paleturquoise",
            "palevioletred",
            "papayawhip",
            "peachpuff",
            "peru",
            "pink",
            "plum",
            "powderblue",
            "purple",
            "rebeccapurple",
            "red",
            "rosybrown",
            "royalblue",
            "saddlebrown",
            "salmon",
            "sandybrown",
            "seagreen",
            "seashell",
            "sienna",
            "silver",
            "skyblue",
            "slateblue",
            "slategray",
            "slategrey",
            "snow",
            "springgreen",
            "steelblue",
            "tan",
            "teal",
            "thistle",
            "tomato",
            "turquoise",
            "violet",
            "wheat",
            "white",
            "whitesmoke",
            "yellow",
            "yellowgreen",
        ]
        | str
    ) = Field(..., description="Specific color.", title="ColorName")
    color_family: (
        Literal[
            "Pink",
            "Red",
            "Orange",
            "Brown",
            "Yellow",
            "Green",
            "Blue",
            "Purple",
            "White",
            "Gray",
            "Black",
            "Multicolor",
        ]
        | str
    ) = Field(..., description="Family of the color.", title="ColorFamily")
    is_primary: bool | None = Field(
        False,
        description="Whether this is the product's main color.",
        title="Is Primary",
    )
    share: float | None = Field(
        None,
        description="Share of the product this color covers in its photo (0-1); null when unknown.",
        title="Share",
    )


class Facet(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    name: str = Field(
        ...,
        description="Canonical facet name: gender, age_groups, product_type, brand_name, brand_slug, raw_brand_name, color, color_family, is_activewear, styles, tags, category_path.depth_0 through category_path.depth_6, a brand profile facet such as brand_origin_country, or a taxonomy attribute handle such as fit. The attribute named color is attribute_facets.color. Unknown names are rejected.",
        title="Name",
    )
    values: list[str] = Field(
        ...,
        description="Values to match; a product matches when it has ANY of them. Values may contain spaces. For styles and tags use exact, case-sensitive product enrichment phrases from facet counts (e.g. minimalist or pleated front). These are separate from the style taxonomy attribute and brand_style_identity. Taxonomy attribute values may omit the attribute prefix: temple_color=gold means temple_color__gold. color takes one of 150 shade names: aliceblue, antiquewhite, aqua, aquamarine, azure, beige, bisque, black, blanchedalmond, blue, blueviolet, bronze, brown, burlywood, cadetblue, chartreuse, chocolate, coral, cornflowerblue, cornsilk, crimson, cyan, darkblue, darkcyan, darkgoldenrod, darkgray, darkgreen, darkgrey, darkkhaki, darkmagenta, darkolivegreen, darkorange, darkorchid, darkred, darksalmon, darkseagreen, darkslateblue, darkslategray, darkslategrey, darkturquoise, darkviolet, deeppink, deepskyblue, dimgray, dimgrey, dodgerblue, firebrick, floralwhite, forestgreen, fuchsia, gainsboro, ghostwhite, gold, goldenrod, gray, green, greenyellow, grey, honeydew, hotpink, indianred, indigo, ivory, khaki, lavender, lavenderblush, lawngreen, lemonchiffon, lightblue, lightcoral, lightcyan, lightgoldenrodyellow, lightgray, lightgreen, lightgrey, lightpink, lightsalmon, lightseagreen, lightskyblue, lightslategray, lightslategrey, lightsteelblue, lightyellow, lime, limegreen, linen, magenta, maroon, mediumaquamarine, mediumblue, mediumorchid, mediumpurple, mediumseagreen, mediumslateblue, mediumspringgreen, mediumturquoise, mediumvioletred, midnightblue, mintcream, mistyrose, multi, moccasin, navajowhite, navy, oldlace, olive, olivedrab, orange, orangered, orchid, palegoldenrod, palegreen, paleturquoise, palevioletred, papayawhip, peachpuff, peru, pink, plum, powderblue, purple, rebeccapurple, red, rosybrown, royalblue, saddlebrown, salmon, sandybrown, seagreen, seashell, sienna, silver, skyblue, slateblue, slategray, slategrey, snow, springgreen, steelblue, tan, teal, thistle, tomato, turquoise, violet, wheat, white, whitesmoke, yellow, yellowgreen. color_family takes one of 12 families: pink, red, orange, brown, yellow, green, blue, purple, white, gray, black, multicolor. Any other value for these two facets is rejected. GET /v1/taxonomy/colors returns the same values, with each shade's family.",
        title="Values",
    )


class IdentifiersView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    gtin: str | None = Field(None, title="Gtin")
    product_group_id: str | None = Field(
        None, alias="productGroupId", title="Productgroupid"
    )
    product_id: str | None = Field(None, alias="productId", title="Productid")


class MeKey(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    id: str = Field(
        ..., description="Key id (the middle segment of the API key).", title="Id"
    )
    prefix: str | None = Field(
        None,
        description="Non-secret display prefix, e.g. `octo_live_3f9c1a2b4d`. Safe to print and log: the secret segment of the key is never included. `null` only when the key's metadata row cannot be read.",
        title="Prefix",
    )
    source: str | None = Field(
        None,
        description="How the key was created (`ui`, `coding_agent`, `id_jag`, or `ui_session`). **Omitted entirely** — not `null` — while the backing column does not exist yet (agent-onboarding plan Phase 2). Treat an absent field as *unknown*, never as *no source*.",
        title="Source",
    )


class MeOrganization(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    id: str = Field(..., description="Octogen organization id (a UUID).", title="Id")
    name: str = Field(
        ..., description="Human-readable organization name.", title="Name"
    )
    slug: str = Field(..., description="URL-safe organization slug.", title="Slug")
    type: Literal["merchant", "catalog_partner"] | str = Field(
        ...,
        description="Organization type. `catalog_partner` (labelled *Developer* in the Platform UI) keys use `/v1`. `merchant` keys use `/merchant/v1`, whose product routes read only the organization's own, stewarded and granted catalogs. Each API refuses the other type's keys with `403 api_key_org_type_forbidden`.",
        title="Type",
    )


class MeQuotas(BaseModel):
    pass
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )


class MeRateLimit(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    limit: int = Field(
        ..., description="Requests allowed per window for this caller.", title="Limit"
    )
    remaining: int = Field(
        ..., description="Tokens left in the bucket right now.", title="Remaining"
    )
    reset_at: AwareDatetime = Field(
        ...,
        alias="resetAt",
        description="When the bucket is fully refilled (UTC, RFC 3339).",
        title="Resetat",
    )


class MeResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    key: MeKey | None = Field(
        None, description="The calling API key; `null` for a super admin."
    )
    organization: MeOrganization | None = Field(
        None, description="The credential's organization; `null` for a super admin."
    )
    principal: Literal["api_key", "super_admin"] | str = Field(
        ...,
        description="Which credential kind authenticated this request.",
        title="Principal",
    )
    quotas: MeQuotas | None = Field(
        None,
        description="Resource quotas for the organization; `null` for a super admin.",
    )
    rate_limit: MeRateLimit | None = Field(
        None,
        alias="rateLimit",
        description="Current rate-limit posture; `null` when the limiter is off.",
    )


class MerchantProductImageMetadataView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    cdn_url: str | None = Field(
        None,
        alias="cdnUrl",
        description="Octogen-hosted CDN copy of this image, or null when no hosted copy exists yet. Prefer it and fall back to url.",
        title="Cdnurl",
    )
    height: int | None = Field(
        None, description="Pixel height of the hosted image.", title="Height"
    )
    mime_type: str | None = Field(
        None,
        alias="mimeType",
        description="Image format of the hosted copy (predominantly image/webp).",
        title="Mimetype",
    )
    size_bytes: int | None = Field(
        None,
        alias="sizeBytes",
        description="File size of the hosted image in bytes.",
        title="Sizebytes",
    )
    url: str = Field(
        ...,
        description="Original image URL on the merchant storefront. Always present.",
        title="Url",
    )
    width: int | None = Field(
        None, description="Pixel width of the hosted image.", title="Width"
    )


class MerchantProvidedAttribute(AdditionalAttributeView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class MerchantVariantView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    availability: str | None = Field(
        None,
        description="Schema.org ItemAvailability term of the variant's offer, e.g. `InStock`, `OutOfStock`, `PreOrder`, `BackOrder`; null when unstated or not a schema.org term.",
        title="Availability",
    )
    color: ColorView | None = None
    currency: str | None = Field(
        None,
        description="ISO 4217 currency of this variant's prices.",
        title="Currency",
    )
    current_price: float | None = Field(
        None,
        alias="currentPrice",
        description="Price of this variant: its sale price when it has one.",
        title="Currentprice",
    )
    gtin: str | None = Field(
        None,
        description="GTIN (barcode) of this variant as the merchant publishes it, passed through without validation; null when unstated. Each size or color usually has its own GTIN, unlike the product-level `identifiers.gtin`.",
        title="Gtin",
    )
    image_url: str | None = Field(None, alias="imageUrl", title="Imageurl")
    images: list[MerchantProductImageMetadataView] | None = Field(None, title="Images")
    in_stock: bool | None = Field(None, alias="inStock", title="Instock")
    offer_sku: str | None = Field(
        None,
        alias="offerSku",
        description="SKU on the variant's offer. Can differ from `sku`, which is the variant's own identifier.",
        title="Offersku",
    )
    options: dict[str, str] | None = Field(
        None, description="Merchant option values for this unit.", title="Options"
    )
    original_price: float | None = Field(
        None,
        alias="originalPrice",
        description="List or regular price of this variant, when stated.",
        title="Originalprice",
    )
    primary_image: MerchantProductImageMetadataView | None = Field(
        None, alias="primaryImage"
    )
    product_url: str | None = Field(None, alias="productUrl", title="Producturl")
    size: str | None = Field(None, title="Size")
    sku: str | None = Field(None, title="Sku")
    variant_uuid: str | None = Field(
        None,
        alias="variantUuid",
        description="Stable var-prefixed purchasable unit ID. Null for unindexed variants.",
        title="Variantuuid",
    )


class PriceBucket(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    count: int = Field(..., description="Products priced in this range.", title="Count")
    max: float = Field(..., description="Exclusive upper edge.", title="Max")
    min: float = Field(..., description="Inclusive lower edge.", title="Min")


class PriceDistribution(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    above: int = Field(
        ..., description="Priced products at or above the last bucket.", title="Above"
    )
    below: int = Field(
        ..., description="Priced products below the first bucket.", title="Below"
    )
    buckets: list[PriceBucket] = Field(
        ...,
        description="Equal-width, contiguous buckets, lowest first.",
        title="Buckets",
    )
    median: float = Field(
        ..., description="Approximate median current price.", title="Median"
    )
    populated: int = Field(
        ..., description="Products with a current price above zero.", title="Populated"
    )


class ProductAudience(AudienceView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductBrand(BrandView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductBreadcrumb(BreadcrumbView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductCategory(CategoryView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductColor(ColorView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductDetailsView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    dimensions: str | None = Field(None, title="Dimensions")
    fit: list[str] | None = Field([], title="Fit")
    materials: list[str] | None = Field([], title="Materials")
    patterns: list[str] | None = Field([], title="Patterns")


class ProductIdentifiers(IdentifiersView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductImage(MerchantProductImageMetadataView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductOptionLink(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    product_uuid: str = Field(
        ...,
        alias="productUuid",
        description="The prd-prefixed ID of the look.",
        title="Productuuid",
    )
    selected_options: dict[str, str] = Field(
        ...,
        alias="selectedOptions",
        description="The complete set of fixed merchant option values for the look.",
        title="Selectedoptions",
    )


class ProductPriceRange(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    currency: str = Field(..., title="Currency")
    max: float = Field(..., title="Max")
    min: float = Field(..., title="Min")


class ProductResolutionMetadata(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    completeness: Literal["complete", "partial"] | str = Field(
        ..., title="Completeness"
    )
    method: (
        Literal[
            "json_ld", "open_graph", "html_meta", "resolved_url", "catalog_extractor"
        ]
        | str
    ) = Field(..., title="Method")
    missing_fields: list[str] | None = Field(
        None, alias="missingFields", title="Missingfields"
    )
    rendered: bool | None = Field(None, title="Rendered")


class ProductRetrieveBatchRequest(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
    )
    uuids: list[UUID | str] = Field(
        ...,
        description="Product ID previously returned by Octogen. Scoped retrieve accepts pg- and prd-prefixed IDs with canonical UUID suffixes and bare legacy product UUIDs. Organizations on the original contract use bare UUIDs. Send 1-50 IDs. Results come back in the same order, one per entry, duplicates included. One invalid ID rejects the entire request.",
        title="Uuids",
    )


class ProductSpecifications(ProductDetailsView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductVariant(MerchantVariantView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProgrammaticCatalogTaxonomyRoot(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    name: str = Field(
        ...,
        description="Top-level taxonomy category, e.g. `Apparel & Accessories`. Pass it as `taxonomyRoot` to list the catalogs it leads.",
        title="Name",
    )
    product_percent: float | None = Field(
        None,
        alias="productPercent",
        description="Share of the catalog's active products under this category, 0 to 100. Null when not computed.",
        title="Productpercent",
    )


class ProgrammaticCatalogTaxonomyRootCount(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalog_count: int = Field(
        ...,
        alias="catalogCount",
        description="Catalogs whose dominant category it is.",
        title="Catalogcount",
    )
    name: str = Field(
        ...,
        description="Top-level taxonomy category, as in `taxonomyRoots[].name`; `Uncategorized` counts catalogs that have none. Pass it as `taxonomyRoot` to list those catalogs.",
        title="Name",
    )


class ProgrammaticCategoryCount(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    count: int = Field(..., title="Count")
    key: str = Field(
        ..., description="The `key` you sent for the category.", title="Key"
    )


class ProgrammaticFacetCountCategory(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    facets: list[Facet] = Field(
        ...,
        description="Facets selecting this category, such as a `GET /taxonomy/categories` entry's `facets`. Each name at most once.",
        title="Facets",
    )
    key: str = Field(
        ...,
        description="Your identifier for this category; its count carries it back.",
        title="Key",
    )


class ProgrammaticFacetCountsRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    attributes: list[str] | None = Field(
        None,
        description="Attribute handles, such as `neckline`, whose values to count. Find a category's handles with `GET /taxonomy/attributes`. A value's count ignores your own facet on that attribute, so every value shows what selecting it would return.",
        title="Attributes",
    )
    brand_quality_max: float | None = Field(None, title="Brand Quality Max")
    brand_quality_min: float | None = Field(None, title="Brand Quality Min")
    catalogs: list[str] | None = Field(
        None,
        description="Catalog keys to count in. Omit to count every catalog your key can access. Keys your key cannot access count nothing.",
        title="Catalogs",
    )
    categories: list[ProgrammaticFacetCountCategory] | None = Field(
        None,
        description="Categories to count. Each count is the products matching the filters above and the category's own facets.",
        title="Categories",
    )
    context_facets: list[Facet] | None = Field(
        None,
        description="Filters for attribute and facet value counts only, such as the category being browsed. Category counts ignore them, so sibling categories keep their own counts. Each name at most once.",
        title="Context Facets",
    )
    derive_attributes: bool | None = Field(
        False,
        description="Count every filterable attribute on any leaf category under the category path in `context_facets` (its `category_path.depth_N` facets), instead of naming `attributes`. Attributes on more leaf categories come first. With no category path in `context_facets`, no attributes are counted.",
        title="Derive Attributes",
    )
    exclude_facets: list[Facet] | None = Field(
        None,
        description="Filters a product must not match, as on search.",
        title="Exclude Facets",
    )
    facet_names: (
        list[
            Literal["color_family", "color", "category_path.depth_0", "styles", "tags"]
        ]
        | None
    ) = Field(
        None,
        description="Facets whose values to count. Like `attributes`, a facet's counts ignore your own facet of that name, so each value shows what selecting it would return. `color_family` counts the 12 families and `color` the 150 shades, both lowercase as you send them. `category_path.depth_0` counts top-level categories. `styles` and `tags` count exact product enrichment phrases. With `color`, every count in the response counts color versions of products, as a `color` search returns them, and a product in several shades counts once under each.",
        title="Facet Names",
    )
    facets: list[Facet] | None = Field(
        None,
        description="Filters a product must match, as on search. A facet you send replaces any understood facet of the same name. Each name at most once.",
        title="Facets",
    )
    fallback_category: list[str] | None = Field(
        None,
        description="Category path to filter to when understanding finds no category in `q`, as on search. Requires `q`.",
        title="Fallback Category",
    )
    omit_generated_facets: list[str] | None = Field(
        None,
        description="Understood facets to drop, as on search. Requires `q`.",
        title="Omit Generated Facets",
    )
    price_max: float | None = Field(None, title="Price Max")
    price_min: float | None = Field(None, title="Price Min")
    q: str | None = Field(
        None,
        description="Free-text query, understood as search understands it. The category, gender, colour, brand, price and attribute filters understood from it apply to the counts; the text itself does not narrow them. Blank is the same as omitted.",
        title="Q",
    )
    value_limit: int | None = Field(
        150,
        description="Most values returned per attribute and per facet, by count. The default returns every `color` shade.",
        title="Value Limit",
    )


class ProgrammaticFacetValueCount(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    count: int = Field(..., title="Count")
    value: str = Field(
        ..., description="A value to send back in that facet's `values`.", title="Value"
    )


class ProgrammaticFacetValueCounts(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    name: str = Field(..., description="The facet name you sent.", title="Name")
    values: list[ProgrammaticFacetValueCount] = Field(
        ...,
        description="Values with at least one product, most products first.",
        title="Values",
    )


class ProgrammaticMoreLikeThisEffectiveFacet(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    name: str = Field(..., title="Name")
    source: str | None = Field(None, title="Source")
    values: list[str] = Field(..., title="Values")


class ProgrammaticMoreLikeThisImageSource(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    b64: str | None = Field(
        None,
        description="Base64-encoded image bytes (decoded size capped at 8 MB).",
        title="B64",
    )
    url: str | None = Field(
        None,
        description="HTTP(S) image URL, fetched server-side. Only hosts on the deployment allowlist are permitted.",
        title="Url",
    )


class ProgrammaticMoreLikeThisMatchedProduct(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalog_key: str | None = Field(None, alias="catalogKey", title="Catalogkey")
    uuid: str | None = Field(None, title="Uuid")


class ProgrammaticMoreLikeThisSource(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    image: ProgrammaticMoreLikeThisImageSource | None = Field(
        None,
        description="Source image to derive the query from (OCT-3654). Slower than url/uuid sources: the image runs through query generation (~5-8s typical).",
    )
    url: str | None = Field(
        None,
        description="Canonical product URL to use as the source product.",
        title="Url",
    )
    uuid: str | None = Field(
        None,
        description="Opaque product ID previously returned by Octogen. The scoped product contract accepts pg- and prd-prefixed IDs with canonical UUID suffixes. Organizations on the original contract can still send their legacy UUIDs. Uses this product as the source.",
        title="Uuid",
    )


class ProgrammaticMoreLikeThisSourceImageResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    hash: str = Field(
        ..., description="Content hash of the submitted image bytes.", title="Hash"
    )


class ProgrammaticMoreLikeThisSourceResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalog_key: str = Field(..., alias="catalogKey", title="Catalogkey")
    product_group_uuid: str | None = Field(
        None,
        alias="productGroupUuid",
        description="Parent group ID for a scoped source.",
        title="Productgroupuuid",
    )
    product_url: str = Field(..., alias="productUrl", title="Producturl")
    selected_options: dict[str, str] | None = Field(
        None,
        alias="selectedOptions",
        description="Fixed merchant option values for a scoped source.",
        title="Selectedoptions",
    )
    title: str | None = Field(None, title="Title")
    uuid: str = Field(..., title="Uuid")


class ProgrammaticProductLookupRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    format: Literal["json", "md", "markdown"] | None = Field(
        "json",
        description="Response representation. json (default) returns the structured MerchantProductUrlLookupResponse envelope. md and markdown are equivalent aliases that return the product as LLM-ready Markdown using the same Python renderer as Cosimo.",
        title="Format",
    )
    match_mode: Literal["strict", "loose"] | None = Field(
        "loose",
        alias="matchMode",
        description="Index match strictness. strict matches only exact/canonical URLs. For organizations on the Looks index, loose (default) also tries a collection-page alias that preserves the URL's selectors. On the legacy index, loose adds a lowest-priority fallback that ignores path case and query params, so a URL differing from an indexed product only by case (e.g. /Women/ vs /women/) or a non-indexed query param (e.g. Zara's ?v1=) still resolves. It also recognizes structural aliases: Shopify collection-scoped URLs (/collections/<x>/products/<handle>) resolve to the canonical /products/<handle> product. A strict/canonical hit always wins over a loose or alias one.",
        title="Matchmode",
    )
    on_demand_cache_policy: Literal["prefer_cache", "refresh"] | None = Field(
        "prefer_cache",
        alias="onDemandCachePolicy",
        description="Cache behavior when the request enters the on-demand path.",
        title="ProductResolverCachePolicyV1",
    )
    resolution_mode: Literal["auto", "index_only", "on_demand_only"] | None = Field(
        "auto",
        alias="resolutionMode",
        description="Source selection policy. auto checks the index before resolving on demand; index_only never performs outbound work; on_demand_only skips the index.",
        title="Resolutionmode",
    )
    url: str | None = Field(
        None,
        description="Product URL to look up in the organization's granted catalogs and, when enabled and requested, resolve on demand. On the Looks index, one matching Look returns its full prd- detail. Multiple matching Looks from one catalog and parent return the pg- group. Across groups, Lookup returns the group that uniquely owns the matched member URL. An unresolved tie returns HTTP 409.",
        title="Url",
    )


class ProgrammaticProductSearchEffectiveFacet(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    name: str = Field(..., title="Name")
    relaxable: bool | None = Field(
        None,
        description="`true` for a facet you sent marked `relaxable`, which `relax` may drop. Absent otherwise.",
        title="Relaxable",
    )
    source: Literal["caller", "generated"] | str | None = Field(
        None,
        description="`caller` for a facet you sent, `generated` for one understood from `q`. A `generated` name can go in `omit_generated_facets`.",
        title="Source",
    )
    values: list[str] = Field(..., title="Values")


class ProgrammaticProductSearchPrimaryColor(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    hex_code: str = Field(..., alias="hexCode", title="Hexcode")
    iscc_name: str | None = Field(
        None,
        alias="isccName",
        description="ISCC-NBS color name, when available.",
        title="Isccname",
    )


class ProgrammaticProductSearchRelaxation(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    declined_rounds: int | None = Field(
        0,
        alias="declinedRounds",
        description="Stages tried that still returned nothing.",
        title="Declinedrounds",
    )
    dropped_facets: list[ProgrammaticProductSearchEffectiveFacet] | None = Field(
        None,
        alias="droppedFacets",
        description="Understood facets dropped to produce this page.",
        title="Droppedfacets",
    )
    rounds: int = Field(
        ...,
        description="Stages applied to produce this page; 0 if none.",
        title="Rounds",
    )


class ProgrammaticProductSearchTotal(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    relation: Literal["eq", "gte"] | str = Field(
        ...,
        description="`eq` when `value` is exact, as it is today. `gte` if counting stopped early and `value` is a lower bound; treat it so.",
        title="Relation",
    )
    value: int = Field(
        ...,
        description="Matching products: exact when `relation` is `eq`, a lower bound when it is `gte`.",
        title="Value",
    )


class ProgrammaticResolveFromHtmlRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    html: str = Field(
        ...,
        description="Product page HTML to resolve. Capped at 5 MiB — the same bound the live on-demand fetch path enforces, so any page that path could retrieve is submittable here.",
        title="Html",
    )
    url: str | None = Field(
        None,
        description="Optional, but strongly recommended: the page's source URL, ideally location.href read at the same instant the DOM was serialized. It anchors relative image URLs and JSON-LD candidate selection exactly like the live path's final fetched URL, and it is echoed back as requestedUrl — on storefronts that record an in-page variant selection only in the URL's query parameters, this is the only variant-qualified identity the response retains. When absent the page itself must declare its canonical URL (JSON-LD Product/variant url, link rel=canonical, selected Offer.url, or og:url) or resolution fails with product_not_found.",
        title="Url",
    )


class PromotionView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    code: str | None = Field(None, title="Code")
    description: str | None = Field(None, title="Description")
    promotion_id: str | None = Field(None, alias="promotionId", title="Promotionid")


class RatingView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    average: float | None = Field(None, title="Average")
    count: int | None = Field(None, title="Count")


class RequestVisitor(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    bot_name: str | None = Field(None, title="Bot Name")
    classification: (
        Literal["likely_human", "verified_bot", "suspected_bot", "unknown"] | None
    ) = Field(None, title="Classification")
    provider: str | None = Field(None, title="Provider")


class ReviewView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    author: str | None = Field(None, title="Author")
    body: str | None = Field(None, title="Body")
    published_at: AwareDatetime | None = Field(
        None, alias="publishedAt", title="Publishedat"
    )
    rating: float | None = Field(None, title="Rating")
    rating_count: int | None = Field(
        None,
        alias="ratingCount",
        description="`reviewRating.ratingCount`, when the review states one.",
        title="Ratingcount",
    )
    rating_type: str | None = Field(
        None,
        alias="ratingType",
        description="Schema.org type of `reviewRating` (`Rating` or `AggregateRating`), when stated.",
        title="Ratingtype",
    )


class SearchFacet(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    name: str = Field(
        ...,
        description="Canonical facet name: gender, age_groups, product_type, brand_name, brand_slug, raw_brand_name, color, color_family, is_activewear, styles, tags, category_path.depth_0 through category_path.depth_6, a brand profile facet such as brand_origin_country, or a taxonomy attribute handle such as fit. The attribute named color is attribute_facets.color. Unknown names are rejected.",
        title="Name",
    )
    relaxable: bool | None = Field(
        False,
        description="Allow `relax` to drop this facet. It still replaces an understood facet of the same name and filters until a relaxation stage drops it; with `relax: false` it is never dropped. Only a name a relaxation stage covers may be marked: `brand_name` and the brand profile facets (dropped first), taxonomy attributes, `color`, `color_family`, and `category_path.depth_2` and deeper. Any other name is rejected.",
        title="Relaxable",
    )
    values: list[str] = Field(
        ...,
        description="Values to match; a product matches when it has ANY of them. Values may contain spaces. For styles and tags use exact, case-sensitive product enrichment phrases from facet counts (e.g. minimalist or pleated front). These are separate from the style taxonomy attribute and brand_style_identity. Taxonomy attribute values may omit the attribute prefix: temple_color=gold means temple_color__gold. color takes one of 150 shade names: aliceblue, antiquewhite, aqua, aquamarine, azure, beige, bisque, black, blanchedalmond, blue, blueviolet, bronze, brown, burlywood, cadetblue, chartreuse, chocolate, coral, cornflowerblue, cornsilk, crimson, cyan, darkblue, darkcyan, darkgoldenrod, darkgray, darkgreen, darkgrey, darkkhaki, darkmagenta, darkolivegreen, darkorange, darkorchid, darkred, darksalmon, darkseagreen, darkslateblue, darkslategray, darkslategrey, darkturquoise, darkviolet, deeppink, deepskyblue, dimgray, dimgrey, dodgerblue, firebrick, floralwhite, forestgreen, fuchsia, gainsboro, ghostwhite, gold, goldenrod, gray, green, greenyellow, grey, honeydew, hotpink, indianred, indigo, ivory, khaki, lavender, lavenderblush, lawngreen, lemonchiffon, lightblue, lightcoral, lightcyan, lightgoldenrodyellow, lightgray, lightgreen, lightgrey, lightpink, lightsalmon, lightseagreen, lightskyblue, lightslategray, lightslategrey, lightsteelblue, lightyellow, lime, limegreen, linen, magenta, maroon, mediumaquamarine, mediumblue, mediumorchid, mediumpurple, mediumseagreen, mediumslateblue, mediumspringgreen, mediumturquoise, mediumvioletred, midnightblue, mintcream, mistyrose, multi, moccasin, navajowhite, navy, oldlace, olive, olivedrab, orange, orangered, orchid, palegoldenrod, palegreen, paleturquoise, palevioletred, papayawhip, peachpuff, peru, pink, plum, powderblue, purple, rebeccapurple, red, rosybrown, royalblue, saddlebrown, salmon, sandybrown, seagreen, seashell, sienna, silver, skyblue, slateblue, slategray, slategrey, snow, springgreen, steelblue, tan, teal, thistle, tomato, turquoise, violet, wheat, white, whitesmoke, yellow, yellowgreen. color_family takes one of 12 families: pink, red, orange, brown, yellow, green, blue, purple, white, gray, black, multicolor. Any other value for these two facets is rejected. GET /v1/taxonomy/colors returns the same values, with each shade's family.",
        title="Values",
    )


class SimilarBrandView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_description: str | None = Field(
        None,
        alias="brandDescription",
        description="Short description of the brand.",
        title="Branddescription",
    )
    brand_name: str | None = Field(
        None, alias="brandName", description="Name of the brand.", title="Brandname"
    )
    brand_slug: str | None = Field(
        None,
        alias="brandSlug",
        description="Canonical slug for the brand.",
        title="Brandslug",
    )
    brand_uuid: str = Field(
        ...,
        alias="brandUuid",
        description="Unique identifier for the brand.",
        title="Branduuid",
    )
    directory_subheading: str | None = Field(
        None,
        alias="directorySubheading",
        description="Brand subheading for directory display.",
        title="Directorysubheading",
    )
    domain: str | None = Field(
        None, description="Primary website domain for the brand.", title="Domain"
    )


class SimilarBrandsResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    results: list[SimilarBrandView] = Field(
        ..., description="Matching brands, highest-ranked first.", title="Results"
    )
    total_found: int = Field(
        ...,
        alias="totalFound",
        description="Total number of matching brands found.",
        title="Totalfound",
    )


class SimilarStoresRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    limit: int | None = Field(24, title="Limit")
    stores: list[str] = Field(
        ...,
        description="Store domains to find neighbours for, as `GET /stores/{domain}` takes them. Each needs a published profile; several are averaged.",
        title="Stores",
    )


class StoreIdentity(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    catalog: str = Field(
        ...,
        description="Catalog key to pass in products/search's catalogs filter.",
        title="Catalog",
    )
    display_name: str = Field(..., alias="displayName", title="Displayname")
    domains: list[str] = Field(
        ...,
        description="Normalized bare hosts, including primaryDomain.",
        title="Domains",
    )
    primary_domain: str = Field(
        ...,
        alias="primaryDomain",
        description="Normalized bare primary host.",
        title="Primarydomain",
    )
    store_id: str = Field(
        ..., alias="storeId", description="Stable store identifier.", title="Storeid"
    )


class StoreProfileProvenance(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    counting_unit: (
        Literal["indexed_product", "active_public_catalog_product_url"] | str
    ) = Field(
        ...,
        alias="countingUnit",
        description="indexed_product counts one indexed product document. active_public_catalog_product_url counts each distinct active, unarchived product URL once within its eligible public catalog.",
        title="Countingunit",
    )
    observed_at: AwareDatetime = Field(
        ...,
        alias="observedAt",
        description="Source observation time, with timezone.",
        title="Observedat",
    )
    taxonomy_version: str | None = Field(
        None,
        alias="taxonomyVersion",
        description="Taxonomy version when known.",
        title="Taxonomyversion",
    )


class StoreProfileValue(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    count: int = Field(
        ..., description="Products containing this value, once each.", title="Count"
    )
    label: str = Field(..., title="Label")
    value: str = Field(..., description="Canonical value identifier.", title="Value")


class StoreSearchRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    limit: int | None = Field(24, title="Limit")
    text: str = Field(
        ..., description="Describe the kind of store to discover.", title="Text"
    )


class TaxonomyAttribute(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    description: str | None = Field(None, title="Description")
    facet_name: str | None = Field(
        ...,
        alias="facetName",
        description="The search facet name for this attribute; send its value handles under this name in `facets`. Null when the attribute is not filterable.",
        title="Facetname",
    )
    handle: str = Field(
        ...,
        description="Canonical attribute handle, such as `neckline`.",
        title="Handle",
    )
    matching: str | None = Field(
        ...,
        description="How a facet on this attribute matches; null when not filterable.",
        title="Matching",
    )
    name: str = Field(
        ..., description="Display name, such as `Neckline`.", title="Name"
    )
    value_count: int = Field(
        ...,
        alias="valueCount",
        description="Number of canonical values.",
        title="Valuecount",
    )


class TaxonomyAttributeValue(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    handle: str = Field(
        ...,
        description="Canonical value handle, such as `neckline__halter`; send it unchanged in the attribute facet's `values`.",
        title="Handle",
    )
    name: str = Field(..., description="Display label, such as `Halter`.", title="Name")


class TaxonomyAttributeValuePage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    attribute: TaxonomyAttribute
    next_offset: int | None = Field(
        ...,
        alias="nextOffset",
        description="Offset of the next page; repeat the request with it. Null on the last page.",
        title="Nextoffset",
    )
    taxonomy_version: str = Field(
        ...,
        alias="taxonomyVersion",
        description="Canonical taxonomy version name.",
        title="Taxonomyversion",
    )
    total: int = Field(
        ..., description="Number of values across all pages.", title="Total"
    )
    values: list[TaxonomyAttributeValue] = Field(..., title="Values")


class TaxonomyCategory(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    child_count: int = Field(
        ...,
        alias="childCount",
        description="Number of direct child categories.",
        title="Childcount",
    )
    depth: int = Field(..., description="0 for a root category.", title="Depth")
    facets: list[Facet] | None = Field(
        ...,
        description="Search `facets` that select this category, one `category_path.depth_N` facet per level; send them unchanged to `POST /products/search`. Null for a category too deep to filter on.",
        title="Facets",
    )
    id: str = Field(..., description="Canonical category UUID.", title="Id")
    name: str = Field(..., description="Display name, such as `Dresses`.", title="Name")
    path: str = Field(
        ...,
        description="Fully qualified name, root first and ` > ` separated, such as `Apparel & Accessories > Clothing > Dresses`.",
        title="Path",
    )


class TaxonomyCategoryPage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    categories: list[TaxonomyCategory] = Field(..., title="Categories")
    next_offset: int | None = Field(
        ...,
        alias="nextOffset",
        description="Offset of the next page; repeat the request with it. Null on the last page.",
        title="Nextoffset",
    )
    parent: TaxonomyCategory | None = Field(
        ..., description="The requested parent category; null without `parent`."
    )
    taxonomy_version: str = Field(
        ...,
        alias="taxonomyVersion",
        description="Canonical taxonomy version name.",
        title="Taxonomyversion",
    )
    total: int = Field(
        ...,
        description="Number of categories across all pages: children, or with `q`, matches.",
        title="Total",
    )


class TaxonomyColorFamilyFacet(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    facet_name: Literal["color_family"] = Field(
        ...,
        alias="facetName",
        description="Send these values under this facet name in search `facets`.",
        title="Facetname",
    )
    values: list[str] = Field(
        ...,
        description="Every accepted color family, lowercase, such as `green`.",
        title="Values",
    )


class TaxonomyColorShade(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    color_family: str = Field(
        ...,
        alias="colorFamily",
        description="The shade's `color_family` value, lowercase, such as `green`. Filtering on the family also matches every shade in it.",
        title="Colorfamily",
    )
    value: str = Field(
        ...,
        description="The shade to send in a `color` facet, such as `darkseagreen`.",
        title="Value",
    )


class ValidationError(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    ctx: dict[str, Any] | None = Field(None, title="Context")
    input: Any | None = Field(None, title="Input")
    loc: list[str | int] = Field(..., title="Location")
    msg: str = Field(..., title="Message")
    type: str = Field(..., title="Error Type")


class VideoView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    content_url: str | None = Field(
        None,
        alias="contentUrl",
        description="Schema.org `contentUrl`: the media file.",
        title="Contenturl",
    )
    embed_url: str | None = Field(
        None,
        alias="embedUrl",
        description="Schema.org `embedUrl`: the embeddable player.",
        title="Embedurl",
    )
    name: str | None = Field(None, title="Name")
    thumbnail_url: str | None = Field(None, alias="thumbnailUrl", title="Thumbnailurl")
    url: str | None = Field(
        None, description="`contentUrl`, else `embedUrl`, else `url`.", title="Url"
    )


class Attribute(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    handle: str = Field(..., title="Handle")
    name: str = Field(..., title="Name")
    values: list[AttributeValue] | None = Field(None, title="Values")


class BrandDetailsView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    articles: list[BrandArticleView] | None = Field(None, title="Articles")
    brand_description: str | None = Field(
        None,
        alias="brandDescription",
        description="Short description of the brand.",
        title="Branddescription",
    )
    brand_name: str = Field(
        ...,
        alias="brandName",
        description="Canonical name of the brand.",
        title="Brandname",
    )
    brand_slug: str | None = Field(
        None,
        alias="brandSlug",
        description="Canonical slug for the brand.",
        title="Brandslug",
    )
    brand_uuid: str = Field(
        ...,
        alias="brandUuid",
        description="Unique identifier for the brand.",
        title="Branduuid",
    )
    directory_subheading: str | None = Field(
        None,
        alias="directorySubheading",
        description="Brand subheading for directory display.",
        title="Directorysubheading",
    )
    domain: str | None = Field(
        None, description="Primary website domain for the brand.", title="Domain"
    )
    founded_year: int | None = Field(
        None,
        alias="foundedYear",
        description="Year the brand was founded.",
        title="Foundedyear",
    )
    navigation_facets: list[Facet] | None = Field(
        None,
        alias="navigationFacets",
        description="Brand-wide known assortment in Product Search's canonical facet vocabulary. Metadata only: no live counts or guarantee of products in the caller's catalog scope. Clients own labels and navigation routes.",
        title="Navigationfacets",
    )
    origin_country: str | None = Field(
        None,
        alias="originCountry",
        description="Country of origin for the brand.",
        title="Origincountry",
    )
    price_tier: str | None = Field(
        None,
        alias="priceTier",
        description="Price positioning for the brand.",
        title="Pricetier",
    )
    target_audience: str | None = Field(
        None,
        alias="targetAudience",
        description="The brand's recorded audience or fit category (for example WOMEN, MEN, UNISEX, KIDS, PLUS, PETITE, or ADAPTIVE). Null or omitted when unavailable; future categories may be returned.",
        title="Targetaudience",
    )


class BrandFacet(BaseModel):
    model_config = ConfigDict(
        populate_by_name=True,
    )
    name: (
        str
        | Literal[
            "brand_name",
            "facet_types",
            "facet_tags",
            "facet_styles",
            "facet_style_identity",
            "facet_genders",
            "facet_age_groups",
            "facet_categories",
            "facet_origin_country",
            "facet_price_tier",
            "facet_target_audience",
            "facet_sustainability",
            "facet_brand_ethics",
            "facet_brand_inclusivity",
            "facet_brand_cultural_anchors",
            "facet_key_people_names",
            "facet_key_people_nationalities",
            "facet_brand_hype_cycle_stage",
            "facet_category_path.depth_0",
            "facet_category_path.depth_1",
            "facet_category_path.depth_2",
            "facet_category_path.depth_3",
            "facet_category_path.depth_4",
            "facet_category_path.depth_5",
            "facet_category_path.depth_6",
        ]
    ) = Field(
        ...,
        description="Facet key. Accepts brand base facets (BrandFacetName), attribute keys (bare or prefixed), and select backwards-compatible product facet names.",
        title="Name",
    )
    values: list[str] = Field(
        ...,
        description="List of values to filter by. They should be lowercase; phrases allowed.",
        title="Values",
    )


class BrandTextSearchRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    exclude_facets: list[BrandFacet] | None = Field(
        None,
        description="Up to 20 exclusion filters, with the same names and value bounds as facets. Exclusions are never relaxed.",
        title="Exclude Facets",
    )
    facets: list[BrandFacet] | None = Field(
        None,
        description="Up to 20 explicit filters, never relaxed. When sent, they are the only inclusion filters: filters generated from `q` are not applied. Each needs 1..100 nonblank values of at most 256 characters. Product-only color, color_family, is_activewear and internal brand_quality_score are rejected.",
        title="Facets",
    )
    limit: int | None = Field(
        24, description="Maximum number of matching brands.", title="Limit"
    )
    q: str | None = Field(
        None,
        description="Optional brand discovery query. Blank `q` is omitted; without `q`, provide reference brands or inclusion/exclusion filters.",
        title="Q",
    )
    similar_to_brands: list[str] | None = Field(
        None,
        description="Canonical source brands whose averaged embeddings guide the search.",
        title="Similar To Brands",
    )
    understand: bool | None = Field(
        True,
        description="Run query understanding on `q`. Set false to match it as written and filter only by the facets you send; reference brands still apply. Without `q`, query understanding is skipped.",
        title="Understand",
    )


class BrandTopCategoriesPage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_name: str = Field(
        ...,
        alias="brandName",
        description="Canonical brand name used for the query.",
        title="Brandname",
    )
    top_categories: list[BrandTopCategoryView] = Field(
        ...,
        alias="topCategories",
        description="Top categories sorted by product count, descending.",
        title="Topcategories",
    )


class CanonicalBrand(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_enrichment: CanonicalBrandEnrichment | None = Field(
        None, description="Canonical brand enrichment data for filtering and display."
    )
    brand_name: str = Field(..., title="Brand Name")
    brand_slug: str | None = Field(
        None, description="Canonical slug for the brand.", title="Brand Slug"
    )
    brand_synonyms: list[str] | None = Field(
        None, description="Alternate names for the brand.", title="Brand Synonyms"
    )
    brand_uuid: str = Field(..., title="Brand Uuid")


class CoverageContainsResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    results: list[CoverageContainsResult] = Field(..., title="Results")


class CoverageUrlList(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    big_query: CoverageUrlListBigQuery | None = Field(..., alias="bigQuery")
    created_at: AwareDatetime = Field(..., alias="createdAt", title="Createdat")
    name: str = Field(..., title="Name")
    status: Literal["provisioning", "active", "delete_pending"] | str = Field(
        ..., title="Status"
    )
    updated_at: AwareDatetime = Field(..., alias="updatedAt", title="Updatedat")
    url_count: int = Field(..., alias="urlCount", title="Urlcount")
    url_list_id: str = Field(..., alias="urlListId", title="Urllistid")


class CoverageUrlListListResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    items: list[CoverageUrlList] = Field(..., title="Items")
    next_cursor: str | None = Field(..., alias="nextCursor", title="Nextcursor")


class DomainField(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    coverage: float = Field(
        ...,
        description="`populated / productCount`, rounded to 3 decimals.",
        title="Coverage",
    )
    display_name: str = Field(
        ...,
        alias="displayName",
        description="Human-readable facet name.",
        title="Displayname",
    )
    distinct: int = Field(
        ..., description="Approximate number of distinct values.", title="Distinct"
    )
    name: str = Field(..., description="Public search facet name.", title="Name")
    populated: int = Field(
        ..., description="Products with at least one value.", title="Populated"
    )
    source: Literal["product", "enrichment", "brands"] | str = Field(
        ...,
        description="`product` for merchant data, `enrichment` for Octogen classification and attributes, `brands` for brand facts.",
        title="Source",
    )
    top_values: list[DomainFieldValue] = Field(
        ...,
        alias="topValues",
        description="Up to 10 most common values, most common first.",
        title="Topvalues",
    )
    truncated: bool = Field(
        ..., description="Whether values beyond `topValues` exist.", title="Truncated"
    )


class EnrichmentAttribute(Attribute):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class HTTPValidationError(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    detail: list[ValidationError] | None = Field(None, title="Detail")


class ProductAvailableOptions(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    option_index: list[ProductOptionLink] = Field(
        ...,
        alias="optionIndex",
        description="Look links keyed by full selections. Match every axis in a row.",
        title="Optionindex",
    )
    options: dict[str, list[str]] = Field(
        ...,
        description="Merchant option labels by axis within this result's scope.",
        title="Options",
    )


class ProductEnrichment(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    age_groups: list[Literal["infant", "toddler", "kids", "adult"] | str] | None = (
        Field(..., description="Target age groups for the product.", title="Age Groups")
    )
    all_colors: list[EnrichmentColor] | None = Field(
        None,
        description="Every color of the product, main color first, including secondary colors too small for `color`.",
        title="All Colors",
    )
    attribute_handles: dict[str, list[str]] | None = Field(
        None,
        description="Taxonomy attributes keyed by Attribute.handle with values as AttributeValue.handle lists.",
        title="Attribute Handles",
    )
    attributes: dict[str, list[str]] | None = Field(
        None,
        description="Shopify taxonomy attributes mapped to their values.",
        title="Attributes",
    )
    brand_id: str | None = Field(
        None,
        description="Unique brand identifier in the product_brands table.",
        title="Brand Id",
    )
    canonical_brand: CanonicalBrand | None = Field(
        None, description="Canonical brand identifier in the product_brands table."
    )
    category_path: list[str] | None = Field(
        None,
        description="Shopify taxonomy category path (excluding 'Apparel & Accessories' root).",
        title="Category Path",
    )
    classification: dict[str, list[str]] | None = Field(
        None,
        description="Classification-axis values keyed by axis handle (e.g. {'gender': ['female'], 'age_group': ['adult']}). Only axes the product's taxonomy section declares are present.",
        title="Classification",
    )
    color: (
        list[
            Literal[
                "aliceblue",
                "antiquewhite",
                "aqua",
                "aquamarine",
                "azure",
                "beige",
                "bisque",
                "black",
                "blanchedalmond",
                "blue",
                "blueviolet",
                "bronze",
                "brown",
                "burlywood",
                "cadetblue",
                "chartreuse",
                "chocolate",
                "coral",
                "cornflowerblue",
                "cornsilk",
                "crimson",
                "cyan",
                "darkblue",
                "darkcyan",
                "darkgoldenrod",
                "darkgray",
                "darkgreen",
                "darkgrey",
                "darkkhaki",
                "darkmagenta",
                "darkolivegreen",
                "darkorange",
                "darkorchid",
                "darkred",
                "darksalmon",
                "darkseagreen",
                "darkslateblue",
                "darkslategray",
                "darkslategrey",
                "darkturquoise",
                "darkviolet",
                "deeppink",
                "deepskyblue",
                "dimgray",
                "dimgrey",
                "dodgerblue",
                "firebrick",
                "floralwhite",
                "forestgreen",
                "fuchsia",
                "gainsboro",
                "ghostwhite",
                "gold",
                "goldenrod",
                "gray",
                "green",
                "greenyellow",
                "grey",
                "honeydew",
                "hotpink",
                "indianred",
                "indigo",
                "ivory",
                "khaki",
                "lavender",
                "lavenderblush",
                "lawngreen",
                "lemonchiffon",
                "lightblue",
                "lightcoral",
                "lightcyan",
                "lightgoldenrodyellow",
                "lightgray",
                "lightgreen",
                "lightgrey",
                "lightpink",
                "lightsalmon",
                "lightseagreen",
                "lightskyblue",
                "lightslategray",
                "lightslategrey",
                "lightsteelblue",
                "lightyellow",
                "lime",
                "limegreen",
                "linen",
                "magenta",
                "maroon",
                "mediumaquamarine",
                "mediumblue",
                "mediumorchid",
                "mediumpurple",
                "mediumseagreen",
                "mediumslateblue",
                "mediumspringgreen",
                "mediumturquoise",
                "mediumvioletred",
                "midnightblue",
                "mintcream",
                "mistyrose",
                "multi",
                "moccasin",
                "navajowhite",
                "navy",
                "oldlace",
                "olive",
                "olivedrab",
                "orange",
                "orangered",
                "orchid",
                "palegoldenrod",
                "palegreen",
                "paleturquoise",
                "palevioletred",
                "papayawhip",
                "peachpuff",
                "peru",
                "pink",
                "plum",
                "powderblue",
                "purple",
                "rebeccapurple",
                "red",
                "rosybrown",
                "royalblue",
                "saddlebrown",
                "salmon",
                "sandybrown",
                "seagreen",
                "seashell",
                "sienna",
                "silver",
                "skyblue",
                "slateblue",
                "slategray",
                "slategrey",
                "snow",
                "springgreen",
                "steelblue",
                "tan",
                "teal",
                "thistle",
                "tomato",
                "turquoise",
                "violet",
                "wheat",
                "white",
                "whitesmoke",
                "yellow",
                "yellowgreen",
            ]
            | str
        ]
        | None
    ) = Field(
        None,
        description="List of specific colors of the product matched from existing color fields (e.g., ['Crimson', 'Navy Blue']).",
        title="Color",
    )
    color_family: (
        list[
            Literal[
                "Pink",
                "Red",
                "Orange",
                "Brown",
                "Yellow",
                "Green",
                "Blue",
                "Purple",
                "White",
                "Gray",
                "Black",
                "Multicolor",
            ]
            | str
        ]
        | None
    ) = Field(
        None,
        description="List of color families corresponding to each color by index (e.g., ['Red', 'Blue']).",
        title="Color Family",
    )
    color_indices: list[int] | None = Field(
        None,
        description="Indices of the resolved colors in the palette.",
        title="Color Indices",
    )
    fully_qualified_name: str | None = Field(
        None,
        description="Fully qualified taxonomy path for the resolved category.",
        title="Fully Qualified Name",
    )
    gender: Literal["male", "female", "unisex"] | str | None = Field(
        ..., description="The target gender of the product."
    )
    image_with_single_product: bool | None = Field(
        None,
        description="Whether the image only contains a single product.",
        title="Image With Single Product",
    )
    is_activewear: bool | None = Field(
        None,
        description="Whether the product is activewear/athleisure (e.g., sports bras, running shorts).",
        title="Is Activewear",
    )
    structured_attributes: list[Attribute] | None = Field(
        None,
        description="Taxonomy attributes with full metadata and typed values.",
        title="Structured Attributes",
    )
    styles: list[str] | None = Field(
        None, description="Styles for the product.", title="Styles"
    )
    summary: str | None = Field(
        None, description="Summary of the product.", title="Summary"
    )
    tags: list[str] | None = Field(
        None, description="Tags for the product.", title="Tags"
    )
    taxonomy_uuid: str | None = Field(
        None, description="UUID of the resolved taxonomy node.", title="Taxonomy Uuid"
    )
    type: str | None = Field(None, description="Type of the product.", title="Type")
    type_synonyms: list[str] | None = Field(
        None, description="Synonyms for the type of the product.", title="Type Synonyms"
    )


class ProductPromotion(PromotionView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductRatingSummary(RatingView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductReview(ReviewView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductVideo(VideoView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProgrammaticAttributeCounts(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    facet_name: str = Field(
        ...,
        alias="facetName",
        description="The search facet name for its values.",
        title="Facetname",
    )
    handle: str = Field(
        ..., description="The attribute handle you sent.", title="Handle"
    )
    product_count: int | None = Field(
        0,
        alias="productCount",
        description="Products these values were counted among: those matching the filters and `context_facets`, without your own facet on this attribute. Equals `contextTotal` unless you filter on it.",
        title="Productcount",
    )
    products_with_value: int | None = Field(
        0,
        alias="productsWithValue",
        description="Of `productCount`, products recording at least one value for this attribute. The rest record none, so a filter on any of its values excludes them.",
        title="Productswithvalue",
    )
    values: list[ProgrammaticFacetValueCount] = Field(
        ...,
        description="Values with at least one product, most products first.",
        title="Values",
    )


class ProgrammaticCatalog(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalog: str = Field(
        ...,
        description="Catalog key. Pass it in `catalogs` on `POST /products/search` and `POST /products/more-like-this`.",
        title="Catalog",
    )
    catalog_type: Literal["CRAWLED", "MERCHANT"] | str | None = Field(
        None,
        alias="catalogType",
        description="`CRAWLED` for a catalog Octogen crawls from a public store, `MERCHANT` for one a merchant supplies. Null when unknown.",
        title="Catalogtype",
    )
    display_name: str = Field(
        ...,
        alias="displayName",
        description="Human-readable catalog name.",
        title="Displayname",
    )
    product_count: int = Field(
        ...,
        alias="productCount",
        description="Active products in the catalog, from the catalog's serving summary. Refreshed when the catalog is indexed, not per request.",
        title="Productcount",
    )
    store_domains: list[str] | None = Field(
        None,
        alias="storeDomains",
        description="Store domains the catalog covers, e.g. `allbirds.com`. Empty when none is recorded.",
        title="Storedomains",
    )
    taxonomy_roots: list[ProgrammaticCatalogTaxonomyRoot] | None = Field(
        None,
        alias="taxonomyRoots",
        description="The catalog's dominant top-level taxonomy category. At most one entry today; empty when the catalog has none (filter those with `taxonomyRoot=Uncategorized`).",
        title="Taxonomyroots",
    )
    updated_at: AwareDatetime | None = Field(
        None,
        alias="updatedAt",
        description="When the catalog's products were last indexed. Null if never.",
        title="Updatedat",
    )


class ProgrammaticCatalogPage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    items: list[ProgrammaticCatalog] | None = Field(
        None,
        description="Catalogs ordered by `displayName`, case-insensitively.",
        title="Items",
    )
    next_cursor: str | None = Field(
        None,
        alias="nextCursor",
        description="Opaque cursor for the next page; pass it back verbatim as `cursor` with the same `q` and `taxonomyRoot`. Null when this is the last page.",
        title="Nextcursor",
    )
    taxonomy_root_counts: list[ProgrammaticCatalogTaxonomyRootCount] | None = Field(
        None,
        alias="taxonomyRootCounts",
        description="Catalogs per dominant taxonomy category, across every page: all catalogs `q` matches, before `taxonomyRoot` narrows them. Ordered by name, case-insensitively. The same on every page of a listing, so `limit=1` is enough to read the counts alone.",
        title="Taxonomyrootcounts",
    )


class ProgrammaticMoreLikeThisEffectiveQuery(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_quality_max: float | None = Field(
        None, alias="brandQualityMax", title="Brandqualitymax"
    )
    brand_quality_min: float | None = Field(
        None, alias="brandQualityMin", title="Brandqualitymin"
    )
    catalogs: list[str] | None = Field(None, title="Catalogs")
    degraded_to_text_fallback: bool | None = Field(
        None, alias="degradedToTextFallback", title="Degradedtotextfallback"
    )
    exclusion_facets: list[ProgrammaticMoreLikeThisEffectiveFacet] | None = Field(
        None, alias="exclusionFacets", title="Exclusionfacets"
    )
    facets: list[ProgrammaticMoreLikeThisEffectiveFacet] | None = Field(
        None, title="Facets"
    )
    generation_stages: dict[str, float] | None = Field(
        None, alias="generationStages", title="Generationstages"
    )
    image_hash_matched: bool | None = Field(
        None, alias="imageHashMatched", title="Imagehashmatched"
    )
    limit: int = Field(..., title="Limit")
    matched_product: ProgrammaticMoreLikeThisMatchedProduct | None = Field(
        None, alias="matchedProduct"
    )
    price_max: float | None = Field(None, alias="priceMax", title="Pricemax")
    price_min: float | None = Field(None, alias="priceMin", title="Pricemin")
    ranking_embedding_columns: list[str] | None = Field(
        None, alias="rankingEmbeddingColumns", title="Rankingembeddingcolumns"
    )
    reconciled_facets: list[str] | None = Field(
        None, alias="reconciledFacets", title="Reconciledfacets"
    )
    relaxation: ProgrammaticProductSearchRelaxation | None = None
    retrieval_embedding_columns: list[str] | None = Field(
        None, alias="retrievalEmbeddingColumns", title="Retrievalembeddingcolumns"
    )
    text: str = Field(..., title="Text")


class ProgrammaticMoreLikeThisRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    brand_quality_max: float | None = Field(
        None,
        description="Inclusive maximum brand quality score, 1 to 6.",
        title="Brand Quality Max",
    )
    brand_quality_min: float | None = Field(
        None,
        description="Inclusive minimum brand quality score, 1 (very poor) to 6 (exceptional).",
        title="Brand Quality Min",
    )
    catalogs: list[str] | None = Field(
        None,
        description="Optional catalog allowlist for the similar-products retrieval (breaking replacement for the former single-valued `catalog`). Restricts RESULTS to these catalogs only; source resolution is deliberately unrestricted so the source product may live outside the allowlist. Keys are not validated against the caller's grants — a key outside the caller's resolved scope simply matches nothing. When omitted, retrieval spans every catalog the caller's scope permits.",
        title="Catalogs",
    )
    cursor: str | None = Field(
        None, description="Opaque pagination cursor", title="Cursor"
    )
    debug: bool | None = Field(
        False,
        description="If true, include the curated effective query in the response.",
        title="Debug",
    )
    exclude_facets: list[Facet] | None = Field(
        None,
        description="Filters a product must not match: products with any listed value of any listed facet are removed. Each name at most once.",
        title="Exclude Facets",
    )
    facets: list[Facet] | None = Field(
        None,
        description="Filters a product must match: every facet, and any value within a facet. A facet you send replaces every generated facet of the same name (a `color` or `color_family` facet replaces generated facets on both colour axes); values are never unioned, and the other generated facets stay. Never relaxed. Each name at most once. Replaces `include_facets`, which is rejected.",
        title="Facets",
    )
    limit: int | None = Field(12, title="Limit")
    omit_generated_facets: list[str] | None = Field(
        None,
        description="Names of SERVER-GENERATED facets to omit before search and relaxation — the correction knob for a generated filter the caller can see is wrong in effectiveQuery and has no value of their own to put in its place (a same-name `facets` entry replaces it instead). Unknown names are ignored; caller `facets` and `exclude_facets` are never affected.",
        title="Omit Generated Facets",
    )
    price_max: float | None = Field(
        None,
        description="Inclusive maximum price. Combined with the `price_preference` bound by keeping the lower one.",
        title="Price Max",
    )
    price_min: float | None = Field(
        None,
        description="Inclusive minimum price. Combined with the `price_preference` bound by keeping the higher one.",
        title="Price Min",
    )
    price_preference: Literal["lower", "any", "higher"] | None = Field(
        "any",
        description="Relative price preference compared with the source product.",
        title="Price Preference",
    )
    ranking_embedding_columns: (
        list[
            Literal[
                "embedding", "style_embedding", "tags_embedding", "attributes_embedding"
            ]
        ]
        | None
    ) = Field(
        None,
        description="Embedding columns used to rescore and rank retrieved candidates. When omitted, ranking uses the base embedding.",
        title="Ranking Embedding Columns",
    )
    relax: bool | None = Field(
        True,
        description="Retry with generated facets dropped in stages, least trusted first, when page 1 comes back short, and return the first stage that fills it. For a `uuid` or `url` source, and for `sources`, page 1 is short when it has fewer than `min(5, limit)` results and no `nextCursor`; a stage is adopted only if it reaches that floor, or any result for an empty page. For an `image` source, only an empty page 1 is relaxed. Facets and bounds you send are never dropped. The rule is the same as search's: what you send is never silently dropped, but the server may drop its own inferences. Here the generated facets are Platform's inference from the source product, not words you sent, so `relax` defaults to true; search defaults to false because its generated facets come from your `q`. A relaxed page's cursor continues the same relaxed results and is refused with `relax: false`.",
        title="Relax",
    )
    retrieval_embedding_columns: (
        list[
            Literal[
                "embedding", "style_embedding", "tags_embedding", "attributes_embedding"
            ]
        ]
        | None
    ) = Field(
        None,
        description="Embedding columns used to retrieve candidate products. Overrides the server-selected default (style/tags embeddings when the source product has styles or tags, otherwise the base embedding).",
        title="Retrieval Embedding Columns",
    )
    source: ProgrammaticMoreLikeThisSource | None = Field(
        None,
        description="The product or image to find similar products for. Send exactly one of `source` and `sources`.",
    )
    sources: list[str] | None = Field(
        None,
        description="Opaque product ID previously returned by Octogen. The scoped product contract accepts pg- and prd-prefixed IDs with canonical UUID suffixes. Organizations on the original contract can still send their legacy UUIDs. Find products similar to this set, for example a collection. Send exactly one of `source` and `sources`; each UUID at most once. Results exclude every source. One UUID behaves exactly like `source: {uuid}`. With several, their style and tag terms are blended into one query, most widely shared first; a facet is generated only when every source has it, with the values of all of them; and `price_preference` compares with the sources' median price. One invalid ID rejects the whole request.",
        title="Sources",
    )


class ProgrammaticProductSearchEffectiveQuery(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_quality_max: float | None = Field(
        None, alias="brandQualityMax", title="Brandqualitymax"
    )
    brand_quality_min: float | None = Field(
        None, alias="brandQualityMin", title="Brandqualitymin"
    )
    catalogs: list[str] | None = Field(
        None,
        description="The `catalogs` allowlist as received, normalized and deduped.",
        title="Catalogs",
    )
    exclude_facets: list[ProgrammaticProductSearchEffectiveFacet] | None = Field(
        None, alias="excludeFacets", title="Excludefacets"
    )
    facets: list[ProgrammaticProductSearchEffectiveFacet] | None = Field(
        None, title="Facets"
    )
    in_stock_only: bool | None = Field(
        False,
        alias="inStockOnly",
        description="True when the search required confirmed in-stock availability.",
        title="Instockonly",
    )
    price_max: float | None = Field(None, alias="priceMax", title="Pricemax")
    price_min: float | None = Field(None, alias="priceMin", title="Pricemin")
    relaxation: ProgrammaticProductSearchRelaxation | None = None
    similar_to_brands: list[str] | None = Field(
        None, alias="similarToBrands", title="Similartobrands"
    )
    text: str = Field(
        ...,
        description="Text matched against products: the understood rewrite of `q`, `q` itself with `understand: false`, or empty when browsing.",
        title="Text",
    )
    understood: bool = Field(
        ..., description="Whether query understanding ran.", title="Understood"
    )


class ProgrammaticProductSearchItem(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    attributes: dict[str, list[str]] | None = Field(
        None,
        description='Taxonomy attribute values, only with `include: ["attributes"]`. Keys are attribute handles (facet-counts `attributes[].handle`) and values are value handles (facet-counts `attributes[].values[].value`), e.g. `{"material": ["material__suede"]}`. Only attributes with values appear; `{}` when the product has none.',
        title="Attributes",
    )
    available_options: ProductAvailableOptions | None = Field(
        None,
        alias="availableOptions",
        description="Merchant option values and look links. Required for scoped results.",
    )
    brand: BrandView | None = None
    catalog_display_name: str | None = Field(
        None,
        alias="catalogDisplayName",
        description="Display name of the catalog that supplied it.",
        title="Catalogdisplayname",
    )
    catalog_key: str | None = Field(
        None,
        alias="catalogKey",
        description="Catalog that supplied this product. Present for search/list results so cross-catalog searches can link back to the correct catalog.",
        title="Catalogkey",
    )
    category_path: list[str] | None = Field(
        None,
        alias="categoryPath",
        description="Taxonomy category path, root first, in the names the `category_path.depth_N` facets accept.",
        title="Categorypath",
    )
    colors: list[str] | None = Field(
        None,
        description="Product-family color labels; the linked variant may differ.",
        title="Colors",
    )
    currency: str | None = Field(
        None,
        description="ISO 4217 currency of the prices; null when unknown or mixed.",
        title="Currency",
    )
    current_price: float | None = Field(
        None, alias="currentPrice", title="Currentprice"
    )
    display_match_score: int | None = Field(
        None,
        alias="displayMatchScore",
        description="User-facing match score normalized for the current result set. This is intended for display only and is not comparable across queries.",
        title="Displaymatchscore",
    )
    gender: Literal["male", "female", "unisex"] | str | None = Field(
        None, description="Target gender; null when unknown or when several are listed."
    )
    hex_code: str | None = Field(
        None,
        alias="hexCode",
        description="Indexed swatch hex of the returned look, as in retrieve's `colors[].hexCode`. Present when available on a routed look.",
        title="Hexcode",
    )
    image_url: str | None = Field(
        None,
        alias="imageUrl",
        description="Deprecated: primary image CDN URL, kept populated during migration. Read primaryImage instead.",
        title="Imageurl",
    )
    images: list[MerchantProductImageMetadataView] | None = Field([], title="Images")
    in_stock: bool | None = Field(
        None,
        alias="inStock",
        description="Aggregate availability for the returned group or selection; null when unknown. Individual units can have different availability.",
        title="Instock",
    )
    is_active: bool | None = Field(True, alias="isActive", title="Isactive")
    original_price: float | None = Field(
        None, alias="originalPrice", title="Originalprice"
    )
    price_range: ProductPriceRange | None = Field(
        None,
        alias="priceRange",
        description="Known current prices in scope. Explicitly null on scoped results when unknown.",
    )
    primary_color: ProgrammaticProductSearchPrimaryColor | None = Field(
        None,
        alias="primaryColor",
        description="Primary photo color, when available on a routed look.",
    )
    primary_image: MerchantProductImageMetadataView | None = Field(
        None,
        alias="primaryImage",
        description="The product's display image with full metadata. Its url is the merchant source URL; cdnUrl carries the hosted copy when one exists.",
    )
    product_group_uuid: str | None = Field(
        None,
        alias="productGroupUuid",
        description="Parent pg-prefixed ID. Required for scoped results and equal to uuid on a group.",
        title="Productgroupuuid",
    )
    product_url: str = Field(..., alias="productUrl", title="Producturl")
    rating: RatingView | None = None
    raw_score: float | None = Field(
        None,
        alias="rawScore",
        description="Raw Elasticsearch score for the source hit. Useful for debugging; not normalized across queries or strategies.",
        title="Rawscore",
    )
    selected_options: dict[str, str] | None = Field(
        None,
        alias="selectedOptions",
        description="Fixed merchant option values. Required for scoped results and empty on a group.",
        title="Selectedoptions",
    )
    sizes: list[str] | None = Field(
        None, description="Product-family size labels.", title="Sizes"
    )
    title: str | None = Field(None, title="Title")
    updated_at: AwareDatetime | None = Field(None, alias="updatedAt", title="Updatedat")
    uuid: str = Field(..., title="Uuid")


class ProgrammaticProductSearchPage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    effective_query: ProgrammaticProductSearchEffectiveQuery = Field(
        ...,
        alias="effectiveQuery",
        description="The text, filters and bounds that actually ran, with each facet's origin. Present on every response, with or without `debug`.",
    )
    items: list[ProgrammaticProductSearchItem] | None = Field([], title="Items")
    next_cursor: str | None = Field(
        None,
        alias="nextCursor",
        description="Opaque cursor for the next page; pass it back verbatim as `cursor` with the same request body. Null when no further page is available. With diversity off, text or brand-similarity searches continue in relevance order within a bounded retrieval window; filter-only browsing uses quality-score order. Pages rerun retrieval rather than reading a frozen snapshot. Products can repeat with `diversity: true` or catalog changes between requests, so de-duplicate by `uuid` when concatenating pages.",
        title="Nextcursor",
    )
    request_id: str = Field(
        ...,
        alias="requestId",
        description="Server-generated UUID for this execution, matching X-Request-ID. A new invocation or page gets a fresh ID even when the caller reuses X-Request-ID.",
        title="Requestid",
    )
    total: ProgrammaticProductSearchTotal | None = Field(
        None,
        description="How many products match `effectiveQuery`'s filters and bounds, in the searched scope, before paging. The same on every page of a search, give or take catalog changes between requests. Counts what items are: product groups, or colour versions of products when a colour facet ran. Free text and `similar_to_brands` rank products and never narrow them, so they leave `total` unchanged; a ranked search pages through a bounded window of the most relevant, so its pages can end before `total`. With `relax`, counts the stage that produced the page. `diversity` reorders and trims page 1 only and is not reflected. Null when the count is unavailable, as when a colour understood from `q` as an estimated shade is matched by colour distance rather than an indexed value.",
    )


class ProgrammaticProductSearchRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    brand_quality_max: float | None = Field(
        None,
        description="Inclusive maximum brand quality score, 1 to 6. Combined with any understood bound by keeping the stricter one.",
        title="Brand Quality Max",
    )
    brand_quality_min: float | None = Field(
        None,
        description="Inclusive minimum brand quality score, 1 (very poor) to 6 (exceptional). Combined with any understood bound by keeping the stricter one.",
        title="Brand Quality Min",
    )
    catalogs: list[str] | None = Field(
        None,
        description="Catalog keys to search. Omit to search every catalog your key can access. Keys your key cannot access match nothing.",
        title="Catalogs",
    )
    cursor: str | None = Field(
        None,
        description="`nextCursor` from the previous page, passed back verbatim with the same request body. Later pages reuse the understanding of `q` that page 1 ran rather than understanding it again.",
        title="Cursor",
    )
    debug: bool | None = Field(
        False,
        description="Reserved for diagnostic detail. `effectiveQuery` is returned on every response with or without it.",
        title="Debug",
    )
    diversity: bool | None = Field(
        False,
        description="Spread page 1 across retailers and drop products whose image repeats one already on the page. Page 1 only. No effect when you send `catalogs`, when your key is limited to specific catalogs, or with a `brand_name` facet. A cursor continues only with the `diversity` value it was minted under.",
        title="Diversity",
    )
    exclude_facets: list[Facet] | None = Field(
        None,
        description="Filters a product must not match: products with any listed value of any listed facet are removed. Each name at most once.",
        title="Exclude Facets",
    )
    facets: list[SearchFacet] | None = Field(
        None,
        description="Filters a product must match: every facet, and any value within a facet. A facet you send replaces any understood facet of the same name (a colour facet replaces both understood colour facets) and is never relaxed unless you mark it `relaxable`. Each name at most once.",
        title="Facets",
    )
    fallback_category: list[str] | None = Field(
        None,
        description='Category path, root first, to search when understanding finds no category in `q`, e.g. `["apparel & accessories", "clothing"]`. Each entry is a category name as the `category_path.depth_N` facets accept it, and the path must exist in the taxonomy. Not applied when the understood query has a `category_path.depth_0` facet or `facets` has any `category_path` facet. Applied levels are reported in `effectiveQuery` as `generated`, so `relax` can drop them and `omit_generated_facets` can remove them. Requires `q` with `understand: true`.',
        title="Fallback Category",
    )
    in_stock_only: bool | None = Field(
        False,
        description="Return only products whose indexed availability is confirmed in stock. Sold-out products and products with unknown availability are excluded.",
        title="In Stock Only",
    )
    include: list[str] | None = Field(
        None,
        description="Optional item fields to add to each result. `attributes` adds each item's taxonomy attribute values, keyed and spelled as `POST /products/facet-counts` reports them. Omit for the default item fields.",
        title="Include",
    )
    limit: int | None = Field(
        50, description="Maximum results per page.", title="Limit"
    )
    omit_generated_facets: list[str] | None = Field(
        None,
        description="Names of understood facets to drop before searching, for a derived filter that is wrong and that you have no value of your own for. To replace a derived filter instead, send a facet of that name. Use the names shown in `effectiveQuery`; colour is omitted per axis (`color` or `color_family`). Requires understood `q`; a name may not also appear in `facets`.",
        title="Omit Generated Facets",
    )
    price_max: float | None = Field(
        None,
        description="Inclusive maximum price. Combined with any understood maximum by keeping the lower one.",
        title="Price Max",
    )
    price_min: float | None = Field(
        None,
        description="Inclusive minimum price. Combined with any understood minimum by keeping the higher one.",
        title="Price Min",
    )
    q: str | None = Field(
        None,
        description="Free-text query. Omit to browse by filters alone. By default it is understood: rewritten for retrieval, with category, gender, colour, brand, price and attribute filters derived from it. Blank is the same as omitted.",
        title="Q",
    )
    relax: bool | None = Field(
        False,
        description="When `q` returns nothing, retry with filters dropped in stages (inferred brand attributes, then attributes, then colour and deep categories) and return the first stage with results. Drops understood filters and facets you marked `relaxable`; any other facet you send is never dropped. Requires `q`, and either `understand: true` or at least one `relaxable` facet. A relaxed page's cursor continues the same relaxed results.",
        title="Relax",
    )
    similar_to_brands: list[str] | None = Field(
        None,
        description="Brand names whose style to favour. Ranks products by similarity to these brands' aesthetic; it does not filter. Replaces any brands understood from `q`.",
        title="Similar To Brands",
    )
    sort: str | None = Field(
        None,
        description="Order filter-only results by first discovery time, newest first.",
        title="Sort",
    )
    stores: list[str] | None = Field(
        None,
        description="Store domains to search, as `GET /stores/{domain}` takes them: bare hosts, matched without case or a leading `www.`. Each searches every catalog serving it; a domain no catalog serves is a 404 `domain_not_covered`. Send `catalogs` or `stores`, not both.",
        title="Stores",
    )
    understand: bool | None = Field(
        True,
        description="Run query understanding on `q`. Set false to match `q` as written and filter only by the facets and bounds you send. Requires `q`.",
        title="Understand",
    )


class RequestContext(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    application: str | None = Field(None, title="Application")
    feature: str | None = Field(None, title="Feature")
    page_view_id: str | None = Field(None, title="Page View Id")
    session_id: str | None = Field(None, title="Session Id")
    trigger: (
        Literal[
            "user_search",
            "page_load",
            "filter_change",
            "pagination",
            "autoplay",
            "prefetch",
            "isr_refresh",
            "background",
        ]
        | None
    ) = Field(None, title="Trigger")
    user_agent: str | None = Field(
        None,
        description="Reported original-client User-Agent, separate from observed HTTP User-Agent.",
        title="User Agent",
    )
    user_id: str | None = Field(None, title="User Id")
    visitor: RequestVisitor | None = None


class SimilarBrandsRequest(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    brands: list[str] = Field(
        ...,
        description="Source brand names (case-insensitive) to find similar brands for.",
        title="Brands",
    )
    exclusion_facets: list[BrandFacet] | None = Field(
        None,
        alias="exclusionFacets",
        description="Up to 20 exclusion filters, with the same names and value bounds as facets.",
        title="Exclusionfacets",
    )
    facets: list[BrandFacet] | None = Field(
        None,
        description="Up to 20 inclusion filters. Each needs 1..100 nonblank values of at most 256 characters. Product-only color, color_family, is_activewear and internal brand_quality_score are rejected.",
        title="Facets",
    )
    limit: int | None = Field(
        24, description="Maximum number of similar brands.", title="Limit"
    )


class StoreProfileDistribution(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    approximate: bool = Field(
        ..., description="Whether counts are approximate.", title="Approximate"
    )
    name: str = Field(..., description="Canonical profile field name.", title="Name")
    populated_count: int = Field(
        ...,
        alias="populatedCount",
        description="Products with a known value; others are unknown, not absent.",
        title="Populatedcount",
    )
    population_count: int = Field(
        ...,
        alias="populationCount",
        description="Full scope productCount, including products missing this field.",
        title="Populationcount",
    )
    source: Literal["product", "enrichment", "brands"] | str = Field(
        ...,
        description="Brand-derived values describe stocked brands, not store policies.",
        title="Source",
    )
    truncated: bool = Field(
        ..., description="True when additional values were omitted.", title="Truncated"
    )
    values: list[StoreProfileValue] = Field(
        ...,
        description="Value shares are count / populationCount (undefined for an empty population). Multi-valued field shares can sum to more than 100%.",
        title="Values",
    )


class TaxonomyAttributePage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    attributes: list[TaxonomyAttribute] = Field(..., title="Attributes")
    category: TaxonomyCategory
    next_offset: int | None = Field(
        ...,
        alias="nextOffset",
        description="Offset of the next page; repeat the request with it. Null on the last page.",
        title="Nextoffset",
    )
    taxonomy_version: str = Field(
        ...,
        alias="taxonomyVersion",
        description="Canonical taxonomy version name.",
        title="Taxonomyversion",
    )
    total: int = Field(
        ..., description="Number of attributes across all pages.", title="Total"
    )


class TaxonomyColorFacet(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    facet_name: Literal["color"] = Field(
        ...,
        alias="facetName",
        description="Send these values under this facet name in search `facets`.",
        title="Facetname",
    )
    values: list[TaxonomyColorShade] = Field(
        ..., description="Every accepted shade, each with its family.", title="Values"
    )


class TaxonomyColors(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    facets: list[TaxonomyColorFamilyFacet | TaxonomyColorFacet] = Field(
        ...,
        description="One entry per color facet. Send `facetName` with any of its values unchanged in `POST /products/search` `facets`.",
        title="Facets",
    )


class BrandCoverageResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_description: str | None = Field(
        None,
        alias="brandDescription",
        description="Short description of the brand.",
        title="Branddescription",
    )
    brand_name: str = Field(
        ...,
        alias="brandName",
        description="Canonical name of the brand.",
        title="Brandname",
    )
    brand_slug: str | None = Field(
        None,
        alias="brandSlug",
        description="Canonical slug for the brand.",
        title="Brandslug",
    )
    brand_uuid: str = Field(
        ...,
        alias="brandUuid",
        description="Unique identifier for the brand.",
        title="Branduuid",
    )
    catalogs: list[BrandCatalog] = Field(
        ...,
        description="Catalogs carrying the brand, most products first. Empty when no active product URL carries the brand. With `catalog`, at most that catalog.",
        title="Catalogs",
    )
    catalogs_truncated: bool = Field(
        ...,
        alias="catalogsTruncated",
        description="Whether the brand is carried by more catalogs than listed.",
        title="Catalogstruncated",
    )
    computed_at: str = Field(
        ...,
        alias="computedAt",
        description="When the coverage was computed (UTC ISO 8601).",
        title="Computedat",
    )
    directory_subheading: str | None = Field(
        None,
        alias="directorySubheading",
        description="Brand subheading for directory display.",
        title="Directorysubheading",
    )
    domain: str | None = Field(
        None, description="Primary website domain for the brand.", title="Domain"
    )
    fields: list[DomainField] = Field(
        ...,
        description="Populated public facets of the brand's products, ordered by `source` then coverage.",
        title="Fields",
    )
    founded_year: int | None = Field(
        None,
        alias="foundedYear",
        description="Year the brand was founded.",
        title="Foundedyear",
    )
    origin_country: str | None = Field(
        None,
        alias="originCountry",
        description="Country of origin for the brand.",
        title="Origincountry",
    )
    price: PriceDistribution | None = Field(
        None,
        description="Current-price histogram, available when one currency is observed.",
    )
    price_tier: str | None = Field(
        None,
        alias="priceTier",
        description="Price positioning for the brand.",
        title="Pricetier",
    )
    product_count: int = Field(
        ...,
        alias="productCount",
        description="Active product URLs of the brand across catalogs, or within the requested `catalog` when one is given.",
        title="Productcount",
    )
    target_audience: str | None = Field(
        None,
        alias="targetAudience",
        description="The brand's recorded audience or fit category (for example WOMEN, MEN, UNISEX, KIDS, PLUS, PETITE, or ADAPTIVE). Null or omitted when unavailable; future categories may be returned.",
        title="Targetaudience",
    )


class MerchantProductListItem(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    available_options: ProductAvailableOptions | None = Field(
        None,
        alias="availableOptions",
        description="Merchant option values and look links. Required for scoped results.",
    )
    brand: BrandView | None = None
    catalog_display_name: str | None = Field(
        None,
        alias="catalogDisplayName",
        description="Display name of the catalog that supplied it.",
        title="Catalogdisplayname",
    )
    catalog_key: str | None = Field(
        None,
        alias="catalogKey",
        description="Catalog that supplied this product. Present for search/list results so cross-catalog searches can link back to the correct catalog.",
        title="Catalogkey",
    )
    category_path: list[str] | None = Field(
        None,
        alias="categoryPath",
        description="Taxonomy category path, root first, in the names the `category_path.depth_N` facets accept.",
        title="Categorypath",
    )
    colors: list[str] | None = Field(
        None,
        description="Product-family color labels; the linked variant may differ.",
        title="Colors",
    )
    currency: str | None = Field(
        None,
        description="ISO 4217 currency of the prices; null when unknown or mixed.",
        title="Currency",
    )
    current_price: float | None = Field(
        None, alias="currentPrice", title="Currentprice"
    )
    display_match_score: int | None = Field(
        None,
        alias="displayMatchScore",
        description="User-facing match score normalized for the current result set. This is intended for display only and is not comparable across queries.",
        title="Displaymatchscore",
    )
    gender: Literal["male", "female", "unisex"] | str | None = Field(
        None, description="Target gender; null when unknown or when several are listed."
    )
    image_url: str | None = Field(
        None,
        alias="imageUrl",
        description="Deprecated: primary image CDN URL, kept populated during migration. Read primaryImage instead.",
        title="Imageurl",
    )
    images: list[MerchantProductImageMetadataView] | None = Field([], title="Images")
    in_stock: bool | None = Field(
        None,
        alias="inStock",
        description="Aggregate availability for the returned group or selection; null when unknown. Individual units can have different availability.",
        title="Instock",
    )
    is_active: bool | None = Field(True, alias="isActive", title="Isactive")
    original_price: float | None = Field(
        None, alias="originalPrice", title="Originalprice"
    )
    price_range: ProductPriceRange | None = Field(
        None,
        alias="priceRange",
        description="Known current prices in scope. Explicitly null on scoped results when unknown.",
    )
    primary_image: MerchantProductImageMetadataView | None = Field(
        None,
        alias="primaryImage",
        description="The product's display image with full metadata. Its url is the merchant source URL; cdnUrl carries the hosted copy when one exists.",
    )
    product_group_uuid: str | None = Field(
        None,
        alias="productGroupUuid",
        description="Parent pg-prefixed ID. Required for scoped results and equal to uuid on a group.",
        title="Productgroupuuid",
    )
    product_url: str = Field(..., alias="productUrl", title="Producturl")
    rating: RatingView | None = None
    raw_score: float | None = Field(
        None,
        alias="rawScore",
        description="Raw Elasticsearch score for the source hit. Useful for debugging; not normalized across queries or strategies.",
        title="Rawscore",
    )
    selected_options: dict[str, str] | None = Field(
        None,
        alias="selectedOptions",
        description="Fixed merchant option values. Required for scoped results and empty on a group.",
        title="Selectedoptions",
    )
    sizes: list[str] | None = Field(
        None, description="Product-family size labels.", title="Sizes"
    )
    title: str | None = Field(None, title="Title")
    updated_at: AwareDatetime | None = Field(None, alias="updatedAt", title="Updatedat")
    uuid: str = Field(..., title="Uuid")


class MerchantProductView(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    additional_attributes: list[AdditionalAttributeView] | None = Field(
        [],
        alias="additionalAttributes",
        description="Merchant-stated name/value pairs, in the merchant's order; a name with several values repeats. Distinct from `enrichment.attributes`.",
        title="Additionalattributes",
    )
    audience: AudienceView | None = None
    availability: str | None = Field(
        None,
        description="Schema.org ItemAvailability term the product's own offer states, e.g. `InStock`, `PreOrder`; null when unstated or not a schema.org term. `inStock` is the rollup over the variants; use it for stock.",
        title="Availability",
    )
    available_options: ProductAvailableOptions | None = Field(
        None,
        alias="availableOptions",
        description="Merchant option values and look links. Required for scoped results.",
    )
    brand: BrandView | None = None
    breadcrumbs: list[BreadcrumbView] | None = Field([], title="Breadcrumbs")
    catalog_key: str | None = Field(
        None,
        alias="catalogKey",
        description="Catalog that supplied this product. Present for search/list results so cross-catalog searches can link back to the correct catalog.",
        title="Catalogkey",
    )
    categories: list[CategoryView] | None = Field([], title="Categories")
    colors: list[ColorView] | None = Field([], title="Colors")
    currency: str | None = Field(None, title="Currency")
    current_price: float | None = Field(
        None, alias="currentPrice", title="Currentprice"
    )
    description: str | None = Field(None, title="Description")
    details: ProductDetailsView | None = Field(
        default_factory=lambda: ProductDetailsView.model_validate(
            {"fit": [], "materials": [], "patterns": []}
        )
    )
    display_match_score: int | None = Field(
        None,
        alias="displayMatchScore",
        description="User-facing match score normalized for the current result set. This is intended for display only and is not comparable across queries.",
        title="Displaymatchscore",
    )
    enrichment: ProductEnrichment | None = None
    identifiers: IdentifiersView | None = {}
    image_url: str | None = Field(
        None,
        alias="imageUrl",
        description="Deprecated: primary image CDN URL, kept populated during migration. Read primaryImage instead.",
        title="Imageurl",
    )
    images: list[MerchantProductImageMetadataView] | None = Field([], title="Images")
    in_stock: bool | None = Field(None, alias="inStock", title="Instock")
    is_active: bool | None = Field(None, alias="isActive", title="Isactive")
    item_condition: str | None = Field(
        None,
        alias="itemCondition",
        description="Schema.org OfferItemCondition term of the product's offer, e.g. `NewCondition`.",
        title="Itemcondition",
    )
    language_code: str | None = Field(
        None,
        alias="languageCode",
        description="Language of the title and description, e.g. `en-US`.",
        title="Languagecode",
    )
    offer_sku: str | None = Field(
        None,
        alias="offerSku",
        description="SKU on the product's own offer.",
        title="Offersku",
    )
    original_price: float | None = Field(
        None, alias="originalPrice", title="Originalprice"
    )
    price_range: ProductPriceRange | None = Field(
        None,
        alias="priceRange",
        description="Known current prices in scope. Explicitly null on scoped results when unknown.",
    )
    primary_image: MerchantProductImageMetadataView | None = Field(
        None,
        alias="primaryImage",
        description="The product's display image with full metadata. Its url is the merchant source URL; cdnUrl carries the hosted copy when one exists.",
    )
    product_group_uuid: str | None = Field(
        None,
        alias="productGroupUuid",
        description="Parent group ID. Null for unindexed products.",
        title="Productgroupuuid",
    )
    product_url: str = Field(..., alias="productUrl", title="Producturl")
    promotions: list[PromotionView] | None = Field([], title="Promotions")
    rating: RatingView | None = None
    raw_score: float | None = Field(
        None,
        alias="rawScore",
        description="Raw Elasticsearch score for the source hit. Useful for debugging; not normalized across queries or strategies.",
        title="Rawscore",
    )
    reviews: list[ReviewView] | None = Field([], title="Reviews")
    selected_options: dict[str, str] | None = Field(
        None,
        alias="selectedOptions",
        description="Fixed merchant option values. Empty for a group or page-only Look. Null when scope is unknown.",
        title="Selectedoptions",
    )
    sizes: list[str] | None = Field([], title="Sizes")
    tags: list[str] | None = Field([], title="Tags")
    title: str | None = Field(None, title="Title")
    updated_at: AwareDatetime | None = Field(None, alias="updatedAt", title="Updatedat")
    uuid: str | None = Field(..., title="Uuid")
    variants: list[MerchantVariantView] | None = Field([], title="Variants")
    videos: list[VideoView] | None = Field([], title="Videos")


class ProductDetail(MerchantProductView):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProductRetrieveResult(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalog_display_name: str | None = Field(
        None, alias="catalogDisplayName", title="Catalogdisplayname"
    )
    catalog_key: str | None = Field(None, alias="catalogKey", title="Catalogkey")
    is_active: bool | None = Field(
        None,
        alias="isActive",
        description="False when the product is no longer offered. Retrieve returns inactive products (lookup does not) so a caller holding an id can learn it is gone.",
        title="Isactive",
    )
    last_deactivated_at: AwareDatetime | None = Field(
        None,
        alias="lastDeactivatedAt",
        description="When the product was last deactivated, if it ever was.",
        title="Lastdeactivatedat",
    )
    product: MerchantProductView | None = None
    requested_uuid: str = Field(
        ...,
        alias="requestedUuid",
        description="The requested ID after parsing. Bare UUIDs use canonical UUID text.",
        title="Requesteduuid",
    )
    source_base_url: str | None = Field(
        None, alias="sourceBaseUrl", title="Sourcebaseurl"
    )
    status: Literal["found", "not_found"] | str = Field(..., title="Status")
    uuid: str | None = Field(
        None,
        description="The canonical product ID, also returned in product.uuid. A bare legacy UUID can resolve to a different ID. Null when not_found.",
        title="Uuid",
    )


class ProductSummary(MerchantProductListItem):
    pass
    model_config = ConfigDict(
        populate_by_name=True,
    )


class ProgrammaticFacetCountsResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    attributes: list[ProgrammaticAttributeCounts] = Field(
        ...,
        description="One entry per requested attribute, in request order.",
        title="Attributes",
    )
    categories: list[ProgrammaticCategoryCount] = Field(
        ...,
        description="One count per requested category, in request order.",
        title="Categories",
    )
    context_total: int | None = Field(
        None,
        alias="contextTotal",
        description="Products matching the filters and `context_facets` together: the set attribute and facet value counts describe, before each drops your own facet of the name it counts. Null when nothing but categories was counted.",
        title="Contexttotal",
    )
    effective_query: ProgrammaticProductSearchEffectiveQuery = Field(
        ...,
        alias="effectiveQuery",
        description="The filters and bounds the counts applied, with each facet's origin, as search reports them.",
    )
    facets: list[ProgrammaticFacetValueCounts] = Field(
        ...,
        description="One entry per requested facet name, in request order.",
        title="Facets",
    )


class ProgrammaticMoreLikeThisResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    effective_query: ProgrammaticMoreLikeThisEffectiveQuery | None = Field(
        None, alias="effectiveQuery"
    )
    items: list[MerchantProductListItem] = Field(..., title="Items")
    next_cursor: str | None = Field(None, alias="nextCursor", title="Nextcursor")
    request_id: str = Field(
        ...,
        alias="requestId",
        description="Server-generated UUID for this execution, matching X-Request-ID. A new invocation or page gets a fresh ID even when the caller reuses X-Request-ID.",
        title="Requestid",
    )
    resolution: str | None = Field(
        None,
        description="How the source was resolved. Product sources omit this; image sources report the resolution-ladder rung: 'image_query_generation' (pipeline ran) or 'cached_image_query' (served from the image-content-hash cache).",
        title="Resolution",
    )
    source: ProgrammaticMoreLikeThisSourceResponse | None = None
    source_image: ProgrammaticMoreLikeThisSourceImageResponse | None = Field(
        None, alias="sourceImage"
    )
    sources: list[ProgrammaticMoreLikeThisSourceResponse] | None = Field(
        None,
        description="The resolved `sources`, in request order. Present only when the request sent `sources`.",
        title="Sources",
    )


class ProgrammaticProductLookupResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    cache_status: Literal["hit", "miss", "refresh"] | str | None = Field(
        None, alias="cacheStatus", title="Cachestatus"
    )
    canonical_url: str | None = Field(
        None,
        alias="canonicalUrl",
        description="For catalog_extractor results this is null unless page-declared evidence is available. For shallow on-demand and client_html results: the canonical URL the product page declares (JSON-LD Product/variant url, link rel=canonical, selected Offer.url, or og:url); when the page declares none the resolver falls back to the final fetched URL (on-demand) or the caller-supplied url (client_html), so a non-null value is not proof of a declaration. Null for indexed results — we do not yet store the page-declared canonical for indexed products. For follow-up lookups use normalizedUrl (indexed, catalog_extractor, and client_html results) or resolvedUrl (shallow on-demand results), not this field.",
        title="Canonicalurl",
    )
    catalog_display_name: str | None = Field(
        None, alias="catalogDisplayName", title="Catalogdisplayname"
    )
    catalog_key: str | None = Field(None, alias="catalogKey", title="Catalogkey")
    matched_via: str | None = Field(
        None,
        alias="matchedVia",
        description="Debug: which probe arm of the URL lookup ladder resolved the product — normalized_alias | exact | normalized_exact | loose | structural_alias | learned_alias:<rule_id>. Absent for on-demand results and legacy paths. Informational only; values may be extended.",
        title="Matchedvia",
    )
    normalized_url: str | None = Field(
        None,
        alias="normalizedUrl",
        description="Stable URL for this product that callers should reuse on follow-up lookups. For indexed results this is the matched product's stored normalized URL, falling back to its exact indexed URL for legacy rows. For client_html results it is Octogen's deterministic normalization of requestedUrl, falling back to canonicalUrl when the caller supplied no URL. That normalization forces https, strips leading www., fragments and known tracking params, and sorts remaining query params. For catalog extraction it uses shared normalization; for shallow on-demand results reuse resolvedUrl instead.",
        title="Normalizedurl",
    )
    product: MerchantProductView
    request_id: str = Field(
        ...,
        alias="requestId",
        description="Server-generated UUID for this execution, matching X-Request-ID. A new invocation or page gets a fresh ID even when the caller reuses X-Request-ID.",
        title="Requestid",
    )
    requested_url: str | None = Field(
        None,
        alias="requestedUrl",
        description="The URL the caller submitted, echoed verbatim. For client_html results this is the variant-qualified identity: storefronts commonly record a shopper's variant selection only in URL query parameters, and canonicalUrl conventionally drops them — key on this field when variants must stay distinct.",
        title="Requestedurl",
    )
    resolution: ProductResolutionMetadata | None = None
    resolved_url: str | None = Field(
        None,
        alias="resolvedUrl",
        description="Final fetched URL for shallow resolution; crawler-accepted URL for catalog extraction. Populated for on-demand results only.",
        title="Resolvedurl",
    )
    source: Literal["indexed", "on_demand", "client_html"] | str = Field(
        ..., title="Source"
    )
    source_base_url: str | None = Field(
        None, alias="sourceBaseUrl", title="Sourcebaseurl"
    )
    warnings: list[str] | None = Field(
        None,
        description="Stable, deduplicated warning codes for on-demand and\nclient-HTML results. Renames or removals are breaking changes; clients should\ntolerate unknown additions. Current successful-response vocabulary:\n\n| Code | Overview |\n| --- | --- |\n| `source_url_missing` | The client-HTML request omitted `url`. |\n| `multiple_product_nodes` | Multiple JSON-LD product candidates were found; the strongest was selected. |\n| `variant_url_no_match` | The selected candidate URL did not match the submitted URL; this can be a sibling product or the same product with query parameters dropped. |\n| `malformed_json_ld` | At least one malformed JSON-LD block was skipped. |\n| `canonical_invalid` | The page declared a canonical URL with an unusable hostname—often because two URLs were accidentally concatenated. Octogen discarded it and tried another URL source. |\n| `canonical_cross_origin` | The canonical URL's hostname is neither the submitted hostname nor its parent or subdomain. This may indicate cross-site or incorrect product metadata. |\n| `canonical_listing_page` | The canonical URL looks like a parent listing or category page. |\n| `price_currency_missing` | A price was extracted without a currency. |\n| `product_fields_clamped` | One or more extracted fields were adjusted to fit API limits—for example, long text was truncated, extra or invalid image URLs were removed, or a negative price was omitted. |\n\nFor shallow and client-HTML resolution, a missing canonical URL produces\n`404 product_not_found`, not a warning in a successful response. Catalog\nextraction can succeed with a null canonicalUrl. See the integration guide for selection rules, edge cases,\nand recommended handling.\n",
        title="Warnings",
    )


class StoreAssortmentProfile(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    distributions: list[StoreProfileDistribution] = Field(..., title="Distributions")
    product_count: int = Field(
        ...,
        alias="productCount",
        description="Number of products in this scope, in provenance.countingUnit.",
        title="Productcount",
    )
    summary: str = Field(
        ..., description="Description derived from this population.", title="Summary"
    )


class StoreDepartmentProfile(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    category_path: list[str] = Field(
        ...,
        alias="categoryPath",
        description="Canonical category path, root first.",
        title="Categorypath",
    )
    department_id: str = Field(..., alias="departmentId", title="Departmentid")
    distributions: list[StoreProfileDistribution] = Field(..., title="Distributions")
    product_count: int = Field(
        ...,
        alias="productCount",
        description="Number of products in this scope, in provenance.countingUnit.",
        title="Productcount",
    )
    summary: str = Field(
        ..., description="Description derived from this population.", title="Summary"
    )


class StoreProfile(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    computed_at: AwareDatetime = Field(
        ...,
        alias="computedAt",
        description="Profile computation time, with timezone.",
        title="Computedat",
    )
    departments: list[StoreDepartmentProfile] = Field(..., title="Departments")
    overall: StoreAssortmentProfile
    profile_version: str = Field(
        ...,
        alias="profileVersion",
        description="Opaque published generation ID.",
        title="Profileversion",
    )
    provenance: StoreProfileProvenance
    schema_version: str = Field(..., alias="schemaVersion", title="Schemaversion")
    store: StoreIdentity


class StoreSearchResult(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    computed_at: AwareDatetime = Field(..., alias="computedAt", title="Computedat")
    matched_department: StoreDepartmentProfile | None = Field(
        None,
        alias="matchedDepartment",
        description="Relevant department evidence, if any. Its counts describe that department's profile population, not matches to the query text.",
    )
    profile_version: str = Field(..., alias="profileVersion", title="Profileversion")
    store: StoreIdentity
    summary: str = Field(
        ..., description="Published overall profile summary.", title="Summary"
    )


class BrandProductsPage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_name: str = Field(
        ...,
        alias="brandName",
        description="Canonical brand name used for the query.",
        title="Brandname",
    )
    brand_slug: str | None = Field(
        None,
        alias="brandSlug",
        description="Canonical brand slug used for the query.",
        title="Brandslug",
    )
    has_more: bool = Field(
        ...,
        alias="hasMore",
        description="Whether another fetchable page exists. False once pagination would pass the offset ceiling (11976), even if `total` is larger.",
        title="Hasmore",
    )
    limit: int = Field(
        ...,
        description="Maximum source rows per page, before projection.",
        title="Limit",
    )
    next_offset: int | None = Field(
        ...,
        alias="nextOffset",
        description="Offset of the next fetchable page, or null at the end or depth bound. Advances by source page size, including rows omitted during projection; use this value even when products is empty.",
        title="Nextoffset",
    )
    offset: int = Field(
        ...,
        description="Number of source rows skipped (at most 11976).",
        title="Offset",
    )
    products: list[MerchantProductListItem] = Field(
        ...,
        description="Products on this page, shaped like `/v1/products/search` items. Rows without a usable product URL are dropped, so a page may contain fewer than `limit` items even when more rows exist.",
        title="Products",
    )
    total: int = Field(
        ...,
        description="Total active products for the brand within the caller's catalog scope, counted before any per-row projection drops.",
        title="Total",
    )


class ImageMatch(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    product: MerchantProductListItem
    visual_similarity: float = Field(
        ...,
        alias="visualSimilarity",
        description="Cosine similarity. Higher values indicate visually closer listings.",
        title="Visualsimilarity",
    )


class MerchantProductUrlLookupResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    cache_status: Literal["hit", "miss", "refresh"] | str | None = Field(
        None, alias="cacheStatus", title="Cachestatus"
    )
    canonical_url: str | None = Field(
        None,
        alias="canonicalUrl",
        description="For catalog_extractor results this is null unless page-declared evidence is available. For shallow on-demand and client_html results: the canonical URL the product page declares (JSON-LD Product/variant url, link rel=canonical, selected Offer.url, or og:url); when the page declares none the resolver falls back to the final fetched URL (on-demand) or the caller-supplied url (client_html), so a non-null value is not proof of a declaration. Null for indexed results — we do not yet store the page-declared canonical for indexed products. For follow-up lookups use normalizedUrl (indexed, catalog_extractor, and client_html results) or resolvedUrl (shallow on-demand results), not this field.",
        title="Canonicalurl",
    )
    catalog_display_name: str | None = Field(
        None, alias="catalogDisplayName", title="Catalogdisplayname"
    )
    catalog_key: str | None = Field(None, alias="catalogKey", title="Catalogkey")
    matched_via: str | None = Field(
        None,
        alias="matchedVia",
        description="Debug: which probe arm of the URL lookup ladder resolved the product — normalized_alias | exact | normalized_exact | loose | structural_alias | learned_alias:<rule_id>. Absent for on-demand results and legacy paths. Informational only; values may be extended.",
        title="Matchedvia",
    )
    normalized_url: str | None = Field(
        None,
        alias="normalizedUrl",
        description="Stable URL for this product that callers should reuse on follow-up lookups. For indexed results this is the matched product's stored normalized URL, falling back to its exact indexed URL for legacy rows. For client_html results it is Octogen's deterministic normalization of requestedUrl, falling back to canonicalUrl when the caller supplied no URL. That normalization forces https, strips leading www., fragments and known tracking params, and sorts remaining query params. For catalog extraction it uses shared normalization; for shallow on-demand results reuse resolvedUrl instead.",
        title="Normalizedurl",
    )
    product: MerchantProductView
    request_id: str | None = Field(None, alias="requestId", title="Requestid")
    requested_url: str | None = Field(
        None,
        alias="requestedUrl",
        description="The URL the caller submitted, echoed verbatim. For client_html results this is the variant-qualified identity: storefronts commonly record a shopper's variant selection only in URL query parameters, and canonicalUrl conventionally drops them — key on this field when variants must stay distinct.",
        title="Requestedurl",
    )
    resolution: ProductResolutionMetadata | None = None
    resolved_url: str | None = Field(
        None,
        alias="resolvedUrl",
        description="Final fetched URL for shallow resolution; crawler-accepted URL for catalog extraction. Populated for on-demand results only.",
        title="Resolvedurl",
    )
    source: Literal["indexed", "on_demand", "client_html"] | str = Field(
        ..., title="Source"
    )
    source_base_url: str | None = Field(
        None, alias="sourceBaseUrl", title="Sourcebaseurl"
    )
    warnings: list[str] | None = Field(
        None,
        description="Stable, deduplicated warning codes for on-demand and\nclient-HTML results. Renames or removals are breaking changes; clients should\ntolerate unknown additions. Current successful-response vocabulary:\n\n| Code | Overview |\n| --- | --- |\n| `source_url_missing` | The client-HTML request omitted `url`. |\n| `multiple_product_nodes` | Multiple JSON-LD product candidates were found; the strongest was selected. |\n| `variant_url_no_match` | The selected candidate URL did not match the submitted URL; this can be a sibling product or the same product with query parameters dropped. |\n| `malformed_json_ld` | At least one malformed JSON-LD block was skipped. |\n| `canonical_invalid` | The page declared a canonical URL with an unusable hostname—often because two URLs were accidentally concatenated. Octogen discarded it and tried another URL source. |\n| `canonical_cross_origin` | The canonical URL's hostname is neither the submitted hostname nor its parent or subdomain. This may indicate cross-site or incorrect product metadata. |\n| `canonical_listing_page` | The canonical URL looks like a parent listing or category page. |\n| `price_currency_missing` | A price was extracted without a currency. |\n| `product_fields_clamped` | One or more extracted fields were adjusted to fit API limits—for example, long text was truncated, extra or invalid image URLs were removed, or a negative price was omitted. |\n\nFor shallow and client-HTML resolution, a missing canonical URL produces\n`404 product_not_found`, not a warning in a successful response. Catalog\nextraction can succeed with a null canonicalUrl. See the integration guide for selection rules, edge cases,\nand recommended handling.\n",
        title="Warnings",
    )


class ProductRetrieveBatchResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    results: list[ProductRetrieveResult] = Field(..., title="Results")


class StoreCatalogCoverage(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalog: str = Field(..., description="Catalog key.", title="Catalog")
    catalog_display_name: str = Field(
        ...,
        alias="catalogDisplayName",
        description="Human-readable display name for the catalog.",
        title="Catalogdisplayname",
    )
    computed_at: str = Field(
        ...,
        alias="computedAt",
        description="When the snapshot was computed (UTC ISO 8601).",
        title="Computedat",
    )
    fields: list[DomainField] = Field(
        ...,
        description="Populated public facets, ordered by `source` then coverage.",
        title="Fields",
    )
    price: PriceDistribution | None = Field(
        None,
        description="Current-price histogram, available when one currency is observed.",
    )
    product_count: int = Field(
        ...,
        alias="productCount",
        description="Distinct active product URLs in the catalog.",
        title="Productcount",
    )
    profile: StoreProfile | None = Field(
        None,
        description="Precomputed discovery profile for this catalog, or null when no usable profile is published: missing, revoked, expired, invalid, or temporarily unavailable profiles are null. Current public catalog eligibility and registry identity are rechecked. Coverage is still available when null. Empty profiles retain their zero-product evidence. Profile counts and timestamps belong to its own generation.",
    )


class StoreCoverageResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    catalogs: list[StoreCatalogCoverage] = Field(
        ...,
        description="One entry per catalog serving the domain, sorted by catalog. A shared domain does not imply that catalogs are the same store.",
        title="Catalogs",
    )
    host: str = Field(
        ...,
        description="Normalized requested domain; retained for compatibility.",
        title="Host",
    )


class StoreSearchResponse(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        populate_by_name=True,
    )
    results: list[StoreSearchResult] = Field(..., title="Results")


class FindByImageResponse(BaseModel):
    model_config = ConfigDict(
        extra="allow",
        populate_by_name=True,
    )
    brand_status: Literal["not_requested", "filtered", "fallback"] | str = Field(
        ...,
        alias="brandStatus",
        description="not_requested for image alone, filtered for brand matches, fallback for an image-only retry after an empty brand search.",
        title="Brandstatus",
    )
    items: list[ImageMatch] = Field(..., title="Items")
    method: str = Field(..., title="Method")
    request_id: str = Field(
        ...,
        alias="requestId",
        description="Server-generated request ID for support.",
        title="Requestid",
    )
