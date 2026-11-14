---
type: Procedure
title: Harvest beet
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
  - id: roots
    kind: recommendation
    statement: Loosen soil with a hand fork and lift alternate roots at golf-ball size; harvest remaining
      roots no larger than a cricket ball.
    applicability:
      conditions: RHS UK table-beet guidance; root harvest with limited leaf picking.
    evidence:
    - source_id: rhs-beet
      relation: supports
      locator: Harvesting
  - id: leaves
    kind: recommendation
    statement: For continued root growth, pick only a few leaves and leave at least four or five leaves
      per plant.
    applicability:
      conditions: RHS UK table-beet guidance; root harvest with limited leaf picking.
    evidence:
    - source_id: rhs-beet
      relation: supports
      locator: Harvesting
  - id: timing
    kind: recommendation
    statement: Utah gives 60–80 days from seeding for mature roots, varying by cultivar.
    applicability:
      conditions: Utah table-beet guidance.
    evidence:
    - source_id: usu-beet
      relation: supports
      locator: How to Harvest and Store Beets
    quantity:
      property: time_to_mature_root
      unit: d
      min: 60
      max: 80
      basis: From seeding; Utah, cultivar dependent.
---

# Harvest beet

Recognize readiness and collect the intended edible part.

Scope: Table beets for roots and limited leaf picking; UK sowing/plug routes and Utah growth context.

## Steps and supported decisions

<a id="roots"></a>
Loosen soil with a hand fork and lift alternate roots at golf-ball size; harvest remaining roots no larger than a cricket ball.[^rhs-beet]

<a id="leaves"></a>
For continued root growth, pick only a few leaves and leave at least four or five leaves per plant.[^rhs-beet]

<a id="timing"></a>
Utah gives 60–80 days from seeding for mature roots, varying by cultivar.[^usu-beet]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

Record leaf picking separately from root harvest, including leaves retained, so an attempted dual harvest is not mistaken for evidence of unchanged root yield.

[Crop card and unresolved decisions](../crops/beet.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^rhs-beet]: [How to grow beetroot — RHS Advice Team](https://www.rhs.org.uk/vegetables/beetroot/grow-your-own).
[^usu-beet]: [How to grow beets in your garden — Utah State University Extension](https://extension.usu.edu/yardandgarden/research/beets-in-the-garden).
