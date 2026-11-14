---
type: Procedure
title: Harvest kale
description: Culinary Brassica oleracea kale for mature or baby leaves; Dwarf Green Curled container example,
  UK guidance.
status: draft
sources:
- id: rhs-kale
  title: How to grow kale — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/kale/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/kale.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: mature-picking
    kind: recommendation
    statement: For mature kale, pick two or three lower leaves per plant at a time.
    applicability:
      conditions: UK culinary kale guidance, compact selection in containers.
    evidence:
    - source_id: rhs-kale
      relation: supports
      locator: Harvesting
  - id: baby-picking
    kind: recommendation
    statement: Begin baby-leaf harvest when plants reach 10–15 cm tall, picking individual leaves from
      several plants.
    applicability:
      conditions: UK culinary kale guidance, compact selection in containers.
    evidence:
    - source_id: rhs-kale
      relation: supports
      locator: Harvesting
    quantity:
      property: plant_height_at_baby_leaf_harvest
      unit: cm
      min: 10
      max: 15
---

# Harvest kale

Recognize readiness and collect the intended edible part.

Scope: Culinary Brassica oleracea kale for mature or baby leaves; Dwarf Green Curled container example, UK guidance.

## Steps and supported decisions

<a id="mature-picking"></a>
For mature kale, pick two or three lower leaves per plant at a time.[^rhs-kale]

<a id="baby-picking"></a>
Begin baby-leaf harvest when plants reach 10–15 cm tall, picking individual leaves from several plants.[^rhs-kale]

## Follow-up and limits

The checking sequence below is an editorial application of the cited guidance; proposed observations are not field results.

After picking, inspect remaining foliage and new growth before repeating. Do not treat repeated picking as a fixed yield promise.

[Crop card and unresolved decisions](../crops/kale.md) · [Growing system](../systems/outdoor-grow-bags.md). [Shared evidence limits and source notes](../sources/next-crops-research.md).

[^rhs-kale]: [How to grow kale — RHS Advice Team](https://www.rhs.org.uk/vegetables/kale/grow-your-own).
