---
type: Procedure
title: Plant garlic
description: Planting cloves for bulbs; UK ground/pot route with distinct Minnesota depth and harvest
  cues.
status: draft
sources:
- id: rhs-garlic
  title: How to grow garlic — RHS Advice Team
  resource: https://www.rhs.org.uk/vegetables/garlic/grow-your-own
- id: umn-garlic
  title: Growing garlic in home gardens — UMN Extension
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-garlic
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/garlic.md
  - predicate: applies_to
    target: /systems/outdoor-grow-bags.md
  claims:
  - id: material
    kind: recommendation
    statement: Use a named planting-garlic variety; distinguish hardneck from softneck and exclude elephant
      garlic.
    applicability:
      conditions: RHS UK garlic from cloves; cultivar affects season/cold requirement.
    evidence:
    - source_id: rhs-garlic
      relation: supports
      locator: Choosing What To Grow
  - id: season
    kind: recommendation
    statement: Plant most varieties in UK mid-autumn/early winter; RHS describes 1–2 months at 0–10°C
      for bulb development, with some spring-planting varieties.
    applicability:
      conditions: RHS UK garlic from cloves; cultivar affects season/cold requirement.
    evidence:
    - source_id: rhs-garlic
      relation: supports
      locator: Planting in the ground
    quantity:
      property: cold_exposure_interval
      unit: month
      min: 1
      max: 2
      basis: RHS general bulb-development guidance at 0–10°C; cultivar exceptions.
  - id: site
    kind: recommendation
    statement: Choose full sun and free-draining, compost-improved soil.
    applicability:
      conditions: RHS UK garlic from cloves; cultivar affects season/cold requirement.
    evidence:
    - source_id: rhs-garlic
      relation: supports
      locator: Preparing The Ground
  - id: depth-spacing
    kind: recommendation
    statement: Set cloves pointed end up, tips 2.5 cm below the surface, 15 cm apart in rows 30 cm apart.
    applicability:
      conditions: RHS UK garlic from cloves; cultivar affects season/cold requirement.
    evidence:
    - source_id: rhs-garlic
      relation: supports
      locator: Planting in the ground
    quantity:
      property: clove_tip_cover_depth
      unit: cm
      value: 2.5
      basis: Soil above the tip, not depth to clove base.
  - id: container
    kind: recommendation
    statement: Use peat-free multipurpose potting compost in pots at least 25 cm deep; retain ground depth
      and spacing.
    applicability:
      conditions: RHS UK garlic from cloves; cultivar affects season/cold requirement.
    evidence:
    - source_id: rhs-garlic
      relation: supports
      locator: Planting in containers
    quantity:
      property: minimum_container_depth
      unit: cm
      value: 25
  - id: minnesota
    kind: recommendation
    statement: Minnesota instead plants in fall after the first killing frost, with clove bases 2–3 inches
      below the surface.
    applicability:
      conditions: Minnesota garlic guidance.
    evidence:
    - source_id: umn-garlic
      relation: supports
      locator: Growing garlic
    quantity:
      property: clove_base_depth
      unit: in
      min: 2
      max: 3
      basis: Depth to base, Minnesota fall planting after first killing frost.
---

# Plant garlic

Establish the chosen planting material.

Scope: Planting cloves for bulbs; UK ground/pot route with distinct Minnesota depth and harvest cues.

## Before starting

Obtain healthy labeled planting cloves and confirm their type and planting season. Have prepared soil or a measured pot and the specified medium. For containers, follow the [grow-bag setup](../systems/outdoor-grow-bags.md) for drainage, medium, and exposure. Consult the crop’s remaining decisions before choosing a container; pot dimensions alone do not establish fabric-bag suitability.

## Steps and supported decisions

<a id="material"></a>
Use a named planting-garlic variety; distinguish hardneck from softneck and exclude elephant garlic.[^rhs-garlic]

<a id="season"></a>
Plant most varieties in UK mid-autumn/early winter; RHS describes 1–2 months at 0–10°C for bulb development, with some spring-planting varieties.[^rhs-garlic]

<a id="site"></a>
Choose full sun and free-draining, compost-improved soil.[^rhs-garlic]

<a id="depth-spacing"></a>
Set cloves pointed end up, tips 2.5 cm below the surface, 15 cm apart in rows 30 cm apart.[^rhs-garlic]

<a id="container"></a>
Use peat-free multipurpose potting compost in pots at least 25 cm deep; retain ground depth and spacing.[^rhs-garlic]

<a id="minnesota"></a>
Minnesota instead plants in fall after the first killing frost, with clove bases 2–3 inches below the surface.[^umn-garlic]

## Follow-up and unresolved decisions

Check establishment and spacing, then follow [care](care-for-garlic.md). 

[Crop card and remaining gaps](../crops/garlic.md) · [Growing system](../systems/outdoor-grow-bags.md). [Source context and shared evidence limits](../sources/next-crops2-research.md).

[^rhs-garlic]: [How to grow garlic — RHS Advice Team](https://www.rhs.org.uk/vegetables/garlic/grow-your-own).
[^umn-garlic]: [Growing garlic in home gardens — UMN Extension](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-garlic).
