---
type: Procedure
title: Plan and open a purchased golden oyster block
description: Conditional North Spore prepared-block guidance with conflicting opening
  instructions and regional dependencies retained.
status: draft
sources:
- id: ns-fruiting-booklet
  title: North Spore Fruiting Block Instruction Booklet — Golden Oyster and general
    care sections
  resource: https://cdn.shopify.com/s/files/1/2418/8179/files/FruitingBlockBookletUpdated.pdf?v=1675891153
- id: ns-golden
  title: Golden Oyster Fruiting Block — North Spore
  resource: https://northspore.com/products/golden-oyster-fruiting-block
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ns-booklet-opening
    kind: descriptive
    statement: The booklet’s golden-oyster method folds spare plastic back, positions
      the block face upward, and opens it with a diagonal cut or an X across the top.
    applicability:
      conditions: Existing labeled North Spore golden oyster prepared block; regional
        growing/disposal suitability and matching lot instructions must be resolved
        first.
    evidence:
    - source_id: ns-fruiting-booklet
      relation: supports
      locator: Printed p. 5 (PDF p. 4), Golden Oyster, How to initiate fruiting
  - id: ns-web-opening
    kind: descriptive
    statement: The product webpage instead specifies a 2–3-inch slit below the top
      seam, pinning inside the upright bag, then removal of the top with sidewalls
      about 4 inches above the block.
    applicability:
      conditions: Existing labeled North Spore golden oyster prepared block; regional
        growing/disposal suitability and matching lot instructions must be resolved
        first.
    evidence:
    - source_id: ns-golden
      relation: supports
      locator: How to initiate fruiting
  - id: ns-stage-settings
    kind: descriptive
    statement: The webpage lists 65–80°F, 98–100% RH for primordia, 88–95% RH for
      fruitbodies, and CO₂ below 1,000 ppm for both stages.
    applicability:
      conditions: Existing labeled North Spore golden oyster prepared block; regional
        growing/disposal suitability and matching lot instructions must be resolved
        first.
    evidence:
    - source_id: ns-golden
      relation: supports
      locator: Temp, Humidity, & CO2 Guide
  - id: ns-light
    kind: recommendation
    statement: For artificial lighting, the booklet recommends a daily 12-hour light
      period.
    applicability:
      conditions: North Spore general prepared-block guidance applied to its golden-oyster
        branch; light intensity and geometry not supplied.
    evidence:
    - source_id: ns-fruiting-booklet
      relation: supports
      locator: PDF p. 2, Environmental Conditions, Light
  - id: ns-airflow-check
    kind: recommendation
    statement: For elongated stems and unusual growth, the booklet identifies high
      CO₂ as a possible cause and suggests increasing fan speed or cleaning the filter
      to improve air exchange.
    applicability:
      conditions: North Spore general prepared-block troubleshooting applied to golden
        oyster; not a complete diagnosis or environmental containment specification.
    evidence:
    - source_id: ns-fruiting-booklet
      relation: supports
      locator: Printed p. 17 (PDF p. 10), Elongated stems and unusual growth
  relations:
  - predicate: applies_to
    target: /crops/golden-oyster.md
---

# Plan and open a purchased golden oyster block

This conditional procedure concerns an existing labeled [golden oyster](../crops/golden-oyster.md) prepared block, not spawn production or an instruction to introduce the species into a new region. Read the [regional planning guide](../guides/golden-oyster-regional-planning.md) before obtaining or opening a block. Confirm a suitable local growing and [spent-block handling plan](dispose-golden-oyster-blocks.md); a chamber is not a demonstrated escape-prevention system.

Have the matching product instructions, a controllable growing space, temperature/RH/CO₂ monitoring appropriate to that space, lighting, a cutting tool and a harvest plan. The source's settings do not specify airflow capacity, filter design or sensor placement. Obtain those details for the actual equipment. Record the supplier, lot and instruction version; this recordkeeping is an editorial addition.

## Resolve the opening method

<a id="ns-booklet-opening"></a>
The booklet’s golden-oyster method folds spare plastic back, positions the block face upward, and opens it with a diagonal cut or an X across the top.[^ns-fruiting-booklet]

<a id="ns-web-opening"></a>
The product webpage instead specifies a 2–3-inch slit below the top seam, pinning inside the upright bag, then removal of the top with sidewalls about 4 inches above the block.[^ns-golden]

These are alternatives in the supplier’s own documents, not sequential steps. Before cutting, confirm which applies to the delivered block. The webpage also includes an optional refrigerator treatment; the booklet’s golden-oyster section does not. No combined chill-and-opening route is adopted here. The product page shows a discontinued label alongside generic sales copy; do not infer current availability from this reference.

## Configure the matched growing space

<a id="ns-stage-settings"></a>
The webpage lists 65–80°F, 98–100% RH for primordia, 88–95% RH for fruitbodies, and CO₂ below 1,000 ppm for both stages.[^ns-golden]

These values agree with the booklet’s golden-oyster panel. They are supplier settings, not a universal physiological range. The separate Mushroom Mountain strain description is not used to extend this product’s upper temperature limit. Match the measurement locations to the equipment instructions rather than assuming room, bag interior and substrate readings are interchangeable.

<a id="ns-light"></a>
For artificial lighting, the booklet recommends a daily 12-hour light period.[^ns-fruiting-booklet]

## Observe development

<a id="ns-airflow-check"></a>
For elongated stems and unusual growth, the booklet identifies high CO₂ as a possible cause and suggests increasing fan speed or cleaning the filter to improve air exchange.[^ns-fruiting-booklet]

Editorial task check: compare actual CO₂ and humidity readings, fan operation and filter condition with the matched equipment plan before adjusting. Record the change and subsequent development. Cleaning a filter or increasing airflow is not evidence that escaping spores have been eliminated. If growth remains abnormal or the block's identity/condition is uncertain, seek the supplier's assessment before harvesting for food.

Continue to [harvest and food-use limits](harvest-golden-oyster.md). Substrate formulation, pasteurization/inoculation, repeat-flush treatment, complete chamber engineering and region-specific production remain unresolved. [Source notes](../sources/golden-oyster-research.md) preserve the document disagreement and inspection scope.

[^ns-fruiting-booklet]: [North Spore Fruiting Block Instruction Booklet — Golden Oyster and general care sections](https://cdn.shopify.com/s/files/1/2418/8179/files/FruitingBlockBookletUpdated.pdf?v=1675891153).
[^ns-golden]: [Golden Oyster Fruiting Block — North Spore](https://northspore.com/products/golden-oyster-fruiting-block).
