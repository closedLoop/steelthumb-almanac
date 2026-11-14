---
type: Procedure
title: Establish melons in UK greenhouse containers
description: Nursery sowing and a defined final-pot branch for a locally suitable cultivar.
status: draft
sources:
- id: rhs-melon
  title: RHS Advice Team — How to Grow Melons
  resource: https://www.rhs.org.uk/fruit/melons/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: Sow two melon seeds about 1.5 cm deep per starter pot.
    applicability:
      conditions: RHS UK nursery route.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Sowing
    quantity:
      property: sowing_depth
      unit: cm
      value: 1.5
      basis: Approximate depth; two seeds per pot.
  - id: starter
    kind: recommendation
    statement: Use starter pots approximately 7.5 cm wide and deep.
    applicability:
      conditions: Nursery dimensions, not final fruiting pot.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Sowing
    quantity:
      property: starter_dimension
      unit: cm
      value: 7.5
      basis: Both width and depth, approximately.
  - id: warm
    kind: recommendation
    statement: Maintain about 18–21 °C for germination.
    applicability:
      conditions: RHS melon nursery, not outdoor minimum.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Sowing
    quantity:
      property: germination_temperature
      unit: degC
      min: 18
      max: 21
      basis: RHS approximate nursery range.
  - id: thin
    kind: recommendation
    statement: If both seeds emerge, remove the weaker seedling, keeping one per pot.
    applicability:
      conditions: RHS nursery branch.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Sowing
    quantity:
      property: retained_seedlings
      unit: plant/pot
      value: 1
      basis: After emergence and thinning.
  - id: stage
    kind: recommendation
    statement: Move young plants with three or four leaves without exposing them to a sudden temperature
      drop.
    applicability:
      conditions: RHS transition guidance; local timing and frost avoidance required.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Planting
    quantity:
      property: transplant_leaf_count
      unit: leaf
      min: 3
      max: 4
      basis: Source says leaves, not explicitly true leaves.
  - id: container
    kind: recommendation
    statement: Place one plant centrally in a container at least 40 cm wide and deep, filled with peat-free
      multipurpose potting compost.
    applicability:
      conditions: RHS greenhouse container branch.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Planting in a greenhouse
    quantity:
      property: container_dimension
      unit: cm
      value: 40
      basis: Minimum width and depth; one plant, not a litre volume.
  - id: planting-temperature
    kind: recommendation
    statement: RHS calls for greenhouse planting once temperatures stay reliably above 12–15 °C.
    applicability:
      conditions: Source threshold is expressed as a range, not an exact universal minimum.
    evidence:
    - source_id: rhs-melon
      relation: supports
      locator: Planting in a greenhouse
    quantity:
      property: planting_temperature_threshold
      unit: degC
      min: 12
      max: 15
      basis: Source threshold range; not a permissible cold exposure.
  relations:
  - predicate: applies_to
    target: /crops/melon.md
---

# Establish melons in UK greenhouse containers

Use labeled [melon](../crops/melon.md) seed, starter pots, seed compost, a warm bright nursery, drained final containers, water and a support plan. Select a cultivar suitable for UK protected cultivation; this is not a global calendar.

<a id="sow"></a>
Sow two melon seeds about 1.5 cm deep per starter pot.[^rhs-melon]

<a id="starter"></a>
Use starter pots approximately 7.5 cm wide and deep.[^rhs-melon]

<a id="warm"></a>
Maintain about 18–21 °C for germination.[^rhs-melon]

<a id="thin"></a>
If both seeds emerge, remove the weaker seedling, keeping one per pot.[^rhs-melon]

<a id="stage"></a>
Move young plants with three or four leaves without exposing them to a sudden temperature drop.[^rhs-melon]

<a id="container"></a>
Place one plant centrally in a container at least 40 cm wide and deep, filled with peat-free multipurpose potting compost.[^rhs-melon]

Editorial sequence: prepare and label pots, sow and cover, then inspect moisture and emergence. Keep seedlings warm and well lit. Before transfer confirm stable warmth in the greenhouse and acclimate plants to changed conditions. <a id="planting-temperature"></a>
RHS calls for greenhouse planting once temperatures stay reliably above 12–15 °C.[^rhs-melon] Resolve the cultivar/site threshold rather than treating this as frost tolerance.

At transfer, support the rootball, place the plant centrally and water the growing medium. Install the planned support without damaging roots. Exact transplant burial depth is a packet/nursery input; no graft-union instruction is inferred for grafted stock. Follow [care](care-melon.md) and [type-specific harvest](harvest-melon-by-type.md).

Final-pot geometry is directly supported. Feed dilution and support anchoring still require product/site decisions. [Evidence scope](../sources/melon-research.md).


[^rhs-melon]: [RHS Advice Team — How to Grow Melons](https://www.rhs.org.uk/fruit/melons/grow-your-own).
