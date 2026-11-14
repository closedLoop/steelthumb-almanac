---
type: Procedure
title: Direct sow endive and escarole
description: Establish mature Cichorium endivia heads using a UK outdoor layout.
status: draft
sources:
- id: rhs-endive
  title: RHS Advice Team — How to Grow Endive (undated)
  resource: https://www.rhs.org.uk/vegetables/endive/grow-your-own
- id: johnny-endive
  title: 'Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose sun or summer partial shade and moisture-retentive, non-waterlogged soil improved
      with compost.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Preparing The Ground
  - id: season
    kind: recommendation
    statement: UK outdoor sowing runs from late May through August, once soil reaches at least 15°C.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: minimum_sowing_soil_temperature
      unit: degC
      value: 15
      basis: RHS outdoor threshold, not optimal temperature.
  - id: depth
    kind: recommendation
    statement: Sow 1 cm deep in rows 30 cm apart.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: seed_depth
      unit: cm
      value: 1
      basis: RHS metric depth; row spacing 30 cm.
  - id: spacing
    kind: recommendation
    statement: Thin mature-head crops to 23–38 cm between plants.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: plant_spacing
      unit: cm
      min: 23
      max: 38
      basis: Mature heads, not baby leaf.
  - id: container
    kind: recommendation
    statement: A 40 cm container can hold up to three full-sized plants in peat-free multipurpose compost.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: rhs-endive
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: container_width
      unit: cm
      value: 40
      basis: RHS container example; numeric depth unspecified.
  - id: supplier-depth
    kind: recommendation
    statement: Johnny’s direct-seeding method covers seed about ⅛ inch deep.
    applicability:
      conditions: Cichorium endivia mature-head production; UK RHS route where calendar is specified,
        with separately labeled supplier alternatives.
    evidence:
    - source_id: johnny-endive
      relation: supports
      locator: DIRECT SEEDING
    quantity:
      property: seed_depth
      unit: in
      value: 0.125
      basis: Separate supplier alternative, not a conversion of RHS depth.
  relations:
  - predicate: applies_to
    target: /crops/endive.md
---

# Direct sow endive and escarole

Choose labeled [endive or escarole](../crops/endive.md) for mature heads, with a packet appropriate to the local season. Have prepared soil, water, a thermometer and ruler. This procedure selects RHS direct sowing; it does not infer transplant settings from seed depth.

<a id="site"></a>
Choose sun or summer partial shade and moisture-retentive, non-waterlogged soil improved with compost.[^rhs-endive]

<a id="season"></a>
UK outdoor sowing runs from late May through August, once soil reaches at least 15°C.[^rhs-endive]

<a id="depth"></a>
Sow 1 cm deep in rows 30 cm apart.[^rhs-endive]

<a id="spacing"></a>
Thin mature-head crops to 23–38 cm between plants.[^rhs-endive]

<a id="container"></a>
A 40 cm container can hold up to three full-sized plants in peat-free multipurpose compost.[^rhs-endive]

Water the seedbed and monitor emergence and moisture, then thin gradually as seedlings become manageable. Choose within the final-spacing range using the packet’s mature size rather than inventing a universal optimum. Continue [care](care-for-endive.md). Containers require adequate drainage and a researched numeric depth before an exact pot/bag setup can be claimed; no optimal count or fabric trial is inferred from the width example.

## Separate depth instruction

<a id="supplier-depth"></a>
Johnny’s direct-seeding method covers seed about ⅛ inch deep.[^johnny-endive]

These are materially different depths. Do not average them or present one as a unit conversion. Follow one complete packet/source route for the actual seed and medium. The initial card points to RHS. Record source branch, cultivar, sowing date, soil conditions and emergence. For failure to emerge, inspect actual [temperature and moisture history](care-for-endive.md), seed age and sowing execution before resowing.


[^rhs-endive]: [RHS Advice Team — How to Grow Endive (undated)](https://www.rhs.org.uk/vegetables/endive/grow-your-own).
[^johnny-endive]: [Johnny’s Selected Seeds — Chicory: Endive & Escarole, Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/chicory/chicory-endive-escarole-key-growing-information.html).
