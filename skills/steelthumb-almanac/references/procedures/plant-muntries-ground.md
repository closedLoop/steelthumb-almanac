---
type: Procedure
title: Plant nursery-grown muntries in the ground
description: Root-ball-based planting sequence with an explicit nursery-handling decision
  and local establishment inputs.
status: draft
sources:
- id: bunnings-muntries
  title: Bunnings Australia — How to grow muntries; author and revision date unspecified
  resource: https://www.bunnings.com.au/diy-advice/garden/planting-and-growing/how-to-grow-muntries
- id: tucker-muntries
  title: Tucker Bush — Muntries, Kunzea pomifera, undated supplier page
  resource: https://tuckerbush.com.au/muntries-kunzea-pomifera/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: hole
    kind: recommendation
    statement: Dig the hole twice the root-ball width and equal to its depth.
    applicability:
      conditions: Australian retailer ground-planting guidance for identified nursery-grown
        Kunzea pomifera; local season, spacing and stock handling must be resolved.
    evidence:
    - source_id: bunnings-muntries
      relation: supports
      locator: How to grow and care for muntries, planting paragraph
    quantity:
      property: hole_to_rootball_width_ratio
      value: 2
      unit: ratio
      basis: Hole width relative to actual root ball; equal depth is a separate dimension
        retained in the statement.
  - id: roots
    kind: descriptive
    statement: Bunnings advises gently loosening potting mix to free roots; Tucker
      Bush advises avoiding root disturbance.
    applicability:
      conditions: Australian retailer ground-planting guidance for identified nursery-grown
        Kunzea pomifera; local season, spacing and stock handling must be resolved.
    evidence:
    - source_id: bunnings-muntries
      relation: supports
      locator: How to grow and care for muntries, planting paragraph
    - source_id: tucker-muntries
      relation: supports
      locator: Flowering/care paragraph
  - id: place
    kind: recommendation
    statement: Centre the plant, backfill, firm the soil and water thoroughly.
    applicability:
      conditions: Australian retailer ground-planting guidance for identified nursery-grown
        Kunzea pomifera; local season, spacing and stock handling must be resolved.
    evidence:
    - source_id: bunnings-muntries
      relation: supports
      locator: How to grow and care for muntries, planting paragraph
  - id: water
    kind: recommendation
    statement: Water regularly during initial establishment.
    applicability:
      conditions: Australian retailer ground-planting guidance for identified nursery-grown
        Kunzea pomifera; local season, spacing and stock handling must be resolved.
    evidence:
    - source_id: bunnings-muntries
      relation: supports
      locator: How often should you water and feed muntries?, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/muntries.md
---

# Plant nursery-grown muntries in the ground

## Resolve the planting plan

Use correctly identified [muntries](../crops/muntries.md) nursery stock with a recorded supplier and clone where known. Choose a locally suitable planting period and site, resolve spacing for the actual groundcover or [trellis](train-muntries-trellis.md) arrangement using the [irrigated-layout examples](../guides/muntries-irrigated-layout.md) only within their stated scope, and obtain a soil/drainage and nutrition plan. These inputs are not supplied by the hole dimensions below.

<a id="roots"></a>Bunnings advises gently loosening potting mix to free roots; Tucker Bush advises avoiding root disturbance.[^bunnings-muntries][^tucker-muntries] Confirm how the supplying nursery wants this particular root ball handled before removing the pot. These directions may reflect different operations or stock conditions; the sources do not explain the boundary. Do not treat this task as authority to wash, prune or aggressively tease roots. Record the resolved handling instruction and any deviation.

Have suitable digging and watering equipment ready. The source's generic soil-amendment suggestions supply no soil-specific amount; do not invent one. Container and fabric-bag establishment are outside this procedure.

## Plant and begin care

1. <a id="hole"></a>Dig the hole twice the root-ball width and equal to its depth.[^bunnings-muntries] Measure the actual root ball rather than using the plant's canopy spread. No fixed hole size is inferred.
2. Remove the pot using the nursery-agreed handling approach. <a id="place"></a>Centre the plant, backfill, firm the soil and water thoroughly.[^bunnings-muntries] The hole-depth instruction is relative to the existing root ball; no additional burial depth is prescribed.
3. <a id="water"></a>Water regularly during initial establishment.[^bunnings-muntries] Observe the actual soil and weather and follow the local establishment plan; no fixed litres, drying threshold or automatic daily schedule is provided.

The recordkeeping and observation steps are editorial implementation guidance, not reported trial outcomes. For later flowering and fruiting, use the [maintained crop moisture guidance](../crops/muntries.md#moisture).

## Follow-up

Check whether the plant remains at the intended level and whether water drains as expected. Distinguish visibly dry soil, persistent wetness and new physical disturbance before selecting a response. Unexplained decline needs nursery or local plant-health assessment; none of these observations alone diagnoses root rot.

Record planting date, stock identity, root handling, actual watering and subsequent condition separately. Full nutrition, seasonal timing, spacing and measured establishment water inputs remain local decisions. Use the [hand-harvest task](harvest-muntries.md) for collection with locally resolved readiness; measured storage and preservation endpoints remain open. The [source record](../sources/muntries-research.md) preserves the retailer's scope and the unresolved handling boundary.

[^bunnings-muntries]: [Bunnings Australia — How to grow muntries; author and revision date unspecified](https://www.bunnings.com.au/diy-advice/garden/planting-and-growing/how-to-grow-muntries).

[^tucker-muntries]: [Tucker Bush — Muntries, Kunzea pomifera, undated supplier page](https://tuckerbush.com.au/muntries-kunzea-pomifera/).
