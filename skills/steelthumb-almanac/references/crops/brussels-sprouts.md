---
type: Crop
title: Brussels sprouts
description: Cool-season stem-bud crop with Minnesota establishment and explicit regional alternatives.
status: draft
sources:
- id: rhs-brussels
  title: Royal Horticultural Society — How to grow Brussels sprouts; date unspecified
  resource: https://www.rhs.org.uk/vegetables/brussels-sprouts/grow-your-own
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: RHS identifies Brussels sprouts as Brassica oleracea (Gemmifera Group).
    applicability:
      conditions: Brussels sprout crop, not kalettes or a heading cabbage.
    evidence:
    - source_id: rhs-brussels
      relation: supports
      locator: Getting Started
  - id: container
    kind: descriptive
    statement: RHS specifies one compact Brussels sprout plant per pot at least 30 cm in diameter, using
      peat-free multipurpose compost.
    applicability:
      conditions: UK container option; numerical pot depth/volume and nutrient plan not supplied.
    evidence:
    - source_id: rhs-brussels
      relation: supports
      locator: Sowing in containers
    quantity:
      property: minimum_pot_diameter
      unit: cm
      value: 30
      basis: One compact plant; diameter is not volume or soil depth.
---

# Brussels sprouts

<a id="identity"></a>
RHS identifies Brussels sprouts as Brassica oleracea (Gemmifera Group).[^rhs-brussels]

This collection targets the compact buds along the stem. Keep actual cultivar, maturity basis and local season with planting stock. It does not extend the [heading cabbage](cabbage.md) procedure or treat kalettes as the same harvest product.

## Quick reference

| Decision | Supported route |
| --- | --- |
| Swedish branch | [Relative sowing and transplant method](../procedures/start-brussels-sprouts-sweden.md); [topping tradeoff](../guides/brussels-sprouts-sweden-harvest.md) |
| Season | [Minnesota June sowing for fall production](../procedures/start-brussels-sprouts-minnesota.md#timing) |
| Seed depth | [Indoor seedling-mix depth](../procedures/start-brussels-sprouts-minnesota.md#sow) |
| Transplant | [Hardening and same-level placement](../procedures/start-brussels-sprouts-minnesota.md#harden) |
| Water | [Consistent moisture and a depth check](../procedures/tend-brussels-sprouts.md#water) |
| Support | [Stake tall, exposed plants](../procedures/tend-brussels-sprouts.md#support) |
| Harvest | [Firm compact sprouts; snap or twist](../procedures/harvest-brussels-sprouts.md#readiness) |
| Loose sprouts | [Check hot/dry maturation and moisture](../procedures/tend-brussels-sprouts.md#loose) |

## Container boundary

<a id="container"></a>
RHS specifies one compact Brussels sprout plant per pot at least 30 cm in diameter, using peat-free multipurpose compost.[^rhs-brussels]

Obtain a named compact selection and mature depth/feed guidance before claiming a complete container or fabric-bag setup. Ground irrigation settings are not pot watering rates. Greenhouse, hydroponic, aquaponic and aeroponic systems remain unassessed. [Sources and regional differences](../sources/brussels-sprouts-research.md).


[^rhs-brussels]: [Royal Horticultural Society — How to grow Brussels sprouts; date unspecified](https://www.rhs.org.uk/vegetables/brussels-sprouts/grow-your-own).

## Named Polish supplier selection

[Groninger](../cultivars/brussels-sprouts-groninger.md) adds a scoped calendar and field layout; nursery controls and winter protection remain unresolved.

[Ontario nursery, field layout and harvest planning](../guides/brussels-sprouts-ontario-harvest-plan.md) separates repeated picking from single harvest, with a retained source-unit discrepancy.
