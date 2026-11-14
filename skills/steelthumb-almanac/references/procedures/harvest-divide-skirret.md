---
type: Procedure
title: Harvest and divide skirret
description: Dormant lifting, root selection and retention of living planting material.
status: draft
sources:
- id: rhs-skirret
  title: RHS — Sium sisarum
  resource: https://www.rhs.org.uk/plants/82232/sium-sisarum/details
- id: go-skirret
  title: Garden Organic — Skirret
  resource: https://www.gardenorganic.org.uk/how-to-grow-skirret
- id: iv-skirret-harvest
  title: Incredible Vegetables — Skirret harvesting in the sun
  resource: https://incrediblevegetables.co.uk/skirret-harvesting-sun/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Lift and divide dormant skirret clumps during the UK November-to-March period, retaining
      sections to replant.
    applicability:
      conditions: UK seasonal route; use dormancy, not those months, when researching another hemisphere.
    evidence:
    - source_id: rhs-skirret
      relation: supports
      locator: Cultivation
  - id: cutback
    kind: recommendation
    statement: Cut back skirret stems before lifting roots.
    applicability:
      conditions: Root-harvest branch; RHS also permits early-spring pruning.
    evidence:
    - source_id: rhs-skirret
      relation: supports
      locator: Pruning
  - id: age
    kind: recommendation
    statement: Garden Organic advises waiting until the second year for the main root harvest.
    applicability:
      conditions: Age-based guidance, not a measured yield or an extra two-year wait after buying an older
        crown.
    evidence:
    - source_id: go-skirret
      relation: supports
      locator: Troubleshooting; Growing notes
    quantity:
      property: harvest_year
      unit: year
      value: 2
      basis: Second year of plant growth; not a guaranteed maturity interval.
  - id: woody
    kind: recommendation
    statement: Garden Organic recommends keeping plants well watered to reduce woody-core problems.
    applicability:
      conditions: Guidance without a reported comparative trial; not proof that moisture alone controls
        texture.
    evidence:
    - source_id: go-skirret
      relation: supports
      locator: Troubleshooting
  - id: offsets
    kind: recommendation
    statement: Separate crown-top growing tips with some root attached and pot them in compost to develop
      before planting out.
    applicability:
      conditions: Incredible Vegetables propagation method; no pot size, medium formula or rooting interval
        established.
    evidence:
    - source_id: iv-skirret-harvest
      relation: supports
      locator: Second paragraph; offset image captions
  relations:
  - predicate: applies_to
    target: /crops/skirret.md
---

# Harvest and divide skirret

For established labeled [skirret](../crops/skirret.md), retain the age and planting record. Gather a lifting tool, containers for harvested roots, labels and compost-filled nursery pots if keeping offsets.

<a id="season"></a>
Lift and divide dormant skirret clumps during the UK November-to-March period, retaining sections to replant.[^rhs-skirret]

<a id="cutback"></a>
Cut back skirret stems before lifting roots.[^rhs-skirret]

<a id="age"></a>
Garden Organic advises waiting until the second year for the main root harvest.[^go-skirret]

<a id="woody"></a>
Garden Organic recommends keeping plants well watered to reduce woody-core problems.[^go-skirret]

<a id="offsets"></a>
Separate crown-top growing tips with some root attached and pot them in compost to develop before planting out.[^iv-skirret-harvest]

Editorial handling sequence: loosen soil beside and beneath the clump with a fork, support it while lifting, and expose the crown sufficiently to distinguish roots from rooted growing tips. Inspect a sample root for usable size and texture. Separate the food portion from clearly labeled living propagation material; retain rooted crown sections for replanting or pot the offsets described above. The fork technique is an editorial implementation of lifting, not a tool specification from the cited sources.

Use the [establishment procedure](establish-care-skirret-crowns.md) and stock-specific planting directions for retained crowns. Monitor potted offsets for continued growth; obtain nursery guidance on planting depth and readiness before moving them to the bed. A detached eating root without a growing tip is not treated here as a proven propagule. Record texture and subsequent regrowth separately. This collection does not yet provide food preparation, storage or a complete nursery environment protocol. [Sources](../sources/skirret-research.md).


[^rhs-skirret]: [RHS — Sium sisarum](https://www.rhs.org.uk/plants/82232/sium-sisarum/details).
[^go-skirret]: [Garden Organic — Skirret](https://www.gardenorganic.org.uk/how-to-grow-skirret).
[^iv-skirret-harvest]: [Incredible Vegetables — Skirret harvesting in the sun](https://incrediblevegetables.co.uk/skirret-harvesting-sun/).
