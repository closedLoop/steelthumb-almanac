---
type: Procedure
title: 'Plant runner beans: UK direct-sowing route'
description: Climbing tender-pod runners in prepared ground or a large stable container.
status: draft
sources:
- id: rhs-runner
  title: RHS Advice Team — How to grow runner beans
  resource: https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny, sheltered site and improve the bed with garden compost or well-rotted manure
      before sowing.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Preparing The Ground
  - id: temperature
    kind: recommendation
    statement: Direct sow after frost risk has passed and soil has reached 12°C.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: minimum_sowing_soil_temperature
      unit: degC
      value: 12
      basis: Outdoor soil; not indoor air or a universal germination optimum.
  - id: support
    kind: recommendation
    statement: Install a wigwam of at least five 2.5 m canes, bases 15–30 cm apart, tying the tops together.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Putting up supports, wigwam paragraph
    quantity:
      property: support_cane_length
      unit: m
      value: 2.5
      basis: Cane length; ground base spacing 15–30 cm, at least five canes.
  - id: sow
    kind: recommendation
    statement: Sow two seeds 5 cm deep by each cane and thin to one seedling per cane.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Sowing in the ground; Sowing in containers
    quantity:
      property: sowing_depth
      unit: cm
      value: 5
      basis: Climbing runner direct-sowing route.
  - id: pot
    kind: recommendation
    statement: For climbing runners use a stable container at least 75 cm wide and 45 cm deep, with peat-free
      multipurpose compost.
    applicability:
      conditions: UK runner-bean guidance; climbing plants for tender pods, not a global dry-seed protocol.
    evidence:
    - source_id: rhs-runner
      relation: supports
      locator: Sowing in containers; Planting
    quantity:
      property: minimum_container_width
      unit: cm
      value: 75
      basis: Container also at least 45 cm deep; not a pot volume.
  relations:
  - predicate: applies_to
    target: /crops/runner-bean.md
---

# Plant runner beans: UK direct-sowing route

Prepare labeled climbing runner seed, a soil thermometer, depth measure, canes/ties, water and a suitable bed or drained container. Confirm local frost risk and cultivar suitability. This route starts outdoors from seed; it does not require the separately described indoor-start schedule.

<a id="site"></a>
Choose a sunny, sheltered site and improve the bed with garden compost or well-rotted manure before sowing.[^rhs-runner]

<a id="temperature"></a>
Direct sow after frost risk has passed and soil has reached 12°C.[^rhs-runner]

<a id="support"></a>
Install a wigwam of at least five 2.5 m canes, bases 15–30 cm apart, tying the tops together.[^rhs-runner]

<a id="sow"></a>
Sow two seeds 5 cm deep by each cane and thin to one seedling per cane.[^rhs-runner]

<a id="pot"></a>
For climbing runners use a stable container at least 75 cm wide and 45 cm deep, with peat-free multipurpose compost.[^rhs-runner]

For the container branch, RHS specifies 15 cm sowing positions; place two seeds at each cane and retain one plant after emergence.[^rhs-runner] Editorial layout: mark positions before filling/planting and make the support stable in the actual wind exposure. Pot dimensions alone do not establish safe anchorage or a universal optimum plant count. Fabric containers need a separate stability assessment; dwarf runner width does not provide a supported dwarf pot depth.

Record sowing date, cultivar, soil temperature and emergence; inspect moisture and seedling losses, and contact the seed supplier if emergence fails. Continue with [care and pod-set investigation](care-for-runner-bean.md) and [harvest](harvest-runner-bean-pods.md). Product-specific container feed concentration must be selected before feeding. [Crop hub](../crops/runner-bean.md).


[^rhs-runner]: [RHS Advice Team — How to grow runner beans](https://www.rhs.org.uk/vegetables/runner-beans/grow-your-own).
