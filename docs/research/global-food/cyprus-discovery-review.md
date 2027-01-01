# Cyprus food-map reconciliation

Codex, 2026-12-31; working tree after `869494b`. Previous goal turn was progress. This contributor inventory expands regional research ownership; it publishes no new horticultural or food-preparation claim.

## Evidence and screening scope

Read both original government-hosted HTML panels of [Gastronomical Map of Cyprus](https://publications.gov.cy/assets/user/publications/2022/2022_040/HTML/) and its [second panel](https://publications.gov.cy/assets/user/publications/2022/2022_040/HTML/2/), including publication credit **PIO 40/2022**. Source ID: `cyprus-gastronomical-map-2022`. The Department of Agriculture map was published by the Press and Information Office. Read all 35 numbered product-entry descriptions; no geography was inferred from image positions. This is a selective food-product map, not a botanical census or an exhaustive regional crop inventory.

The [crosswalk](cyprus-discovery.csv) contains 18 joins from 17 product entries. Entry 28 receives separate species-level research owners. Labels are concise discovery descriptors; source spellings are retained where identity needs investigation. No nutrient, health, yield, preservation, distillation, legal-registration or food-safety recommendation is adopted. The map and its illustrations are not redistributed.

Screening decisions for the other 18 numbered entries:

- Entries 1, 2, 6, 10, 14, 15, 18, 25, 26, 27, 30 and 34 primarily describe animal products. No crop target is inferred from them; fish compatibility in aquaponics remains its own system question.
- Entries 3, 7, 8, 9, 17 and 35 are mixed or general prepared-food categories. Incidental ingredients are not an exhaustive inventory and are not all expanded into joins in this pass. A later culinary-ingredient inventory can assess them explicitly.

Plant-focused products and one clearly identified fermentation input are retained. Entry numbers rather than page-position assumptions anchor all joins. Inclusion means a research lead, not a complete recipe or a claim that home processing is feasible.

## Registry changes and identity boundaries

Two candidates are newly queued with blank profile and route-review fields:

- `corylus-maxima`: the existing [European hazelnut hub](../../../skills/steelthumb-almanac/references/crops/european-hazelnut.md) explicitly excludes this species. Local selection identity and its relationship to nursery naming require independent botanical and grower evidence.
- `pistacia-atlantica-resin`: resin purpose requires separate research from the [Pistacia vera nut hub](../../../skills/steelthumb-almanac/references/crops/pistachio.md). The source discusses imported resin; source mention does not demonstrate current local harvest or home feasibility. Chewing-use description is not permission to recommend unidentified resin.

The remaining joins are 15 purpose reviews and one existing mapping. Regional selections and processing purposes are not new species by default. Rose, almond, fig and olive entries share research owners where appropriate. The taro mapping points to existing Cyprus work while its full growing/handling route remains incomplete. All mapped targets retain globally unassessed status.

Existing-target next actions now reference this crosswalk. No cultivar profile is fabricated from a regional product name. Searches of target IDs/names and crop scientific-name references found no existing owner for either new candidate; the explicit hazelnut exclusion is preserved rather than erased.

## Next work and quality gate

1. Establish botanical and stock identity for the two new candidates, then inspect propagation, mature-space, climate and home-growing feasibility before authoring a route.
2. Resolve named regional stock and food purposes in the existing crop hubs, starting with the two hazelnut species and Arakapas mandarin.
3. Research actual processing methods separately from cultural descriptions; preserve source communities and authorship.
4. Reconcile other regional horticultural inventories and later revisit ingredients omitted from this product-focused pass. No Cyprus or global completeness claim follows from this map.

Cultivation rubric: not assessed, because this increment creates no cultivation route. Discovery gate: original descriptions and publication credit inspected, inclusion/exclusion decisions documented, locators and joins retained, missing evidence explicit. Existing concept rubric scores are not inherited by these regional mappings.

## Skill reflection and validation

No skill amendment needed. Existing guidance already distinguishes inventory membership, taxonomic identity, culinary purpose and growing feasibility. The existing discovery checker supports this HTML locator schema; no additional tooling or ontology change is needed.

Registry generation passed: 514 candidates, 500 linked profiles, 22 system queues. Discovery validation passed: 18 joins, comprising one existing, two new and 15 purpose reviews. Contributor relative links, queued-state checks and `git diff --check` passed. Manually checked entry numbering, species split, exclusions and target ownership. Bundle content is unchanged, so its latest checkout/standalone validation remains the preceding content increment. Administrative validation cannot establish source truth, suitability or exhaustive coverage.
