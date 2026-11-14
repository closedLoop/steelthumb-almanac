---
type: Procedure
title: Sow kohlrabi outdoors
description: Establish ordinary-size kohlrabi in prepared ground or a large container.
status: draft
sources:
- id: rhs-kohlrabi
  title: RHS Advice Team — How to Grow Kohlrabi (undated)
  resource: https://www.rhs.org.uk/vegetables/kohl-rabi/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose a sunny site with fertile, moisture-retentive soil.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Preparing The Ground
  - id: season
    kind: recommendation
    statement: RHS outdoor sowing runs March–July, extending to August where autumns are mild.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Sowing outdoors
  - id: cold
    kind: recommendation
    statement: For spring outdoor sowing, RHS advises waiting for temperatures above 10°C.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_temperature_threshold
      unit: degC
      value: 10
      basis: Above this threshold; source does not specify measurement position.
  - id: depth
    kind: recommendation
    statement: Water the drill, sow thinly 1.5 cm deep, cover and firm; space rows 30 cm apart.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: sowing_depth
      unit: cm
      value: 1.5
      basis: Direct outdoor sowing; row spacing separately stated.
  - id: thin
    kind: recommendation
    statement: Thin to 15 cm apart at 2.5 cm height or the first true leaves.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Sowing outdoors
    quantity:
      property: plant_spacing
      unit: cm
      value: 15
      basis: Final outdoor spacing; not giant cultivars.
  - id: container
    kind: recommendation
    statement: Use a pot at least 30 cm wide and deep, with peat-free multipurpose compost, in sun or
      semi-shade.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_container_depth
      unit: cm
      value: 30
      basis: Minimum width also 30 cm; not a volume specification.
  - id: container-sow
    kind: recommendation
    statement: Dampen the compost, sow thinly under 1.5 cm of compost, then thin to 15 cm apart.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Sowing in containers
    quantity:
      property: sowing_depth
      unit: cm
      value: 1.5
      basis: Container branch; final plant spacing separately stated.
  relations:
  - predicate: applies_to
    target: /crops/kohlrabi.md
---

# Sow kohlrabi outdoors

Use labeled seed for the [kohlrabi crop](../crops/kohlrabi.md), the selected regional season, water, a rake and a marked row or suitable pot. Inspect the packet for cultivar-specific exceptions before using generic spacing. Resolve soil amendments from the local test and container feeding from the actual medium/product instructions.

## Ground route

<a id="site"></a>
Choose a sunny site with fertile, moisture-retentive soil.[^rhs-kohlrabi]

<a id="season"></a>
RHS outdoor sowing runs March–July, extending to August where autumns are mild.[^rhs-kohlrabi]

<a id="cold"></a>
For spring outdoor sowing, RHS advises waiting for temperatures above 10°C.[^rhs-kohlrabi]

<a id="depth"></a>
Water the drill, sow thinly 1.5 cm deep, cover and firm; space rows 30 cm apart.[^rhs-kohlrabi]

<a id="thin"></a>
Thin to 15 cm apart at 2.5 cm height or the first true leaves.[^rhs-kohlrabi]

The temperature threshold is not a heating-controller set point: RHS does not define air versus soil measurement here. Check local weather and seed instructions rather than treating one warm reading as proof of seasonal suitability. Record sowing date, emergence and final stand.

## Container branch

<a id="container"></a>
Use a pot at least 30 cm wide and deep, with peat-free multipurpose compost, in sun or semi-shade.[^rhs-kohlrabi]

<a id="container-sow"></a>
Dampen the compost, sow thinly under 1.5 cm of compost, then thin to 15 cm apart.[^rhs-kohlrabi]

Select the mini harvest endpoint in the [harvest procedure](harvest-kohlrabi.md#mini). Use the stated spacing rather than inferring an optimal plant count from pot diameter. Drainage and nutrient supply must be suitable for the chosen growing medium; the source does not supply a complete feed formulation or rate. Fabric bags are an untested transfer. This branch is partial until those product inputs are resolved.

Continue with [care](care-for-kohlrabi.md). Indoor starts and transplanting are separate unfinished routes; this procedure does not borrow a transplant depth from another brassica.


[^rhs-kohlrabi]: [RHS Advice Team — How to Grow Kohlrabi (undated)](https://www.rhs.org.uk/vegetables/kohl-rabi/grow-your-own).


[Rasko selection](../cultivars/kohlrabi-rasko.md) · [German seedling branch](../procedures/transplant-kohlrabi-german.md).


[Jammu and Kashmir knol-khol context](../guides/kohlrabi-jammu-kashmir.md).
