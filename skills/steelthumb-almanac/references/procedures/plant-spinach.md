---
type: Procedure
title: Plant spinach
description: Annual spinach for leaves; UK sowing/container route and separate Utah temperature and spacing
  context.
status: draft
sources:
- id: rhs-spinach
  title: How to grow spinach — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/spinach/grow-your-own
- id: usu-spinach
  title: How to grow spinach in your garden — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/spinach-in-the-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/spinach.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: season-site
    kind: recommendation
    statement: Direct sow in sun or partial shade in mid/late spring or late summer/early autumn; choose
      a hardy variety for overwintering.
    applicability:
      conditions: UK annual spinach guidance.
    evidence:
    - source_id: rhs-spinach
      relation: supports
      locator: Sowing outdoors
  - id: depth-spacing
    kind: recommendation
    statement: The UK route sows 2.5 cm deep in rows 20 cm apart; thin to 7.5 cm, then harvest alternate
      plants to make more space.
    applicability:
      conditions: UK annual spinach guidance.
    evidence:
    - source_id: rhs-spinach
      relation: supports
      locator: Sowing outdoors; Thinning out
  - id: container
    kind: recommendation
    statement: Use peat-free multipurpose potting compost in a container at least 30 cm wide and deep.
    applicability:
      conditions: UK annual spinach guidance.
    evidence:
    - source_id: rhs-spinach
      relation: supports
      locator: Sowing outdoors
  - id: utah-alternative
    kind: recommendation
    statement: Utah sows ½ inch deep with 3 inches between plants and 12 inches between rows.
    applicability:
      conditions: Utah annual spinach guidance.
    evidence:
    - source_id: usu-spinach
      relation: supports
      locator: Plants; Planting and Spacing
  - id: emergence
    kind: recommendation
    statement: Utah reports 7–10 days to emerge, with best germination at soil temperatures of 55–65°F;
      above 80°F reduces germination.
    applicability:
      conditions: Utah annual spinach guidance.
    evidence:
    - source_id: usu-spinach
      relation: supports
      locator: Plants
    quantity:
      property: emergence_time
      unit: d
      min: 7
      max: 10
      basis: From sowing; best soil temperature 55–65°F.
---

# Plant spinach

Establish the selected crop in the stated ground or container route.

Scope: Annual spinach for leaves; UK sowing/container route and separate Utah temperature and spacing context.

## Before starting

Use seed labeled Spinacia oleracea and select the season on the packet. Prepare fertile moisture-retentive soil or a measured container and potting medium. Use the [outdoor grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and recording dimensions. Pot-to-fabric transfer is an editorial adaptation, not a tested bag result.

## Steps and supported decisions

<a id="season-site"></a>
Direct sow in sun or partial shade in mid/late spring or late summer/early autumn; choose a hardy variety for overwintering.[^rhs-spinach]

<a id="depth-spacing"></a>
The UK route sows 2.5 cm deep in rows 20 cm apart; thin to 7.5 cm, then harvest alternate plants to make more space.[^rhs-spinach]

<a id="container"></a>
Use peat-free multipurpose potting compost in a container at least 30 cm wide and deep.[^rhs-spinach]

<a id="utah-alternative"></a>
Utah sows ½ inch deep with 3 inches between plants and 12 inches between rows.[^usu-spinach]

<a id="emergence"></a>
Utah reports 7–10 days to emerge, with best germination at soil temperatures of 55–65°F; above 80°F reduces germination.[^usu-spinach]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After emergence or transplant establishment, check spacing and moisture and continue with [care](care-for-spinach.md).

[Crop card and unresolved decisions](../crops/spinach.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^rhs-spinach]: [How to grow spinach — RHS Advice Team](https://www.rhs.org.uk/vegetables/spinach/grow-your-own).
[^usu-spinach]: [How to grow spinach in your garden — Utah State University Extension](https://extension.usu.edu/yardandgarden/research/spinach-in-the-garden).
