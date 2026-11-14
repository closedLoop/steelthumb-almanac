---
type: Procedure
title: Harvest leaf lettuce
description: Loose-leaf lettuce for repeated picking outdoors; UK route and distinct Minnesota spacing
  by harvest goal.
status: draft
sources:
- id: umn-lettuce
  title: Growing lettuce, endive and radicchio — Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-lettuce-endive-and-radicchio
- id: rhs-leaf-lettuce
  title: How to grow lettuce — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/lettuce/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/leaf-lettuce.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: repeat-picking
    kind: recommendation
    statement: Pick individual usable leaves, retaining most small leaves to allow further harvests.
    applicability:
      conditions: Minnesota leaf-lettuce guidance.
    evidence:
    - source_id: umn-lettuce
      relation: supports
      locator: Harvest
  - id: readiness
    kind: recommendation
    statement: Loose-leaf lettuce can be picked when leaves are about 10 cm long.
    applicability:
      conditions: UK loose-leaf lettuce guidance.
    evidence:
    - source_id: rhs-leaf-lettuce
      relation: supports
      locator: Harvesting
    quantity:
      property: leaf_length_at_harvest
      unit: cm
      value: 10
      basis: Approximate loose-leaf readiness.
---

# Harvest leaf lettuce

Recognize readiness and collect the intended edible part.

Scope: Loose-leaf lettuce for repeated picking outdoors; UK route and distinct Minnesota spacing by harvest goal.

## Steps and supported decisions

<a id="repeat-picking"></a>
Pick individual usable leaves, retaining most small leaves to allow further harvests.[^umn-lettuce]

<a id="readiness"></a>
Loose-leaf lettuce can be picked when leaves are about 10 cm long.[^rhs-leaf-lettuce]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

Record picking dates and retained foliage; inspect new leaf growth before the next picking. Repeated-harvest duration is an observation, not a guaranteed source value.

[Crop card and unresolved decisions](../crops/leaf-lettuce.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^umn-lettuce]: [Growing lettuce, endive and radicchio — Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-lettuce-endive-and-radicchio).
[^rhs-leaf-lettuce]: [How to grow lettuce — RHS Advice Team](https://www.rhs.org.uk/vegetables/lettuce/grow-your-own).
