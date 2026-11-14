---
type: Procedure
title: Care for radicchio and investigate poor heading
description: Moisture, feeding and preliminary flowering or emergence checks.
status: draft
sources:
- id: rhs-chicory
  title: RHS Advice Team — How to Grow Chicory
  resource: https://www.rhs.org.uk/vegetables/chicory/grow-your-own
- id: johnny-radicchio
  title: Johnny’s Selected Seeds — Radicchio Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/radicchio-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: Water thoroughly during dry weather.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Watering
  - id: feed
    kind: recommendation
    statement: Container chicory receives general-purpose liquid feed every two weeks in summer; ground
      crops generally need no extra feed.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Plant Care — Feeding
    quantity:
      property: container_feeding_interval
      unit: week
      value: 2
      basis: Summer; dilution depends on product label and medium.
  - id: bolting
    kind: descriptive
    statement: Heat, dryness and early cold exposure can lead to flowering instead of leaf production.
    applicability:
      conditions: RHS UK non-forcing chicory guidance applied to heading radicchio; select a locally suitable
        variety.
    evidence:
    - source_id: rhs-chicory
      relation: supports
      locator: Problem Solving
  - id: germination-optimum
    kind: descriptive
    statement: Johnny’s THERMAL DORMANCY section gives an optimum soil temperature of 60–68°F.
    applicability:
      conditions: Generic radicchio supplier guidance; conflicts with its DIRECT SEEDING passage.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: THERMAL DORMANCY
    quantity:
      property: reported_optimum_soil_temperature
      unit: degF
      min: 60
      max: 68
      basis: Thermal Dormancy section; unresolved internal source disagreement.
  - id: germination-peak
    kind: descriptive
    statement: Its DIRECT SEEDING section places the highest germination percentage near 75°F, depending
      on variety and seed lot.
    applicability:
      conditions: Generic radicchio supplier guidance; conflicts with its THERMAL DORMANCY passage.
    evidence:
    - source_id: johnny-radicchio
      relation: supports
      locator: DIRECT SEEDING
    quantity:
      property: reported_peak_germination_temperature
      unit: degF
      value: 75
      basis: Approximate value in Direct Seeding section; variety and lot dependent.
  relations:
  - predicate: applies_to
    target: /crops/radicchio.md
---

# Care for radicchio and investigate poor heading

Begin with established plants from [sowing](sow-radicchio.md) or [transplanting](transplant-radicchio.md). Retain variety, planting dates, recent temperatures, irrigation history and any fertilizer label.

<a id="water"></a>
Water thoroughly during dry weather.[^rhs-chicory]

<a id="feed"></a>
Container chicory receives general-purpose liquid feed every two weeks in summer; ground crops generally need no extra feed.[^rhs-chicory]

<a id="bolting"></a>
Heat, dryness and early cold exposure can lead to flowering instead of leaf production.[^rhs-chicory]

## Investigate poor heading

Editorial sequence: distinguish a rising flower stalk from an immature leafy rosette and from basal collapse. Compare actual stage with the variety description; check moisture and recent temperature exposure. Correct an identified dry-soil episode using the water instruction above and observe subsequent growth. This is not a claim that watering reverses an existing flower stalk. Unexplained collapse or lesions need local diagnosis rather than an assumed fertilizer deficiency. Record the response and use the findings to choose the next season/variety.

<a id="temperature-disagreement"></a>
## Germination-temperature disagreement

<a id="germination-optimum"></a>
Johnny’s THERMAL DORMANCY section gives an optimum soil temperature of 60–68°F.[^johnny-radicchio]

<a id="germination-peak"></a>
Its DIRECT SEEDING section places the highest germination percentage near 75°F, depending on variety and seed lot.[^johnny-radicchio] These are unresolved passages in the same source, not independent experiments. The nursery’s shading threshold remains its own instruction; do not turn it into a universal optimum. Check the actual packet or obtain supplier clarification for the lot before prescribing one exact temperature.

Editorial moisture monitoring applies to pots too, but the source gives no universal liters per plant. Container depth and named-cultivar layout still require evidence. [Harvest](harvest-radicchio.md) · [Crop](../crops/radicchio.md) · [Sources](../sources/radicchio-research.md).


[^rhs-chicory]: [RHS Advice Team — How to Grow Chicory](https://www.rhs.org.uk/vegetables/chicory/grow-your-own).

[^johnny-radicchio]: [Johnny’s Selected Seeds — Radicchio Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/radicchio-key-growing-information.html).
