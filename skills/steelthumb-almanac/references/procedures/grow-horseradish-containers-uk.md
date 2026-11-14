---
type: Procedure
title: Grow horseradish in UK containers
description: Root-piece planting and container care, with product-specific feeding inputs.
status: draft
sources:
- id: rhs-horseradish
  title: RHS Advice Team — How to Grow Horseradish
  resource: https://www.rhs.org.uk/herbs/horseradish/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Plant root pieces in UK spring or early summer, in sun or partial shade.
    applicability:
      conditions: RHS container root-piece route; regional calendar.
    evidence:
    - source_id: rhs-horseradish
      relation: supports
      locator: Planting
  - id: pot
    kind: recommendation
    statement: Use a pot at least 30 cm wide and deep, peat-free multipurpose compost, and no more than
      three root pieces.
    applicability:
      conditions: Root-piece branch; young potted plants have a different count.
    evidence:
    - source_id: rhs-horseradish
      relation: supports
      locator: Planting
    quantity:
      property: minimum_container_dimension
      unit: cm
      value: 30
      basis: Minimum width and depth; up to three root pieces per container.
  - id: depth
    kind: recommendation
    statement: Insert each root upright with its top 5 cm below the compost surface; cover and water.
    applicability:
      conditions: Identify the top from the supplier before planting.
    evidence:
    - source_id: rhs-horseradish
      relation: supports
      locator: Planting
    quantity:
      property: root_top_depth
      unit: cm
      value: 5
      basis: Compost surface to upper end of vertical root piece.
  - id: water
    kind: recommendation
    statement: Keep container compost evenly moist during growth; moving pots into shade can help in hot
      weather.
    applicability:
      conditions: UK container route, not saturated media or a hydroponic recipe.
    evidence:
    - source_id: rhs-horseradish
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: Use a general-purpose granular feed in spring for container plants.
    applicability:
      conditions: One RHS alternative; product rate is not supplied here.
    evidence:
    - source_id: rhs-horseradish
      relation: supports
      locator: Feeding
  relations:
  - predicate: applies_to
    target: /crops/horseradish.md
---

# Grow horseradish in UK containers

Gather labeled [horseradish](../crops/horseradish.md) roots, a drained pot, the specified compost, water, a dibber and a suitable labeled fertilizer. Confirm root orientation and the product's container dose before starting. Do not substitute a ground-area fertilizer rate.

<a id="site"></a>
Plant root pieces in UK spring or early summer, in sun or partial shade.[^rhs-horseradish]

<a id="pot"></a>
Use a pot at least 30 cm wide and deep, peat-free multipurpose compost, and no more than three root pieces.[^rhs-horseradish]

<a id="depth"></a>
Insert each root upright with its top 5 cm below the compost surface; cover and water.[^rhs-horseradish]

<a id="water"></a>
Keep container compost evenly moist during growth; moving pots into shade can help in hot weather.[^rhs-horseradish]

<a id="feed"></a>
Use a general-purpose granular feed in spring for container plants.[^rhs-horseradish]

Editorial layout: distribute the selected root pieces across the available pot surface, keeping their upper ends at the prescribed depth. The source gives a maximum count rather than a tested within-pot spacing. Label the pot and record stock, count and planting date. Inspect moisture regularly, adjust watering to the compost condition and follow the chosen product's label. This is not an experimentally optimized plant density or fertilizer program.

<a id="investigate"></a>
## Investigate decline and spread

If leaves flop, inspect compost moisture before watering: dryness is a check, not a sufficient diagnosis. For decline in wet compost, review drainage and inspect roots; do not treat unexplained decay by adding water or feed. The [source comparison](../sources/horseradish-research.md) retains Minnesota's disease cautions rather than assuming all decline is drought. Seek local identification for persistent damage.

Inspect the area around pots for unwanted shoots and record any escape. Root pieces should not be scattered while repotting; the [crop's persistence warning](../crops/horseradish.md#persistence) explains why. No fabric-bag or drainage-hole containment trial was inspected. Follow [harvest and replanting](harvest-horseradish-containers.md), then watch for regrowth. Severe-winter pot protection and hot-climate suitability need local evidence.


[^rhs-horseradish]: [RHS Advice Team — How to Grow Horseradish](https://www.rhs.org.uk/herbs/horseradish/grow-your-own).
