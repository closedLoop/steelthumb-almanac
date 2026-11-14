---
type: Procedure
title: Plant beet
description: Table beets for roots and limited leaf picking; UK sowing/plug routes and Utah growth context.
status: draft
sources:
- id: rhs-beet
  title: How to grow beetroot — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/beetroot/grow-your-own
- id: usu-beet
  title: How to grow beets in your garden — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/beets-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/beet.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: site-season
    kind: recommendation
    statement: Direct sow in sunny, fertile, drained soil once spring soil reaches at least 7°C.
    applicability:
      conditions: RHS UK table-beet guidance; root harvest with limited leaf picking.
    evidence:
    - source_id: rhs-beet
      relation: supports
      locator: Preparing The Ground; Sowing outdoors
    quantity:
      property: minimum_sowing_soil_temperature
      unit: degC
      value: 7
  - id: depth-spacing
    kind: recommendation
    statement: For individual roots, sow 2.5 cm deep and 10 cm apart, with rows 30 cm apart; thin multiple
      seedlings to 10 cm for larger roots.
    applicability:
      conditions: RHS UK table-beet guidance; root harvest with limited leaf picking.
    evidence:
    - source_id: rhs-beet
      relation: supports
      locator: Sowing outdoors; Thinning out seedlings
  - id: container
    kind: recommendation
    statement: Choose rounded-root beets for containers. RHS specifies 40 cm minimum width for sowing
      and 40 cm width and depth for planting plugs, using peat-free multipurpose potting compost.
    applicability:
      conditions: RHS UK table-beet guidance; root harvest with limited leaf picking.
    evidence:
    - source_id: rhs-beet
      relation: supports
      locator: Sowing outdoors in containers; Planting
  - id: plugs
    kind: recommendation
    statement: Plant well-rooted plugs at least 5 cm tall after acclimating them outdoors; keep roots
      intact, firm gently, and water. Space single plugs 10 cm apart.
    applicability:
      conditions: RHS UK table-beet guidance; root harvest with limited leaf picking.
    evidence:
    - source_id: rhs-beet
      relation: supports
      locator: Planting
  - id: emergence
    kind: recommendation
    statement: Utah reports 7–14 days to emerge, with best seed germination at 55–75°F soil temperature.
    applicability:
      conditions: Utah table-beet guidance.
    evidence:
    - source_id: usu-beet
      relation: supports
      locator: Plants
    quantity:
      property: emergence_time
      unit: d
      min: 7
      max: 14
      basis: After sowing; best germination soil temperature 55–75°F.
---

# Plant beet

Establish the selected crop in the stated ground or container route.

Scope: Table beets for roots and limited leaf picking; UK sowing/plug routes and Utah growth context.

## Before starting

Choose table-beet seed or rooted plugs and decide whether roots or leaves are the main harvest. The supported dual-purpose route prioritizes roots; use rounded types for containers. Use the [outdoor grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and recording dimensions. Pot-to-fabric transfer is an editorial adaptation, not a tested bag result.

## Steps and supported decisions

<a id="site-season"></a>
Direct sow in sunny, fertile, drained soil once spring soil reaches at least 7°C.[^rhs-beet]

<a id="depth-spacing"></a>
For individual roots, sow 2.5 cm deep and 10 cm apart, with rows 30 cm apart; thin multiple seedlings to 10 cm for larger roots.[^rhs-beet]

<a id="container"></a>
Choose rounded-root beets for containers. RHS specifies 40 cm minimum width for sowing and 40 cm width and depth for planting plugs, using peat-free multipurpose potting compost.[^rhs-beet]

<a id="plugs"></a>
Plant well-rooted plugs at least 5 cm tall after acclimating them outdoors; keep roots intact, firm gently, and water. Space single plugs 10 cm apart.[^rhs-beet]

<a id="emergence"></a>
Utah reports 7–14 days to emerge, with best seed germination at 55–75°F soil temperature.[^usu-beet]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After emergence or transplant establishment, check spacing and moisture and continue with [care](care-for-beet.md).

[Crop card and unresolved decisions](../crops/beet.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^rhs-beet]: [How to grow beetroot — RHS Advice Team](https://www.rhs.org.uk/vegetables/beetroot/grow-your-own).
[^usu-beet]: [How to grow beets in your garden — Utah State University Extension](https://extension.usu.edu/yardandgarden/research/beets-in-the-garden).
