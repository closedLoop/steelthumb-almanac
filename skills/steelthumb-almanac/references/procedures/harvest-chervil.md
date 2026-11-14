---
type: Procedure
title: Harvest chervil leaves
description: Selective picking or a measured bulk cut with conditional regrowth.
status: draft
sources:
- id: rhs-chervil
  title: RHS Advice Team — How to grow chervil
  resource: https://www.rhs.org.uk/herbs/chervil/grow-your-own
- id: johnny-chervil
  title: Johnny’s Selected Seeds — Fine Curled chervil, growing information
  resource: https://www.johnnyseeds.com/herbs/chervil/fine-curled-organic-chervil-seed-3523G.11.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Once plants are at least 10 cm tall, take a few tender young leaves from each plant.
    applicability:
      conditions: RHS UK cultivated leaf chervil; regional seasonal guidance.
    evidence:
    - source_id: rhs-chervil
      relation: supports
      locator: Harvesting
    quantity:
      property: minimum_picking_height
      unit: cm
      value: 10
      basis: Plant height for selective leaf harvest, not cut height.
  - id: cut
    kind: recommendation
    statement: For a larger harvest, cut stems back to 5–7.5 cm; healthy plants may produce another flush.
    applicability:
      conditions: RHS UK cultivated leaf chervil; regional seasonal guidance.
    evidence:
    - source_id: rhs-chervil
      relation: supports
      locator: Harvesting
    quantity:
      property: retained_stem_height
      unit: cm
      min: 5
      max: 7.5
      basis: Height remaining after bulk cut; regrowth is conditional.
  - id: supplier-harvest
    kind: recommendation
    statement: Johnny’s places its preferred leaf harvest just before flowering.
    applicability:
      conditions: Fine Curled supplier flavor-stage direction; no numerical maturity guarantee.
    evidence:
    - source_id: johnny-chervil
      relation: supports
      locator: HARVEST
  relations:
  - predicate: applies_to
    target: /crops/chervil.md
---

# Harvest chervil leaves

Use your labeled cultivated crop and clean cutting tools for the bulk cut. Choose selective picking or a larger cut based on current growth; do not confuse plant-height readiness with the stem height to retain.

<a id="pick"></a>
Once plants are at least 10 cm tall, take a few tender young leaves from each plant.[^rhs-chervil]

<a id="cut"></a>
For a larger harvest, cut stems back to 5–7.5 cm; healthy plants may produce another flush.[^rhs-chervil]

<a id="supplier-harvest"></a>
Johnny’s places its preferred leaf harvest just before flowering.[^johnny-chervil]

Record the cutting date and whether new leaves appear. A flowering plant should be assessed through the [replacement guidance](care-for-chervil.md#bolting); no fixed regrowth interval or guaranteed repeat yield is established. Storage, drying, seed harvest and cuisine-specific preparation need separate evidence. [Crop card](../crops/chervil.md).


[^rhs-chervil]: [RHS Advice Team — How to grow chervil](https://www.rhs.org.uk/herbs/chervil/grow-your-own).
[^johnny-chervil]: [Johnny’s Selected Seeds — Fine Curled chervil, growing information](https://www.johnnyseeds.com/herbs/chervil/fine-curled-organic-chervil-seed-3523G.11.html).
