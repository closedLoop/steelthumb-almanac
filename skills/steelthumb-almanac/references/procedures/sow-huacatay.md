---
type: Procedure
title: Direct sow huacatay
description: Supplier seed depth, thinning and emergence follow-up.
status: draft
sources:
- id: truelove-huacatay
  title: Truelove Seeds — Huacatay; accessed 2026-09-28
  resource: https://trueloveseeds.com/collections/truelove-seeds-farm/products/huacatay-1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Truelove advises direct sowing into warm soil after the last frost, with seeds 2–4 inches
      apart and 1/8–1/4 inch deep.
    applicability:
      conditions: Truelove Seeds farm/supplier instructions for labeled Tagetes minuta; local frost timing
        required.
    evidence:
    - source_id: truelove-huacatay
      relation: supports
      locator: Planting / harvesting notes
    quantity:
      property: sowing_depth
      unit: inches
      min: 0.125
      max: 0.25
      basis: Depth; initial seed spacing retained in statement.
  - id: spacing
    kind: recommendation
    statement: Thin Truelove huacatay to 12–24 inches between plants.
    applicability:
      conditions: Truelove Seeds farm/supplier instructions for labeled Tagetes minuta; local frost timing
        required.
    evidence:
    - source_id: truelove-huacatay
      relation: supports
      locator: Planting / harvesting notes
    quantity:
      property: plant_spacing
      unit: inches
      min: 12
      max: 24
      basis: Final between-plant spacing; row spacing not supplied.
  - id: water
    kind: recommendation
    statement: Water regularly until germination; Truelove reports that field emergence can be patchy
      and moves surplus seedlings to other positions.
    applicability:
      conditions: Truelove Seeds farm/supplier instructions for labeled Tagetes minuta; local frost timing
        required.
    evidence:
    - source_id: truelove-huacatay
      relation: supports
      locator: Planting / harvesting notes
  relations:
  - predicate: applies_to
    target: /crops/huacatay.md
---

# Direct sow huacatay

For labeled [huacatay](../crops/huacatay.md). Choose the [site](tend-and-harvest-huacatay.md#site), retain the seed lot, and use local frost evidence rather than copying another region's calendar.

<a id="sow"></a>
Truelove advises direct sowing into warm soil after the last frost, with seeds 2–4 inches apart and 1/8–1/4 inch deep.[^truelove-huacatay]

<a id="spacing"></a>
Thin Truelove huacatay to 12–24 inches between plants.[^truelove-huacatay]

<a id="water"></a>
Water regularly until germination; Truelove reports that field emergence can be patchy and moves surplus seedlings to other positions.[^truelove-huacatay]

Editorial execution: prepare the seedbed, mark planting positions, cover seed to the selected depth and check moisture without saturating the bed. Record emergence before thinning. The supplier does not establish row spacing or a transplant-readiness stage for its surplus seedlings; avoid presenting its informal relocation practice as a complete nursery protocol.

For gaps, compare actual soil warmth, seed depth, wet/dry patches and seed-lot condition. A supplier laboratory germination percentage does not predict field establishment. Check the current packet before resowing. Continue [care and picking](tend-and-harvest-huacatay.md). Numeric soil-temperature thresholds, emergence interval for this lot and container geometry remain unresolved. [Sources](../sources/huacatay-research.md).


[^truelove-huacatay]: [Truelove Seeds — Huacatay; accessed 2026-09-28](https://trueloveseeds.com/collections/truelove-seeds-farm/products/huacatay-1).
