---
type: Cultivar
title: Sawney large cardamom
description: Regional cultivar selection without inferred yield superiority.
status: draft
sources:
- id: sikkim-varieties
  title: 'Sikkim Agriculture — Large cardamom: Varieties'
  resource: https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=120
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: regional-selection
    kind: descriptive
    statement: Sikkim lists Sawney for medium and high elevations, including 975–1500 m above sea level.
    applicability:
      conditions: Sikkim regional cultivar description; the range is the medium-elevation category only.
    evidence:
    - source_id: sikkim-varieties
      relation: supports
      locator: Varieties — Sawney
    quantity:
      property: regional_medium_elevation
      unit: m
      min: 975
      max: 1500
      basis: Above sea level; Sawney is also described for higher elevations.
  - id: season
    kind: descriptive
    statement: The regional Sawney description places flowering in March–May and harvest in September–October,
      sometimes extending into November at higher elevations.
    applicability:
      conditions: Regional calendar, not days from planting or a universal season.
    evidence:
    - source_id: sikkim-varieties
      relation: supports
      locator: Varieties — Sawney
  relations:
  - predicate: cultivar_of
    target: /crops/large-cardamom.md
---

# Sawney large cardamom

<a id="regional-selection"></a>
Sikkim lists Sawney for medium and high elevations, including 975–1500 m above sea level.[^sikkim-varieties]

<a id="season"></a>
The regional Sawney description places flowering in March–May and harvest in September–October, sometimes extending into November at higher elevations.[^sikkim-varieties]

Acquire traceable named stock; preserve its nursery and health history. This regional description does not certify a plant sold only as “black cardamom.” Use the [wider Sawney field spacing](../procedures/establish-large-cardamom-in-sikkim.md#spacing), and inspect [capsule maturity](../procedures/harvest-large-cardamom-spikes.md#maturity) rather than harvesting solely by month.

Elevation is a regional context, not a transferable climate requirement: matching altitude elsewhere does not establish suitable temperature, rainfall, shade or pollination. Performance trials, comparative resistance and a complete Sawney nutrient program remain uninspected. [Crop hub](../crops/large-cardamom.md).


[^sikkim-varieties]: [Sikkim Agriculture — Large cardamom: Varieties](https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=120).
