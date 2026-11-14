---
type: Procedure
title: Plant sweet pepper transplants
description: Separate Minnesota bed and RHS UK pot branches for hardened own-root stock.
status: draft
sources:
- id: umn-pepper
  title: Growing peppers in home gardens — Minnesota Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-peppers
- id: rhs-sweet-pepper
  title: RHS Advice Team — How to grow sweet peppers
  resource: https://www.rhs.org.uk/vegetables/peppers/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mn-ready
    kind: recommendation
    statement: Minnesota advises transplanting after night lows remain above 50°F.
    applicability:
      conditions: Minnesota outdoor pepper transplants; hardened stock and warm soil required.
    evidence:
    - source_id: umn-pepper
      relation: supports
      locator: Transplanting — Climate
    quantity:
      property: night_air_threshold
      unit: degF
      value: 50
      basis: Transplant after night lows are above this threshold; not an optimum.
  - id: spacing
    kind: recommendation
    statement: Space plants 18 inches apart, with rows 30–36 inches apart.
    applicability:
      conditions: Minnesota standard outdoor layout; not its closer-spacing alternative.
    evidence:
    - source_id: umn-pepper
      relation: supports
      locator: Transplanting — Location
    quantity:
      property: plant_spacing
      unit: in
      value: 18
      basis: Within rows; row spacing 30–36 inches.
  - id: depth
    kind: recommendation
    statement: Water before planting, preserve the rootball, set at the previous soil level, firm and
      water in.
    applicability:
      conditions: Own-root pepper transplants in field beds; not tomato-style stem burial.
    evidence:
    - source_id: umn-pepper
      relation: supports
      locator: Transplanting — Treatment
  - id: uk-ready
    kind: recommendation
    statement: RHS places outdoor peppers in a warm sheltered site after nights are reliably above 12°C.
    applicability:
      conditions: UK outdoor branch after gradual hardening; not a greenhouse heating setpoint.
    evidence:
    - source_id: rhs-sweet-pepper
      relation: supports
      locator: Planting
    quantity:
      property: night_air_threshold
      unit: degC
      value: 12
      basis: Outdoor placement threshold, reliably above.
  - id: pot
    kind: recommendation
    statement: Plant one pepper centrally in a pot at least 30 cm wide, using peat-free multipurpose compost
      and canes for support.
    applicability:
      conditions: RHS UK final-container branch, protected or suitable outdoor conditions.
    evidence:
    - source_id: rhs-sweet-pepper
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_container_width
      unit: cm
      value: 30
      basis: Width, not depth; one plant.
  relations:
  - predicate: applies_to
    target: /crops/sweet-pepper.md
---

# Plant sweet pepper transplants

## Prerequisites

Choose identified [sweet pepper](../crops/sweet-pepper.md) transplants and retain the cultivar label. Use a sunny, drained bed or draining pot with suitable medium and support. This task starts with hardened ungrafted plants; seed raising and graft-specific planting require separate instructions.

## Minnesota bed branch

<a id="mn-ready"></a>
Minnesota advises transplanting after night lows remain above 50°F.[^umn-pepper]

<a id="spacing"></a>
Space plants 18 inches apart, with rows 30–36 inches apart.[^umn-pepper]

<a id="depth"></a>
Water before planting, preserve the rootball, set at the previous soil level, firm and water in.[^umn-pepper]

Prepare fertility from a soil assessment rather than automatically adding a high-nitrogen feed. Make a hole large enough for the rootball. The standard spacing is not a claim of optimum density for every bell or frying cultivar.

## UK pot / outdoor branch

<a id="uk-ready"></a>
RHS places outdoor peppers in a warm sheltered site after nights are reliably above 12°C.[^rhs-sweet-pepper]

<a id="pot"></a>
Plant one pepper centrally in a pot at least 30 cm wide, using peat-free multipurpose compost and canes for support.[^rhs-sweet-pepper]

Keep the previous planting level. Do not equate the width specification with a complete root-volume prescription; obtain the cultivar's pot-depth/volume requirements before choosing a shallow vessel. The standard compost bags discussed by RHS are not fabric bags.

Check soil or medium after planting and follow [care](care-for-sweet-pepper.md). Editorial triage: for stalled growth, inspect recent night temperatures, rootball moisture and drainage before feeding more. For wilt in wet medium, investigate roots and drainage instead of adding water by default. Record survival and new growth. [Source boundaries](../sources/sweet-pepper-research.md).


[^umn-pepper]: [Growing peppers in home gardens — Minnesota Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-peppers).
[^rhs-sweet-pepper]: [RHS Advice Team — How to grow sweet peppers](https://www.rhs.org.uk/vegetables/peppers/grow-your-own).
