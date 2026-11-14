---
type: Procedure
title: Plant bulb onion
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
  - id: day-length
    kind: descriptive
    statement: Minnesota storage-onion guidance selects long-day types needing at least 14 hours of daylight
      for bulbing.
    applicability:
      conditions: Minnesota bulb-onion guidance; not a universal day-length rule.
    evidence:
    - source_id: umn-onion
      relation: supports
      locator: Long-day and short-day onions
    quantity:
      property: minimum_bulbing_day_length
      unit: h
      value: 14
      basis: At least this duration for Minnesota long-day types.
  - id: site
    kind: recommendation
    statement: Choose full sun and free-draining soil improved with mature compost.
    applicability:
      conditions: RHS UK bulb onions; distinguish seeds, spring sets, and transplants.
    evidence:
    - source_id: rhs-onion
      relation: supports
      locator: Preparing The Ground
  - id: sets
    kind: recommendation
    statement: Plant spring sets with tips visible, 10–15 cm apart in rows 20–30 cm apart; firm and water.
    applicability:
      conditions: RHS UK bulb onions; distinguish seeds, spring sets, and transplants.
    evidence:
    - source_id: rhs-onion
      relation: supports
      locator: Planting outdoors
    quantity:
      property: plant_spacing
      unit: cm
      min: 10
      max: 15
      basis: Spring sets; row spacing 20–30 cm.
  - id: container
    kind: recommendation
    statement: Use a container at least 45 cm wide and deep, peat-free soil-based potting compost, and
      the set-planting spacing.
    applicability:
      conditions: RHS UK bulb onions; distinguish seeds, spring sets, and transplants.
    evidence:
    - source_id: rhs-onion
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_container_width_and_depth
      unit: cm
      value: 45
      basis: Each dimension, not diameter alone.
  - id: seed
    kind: recommendation
    statement: Direct sow in early/mid UK spring, 1.3 cm deep; rows 20–30 cm apart; thin first to 5 cm,
      then 10 cm.
    applicability:
      conditions: RHS UK bulb onions; distinguish seeds, spring sets, and transplants.
    evidence:
    - source_id: rhs-onion
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1.3
      basis: UK direct sowing in early/mid spring.
  - id: transplants
    kind: recommendation
    statement: Minnesota plants transplants in May, 2 inches deep, 3–4 inches apart, in rows 12–16 inches
      apart.
    applicability:
      conditions: Minnesota bulb-onion guidance; not a universal day-length rule.
    evidence:
    - source_id: umn-onion
      relation: supports
      locator: Transplanting
    quantity:
      property: planting_depth
      unit: in
      value: 2
      basis: Minnesota May transplants, not sets.
---

# Plant bulb onion

Establish the chosen planting material.

Scope: Bulbs for fresh use; UK spring-set and seed routes, separate Minnesota transplant/day-length context.

## Before starting

Obtain labeled bulb-onion material suited to the planting region. The measured pot route uses spring sets. Measure the container; obtain the stated potting medium and water. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="day-length"></a>
Minnesota storage-onion guidance selects long-day types needing at least 14 hours of daylight for bulbing.[^umn-onion]

<a id="site"></a>
Choose full sun and free-draining soil improved with mature compost.[^rhs-onion]

<a id="sets"></a>
Plant spring sets with tips visible, 10–15 cm apart in rows 20–30 cm apart; firm and water.[^rhs-onion]

<a id="container"></a>
Use a container at least 45 cm wide and deep, peat-free soil-based potting compost, and the set-planting spacing.[^rhs-onion]

<a id="seed"></a>
Direct sow in early/mid UK spring, 1.3 cm deep; rows 20–30 cm apart; thin first to 5 cm, then 10 cm.[^rhs-onion]

<a id="transplants"></a>
Minnesota plants transplants in May, 2 inches deep, 3–4 inches apart, in rows 12–16 inches apart.[^umn-onion]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-bulb-onion.md). The pot route is sourced for sets. Applying Minnesota moisture checks to the UK pot route is an editorial combination; bag watering frequency remains condition-dependent.

[Crop card and remaining gaps](../crops/bulb-onion.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^umn-onion]: [Growing onions in home gardens — UMN Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-onions).
[^rhs-onion]: [How to grow onions — RHS Advice Team](https://www.rhs.org.uk/vegetables/onions/grow-your-own).
