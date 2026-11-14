---
type: Procedure
title: Plant purchased rosemary in a bed or pot
description: RHS UK placement and container branch for a nursery-grown plant.
status: draft
sources:
- id: rhs-rosemary-grow
  title: RHS Advice Team — How to grow rosemary; date unspecified, inspected 2026-09-28
  resource: https://www.rhs.org.uk/herbs/rosemary/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: In the UK, plant in spring as soil warms, choosing full sun and freely draining soil.
    applicability:
      conditions: RHS UK outdoor rosemary guidance, purchased established young plants; local cultivar
        and winter exposure require selection.
    evidence:
    - source_id: rhs-rosemary-grow
      relation: supports
      locator: Planting
  - id: placement
    kind: recommendation
    statement: Lightly cover the top of the root system and allow at least 45 cm between plants.
    applicability:
      conditions: RHS UK outdoor rosemary guidance, purchased established young plants; local cultivar
        and winter exposure require selection.
    evidence:
    - source_id: rhs-rosemary-grow
      relation: supports
      locator: Planting — ground branch
    quantity:
      property: minimum_plant_spacing
      unit: cm
      value: 45
      basis: Minimum outdoor interval; actual mature cultivar spread may need more.
  - id: container
    kind: recommendation
    statement: Use a draining pot at least 30 cm wide and deep, with peat-free soil-based compost and
      up to 25% horticultural grit by volume.
    applicability:
      conditions: RHS UK outdoor rosemary guidance, purchased established young plants; local cultivar
        and winter exposure require selection.
    evidence:
    - source_id: rhs-rosemary-grow
      relation: supports
      locator: Planting — container branch
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Depth has the same minimum; grit is a maximum volume fraction, not a fixed requirement.
  relations:
  - predicate: applies_to
    target: /crops/rosemary.md
---

# Plant purchased rosemary in a bed or pot

Begin with a labeled [rosemary plant](../crops/rosemary.md), a chosen site and an appropriate container or bed. Read its cultivar label for mature habit and local exposure limits. This task starts with a plant ready for outdoor placement; acclimation of indoor-raised plugs is not supplied here.

<a id="site"></a>
In the UK, plant in spring as soil warms, choosing full sun and freely draining soil.[^rhs-rosemary-grow]

<a id="placement"></a>
Lightly cover the top of the root system and allow at least 45 cm between plants.[^rhs-rosemary-grow]

<a id="container"></a>
Use a draining pot at least 30 cm wide and deep, with peat-free soil-based compost and up to 25% horticultural grit by volume.[^rhs-rosemary-grow]

Editorial implementation: prepare enough planting space to accommodate the existing root system, remove its nursery container, set the plant to the sourced root-cover level, fill around it and settle the medium without obstructing drainage. The pot dimensions are minima, not a promise that every mature cultivar fits indefinitely. A one-plant pot is a simple layout choice, not a researched optimum. Do not reinterpret ground spacing as a mandatory pot diameter.

Use the [care task](tend-rosemary.md) immediately for establishment watering and observation. Record planting date, stock identity, root placement, medium and drainage. If the chosen position stays wet, resolve drainage or choose another location before assuming later watering adjustments will fix it. Irrigation volume, potting-mix nutrient charge, final cultivar size and colder-region winter arrangements require local inputs. [Source notes](../sources/rosemary-research.md).


[^rhs-rosemary-grow]: [RHS Advice Team — How to grow rosemary; date unspecified, inspected 2026-09-28](https://www.rhs.org.uk/herbs/rosemary/grow-your-own).
