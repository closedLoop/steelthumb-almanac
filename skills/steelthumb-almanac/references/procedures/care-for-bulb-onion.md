---
type: Procedure
title: Care for and investigate bulb onion
description: Bulbs for fresh use; UK spring-set and seed routes, separate Minnesota transplant/day-length
  context.
status: draft
sources:
- id: umn-onion
  title: Growing onions in home gardens — UMN Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-onions
- id: rhs-onion
  title: How to grow onions — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/onions/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/bulb-onion.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: moisture
    kind: recommendation
    statement: Maintain moisture during growth; check below the surface with a trowel. Stop watering when
      bulbs reach full size and tops begin falling.
    applicability:
      conditions: Minnesota bulb-onion guidance; not a universal day-length rule.
    evidence:
    - source_id: umn-onion
      relation: supports
      locator: Watering
  - id: bolting
    kind: recommendation
    statement: Remove developing flower stems promptly; flowering reduces bulb storage suitability.
    applicability:
      conditions: RHS UK bulb onions; distinguish seeds, spring sets, and transplants.
    evidence:
    - source_id: rhs-onion
      relation: supports
      locator: Removing flowers
  - id: cold
    kind: descriptive
    statement: Spring cold can trigger bolting.
    applicability:
      conditions: RHS UK bulb onions; distinguish seeds, spring sets, and transplants.
    evidence:
    - source_id: rhs-onion
      relation: supports
      locator: Problem Solving
---

# Care for and investigate bulb onion

Maintain growth and investigate the specified failure.

Scope: Bulbs for fresh use; UK spring-set and seed routes, separate Minnesota transplant/day-length context.

Before starting, identify the route and crop stage from [planting](plant-bulb-onion.md); have water or harvest tools appropriate to the steps below.

## Steps and supported decisions

<a id="moisture"></a>
Maintain moisture during growth; check below the surface with a trowel. Stop watering when bulbs reach full size and tops begin falling.[^umn-onion]

<a id="bolting"></a>
Remove developing flower stems promptly; flowering reduces bulb storage suitability.[^rhs-onion]

<a id="cold"></a>
Spring cold can trigger bolting.[^rhs-onion]

## Follow-up and unresolved decisions

Suggested checks: distinguish a central flower stem from ordinary leaves or naturally falling mature tops. If flowering, use the removal step above and plan prompt use rather than relying on storage; inspect remaining plants for new flower stems. For small bulbs without flowering, check the supplier’s day-length group, local season, spacing, and moisture record; unexplained stunting needs local diagnosis.

[Crop card and remaining gaps](../crops/bulb-onion.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^umn-onion]: [Growing onions in home gardens — UMN Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-onions).
[^rhs-onion]: [How to grow onions — RHS Advice Team](https://www.rhs.org.uk/vegetables/onions/grow-your-own).
