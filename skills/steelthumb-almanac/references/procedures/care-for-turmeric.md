---
type: Procedure
title: Care for turmeric and investigate decline
description: Scoped container feeding and moisture observation, with separate field fertility inputs.
status: draft
sources:
- id: uf-turmeric
  title: Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374
  resource: https://ask.ifas.ufl.edu/publication/EP638
- id: iisr-turmeric
  title: 'ICAR-IISR — Turmeric: Good Agricultural Practices, September 2019'
  resource: https://spices.res.in/storage/app/public/pdfs/TURMERIC/1ENG.pdf
- id: tnau-turmeric
  title: TNAU Agritech — Turmeric crop guidance
  resource: https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_turmeric.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: feed
    kind: recommendation
    statement: UF gives 15-5-15 soluble fertilizer at 100 ppm nitrogen per irrigation as one guidance
      option, not an established nutrient requirement.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Planting, Soil, and Irrigation, fertilizer options and qualification
    quantity:
      property: irrigation_nitrogen_concentration
      unit: mg/L
      value: 100
      basis: Dilute solution ppm N; not mass of product.
  - id: dormant
    kind: recommendation
    statement: Do not fertilize dormant winter plants.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Planting, Soil, and Irrigation, fertilizer qualification
  - id: rot
    kind: recommendation
    statement: Avoid waterlogging; discard rotten plants and affected medium, and sanitize contaminated
      equipment before reuse.
    applicability:
      conditions: Curcuma longa rhizome production; Florida UF/IFAS container guidance.
    evidence:
    - source_id: uf-turmeric
      relation: supports
      locator: Avoid biotic stresses, especially root pathogens
  - id: field-nutrition
    kind: recommendation
    statement: Base mineral nutrient additions on soil analysis and the crop requirement.
    applicability:
      conditions: Indian turmeric soil production; field amounts do not transfer directly to pots.
    evidence:
    - source_id: iisr-turmeric
      relation: supports
      locator: PDF page 7, Crop management for cultivation
  - id: weed
    kind: recommendation
    statement: Remove weeds as necessary.
    applicability:
      conditions: Turmeric field production in Tamil Nadu; local soil, season and cultivar selection required.
    evidence:
    - source_id: tnau-turmeric
      relation: supports
      locator: Intercultivation
  relations:
  - predicate: applies_to
    target: /crops/turmeric.md
---

# Care for turmeric and investigate decline

Use the [planting task](plant-turmeric.md). Record active versus dormant stage, water events, medium condition, stock source and fertilizer product. Select a single fertilizer program; do not stack this soluble option with the source's alternative granular programs.

<a id="feed"></a>
UF gives 15-5-15 soluble fertilizer at 100 ppm nitrogen per irrigation as one guidance option, not an established nutrient requirement.[^uf-turmeric]

<a id="dormant"></a>
Do not fertilize dormant winter plants.[^uf-turmeric]

<a id="rot"></a>
Avoid waterlogging; discard rotten plants and affected medium, and sanitize contaminated equipment before reuse.[^uf-turmeric]

<a id="field-nutrition"></a>
Base mineral nutrient additions on soil analysis and the crop requirement.[^iisr-turmeric]

<a id="weed"></a>
Remove weeds as necessary.[^tnau-turmeric]

## Applying and observing

Editorial arithmetic: for a product with 15% nitrogen by mass, 100 mg N/L requires 0.667 g product/L of final solution. Confirm label directions and existing medium fertilizer. The concentration does not define watering frequency or volume; check medium moisture and drainage before irrigating. Maintain moderate moisture during active growth as described by UF, adjusting water to conditions.[^uf-turmeric]

Suggested diagnostic record: distinguish decline in dry medium from decline in persistently wet medium, then inspect accessible rhizomes for soft/discolored tissue. Record timing and whether new growth improves after correcting the observed condition. Persistent decline needs plant-health diagnosis; yellow foliage alone does not identify either maturity or a pathogen.

Light remains a local setup decision. UF's numeric shade range explicitly names ginger and galangal; this procedure does not relabel it as a turmeric optimum. Establishing a turmeric-specific light recipe is a priority follow-up, especially for protected or hot sites. No pesticide program or winter irrigation schedule is implied.

[Harvest](harvest-turmeric.md) · [Crop hub](../crops/turmeric.md) · [Research boundaries](../guides/turmeric-production-boundaries.md).


[^uf-turmeric]: [Fisher and colleagues — Ginger, Galangal, and Turmeric Production in Florida, ENH1374](https://ask.ifas.ufl.edu/publication/EP638).
[^iisr-turmeric]: [ICAR-IISR — Turmeric: Good Agricultural Practices, September 2019](https://spices.res.in/storage/app/public/pdfs/TURMERIC/1ENG.pdf).
[^tnau-turmeric]: [TNAU Agritech — Turmeric crop guidance](https://agritech.tnau.ac.in/horticulture/horti_spice%20crops_turmeric.html).
