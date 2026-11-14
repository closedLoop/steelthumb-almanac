---
type: Procedure
title: Care for summer and winter savory
description: Shared rooted-plant setup, moisture checks and species-specific seasonal investigation.
status: draft
sources:
- id: rhs-savory
  title: RHS Advice Team — How to Grow Savory
  resource: https://www.rhs.org.uk/herbs/savory/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: plant
    kind: recommendation
    statement: Plant rooted savory in warming spring soil after acclimatization, retaining its previous
      growing depth and at least 20 cm from neighboring plants.
    applicability:
      conditions: Summer or winter savory, RHS UK garden guidance; not an established global climate prescription.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Planting
    quantity:
      property: minimum_neighbor_spacing
      unit: cm
      value: 20
      basis: RHS ground planting; supplier row layouts remain separate.
  - id: pot
    kind: recommendation
    statement: Use a draining pot at least 20 cm wide and deep, with peat-free soil-based compost and
      horticultural grit up to 25% by volume; place it in warm sun.
    applicability:
      conditions: Summer or winter savory, RHS UK garden guidance; not an established global climate prescription.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_container_width_and_depth
      unit: cm
      value: 20
      basis: Both dimensions; grit upper limit is a volume fraction.
  - id: water
    kind: recommendation
    statement: Water new savory plants in first-year dry spells and containers as needed in dry weather;
      avoid waterlogging.
    applicability:
      conditions: Summer or winter savory, RHS UK garden guidance; not an established global climate prescription.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Watering
  - id: feed
    kind: recommendation
    statement: RHS calls for no ground feeding; for pots occupied longer than a year, it advises general
      granular fertilizer in late spring or early summer.
    applicability:
      conditions: Summer or winter savory, RHS UK garden guidance; not an established global climate prescription.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Feeding
  - id: winter
    kind: recommendation
    statement: Protect winter savory from excess winter rain; for continued winter leaf growth, put pots
      somewhere bright, cool and frost-free.
    applicability:
      conditions: Winter savory in RHS UK conditions; no guaranteed winter yield.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Winter protection; Harvesting
  - id: season
    kind: descriptive
    statement: Summer savory dies in autumn in the RHS seasonal route; winter savory can lose leaves in
      very cold weather.
    applicability:
      conditions: Summer or winter savory, RHS UK garden guidance; not an established global climate prescription.
    evidence:
    - source_id: rhs-savory
      relation: supports
      locator: Choosing What To Grow; Winter protection
  relations:
  - predicate: applies_to
    target: /crops/summer-savory.md
  - predicate: applies_to
    target: /crops/winter-savory.md
---

# Care for summer and winter savory

Begin with labeled [summer savory](../crops/summer-savory.md) or [winter savory](../crops/winter-savory.md), recording species, age, weather and system. Choose one rooted plant per minimum pot as an editorial layout, not a sourced optimal count. The source ground-depth instruction is extended to the pot as an explicit implementation choice: retain the root-ball level, firm gently and water in. Confirm drainage before planting.

<a id="plant"></a>
Plant rooted savory in warming spring soil after acclimatization, retaining its previous growing depth and at least 20 cm from neighboring plants.[^rhs-savory]

<a id="pot"></a>
Use a draining pot at least 20 cm wide and deep, with peat-free soil-based compost and horticultural grit up to 25% by volume; place it in warm sun.[^rhs-savory]

<a id="water"></a>
Water new savory plants in first-year dry spells and containers as needed in dry weather; avoid waterlogging.[^rhs-savory]

<a id="feed"></a>
RHS calls for no ground feeding; for pots occupied longer than a year, it advises general granular fertilizer in late spring or early summer.[^rhs-savory]

<a id="winter"></a>
Protect winter savory from excess winter rain; for continued winter leaf growth, put pots somewhere bright, cool and frost-free.[^rhs-savory]

<a id="season"></a>
Summer savory dies in autumn in the RHS seasonal route; winter savory can lose leaves in very cold weather.[^rhs-savory]

For a pot older than a year, obtain the fertilizer label's rate and suitability for the actual compost before feeding; “general granular” is not a reproducible dose. This leaves that nutrient decision partial. Young annual pots do not automatically inherit the established perennial feeding branch.

<a id="investigate"></a>
## Investigate decline

Editorial check: distinguish summer savory approaching seasonal death from a perennial losing some leaves in cold weather, and both from plants declining while the root zone stays saturated. Record species label, recent temperatures, drainage holes and whether the medium remains wet. Autumn timing alone does not exclude a pest or root problem. RHS identifies excess winter rain as a root-rot risk; wet roots are a reason to investigate, not a confirmed pathogen diagnosis.[^rhs-savory]

Restore drainage or rain shelter where that problem is observed; do not add water merely because foliage wilts. Shelter must retain ventilation. Observe new growth and moisture after the adjustment; persistent collapse or uncertain identity requires local plant-health advice. No fungicide, precise moisture threshold or root-rot cure is established. Summer annual replacement uses [new seed](establish-summer-savory.md); perennial pruning has the [source-specific boundary](harvest-savory-leaves.md#winter-pruning) below.

[Harvest](harvest-savory-leaves.md) · [Sources](../sources/savory-research.md). Severe winter, tropical heat, fabric bags and controlled-system nutrient solutions require separate research.


[^rhs-savory]: [RHS Advice Team — How to Grow Savory](https://www.rhs.org.uk/herbs/savory/grow-your-own).
