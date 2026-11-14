---
type: Procedure
title: Plant culinary sage
description: UK planting from outdoor-ready stock in soil or a container.
status: draft
sources:
- id: rhs-sage
  title: RHS Advice Team — How to Grow Sage; date unspecified
  resource: https://www.rhs.org.uk/herbs/sage/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Plant sage in UK spring as soil warms, in sun and freely draining soil; use a raised bed
      or pot if drainage is poor.
    applicability:
      conditions: RHS UK culinary sage guidance, Salvia officinalis; outdoor-ready young plants, not other
        species called sage.
    evidence:
    - source_id: rhs-sage
      relation: supports
      locator: Planting, introduction and ground paragraph
  - id: placement
    kind: recommendation
    statement: Lightly cover the top of the roots and leave at least 30 cm from neighbouring plants.
    applicability:
      conditions: RHS UK culinary sage guidance, Salvia officinalis; outdoor-ready young plants, not other
        species called sage.
    evidence:
    - source_id: rhs-sage
      relation: supports
      locator: Planting in the ground
    quantity:
      property: minimum_neighbour_spacing
      unit: cm
      value: 30
      basis: Minimum interval, not an optimum mature plant count.
  - id: pot
    kind: recommendation
    statement: Use a draining pot at least 30 cm wide and deep, with peat-free soil-based compost and
      up to 25% grit by volume.
    applicability:
      conditions: RHS UK culinary sage guidance, Salvia officinalis; outdoor-ready young plants, not other
        species called sage.
    evidence:
    - source_id: rhs-sage
      relation: supports
      locator: Planting in a container
    quantity:
      property: minimum_pot_width_and_depth
      unit: cm
      value: 30
      basis: RHS container minimum; grit fraction is a maximum.
  relations:
  - predicate: applies_to
    target: /crops/sage.md
---

# Plant culinary sage

Start with a labeled [culinary sage plant](../crops/sage.md) acclimated to outdoor conditions. Indoor-raised stock needs a hardening plan before this task; do not infer readiness merely from a purchase date.

<a id="site"></a>
Plant sage in UK spring as soil warms, in sun and freely draining soil; use a raised bed or pot if drainage is poor.[^rhs-sage]

<a id="placement"></a>
Lightly cover the top of the roots and leave at least 30 cm from neighbouring plants.[^rhs-sage]

<a id="pot"></a>
Use a draining pot at least 30 cm wide and deep, with peat-free soil-based compost and up to 25% grit by volume.[^rhs-sage]

Editorial planting implementation: prepare space for the root ball, remove the nursery pot, position the plant and backfill gently to the specified root-top cover. Check drainage and begin [establishment care](tend-culinary-sage.md). One plant per starting pot is a disclosed layout choice, not a measured optimum. Use the actual stock label to plan later room for growth.

The source provides no fixed hardening duration here. Medium/product nutrient rate, repotting threshold and exposed fabric-container performance remain unresolved. Select product inputs before planting if they are required by the chosen medium. [Sources](../sources/sage-research.md).


[^rhs-sage]: [RHS Advice Team — How to Grow Sage; date unspecified](https://www.rhs.org.uk/herbs/sage/grow-your-own).
