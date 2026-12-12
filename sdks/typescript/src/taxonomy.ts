import type { Facet, TaxonomyCategoryPage } from "./models.js";

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null && !Array.isArray(value);
}

/** The server-supported filter. Browse, abstention and older servers yield no facets. */
export function categoryFilterFacets(page: TaxonomyCategoryPage): Facet[] {
  const decision = "filterDecision" in page ? page.filterDecision : undefined;
  if (
    !isRecord(decision) ||
    (decision["kind"] !== "matched" && decision["kind"] !== "parent")
  ) {
    return [];
  }
  const category = decision["category"];
  const facets: unknown = isRecord(category) ? category["facets"] : undefined;
  if (!Array.isArray(facets)) return [];

  const result: Facet[] = [];
  for (const facet of facets as unknown[]) {
    if (!isRecord(facet)) return [];
    const { name, values } = facet;
    if (typeof name !== "string" || !Array.isArray(values) || values.length === 0)
      return [];
    if (!values.every((value: unknown): value is string => typeof value === "string"))
      return [];
    result.push({ name, values });
  }
  return result;
}
