---
type: Procedure
title: Plant common thyme
description: UK outdoor planting from rooted plants, in soil or a draining pot.
status: draft
sources:
- id: rhs-thyme-grow
  title: RHS Advice Team — How to Grow Thyme; date unspecified
  resource: https://www.rhs.org.uk/herbs/thyme/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Plant in UK mid-spring to early summer in sun and freely draining soil; use a container
      or raised bed where soil stays wet.
    applicability:
      conditions: RHS UK outdoor thyme guidance applied to labeled common thyme plants; local cultivar
        and winter suitability need selection.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Planting, introduction and Planting in the ground
  - id: placement
    kind: recommendation
    statement: Set plants at their previous depth, 20–30 cm apart according to variety.
    applicability:
      conditions: RHS UK outdoor thyme guidance applied to labeled common thyme plants; local cultivar
        and winter suitability need selection.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Planting in the ground
    quantity:
      property: plant_spacing
      unit: cm
      min: 20
      max: 30
      basis: Variety-dependent RHS ground spacing.
  - id: pot
    kind: recommendation
    statement: For one plant, use a draining pot at least 15 cm wide and 10 cm deep, with peat-free soil-based
      compost and up to 25% horticultural grit by volume.
    applicability:
      conditions: RHS UK outdoor thyme guidance applied to labeled common thyme plants; local cultivar
        and winter suitability need selection.
    evidence:
    - source_id: rhs-thyme-grow
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_pot_width
      unit: cm
      value: 15
      basis: One plant; minimum depth 10 cm also retained in statement.
  relations:
  - predicate: applies_to
    target: /crops/thyme.md
---

# Plant common thyme

Start with a labeled [common thyme plant](../crops/thyme.md) ready for outdoor conditions. Indoor-raised material needs hardening first; obtain its nursery instructions because a timed hardening sequence is not provided here. Select a locally suitable cultivar before treating the UK calendar as applicable.

<a id="site"></a>
Plant in UK mid-spring to early summer in sun and freely draining soil; use a container or raised bed where soil stays wet.[^rhs-thyme-grow]

<a id="placement"></a>
Set plants at their previous depth, 20–30 cm apart according to variety.[^rhs-thyme-grow]

<a id="pot"></a>
For one plant, use a draining pot at least 15 cm wide and 10 cm deep, with peat-free soil-based compost and up to 25% horticultural grit by volume.[^rhs-thyme-grow]

Editorial planting implementation: prepare a space that accommodates the root ball, remove the nursery container, position the plant, backfill and settle the medium around it while retaining the stated depth. Check drainage and label the planting. Pot dimensions are minima, not a guarantee of long-term capacity; the source's grit fraction is a maximum, not a mandatory exact recipe.

Continue with [establishment watering and inspection](tend-thyme.md). Feeding depends on the medium/product and plant stage; these passages do not prescribe a dose. A fabric container is an untested transfer, not a separately supported route. [Sources](../sources/thyme-research.md).


[^rhs-thyme-grow]: [RHS Advice Team — How to Grow Thyme; date unspecified](https://www.rhs.org.uk/herbs/thyme/grow-your-own).
