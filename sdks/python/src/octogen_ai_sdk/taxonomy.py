"""Use a taxonomy decision to constrain a product search."""

from octogen_ai_sdk.models import Facet, TaxonomyCategoryPage


def category_filter_facets(page: TaxonomyCategoryPage) -> list[Facet]:
    """Return supported category facets, or an empty list when none are available."""
    # Read the wire name whether the SDK captured an additive field as an
    # extra or a generated model declares it as filter_decision.
    decision = page.model_dump(
        by_alias=True, include={"filterDecision", "filter_decision"}
    ).get("filterDecision")
    if not isinstance(decision, dict) or decision.get("kind") not in (
        "matched",
        "parent",
    ):
        return []
    category = decision.get("category")
    facets = category.get("facets") if isinstance(category, dict) else None
    if not isinstance(facets, list):
        return []
    result = []
    for facet in facets:
        if not isinstance(facet, dict):
            return []
        name, values = facet.get("name"), facet.get("values")
        if not isinstance(name, str) or not isinstance(values, list) or not values:
            return []
        if not all(isinstance(value, str) for value in values):
            return []
        result.append(Facet(name=name, values=values))
    return result
