---
type: Procedure
title: Plant swiss chard
description: Leaf-beet crop for repeated leaf/stalk picking, not swollen-root beet production; UK ground
  and pot routes.
status: draft
sources:
- id: rhs-chard
  title: How to grow chard — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/chard/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/swiss-chard.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: site
    kind: recommendation
    statement: Grow in fertile, moisture-retentive, well-drained soil, in sun or light summer shade.
    applicability:
      conditions: RHS UK chard for leaves and stalks.
    evidence:
    - source_id: rhs-chard
      relation: supports
      locator: Sowing outdoors
  - id: seed
    kind: recommendation
    statement: For UK April–July sowing, sow 2.5 cm deep, initially 10 cm apart, with rows 45 cm apart.
      Thin to 30 cm for mature plants or 5 cm for baby leaves.
    applicability:
      conditions: RHS UK chard for leaves and stalks.
    evidence:
    - source_id: rhs-chard
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 2.5
      basis: UK April–July; mature vs baby-leaf spacing differs.
  - id: pot
    kind: recommendation
    statement: Use a container at least 40 cm wide and deep with peat-free multipurpose compost; sow at
      the ground depth and spacing.
    applicability:
      conditions: RHS UK chard for leaves and stalks.
    evidence:
    - source_id: rhs-chard
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_width_and_depth
      unit: cm
      value: 40
      basis: Both dimensions; retain intended harvest-stage spacing.
---

# Plant swiss chard

Establish the chosen planting material.

Scope: Leaf-beet crop for repeated leaf/stalk picking, not swollen-root beet production; UK ground and pot routes.

## Before starting

Select chard seed and choose baby-leaf or mature-stalk harvest before laying out spacing. Have prepared soil or the specified potting compost, water, and scissors. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="site"></a>
Grow in fertile, moisture-retentive, well-drained soil, in sun or light summer shade.[^rhs-chard]

<a id="seed"></a>
For UK April–July sowing, sow 2.5 cm deep, initially 10 cm apart, with rows 45 cm apart. Thin to 30 cm for mature plants or 5 cm for baby leaves.[^rhs-chard]

<a id="pot"></a>
Use a container at least 40 cm wide and deep with peat-free multipurpose compost; sow at the ground depth and spacing.[^rhs-chard]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-swiss-chard.md). 

[Crop card and remaining gaps](../crops/swiss-chard.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^rhs-chard]: [How to grow chard — RHS Advice Team](https://www.rhs.org.uk/vegetables/chard/grow-your-own).
