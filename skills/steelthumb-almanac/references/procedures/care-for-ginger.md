---
type: Procedure
title: Care for ginger and investigate decline
description: Water, feeding, shade and initial root-health checks for the Florida container route.
status: draft
sources:
- id: uf-ginger
  title: Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374
  resource: https://ask.ifas.ufl.edu/publication/EP638
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: feed
    kind: recommendation
    statement: One UF option is 15-5-15 soluble fertilizer at 100 ppm nitrogen with each irrigation; these
      are guidance rates, not established nutrient requirements.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Planting, Soil, and Irrigation — fertilizer options and qualification
    quantity:
      property: irrigation_solution_nitrogen
      unit: mg/L
      value: 100
      basis: 100 ppm N in dilute water-based solution; fertilizer analysis 15-5-15, not 100 ppm product.
  - id: shade
    kind: recommendation
    statement: Provide 25–40% summer shade in Florida, particularly during establishment.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Provide adequate shade
    quantity:
      property: shade_fraction
      unit: '%'
      min: 25
      max: 40
      basis: Florida summer; not a global optimum.
  - id: moisture
    kind: recommendation
    statement: Avoid waterlogging; drought can curl leaves before tip burn and yellowing.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Planting, Soil, and Irrigation; Avoid biotic stresses
  - id: rot
    kind: recommendation
    statement: Discard rotten plants and their medium; sanitize affected equipment before reuse.
    applicability:
      conditions: Edible ginger, Zingiber officinale; UF/IFAS Florida container guidance, not a universal
        climate recipe.
    evidence:
    - source_id: uf-ginger
      relation: supports
      locator: Avoid biotic stresses, especially root pathogens
  relations:
  - predicate: applies_to
    target: /crops/ginger.md
---

# Care for ginger and investigate decline

Use the [establishment route](establish-ginger.md), with water access and the actual fertilizer label. Record irrigation events, medium condition, shade and symptoms. Choose one feeding program; this procedure adopts only the soluble option below.

<a id="feed"></a>
One UF option is 15-5-15 soluble fertilizer at 100 ppm nitrogen with each irrigation; these are guidance rates, not established nutrient requirements.[^uf-ginger]

<a id="shade"></a>
Provide 25–40% summer shade in Florida, particularly during establishment.[^uf-ginger]

<a id="moisture"></a>
Avoid waterlogging; drought can curl leaves before tip burn and yellowing.[^uf-ginger]

<a id="rot"></a>
Discard rotten plants and their medium; sanitize affected equipment before reuse.[^uf-ginger]

## Applying the feed option

Editorial calculation: a product containing 15% nitrogen by mass supplies 100 mg N in approximately 0.667 g product per litre of final solution (100 ÷ 0.15 = 666.7 mg product). Confirm the actual analysis, solubility and label directions; account for fertilizer already in the medium. This is concentration arithmetic, not a second dose or a reason to irrigate an already wet container. Irrigation volume depends on the container and observed moisture; it is not specified by the concentration.

## Investigate and follow up

Suggested observation sequence: inspect the medium and drainage, then distinguish dry-medium leaf curling from decline despite wet medium, and inspect any accessible rhizome for softness or discoloration. Symptoms alone do not identify a pathogen. Correct the observed moisture/drainage problem and monitor subsequent growth; obtain plant-health diagnosis for continuing decline before reusing suspect stock. Record the intervention separately from later outcome.

Before dormant-season holding, obtain a stage-specific watering and feeding plan; this active-growth procedure does not prescribe winter irrigation. [Harvest](harvest-ginger.md) is a separate decision. The [regional guide](../guides/ginger-regional-routes.md) records a different hilling practice for Delaware soil production.

[Crop hub](../crops/ginger.md) · [Source notes](../sources/ginger-research.md).


[^uf-ginger]: [Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374](https://ask.ifas.ufl.edu/publication/EP638).
