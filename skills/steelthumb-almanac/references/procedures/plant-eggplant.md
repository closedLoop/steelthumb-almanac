---
type: Procedure
title: Plant eggplant (aubergine)
description: Outdoor Little Prince F1 fruit crop from seed/transplants; supplier ground and pot route
  supplemented with Minnesota care and harvest actions.
status: draft
sources:
- id: renee-little-prince
  title: Little Prince Container Eggplant — Renee’s Garden
  resource: https://www.reneesgarden.com/collections/renees-specialty-container-varieties/products/eggplant-container-little-prince
- id: umn-eggplant
  title: Growing eggplant in home gardens — UMN Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-eggplant
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/eggplant.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: seed
    kind: recommendation
    statement: Start Little Prince indoors 6–8 weeks before nights reach 55°F; sow ¼ inch deep and 1 inch
      apart in seed-starting mix, keep moist at 80–85°F, and provide strong light.
    applicability:
      conditions: Renee’s Little Prince F1 eggplant only; supplier directions, not comparative trial evidence.
    evidence:
    - source_id: renee-little-prince
      relation: supports
      locator: Best to Start Indoors
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Little Prince F1; seed-starting mix at 80–85°F.
  - id: pot-up
    kind: recommendation
    statement: At 2 inches tall, move seedlings into 4-inch pots; maintain at 70–75°F and feed at half
      strength every two weeks, then gradually acclimate outdoors.
    applicability:
      conditions: Renee’s Little Prince F1 eggplant only; supplier directions, not comparative trial evidence.
    evidence:
    - source_id: renee-little-prince
      relation: supports
      locator: Best to Start Indoors
    quantity:
      property: pot_up_seedling_height
      unit: in
      value: 2
      basis: Move to 4-inch pots; named supplier route.
  - id: transplant
    kind: recommendation
    statement: Plant robust, well-rooted seedlings outside only when nights stay above 55°F; in garden
      beds, use full sun and compost-amended soil, spacing 2 feet apart.
    applicability:
      conditions: Renee’s Little Prince F1 eggplant only; supplier directions, not comparative trial evidence.
    evidence:
    - source_id: renee-little-prince
      relation: supports
      locator: Transplant In Garden Beds; Growing Notes
    quantity:
      property: minimum_night_temperature
      unit: degF
      value: 55
      basis: Outdoors only when nights remain above this value; Little Prince F1.
  - id: pot
    kind: recommendation
    statement: For Little Prince, plant one seedling in a pot 12 inches across and deep, with new, high-quality
      potting mix.
    applicability:
      conditions: Renee’s Little Prince F1 eggplant only; supplier directions, not comparative trial evidence.
    evidence:
    - source_id: renee-little-prince
      relation: supports
      locator: Transplant In Pots; Growing Notes
    quantity:
      property: container_width_and_depth
      unit: in
      value: 12
      basis: Both dimensions; one Little Prince F1 per pot.
  - id: set-support
    kind: recommendation
    statement: Preserve the root ball, set at its previous soil level, firm and water; install plant supports
      at planting.
    applicability:
      conditions: Minnesota eggplant guidance, used to supplement a named supplier route.
    evidence:
    - source_id: umn-eggplant
      relation: supports
      locator: Transplanting — Treatment
  - id: timing
    kind: descriptive
    statement: The supplier lists 10–21 days to germinate and approximately 65 days from transplanting
      to harvest.
    applicability:
      conditions: Renee’s Little Prince F1 eggplant only; supplier directions, not comparative trial evidence.
    evidence:
    - source_id: renee-little-prince
      relation: supports
      locator: Quick Info
    quantity:
      property: maturity_interval
      unit: day
      value: 65
      basis: Approximate supplier estimate from transplanting, not sowing; separate germination estimate
        in statement.
---

# Plant eggplant (aubergine)

Establish the chosen planting material.

Scope: Outdoor Little Prince F1 fruit crop from seed/transplants; supplier ground and pot route supplemented with Minnesota care and harvest actions.

## Before starting

Obtain Little Prince seed or labeled healthy plants, seed-starting mix and lights if sowing, and a measured pot or prepared bed. Have support, water, a labeled fertilizer, and sharp shears. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="seed"></a>
Start Little Prince indoors 6–8 weeks before nights reach 55°F; sow ¼ inch deep and 1 inch apart in seed-starting mix, keep moist at 80–85°F, and provide strong light.[^renee-little-prince]

<a id="pot-up"></a>
At 2 inches tall, move seedlings into 4-inch pots; maintain at 70–75°F and feed at half strength every two weeks, then gradually acclimate outdoors.[^renee-little-prince]

<a id="transplant"></a>
Plant robust, well-rooted seedlings outside only when nights stay above 55°F; in garden beds, use full sun and compost-amended soil, spacing 2 feet apart.[^renee-little-prince]

<a id="pot"></a>
For Little Prince, plant one seedling in a pot 12 inches across and deep, with new, high-quality potting mix.[^renee-little-prince]

<a id="set-support"></a>
Preserve the root ball, set at its previous soil level, firm and water; install plant supports at planting.[^umn-eggplant]

<a id="timing"></a>
The supplier lists 10–21 days to germinate and approximately 65 days from transplanting to harvest.[^renee-little-prince]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-eggplant.md). Use the container moisture-check step in care; the Minnesota field rainfall schedule is not a pot-watering dose.

[Crop card and remaining gaps](../crops/eggplant.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^renee-little-prince]: [Little Prince Container Eggplant — Renee’s Garden](https://www.reneesgarden.com/collections/renees-specialty-container-varieties/products/eggplant-container-little-prince).
[^umn-eggplant]: [Growing eggplant in home gardens — UMN Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-eggplant).
