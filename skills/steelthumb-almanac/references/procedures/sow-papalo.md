---
type: Procedure
title: Sow pápalo using the POR01 supplier route
description: Direct sowing with retained product identity and local frost timing.
status: draft
sources:
- id: magic-papalo
  title: Magic Garden Seeds — Bolivian Coriander / Pápalo, product POR01; date unspecified
  resource: https://www.magicgardenseeds.com/Bolivian-Coriander-Papalo-Porophyllum-ruderale-ssp-macrocephalum-seeds
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: The supplier advises outdoor sowing after the last frosts, 0.5 cm deep.
    applicability:
      conditions: Magic Garden Seeds POR01 labeled P. ruderale ssp. macrocephalum; supplier instructions,
        not a Mexican field trial.
    evidence:
    - source_id: magic-papalo
      relation: supports
      locator: Growing advice table and following paragraph
    quantity:
      property: sowing_depth
      unit: cm
      value: 0.5
      basis: Supplier sowing depth.
  - id: layout
    kind: recommendation
    statement: The supplier lists 50 cm between plants and 100 cm between rows.
    applicability:
      conditions: Magic Garden Seeds POR01 labeled P. ruderale ssp. macrocephalum; supplier instructions,
        not a Mexican field trial.
    evidence:
    - source_id: magic-papalo
      relation: supports
      locator: Growing advice, Planting distance and Row spacing
    quantity:
      property: plant_spacing
      unit: cm
      value: 50
      basis: Between plants; row spacing retained separately in statement.
  - id: emergence
    kind: recommendation
    statement: The supplier lists germination in 5–10 days at 22–28°C.
    applicability:
      conditions: Magic Garden Seeds POR01 labeled P. ruderale ssp. macrocephalum; supplier instructions,
        not a Mexican field trial.
    evidence:
    - source_id: magic-papalo
      relation: supports
      locator: Growing advice, Germination time and temperature
    quantity:
      property: germination_interval
      unit: days
      min: 5
      max: 10
      basis: Supplier range at stated temperature; not a field guarantee.
  relations:
  - predicate: applies_to
    target: /crops/papalo.md
---

# Sow pápalo using the POR01 supplier route

Obtain labeled [pápalo](../crops/papalo.md) planting seed and retain its lot and supplier details. Use the [sunny, drained site](tend-and-harvest-papalo.md#site). A calendar month from a European seed listing is not the planting season everywhere.

<a id="sow"></a>
The supplier advises outdoor sowing after the last frosts, 0.5 cm deep.[^magic-papalo]

<a id="layout"></a>
The supplier lists 50 cm between plants and 100 cm between rows.[^magic-papalo]

<a id="emergence"></a>
The supplier lists germination in 5–10 days at 22–28°C.[^magic-papalo]

Editorial execution: mark the final layout, sow and cover to depth, and keep records of seedbed moisture and emergence. Initial seed density is not supplied; use the packet's lot-specific directions and thin toward the stated final layout. Check moisture gently without leaving the bed saturated.

If emergence is poor, compare seed condition, lot information, actual soil temperature, depth and wet/dry patches before resowing. Do not diagnose failure merely because the supplier's interval has elapsed under different temperatures. A germination test on a small labeled sample can help distinguish a lot problem from field establishment; no test protocol or success percentage is claimed here.

The source permits indoor pre-culture but does not provide a complete nursery method. Pot size, nursery medium, feeding and transplant readiness need additional evidence. Continue [care and leaf picking](tend-and-harvest-papalo.md). [Sources](../sources/papalo-research.md).


[^magic-papalo]: [Magic Garden Seeds — Bolivian Coriander / Pápalo, product POR01; date unspecified](https://www.magicgardenseeds.com/Bolivian-Coriander-Papalo-Porophyllum-ruderale-ssp-macrocephalum-seeds).
