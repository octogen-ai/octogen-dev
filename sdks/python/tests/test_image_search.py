"""Published image and stock search contract, without a live photo upload."""

import json

import pytest
import respx
from octogen_ai_sdk import (
    FindByImageRequest,
    FindByImageResponse,
    ImageSource,
    OctogenClient,
    ProductEnrichment,
)
from pydantic import ValidationError

URL = "https://shop.test/coat.jpg"
BASE = "https://api.octogen.ai/v1"


@respx.mock
async def test_image_search() -> None:
    route = respx.post(f"{BASE}/products/find-by-image").respond(
        200,
        json={
            "requestId": "abc",
            "method": "visual-v1",
            "brandStatus": "fallback",
            "items": [
                {
                    "product": {"productUrl": "https://shop.test/coat", "uuid": "p"},
                    "visualSimilarity": 0.88,
                }
            ],
        },
    )
    async with OctogenClient(api_key="key") as client:
        page = await client.find_products_by_image(image={"url": URL}, brand="Brand")
        assert json.loads(route.calls.last.request.content) == {
            "image": {"url": URL},
            "brand": "Brand",
        }
        assert isinstance(page, FindByImageResponse)
        assert page.brand_status == "fallback"
        assert page.items[0].visual_similarity == 0.88
        assert page.items[0].product.product_url == "https://shop.test/coat"
        request = FindByImageRequest(image=ImageSource(b64="YQ=="))
        await client.find_products_by_image(request=request)
        assert json.loads(route.calls.last.request.content) == {
            "image": {"b64": "YQ=="}
        }
        with pytest.raises(TypeError):
            await client.find_products_by_image(request=request, brand="other")
        assert route.call_count == 2


@pytest.mark.parametrize(
    "image",
    [
        {},
        {"url": URL, "b64": "YQ=="},
        {"url": None, "b64": "YQ=="},
        {"url": "http://shop.test/a"},
        {"url": URL + "#fragment"},
        {"url": "https://a:b@shop.test"},
        {"url": "https://shop.test:8080"},
        {"b64": ""},
        {"b64": "data:image/jpeg;base64,YQ=="},
    ],
)
def test_bad_image_source(image: dict[str, str | None]) -> None:
    with pytest.raises(ValidationError):
        ImageSource.model_validate(image)


@respx.mock
async def test_stock_and_secondary_colors() -> None:
    route = respx.post(f"{BASE}/products/search").respond(
        200,
        json={
            "items": [],
            "effectiveQuery": {"text": "coat", "understood": True, "inStockOnly": True},
        },
    )
    async with OctogenClient(api_key="key") as client:
        page = await client.search_products(q="coat", in_stock_only=True)
        assert json.loads(route.calls.last.request.content)["in_stock_only"] is True
        assert page.effective_query and page.effective_query.in_stock_only
    enriched = ProductEnrichment.model_validate(
        {"all_colors": [{"color": "navy", "color_family": "blue", "share": 0.9}]}
    )
    assert enriched.all_colors and enriched.all_colors[0].color == "navy"
