---
type: Procedure
title: Manage water and weeds in Tamil Nadu SRI rice
description: Stage-dependent irrigation and physical weeding, without imported nutrient doses.
status: draft
sources:
- id: tnau-rice-sri
  title: Tamil Nadu Agricultural University — System of Rice Intensification, Agritech portal; publication
    date unspecified
  resource: https://agritech.tnau.ac.in/agriculture/agri_cereals_rice_sri.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: early-water
    kind: recommendation
    statement: Keep field soil moist during the first ten days.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 6. Irrigation management
    quantity:
      property: initial_moist_period
      unit: day
      value: 10
      basis: Field stage after transplanting, not nursery sowing.
  - id: vegetative-water
    kind: recommendation
    statement: Until panicle initiation, refill to at most 2.5 cm when hairline cracks appear.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 6. Irrigation management
    quantity:
      property: maximum_pre_panicle_water_depth
      unit: cm
      value: 2.5
      basis: Source SRI regime; not a recommendation to allow deep cracking.
  - id: later-water
    kind: recommendation
    statement: After panicle initiation, refill to 5 cm one day after ponded water disappears.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 6. Irrigation management
    quantity:
      property: post_panicle_refill_depth
      unit: cm
      value: 5
      basis: Stage-specific refill depth, not continuously maintained flooding.
  - id: weeding
    kind: recommendation
    statement: Use a rotary or cono weeder between rows; remove weeds near rice roots manually.
    applicability:
      conditions: TNAU Tamil Nadu SRI extension route; irrigated puddled field rice, not every SRI variant
        or a hydroponic/container method. Publication date not stated.
    evidence:
    - source_id: tnau-rice-sri
      relation: supports
      locator: 7. Weed management
  relations:
  - predicate: applies_to
    target: ../systems/tamil-nadu-sri-rice.md
---

# Manage water and weeds in Tamil Nadu SRI rice

## Before starting

Use the [regional establishment route](establish-tamil-nadu-sri-rice.md) and controllable field inlets/outlets. Have a way to observe water depth and obtain cultivar-appropriate panicle-initiation recognition. The plant stage is a required input: a universal number of calendar days cannot replace it. Match any weeder to the field layout and retain a local soil-test-based nutrient plan.

<a id="early-water"></a>
Keep field soil moist during the first ten days.[^tnau-rice-sri]

<a id="vegetative-water"></a>
Until panicle initiation, refill to at most 2.5 cm when hairline cracks appear.[^tnau-rice-sri]

<a id="later-water"></a>
After panicle initiation, refill to 5 cm one day after ponded water disappears.[^tnau-rice-sri]

<a id="weeding"></a>
Use a rotary or cono weeder between rows; remove weeds near rice roots manually.[^tnau-rice-sri]

## Observe and respond

Editorial monitoring: record crop stage, water depth, disappearance of ponded water, soil-surface condition, rain, leakage and weeds. If the intended water state cannot be reached, inspect the supply, field level and outflow before repeating irrigation. Investigate persistent wilt or yellowing rather than assuming that additional water or fertilizer is the remedy. Exact nutrient inputs, diagnostic thresholds and pest management remain open.

The later refill is a cycle, not a continuous-depth prescription. Do not merge it with the conventional TNAU irrigation page or the Maine farm narrative. Plan the transition to [harvest](harvest-tamil-nadu-paddy-rice.md) using local maturity observations. [System](../systems/tamil-nadu-sri-rice.md) · [Sources](../sources/lowland-rice-research.md).


[^tnau-rice-sri]: [Tamil Nadu Agricultural University — System of Rice Intensification, Agritech portal; publication date unspecified](https://agritech.tnau.ac.in/agriculture/agri_cereals_rice_sri.html).
