---
type: Procedure
title: Care for and investigate eggplant (aubergine)
description: Outdoor Little Prince F1 fruit crop from seed/transplants; supplier ground and pot route
  supplemented with Minnesota care and harvest actions.
status: draft
sources:
- id: umd-containers-2026
  title: Growing Vegetables in Containers and Salad Tables — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-vegetables-containers-and-salad-tables
- id: umn-eggplant
  title: Growing eggplant in home gardens — UMN Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-eggplant
- id: renee-little-prince
  title: Little Prince Container Eggplant — Renee’s Garden
  resource: https://www.reneesgarden.com/collections/renees-specialty-container-varieties/products/eggplant-container-little-prince
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/eggplant.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: pot-moisture
    kind: recommendation
    statement: Check medium below the surface before watering; when needed, wet the whole container and
      allow excess water to drain. Check daily until familiar with its drying pattern.
    applicability:
      conditions: General container vegetables; applied here to eggplant.
    evidence:
    - source_id: umd-containers-2026
      relation: supports
      locator: Watering containers; How often to water
  - id: moisture
    kind: recommendation
    statement: Maintain consistent soil moisture; avoid shallow, light watering.
    applicability:
      conditions: Minnesota eggplant guidance, used to supplement a named supplier route.
    evidence:
    - source_id: umn-eggplant
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: Feed with all-purpose fertilizer every few weeks through the growing season.
    applicability:
      conditions: Renee’s Little Prince F1 eggplant only; supplier directions, not comparative trial evidence.
    evidence:
    - source_id: renee-little-prince
      relation: supports
      locator: Growing Notes
  - id: failure
    kind: descriptive
    statement: Poor flowering can accompany heat above 90°F, drought, or nights below 60°F or above 70°F;
      excess nitrogen can produce leafy plants slow to fruit.
    applicability:
      conditions: Minnesota eggplant guidance, used to supplement a named supplier route.
    evidence:
    - source_id: umn-eggplant
      relation: supports
      locator: Transplanting — Climate; Soil pH and fertility
    quantity:
      property: day_heat_risk_threshold
      unit: degF
      value: 90
      basis: Above this temperature; source also identifies night-temperature and drought risks, not a
        diagnosis.
---

# Care for and investigate eggplant (aubergine)

Maintain growth and investigate the specified failure.

Scope: Outdoor Little Prince F1 fruit crop from seed/transplants; supplier ground and pot route supplemented with Minnesota care and harvest actions.

Before starting, identify the route and crop stage from [planting](plant-eggplant.md); have water or harvest tools appropriate to the steps below.

## Steps and supported decisions

<a id="pot-moisture"></a>
Check medium below the surface before watering; when needed, wet the whole container and allow excess water to drain. Check daily until familiar with its drying pattern.[^umd-containers-2026]

<a id="moisture"></a>
Maintain consistent soil moisture; avoid shallow, light watering.[^umn-eggplant]

<a id="feed"></a>
Feed with all-purpose fertilizer every few weeks through the growing season.[^renee-little-prince]

<a id="failure"></a>
Poor flowering can accompany heat above 90°F, drought, or nights below 60°F or above 70°F; excess nitrogen can produce leafy plants slow to fruit.[^umn-eggplant]

## Follow-up and unresolved decisions

Suggested check: distinguish absence of flowers from flowers present without fruit. Record night/day temperatures, medium moisture and fertilizer history. If plants are leafy without flowers, review excessive nitrogen; if flowering is poor during temperature extremes, compare the next flowering period under suitable conditions. Correct an identified watering or product-label error rather than adding feed speculatively. Persistent flowers-without-fruit needs local pollination/plant-health diagnosis; record fruit set afterward without assuming the response worked.

[Crop card and remaining gaps](../crops/eggplant.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^umd-containers-2026]: [Growing Vegetables in Containers and Salad Tables — University of Maryland Extension](https://extension.umd.edu/resource/growing-vegetables-containers-and-salad-tables).
[^umn-eggplant]: [Growing eggplant in home gardens — UMN Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-eggplant).
[^renee-little-prince]: [Little Prince Container Eggplant — Renee’s Garden](https://www.reneesgarden.com/collections/renees-specialty-container-varieties/products/eggplant-container-little-prince).
