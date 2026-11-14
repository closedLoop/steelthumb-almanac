---
type: Procedure
title: Direct sow celtuce
description: Seed covering, emergence checks and thinning for enlarged-stem lettuce.
status: draft
sources:
- id: johnnys-celtuce
  title: 'Johnny’s Selected Seeds — Celtuce: Key Growing Information; accessed 2026-09-28'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/celtuce-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: For spring direct sowing, Johnny’s places celtuce seeds about 1 inch apart in rows 12–18
      inches apart and covers them about 1/8 inch deep.
    applicability:
      conditions: Johnny’s supplier guidance for celtuce; direct-seeded spring soil-bed route, not a named
        cultivar trial.
    evidence:
    - source_id: johnnys-celtuce
      relation: supports
      locator: CULTURE, direct-seeding paragraphs
    quantity:
      property: sowing_depth
      unit: inches
      value: 0.125
      basis: Seed covering depth; initial and row spacing retained separately in statement.
  - id: emerge
    kind: recommendation
    statement: Keep the seedbed surface moist; Johnny’s expects emergence in 3–5 days, longer in cold
      weather, and warns that germination is poor above 75°F (24°C).
    applicability:
      conditions: Johnny’s supplier guidance for celtuce; direct-seeded spring soil-bed route, not a named
        cultivar trial.
    evidence:
    - source_id: johnnys-celtuce
      relation: supports
      locator: CULTURE, final two paragraphs
    quantity:
      property: emergence_interval
      unit: days
      min: 3
      max: 5
      basis: Supplier interval with cold-weather qualification; not a guarantee.
  - id: thin
    kind: recommendation
    statement: Thin direct-sown celtuce to 8 inches between plants.
    applicability:
      conditions: Johnny’s supplier guidance for celtuce; direct-seeded spring soil-bed route, not a named
        cultivar trial.
    evidence:
    - source_id: johnnys-celtuce
      relation: supports
      locator: CULTURE, final sentence
    quantity:
      property: plant_spacing
      unit: inches
      value: 8
      basis: Final within-row spacing for direct sowing.
  relations:
  - predicate: applies_to
    target: /crops/celtuce.md
---

# Direct sow celtuce

Use labeled [celtuce](../crops/celtuce.md) seed and the [drained site](tend-and-harvest-celtuce.md#site). Retain the packet and lot. Select a locally suitable cool-season window; this supplier spring route is not a worldwide calendar.

<a id="sow"></a>
For spring direct sowing, Johnny’s places celtuce seeds about 1 inch apart in rows 12–18 inches apart and covers them about 1/8 inch deep.[^johnnys-celtuce]

<a id="emerge"></a>
Keep the seedbed surface moist; Johnny’s expects emergence in 3–5 days, longer in cold weather, and warns that germination is poor above 75°F (24°C).[^johnnys-celtuce]

<a id="thin"></a>
Thin direct-sown celtuce to 8 inches between plants.[^johnnys-celtuce]

Editorial execution: prepare and mark the seedbed, sow and cover, firm gently, then observe moisture and emergence before thinning. Record seedbed temperature when emergence is uneven. Distinguish warm-soil failure from cold-delayed emergence before resowing; compare depth, crusting, seed-lot condition and wet/dry patches. Seek lot-specific advice if failure persists.

This procedure selects the supplier's continuous-row branch. It does not combine cluster sowing or transplant spacing with that branch. Nursery hardening and transplant instructions need their own full task review before adoption. Pot depth, medium and final container count remain unestablished. Continue [care and stem harvest](tend-and-harvest-celtuce.md). [Sources](../sources/celtuce-research.md).


[^johnnys-celtuce]: [Johnny’s Selected Seeds — Celtuce: Key Growing Information; accessed 2026-09-28](https://www.johnnyseeds.com/growers-library/vegetables/greens/celtuce-key-growing-information.html).
